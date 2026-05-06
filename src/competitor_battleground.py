import os
import glob
from typing import List
from pydantic import Field
from instructor import from_openai
from openai import OpenAI
from atomic_agents import AtomicAgent, AgentConfig, BaseIOSchema
from atomic_agents.context import SystemPromptGenerator
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# 1. Define the Data Contracts (Schemas)
class CompetitorData(BaseIOSchema):
    name: str = Field(..., description="Name of the company")
    content: str = Field(..., description="The full text content of the competitor profile")

class FilterOutput(BaseIOSchema):
    is_direct_competitor: bool = Field(..., description="Whether this company competes for the same budget/outcome as the user's company")
    reasoning: str = Field(..., description="A 1-sentence critical justification for inclusion or exclusion")

class PositionOutput(BaseIOSchema):
    company_name: str
    x_axis_score: float = Field(..., description="Strategic Depth (0-10): Ability to turn raw signals into execution-ready strategy")
    y_axis_score: float = Field(..., description="Market Maturity (0-10): Brand recognition and established customer base")
    differentiator: str = Field(..., description="The 'Unfair Advantage' or lack thereof")

# Get configuration from environment
API_KEY = os.getenv("OPENAI_API_KEY")
OUR_COMPANY_FILENAME = os.getenv("OUR_COMPANY_FILENAME")

if not API_KEY or API_KEY == "your_openai_api_key_here":
    raise ValueError("OPENAI_API_KEY is not set. Please create a .env file and add your key.")

# Initialize Clients
client = from_openai(OpenAI(api_key=API_KEY))

# 4. The Execution Loop
def process_competitors(directory_path: str):
    # 1. Load our company's profile to use as a reference
    our_company_path = os.path.join(directory_path, OUR_COMPANY_FILENAME)
    if not os.path.exists(our_company_path):
        raise FileNotFoundError(f"Our company profile '{OUR_COMPANY_FILENAME}' not found in '{directory_path}'")
    with open(our_company_path, 'r') as f:
        our_company_content = f.read()

    # 2. Setup the Gatekeeper Agent (Filtering) with dynamic context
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

    gatekeeper = AtomicAgent[CompetitorData, FilterOutput](
        config=AgentConfig(client=client, model="gpt-5.5-mini", system_prompt_generator=gatekeeper_prompt)
    )

    # 3. Setup the Analyst Agent (Positioning)
    analyst_prompt = SystemPromptGenerator(
        background=["You are a seasoned Venture Capitalist. You evaluate startups for venture-backable status."],
        steps=[
            "Analyze the competitor's feature set and GTM strategy.",
            "Assign an X-coordinate (0-10) for 'Strategic Depth': 0 is a raw list, 10 is a fully autonomous agentic strategy.",
            "Assign a Y-coordinate (0-10) for 'Market Maturity': 0 is stealth/unproven, 10 is a market leader like Salesforce."
        ]
    )
    analyst = AtomicAgent[CompetitorData, PositionOutput](
        config=AgentConfig(client=client, model="gpt-5.5-mini", system_prompt_generator=analyst_prompt)
    )

    # 4. The Execution Loop
    all_files = glob.glob(f"{directory_path}/*.md")
    competitor_files = [f for f in all_files if os.path.basename(f) != OUR_COMPANY_FILENAME]
    competitors_for_chart = []

    print(f"--- Agent's Competitive Audit ---")
    
    for file_path in competitor_files:
        with open(file_path, 'r') as f:
            content = f.read()
            name = os.path.basename(file_path).replace(".md", "")
            
            # Step 1: Filter
            decision = gatekeeper.run(CompetitorData(name=name, content=content))
            
            if decision.is_direct_competitor:
                print(f"[KEEP] {name}: {decision.reasoning}")
                # Step 2: Position
                stats = analyst.run(CompetitorData(name=name, content=content))
                competitors_for_chart.append(stats)
            else:
                print(f"[REJECT] {name}: {decision.reasoning}")

    return competitors_for_chart

# Example Usage:
# results = process_competitors("./competitor_profiles")
# for r in results:
#     print(f"{r.company_name} -> X: {r.x_axis_score}, Y: {r.y_axis_score} | {r.differentiator}")