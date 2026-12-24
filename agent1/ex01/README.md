# Exercise 01 — Format as a Constraint

## Overview
Evaluated how strict output formatting constraints (`Format as a Constraint`) affect HR screening outputs when enforced via `System instructions`:
- **Format A (Labeled fields):** Fixed schema (`Name`, `Experience`, `Skills`, `Summary`) for **Alice Martin** (5 years in marketing; SEO, copywriting, project management).
- **Format B (Bullet list):** Concise bullet points with no intro/conclusion and one sentence max per bullet (tested on **Sophie**).
- **Format C (One-line verdict):** Single-sentence decision prefixed with `SHORTLIST:` or `PASS:` (tested on **Sophie**).

## Environment & Methodology
- OS / Editor: Windows, VS Code (`README.md`, `SKILLS.md`).
- Tool & AI Model: **Google AI Studio** (`Temporary chat`, isolated `System instructions`), **Gemini Hydrogen** (as shown in the Format A run; verify if B/C used a different model).
- Full system prompts, raw outputs, and notes are documented in `SKILLS.md`.

## Comparison Summary
| Format | Best For | Trade-off |
| :--- | :--- | :--- |
| **Format A (Labeled fields)** | ATS parsing & consistent side-by-side comparison | Less narrative nuance |
| **Format B (Bullet list)** | Quick human scanning | Less uniform for automated parsers |
| **Format C (One-line verdict)** | Fast initial triage (`SHORTLIST` / `PASS`) | Minimal supporting detail |

## Recommendation
**Format A (Labeled fields)** is the strongest choice for the hiring committee as a default standard because its fixed labels make automated ATS extraction and candidate comparison reliable, while **Format C** works well as a secondary quick-triage signal.