# Day 2: Vibe coding and your own website

You describe a website and Claude Code builds it. You put it online, learn to work like a pro, and build a site for a client.

🖥️ [Open the slides](https://applied-ai-day2-tech.manjom.workers.dev)

> **Were you here?** Use this page to find a prompt again.
> **Were you absent?** Do only **Must do** (about 1 hour). Or open this folder in Claude Code and write `/catch-up 2`.

## Must do

1. **Steps 1, 2 and 3**: folder, build, improve (25 min)
2. **Steps 5 and 6**: publish and go live (15 min)
3. **Lab 5, Rules** and **Lab 6, Find the bug** (20 min)
4. **Lab 10 and Lab 11**: a site for one real person, a friend or your family (as long as you like)
5. **Student gifts**: ask for the free [GitHub Student Pack](https://education.github.com/pack). The answer can take days (5 min)

**You are ready for the next day when:** your website opens on your phone, and your folder has a `CLAUDE.md`.

## 3 check questions

1. What is the difference between commit and push?
2. Claude writes prices in dollars every time. Where do you fix it, so it never happens again?
3. Something is broken. What do you ask Claude BEFORE "fix it"?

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
*18 minutes*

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
*12 minutes*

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
*12 minutes*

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
*14 minutes*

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


## Part 6: The terminal and Cloudflare

### Lab 8 · Terminal: 5 words for the terminal
*8 minutes*

Mac: the app **Terminal**. Windows: **PowerShell**

Write, then press **Enter**:

1. `pwd`
2. `ls`
3. `mkdir hello`
4. `cd hello`
5. `node -v`

Do you see a number, like **v24**? Great, Node.js works

### Lab 9 · Wrangler: One line, and it is online
*20 minutes*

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


## Part 7: A real client

### Lab 10 · The client: Your neighbour is your client
*15 minutes*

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

### Lab 11 · Build it: From brief to website
*30 minutes*

1. New **empty folder**. Open it in Claude Code
2. Copy the prompt. Paste the **brief**
3. Look at Claude's table: what is **not done**?
4. Show the client. They can ask for **3 changes**
5. Put it online: GitHub **or** Cloudflare

**Prompt for Claude Code**

```text
Build a one-page website from this brief.
Use only these facts. Where you see "?", leave an empty place and tell me.
It must look good on a phone.
When you finish, check it yourself against every line of the brief. Show me a table: line, done or not.

(paste the brief here)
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
