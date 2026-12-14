---
name: quiz-me
description: A short quiz about the course. Use when a student wants to test what they know, or writes /quiz-me.
argument-hint: "[day number or topic]"
---
Topic: $ARGUMENTS. If it is empty, use all days in `days/`.

Ask 5 questions, one at a time. Wait for each answer. Ask about real situations, not definitions. Example: "Your bot tells a customer a price that is not in your file. What do you change first?"
After each answer: right or wrong, and why, in one sentence.
At the end: the score, and the one page in `handbook/` to read next.
