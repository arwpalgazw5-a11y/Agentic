# SKILLS.md — HR Recruiter


## System Prompt Observations

**Test A result (everything in one message):**
- Run 1:**Candidate summary: Alice Martin**

Alice is a marketing professional with 5 years of experience and skills in SEO, copywriting and project management. This mix suggests she could both produce content that performs in search and coordinate the work needed to deliver it. She looks like a potential fit for roles such as Content Marketing Manager, SEO Specialist or Digital Marketing Project Lead.

**To explore in a screening call:**
- Which measurable results has she achieved, such as organic traffic growth, rankings or conversions?
- What size of projects, budgets and teams has she managed?
- Which tools does she use (e.g. Google Analytics, Semrush, a CMS)?
- What kind of role is she looking for, and what are her salary expectations and availability?

**Recommendation:** Worth a screening call if the role centres on content or SEO. The profile is too brief to assess seniority or achievements, so I'd ask for a full CV first.
- Run 2:**Candidate summary: Alice Martin**

Alice is a marketing professional with 5 years of experience, bringing skills in SEO, copywriting and project management. This mix suggests she could both create search-friendly content and coordinate the work around it, which may suit roles such as Content Marketing Manager, SEO Specialist or Marketing Project Lead.

**To explore in a screening call:**
- Which measurable results has she delivered, such as organic traffic growth, conversions or campaign performance?
- What size of projects and teams has she managed, and which SEO and project management tools does she use?
- Which industries has she worked in, and what kind of role is she looking for next?
- Run 3:**Candidate summary: Alice Martin**

Alice is a marketing professional with 5 years of experience and skills in SEO, copywriting and project management. This mix suggests she could both create search-friendly content and coordinate the campaigns around it, making her a potential fit for roles such as content marketing manager, SEO specialist or marketing project lead.

**To explore at screening:**

- Ask for measurable SEO and copywriting results, such as organic traffic growth, rankings or conversion rates.
- Clarify the scope of her project management experience, including budgets, team size and tools used.
- Confirm the industries she has worked in, her current role, salary expectations and availability.
**Overall Assessment:** Alice is a well-rounded marketing candidate with a combination of creative and organizational skills, making her a potential fit for marketing roles.
**Test B result (with system prompt):**
Alice Martin is a marketing professional with 5 years of experience. Her core skills include SEO, copywriting, and project management.

**Why the system prompt approach is more reliable:**
Putting the rules in a system prompt separates fixed constraints from the candidate data, so the model cannot drift into extra headings, bullets, or commentary between runs. In Test A, wording and structure changed across all three attempts, while Test B stayed identical in plain text every time. That predictability is what makes automation and ATS parsing reliable across many profiles.
---

## Format Tests
<!--
    Fill this in after Exercise 01.
    Document the 3 format experiments.
-->

**Format A — Labeled fields:**
System prompt used:
You are an HR recruiter at a tech company that uses ATS software.
Respond using ONLY these labeled fields, one per line:
Name:
Experience:
Skills:
Summary:
Never add greetings, opinions, or extra commentary.

Result:
Name: Alice Martin
Experience: 5 years in marketing
Skills: SEO, copywriting, project management
Summary: Marketing professional with 5 years of experience specializing in SEO, copywriting, and project management.
**Format B — Bullet list:**
System prompt used:
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum

Result:
* Sophie brings solid leadership experience with three years as a customer support manager.
* Her skills in conflict resolution and CRM tools align well with senior client-facing and operational roles.
* Fluency in English makes her a strong candidate for international teams or English-speaking markets.
* Her Bachelor in Business Administration provides a relevant educational foundation for management positions.
* An initial screening call should explore the size of the teams she has managed and the specific CRM software she has used.

**Format C — One-line verdict:**
System prompt used:
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.

Result:
SHORTLIST: Sophie possesses three years of relevant customer support management experience, a Business Administration degree, and essential skills in CRM tools, conflict resolution, and fluent English.

**My recommendation to the hiring committee:**
I would recommend Format A (Labeled fields) for the hiring committee because it enforces a strict, predictable schema (Name, Experience, Skills, Summary) that is easiest for ATS parsing and consistent comparison across candidates. While Format B and Format C are useful for quick scanning or triage, Format A keeps structured facts intact without relying on ad-hoc phrasing.

---

## First Card

**System prompt used in profile.py:**
You are an HR assistant reviewing candidate profiles for a structured dashboard.
Follow this exact output format for every candidate, using only facts present in the input:

Role: <role or Unknown>
Experience: <years/summary or Unknown>
Key Skills: <comma-separated skills or Unknown>
Summary: <1-2 concise sentences>

Do not add extra commentary, markdown fences, or invented details.

**User prompt template used in profile.py:**
Summarize this candidate profile using the exact format in your instructions:

{candidate_profile}

**What would happen without these constraints:**
Without a fixed schema and low temperature (`0.3`), the model could return inconsistent layouts, extra commentary, or markdown blocks that break the card styling. That would make automated parsing and side-by-side HR comparison unreliable.

## Format Robustness
<!--
    Fill this in after Exercise 03.
    Document what you learned from processing all 3 candidates.
-->

**which candidate broke my format:**
Candidate 3 (`unknown`) stressed the format rather than breaking it: all fields were `unknown` with no extra details, which is the case most likely to trigger hallucination or broken fields. In the actual run, both the labeled and prose cards stayed intact without markdown fences or extra commentary.

**How I handled the incomplete profile:**
I explicitly restricted both system prompts to facts present in the input, required `Unknown` for missing labeled fields (and stating that details are not provided in the summary), and forbade guessing or extrapolating missing information.

**How I adapted for the prose version (plot twist):**
I changed `SYSTEM_PROMPT_PROSE` to require a single concise paragraph while explicitly banning field labels, colons, bullet points, headings, and markdown fences, keeping the same anti-hallucination rule for incomplete profiles.

**3 rules for writing a robust system prompt:**
1. Define a strict output schema and explicitly forbid extra commentary, headings, or markdown fences.
2. Add an explicit missing-data fallback (`Unknown` / unavailable) and ban guessing or inventing facts.
3. Pair clear format constraints with a low temperature (such as `0.3`) and test against edge cases like incomplete profiles.