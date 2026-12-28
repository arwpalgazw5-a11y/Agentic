# 42 Subject Explainer

## Task Name
42 Subject Explainer

## Context
Every time I open a new 42 exercise, I spend a long time understanding what it asks. I use this tool before I start coding.

## Input
The subject text, read from subject.txt.

## Expected Output
Simple English, friendly tone, max 300 words:
goal, files to submit, steps, common mistakes, one question to check my understanding.

## Constraints
- Never write the solution code.
- Never invent requirements that are not in the subject.
- If something is unclear, say so.

## Example
**Input:** Write a script hello.py that prints "Hello" followed by the user's name.
**Ideal output:**
Goal: a program that greets the user by name.
File to submit: hello.py
Steps: 1) Get the name. 2) Print "Hello" followed by the name.
Watch out: the exact file name and the spacing.
Question: which function reads input from the user?

## Tool 01

**Prompt used to generate tool_01.py:**
Based on tool_template.py, write tool_01.py that does the task in task_01.md.
Put the task rules in SYSTEM_PROMPT.
Read the input from subject.txt in the script's folder.
Use model openai/gpt-oss-120b, MAX_TOKENS 2000, TOOL_SECTION "TOOL_01_OUTPUT".
Escape the output with html.escape and set dir="auto" on each paragraph.
Use only the standard library. Give me the full file.

**What I had to fix and how many iterations it took:**
I fixed the API key in .env and added the missing dashboard markers. Then I asked for plain text, and then fixed the output that was one block and cut off.

**Why this tool is useful for me (2 sentences):**
It helps me understand a new 42 subject before I start coding. It shows me the files to submit and the mistakes to avoid without solving the exercise.