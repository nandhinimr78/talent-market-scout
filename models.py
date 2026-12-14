from pydantic import BaseModel
from typing import List, Literal, Optional


class MarketInsight(BaseModel):
    finding: str
    confidence: Literal["High", "Medium", "Low"]
    postings_count: int
    reason: str


class MarketBrief(BaseModel):
    summary: str
    insights: List[MarketInsight]

    recommended_title: str
    salary_band: str
    average_salary: Optional[float]
    top_skills: List[str]

    hiring_outlook: Literal[
        "Favourable",
        "Competitive",
        "Hard to fill"
    ]

    outlook_reason: str
    run_notes: List[str]