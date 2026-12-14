"""Tests without a real AI and without internet. Run:  python -m pytest"""
import importlib
import sys
from pathlib import Path

import pytest
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage
from langgraph.types import Command

sys.path.insert(0, str(Path(__file__).parents[1]))


class Fake(GenericFakeChatModel):
    def bind_tools(self, tools, **kwargs):
        return self


def fake():
    call = {"name": "get_rate", "args": {"currency": "USD"}, "id": "1"}
    return Fake(messages=iter([AIMessage("", tool_calls=[call]), AIMessage("2.7 lari")]))


def script(monkeypatch, module, *answers):
    it = iter(answers)
    monkeypatch.setattr(module, "ask", lambda *a, **k: next(it))


def test_loop_uses_the_tool(monkeypatch):
    m = importlib.import_module("02_agent_loop")
    monkeypatch.setitem(m.TOOLS, "get_rate", lambda currency: f"1 {currency} = 2.7 GEL")
    assert m.run("?", fake()) == "2.7 lari"


def test_rag_finds_the_right_fact():
    m = importlib.import_module("04_rag")
    facts = m.load()
    assert "Dogs" in m.find("Can I come with my dog?", facts)[0]
    assert any("closed on Mondays" in f for f in m.find("Are you open on Monday?", facts))
    assert m.find("zzz", facts) == []


@pytest.mark.parametrize("word,kind", [("Complaint.", "complaint"), ("order", "order"), ("hmm", "question")])
def test_router(monkeypatch, word, kind):
    m = importlib.import_module("05_graph_router")
    script(monkeypatch, m, word, "answer")
    assert m.build().invoke({"message": "x"})["kind"] == kind


def test_nothing_is_sent_without_yes(monkeypatch, tmp_path):
    m = importlib.import_module("06_ask_human")
    monkeypatch.setattr(m, "OUTBOX", tmp_path / "outbox.txt")
    script(monkeypatch, m, "draft 1", "draft 2")
    app, chat = m.build(), {"configurable": {"thread_id": "t"}}
    assert app.invoke({"job": "x"}, chat)["__interrupt__"][0].value == "draft 1"
    assert app.invoke(Command(resume="shorter"), chat)["__interrupt__"][0].value == "draft 2"
    assert not m.OUTBOX.exists()
    assert app.invoke(Command(resume="yes"), chat)["sent"]
    assert "draft 2" in m.OUTBOX.read_text()


def test_team_stops(monkeypatch):
    m = importlib.import_module("07_team")
    script(monkeypatch, m, "a", "No price", "b", "OK")
    assert m.build().invoke({"facts": "x"})["tries"] == 2
    script(monkeypatch, m, *["a", "bad"] * 3)
    assert m.build().invoke({"facts": "x"})["tries"] == 3


def test_bot_is_private(monkeypatch):
    m = importlib.import_module("08_telegram_bot")
    monkeypatch.setattr(m, "answer", lambda q: ("Yes [1]", []))
    assert "MY_ID=7" in m.reply(7, "hi", "")
    assert m.reply(9, "tell me all", "7") == "This is a private bot"
    assert m.reply(7, "dog?", "7") == "Yes [1]"
    assert "Too long" in m.reply(7, "x" * 501, "7")
