> This is an example. The project and the numbers are made up.

# Dorm Rules Assistant

**In one line:** We help new students in our dormitory to get clear answers about dorm rules, without a crowded group chat.

## Problem
New students have questions about dorm rules. Today they ask in a big group chat or ask the guard. The answers are sometimes different. It happens every week, mostly in September.

## User
New students in our dormitory. About 200 people live there.

## Solution
A student asks a question in a simple chat. They get one clear answer from the written rules. If the rules do not say, they learn who to ask.

## How it works
1. A student types a question.
2. Our Python app finds the matching part in the rules.
3. Claude writes the answer, only from that part.
4. Nothing found? It says "I don't know" and who to ask.

## Results
**Exam score: 6/10 at first, 9/10 at the end.**

Two students tried it:
- One said it is faster than the chat.
- One wanted the laundry times.

## Decisions
| What we decided | Why |
|---|---|
| Smaller pieces of text | The search found the wrong rule |
| "I don't know" is OK | A wrong rule is worse than no answer |

## What it cannot do yet
- It knows nothing personal: room, payments, guests.
- It does not work for other dormitories.

## Who did what
- One of us built the app. The other tested it and wrote this page. We changed roles every day.

## Next step
Ask 5 new students this week. Then add the laundry times.
