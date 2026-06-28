from pydantic import BaseModel, Field
from typing import List

class CompetitorResearchSchema(BaseModel):
    """
    Data validation schema for the final market research output.
    Ensures structured JSON responses from the Agent.
    """
    target_product: str = Field(
        description="The primary product or topic requested for research."
    )
    competitors_found: List[str] = Field(
        default=[],
        description="List of top competitor brands or products identified in the market."
    )
    price_comparison_summary: str = Field(
        description="Detailed analysis of pricing strategy across found competitors."
    )
    key_features_analysis: str = Field(
        description="A synthesis of critical feature differences, technical specifications, or advantages."
    )