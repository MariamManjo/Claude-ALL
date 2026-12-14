# 7 · Put it online

| You have | Use | Price |
|---|---|---|
| A page (HTML) | **GitHub Pages** | Free for public repos |
| A page, fast, from the terminal | **Cloudflare + Wrangler** | Has a free plan |
| A chat on your phone | **Telegram bot** | Free. Your laptop must be on |
| A Python app | **Streamlit Community Cloud** | See their page |
| Any app, anywhere | **Docker** | Depends on the server |

**Before everything:** no keys in the files. Ask Claude: `Check this folder for keys and private data.`

## GitHub Pages

Repo → **Settings** → **Pages** → Branch **main** → **Save**. Wait 1 or 2 minutes. Full steps: [Day 2](../days/day-2.md).

## Cloudflare with Wrangler

Wrangler is a CLI: you write, Cloudflare publishes. You need [Node.js](https://nodejs.org) and a Cloudflare account.

1. Put your site in a folder `public`. Next to it make a file `wrangler.jsonc`:

   ```json
   {
     "name": "my-first-site",
     "compatibility_date": "2026-12-01",
     "assets": { "directory": "./public" }
   }
   ```

2. Sign in. The browser opens, you click:

   ```bash
   npx wrangler login
   ```

3. Publish. You get a link that ends with `workers.dev`:

   ```bash
   npx wrangler deploy
   ```

Changed something? Only step 3 again.

## Streamlit

1. Put your app and `requirements.txt` on GitHub.
2. Open [share.streamlit.io](https://share.streamlit.io) → **Create app** → choose your repo and file.
3. Your key goes in **Advanced settings → Secrets**. Never on GitHub.

⚠️ Our `app.py` uses **your Claude plan**. That is only for you, on your laptop. For a public app use an **API key** and set a spending limit first.

## Telegram bot

Ready file: [08_telegram_bot.py](../python/08_telegram_bot.py). The 4 steps are at the top of the file. It answers only you.

The token is a password. Somebody saw it? Write `/revoke` to @BotFather.

## Docker

A box with your app, Python and all libraries. "It works on my computer" becomes "it works everywhere".

| Word | Like |
|---|---|
| **Dockerfile** | The recipe |
| **Image** | The frozen pizza |
| **Container** | The pizza in the oven: it runs |

Prompt for Claude Code:

```text
Put my app (app.py) in a Docker box.
Make Dockerfile and .dockerignore: python:3.13-slim, port 8501.
The file .env must NOT be inside the box.
Explain every line of the Dockerfile in 5 words.
Show me 2 commands: one to build, one to run.
The run command uses --env-file .env
```

Do you need it on your first day? **No.** Use it when somebody else must run your app, or when your server asks for it.
