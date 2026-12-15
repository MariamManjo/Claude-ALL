# Python agents

8 small files, from easy to strong. Each one is short enough to read.

| File | What you learn | Works with your Claude plan? |
|---|---|---|
| [01_first_agent.py](01_first_agent.py) | An agent that reads your files | ✅ |
| [02_agent_loop.py](02_agent_loop.py) | What is inside: the loop | Needs a key or Ollama |
| [03_langchain_agent.py](03_langchain_agent.py) | LangChain: tools and memory | Needs a key or Ollama |
| [04_rag.py](04_rag.py) | RAG: find, then answer | ✅ |
| [05_graph_router.py](05_graph_router.py) | LangGraph: choose the road | ✅ |
| [06_ask_human.py](06_ask_human.py) | Stop and ask a person | ✅ |
| [07_team.py](07_team.py) | A writer and a checker | ✅ |
| [08_telegram_bot.py](08_telegram_bot.py) | Your own Telegram bot | ✅ only for you |
| [agent_colab.ipynb](agent_colab.ipynb) | The agent of Day 4 in Google Colab. Nothing to install | Needs a free Gemini key |
| [app.py](app.py) | A screen with Streamlit | ✅ |

## Start

**Easy way:** open this repo in Claude Code and write:

```text
Prepare the python folder for me: make a virtual environment, install requirements.txt, copy .env.example to .env. Then run 01_first_agent.py. Explain every step in one line.
```

**By hand**, Mac or Linux. You need Python 3.11 or newer, and you are signed in to Claude Code:

```bash
cd python && python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt && cp .env.example .env
```

Windows PowerShell:

```powershell
cd python; py -m venv .venv; .venv\Scripts\Activate.ps1; pip install -r requirements.txt; copy .env.example .env
```

Then:

```bash
python 01_first_agent.py
```

```bash
streamlit run app.py
```

## Make it yours

1. `docs/cafe.txt`: your own facts. Then run 04.
2. `tools.py`: copy a tool, change it. The text in quotes tells the AI **when** to use it.
3. `07_team.py`: change `RULES`.

## Good to know

- `MODEL=plan` uses **your** Claude plan, on **your** computer. For a public app you need an API key.
- Nothing here sends a message. "Send" only writes to `outbox.txt`.
- Tests, no AI needed: `pip install pytest`, then `python -m pytest`.
