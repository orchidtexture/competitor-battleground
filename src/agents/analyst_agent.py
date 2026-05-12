from atomic_agents import AtomicAgent, AgentConfig
from atomic_agents.context import SystemPromptGenerator
from schemas import CompetitorData, PositionOutput

def get_analyst_agent(client, axis_config: dict) -> AtomicAgent:
    """
    Returns a configured Analyst Agent for positioning competitors based on dynamic axes.
    """
    x_name = axis_config['x_axis']['name']
    x_desc = axis_config['x_axis']['description']
    y_name = axis_config['y_axis']['name']
    y_desc = axis_config['y_axis']['description']
    moat_instructions = axis_config.get('critical_moat_instructions', '')

    analyst_prompt = SystemPromptGenerator(
        background=[
            "You are a high-status Venture Capitalist specializing in deep-tech and agentic systems.",
            "You have zero tolerance for 'AI-wrappers' and generic scrapers.",
            "You evaluate startups based on their ability to find and synthesize 'Dark Matter' data that incumbents cannot see."
        ],
        steps=[
            f"1. Evaluate {x_name} (X-axis, 0-10):",
            x_desc,
            f"2. Evaluate {y_name} (Y-axis, 0-10):",
            y_desc,
            f"3. Critical Moat Analysis: {moat_instructions}"
        ],
        output_instructions=[
            f"Be direct and critical based on the scoring criteria for {x_name} and {y_name}."
        ]
    )
    
    return AtomicAgent[CompetitorData, PositionOutput](
        config=AgentConfig(client=client, model="gpt-5.5", system_prompt_generator=analyst_prompt)
    )
