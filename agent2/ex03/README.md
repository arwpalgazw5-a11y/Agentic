# Exercise 03: Publish It

## Batch Generation Summary
Generated all three job postings from `jobs.txt` into `index.html` using `openai/gpt-oss-120b` with `MAX_TOKENS = 2048` and a `for index, job in enumerate(jobs, start=1)` loop in `posting.py`:
- Position 1: Backend Developer
- Position 2: Lead Brand Designer
- Position 3: Head of Customer Success

## Hardest Job
Head of Customer Success was the hardest brief to balance because it combines leadership scope (managing 5 CSMs), on-site Paris constraints, CRM and retention requirements, and bilingual expectations (English and French) while keeping the structure scannable.

## Language Version Changes
Enforced plain-text output rules (no Markdown symbols, no preamble, and no repeated prompt/dividers) alongside the ATS-first hierarchy and journalistic voice so all three postings rendered cleanly in `index.html`.
