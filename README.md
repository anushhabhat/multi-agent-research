# Multi-Agent Financial Research System

An autonomous AI system that researches any company and produces a professional investment brief — powered by 6 specialized AI agents orchestrated with LangGraph. Features a self-reflection loop where a critic agent reviews output quality and routes the pipeline back for additional research if needed.

![Python](https://img.shields.io/badge/Python-3.10+-blue) ![LangGraph](https://img.shields.io/badge/LangGraph-latest-green) ![Groq](https://img.shields.io/badge/Groq-LLaMA_3.3_70b-orange) ![Streamlit](https://img.shields.io/badge/Streamlit-latest-red) ![License](https://img.shields.io/badge/License-MIT-yellow)

---

## Demo

Type a company name → watch 6 agents work in real time → receive a structured investment brief with financial analysis, risk assessment, and an investment verdict.

**Try it with:** Infosys, HDFC Bank, Reliance Industries, Apple, JPMorgan

---

## How It Works

### Agent Pipeline

```
research_agent → document_agent → financial_agent → risk_agent → report_agent → critic_agent
                                                                                      │
                                                                              APPROVED → END
                                                                         NEEDS_REVISION → research_agent (retry)
```

### The 6 Agents

| Agent | Role | Tools |
|---|---|---|
| Research Agent | Searches the web for latest news, financials, and announcements | Tavily Search API |
| Document Agent | Fetches and structures company background from external sources | Wikipedia API |
| Financial Agent | Extracts revenue, profit, ratios, growth metrics, and analyst outlook | LLM reasoning over research |
| Risk Agent | Identifies regulatory, market, financial, operational, and ESG risks | LLM reasoning over all data |
| Report Agent | Synthesises all findings into a structured investment brief | LLM synthesis |
| Critic Agent | Reviews the brief for completeness — approves or routes back for revision | LLM evaluation |

### What Makes This Genuinely Agentic

Most "multi-agent" demos are just sequential LLM calls. This system has:

- **Conditional routing** — the Critic Agent makes an autonomous decision after every report: approve it or reject it and send the pipeline back
- **Self-reflection loop** — if the brief has gaps, all agents re-run with awareness of what was missing, producing a better second draft
- **Shared typed state** — all agents read from and write to a single `AgentState` TypedDict, managed by LangGraph across the entire graph
- **Max iteration guard** — the system caps retries at 2 to prevent infinite loops, a production-grade consideration
- **Tool use** — the Research Agent autonomously calls the Tavily Search API; it is not just prompted to pretend

---

## Architecture

```
┌─────────────────────────────────────────────────────┐
│                    AgentState                        │
│  company │ research │ documents │ financials │ risks │
│  report  │ critic_verdict │ critic_gaps │ iterations │
└─────────────────────────────────────────────────────┘
           ↑ every agent reads from and writes to this

LangGraph StateGraph manages node execution and routing
```

---

## Tech Stack

| Layer | Tool | Why |
|---|---|---|
| Agent orchestration | LangGraph | Stateful graph execution, conditional routing, cycles |
| LLM | Groq LLaMA 3.3 70b | Fast inference, large context, free tier |
| Web search tool | Tavily Search API | Real-time web search designed for LLM agents |
| Document retrieval | Wikipedia REST API | Instant structured company data, no setup |
| UI | Streamlit | Live agent progress display, expandable sections |

---

## Project Structure

```
multi-agent-research/
├── app.py                     # Streamlit UI with live agent progress
├── graph.py                   # LangGraph graph definition and routing logic
├── state.py                   # Shared AgentState TypedDict
├── agents/
│   ├── __init__.py
│   ├── research_agent.py      # Web search via Tavily
│   ├── document_agent.py      # Company background via Wikipedia
│   ├── financial_agent.py     # Financial metrics extraction
│   ├── risk_agent.py          # Risk assessment across 6 categories
│   ├── report_agent.py        # Investment brief synthesis
│   └── critic_agent.py        # Quality review and routing decision
├── requirements.txt
└── .env                       # API keys (never committed)
```

---

## Getting Started

### Prerequisites

- Python 3.10+
- Free [Groq API key](https://console.groq.com) — no credit card needed
- Free [Tavily API key](https://app.tavily.com) — no credit card needed

### Installation

```bash
git clone https://github.com/YOUR_USERNAME/multi-agent-research.git
cd multi-agent-research

python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

pip install -r requirements.txt
```

### Configuration

Create a `.env` file in the project root:

```
GROQ_API_KEY=your-groq-key-here
TAVILY_API_KEY=your-tavily-key-here
```

### Run

```bash
streamlit run app.py
```

Open http://localhost:8501, type a company name, and click **Run Research**.

---

## Key Concepts Demonstrated

- **LangGraph state machines** — nodes, edges, conditional edges, and cycles in a compiled graph
- **Agentic reasoning** — the Critic Agent makes an autonomous pass/fail decision that controls graph routing
- **Self-reflection loops** — the system evaluates its own output and iterates, a hallmark of advanced agent design
- **Tool use** — autonomous external API calls triggered by agent logic, not hardcoded
- **Typed shared state** — `TypedDict` enforces a strict schema across all agents, preventing silent failures
- **Production-grade guards** — max iteration limits, graceful error handling, verdict parsing

---

## Output Structure

Every research run produces:

```
# Company — Investment Research Brief

## Executive Summary
## Company Overview
## Financial Analysis
## Risk Assessment
## Investment Verdict       ← STRONG BUY / BUY / HOLD / SELL / STRONG SELL
## Key Metrics Snapshot     ← formatted table
```

Plus expandable sections for raw research, document summary, financials, and risk data.

---

## Limitations & Future Improvements

- [ ] Parallel agent execution — research and document agents can run concurrently using LangGraph's parallel branches, cutting runtime in half
- [ ] Persistent memory — remember previously researched companies across sessions using a vector store
- [ ] PDF export — download the investment brief as a formatted PDF
- [ ] Structured data integration — pull live stock prices and financials from Yahoo Finance API
- [ ] Confidence scoring — attach a data confidence score to each section of the brief
- [ ] Human-in-the-loop — add a step where the user can add context before the report agent runs

---

## License

MIT
