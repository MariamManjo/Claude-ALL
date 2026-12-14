# 3 · Claude Code

Claude works in a folder on your computer. It reads, writes and runs files. You need a paid Claude plan.

**Easy way:** the Claude app → **Code** → choose a folder.
**Terminal:** [install it](https://code.claude.com/docs/en/setup), go to your folder, write `claude`.

## The flow

1. **Empty folder** for a new project.
2. **Say what you want:** for whom, what it must have, what it must not have.
3. **Plan first** for big things: `Make a plan. Do not build yet.`
4. **Look at the result.** Change one thing at a time.
5. **Save:** `Commit this.`

## Copy these

**New project**
```text
I want to build: (one sentence)
For: (who)
It must have: (3 things)
Ask me questions first, one at a time. Then show a plan of 5 lines. Wait for my OK.
```

**An error**
```text
I see this error: (paste it)
Explain it in one sentence. Find the real reason. Fix only that.
Then show me that it works.
```

**Before you publish**
```text
Check this folder before I publish it.
Look for: passwords, keys, private data, broken links, bad look on a phone.
Give me a list. Do not change anything.
```

**I do not understand**
```text
Explain this file to a person who never wrote code. Maximum 8 lines.
```

## Useful commands

| | |
|---|---|
| `/init` | Writes `CLAUDE.md`, the notes about your project |
| `/clear` | Clean desk. Use it for a new topic |
| `/compact` | Makes a long chat shorter |
| `/model` | Choose another Claude |
| `Esc` | Stop |

## Your files that teach Claude

| File | What it does |
|---|---|
| `CLAUDE.md` | Rules for this project. Claude reads it every time |
| `.claude/skills/NAME/SKILL.md` | A recipe. Start it with `/NAME` |
| `.claude/agents/NAME.md` | A helper with one job |

This repo has all three. Open them and look: they are only text.
