"""4. RAG: first find, then answer. Works with your Claude plan.

1 Cut the text into facts. 2 Find the 3 best facts. 3 Answer only from them.
Put your own .txt files in the docs folder and ask about them.
Run:  python 04_rag.py "Can I come with my dog?"

The search here compares pieces of words. Big systems compare MEANING
(embeddings). Then "pet" also finds "dog". This one cannot do that.
"""
import re
import sys
from pathlib import Path

from brain import ask


def pieces(text: str) -> set[str]:
    """dogs -> {dog, ogs}. Works in every language, also in Georgian."""
    words = re.findall(r"\w{3,}", text.lower())
    return {w[i:i + 3] for w in words for i in range(len(w) - 2)}


def load(folder: str = "docs") -> list[str]:
    files = sorted((Path(__file__).parent / folder).glob("*.txt"))
    return [line.strip() for f in files for line in f.read_text("utf-8").splitlines() if line.strip()]


def find(question: str, facts: list[str], how_many: int = 3) -> list[str]:
    q = pieces(question)
    # rare pieces are worth more: "the" is everywhere, "dog" is not
    all_pieces = [pieces(f) for f in facts]
    def score(p):
        return sum(1 / sum(x in other for other in all_pieces) for x in q & p)
    ranked = sorted(zip(map(score, all_pieces), facts), key=lambda x: -x[0])
    return [fact for points, fact in ranked[:how_many] if points > 0]


def answer(question: str) -> tuple[str, list[str]]:
    best = find(question, load())
    if not best:
        return "I don't know. It is not in my files.", []
    facts = "\n".join(f"[{i}] {f}" for i, f in enumerate(best, 1))
    prompt = (f"Facts:\n{facts}\n\nQuestion: {question}\n\n"
              "Answer in one sentence, only from the facts. Write the fact number, like [1]. "
              "If the answer is not in the facts, say: I don't know.")
    return ask(prompt, "You answer questions about a café."), best


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "Can I come with my dog?"
    text, best = answer(question)
    for i, fact in enumerate(best, 1):
        print(f"🔎 [{i}] {fact}")
    print("🤖", text)
