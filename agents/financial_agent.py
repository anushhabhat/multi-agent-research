from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from state import AgentState

#llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

PROMPT = """
You are a senior financial analyst. Based on the research data below, extract and
analyze all available financial information for {company}.

Structure your response under these headings:
1. Revenue & Profitability (revenue, net profit, margins)
2. Growth Metrics (YoY growth, guidance)
3. Key Financial Ratios (P/E, debt-to-equity, ROE, ROA if available)
4. Cash Flow & Dividends
5. Valuation & Market Position
6. Analyst Outlook

If a metric is not mentioned, say "Not available in sources" — do not fabricate numbers.

Research Data:
{research}

Document Summary:
{documents}
"""

def financial_agent(state: AgentState) -> AgentState:
    company = state["company"]
    print(f"[Financial Agent] Analyzing financials for: {company}")

    prompt = PromptTemplate(
        input_variables=["company", "research", "documents"],
        template=PROMPT
    )
    chain = prompt | llm
    result = chain.invoke({
        "company": company,
        "research": state.get("research", ""),
        "documents": state.get("documents", "")
    })

    print(f"[Financial Agent] Done.")
    return {**state, "financials": result.content}