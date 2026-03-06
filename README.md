# 🤖 CodeAI — AI-Powered Code Assistant

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LLM](https://img.shields.io/badge/LLM-Powered-FF6B6B?style=for-the-badge&logo=openai&logoColor=white)
![RAG](https://img.shields.io/badge/RAG-Architecture-4ECDC4?style=for-the-badge)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**An intelligent, LLM-powered coding assistant that understands your codebase, answers questions, refactors code, and executes tasks — all through a conversational interface.**

</div>

---

## ✨ Features

- 🧠 **RAG (Retrieval-Augmented Generation)** — Ingests your entire codebase and retrieves the most relevant context before answering
- 🤖 **Agent Controller** — Orchestrates multi-step reasoning and tool use for complex coding tasks
- ⚡ **Code Executor** — Safely runs code snippets and returns live output
- 🔧 **Automated Refactoring** — Analyzes and rewrites code following best practices
- 🔌 **LLM Adapter** — Modular interface supporting multiple LLM backends (OpenAI, local models, etc.)
- 📥 **Code Ingestor** — Parses and indexes your project files for semantic search

---

## 🏗️ Architecture

```
CodeAI_Level3/
├── backend/
│   ├── app.py              # FastAPI / main application entry point
│   ├── agent_controller.py # Orchestrates agent reasoning & tool selection
│   ├── rag.py              # RAG pipeline — retrieval + context injection
│   ├── ingestor.py         # Codebase ingestion & vector indexing
│   ├── llm_adapter.py      # LLM abstraction layer (supports multiple backends)
│   ├── executor.py         # Safe code execution engine
│   ├── refactor.py         # Automated code refactoring module
│   └── requirements.txt    # Python dependencies
├── .env.example            # Environment variable template
├── docker-compose.yml      # Docker Compose for one-command setup
└── README.md
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Docker & Docker Compose (optional but recommended)
- An OpenAI API key (or compatible LLM API)

### Option 1: Docker (Recommended)

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/CodeAI-Demo.git
cd CodeAI-Demo/CodeAI_Level3

# 2. Set up environment variables
cp .env.example .env
# Edit .env and add your API key

# 3. Run with Docker Compose
docker-compose up --build
```

### Option 2: Manual Setup

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/CodeAI-Demo.git
cd CodeAI-Demo/CodeAI_Level3/backend

# 2. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment variables
cd ..
cp .env.example .env
# Edit .env and add your API key

# 5. Run the application
python backend/app.py
```

---

## ⚙️ Configuration

Copy `.env.example` to `.env` and fill in your values:

```env
OPENAI_API_KEY=your_openai_api_key_here
LLM_MODEL=gpt-4o
EMBEDDING_MODEL=text-embedding-3-small
```

> ⚠️ **Never commit your `.env` file.** It is excluded via `.gitignore`.

---

## 🧩 Core Modules

| Module | Description |
|--------|-------------|
| `agent_controller.py` | Central orchestrator — routes tasks to the correct tools and manages multi-step reasoning |
| `rag.py` | Retrieval-Augmented Generation pipeline — embeds code, performs semantic search, injects context into LLM prompts |
| `ingestor.py` | Walks your project directory, parses code files, and builds a vector store |
| `llm_adapter.py` | Clean abstraction layer for calling different LLM providers (OpenAI, Anthropic, local models) |
| `executor.py` | Sandboxed code execution — runs Python snippets and captures stdout/stderr |
| `refactor.py` | AI-powered code refactoring — identifies code smells and rewrites with improvements |
| `app.py` | Application entry point, API routes, and server configuration |

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| Language | Python 3.10+ |
| LLM Integration | OpenAI API / LangChain |
| Vector Store | FAISS / ChromaDB |
| API Framework | FastAPI |
| Containerization | Docker & Docker Compose |
| Code Execution | Subprocess / RestrictedPython |

---

## 📈 How It Works

```
User Query
    │
    ▼
Agent Controller
    │
    ├──► RAG Pipeline ──► Vector Store ──► Relevant Code Context
    │
    ├──► LLM Adapter ──► LLM (GPT-4o / Local) ──► Response
    │
    ├──► Executor ──► Run code ──► Live Output
    │
    └──► Refactor ──► Improved Code
```

1. **Ingest** your codebase — files are chunked, embedded, and stored in a vector database
2. **Query** — your question is embedded and the most relevant code chunks are retrieved
3. **Generate** — the LLM receives your question + relevant code context and produces an answer
4. **Act** — if needed, the agent controller executes code or applies refactoring

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

<div align="center">
Made with ❤️ | AI-Powered Code Assistant
</div>
