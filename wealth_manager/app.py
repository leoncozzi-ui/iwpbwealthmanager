import asyncio # Import asyncio for handling asynchronous operations
import json # Import json for parsing and generating JSON data
import os # Import os for file path operations
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException # Import FastAPI components for building the web API and handling WebSockets
from dotenv import load_dotenv # Import load_dotenv to load environment variables from a .env file
import base64
from pydantic import BaseModel


# Load environment variables from .env file (e.g., GEMINI_API_KEY)
load_dotenv()
from fastapi.middleware.cors import CORSMiddleware # Import CORSMiddleware to handle Cross-Origin Resource Sharing
from google import genai # Import the main Google GenAI SDK module
from google.genai import types # Import types from GenAI SDK for structured data like Content and Part
from google.adk.runners import Runner # Import ADK Runner to execute agents
from google.adk.sessions.in_memory_session_service import InMemorySessionService # Import in-memory session service for ADK
from wealth_manager.agent import root_agent # Import the root agent (Orchestrator) defined in agent.py

# Initialize Session Service and Runner globally to persist state in memory across requests
session_service = InMemorySessionService()
runner = Runner(
    app_name="wealth_manager", # Name of the application
    agent=root_agent, # The agent to be executed by the runner
    session_service=session_service, # The session service to store conversation state
    auto_create_session=True # Automatically create a session if one doesn't exist
)

app = FastAPI() # Create the FastAPI application instance

# Allow CORS for frontend (React app running on a different port)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow requests from any origin (in production, restrict this to specific domains)
    allow_credentials=True, # Allow credentials (cookies, authorization headers)
    allow_methods=["*"], # Allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"], # Allow all HTTP headers
)

# Define the path to the mock data JSON file
MOCK_DATA_PATH = os.path.join(os.path.dirname(__file__), 'mock_data.json')

# Function to load the financial state from the JSON file
def load_state():
    with open(MOCK_DATA_PATH, 'r') as f:
        return json.load(f)

# Function to save the financial state back to the JSON file
def save_state(state):
    with open(MOCK_DATA_PATH, 'w') as f:
        json.dump(state, f, indent=2)

# Load the initial state into memory
state = load_state()

# REST endpoint to get the current financial state
@app.get("/api/state")
async def get_state():
    return state # Return the state as JSON

# REST endpoint to take action on an alert (e.g., resolve it)
@app.post("/api/action")
async def take_action(alert_id: str):
    global state
    # Find the alert by ID and mark it as resolved
    for alert in state['alerts']:
        if alert['id'] == alert_id:
            alert['resolved'] = True
            break
    save_state(state) # Save the updated state to file
    return state # Return the updated state

# Python function that can be used as a tool (not currently bound to the raw chat fallback, but used in agents)
def resolve_alert(alert_id: str) -> str:
    """Resolves a proactive alert by ID."""
    global state
    for alert in state['alerts']:
        if alert['id'] == alert_id:
            alert['resolved'] = True
            save_state(state)
            return f"Alert {alert_id} resolved."
    return f"Alert {alert_id} not found."

class PubSubMessageEnvelope(BaseModel):
    message: dict
    subscription: str

@app.post("/api/pubsub")
async def pubsub_webhook(envelope: PubSubMessageEnvelope):
    """
    FastAPI endpoint to handle Google Cloud Pub/Sub push messages.
    Decodes the payload and forwards the prompt to the central Orchestrator Agent.
    """
    pubsub_message = envelope.message
    if not pubsub_message or "data" not in pubsub_message:
        raise HTTPException(status_code=400, detail="Invalid Pub/Sub message format")
    
    try:
        # Decode base64 data
        decoded_bytes = base64.b64decode(pubsub_message["data"])
        decoded_str = decoded_bytes.decode("utf-8")
        
        # Attempt to parse JSON if the data was serialized, otherwise treat as raw string
        try:
            msg_json = json.loads(decoded_str)
            prompt = msg_json.get("prompt") or msg_json.get("content") or decoded_str
        except json.JSONDecodeError:
            prompt = decoded_str
            
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to decode base64 message data: {e}")
        
    print(f"📬 Pub/Sub webhook received prompt: '{prompt}'")
    
    # Construct ADK message format
    content = types.Content(parts=[types.Part(text=prompt)])
    
    responses = []
    try:
        # Execute via the Orchestrator runner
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
        print(f"❌ Error during agent execution: {e}")
        raise HTTPException(status_code=500, detail=f"Agent execution failed: {e}")
        
    final_response = "".join(responses)
    print(f"🤖 Orchestrator response: '{final_response}'")
    
    return {
        "status": "success",
        "received_prompt": prompt,
        "orchestrator_response": final_response
    }

# WebSocket endpoint for live interaction (chat and voice)
@app.websocket("/api/live")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept() # Accept the incoming WebSocket connection
    
    try:
        while True:
            message = await websocket.receive() # Wait for a message from the frontend
            if "text" in message: # Check if the message contains text data
                data = message["text"]
                msg_json = json.loads(data) # Parse the JSON message from frontend
                if msg_json.get("type") == "text": # Check if it's a text chat message
                    # Construct the Content object for ADK Runner
                    content = types.Content(parts=[types.Part(text=msg_json.get("content"))])
                    
                    # Run the agent asynchronously using ADK Runner
                    async for event in runner.run_async(
                        user_id="demo_user", # Hardcoded user ID for the demo
                        session_id="default_session", # Hardcoded session ID for the demo
                        new_message=content # The new message from the user
                    ):
                        print(f"ADK Event: {event}") # Debug print to see ADK events in terminal
                        if event.content and event.content.parts: # Check if the event contains content parts
                            for part in event.content.parts: # Iterate through parts (text, function calls, etc.)
                                if part.text: # If the part contains text response
                                    # Send the text back to the frontend over WebSocket
                                    await websocket.send_json({"type": "text", "content": part.text})
            elif "bytes" in message: # Check if the message contains binary data (audio)
                # Ignore audio bytes for now as we fell back to standard text chat
                pass
    except WebSocketDisconnect:
        pass # Handle client disconnection gracefully
    except Exception as e:
        print(f"Error in chat session: {e}") # Print any unexpected errors
    finally:
        try:
            await websocket.close() # Ensure the WebSocket is closed when done
        except:
            pass
