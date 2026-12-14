"""7. A team: a writer and a checker. Works with your Claude plan.

        writer  ->  checker  ->  OK: END
           ^___ not OK ___|      (maximum 3 times)

Run:  python 07_team.py
"""
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from brain import ask

RULES = "1. Maximum 25 words. 2. It has a price. 3. It has no exclamation mark."


class Notebook(TypedDict, total=False):
    facts: str
    text: str
    review: str
    tries: int


def writer(note: Notebook) -> Notebook:
    prompt = f"Facts: {note['facts']}\nWrite one funny Instagram post. Use only these facts. Only the post."
    if note.get("review"):
        prompt += f"\n\nYour last post:\n{note['text']}\n\nThe checker said:\n{note['review']}\nFix it."
    return {"text": ask(prompt, "You write for a café."), "tries": note.get("tries", 0) + 1}


def checker(note: Notebook) -> Notebook:
    prompt = (f"Post:\n{note['text']}\n\nRules: {RULES}\nFacts: {note['facts']}\n\n"
              "All rules OK and no invented facts? Answer only: OK. If not, say in one sentence what to fix.")
    return {"review": ask(prompt, "You are a strict checker. You never rewrite the post.")}


def next_step(note: Notebook) -> str:
    good = note["review"].strip().upper().rstrip(".") == "OK"
    return END if good or note["tries"] >= 3 else "writer"


def build():
    graph = StateGraph(Notebook)
    graph.add_node("writer", writer)
    graph.add_node("checker", checker)
    graph.add_edge(START, "writer")
    graph.add_edge("writer", "checker")
    graph.add_conditional_edges("checker", next_step, ["writer", END])
    return graph.compile()


if __name__ == "__main__":
    for step in build().stream({"facts": "Sea Breeze Café. Khachapuri 18 lari. Closed on Mondays."}, stream_mode="updates"):
        for who, note in step.items():
            print(f"👤 {who}: {note.get('text') or note.get('review')}\n")
