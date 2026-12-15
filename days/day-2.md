# Day 2: Vibe coding and your own website

You describe a website and Claude Code builds it. You put it online, learn to work like a pro, make your own skills, and build a site for a client.

🖥️ [Open the slides](https://applied-ai-day2-tech.manjom.workers.dev)

> **Were you here?** Use this page to find a prompt again.
> **Were you absent?** Do only **Must do** (about 1 hour). Or open this folder in Claude Code and write `/catch-up 2`.

## Must do

1. **Steps 1, 2 and 3**: folder, build, improve (25 min)
2. **Steps 5 and 6**: publish and go live (15 min)
3. **Lab 5, Rules** (10 min)
4. **Lab 9, Your own skill** and **Lab 10, Test the skill** (21 min). You need your `my-prompts` from Day 1
5. **Lab 13, No prompt!**: a site for one real person, a friend or your family (as long as you like)
6. **Student gifts**: ask for the free [GitHub Student Pack](https://education.github.com/pack). The answer can take days (5 min)
7. **Project page**: do "Project · Page 2" for your `PROJECT.md` (8 min). Look at the [finished example](../project/example.md)

**You are ready for the next day when:** your website opens on your phone, and your folder has a `CLAUDE.md` and one skill that works.

## 3 check questions

1. What is the difference between commit and push?
2. Claude writes prices in dollars every time. Where do you fix it, so it never happens again?
3. You write the same prompt every week. What do you make from it, and which line tells Claude when to use it?

---

# All labs and prompts

## Part 1: What is vibe coding?


## Part 2: How a website works

### Lab 1 · Change the news: Write your own headline
*8 minutes*

1. Open any **news site** in Chrome
2. Right-click the page → **Inspect**
3. Click the **arrow**  at the top left of the panel. Then click the **headline**
4. In the **highlighted line**, double-click the text. Write your own news. Press **Enter**
5. Now **reload** the page. What happened?


## Part 3: GitHub: save it, share it


## Part 4: One flow: from idea to live site

### Step 1 · Folder: Make an empty project
*5 minutes*

1. Open **GitHub Desktop**. Sign in
2. **File → New repository**
3. Name: `yourname.github.io`
4. Click **Create repository**

### Step 2 · Build: Claude Code builds your site
*12 minutes*

1. Open **Claude** → **Code**
2. Under the message box: choose **Local**
3. Click the **folder** next to it → **Open folder…** → `yourname.github.io`
4. Copy the prompt. Write **your own** name and facts
5. Claude asks? Read it → **Allow**
6. Click `index.html` in the chat. Your site!

**Your website**

```text
Make a website in this folder. The file name is index.html

Name: Nika's coffee shop
Facts: coffee 5, cake 8, sandwich 10.
Open every day, 9:00-20:00
Style: warm colours, big letters
It must look good on a phone.
Use only my facts. Do not invent anything.
```

### Step 3 · Improve: Make it yours
*12 minutes*

In the **same session**:

1. Ask for **one** change. Look at the site
2. Do it **3 times**
3. Show your neighbour. Can they say **what the site is about** in 5 seconds?

**Ideas: send one at a time**

```text
Make the title bigger and dark green.
Add a dark mode button.
When I click the title, drop coffee cups from the top.
```

### Step 4 · README: Explain your project
*6 minutes*

A **README** is the first page people see on GitHub

1. Copy the prompt. Write **your** link
2. Send it to Claude Code
3. Read it. Is everything **true**?

**README**

```text
Write a README.md for this website. Make it visual: a title with an emoji, one sentence, a table, and a link to https://yourname.github.io
Short and simple.
```

### Step 5 · Publish: Send it to GitHub
*8 minutes*

1. Go back to **GitHub Desktop**
2. Look left: `index.html` and `README.md` are **already there**!
3. Do the **4 steps** on the right
4. Open your project on **[github.com](https://github.com)**. Do you see your README?

### Step 6 · Live: Show it to the world
*10 minutes*

1. Open your repository on **[github.com](https://github.com)**
2. **Settings → Pages**
3. Branch: choose **main** → **Save**
4. Wait a few minutes
5. Open `yourname.github.io` **on your phone**
6. Send the link to the group chat

### Lab 2 · Push: Change your live site
*10 minutes*

1. In the **same session**, ask for one change
2. Look at GitHub Desktop: **red = old, green = new**
3. Click the **2 buttons** on the right
4. Wait a little. Reload your site **on your phone**

### Lab 3 · Undo: Break it, then save it
*8 minutes*

1. In the **same session**: **"Make my site as ugly as possible"**
2. GitHub Desktop: **Commit** → **Push**
3. Show your neighbour. Laugh 😄
4. Now go back: **History** → right-click the ugly commit → **Revert Changes in Commit**
5. **Push** again. Your good site is back!


## Part 5: Claude Code like a pro

### Lab 4 · Plan first: Add a small tool
*12 minutes*

Same folder, **new session**

1. Change the idea, or keep it
2. Send it. Answer the questions
3. Read the plan. **Change one line** of it
4. Write **OK**. Now it builds
5. Try your tool with a friend

**Prompt**

```text
I want one more page on my website: tool.html
It is a small tool: split the bill with friends.
You write the money and the number of people. It shows how much each person pays.

Do not build yet.
Ask me 3 questions first, one at a time.
Then show me a plan of 5 lines. Wait for my OK.
```

### Lab 5 · Rules: Teach it once
*10 minutes*

1. Send **Prompt 1**. Look at `menu.html`: is there **₾**? Is there a link back?
2. Send **Prompt 2**: your rules
3. **New session.** Write: "Delete menu.html"
4. Send **Prompt 1** again. What changed?

**Prompt 1**

```text
Make a page menu.html: coffee 5, cake 8, tea 4.
```

**Prompt 2 · your rules**

```text
Make a file CLAUDE.md in this folder with these rules:
- Money is always in lari: 5 ₾. Never $.
- Short words. A child must understand.
- Every page has the same colours and a link to the first page.
- Never invent facts. Ask me.
```

### Lab 6 · Find the bug: 5 + 8 = 58 ?!
*10 minutes*

1. Send **Prompt 1**. Open `bug.html`
2. Press **Count**. What do you see?
3. Guess **why**. Tell your neighbour
4. Send **Prompt 2**. Was your guess right?
5. Write **"OK, fix it"**. Test again

**Prompt 1 · a page with a bug**

```text
Make a file bug.html with exactly this code. Do not fix anything.

<h1>How much?</h1>
Coffee <input id="a" value="5">
Cake <input id="b" value="8">
<button onclick="count()">Count</button>
<h2 id="sum"></h2>
<script>
function count() {
  let a = document.getElementById("a").value
  let b = document.getElementById("b").value
  document.getElementById("sum").innerText = a + b + " lari"
}
</script>
```

**Prompt 2**

```text
In bug.html I press Count. It shows 58 lari. It must show 13.
First tell me the reason in one simple sentence. Wait.
Then fix only that.
```

### Lab 7 · Your first helper: One builds, one breaks
*12 minutes*

1. Send **Prompt 1**. Claude asks? **Allow**
2. Open the file `tester.md`. It is only **text**!
3. Send **Prompt 2**
4. Choose **one** problem. Ask Claude to fix it
5. Now test your own **tool.html**

**Prompt 1 · make the helper**

```text
Make a helper for this project: .claude/agents/tester.md
Name: tester. It tries to break my pages. It never changes files.
It checks: empty boxes, 0, very big numbers, letters, a small phone screen, wrong facts.
It gives me a table: what I tried, what happened, OK or PROBLEM.
Only the 6 most important problems.
```

**Prompt 2 · use it**

```text
Use the tester helper on bug.html. Show me its table. Do not fix anything.
```


## Part 6: Skills: teach Claude your job

### Lab 8 · Ready skill: Install a design skill
*14 minutes*

1. GitHub Desktop: **Commit** first. Your save point!
2. Claude Code: **+** → **Add plugins**
3. Find **frontend-design**. Read what it does. Install it
4. **New session**, your site folder. Copy the prompt
5. Better? **Commit**. Worse? Discard the changes

**Prompt for Claude Code**

```text
Use the frontend-design skill.
Redesign index.html. Keep every word and every price.
One file, no libraries.
```

### Lab 9 · Your own skill: Your prompt becomes a skill
*14 minutes*

1. Open your file **my-prompts** from yesterday
2. Put your best prompt into the prompt on the right
3. Send it. It asks for permission? Read → **Allow**
4. Open `SKILL.md`. Find the sentence about **when**
5. Is it true? Change it with your own words

**Prompt for Claude Code**

```text
Make a skill in this project from my saved prompt.
1. File: .claude/skills/NAME/SKILL.md. Choose a short NAME
2. description: what it does, and when to use it. Use words that people really say
3. Keep my rules. Do not add new ones
4. The empty places {{...}} are what I write after the command
At the end show me the name, and one example that I can copy.

<my_prompt>
PUT YOUR PROMPT FROM my-prompts HERE
</my_prompt>
```

### Lab 10 · Test the skill: Does it really work?
*7 minutes*

**New session**, the same folder. Three tests:

1. **Easy:** write **/** and the name of your skill, then a normal example
2. **Alone:** only describe the job. Did Claude find the skill?
3. **Trick:** ask for something against your rules

Count: **? / 3**

**Your 3 tests**

```text
1. Easy:  /NAME  a normal message
2. Alone: describe the job. Do not write /NAME
3. Trick: ask for something that is against the rules
```

### Lab 11 · A skill with steps: Check before you publish
*10 minutes*

1. Copy the prompt. **Allow**
2. Write: **"Is my site ready?"**
3. Read the table. Are all facts **true**?
4. Fix **one** problem. Ask again
5. READY? **Commit** → **Push**

**Prompt for Claude Code**

```text
Make a skill: .claude/skills/site-check/SKILL.md
Use it before I publish my site, or when I ask "is my site ready?"
It checks every html file:
1. Facts: list every price, date and name. I check them myself
2. Private: is there a phone number, a home address, an email or a key?
3. Links: does every link go to a page that exists?
4. Phone: is there a viewport line?
Show a table: check, OK or PROBLEM, where. Change nothing.
Last line: READY or NOT READY.
```


## Part 7: Watch: one line, and it is online

### Watch, or do it at home: One line, and it is online

1. Send the prompt to Claude Code. Look: is there a folder **public**?
2. Make a free account: **[dash.cloudflare.com](https://dash.cloudflare.com/sign-up)**
3. Open the terminal **in your site folder**
4. Write line **1**. The browser opens: read, then allow
5. Write line **2**. Open your new link!

**Prompt for Claude Code**

```text
Prepare my website for Cloudflare.
1. Make a folder "public".
   Copy only the files of my website into it.
2. Make a file wrangler.jsonc with:
   name: my-first-site
   compatibility_date: 2026-12-01
   assets directory: ./public
Do not publish.
```


## Part 8: A real client

### Lab 12 · The client: Your neighbour is your client
*12 minutes*

They need a website. **You** are the studio.

1. Copy the prompt into a **new chat**
2. Ask your neighbour the **5 questions**
3. Send the answers. Claude writes the **brief**
4. The client reads it and says **yes** or **change it**
5. Swap!

**Prompt**

```text
You help me talk to a client. My client sits next to me.
Give me 5 short questions about their website: who is it for, what must people do there, which facts, which style, what must NOT be there.
Only the 5 questions. I will ask them and write the answers here.
Then write a brief of 8 lines. Mark everything we do not know with "?".
```

### Lab 13 · No prompt!: Build it for your client
*25 minutes*

New **empty folder**. Write the prompt **yourself**. Then check:

- Only **true** facts? What was "?" in the brief stays empty
- Does it look good on a **phone**?
- What does `/site-check` say?
- Does the **client** say yes? They get **3 changes**

4 / 4? Put it online like this morning

<details><summary>Try first, then look here</summary>

**Prompt for Claude Code**

```text
Build a one-page website from this brief.
Use only these facts. Where you see "?", leave an empty place and tell me.
It must look good on a phone.
When you finish, check it yourself against every line of the brief. Show me a table: line, done or not.

(paste the brief here)
```

</details>

### Project · Page 2: Your offer in 30 seconds
*8 minutes*

1. What did your **3 people** say? Put it into the page
2. Copy the prompt. Paste your **`PROJECT.md`**
3. Answer the hard question about your **weakest sentence**
4. Save `PROJECT.md` in your website folder. **Commit** → **Push**
5. Pitch to another team: **30 seconds**, no laptop

**Page 2 · Offer**

```text
This is our project page. Add 3 parts. Do not change the other parts.
## Solution: 3 sentences, no technical words
## First version: the ONE thing it does. And 3 things it does NOT do yet
## What people said: an empty table: who (no names), what they said, what we learned
Then read the page like an investor: which sentence is the weakest? Ask us one question about it.
<page>
(paste PROJECT.md here)
</page>
```

### At home · Your own name: Connect your free domain

1. Take your free domain: **[education.github.com/pack](https://education.github.com/pack)**
2. GitHub: your site → **Settings → Pages → Custom domain**. Write it, **Save**
3. Send the prompt to Claude. It tells you what to write at the domain shop
4. Wait. Then tick **Enforce HTTPS**

**Connect my domain**

```text
My site is YOURNAME.github.io
My new domain is YOURDOMAIN, from (the name of the shop).
Read the GitHub Pages page about custom domains.
Give me a table: what I write in the DNS settings.
Then tell me how I can check that it works.
Maximum 10 lines.
```
