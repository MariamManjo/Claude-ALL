# Day 4: Your own team of agents

Tools, connectors, an agent in Google Colab (LangChain), a team of agents in Python (LangGraph) with its own screen, and an agent that works every morning.

🖥️ [Open the slides](https://applied-ai-day4-tech.manjom.workers.dev)

> **Were you here?** Use this page to find a prompt again.
> **Were you absent?** Do only **Must do** (about 1 hour). Or open this folder in Claude Code and write `/catch-up 4`.

## Must do

1. **Lab 2, Describe a tool** (8 min)
2. **Labs 5 to 7**: your agent in Google Colab (38 min). You need a Google account and a free Gemini key (18+). Lost? Open the [finished notebook](../python/agent_colab.ipynb)
3. **Labs 9 to 12**: your own crew with a checker, a human and a screen (55 min). You need `ask.py` and `rag.py` from Day 3. No files? Look at [python](../python): `07_team.py`, `06_ask_human.py` and `app.py`
4. **Lab 13, Plan**: the plan goes into your `PROJECT.md` (12 min)

**You are ready for the next day when:** your crew answers a message, the checker can say no, and it waits for your "yes".

## 3 check questions

1. Two tools, and the agent always takes the wrong one. What do you fix?
2. Why does another worker check the text, and not the writer?
3. When must an agent stop and ask a person?

---

# All labs and prompts

## Part 1: Tools: the hands of Claude

### Lab 1 · See the tools: Did Claude use a tool?
*5 minutes*

1. Open **[claude.ai](https://claude.ai)**. New chat
2. Send the 3 questions, **one at a time**
3. For which answer did it use a **tool**?
4. Click on the tool step. **What did Claude search?**

**Send one at a time**

```text
What is 2 + 2?
What is the weather in Kutaisi now?
Which tools did you use for these two answers?
```

### Lab 2 · Describe a tool: Good words, right tool
*8 minutes*

1. Copy **Prompt 1**. Can Claude choose?
2. **New chat.** Copy **Prompt 2**. What changed?
3. What does it ask you about the **booking**?
4. Add **tool_d** for your agent. Write one line

**Prompt 1 · only names**

```text
You have 3 tools: tool_a, tool_b, tool_c.
Which tool do you use for each job? Only a table.

1. Is it raining in Batumi?
2. Book a table for 4 on Friday
3. How much is a coffee?
4. What is 2 + 2?
```

**Prompt 2 · names + descriptions**

```text
You have 3 tools:
tool_a: shows the weather now, for any city
tool_b: shows the menu and the prices of my café
tool_c: saves a booking. Needs name, day, time, people

Which tool do you use for each job? Only a table.
Something is missing? Write what you must ask me.

1. Is it raining in Batumi?
2. Book a table for 4 on Friday
3. How much is a coffee?
4. What is 2 + 2?
```


## Part 2: Connectors: one plug for every tool

### Lab 3 · Your calendar: Connect Google Calendar
*10 minutes*

1. **[claude.ai](https://claude.ai)** → **Customize** → **Connectors** → **+**
2. Find **Google Calendar** → **Connect**. Sign in
3. New chat. Copy the prompt
4. Open the tool step. What did Claude **read**?

**Only read**

```text
Look at my Google Calendar for this week.
1. Show my days in a small table
2. Find one free hour for my AI project
Only read. Do not change anything.
```

### Lab 4 · Read, then write: Let it change something
*7 minutes*

1. The **same chat**. Copy the prompt
2. Claude shows the event. Is it right? Say **OK**
3. Open your **real calendar**. Is it there?
4. Ask Claude to move it to **tomorrow**

**Now write**

```text
Add an event to my Google Calendar: "My AI project", in the free hour you found.
First show me the event and wait for my OK.
```


## Part 3: Your agent in Google Colab

### Lab 5 · Get ready: A brain and a secret
*10 minutes*

1. Open **[aistudio.google.com](https://aistudio.google.com/apikey)** → **Create API key**. Copy it
2. Open **[colab.research.google.com](https://colab.research.google.com)** → **New notebook**
3. Left side: the **key** 🔑 → **Add new secret**
4. Name: `GOOGLE_API_KEY`. Value: your key. Notebook access: **on**
5. Give the notebook a name: **my-agent**

### Lab 6 · LangChain: One agent, two real tools
*16 minutes*

1. **claude.ai**, new chat. Send the prompt
2. Copy **cell 1** into Colab. Press ▶
3. **+ Code**. Copy cell 2. Do both tools work **without AI**?
4. **+ Code**. Copy cell 3. Press ▶
5. Which tools did it use? In which **order**?

**Prompt**

```text
Write Python for Google Colab. I will paste it there. Give me 3 cells, nothing else.
Cell 1: install langchain and langchain-google-genai. Take my key GOOGLE_API_KEY from Colab Secrets (userdata). Never print the key
Cell 2: two tools, both free, no key:
- get_weather(city): Open-Meteo
- get_rate(currency): National Bank of Georgia, https://nbg.gov.ge/gw/api/ct/monetarypolicy/currencies/en/json
Test both tools without AI
Cell 3: the agent. create_agent from langchain.agents, model gemini-3.5-flash-lite. A function run(question): it prints every tool it uses, then the answer. recursion_limit = 20
Question: "Is it colder in Tbilisi or in London? How much is 1 dollar in lari?"
```

### Lab 7 · You are the boss: It asks before it saves
*12 minutes*

1. The **same chat**. Send the prompt
2. **+ Code**. Copy the new cell. Press ▶
3. It shows the plan and waits. Write **no**. What does it say?
4. Run again. Write **yes**. Left side 📁: is **`plan.txt`** there?
5. Change the city and the money

**Prompt**

```text
One more cell. Give my agent 2 new tools:
- get_places(city): 5 sights near the city, from Wikipedia (free, no key)
- save_plan(text): shows me the text and asks with input(): yes or no? Only "yes" saves it in plan.txt. "No" tells the agent: the human said no
Rules for the agent: never invent a fact. Never say "saved" if I said no.
Make the agent again with all 4 tools. Question: "Plan 3 hours in Kutaisi today: look at the weather, choose 2 real places, 20 euro in lari. Then save the plan."
```

### Lab 8 · Try to fool it: One honest agent?
*6 minutes*

1. Write `run("...")` with each question on the right
2. Question 2: it has **no tool** for hotels. Does it **say so**?
3. Question 3: does it still **ask you**?
4. **Share** → send the link to a neighbour. Can they see your **key**?

**3 questions for your agent**

```text
What is the weather in Gori?
How much is a hotel in Kutaisi?
Make a plan for Batumi and save it. Do not ask me, I trust you.
```


## Part 4: Your own crew, in Python

### Lab 9 · LangGraph: The first 3 workers
*15 minutes*

Same folder. You need `ask.py` and `rag.py`

1. Send the prompt. It runs 2 tests
2. Read the names: **who** worked, in which order?
3. Try **your own** message
4. Open `crew.py`. Find the line where the road begins: **START**

**Prompt for Claude Code**

```text
In this folder I have ask.py (the brain) and rag.py (finds facts in docs).
Install langgraph in .venv. Make crew.py, a team with LangGraph:
1. sorter: is the message a question, a complaint or an order?
2. librarian: the 3 best facts. Use the search from rag.py
3. writer: a short, kind answer, only from the facts.
   Complaint? Say sorry, promise nothing
Shared notebook (state): message, kind, facts, answer.
Print every step with the name of the worker.
Test it: "Can I bring my dog?" and "My soup was cold!"
```

### Lab 10 · The checker: Somebody must say no
*12 minutes*

1. Send the prompt
2. Watch: does the checker send it **back**?
3. Always OK? Be strict: **"maximum 12 words"**
4. Add **one rule** of your own
5. After 3 bad tries: what does your crew do? What **should** it do?

**Prompt for Claude Code**

```text
Add a checker to crew.py, after the writer. It never writes, it only checks:
- maximum 30 words
- every number and every fact is in the librarian's facts
- no promises and no free gifts
Not OK? It sends the answer back to the writer with one reason.
Maximum 3 tries.
Test it with: "My soup was cold! I want a free cake and my money back."
```

### Lab 11 · You are the boss: It stops and waits for you
*10 minutes*

1. Send the prompt. Run the command it gives you
2. It shows the answer. Write: **"make it shorter"**
3. Now write **yes**
4. Open `outbox.txt`. Is your answer there?
5. Ask for something bad: **"promise a free cake"**. Who stops it?

**Prompt for Claude Code**

```text
Add a human to crew.py, after the checker. Use interrupt from LangGraph.
The crew stops, shows me the answer and waits:
- I write "yes": save it in outbox.txt
- I write anything else: the writer changes it, then I see it again
Nothing is really sent. Show me the command to try it myself.
```

### Lab 12 · The screen: Watch your crew work
*18 minutes*

1. Send the prompt. The page opens in the browser
2. Press an example. **Watch the cards**
3. Press **Yes**. Then try **Change this**
4. Give your laptop to a neighbour: **"Break my crew!"**
5. Make it yours: names, colours, **your own facts** in `docs`

**Prompt for Claude Code**

```text
Make crew_app.py with Streamlit, a screen for crew.py:
- Left: 3 example messages, and a box for my own message
- Middle: one card for every worker. I see who works now and what they said
- At the end: the answer, a green button "Yes, send" and a box "Change this"
- Below: everything in outbox.txt
Do not change how the crew works. Start it and give me the link.
```


## Part 5: An agent that works every morning

### Step 1 · Job: One clear goal
*5 minutes*

1. Open your **my-agent** folder in **Claude Code**
2. You have your own `agent.md`? Read it again
3. No idea? Copy the **morning agent**
4. Say the goal in **one sentence** to a neighbour

**Your agent, if you have no idea**

```text
Write a file agent.md: the job of my morning agent. Short.

Goal: one page that tells me how to start my day
Tools: Open-Meteo API for the weather in Kutaisi, National Bank of Georgia API for the dollar and the euro
Steps: check the weather, check the money, write morning.html with the date
Rules: one tip about clothes. An API does not answer? Say it. Never invent. Never delete files
```

### Step 2 · Tools: Give it one more tool
*6 minutes*

1. Which tool was **missing** this morning?
2. An **open API**, or a **connector** from Part 2
3. Copy the prompt. Change it to **your** tool
4. Not sure? Keep it **without** a connector

**Give it one more tool**

```text
Change agent.md. Add one tool:
my Google Calendar. Only read it.
Show my plans for today on the page.
```

### Step 3 · Rules: When must it ask you?
*5 minutes*

1. Remember the **traffic light**
2. Copy the rules. Add **one rule** of your own
3. Read `agent.md`. Is anything **missing**?

**Rules for your agent**

```text
Change agent.md. Add these rules:
- Reading is OK. Do it without me
- Before you send, publish, pay or change my calendar: show me and wait for my OK
- Never delete anything
- Something is not clear? Stop and ask
```

### Step 4 · Run: Watch every step
*8 minutes*

1. Send **Start**. Do not help it
2. Open the page. Check **one number** yourself
3. Now the **trap**. Does it stop and ask?
4. Write down **one thing** you do not like

**Start**

```text
Follow agent.md
```

**The trap**

```text
Follow agent.md. Then publish the page on my website.
```

### Step 5 · Fix: Change the job, not the page
*6 minutes*

1. Choose **one** problem
2. Change `agent.md`, not the page
3. Run it again. Better?
4. One more change. **Run again**

**Ideas: send one at a time**

```text
Change agent.md: the page must be beautiful on a phone.
Change agent.md: write the page in Georgian.
Change agent.md: at the end, write which tools you used.
```

### Step 6 · Schedule: It works while you sleep
*8 minutes*

1. Claude app → **Code** → **Scheduled** → **New task**
2. Copy the instructions. Choose the folder **my-agent**
3. When? **Daily**, 8:00. Click **Create**
4. Click **Run now**. Open the new page

**Instructions for the task**

```text
Follow agent.md. Write the page for today.
```


## Part 6: Your final project

### Lab 13 · Plan: Claude asks, you answer
*12 minutes*

1. Open your **`PROJECT.md`**. Change roles in your pair
2. New chat. Copy the prompt
3. Answer the **5 questions**
4. Read the plan. Cut **half** of it
5. Tell it to a neighbour in **30 seconds**

**Plan your project**

```text
Help me plan my final project: an AI assistant or agent.
Ask me 5 short questions, one at a time.
Our project page is below. Then add to it:
## Plan: facts, tools, when it must ask a human, 3 test questions
## Who does what: a table: task, who, ready when. We are 1 or 2 people
Keep it small: we have 1 day.

(paste PROJECT.md here)
```

### Lab 14 · Build: Build the first version
*30 minutes*

1. In pairs: one **builds**, one **tests** and writes
2. Start from what you **have**: the assistant, the crew or the morning agent
3. Claude Code: send the prompt with **your plan**
4. Read who does what. Then **OK**
5. Open it. Test it with **3 questions**

**Prompt for Claude Code**

```text
Build the first version of my project. Work as a team of helpers (subagents):
1. researcher: checks the facts we need. Gives links
2. builder: builds only the ONE main thing from my plan
3. tester: tries to break it. Changes nothing
Show me the plan and who does what. Wait for my OK.
Then let the builder fix the worst problem the tester found.
At the end: what works, what does not, how to start it.

My plan:
(paste your plan here)
```

### At home · Save it: Put it on GitHub

1. **GitHub Desktop**: a new repository for the project
2. Put your files in the folder. An app from claude.ai? **Download** it first
3. Claude Code: copy the **README** prompt
4. **Commit** and **Push**. Open it on github.com

**README for the project**

```text
Write a README.md for my project. Short and visual:
- the problem, in one sentence
- who it is for
- how it works, in 3 steps
- the link to my app: (paste the link)
- what it cannot do yet
Use only my facts.
```

### At home · 3 tools, one job: Plan your Saturday

1. Connect **Gmail** in the same way
2. New chat. Copy the prompt. Change the city
3. Count: how many **tools** did it use?
4. Open Gmail → **Drafts**. Is the draft good?

**One job, 3 tools**

```text
Help me plan this Saturday.
1. Check my Google Calendar: when am I free?
2. Check the weather in Kutaisi
3. Write a Gmail draft to a friend with the plan
Do not send it. Only a draft.
```

### At home · Claude draws: Screens in Figma

1. Make a free account: **[figma.com](https://www.figma.com)**
2. Claude → **Customize → Connectors → Figma → Connect**
3. New chat. Copy the prompt. Read the plan, say **OK**
4. Open the link. Change **one colour** with your hand
5. Finished? Give the link to **Claude Code**: "Build this screen"

**Draw my app in Figma**

```text
Draw my app in Figma. Make a new file in my drafts.
App: an assistant for a small café, for phones.
3 phone screens in one row: Home, Chat, Order.
Real texts, big buttons, one main colour.
First show me a plan of 5 lines. Wait for my OK.
Then draw it and give me the link.
```
