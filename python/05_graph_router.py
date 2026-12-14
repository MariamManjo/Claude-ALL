"""5. LangGraph: draw the road, then the AI drives. Works with your Claude plan.

        sort  ->  question   -> END
              ->  complaint  -> END
              ->  order      -> END

Node = one step. Edge = the road. State = the notebook all steps share.
Run:  python 05_graph_router.py
"""
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from brain import ask


class Notebook(TypedDict, total=False):
    message: str
    kind: str
    answer: str


KINDS = ["question", "complaint", "order"]


def sort(note: Notebook) -> Notebook:
    word = ask(f"Message: {note['message']}\n\nOne word only: question, complaint or order?").lower()
    return {"kind": next((k for k in KINDS if k in word), "question")}


def question(note: Notebook) -> Notebook:
    return {"answer": ask(note["message"], "You work in a café. Answer in one sentence. Do not invent facts.")}


def complaint(note: Notebook) -> Notebook:
    return {"answer": ask(note["message"], "You work in a café. Say sorry in one warm sentence. Promise nothing.")}


def order(note: Notebook) -> Notebook:
    return {"answer": "Thank you! A person will check your order."}  # no AI needed here


def build():
    graph = StateGraph(Notebook)
    for node in (sort, question, complaint, order):
        graph.add_node(node.__name__, node)
    graph.add_edge(START, "sort")
    graph.add_conditional_edges("sort", lambda note: note["kind"], KINDS)
    for kind in KINDS:
        graph.add_edge(kind, END)
    return graph.compile()


if __name__ == "__main__":
    app = build()
    for message in ["My soup was cold and nobody helped me!", "Two khachapuri for 7 pm, please", "What is khachapuri?"]:
        result = app.invoke({"message": message})
        print(f"🙂 {message}\n➡️  {result['kind']}\n🤖 {result['answer']}\n")
