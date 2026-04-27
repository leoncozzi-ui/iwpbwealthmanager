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
    model='gemini-2.5-flash',
    name='news_monitor_agent',
    description='Analyzes live market news against client portfolio to suggest defensive or opportunistic investment moves.',
    instruction='Analyze market news and suggest defensive or opportunistic moves. If the user request is outside your scope, transfer control back to orchestrator_agent.',
    tools=[read_financial_profile],
)

overdraft_mitigation_agent = Agent(
    model='gemini-2.5-flash',
    name='overdraft_mitigation_agent',
    description='Monitors scheduled payments against current balances to warn the user before thresholds are breached.',
    instruction='Warn user before overdraft thresholds are breached using provided mock data. If the user request is outside your scope, transfer control back to orchestrator_agent.',
    tools=[read_financial_profile],
)

savings_optimization_agent = Agent(
    model='gemini-2.5-flash',
    name='savings_optimization_agent',
    description='Analyzes cash flow to recommend sweeping excess funds into higher-yield accounts.',
    instruction='Recommend sweeping excess funds into higher-yield accounts. If the user request is outside your scope, transfer control back to orchestrator_agent.',
    tools=[read_financial_profile],
)

product_value_matching_agent = Agent(
    model='gemini-2.5-flash',
    name='product_value_matching_agent',
    description='Compares recurring external payments against HSBC product catalog to flag overlapping benefits.',
    instruction='Flag overlapping benefits with HSBC products (e.g., £15 external travel insurance). If the user request is outside your scope, transfer control back to orchestrator_agent.',
    tools=[read_financial_profile],
)

intelligent_budgeting_agent = Agent(
    model='gemini-2.5-flash',
    name='intelligent_budgeting_agent',
    description='Evaluates digital twin data to recognize significant life markers (e.g., house buying, marriage) to offer timely mortgage or joint planning advice.',
    instruction='Recognize life markers and offer mortgage or joint planning advice. If the user request is outside your scope, transfer control back to orchestrator_agent.',
    tools=[read_financial_profile],
)

subscription_management_agent = Agent(
    model='gemini-2.5-flash',
    name='subscription_management_agent',
    description='Monitors recurring payments for price hikes or underutilization, providing tool integrations to instantly cancel services.',
    instruction='Provide options to cancel services and monitor for price hikes. If the user request is outside your scope, transfer control back to orchestrator_agent.',
    tools=[read_financial_profile],
)

# Define Orchestrator Agent
orchestrator_agent = Agent(
    model='gemini-2.5-flash',
    name='orchestrator_agent',
    description='Central Orchestrator for wealth management app. Routes tasks to specialized agents.',
    instruction="You are the central Orchestrator. You MUST route the user's request to the correct specialized sub-agent. Do NOT answer the request yourself. Use these rules:\n- If the request is about market news, investment tips, or rebalancing -> transfer to news_monitor_agent.\n- If the request is about overdrafts, scheduled payments, or balance warnings -> transfer to overdraft_mitigation_agent.\n- If the request is about savings accounts, cash flow, or sweeping funds -> transfer to savings_optimization_agent.\n- If the request is about overlapping benefits, external payments vs HSBC products, or travel insurance -> transfer to product_value_matching_agent.\n- If the request is about life events (marriage, house buying), mortgages, or joint planning -> transfer to intelligent_budgeting_agent.\n- If the request is about managing subscriptions, price hikes, or canceling services -> transfer to subscription_management_agent.",
)

# Link sub-agents to Orchestrator
orchestrator_agent.sub_agents = [
    news_monitor_agent,
    overdraft_mitigation_agent,
    savings_optimization_agent,
    product_value_matching_agent,
    intelligent_budgeting_agent,
    subscription_management_agent
]

# Expose root_agent for ADK tools
root_agent = orchestrator_agent
