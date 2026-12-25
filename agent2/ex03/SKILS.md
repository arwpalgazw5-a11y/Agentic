# SKILLS.md — Communications
<!--
    This is your Communications SKILLS.md.
    Do not overwrite your journalist or HR files.
    You now have 3 SKILLS.md files and will need all of them.

    Fill in each section as you complete the exercises.
    Raw data (test results, prompts pasted) goes in README.md.
    This file is for your insights, decisions, and reflections only.
-->

## Persona Combination
**What worked, what conflicted, how Test C compares (3 sentences):**
Combining HR's labeled sections with Rooba Haddad's warm voice worked well by making the posting both readable and inviting. The main conflict was pacing and density, because ATS-friendly structure prefers short scannable fields while storytelling expands paragraphs. Compared to Test A (dry ATS output) and Test B (narrative prose without clear fields), Test C is a balanced middle ground that still runs a bit long for automated filters.

**Which instruction the AI prioritized in Test C (1 sentence):**
When both were present in Test C, the AI prioritized the HR/ATS section structure first and applied the journalistic voice inside each section.


## Instruction Hierarchy
<!--
  Fill this in after Exercise 01.
  The prompts and results go in README.md - not here.
-->

**what changed and why hierarchy matters (2 sentences):**
In Step 1, the prompt asked for both a 5-line limit and an engaging opening without defining a tie-breaker, while Step 2 stated an explicit priority order between structure and voice. Explicit hierarchy matters because models otherwise guess which constraint to sacrifice, producing inconsistent length or missing ATS fields during evaluation.

**which instruction takes priority in a job posting, and why (1 sentence):**
Structure and required facts (role, team, contract, core requirements) should generally take priority first so candidates and ATS filters get accurate essentials, while narrative voice shapes the wording within those limits.

## First Posting
<!--
  Fill this in after Exercise 02.
  The system prompt and style reference go in README.md - not here.
-->

**Why I chose that specific excerpt as style reference (1 sentence):**
I chose Rooba Haddad's opening excerpt because it captures warmth, restraint, and craft in a short sample that fits naturally inside a job posting.

**How the style reference changed the output (2 sentences):**
Compared to relying on abstract labels alone, the excerpt kept the Backend Developer opening grounded and conversational while preserving the scannable requirements section. It also reminded me to enforce plain-text output in ex03 so Markdown symbols do not leak into index.html.


## Publish It
<!--
  Fill this in after Exercise 03.
  Which job was hardest and what changed for the language version go in README.md.
-->

**What surprised me about how the AI handled the language change (2 sentences):**
Even when adapting across different roles and contexts (such as Paris and bilingual requirements in Position 3), the model kept the core posting structure intact and wove the tone reference in naturally once `MAX_TOKENS` was raised to `2048`. It still needed explicit guardrails to stop echoing instructions or leaking Markdown symbols into the HTML.

**3 tips for consistent content across different inputs:**
1. Put structure and required facts ahead of style in an explicit hierarchy.
2. Anchor tone with a concrete excerpt rather than abstract adjectives alone.
3. Enforce strict output formatting rules (plain text, no extra commentary) and verify loop indentation before generating HTML.
