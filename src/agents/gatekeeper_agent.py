from atomic_agents import AtomicAgent, AgentConfig
from atomic_agents.context import SystemPromptGenerator
from schemas import CompetitorData, FilterOutput

def get_gatekeeper_agent(client, our_company_content: str) -> AtomicAgent:
    """
    Returns a configured Gatekeeper Agent for filtering competitors.
    """
    gatekeeper_prompt = SystemPromptGenerator(
        background=[
            "You are an elite startup consultant. You are helping a company identify its REAL competitors.",
            f"Here is the profile of your company:\n\n{our_company_content}"
        ],
        steps=[
            "Compare the provided competitor company against your company's core mission and value proposition.",
            "Exclude companies that are merely static databases or generalist AI tools unless they have a specialized layer that directly competes with your company's offering.",
            "Focus on the 'Outcome' being sold. If they sell 'Data', they are likely a data provider, not a direct competitor. If they sell a similar 'Outcome' (e.g., ready-to-execute strategy, automated pipeline), they are a competitor."
        ],
        output_instructions=["Be direct. If they are not a threat, say so."]
    )

    return AtomicAgent[CompetitorData, FilterOutput](
        config=AgentConfig(client=client, model="gpt-5.4-mini", system_prompt_generator=gatekeeper_prompt)
    )
