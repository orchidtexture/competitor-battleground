import os
from typing import List, Tuple

from atomic_agents import AtomicAgent, AgentConfig, BaseIOSchema
from atomic_agents.context import SystemPromptGenerator
from pydantic import Field

from schemas import PositionOutput

# --- Schemas for the Strategist Agent ---

class StrategicAnalysisInput(BaseIOSchema):
    """Input for the Strategist Agent, containing all analysis results."""
    our_company_profile: str
    analyzed_competitors: List[PositionOutput]
    rejected_competitors: List[Tuple[str, str]]  # List of (name, reason)

class StrategicAnalysisOutput(BaseIOSchema):
    """Structured output for the final strategic analysis."""
    executive_summary: str = Field(..., description="A high-level executive summary of the competitive landscape and our position within it.")
    key_opportunities: List[str] = Field(..., description="Identify 2-3 specific, actionable opportunities for our company based on gaps in the market or competitor weaknesses.")
    key_threats: List[str] = Field(..., description="Identify the 2-3 most significant threats posed by direct competitors, considering their differentiators and market position.")
    recommendations: List[str] = Field(..., description="Provide a list of concrete, actionable recommendations for our company to improve its market position (e.g., product roadmap adjustments, GTM strategy changes).")

def generate_report(
    analysis_results: List[PositionOutput],
    rejected_competitors: List[Tuple[str, str]],
    our_company_profile: str,
    client,  # Pass the OpenAI client
    output_dir: str,
    axis_config: dict
):
    """Generates a comprehensive markdown report of the analysis."""
    report_path = os.path.join(output_dir, "analysis_report.md")
    plot_filename = "competitive_landscape.png"
    
    x_name = axis_config['x_axis']['name']
    y_name = axis_config['y_axis']['name']

    print("🧠 Running strategic analysis...")

    # 1. Setup and run the Strategist Agent
    strategist_prompt = SystemPromptGenerator(
        background=[
            "You are a top-tier management consultant from a firm like McKinsey or BCG, specializing in corporate strategy and competitive intelligence.",
            "Your client has just completed a competitive analysis and needs you to synthesize the findings into a high-level strategic brief."
        ],
        steps=[
            "Review the client's own company profile to understand their mission and position.",
            f"Analyze the list of direct competitors, their scores ({x_name} vs. {y_name}), and their key differentiators.",
            "Consider the companies that were reviewed but rejected as non-competitors; their existence may still inform market trends.",
            "Synthesize all this information to produce a concise, actionable strategic overview."
        ],
        output_instructions=["Provide sharp, executive-level insights. Avoid fluff and focus on what truly matters for strategic decision-making."]
    )

    strategist_agent = AtomicAgent[StrategicAnalysisInput, StrategicAnalysisOutput](
        config=AgentConfig(client=client, model="gpt-5.4-mini", system_prompt_generator=strategist_prompt)
    )

    strategic_input = StrategicAnalysisInput(
        our_company_profile=our_company_profile,
        analyzed_competitors=analysis_results,
        rejected_competitors=rejected_competitors
    )
    strategic_analysis = strategist_agent.run(strategic_input)

    print(f"📝 Generating analysis report at {report_path}...")

    # 2. Write the markdown report
    try:
        with open(report_path, 'w') as f:
            f.write("# Competitive Battleground Analysis\n\n")
            
            f.write("## 🧠 Strategic Overview & Recommendations\n\n")
            f.write(f"**Executive Summary:** {strategic_analysis.executive_summary}\n\n")
            f.write("### Key Opportunities\n")
            for item in strategic_analysis.key_opportunities:
                f.write(f"- {item}\n")
            f.write("\n### Key Threats\n")
            for item in strategic_analysis.key_threats:
                f.write(f"- {item}\n")
            f.write("\n### Actionable Recommendations\n")
            for item in strategic_analysis.recommendations:
                f.write(f"- {item}\n")
            
            f.write("\n## 🗺️ Competitive Landscape\n\n")
            f.write(f"![Competitive Landscape](./{plot_filename})\n\n")
            
            f.write("## 📊 Detailed Analysis (Direct Competitors)\n\n")
            for result in analysis_results:
                f.write("---\n\n")
                f.write(f"### {result.company_name}\n\n")
                f.write(f"- **{x_name} (X-axis):** {result.x_axis_score}\n")
                f.write(f"- **{y_name} (Y-axis):** {result.y_axis_score}\n")
                f.write(f"- **Key Differentiator:** {result.differentiator}\n\n")

            f.write("## ❌ Excluded Companies (Not Direct Competitors)\n\n")
            for name, reason in rejected_competitors:
                f.write(f"- **{name}:** {reason}\n")

        print(f"✅ Report saved successfully to {report_path}")
    except Exception as e:
        print(f"❌ Failed to generate report: {e}")