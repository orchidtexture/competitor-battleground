from pydantic import Field
from atomic_agents import BaseIOSchema

class CompetitorData(BaseIOSchema):
    """
    Competitor data schema
    """
    name: str = Field(..., description="Name of the company")
    content: str = Field(..., description="The full text content of the competitor profile")

class FilterOutput(BaseIOSchema):
    """
    Filter output schema
    """
    is_direct_competitor: bool = Field(..., description="Whether this company competes for the same budget/outcome as the user's company")
    reasoning: str = Field(..., description="A 1-sentence critical justification for inclusion or exclusion")

class PositionOutput(BaseIOSchema):
    """
    Position output schema
    """
    company_name: str
    x_axis_score: float = Field(..., description="Strategic Autonomy (0-10): From 'Raw Data' to 'Autonomous Strategy Synthesis'")
    y_axis_score: float = Field(..., description="Contextual Density (0-10): From 'Global Keyword Noise' to 'High-Fidelity Local Signal'")
    differentiator: str = Field(..., description="The 'Unfair Advantage' regarding speed or precision")
