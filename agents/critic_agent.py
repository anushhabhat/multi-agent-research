from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from state import AgentState

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

PROMPT = """
You are a senior investment committee reviewer. You have received a research brief
about {company}. Your job is to decide if the brief is good enough to present
to clients, or if it needs more research.

Evaluate the brief on:
1. Are key financial metrics present (revenue, profit, growth)?
2. Is the risk assessment specific (not vague)?
3. Is the investment verdict justified with data?
4. Are there obvious gaps or unanswered questions?

Brief to review:
{report}

Respond in EXACTLY this format, no extra text:
VERDICT: <APPROVED or NEEDS_REVISION>
GAPS: <one sentence describing what is missing, or 'None' if approved>
SUGGESTIONS: <one sentence on what to research next, or 'None' if approved>
"""

def critic_agent(state: AgentState) -> AgentState:
    company = state["company"]
    print(f"[Critic Agent] Reviewing brief for: {company}")

    prompt = PromptTemplate(
        input_variables=["company", "report"],
        template=PROMPT
    )
    chain = prompt | llm
    result = chain.invoke({
        "company": company,
        "report": state.get("report", "")
    })

    output = result.content.strip()
    print(f"[Critic Agent] Decision:\n{output}")

    verdict = "APPROVED"
    gaps = "None"
    suggestions = "None"

    for line in output.splitlines():
        if line.startswith("VERDICT:"):
            verdict = line.replace("VERDICT:", "").strip()
        elif line.startswith("GAPS:"):
            gaps = line.replace("GAPS:", "").strip()
        elif line.startswith("SUGGESTIONS:"):
            suggestions = line.replace("SUGGESTIONS:", "").strip()

    iterations = state.get("iterations", 0) + 1

    return {
        **state,
        "critic_verdict": verdict,
        "critic_gaps": gaps,
        "critic_suggestions": suggestions,
        "iterations": iterations
    }