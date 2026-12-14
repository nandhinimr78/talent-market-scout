
from typing import TypedDict, Optional


class AgentState(TypedDict):
    # Hiring request
    role: str
    location: str
    seniority: Optional[str]
    remote_type: Optional[str]
    currency: str

    # Human clarification
    clarification_needed: bool
    clarification_answers: Optional[str]

    # Search workflow
    search_plan: Optional[dict]
    postings: list
    retry_count: int

    # Analysis and final output
    analysis: Optional[dict]
    final_brief: Optional[dict]

    # Run information
    messages: list
    error: Optional[str]
