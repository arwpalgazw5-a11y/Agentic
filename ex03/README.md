# Exercise 03 — Three Profiles, Two Formats

HR Dashboard exercise comparing structured labeled output against plain prose across three candidate profiles (including an incomplete `unknown` profile) using the Groq API.

## Files

- `profile.py`: Orchestrates loading `.env` and `candidates.txt`, runs both system prompts (`SYSTEM_PROMPT_LABELED` and `SYSTEM_PROMPT_PROSE`) with `temperature = 0.3`, and generates `index.html`.
- `candidates.txt`: Input profiles separated by `---`.
- `style.css`: Dashboard layout and card styles.
- `SKILLS.md`: Notes on prompt constraints, format robustness, and edge cases.
- `index.html`: Generated output (created when running `profile.py`).

## Setup & Usage

1. Create a `.env` file in this folder (or in `agent1/`) containing:
   ```env
   GROQ_API_KEY=your_key_here