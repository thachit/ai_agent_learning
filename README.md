# AI Agent Learning Journey

A 6-week practical repository for learning about **AI Agents**, from basic to advanced concepts, including popular frameworks such as OpenAI Agents SDK, CrewAI, LangGraph, Autogen, and MCP.

Course: https://www.udemy.com/share/10dasB3@AwLOI8WzCopEqS0BoKOut3tfANOpzaXX9049toZ5CUwQEpJ0InNzcJJBUCZINn8G/

---

## Project Structure

```text
first_ai_agent/
├── models_list.py          # Model list and LLM configurations
├── exercise/               # General exercises
├── week_1/                 # Basic AI Agent
├── week_2/                 # OpenAI Agents SDK
├── week_3/                 # CrewAI
├── week_4/                 # LangGraph
├── week_5/                 # Autogen
└── week_6/                 # MCP
```

---

## Requirements

* Python `>=3.13, <3.14`
* [uv](https://github.com/astral-sh/uv) (package manager)

### Installation

```bash
uv sync
```

### Environment Variables

Create a `.env` file in the root directory with the following variables:

```env
OPENAI_API_KEY=...
ANTHROPIC_API_KEY=...
GOOGLE_API_KEY=...
SERPER_API_KEY=...
SENDGRID_API_KEY=...
PUSHOVER_USER=...
PUSHOVER_TOKEN=...
```

---

## Week 1 – Basic AI Agent

> Getting started with the OpenAI API, multi-model execution, Gradio, and basic tool calling.

| File | Description |
|------|-------------|
| `lab_1.py` | Calls the OpenAI API to generate difficult IQ questions and automatically answer them. |
| `lab_2.py` | Compares answers from multiple LLMs: GPT-5, Claude, Gemini, and Ollama (llama3.2); uses a judge agent to score and rank them. |
| `lab_3.py` | A Gradio chatbot role-playing as **"Ed Donner"** using a PDF resume; integrates Gemini to evaluate and auto-retry poor-quality answers. |
| `lab_4.py` | A role-playing chatbot with **tool calling**: records user information and unknown questions; sends push notifications via Pushover. |
| `exercise.py` | Agents SDK exercise: a weather agent featuring error handling. |

### Skills Learned
* Basic OpenAI API calling (chat completions).
* Running multiple LLMs in parallel and comparing results.
* Building chatbots with Gradio.
* Structured output using Pydantic.
* Tool calling with OpenAI.

---

## Week 2 – OpenAI Agents SDK

> A deep dive into the OpenAI Agents SDK: tools, handoffs, guardrails, and automated research pipelines.

### Lab 1 – Hello Agent

`lab_1.py` — A simple "Jokester" agent demonstrating tracing.

### Lab 2 – Multi-Agent Sales Workflow

`lab_2.py` — An automated sales pipeline utilizing multiple agents:
* 3 **Sales Agents** with distinct styles (GPT-5.4, Gemini Flash, Ollama llama3.2) functioning as tools.
* **Subject Agent** and **HTML Agent** for creating email content.
* **Sales Manager** → handoff → **Email Manager** for sending emails via SendGrid.

### Lab 3 – Guardrails & Modular Tools

`lab_3/` — An extension of Lab 2 featuring:
* **Input Guardrail**: Blocks messages containing user names.
* **StopAtTools**: Halts the pipeline after a specific agent executes.
* Separation of tools into an independent package.

### Lab 4 – Research Pipeline

`lab_4/` — A pipeline for research and report synthesis:
* **Planner Agent**: Plans up to 20 search queries (`WebSearchPlan`).
* **Search Agent**: Executes parallel web searches.
* **Writer Agent**: Synthesizes findings into a Markdown report (`ReportData`).
* **Email Agent**: Sends the HTML report via SendGrid.

> Planner → [Search × N] → Writer → Email

### Skills Learned
* Agents SDK components: `Agent`, `Runner`, and `trace`.
* Tool calling using the `@function_tool` decorator.
* Agent-as-a-tool architecture and handoffs.
* Implementing input and output guardrails.
* Structured outputs with Pydantic.
* Building parallel multi-agent pipelines.

---

## Week 3 – CrewAI

> Building multi-agent crews using the CrewAI framework, featuring real-world projects focused on finance and the Vietnamese stock market.

Each project in the `week_3/` directory is an independent CrewAI project with its own virtual environment.

```bash
cd week_3/<project_name>
crewai install   # Install dependencies
crewai run       # Execute the crew
```

---

### read_news – Reading News by Country

**`week_3/read_news/`**

A crew that collects and summarizes trending news for a specific country.

| Agent | Role |
|-------|------|
| Researcher | Searches for the latest news via SerperDevTool. |
| Reporting Analyst | Synthesizes information and writes the final report. |

```python
# Execute with: country='Vietnam'
```

---

### stock_picker – Picking Potential Stocks

**`week_3/stock_picker/`**

A crew that analyzes and selects potential stocks by sector and country, utilizing a **hierarchical process** managed by a manager agent.

| Agent | Role |
|-------|------|
| Manager | Coordinates the entire crew's workflow. |
| Finder | Identifies outstanding companies within the sector. |
| Researcher | Conducts detailed research on each identified company. |
| Picker | Selects the best performing stocks. |

* **Output Strategy**: Pydantic structured output (`TrendingCompanyList`, `TrendingCompanyResearchList`).
* **Memory System**: OpenAI embedder.

---

### financial_researcher – Company Financial Research

**`week_3/financial_researcher/`**

A crew dedicated to conducting in-depth financial research on a specific company and outputting a Markdown report.

| Agent | Role |
|-------|------|
| Researcher | Searches for relevant financial information via Serper. |
| Analyst | Analyzes the financial data and writes the report. |

---

### stock_vn_analyzer – Vietnamese Stock Analysis

**`week_3/stock_vn_analyzer/`**

A crew designed to analyze Vietnamese stock market shares using real-time price data fetched from **vnstock**.

| Agent | Role |
|-------|------|
| Researcher | Fetches historical price data and performs technical analysis. |
| Reporting Analyst | Drafts the comprehensive analysis report. |
| Translator | Translates the final report into Vietnamese. |

* **Key Feature**: Utilizes the `fetch_stock_price` tool to connect to **vnstock** (VCI source).
* **Key Feature**: Multi-LLM support integrating OpenAI, Anthropic (Claude), and Ollama (llama3.2) via LiteLLM.
* **Key Feature**: Implements **Memory** using LanceDB.
* **Key Feature**: Automatically saves outputs to the `output/{symbol}/` directory.

```python
# Example: Analyzing MBS stock
symbol = "MBS"
cost_basis = 12.5
quantity = 1000
time_term = "6 months"
```

---

### debate – Debating Agents

**`week_3/debate/`**

A crew simulating a formal debate between two agents holding opposing stances, overseen by an impartial judge agent.

| Agent | LLM | Role |
|-------|-----|------|
| Debater | GPT-4o-mini | Presents initial arguments and counterarguments. |
| Judge | Claude Sonnet 4.5 | Evaluates the debate and makes a final decision. |

> Motion: "Should we give weapons to AI??"
> Propose → Oppose → Decide

### Skills Learned
* CrewAI framework components: `@CrewBase`, `@agent`, `@task`, and `@crew`.
* Understanding Sequential versus Hierarchical processes.
* Managing YAML configurations (`agents.yaml`, `tasks.yaml`).
* Creating custom tools using the `@tool` decorator.
* Deploying Multi-LLM setups within a single crew (OpenAI + Anthropic + Ollama).
* Implementing Memory & Knowledge systems with LanceDB.
* Enforcing structured output using Pydantic in CrewAI.

---

## Week 4 – LangGraph

> *Coming soon* — Practical exercises on building AI Agents with LangGraph.

---

## Week 5 – Autogen

> *Coming soon* — Practical exercises on AI Agents using Microsoft Autogen.

---

## Week 6 – MCP (Model Context Protocol)

> *Coming soon* — Practical exercises implementing MCP.

---

## Shared Modules

### `models_list.py`

Defines model names and shared LLM configurations utilized across the entire project:

```python
GPT_4o_MINI = "gpt-4o-mini"
GPT_5_NANO  = "gpt-5.4-mini"
GPT_5       = "gpt-5.4"
CLAUDE_SONNET4_5 = "claude-sonnet-4-5"

# OpenAI-compatible wrappers
gemini_model = OpenAIChatCompletionsModel(...)   # Google Gemini
ollama_model = OpenAIChatCompletionsModel(...)   # Ollama local
```

### `exercise/main.py`

A demonstration of the Vietnamese stock agent built with the OpenAI Agents SDK, focusing on analyzing investment scenarios for the MBS ticker.

---

## Tech Stack

| Category | Library / Framework |
|----------|---------------------|
| **AI / LLM** | `openai`, `anthropic`, `openai-agents` |
| **Multi-agent** | `crewai`, `autogen`, `langgraph` |
| **Orchestration** | `langchain`, `semantic-kernel` |
| **UI** | `gradio` |
| **Search** | `SerperDevTool`, `WebSearchTool` |
| **Email** | `sendgrid` |
| **Notifications** | Pushover API |
| **Finance** | `vnstock`, `polygon-api-client` |
| **Memory/Vector** | LanceDB (via CrewAI memory) |
| **Data** | `pydantic`, `httpx` |
| **Dev Tools** | `uv`, `ipykernel`, `python-dotenv` |
```