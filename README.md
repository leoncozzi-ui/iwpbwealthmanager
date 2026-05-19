# 🏛️ Sovereign Steward — Premium Multi-Agent Wealth Manager

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-v0.100+-009688.svg?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Google GenAI](https://img.shields.io/badge/Google%20GenAI-Gemini%202.5-red.svg?style=flat-square&logo=google&logoColor=white)](https://ai.google.dev/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-v3.0+-38B2AC.svg?style=flat-square&logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)

**Sovereign Steward** is a next-generation, high-end digital wealth management platform powered by a sophisticated multi-agent system built with the **Google Agent Development Kit (ADK)**. It blends the unwavering authority of a global financial institution with the bespoke, quiet empathy of a private concierge.

Moving away from cluttered, noisy banking dashboards, Sovereign Steward implements a **High-End Editorial** design language: utilizing generous white space, intentional asymmetry, and a curated tonal hierarchy to guide the user's eye.

---

## 🌌 System Architecture & Multi-Agent Orchestration

At the heart of the platform is a central **Orchestrator Agent** that dynamically routes queries to a suite of specialized, autonomous sub-agents. Each sub-agent is bound to a "digital twin" financial profile to provide real-time, highly contextual insights.

```mermaid
graph TD
    User([💬 User Query / Prompt]) --> Orch(🧠 Orchestrator Agent)
    
    Orch -->|Market News & Rebalancing| News[📰 News Monitor Agent]
    Orch -->|Overdrafts & Balance Warnings| Overdraft[⚠️ Overdraft Mitigation Agent]
    Orch -->|Savings & Sweep Recommendations| Savings[💰 Savings Optimization Agent]
    Orch -->|External Benefits vs. HSBC Catalog| Product[🏷️ Product Value Matcher]
    Orch -->|Life Events & Joint Planning| Budget[🏡 Intelligent Budgeting Agent]
    Orch -->|Subscription Hikes & Cancellations| Sub[💳 Subscription Manager]

    News -.->|Consults Digital Twin| Data[(📊 Mock Financial Data)]
    Overdraft -.->|Consults Digital Twin| Data
    Savings -.->|Consults Digital Twin| Data
    Product -.->|Consults Digital Twin| Data
    Budget -.->|Consults Digital Twin| Data
    Sub -.->|Consults Digital Twin| Data

    style Orch fill:#ad000b,stroke:#fff,stroke-width:2px,color:#fff
    style Data fill:#5f5e5e,stroke:#fff,stroke-width:2px,color:#fff
```

---

## 👥 Specialized Sub-Agents

| Agent Icon | Agent Name | Purpose & Capabilities | Core Instruction |
| :---: | :--- | :--- | :--- |
| 📰 | **News Monitor Agent** | Analyzes live market news against client portfolios to suggest defensive or opportunistic rebalancing. | Suggest rebalancing moves in response to market news. |
| ⚠️ | **Overdraft Mitigation** | Monitors scheduled payments against checking balances to warn the user before thresholds are breached. | Proactively recommend transfers to prevent overdrafts. |
| 💰 | **Savings Optimization** | Evaluates cash flow to recommend sweeping excess funds into higher-yield Premier Liquidity accounts. | Maximize returns by sweeping idle capital. |
| 🏷️ | **Product Value Matcher** | Compares recurring external payments against product catalogs to flag overlapping benefits. | Highlight overlaps (e.g., external travel insurance). |
| 🏡 | **Intelligent Budgeting** | Analyzes digital twin milestones (e.g., marriage) to offer timely mortgage or joint planning advice. | Recognize major life events and guide strategic actions. |
| 💳 | **Subscription Manager** | Monitors recurring payments for price hikes or underutilization, and flags overlaps. | Provide cancellation options and subscription alerts. |

---

## 🎨 Design Philosophy: The "Sovereign Steward"

Built on the premium editorial guidelines documented in [stitch/DESIGN.md](file:///usr/local/google/home/leoncozzi/iwpbwealthmanager/stitch/DESIGN.md), the interface is treated as a series of curated layers:

*   **The "No-Line" Rule:** Absolutely no `1px` solid borders are allowed for structural boundaries. Cards and panels are separated purely by background color shifts and subtle tonal transitions.
*   **Layering Principle:** Depth is achieved by stacking soft color tokens (`surface-container-low` `#f6f3f2` for the canvas, `surface-container-lowest` `#ffffff` for high-priority interactive cards).
*   **Signature Metallic Gradient:** Interactive CTAs and primary headers utilize a elegant linear gradient from `#ad000b` to `#db0011` to create a rich, premium sheen.
*   **Typography with Voice:** Set in **Inter** with tight letter-spacing (`-0.02em`) on headers for a locked-in, authoritative editorial presence.

---

## 🛠️ Tech Stack

*   **Backend:** Python 3.10+, [FastAPI](https://fastapi.tiangolo.com/) (REST + WebSockets)
*   **Orchestration:** [Google Agent Development Kit (ADK)](https://github.com/google/adk)
*   **Model:** Gemini 2.5 Flash
*   **Frontend:** React 18 (Single-page Dashboard with dynamic state synchronization)
*   **Styling:** Tailwind CSS (Custom editorial theme configuration)

---

## 🚀 Getting Started

### 📋 Prerequisites
- Python 3.10+
- [uv](https://github.com/astral-sh/uv) (Fast Python package installer and runner)
- Gemini API Key (from Google AI Studio)

### 🔧 Installation & Configuration

1. **Clone the repository and navigate to the workspace:**
   ```bash
   cd iwpbwealthmanager
   ```

2. **Set up environment variables:**
   Create a `.env` file in the root directory:
   ```bash
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

3. **Install dependencies:**
   Dependencies are automatically managed via `uv`. You can spin up virtual environments and install packages cleanly:
   ```bash
   uv venv
   source .venv/bin/activate
   uv pip install -e .
   ```

### 🏃 Running the Application

You can run the Sovereign Steward platform in two ways:

#### Option A: Running the ADK Web Server (Recommended for Agent Debugging)
The Google ADK includes a built-in Developer UI to visualize agent execution traces, step by step:
```bash
uv run adk web
```
*   Once started, access the developer portal at **`http://127.0.0.1:8000/dev-ui/`**.

#### Option B: Running the Custom Editorial Dashboard & FastAPI Backend
To run the production-grade FastAPI backend and connect it to the premium React frontend:

1. **Start the FastAPI Backend on Port 8001:**
   ```bash
   uvicorn wealth_manager.app:app --reload --port 8001
   ```
2. **Open the Frontend Dashboard:**
   Simply open [stitch/index.html](file:///usr/local/google/home/leoncozzi/iwpbwealthmanager/stitch/index.html) in your browser of choice, or run a simple local server:
   ```bash
   python3 -m http.server 8000 --directory stitch
   ```
   *   Access the premium dashboard at **`http://localhost:8000`**.

---

## 🧪 Testing Scenarios & Example Prompts

Use the following curated prompts in the chat interface to interact with the specialized agents and test their integration with the digital twin mock data model.

### 👤 Single-Agent Intent Tests

| Target Agent | Intent / Scenario | Example Prompt |
| :--- | :--- | :--- |
| **News Monitor Agent** | Tech Volatility & Portfolio Rebalancing | *"I read there is massive tech sector volatility today. Should I rebalance my equities portfolio?"* |
| **Overdraft Mitigation** | Scheduled Payments Warning | *"Can you check if my primary checking account has enough funds for my upcoming tax payment this month?"* |
| **Savings Optimization** | Sweep Excess Capital | *"I have a lot of cash sitting idle in my business account. What should I do with it to get a better return?"* |
| **Product Value Matcher** | Overlapping Insurance Benefits | *"I am currently paying £15 a month for an external travel insurance plan. Is this necessary or do I have overlaps?"* |
| **Intelligent Budgeting** | Life Event Advice | *"I am planning on getting married soon. Can you give me some strategic joint budgeting and mortgage planning advice?"* |
| **Subscription Manager** | Price Hikes & Overlap Cancellation | *"I think I am paying too much for news subscriptions. Can you check if I have overlapping services I should cancel?"* |

### 🌀 Multi-Agent & Compound Intent Tests

These prompts test the **Orchestrator's Sequential Routing & Decomposition**. The system will parse the request, delegate to the first agent, transfer back automatically, and route to the next appropriate specialist.

#### Scenario 1: Life Event + Subscription Cleanup (Dual-Intent)
> *"I am planning to get married soon. Can you check if I have any overlapping subscriptions I can cancel to save money?"*
*   **Expected Path:** Orchestrator ➡️ `intelligent_budgeting_agent` (Marriage advice) ➡️ Orchestrator ➡️ `subscription_management_agent` (Cancel news subscriptions) ➡️ Orchestrator (Unified completion).

#### Scenario 2: Market Volatility + Liquidity Optimization (Dual-Intent)
> *"I'm worried about the tech market drop. Can you help me review my portfolio, and also suggest where I can sweep some idle business cash to earn yield?"*
*   **Expected Path:** Orchestrator ➡️ `news_monitor_agent` (Tech sector rebalancing) ➡️ Orchestrator ➡️ `savings_optimization_agent` (Business sweep to Premier Liquidity) ➡️ Orchestrator (Unified completion).

#### Scenario 3: Full Checkup (Triple-Intent)
> *"Hey, I want to do a complete review: is there any risk of overdraft on my bills, can you check if my travel insurance overlaps with my HSBC benefits, and do I have any subscription price hikes I can cancel?"*
*   **Expected Path:** Orchestrator ➡️ `overdraft_mitigation_agent` ➡️ Orchestrator ➡️ `product_value_matching_agent` ➡️ Orchestrator ➡️ `subscription_management_agent` ➡️ Orchestrator (Unified completion).

---

> [!NOTE]
> All client financial profiles, account balances, and proactive advisory alerts are driven by the digital twin profile located in [wealth_manager/mock_data.json](file:///usr/local/google/home/leoncozzi/iwpbwealthmanager/wealth_manager/mock_data.json). Modifying this file will dynamically update the dashboard state and the agents' recommendations in real-time.

> [!IMPORTANT]
> When developing new tools, please preserve existing docstrings and comments within [wealth_manager/agent.py](file:///usr/local/google/home/leoncozzi/iwpbwealthmanager/wealth_manager/agent.py) and [wealth_manager/app.py](file:///usr/local/google/home/leoncozzi/iwpbwealthmanager/wealth_manager/app.py) to maintain high codebase integrity.