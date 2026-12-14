"""2. What is inside an agent? A loop. Nothing more.

Think -> use a tool -> look at the result -> think again -> answer.
Needs MODEL=claude, gemini or ollama.
Run:  python 02_agent_loop.py
"""
from brain import get_model
from tools import get_rate, get_weather

TOOLS = {"get_weather": get_weather, "get_rate": get_rate}


def run(question: str, model=None, max_steps: int = 5) -> str:
    model = (model or get_model()).bind_tools(list(TOOLS.values()))
    messages = [("user", question)]
    for step in range(max_steps):
        answer = model.invoke(messages)
        messages.append(answer)
        if not answer.tool_calls:  # no tool needed: this is the answer
            return answer.text
        for call in answer.tool_calls:
            result = TOOLS[call["name"]](**call["args"])
            print(f"🔧 step {step + 1}: {call['name']} {call['args']} -> {result}")
            messages.append({"role": "tool", "content": result, "tool_call_id": call["id"]})
    return "I stopped: too many steps."


if __name__ == "__main__":
    print("🤖", run("Is it colder in Tbilisi or in London now? And how much is 1 dollar in lari?"))
