"""The brain of every agent here. Change the brain in .env, not in the code.

MODEL=plan    your paid Claude plan (sign in with Claude Code first). No key.
              Only for you, on your laptop. A public app needs an API key.
MODEL=claude  Claude API key. Costs money.
MODEL=gemini  Google key, free tier. Do not send private data.
MODEL=ollama  a model on your own computer. Free and private, but slower.
"""
import asyncio
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")

NAMES = {
    "claude": "anthropic:claude-haiku-5-5",
    "gemini": "google_genai:gemini-3.5-flash-lite",
    "ollama": "ollama:qwen3.5",
}


def which() -> str:
    return os.getenv("MODEL", "plan").strip().lower()


def get_model():
    """A LangChain model that can use tools. Needs claude, gemini or ollama."""
    if which() not in NAMES:
        raise SystemExit(
            "This file needs MODEL=claude, MODEL=gemini or MODEL=ollama in .env\n"
            "(files 01, 04, 05, 06, 07, 08 and app.py also work with MODEL=plan)"
        )
    from langchain.chat_models import init_chat_model

    return init_chat_model(NAMES[which()])


def ask(prompt: str, role: str = "You are a helpful assistant.") -> str:
    """One question, one answer."""
    if which() == "plan":
        return asyncio.run(_ask_plan(prompt, role))
    answer = get_model().invoke([("system", role), ("user", prompt)])
    return answer.text.strip()


async def _ask_plan(prompt: str, role: str) -> str:
    from claude_agent_sdk import ClaudeAgentOptions, ResultMessage, query

    options = ClaudeAgentOptions(
        model="sonnet", system_prompt=role, tools=[], setting_sources=[]
    )
    text = ""
    async for message in query(prompt=prompt, options=options):
        if isinstance(message, ResultMessage):
            if message.is_error:
                raise RuntimeError(message.result or "Claude did not answer")
            text = message.result or ""
    return text.strip()
