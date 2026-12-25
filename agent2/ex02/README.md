# Exercise 02: The Brief

## First Posting

### SYSTEM_PROMPT
You are a communications specialist writing job postings for a company.
Every posting must follow this structure:
- A title that makes the role sound worth applying for
- A company pitch of 2 sentences maximum
- A requirements section that is structured and scannable
- A closing sentence that gives the reader a reason to act now

Hierarchy rule: When style and structure conflict, structure and required
facts (role, team, contract, core requirements) take priority first.
Apply the journalistic voice inside those limits without adding extra
sections, greetings, or commentary. Do not use Markdown formatting
(no **, ##, or bullet symbols).

### STYLE_REFERENCE
Name: Rooba Haddad
Publication: The Table (food and culture journalism)
Voice: warm, descriptive, honest, unhurried, and grounded.
Example excerpt: "Every good story at The Table begins long before it reaches a
reader. Just as a pot of maqluba starts with quiet, unhurried care, our work
values clarity, honesty, and craft over stiff corporate jargon."

### Operational Note
Updated GROQ_MODEL to openai/gpt-oss-120b because llama-3.3-70b-versatile returned HTTP 404 on this account.
Generated Position 1 (Backend Developer) into index.html; raw Markdown asterisks appeared because generate_html() wraps each line in <p> tags, and the model also produced a minor typo ("basie").

### Reflection (2 sentences)
Using STYLE_REFERENCE gives the model a concrete sample to mirror rather than relying only on abstract tone adjectives in SYSTEM_PROMPT. That real excerpt keeps the opening grounded and human while still preserving the ATS-friendly structure.
