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
(paste here)

Result:
(paste here)

**Format B — Bullet list:**
System prompt used:
(paste here)

Result:
(paste here)

**Format C — One-line verdict:**
System prompt used:
(paste here)

Result:
(paste here)

**My recommendation to the hiring committee:**
(2 sentences on which format you would choose and why)

---

## First Card
<!--
    Fill this in after Exercise 02.
    Document the prompts you used in profile.py.
-->

**System prompt used in profile.py:**
(paste here)

**User prompt template used in profile.py:**
(paste here)

**What would happen without the system prompt:**
(2 sentences)

---

## Format Robustness
<!--
    Fill this in after Exercise 03.
    Document what you learned from processing all 3 candidates.
-->

**Which candidate broke my format:**
(describe what happened)

**How I handled the incomplete profile:**
(describe your fix)

**How I adapted for the prose version (plot twist):**
(describe the change in your system prompt)

**3 rules for writing a robust system prompt:**
1. (rule one)
2. (rule two)
3. (rule three)
