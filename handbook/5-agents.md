# 5 · Agents

**Chatbot:** you ask, it answers.
**Workflow:** you choose the steps.
**Agent:** you give a goal, it chooses the steps.

```mermaid
flowchart LR
    G[Goal] --> T[Think] --> U[Use a tool] --> L[Look at the result]
    L -- not finished --> T
    L -- finished --> A[Answer]
```

That is all. Every agent in the world is this circle.

## 6 ways to make one

Start at the top. Go down only when you need it.

| | Way | Code? | Good for | API key? |
|---|---|---|---|---|
| 1 | **Claude + connectors** | No | Mail, calendar, documents | No |
| 2 | **Skill** | No | The same job every week | No |
| 3 | **Crew in Claude Code** ([look](../.claude/agents)) | No | Building, checking, research | No |
| 4 | **Claude Agent SDK** ([01](../python/01_first_agent.py)) | A little Python | Your own script with Claude Code inside | Only for a public app |
| 5 | **LangChain** ([03](../python/03_langchain_agent.py)) | Python | An agent with your tools, with any model | Yes, or Ollama |
| 6 | **LangGraph** ([05](../python/05_graph_router.py), [06](../python/06_ask_human.py), [07](../python/07_team.py)) | Python | You draw the road. It can stop and ask | Depends on the model |

Screen for your agent: **Streamlit** ([app.py](../python/app.py)). Only Python, no HTML.

## LangChain or LangGraph?

- **LangChain** = a ready agent. You give it tools and go.
- **LangGraph** = a map. You draw every step and every road.
- LangChain's agent works on LangGraph inside. So you can start with the first and move to the second.

## One agent or a team?

Start with **one**. A team costs more and is harder to fix.
Make a team when one agent has too many different jobs, or when somebody must **check** the work.

| Team | How it works |
|---|---|
| **Writer + checker** | One writes, one checks, back to the writer |
| **Signpost** | One reads the message and sends it to the right helper |
| **Boss + helpers** | One plans and gives jobs to the others |
| **At the same time** | 3 helpers work together, one collects |

## Before you show it

- [ ] It does **one** job to the end
- [ ] It says "I don't know"
- [ ] It asks before it sends, pays, publishes or deletes
- [ ] It stops after a maximum number of steps
- [ ] 5 test questions, one of them a trap
