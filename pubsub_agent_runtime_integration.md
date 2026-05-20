# 🛰️ Pub/Sub Integration & Google Agent Runtime Deployment Guide

This guide provides the architecture, codebase updates, and deployment steps to integrate event-driven Google Cloud Pub/Sub triggers and deploy your multi-agent system on the managed **Google Agent Runtime**.

---

## 🌌 Architecture & Workflow

To achieve an event-driven, serverless, and highly scalable architecture, the system leverages **Pub/Sub Push Subscriptions** routed to the FastAPI backend running on **Agent Runtime**.

```mermaid
sequenceDiagram
    autonumber
    participant User/System
    participant PubSub as GCP Pub/Sub Topic
    participant AgentRuntime as Agent Runtime (FastAPI app)
    participant Orch as Orchestrator Agent
    
    User/System->>PubSub: Publish message with prompt (Base64-encoded)
    PubSub->>AgentRuntime: HTTP POST to /api/pubsub (Webhook)
    Note over AgentRuntime: Decodes Base64 data & extracts prompt
    AgentRuntime->>Orch: Execute prompt via ADK Runner
    Orch->>AgentRuntime: Yields response parts
    AgentRuntime->>PubSub: Returns HTTP 200 (ACK)
```

---

## 🛠️ Codebase Changes

We have successfully updated the FastAPI application in `wealth_manager/app.py` to add a new `/api/pubsub` push webhook. 

### 📝 FastAPI Webhook Integration
The new endpoint handles the standard Google Cloud Pub/Sub envelope, base64-decodes the message `data` payload, and forwards it to the ADK `Runner` for sequential agentic routing:

```python
import base64
from pydantic import BaseModel
from fastapi import HTTPException

class PubSubMessageEnvelope(BaseModel):
    message: dict
    subscription: str

@app.post("/api/pubsub")
async def pubsub_webhook(envelope: PubSubMessageEnvelope):
    pubsub_message = envelope.message
    if not pubsub_message or "data" not in pubsub_message:
        raise HTTPException(status_code=400, detail="Invalid Pub/Sub message format")
    
    try:
        # Decode base64 data
        decoded_bytes = base64.b64decode(pubsub_message["data"])
        decoded_str = decoded_bytes.decode("utf-8")
        
        # Parse JSON wrapper if present, else treat as raw string
        try:
            msg_json = json.loads(decoded_str)
            prompt = msg_json.get("prompt") or msg_json.get("content") or decoded_str
        except json.JSONDecodeError:
            prompt = decoded_str
            
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to decode base64 data: {e}")
        
    # Execute via the global ADK Runner
    content = types.Content(parts=[types.Part(text=prompt)])
    responses = []
    try:
        async for event in runner.run_async(
            user_id="pubsub_trigger_user",
            session_id="pubsub_trigger_session",
            new_message=content
        ):
            if event.content and event.content.parts:
                for part in event.content.parts:
                    if part.text:
                        responses.append(part.text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Agent execution failed: {e}")
        
    final_response = "".join(responses)
    return {
        "status": "success",
        "received_prompt": prompt,
        "orchestrator_response": final_response
    }
```

---

## 🚀 Deploying to Google's Agent Runtime

To deploy all specialized sub-agents as **separate agents** on the managed **Agent Runtime** (as documented in the [Google Cloud Agent Platform Docs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime)), you can follow the structured workflows below.

### Option 1: Deploying via `agents-cli` (Recommended)
The **Agents CLI** is the primary tool for code-first packaging and deployment on Google Cloud.

1. **Install/Authenticate the CLI:**
   Make sure you are authenticated with Google Cloud and target your active project:
   ```bash
   gcloud auth login
   gcloud config set project YOUR_PROJECT_ID
   ```

2. **Define Agent Configurations (`agent.yaml`):**
   For each agent you wish to host as a separate instance (e.g., `orchestrator_agent`, `news_monitor_agent`, `subscription_management_agent`), create a deployment configuration specifying the target Python entry point:
   
   ```yaml
   # orchestrator-agent.yaml
   name: orchestrator-agent
   entry_point: wealth_manager.agent:orchestrator_agent
   runtime: python310
   ```
   
   ```yaml
   # news-monitor-agent.yaml
   name: news-monitor-agent
   entry_point: wealth_manager.agent:news_monitor_agent
   runtime: python310
   ```

3. **Run the Deploy Command:**
   Use the CLI to register and deploy each configuration:
   ```bash
   agents-cli deploy --config orchestrator-agent.yaml
   ```
   This command:
   - Automatically builds the container using standard base images.
   - Deploys the container to the serverless, auto-scaling **Agent Runtime** cluster.
   - Assigns a unique endpoint for each agent.

---

## 🧪 Testing the Pub/Sub Integration Locally

You can easily mock a Pub/Sub push message locally by targeting the endpoint with `curl`:

```bash
curl -X POST http://localhost:8001/api/pubsub \
  -H "Content-Type: application/json" \
  -d '{
    "subscription": "projects/my-project/subscriptions/my-sub",
    "message": {
      "data": "eyJwcm9tcHQiOiAiSSBoYXZlIGEgYnVzaW5lc3MgYWNjb3VudCB3aXRoIGlkbGUgY2FzaC4gU3VnZ2VzdCBhIHNhdmluZ3Mgc3dlZXAgcmVjb21tZW5kYXRpb24uIn0="
    }
  }'
```

*Note: The `data` field above is the Base64 representation of `{"prompt": "I have a business account with idle cash. Suggest a savings sweep recommendation."}`.*
