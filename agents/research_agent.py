from dotenv import load_dotenv
load_dotenv()

from langchain_community.tools.tavily_search import TavilySearchResults
from state import AgentState

search = TavilySearchResults(max_results=3)  # reduced from 5

def research_agent(state: AgentState) -> AgentState:
    company = state["company"]
    print(f"[Research Agent] Searching for: {company}")

    queries = [
        f"{company} company overview business model 2024",
        f"{company} latest financial results earnings 2024",
    ]

    all_results = []
    for query in queries:
        try:
            results = search.invoke(query)
            for r in results:
                # trim each result to 800 chars to stay within limits
                content = r['content'][:800]
                all_results.append(f"Source: {r['url']}\n{content}")
        except Exception as e:
            all_results.append(f"Search error for '{query}': {e}")

    combined = "\n\n---\n\n".join(all_results)
    print(f"[Research Agent] Done. {len(all_results)} results collected.")
    return {**state, "research": combined}