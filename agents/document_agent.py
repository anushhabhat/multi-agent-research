from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from state import AgentState
import urllib.request

#llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

def fetch_wiki(company: str) -> str:
    try:
        name = company.strip().replace(" ", "_")
        url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{name}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=8) as r:
            import json
            data = json.loads(r.read())
            return data.get("extract", "No Wikipedia summary found.")
    except Exception as e:
        return f"Could not fetch Wikipedia data: {e}"

PROMPT = """
You are a financial analyst. Using the document below, extract:
1. Business description and main products/services
2. Key markets and geographies
3. Major subsidiaries or business segments
4. Founding history and leadership

Document:
{document}

Company: {company}

Provide a structured summary under clear headings.
"""

def document_agent(state: AgentState) -> AgentState:
    company = state["company"]
    print(f"[Document Agent] Fetching documents for: {company}")

    wiki_text = fetch_wiki(company)

    prompt = PromptTemplate(
        input_variables=["document", "company"],
        template=PROMPT
    )
    chain = prompt | llm
    result = chain.invoke({"document": wiki_text, "company": company})

    print(f"[Document Agent] Done.")
    return {**state, "documents": result.content}