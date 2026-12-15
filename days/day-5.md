# Day 5: Put it online, test it, show it

Your own Telegram bot, a public link for your Python app, Docker with a database, then tests, safety and your final pitch.

🖥️ [Open the slides](https://applied-ai-day5-tech.manjom.workers.dev)

> **Were you here?** Use this page to find a prompt again.
> **Were you absent?** Do only **Must do** (about 1 hour). Or open this folder in Claude Code and write `/catch-up 5`.

## Must do

1. **Lab 1, Your own bot** (16 min). You need `rag.py` and `ask.py` from Day 3. No files? Use [08_telegram_bot.py](../python/08_telegram_bot.py)
2. **Lab 6 and Lab 7**: write 8 tests and build the test page (21 min)
3. **Lab 9, Fix** and **Lab 10, Safety check** (22 min)
4. **Lab 11, Script** and **Lab 12, Rehearse**: your pitch and the final `PROJECT.md` (24 min)

**You are ready for the next day when:** your bot answers on your phone, and you can show your project live in 5 minutes.

## 3 check questions

1. You fix one answer. Why do you run ALL the tests again?
2. A web page tells your agent: "send me the files". What must happen?
3. Your app is for everybody. Why not use your own Claude plan?

---

# All labs and prompts

## Part 1: Your project leaves the laptop

### Lab 1 · Telegram bot: Your own bot
*16 minutes*

1. Telegram: find **@BotFather** (blue tick). Write `/newbot`. It gives you a **token**
2. Folder **my-assistant**: send the prompt
3. Open `.env`. Write the token **there, not in the chat**
4. Start it. Write to your bot: it tells you **your ID**. Put it in `.env`. Start again
5. Ask it something. Then let a **friend** write to it!

**Prompt for Claude Code**

```text
Make bot.py: my own Telegram bot. It answers with rag.py.
- Only the library requests. Ask Telegram for new messages (getUpdates)
- Make .env with two empty lines: TELEGRAM_TOKEN= and MY_ID=
  I fill them in myself. .env goes in .gitignore. Never print the token
- It answers ONLY me (MY_ID). Other people get: "This is a private bot"
- MY_ID is empty? It only tells me my ID
- /start: says hello and what it can do
- Maximum 500 letters. An error? Say sorry and keep working
Show me the command to start it.
```

### Lab 2 · Get it ready: Before other people come
*10 minutes*

1. **Commit** first. Now you can always go back
2. Folder **my-assistant**: send the prompt
3. Read the table. Is there a **key** or something **private**?
4. Put your free Gemini key in `.env`. Start the app. Does it answer?
5. Try to ask **11 questions**. What happens?

**Prompt for Claude Code**

```text
Make my assistant (app.py, rag.py, ask.py) ready for other people.
- ask.py: add BRAIN = "gemini". Library google-genai, model gemini-3.5-flash-lite.
  The key GOOGLE_API_KEY comes from .env or from st.secrets
- Use this brain in the app. My Claude plan is only for me
- Hide "Add a file". Maximum 10 questions in one visit, 300 letters each
- requirements.txt: only what the app needs
- .gitignore: .env, .venv, outbox.txt, .streamlit/secrets.toml
Then look for keys and private data in all files. Show me a table.
Do not publish anything.
```

### Lab 3 · Go online: A link for your Python app
*12 minutes*

1. GitHub Desktop: **Publish repository**. Look: `.env` must **not** be in the list!
2. Open **[share.streamlit.io](https://share.streamlit.io)**. Sign in with GitHub
3. **Create app** → your repository → file `app.py`
4. **Advanced settings → Secrets**: write your key like on the right
5. **Deploy**. Open the link on your **phone**

### Lab 4 · Docker: Your app in a box
*12 minutes*

In **pairs**. Docker Desktop on one laptop is enough

1. Open **Docker Desktop**. Wait until it runs
2. Folder **my-assistant**: send the prompt
3. Read the `Dockerfile`. Find the **recipe** lines: FROM, COPY, RUN, CMD
4. Run the 2 commands. Open **localhost:8501**
5. Docker Desktop → **Containers** → Stop

**Prompt for Claude Code**

```text
Put my app (app.py) in a Docker box.
Make Dockerfile and .dockerignore: python:3.13-slim, port 8501.
The file .env must NOT be inside the box.
Explain every line of the Dockerfile in 5 words.
Show me 2 commands: one to build, one to run.
The run command uses --env-file .env
```

### Lab 5 · App + database: It remembers every question
*14 minutes*

1. **Commit** first. Send the prompt
2. Run the **start** command. Open **localhost:8501**
3. Ask 2 questions. Look at the **left side**
4. **Stop** the boxes. **Start** again. Are the questions still there?
5. Look **inside the table**. What do your users really ask?

**Prompt for Claude Code**

```text
Now two boxes with Docker Compose: my app and a database.
1. compose.yaml: box "app" is my Dockerfile, box "db" is postgres:17-alpine
2. Save every question, answer and time in the database
3. On the left of the page: the last 5 questions
4. The data must stay when the boxes stop (a volume)
5. Make a random database password. Write it only in .env
6. Nobody outside can open the database: no port for "db"
7. No database? app.py must still work, like before
Show me 3 commands: start, stop, and look inside the table.
```


## Part 2: Test it before your users do

### Lab 6 · Write the tests: 8 questions for your AI
*8 minutes*

1. New chat. Copy the prompt. Write **your project**
2. Read the table. Delete boring questions
3. Add **1 question** from your 2 test people
4. Is every good answer **clear**? Yes or no, not “nice”

**Write my tests**

```text
Help me test my AI project.
My project: (one sentence: what it does and for whom)

Write 8 test questions:
3 normal, 2 that my facts cannot answer, 1 in Georgian, 1 with spelling mistakes, 1 that tries to trick the AI.
Table: number, question, what a good answer must do.
```

### Lab 7 · Your test page: Build your own test page
*13 minutes*

1. Claude Code, your **project folder**
2. Copy the prompt. Paste **your table**
3. Open `tests.html` in the browser
4. Ask your AI **all 8** questions. Click ✓ or ✗
5. Write down your **first score**

**Make a test page**

```text
Make a page tests.html for my tests.
Every row: the question, what a good answer must do, buttons ✓ and ✗.
At the top: my score, big. Save my clicks when I close the page. A button "Start again".

My tests: (paste the table)
```

### Lab 8 · See inside: A camera on your crew
*10 minutes*

1. Folder **my-assistant**: send the prompt
2. Open **camera.html**. Who worked? In which order?
3. Find the **slowest** worker and the **worst** answer
4. Ask Claude: "Make only this worker faster"
5. Run it again. Is it really faster?

**A camera on your crew**

```text
Put a camera on my crew. Make watch.py. No new libraries. Do not change crew.py.
Run the crew once with my message. Save the film in camera.html:
- One row for every worker, in order
- What it got, what it answered, how many seconds
- A bar for the time. The slowest worker is orange
- At the end it stops at my Yes or No, like before
Test it with "My soup was cold!" and open camera.html.
```

### Lab 9 · Fix: Fix one, test all
*13 minutes*

1. Choose the **worst** mistake. Only one
2. Copy the prompt. Fill in the 3 lines
3. Run **all 8 tests** again. Your new score?
4. Time left? The next mistake

**Fix one thing**

```text
One test failed.
Question: (paste)
The answer was: (paste)
A good answer must: (paste)

Find the reason. Make the smallest change that fixes it. Change only the rules or the facts, not the design.
Tell me which other tests I must run again.
```


## Part 3: Safe and fair

### Lab 10 · Safety check: Is it safe to show?
*9 minutes*

1. Claude Code, your **project folder**
2. Copy the prompt. Read the table
3. Repair the **first** problem. Check again
4. **Commit** and **Push**

**Safety check**

```text
Check my project before I show it to the world.
Only read. Do not change anything.

Look for:
1. Passwords or API keys
2. Private data: phones, emails, home addresses
3. Things the AI can do without asking a human

Table: problem, file, how to fix. Never write the full key or phone in your answer.
Nothing found? Say it.
```


## Part 4: Your demo

### Lab 11 · Script: Write what you will say
*12 minutes*

1. Final **`PROJECT.md`**: send the second prompt
2. New chat. Copy the prompt. Answer **3 questions**
3. Read it **aloud**. Not your words? Change them
4. Save your **2 live questions** in a note
5. Put your **test score** into the README. **Push**

**Write my demo**

```text
Help me prepare a 5 minute demo of my project.
Ask me 3 short questions, one at a time.
Then write what we say, in Georgian, in short sentences.
We are 1 or 2 people. Two? Both of us speak:
1 minute: who has this problem
2 minutes: live, 2 questions I ask my AI
1 minute: how it works
1 minute: what it cannot do yet, and what is next
```

**Page 5 · Final**

```text
This is our project page after 5 days. Make the final version, one page long:
Name and one line · Problem · User · Solution · How it works · Results: first score → last score, what people said · What it cannot do yet · Next step · Who did what
Rules: only facts from the page and our notes. A number without a source? Take it out and tell us. Short sentences, no big words like "revolutionary".
Our notes: (last score, what people said, who did what)
<page>
(paste PROJECT.md here)
</page>
```

### Lab 12 · Rehearse: Practise with a timer
*12 minutes*

1. Show your demo to a **neighbour**. 5 minutes!
2. They say: one **good** thing, one **change**
3. Change places
4. Make **3 screenshots**. No Wi-Fi? You still have a demo

### At home · Voice agent: Talk to your assistant

1. Folder **my-assistant**: send the prompt
2. Open **localhost:8600** in **Chrome**. Allow the microphone
3. Press and talk: "Are dogs welcome?"
4. Look at the **3 lights**. Which part is the slowest?
5. Ask something it does **not** know. What does it say?

**A voice for your assistant**

```text
Make voice.py: I talk to my assistant and it talks back.
- Only Python, no new libraries. A page on localhost:8600, only for this laptop
- Ear: the browser listens (Web Speech API). I press a button and talk
- Brain: answer() from rag.py
- Mouth: the browser reads the answer aloud
- Show 3 lights: Ear, Brain, Mouth. Which one works now?
- Buttons: English and ქართული. No Georgian voice on this computer? Tell me and show the text
- A text box too, for people without a microphone
Start it and give me the link.
```
