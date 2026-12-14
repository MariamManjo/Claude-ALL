"""8. Your own Telegram bot. It answers from your docs folder, like file 04.

1. In Telegram find @BotFather (blue tick), write /newbot. You get a token.
2. Write it in .env:  TELEGRAM_TOKEN=...   (never in a chat, never on GitHub)
3. Run:  python 08_telegram_bot.py
4. Write to your bot. It tells you your ID. Put it in .env:  MY_ID=...  Run again.

It works only while this program runs. With MODEL=plan it must stay private.
"""
import importlib
import os
import time

import requests

import brain  # noqa: F401  (loads .env)

answer = importlib.import_module("04_rag").answer


def reply(user_id: int, text: str, my_id: str) -> str:
    """What the bot says. No Telegram here, so it is easy to test."""
    if not my_id:
        return f"Your ID is {user_id}. Write it in .env: MY_ID={user_id}"
    if str(user_id) != my_id:
        return "This is a private bot"
    if text.startswith("/start"):
        return "Hello! Ask me about the café."
    if not text:
        return "Please write a text."
    if len(text) > 500:
        return "Too long. Maximum 500 letters."
    return answer(text)[0]


def main():
    token = os.getenv("TELEGRAM_TOKEN", "").strip()
    my_id = os.getenv("MY_ID", "").strip()
    if not token:
        raise SystemExit("Write TELEGRAM_TOKEN in .env first")
    api = os.getenv("TELEGRAM_API", "https://api.telegram.org") + f"/bot{token}"
    print("The bot works. Stop: Ctrl + C")
    last = 0
    while True:
        try:
            r = requests.get(f"{api}/getUpdates", params={"timeout": 30, "offset": last + 1}, timeout=40)
            r.raise_for_status()
            updates = r.json()["result"]
        except (requests.RequestException, ValueError, KeyError) as e:
            # Only the name of the error: the full text has the token inside
            print("No connection:", type(e).__name__)
            time.sleep(5)
            continue
        for u in updates:
            last = u["update_id"]
            m = u.get("message")
            if not m or "from" not in m:
                continue
            try:
                text = reply(m["from"]["id"], m.get("text", ""), my_id)
            except Exception as e:
                print("Error:", type(e).__name__)
                text = "Sorry, something went wrong. Try again."
            try:
                requests.post(f"{api}/sendMessage", json={"chat_id": m["chat"]["id"], "text": text}, timeout=30)
            except requests.RequestException as e:
                print("Not sent:", type(e).__name__)


if __name__ == "__main__":
    main()
