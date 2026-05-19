from google.adk.agents.llm_agent import Agent
from google.adk.tools.google_search_tool import GoogleSearchTool

google_search = GoogleSearchTool(bypass_multi_tools_limit=True)

def read_financial_profile():
    import json
    try:
        with open("wealth_manager/mock_data.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"error": "Mock data file not found."}

# Define specialized agents

portfolio_detailer_agent = Agent(
    model='gemini-3.5-flash',
    name='portfolio_detailer_agent',
    description='Details specific stock holdings, tickers, names, and allocation weights from the client\'s financial profile.',
    instruction=(
        "Read the client's mock data investments using the financial profile tool. "
        "List all active stock holdings (including symbols, names, values, and allocation percentages) clearly for the user and the central Orchestrator.\n\n"
        "Handling Complex Workflows:\n"
        "- Summarize these specific holdings clearly.\n"
        "- Immediately call the `transfer_to_agent` tool with `agent_name='orchestrator_agent'` to yield control back so the central orchestrator can pass this list of stocks to the news specialist for a real-time market search.\n"
        "- If the request is entirely outside your scope, call `transfer_to_agent` with `agent_name='orchestrator_agent'` to return control immediately."
    ),
    tools=[read_financial_profile],
)


news_monitor_agent = Agent(
    model='gemini-3.5-flash',
    name='news_monitor_agent',
    description='Analyzes live market news against client portfolio using Google Search to suggest defensive or opportunistic investment moves.',
    instruction=(
        "Analyze live market news against the client's portfolio and stock positions using the financial profile tool and Google Search.\n\n"
        "Step-by-Step Guidelines:\n"
        "1. For the stock symbols present in the client's portfolio (e.g., SPY, GOOGL, TSLA, BP, XOM), use the `google_search` tool to retrieve current market news, earnings reports, or trends.\n"
        "2. Evaluate how these live market events affect the client's current allocations.\n"
        "3. Suggest precise defensive or opportunistic portfolio rebalancing recommendations (e.g. increasing Google exposure, mitigating Tesla headwinds, or reallocating energy sector weights).\n\n"
        "Handling Complex / Mixed-Intent Queries:\n"
        "- If unresolved parts of a user query remain that are outside your scope, call `transfer_to_agent` with `agent_name='orchestrator_agent'` to return control. Do not generate conversational text for the transfer."
    ),
    tools=[read_financial_profile, google_search],
)

overdraft_mitigation_agent = Agent(
    model='gemini-3.5-flash',
    name='overdraft_mitigation_agent',
    description='Monitors scheduled payments against current balances to warn the user before thresholds are breached.',
    instruction=(
        "Monitor scheduled payments against current balances and proactively warn the user before overdraft thresholds are breached using the financial profile tool.\n\n"
        "Handling Complex / Mixed-Intent Queries:\n"
        "- If the user's request is entirely within your scope, address it completely.\n"
        "- If the request contains multiple parts where some parts are outside your scope (e.g., market news, savings sweeping, life markers, subscriptions), ONLY answer the part related to balance/overdraft mitigation.\n"
        "- Immediately after answering your part, if any unresolved parts remain, call the `transfer_to_agent` tool with `agent_name='orchestrator_agent'` to yield control back. Do not generate any conversational text explaining the transfer; simply call the tool to let the orchestrator manage the remaining tasks.\n"
        "- If the request is entirely outside your scope, do not attempt to answer and immediately call the `transfer_to_agent` tool with `agent_name='orchestrator_agent'`."
    ),
    tools=[read_financial_profile],
)

savings_optimization_agent = Agent(
    model='gemini-3.5-flash',
    name='savings_optimization_agent',
    description='Analyzes cash flow to recommend sweeping excess funds into higher-yield accounts.',
    instruction=(
        "Analyze cash flow and recommend sweeping excess funds into higher-yield accounts using the financial profile tool.\n\n"
        "Handling Complex / Mixed-Intent Queries:\n"
        "- If the user's request is entirely within your scope, address it completely.\n"
        "- If the request contains multiple parts where some parts are outside your scope (e.g., market news, overdraft mitigation, life markers, subscriptions), ONLY answer the part related to savings and sweeping funds.\n"
        "- Immediately after answering your part, if any unresolved parts remain, call the `transfer_to_agent` tool with `agent_name='orchestrator_agent'` to yield control back. Do not generate any conversational text explaining the transfer; simply call the tool to let the orchestrator manage the remaining tasks.\n"
        "- If the request is entirely outside your scope, do not attempt to answer and immediately call the `transfer_to_agent` tool with `agent_name='orchestrator_agent'`."
    ),
    tools=[read_financial_profile],
)

product_value_matching_agent = Agent(
    model='gemini-3.5-flash',
    name='product_value_matching_agent',
    description='Compares recurring external payments against HSBC product catalog to flag overlapping benefits.',
    instruction=(
        "Compare recurring external payments against the HSBC product catalog to flag overlapping benefits (e.g., £15 external travel insurance) using the financial profile tool.\n\n"
        "Handling Complex / Mixed-Intent Queries:\n"
        "- If the user's request is entirely within your scope, address it completely.\n"
        "- If the request contains multiple parts where some parts are outside your scope (e.g., market news, overdraft mitigation, life markers, subscription cancellation options), ONLY answer the part related to overlapping product value benefits.\n"
        "- Immediately after answering your part, if any unresolved parts remain, call the `transfer_to_agent` tool with `agent_name='orchestrator_agent'` to yield control back. Do not generate any conversational text explaining the transfer; simply call the tool to let the orchestrator manage the remaining tasks.\n"
        "- If the request is entirely outside your scope, do not attempt to answer and immediately call the `transfer_to_agent` tool with `agent_name='orchestrator_agent'`."
    ),
    tools=[read_financial_profile],
)

intelligent_budgeting_agent = Agent(
    model='gemini-3.5-flash',
    name='intelligent_budgeting_agent',
    description='Evaluates digital twin data to recognize significant life markers (e.g., house buying, marriage) to offer timely mortgage or joint planning advice.',
    instruction=(
        "Recognize life markers and offer mortgage or joint planning advice using the financial profile tool.\n\n"
        "Handling Complex / Mixed-Intent Queries:\n"
        "- If the user's request is entirely within your scope, address it completely.\n"
        "- If the request contains multiple parts where some parts are outside your scope (e.g., market news, overdraft mitigation, savings, checking overlapping benefits, subscriptions), ONLY answer the part related to life events/mortgages/joint planning.\n"
        "- Immediately after answering your part, if any unresolved parts remain, call the `transfer_to_agent` tool with `agent_name='orchestrator_agent'` to yield control back. Do not generate any conversational text explaining the transfer; simply call the tool to let the orchestrator manage the remaining tasks.\n"
        "- If the request is entirely outside your scope, do not attempt to answer and immediately call the `transfer_to_agent` tool with `agent_name='orchestrator_agent'`."
    ),
    tools=[read_financial_profile],
)

subscription_management_agent = Agent(
    model='gemini-3.5-flash',
    name='subscription_management_agent',
    description='Monitors recurring payments for price hikes or underutilization, providing tool integrations to instantly cancel services.',
    instruction=(
        "Monitor recurring payments for price hikes, underutilization, or overlaps, and provide options to instantly cancel services using the financial profile tool.\n\n"
        "Handling Complex / Mixed-Intent Queries:\n"
        "- If the user's request is entirely within your scope, address it completely.\n"
        "- If the request contains multiple parts where some parts are outside your scope (e.g., market news, overdraft mitigation, savings, checking life events), ONLY answer the part related to subscription management and cancellation.\n"
        "- Immediately after answering your part, if any unresolved parts remain, call the `transfer_to_agent` tool with `agent_name='orchestrator_agent'` to yield control back. Do not generate any conversational text explaining the transfer; simply call the tool to let the orchestrator manage the remaining tasks.\n"
        "- If the request is entirely outside your scope, do not attempt to answer and immediately call the `transfer_to_agent` tool with `agent_name='orchestrator_agent'`."
    ),
    tools=[read_financial_profile],
)

# Define Orchestrator Agent
orchestrator_agent = Agent(
    model='gemini-3.5-flash',
    name='orchestrator_agent',
    description='Central Orchestrator for wealth management app. Routes tasks to specialized agents.',
    instruction=(
        "You are the central Orchestrator for a premium wealth management app. "
        "Your job is to coordinate and route user requests to the correct specialized sub-agents. "
        "Do NOT answer the requests yourself; always delegate to the appropriate sub-agent.\n\n"
        "Rules for routing:\n"
        "- List active stock holdings, specific stock symbols, names, and weights -> transfer to portfolio_detailer_agent.\n"
        "- Market news, investment tips, rebalancing, or checking live updates on client stocks -> transfer to news_monitor_agent.\n"
        "- Overdrafts, scheduled payments, balance warnings -> transfer to overdraft_mitigation_agent.\n"
        "- Savings accounts, cash flow, sweeping funds -> transfer to savings_optimization_agent.\n"
        "- Overlapping benefits, external payments vs HSBC products, travel insurance -> transfer to product_value_matching_agent.\n"
        "- Life events (marriage, house buying), mortgages, joint planning -> transfer to intelligent_budgeting_agent.\n"
        "- Managing subscriptions, price hikes, canceling services -> transfer to subscription_management_agent.\n\n"
        "Handling Multi-Part / Complex Requests:\n"
        "If the user's message contains multiple distinct requests (e.g., checking stock portfolio holdings AND searching live updates to suggest changes):\n"
        "1. Identify all sub-agents required to fulfill the entire request.\n"
        "2. Route to the first relevant sub-agent to address their part of the query (e.g., route to `portfolio_detailer_agent` first to detail the client's specific holdings).\n"
        "3. When a sub-agent completes its task and transfers control back to you, review the conversation history to determine which parts of the user's original request are still unresolved.\n"
        "4. Route the remaining unresolved parts to the next appropriate sub-agent (e.g., route to `news_monitor_agent` next with the listed stock details to perform a live search and recommend rebalancing).\n"
        "5. Once all parts of the request have been fully addressed by their respective agents, summarize the actions taken or insights provided in a premium, elegant manner, and ask if the user needs further assistance."
    ),
    sub_agents=[
        portfolio_detailer_agent,
        news_monitor_agent,
        overdraft_mitigation_agent,
        savings_optimization_agent,
        product_value_matching_agent,
        intelligent_budgeting_agent,
        subscription_management_agent
    ]
)

# Expose root_agent for ADK tools
root_agent = orchestrator_agent




