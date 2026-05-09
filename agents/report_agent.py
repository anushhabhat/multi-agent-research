from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from state import AgentState

#llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

PROMPT = """
You are a senior investment analyst writing a formal research brief.
Synthesise all findings about {company} into a professional investment brief.

Structure:
# {company} — Investment Research Brief

## Executive Summary (3-4 sentences max)

## Company Overview

## Financial Analysis

## Risk Assessment

## Investment Verdict
Choose one: STRONG BUY / BUY / HOLD / SELL / STRONG SELL
Provide a 2-3 sentence justification grounded in the data.

## Key Metrics Snapshot
Present as a simple table: Metric | Value | Assessment

---
Company Overview:
{documents}

Financial Analysis:
{financials}

Risk Assessment:
{risks}

Write in a professional tone. Do not fabricate data. Flag any gaps.
"""

def report_agent(state: AgentState) -> AgentState:
    company = state["company"]
    print(f"[Report Agent] Writing investment brief for: {company}")

    prompt = PromptTemplate(
        input_variables=["company", "documents", "financials", "risks"],
        template=PROMPT
    )
    chain = prompt | llm
    result = chain.invoke({
        "company": company,
        "documents": state.get("documents", ""),
        "financials": state.get("financials", ""),
        "risks": state.get("risks", "")
    })

    print(f"[Report Agent] Done.")
    return {**state, "report": result.content}