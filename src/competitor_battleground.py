import os
import glob
import datetime
from typing import List, Tuple
from instructor import from_openai
from openai import OpenAI
from atomic_agents import AtomicAgent, AgentConfig
from atomic_agents.context import SystemPromptGenerator
import typer
from dotenv import load_dotenv
from plotter import plot_quadrant_chart
from schemas import CompetitorData, FilterOutput, PositionOutput
from reporter import generate_report

# Load environment variables from .env file
load_dotenv()

# Get configuration from environment
API_KEY = os.getenv("OPENAI_API_KEY")
OUR_COMPANY_FILENAME = os.getenv("OUR_COMPANY_FILENAME")

if not API_KEY or API_KEY == "your_openai_api_key_here":
    raise ValueError("OPENAI_API_KEY is not set. Please create a .env file and add your key.")

# Initialize Clients
client = from_openai(OpenAI(api_key=API_KEY))

def main(
    directory_path: str = typer.Argument(
        ...,
        help="The path to the directory containing competitor markdown files.",
        exists=True,
        file_okay=False,
        dir_okay=True,
        readable=True,
    ),
    output_dir: str = typer.Option(
        None,
        "--output-dir", "-o",
        help="The directory to save the output. Defaults to results/run_<timestamp>"
    )
):
    """
    Runs an AI-powered competitive analysis on markdown files in a directory.
    """
    if output_dir is None:
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        output_dir = os.path.join("results", f"run_{timestamp}")

    print(f"🚀 Starting Competitive Battleground Analysis (Output: {output_dir})...")
    # 1. Load our company's profile to use as a reference
    print(f"🔍 Loading our company profile: {OUR_COMPANY_FILENAME}")
    try:
        our_company_path = os.path.join(directory_path, OUR_COMPANY_FILENAME)
        with open(our_company_path, 'r') as f:
            our_company_content = f.read()
        print("✅ Our company profile loaded successfully.")
    except FileNotFoundError:
        print(f"❌ Error: Our company profile '{OUR_COMPANY_FILENAME}' not found in '{directory_path}'")
        raise typer.Exit(code=1)
        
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
        config=AgentConfig(client=client, model="gpt-5.4-mini", system_prompt_generator=gatekeeper_prompt)
    )

    # 3. Setup the Analyst Agent (Positioning)
    analyst_prompt = SystemPromptGenerator(
        background=[
            "You are a high-status Venture Capitalist specializing in deep-tech and agentic systems.",
            "You have zero tolerance for 'AI-wrappers' and generic scrapers.",
            "You evaluate startups based on their ability to find and synthesize 'Dark Matter' data that incumbents cannot see."
        ],
        steps=[
            "1. Evaluate Strategic Autonomy (X-axis, 0-10):",
            "   - 0: Raw data provision (User does all the thinking/drafting).",
            "   - 5: Template generation (AI provides a generic draft).",
            "   - 10: Fully synthesized strategy (The agent identifies the 'Why', 'Who', and 'How' and delivers a ready-to-execute brief in the user's workflow).",
            
            "2. Evaluate Contextual Density (Y-axis, 0-10):",
            "   - 0-3: Surface Scraping (Keywords, LinkedIn headlines, public job boards).",
            "   - 4-6: Signal Detection (Monitoring specific channels for 'Money in Motion' like funding or hiring).",
            "   - 7-10: Relational Synthesis (Correlating multiple unstructured signals—e.g., funding + leadership churn + local PR—to identify a 'Window of Chaos' or a 'Capitalized Execution Risk').",
            
            "3. Critical Moat Analysis: Does the competitor rely on a proprietary data flywheel (RLHF) or just a clever prompt over a public database?"
        ],
        output_instructions=[
            "Be direct and critical. If a competitor just provides a list of people, their Density is a 3 at best.",
            "If their UX requires a dashboard login, their Autonomy cannot exceed a 6."
        ]
    )
    analyst = AtomicAgent[CompetitorData, PositionOutput](
        config=AgentConfig(client=client, model="gpt-5.4-mini", system_prompt_generator=analyst_prompt)
    )

    # 4. The Execution Loop
    all_files = glob.glob(f"{directory_path}/*.md")
    competitor_files = [
        f for f in all_files if os.path.basename(f) != OUR_COMPANY_FILENAME and os.path.basename(f) != 'template.md'
    ]
    competitors_for_chart = []
    rejected_competitors: List[Tuple[str, str]] = []
    
    # Analyze our own company to add it to the chart
    print("\n----------------------------------\nProcessing our own company for baseline...")
    our_company_name = os.path.basename(our_company_path).replace(".md", "")
    our_company_stats = analyst.run(CompetitorData(name=our_company_name, content=our_company_content))
    competitors_for_chart.append(our_company_stats)
    print(f"- Analysis complete for {our_company_name}.")

    print(f"📂 Found {len(competitor_files)} competitor files to analyze.")
    print(f"\n--- Agent's Competitive Audit ---")
    
    for file_path in competitor_files:
        with open(file_path, 'r') as f:
            content = f.read()
            name = os.path.basename(file_path).replace(".md", "")
            
            print(f"\n----------------------------------\nProcessing: {name}.md")
            
            # Step 1: Filter
            print("- Sending to Gatekeeper for filtering...")
            decision = gatekeeper.run(CompetitorData(name=name, content=content))
            
            if decision.is_direct_competitor:
                print(f"[KEEP] {name}: {decision.reasoning}")
                # Step 2: Position
                print("- Sending to Analyst for positioning...")
                stats = analyst.run(CompetitorData(name=name, content=content))
                competitors_for_chart.append(stats)
                print(f"- Analysis complete for {name}.")
            else:
                print(f"[REJECT] {name}: {decision.reasoning}")
                rejected_competitors.append((name, decision.reasoning))

    print("\n\n--- ✅ Analysis Complete ---")
    print("Final Positioning Results:")
    for r in competitors_for_chart:
        print(f"- {r.company_name:<25} | X (Strategic Autonomy): {r.x_axis_score:<4} | Y (Context Density): {r.y_axis_score:<4} | Differentiator: {r.differentiator}")
        
    # 5. Plot the results
    if competitors_for_chart:
        plot_quadrant_chart(competitors_for_chart, output_dir)
        
    # 6. Generate the final report
    generate_report(
        analysis_results=competitors_for_chart,
        rejected_competitors=rejected_competitors,
        our_company_profile=our_company_content,
        client=client,
        output_dir=output_dir
    )

if __name__ == "__main__":
    typer.run(main)