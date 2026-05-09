from langgraph.graph import StateGraph, END
from state import AgentState
from agents.research_agent import research_agent
from agents.document_agent import document_agent
from agents.financial_agent import financial_agent
from agents.risk_agent import risk_agent
from agents.report_agent import report_agent
from agents.critic_agent import critic_agent

MAX_ITERATIONS = 2

def should_continue(state: AgentState) -> str:
    verdict = state.get("critic_verdict", "APPROVED")
    iterations = state.get("iterations", 0)

    if verdict == "APPROVED" or iterations >= MAX_ITERATIONS:
        print(f"[Router] Verdict: {verdict} | Iterations: {iterations} → END")
        return "end"
    else:
        print(f"[Router] Verdict: {verdict} | Iterations: {iterations} → retry")
        return "retry"

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("research_agent", research_agent)
    graph.add_node("document_agent", document_agent)
    graph.add_node("financial_agent", financial_agent)
    graph.add_node("risk_agent", risk_agent)
    graph.add_node("report_agent", report_agent)
    graph.add_node("critic_agent", critic_agent)

    graph.set_entry_point("research_agent")
    graph.add_edge("research_agent", "document_agent")
    graph.add_edge("document_agent", "financial_agent")
    graph.add_edge("financial_agent", "risk_agent")
    graph.add_edge("risk_agent", "report_agent")
    graph.add_edge("report_agent", "critic_agent")

    graph.add_conditional_edges(
        "critic_agent",
        should_continue,
        {
            "end": END,
            "retry": "research_agent"
        }
    )

    return graph.compile()