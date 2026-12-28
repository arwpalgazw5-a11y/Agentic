# Peer-Eval Coach

## Task Name
Peer-Eval Coach

## Context
Before each peer-evaluation, I need to check that I can explain my code. I use this tool after finishing an exercise.

## Input
My code, read from code.py.

## Expected Output
5 questions from easy to hard, each with a short hint, in simple English, friendly tone, max 150 words.

## Constraints
- Ask only about the given code.
- Never rewrite the code.
- Never give full answers.

## Example
**Input:** def add(a, b): return a + b
**Ideal output:**
1) What does this function do? (Hint: look at return)
2) What happens if we pass two strings instead of numbers? (Hint: what + does with strings)

## Tool 02

**Prompt used to generate tool_02.py:**
Based on tool_template.py, write tool_02.py that does the task in task_02.md.
Put the task rules in SYSTEM_PROMPT.
Read the input from code.py in the script's folder as text. Do not run it.
Use model openai/gpt-oss-120b, MAX_TOKENS 2000, TOOL_SECTION "TOOL_02_OUTPUT".
Find .env in the script's folder or its parent folder.
Find dashboard/index.html relative to the script's folder.
Plain text, no Markdown. Exactly 5 numbered questions, each followed by its hint on a new line.
Do not truncate the response. Put each line in its own <p>, escaped with html.escape.
Use only the standard library. Give me the full file.

**How this prompt differed from Exercise 01 and why:**
This prompt defined the output format and file paths and forbade truncation from the start, because Tool 01 had problems with Markdown and cut-off text.

**How this tool complements the first one (2 sentences):**
The first tool helps me understand a subject before coding. This one checks that I understand my code before peer-evaluation.