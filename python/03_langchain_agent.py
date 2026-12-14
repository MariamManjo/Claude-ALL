"""3. The same agent with LangChain. The loop is already inside. Plus memory.

Needs MODEL=claude, gemini or ollama.
Run:  python 03_langchain_agent.py
"""
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from brain import get_model
from tools import get_rate, get_weather


def build(model=None):
    return create_agent(
        model=model or get_model(),
        tools=[get_weather, get_rate],
        system_prompt="You help tourists. Short answers. Never invent numbers: use a tool.",
        checkpointer=InMemorySaver(),  # memory
    )


if __name__ == "__main__":
    agent = build()
    chat = {"configurable": {"thread_id": "chat-1"}}  # a new id = a new chat
    print("Write your question. Empty line = stop.")
    while question := input("🙂 ").strip():
        result = agent.invoke({"messages": [("user", question)]}, chat)
        print("🤖", result["messages"][-1].text)
