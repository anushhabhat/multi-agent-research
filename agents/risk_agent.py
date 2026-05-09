from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from state import AgentState

#llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

PROMPT = """
You are a risk analyst specializing in banking and financial sector due diligence.
Analyze all available information about {company} and identify risks.

Structure your response under:
1. Regulatory & Compliance Risks
2. Market & Competitive Risks
3. Financial Risks (leverage, liquidity, credit exposure)
4. Operational Risks
5. Geopolitical & Macro Risks
6. ESG & Reputational Risks
7. Overall Risk Rating: Low / Medium / High (with one-line justification)

Research:
{research}

Financials:
{financials}

Be specific. Vague risks are useless. If no data is available for a category, say so.
"""

def risk_agent(state: AgentState) -> AgentState:
    company = state["company"]
    print(f"[Risk Agent] Assessing risks for: {company}")

    prompt = PromptTemplate(
        input_variables=["company", "research", "financials"],
        template=PROMPT
    )
    chain = prompt | llm
    result = chain.invoke({
        "company": company,
        "research": state.get("research", ""),
        "financials": state.get("financials", "")
    })

    print(f"[Risk Agent] Done.")
    return {**state, "risks": result.content}