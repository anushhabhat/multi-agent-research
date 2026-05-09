from typing import TypedDict, Optional

class AgentState(TypedDict):
    company: str
    research: Optional[str]
    documents: Optional[str]
    financials: Optional[str]
    risks: Optional[str]
    report: Optional[str]
    error: Optional[str]
    critic_verdict: Optional[str]
    critic_gaps: Optional[str]
    critic_suggestions: Optional[str]
    iterations: Optional[int]