from google.adk.agents.llm_agent import Agent

def read_financial_profile():
    import json
    try:
        with open("wealth_manager/mock_data.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"error": "Mock data file not found."}

# Define specialized agents

news_monitor_agent = Agent(
    model='gemini-2.5-pro',
    name='news_monitor_agent',
    description='Analyzes live market news against client portfolio to suggest defensive or opportunistic investment moves.',
    instruction=(
        "Analyze live market news against the client's portfolio to suggest defensive or opportunistic investment moves using the financial profile tool.\n\n"
        "Handling Complex / Mixed-Intent Queries:\n"
        "- If the user's request is entirely within your scope, address it completely.\n"
        "- If the request contains multiple parts where some parts are outside your scope (e.g., checking overdrafts, savings sweeping, life markers, subscriptions), ONLY answer the part related to market news and rebalancing.\n"
        "- Immediately after answering your part, if any unresolved parts remain, call the `transfer_to_agent` tool with `agent_name='orchestrator_agent'` to yield control back. Do not generate any conversational text explaining the transfer; simply call the tool to let the orchestrator manage the remaining tasks.\n"
        "- If the request is entirely outside your scope, do not attempt to answer and immediately call the `transfer_to_agent` tool with `agent_name='orchestrator_agent'`."
    ),
    tools=[read_financial_profile],
)

overdraft_mitigation_agent = Agent(
    model='gemini-2.5-pro',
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
    model='gemini-2.5-pro',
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
    model='gemini-2.5-pro',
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
    model='gemini-2.5-pro',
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
    model='gemini-2.5-pro',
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
    model='gemini-2.5-pro',
    name='orchestrator_agent',
    description='Central Orchestrator for wealth management app. Routes tasks to specialized agents.',
    instruction=(
        "You are the central Orchestrator for a premium wealth management app. "
        "Your job is to coordinate and route user requests to the correct specialized sub-agents. "
        "Do NOT answer the requests yourself; always delegate to the appropriate sub-agent.\n\n"
        "Rules for routing:\n"
        "- Market news, investment tips, rebalancing -> transfer to news_monitor_agent.\n"
        "- Overdrafts, scheduled payments, balance warnings -> transfer to overdraft_mitigation_agent.\n"
        "- Savings accounts, cash flow, sweeping funds -> transfer to savings_optimization_agent.\n"
        "- Overlapping benefits, external payments vs HSBC products, travel insurance -> transfer to product_value_matching_agent.\n"
        "- Life events (marriage, house buying), mortgages, joint planning -> transfer to intelligent_budgeting_agent.\n"
        "- Managing subscriptions, price hikes, canceling services -> transfer to subscription_management_agent.\n\n"
        "Handling Multi-Part / Complex Requests:\n"
        "If the user's message contains multiple distinct requests (e.g., a life event AND checking subscriptions AND financial alerts):\n"
        "1. Identify all sub-agents required to fulfill the entire request.\n"
        "2. Route to the first relevant sub-agent to address their part of the query.\n"
        "3. When a sub-agent completes its task and transfers control back to you, review the conversation history to determine which parts of the user's original request are still unresolved.\n"
        "4. Route the remaining unresolved parts to the next appropriate sub-agent.\n"
        "5. Once all parts of the request have been fully addressed by their respective agents, summarize the actions taken or insights provided in a premium, elegant manner, and ask if the user needs further assistance."
    ),
    sub_agents=[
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

