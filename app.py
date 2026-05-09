import streamlit as st
from graph import build_graph

st.set_page_config(page_title="AI Financial Research", page_icon="📊", layout="wide")
st.title("Multi-Agent Financial Research System")
st.caption("Powered by LangGraph • 6 AI agents with self-reflection loop")

company = st.text_input(
    "Enter a company name",
    placeholder="e.g. Infosys, HDFC Bank, Reliance Industries, Apple"
)

if st.button("Run Research", type="primary", disabled=not company):
    graph = build_graph()

    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("Agent Progress")
        status = {
            "Research Agent":  st.empty(),
            "Document Agent":  st.empty(),
            "Financial Agent": st.empty(),
            "Risk Agent":      st.empty(),
            "Report Agent":    st.empty(),
            "Critic Agent":    st.empty(),
        }
        for label, slot in status.items():
            slot.markdown(f"⬜ {label}")

        iteration_box = st.empty()

    with col2:
        report_box = st.empty()
        report_box.info("Agents are working...")

    agent_map = {
        "research_agent":  "Research Agent",
        "document_agent":  "Document Agent",
        "financial_agent": "Financial Agent",
        "risk_agent":      "Risk Agent",
        "report_agent":    "Report Agent",
        "critic_agent":    "Critic Agent",
    }

    state = {
        "company": company,
        "research": None, "documents": None,
        "financials": None, "risks": None,
        "report": None, "error": None,
        "critic_verdict": None, "critic_gaps": None,
        "critic_suggestions": None, "iterations": 0
    }

    final_state = state
    for step in graph.stream(state):
        for node_name in step:
            label = agent_map.get(node_name, node_name)
            current_state = step[node_name]

            if node_name == "critic_agent":
                verdict = current_state.get("critic_verdict", "")
                iterations = current_state.get("iterations", 0)
                icon = "✅" if verdict == "APPROVED" else "🔄"
                status[label].markdown(f"{icon} {label} — **{verdict}**")
                if verdict == "NEEDS_REVISION":
                    iteration_box.warning(
                        f"Iteration {iterations}/{2} — Gaps: "
                        f"{current_state.get('critic_gaps', '')}"
                    )
                    # reset agent statuses for next round
                    for l, slot in status.items():
                        if l != "Critic Agent":
                            slot.markdown(f"⬜ {l}")
                else:
                    iteration_box.success(
                        f"Brief approved in {iterations} iteration(s)"
                    )
            else:
                status[label].markdown(f"✅ {label}")

            final_state = current_state

    with col2:
        if final_state.get("report"):
            report_box.empty()
            st.markdown(final_state["report"])

            verdict = final_state.get("critic_verdict", "")
            gaps = final_state.get("critic_gaps", "")
            col_v, col_g = st.columns(2)
            with col_v:
                if verdict == "APPROVED":
                    st.success(f"Critic verdict: {verdict}")
                else:
                    st.warning(f"Critic verdict: {verdict} (max iterations reached)")
            with col_g:
                if gaps and gaps != "None":
                    st.info(f"Known gaps: {gaps}")

            with st.expander("Research data"):
                st.text(final_state.get("research", ""))
            with st.expander("Document summary"):
                st.markdown(final_state.get("documents", ""))
            with st.expander("Financial analysis"):
                st.markdown(final_state.get("financials", ""))
            with st.expander("Risk assessment"):
                st.markdown(final_state.get("risks", ""))
        else:
            report_box.error("Something went wrong. Check terminal for errors.")