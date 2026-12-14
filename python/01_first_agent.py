"""1. Your first agent in Python. Works with your Claude plan.

It looks in this folder, reads the files and answers. You do not tell it how.
Run:  python 01_first_agent.py
"""
import asyncio

from claude_agent_sdk import (AssistantMessage, ClaudeAgentOptions, ResultMessage,
                              ToolUseBlock, query)

JOB = "Look at the Python files in this folder. Which one should a beginner open first? Answer in 2 short sentences."


async def main():
    options = ClaudeAgentOptions(
        model="sonnet",
        tools=["Read", "Glob"],  # it can look, but it cannot change anything
        allowed_tools=["Read", "Glob"],
        setting_sources=[],
        max_turns=10,
    )
    async for message in query(prompt=JOB, options=options):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, ToolUseBlock):
                    print("🔧", block.name, block.input)
        if isinstance(message, ResultMessage):
            print("\n🤖", message.result)


asyncio.run(main())
