"""Your agent with a face. Works with your Claude plan.

Run:  streamlit run app.py
The graph is in 06_ask_human.py. This file is only the screen.
"""
import importlib
import uuid

import streamlit as st
from langgraph.types import Command

st.set_page_config(page_title="My agent", page_icon="🤖")
st.title("🤖 My message agent")
st.caption("It writes. You decide. Nothing is really sent: it saves to outbox.txt")

if "app" not in st.session_state:
    st.session_state.app = importlib.import_module("06_ask_human").build()
    st.session_state.chat = {"configurable": {"thread_id": str(uuid.uuid4())}}
    st.session_state.log = []
    st.session_state.draft = None
s = st.session_state


def run(what):
    with st.spinner("The agent is writing..."):
        result = s.app.invoke(what, s.chat)
    waiting = "__interrupt__" in result
    s.draft = result["__interrupt__"][0].value if waiting else None
    s.log.append(("assistant", s.draft if waiting else "✅ Saved in outbox.txt"))
    if not waiting:  # finished: the next job starts with a clean notebook
        s.chat = {"configurable": {"thread_id": str(uuid.uuid4())}}
    st.rerun()


for who, text in s.log:
    st.chat_message(who).write(text)

if s.draft and st.button("✅ Yes, send it", type="primary"):
    s.log.append(("user", "yes"))
    run(Command(resume="yes"))

hint = "What must I change?" if s.draft else "Example: tell Nika the meeting is at 5, not at 4"
if text := st.chat_input(hint):
    s.log.append(("user", text))
    run(Command(resume=text) if s.draft else {"job": text})
