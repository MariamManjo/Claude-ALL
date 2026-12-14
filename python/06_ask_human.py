"""6. The agent stops and asks YOU. Works with your Claude plan.

        write  ->  you: yes / your change  ->  send
                        ^__________ change __|

Run:  python 06_ask_human.py
Nothing is really sent. The "send" step only writes to outbox.txt.
"""
from pathlib import Path
from typing import TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import START, StateGraph
from langgraph.types import Command, interrupt

from brain import ask

OUTBOX = Path(__file__).parent / "outbox.txt"


class Notebook(TypedDict, total=False):
    job: str
    change: str
    draft: str
    sent: bool


def write(note: Notebook) -> Notebook:
    prompt = f"Write this message: {note['job']}\nMaximum 40 words. Only the message."
    if note.get("change"):
        prompt += f"\n\nOld version:\n{note['draft']}\n\nChange this: {note['change']}"
    return {"draft": ask(prompt, "You write short, kind messages. Do not invent facts.")}


def human(note: Notebook) -> Command:
    reply = interrupt(note["draft"])  # STOP. Wait for a person.
    if reply.strip().lower() in ("yes", "y", "კი"):
        return Command(goto="send")
    return Command(goto="write", update={"change": reply})


def send(note: Notebook) -> Notebook:
    with OUTBOX.open("a", encoding="utf-8") as f:
        f.write(note["draft"] + "\n---\n")
    return {"sent": True}


def build():
    graph = StateGraph(Notebook)
    graph.add_node("write", write)
    graph.add_node("human", human, destinations=("write", "send"))
    graph.add_node("send", send)
    graph.add_edge(START, "write")
    graph.add_edge("write", "human")
    return graph.compile(checkpointer=InMemorySaver())  # it must remember where it stopped


if __name__ == "__main__":
    app = build()
    chat = {"configurable": {"thread_id": "1"}}
    result = app.invoke({"job": input("What must I write? ") or "Tell Nika the meeting is at 5, not at 4"}, chat)
    while "__interrupt__" in result:
        print("\n📝", result["__interrupt__"][0].value)
        result = app.invoke(Command(resume=input("\nyes, or what must I change? ")), chat)
    print("✅ Saved in outbox.txt")
