# AI Agent Learning Journey

Repository thực hành học về **AI Agent** trong 6 tuần, từ cơ bản đến nâng cao, bao gồm các framework phổ biến như OpenAI Agents SDK, CrewAI, LangGraph, Autogen và MCP.

---

## Cấu trúc dự án

```
first_ai_agent/
├── models_list.py          # Danh sách model và cấu hình LLM
├── exercise/               # Bài tập tổng hợp
├── week_1/                 # Basic AI Agent
├── week_2/                 # OpenAI Agents SDK
├── week_3/                 # CrewAI
├── week_4/                 # LangGraph (coming soon)
├── week_5/                 # Autogen (coming soon)
└── week_6/                 # MCP (coming soon)
```

---

## Yêu cầu

- Python `>=3.13, <3.14`
- [uv](https://github.com/astral-sh/uv) (package manager)

### Cài đặt

```bash
uv sync
```

### Biến môi trường

Tạo file `.env` tại thư mục gốc với các biến sau:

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

> Làm quen với OpenAI API, multi-model, Gradio, và tool calling cơ bản.

| File | Mô tả |
|------|-------|
| `lab_1.py` | Gọi OpenAI API để tạo câu hỏi IQ khó và tự trả lời |
| `lab_2.py` | So sánh câu trả lời từ nhiều LLM: GPT-5, Claude, Gemini, Ollama (llama3.2); dùng judge agent để chấm điểm và xếp hạng |
| `lab_3.py` | Chatbot Gradio nhập vai **"Ed Donner"** sử dụng resume PDF; tích hợp Gemini để đánh giá và tự retry câu trả lời kém chất lượng |
| `lab_4.py` | Chatbot nhập vai với **tool calling**: ghi lại thông tin người dùng, câu hỏi chưa biết; gửi push notification qua Pushover |
| `exercise.py` | Bài tập Agents SDK: weather agent với error handling |

### Kỹ năng học được
- Gọi OpenAI API cơ bản (chat completions)
- Chạy song song nhiều LLM và so sánh kết quả
- Xây dựng chatbot với Gradio
- Structured output với Pydantic
- Tool calling với OpenAI

---

## Week 2 – OpenAI Agents SDK

> Đi sâu vào OpenAI Agents SDK: tools, handoffs, guardrails, và pipeline nghiên cứu tự động.

### Lab 1 – Hello Agent

`lab_1.py` — Agent "Jokester" đơn giản với tracing.

### Lab 2 – Multi-Agent Sales Workflow

`lab_2.py` — Pipeline bán hàng tự động với nhiều agent:
- 3 **Sales Agent** phong cách khác nhau (GPT-5.4, Gemini Flash, Ollama llama3.2) hoạt động như tools
- **Subject Agent** + **HTML Agent** tạo nội dung email
- **Sales Manager** → handoff → **Email Manager** gửi email qua SendGrid

### Lab 3 – Guardrails & Modular Tools

`lab_3/` — Mở rộng Lab 2 với:
- **Input Guardrail**: chặn tin nhắn chứa tên người dùng
- **StopAtTools**: dừng pipeline sau agent cụ thể
- Tách tools thành package riêng biệt

### Lab 4 – Research Pipeline

`lab_4/` — Pipeline nghiên cứu và tổng hợp báo cáo:
- **Planner Agent**: lập kế hoạch tối đa 20 truy vấn tìm kiếm (`WebSearchPlan`)
- **Search Agent**: thực hiện song song các web search
- **Writer Agent**: tổng hợp thành báo cáo Markdown (`ReportData`)
- **Email Agent**: gửi báo cáo HTML qua SendGrid

```
Planner → [Search × N] → Writer → Email
```

### Kỹ năng học được
- Agents SDK: `Agent`, `Runner`, `trace`
- Tool calling với `@function_tool`
- Agent-as-tool và handoffs
- Input/output guardrails
- Structured outputs (Pydantic)
- Pipeline đa agent song song

---

## Week 3 – CrewAI

> Xây dựng multi-agent crews với CrewAI framework, bao gồm các dự án thực tế về tài chính và thị trường chứng khoán Việt Nam.

Mỗi dự án trong `week_3/` là một CrewAI project độc lập với venv riêng.

```bash
cd week_3/<project_name>
crewai install   # cài dependencies
crewai run       # chạy crew
```

---

### read_news – Đọc tin tức theo quốc gia

**`week_3/read_news/`**

Crew thu thập và tổng hợp tin tức nổi bật của một quốc gia.

| Agent | Vai trò |
|-------|---------|
| Researcher | Tìm kiếm tin tức mới nhất qua SerperDevTool |
| Reporting Analyst | Tổng hợp và viết báo cáo |

```python
# Chạy với: country='Vietnam'
```

---

### stock_picker – Chọn cổ phiếu tiềm năng

**`week_3/stock_picker/`**

Crew phân tích và chọn cổ phiếu tiềm năng theo ngành và quốc gia, sử dụng **hierarchical process** với manager agent.

| Agent | Vai trò |
|-------|---------|
| Manager | Điều phối toàn bộ crew |
| Finder | Tìm công ty nổi bật trong ngành |
| Researcher | Nghiên cứu chi tiết từng công ty |
| Picker | Chọn cổ phiếu tốt nhất |

- **Output**: Pydantic structured (`TrendingCompanyList`, `TrendingCompanyResearchList`)
- **Memory**: OpenAI embedder

---

### financial_researcher – Nghiên cứu tài chính công ty

**`week_3/financial_researcher/`**

Crew nghiên cứu chuyên sâu về một công ty và xuất báo cáo Markdown.

| Agent | Vai trò |
|-------|---------|
| Researcher | Tìm kiếm thông tin tài chính qua Serper |
| Analyst | Phân tích và viết báo cáo |

---

### stock_vn_analyzer – Phân tích cổ phiếu Việt Nam

**`week_3/stock_vn_analyzer/`**

Crew phân tích cổ phiếu thị trường chứng khoán Việt Nam với dữ liệu giá thực từ **vnstock**.

| Agent | Vai trò |
|-------|---------|
| Researcher | Lấy dữ liệu giá lịch sử, phân tích kỹ thuật |
| Reporting Analyst | Viết báo cáo phân tích |
| Translator | Dịch báo cáo sang tiếng Việt |

**Tính năng nổi bật:**
- Tool `fetch_stock_price` kết nối **vnstock** (nguồn VCI)
- Hỗ trợ đa LLM: OpenAI, Anthropic (Claude), Ollama (llama3.2) qua LiteLLM
- **Memory** với LanceDB
- Output lưu vào `output/{symbol}/`

```python
# Ví dụ: phân tích cổ phiếu MBS
symbol = "MBS"
cost_basis = 12.5
quantity = 1000
time_term = "6 tháng"
```

---

### debate – Agent tranh luận

**`week_3/debate/`**

Crew mô phỏng cuộc tranh luận giữa hai agent với lập trường đối lập, có judge phân xử.

| Agent | LLM | Vai trò |
|-------|-----|---------|
| Debater | GPT-4o-mini | Trình bày và phản biện |
| Judge | Claude Sonnet 4.5 | Đánh giá và ra quyết định |

```
Motion: "Should we give weapons to AI??"
Propose → Oppose → Decide
```

### Kỹ năng học được
- CrewAI framework: `@CrewBase`, `@agent`, `@task`, `@crew`
- Sequential vs Hierarchical process
- Cấu hình YAML (`agents.yaml`, `tasks.yaml`)
- Custom tools với `@tool`
- Multi-LLM trong một crew (OpenAI + Anthropic + Ollama)
- Memory & Knowledge với LanceDB
- Structured output với Pydantic trong CrewAI

---

## Week 4 – LangGraph

> *Coming soon* — Thực hành xây dựng AI Agent với LangGraph.

---

## Week 5 – Autogen

> *Coming soon* — Thực hành AI Agent với Microsoft Autogen.

---

## Week 6 – MCP (Model Context Protocol)

> *Coming soon* — Thực hành MCP.

---

## Modules dùng chung

### `models_list.py`

Định nghĩa tên model và cấu hình LLM dùng chung cho toàn dự án:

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

Demo agent chứng khoán Việt Nam sử dụng OpenAI Agents SDK, phân tích kịch bản đầu tư cho MBS.

---

## Tech Stack

| Lĩnh vực | Thư viện |
|----------|----------|
| **AI / LLM** | `openai`, `anthropic`, `openai-agents` |
| **Multi-agent** | `crewai`, `autogen`, `langgraph` |
| **Orchestration** | `langchain`, `semantic-kernel` |
| **UI** | `gradio` |
| **Search** | `SerperDevTool`, `WebSearchTool` |
| **Email** | `sendgrid` |
| **Notifications** | Pushover API |
| **Finance** | `vnstock`, `polygon-api-client` |
| **Memory/Vector** | LanceDB (qua CrewAI memory) |
| **Data** | `pydantic`, `httpx` |
| **Dev** | `uv`, `ipykernel`, `python-dotenv` |
