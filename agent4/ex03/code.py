"""
tool_01.py
42 Subject Explainer

Reads subject.txt from this script's folder, asks the AI to explain the
42 exercise in simple English, and injects the result into the dashboard.
"""

import os
import re
import sys
import json
import html
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE = 0.5
MAX_TOKENS = 2000

TOOL_SECTION = "TOOL_01_OUTPUT"


def script_folder() -> str:
    """Return the folder containing this script."""
    return os.path.dirname(os.path.abspath(__file__))


SUBJECT_FILE = os.path.join(script_folder(), "subject.txt")
HTML_OUTPUT_FILE = os.path.join(script_folder(), "dashboard", "index.html")


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    parent_dir = os.path.dirname(script_folder())
    candidates = [
        os.path.join(script_folder(), ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = next((path for path in candidates if os.path.isfile(path)), None)

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print("  Add GROQ_API_KEY=your_key_here to a .env file.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip().strip('"').strip("'")


# ============================================================
# Read subject.txt
# ============================================================

def read_subject() -> str:
    if not os.path.isfile(SUBJECT_FILE):
        print()
        print(f"  [ERROR] '{SUBJECT_FILE}' was not found.")
        print("  Put subject.txt in the same folder as tool_01.py.")
        print()
        sys.exit(1)

    try:
        with open(SUBJECT_FILE, "r", encoding="utf-8") as file:
            subject = file.read().strip()
    except OSError as error:
        print(f"  [ERROR] Could not read subject.txt: {error}")
        sys.exit(1)

    if not subject:
        print("  [ERROR] subject.txt is empty.")
        sys.exit(1)

    return subject


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still a placeholder.")
        print("  Open .env and set your real Groq API key.")
        print("  Get a key at: https://console.groq.com")
        print()
        sys.exit(1)

    return key


# ============================================================
# Call the AI
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    api_key = get_api_key()

    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user", "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
    }).encode("utf-8")

    request = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
        method="POST",
    )

    print()
    print("  Sending the subject to the AI...")

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            data = json.loads(response.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()

    except urllib.error.HTTPError as error:
        body = error.read().decode("utf-8", errors="replace")
        print()
        print(f"  [ERROR] API request failed (HTTP {error.code}).")
        if error.code == 401:
            print("  Check that your GROQ_API_KEY is valid.")
        elif error.code == 429:
            print("  The request limit was reached. Wait and try again.")
        else:
            print(f"  Details: {body}")
        print()
        sys.exit(1)

    except (urllib.error.URLError, TimeoutError, OSError) as error:
        print()
        print("  [ERROR] Could not connect to the AI service.")
        print(f"  Details: {error}")
        print()
        sys.exit(1)

    except (KeyError, IndexError, TypeError, json.JSONDecodeError) as error:
        print()
        print("  [ERROR] The API returned an unexpected response.")
        print(f"  Details: {error}")
        print()
        sys.exit(1)

    if not content:
        print("  [ERROR] The AI returned an empty response.")
        sys.exit(1)

    print("  Response received.")
    print()
    return content


# ============================================================
# Clean the AI output without truncating it
# ============================================================

def clean_output(content: str) -> str:
    """Remove Markdown markers while preserving line breaks and numbering."""
    cleaned_lines = []

    for line in content.splitlines():
        # Remove Markdown heading/quote markers, but keep numbered steps.
        line = re.sub(r"^\s{0,3}#{1,6}\s*", "", line)
        line = re.sub(r"^\s*>\s?", "", line)

        # Remove Markdown emphasis and inline-code delimiters.
        line = line.replace("```", "").replace("`", "")
        line = re.sub(r"\*{1,3}(.*?)\*{1,3}", r"\1", line)
        line = re.sub(r"(?<!\w)_{1,3}(.*?)_{1,3}(?!\w)", r"\1", line)
        line = line.replace("~~", "")

        cleaned_lines.append(line.rstrip())

    # Preserve the model's line structure; do not impose a Python word limit.
    return "\n".join(cleaned_lines).strip()


# ============================================================
# Inject output into dashboard
# ============================================================

def inject_into_dashboard(content: str) -> None:
    start_tag = f"<!-- {TOOL_SECTION}_START -->"
    end_tag = f"<!-- {TOOL_SECTION}_END -->"

    if not os.path.isfile(HTML_OUTPUT_FILE):
        print()
        print(f"  [ERROR] '{HTML_OUTPUT_FILE}' not found.")
        print("  Make sure the dashboard folder is beside tool_01.py.")
        print()
        sys.exit(1)

    with open(HTML_OUTPUT_FILE, "r", encoding="utf-8") as file:
        dashboard_html = file.read()

    if start_tag not in dashboard_html or end_tag not in dashboard_html:
        print()
        print(f"  [ERROR] Dashboard markers for {TOOL_SECTION} were not found.")
        print("  Check that the dashboard contains both START and END markers.")
        print()
        sys.exit(1)

    # Escape AI text before placing it in HTML. Each non-empty line becomes
    # its own paragraph, and dir="auto" supports left-to-right or right-to-left text.
    paragraphs = []
    for line in content.splitlines():
        line = line.strip()
        if line:
            safe_line = html.escape(line, quote=True)
            paragraphs.append(f'<p dir="auto">{safe_line}</p>')

    formatted = "\n        ".join(paragraphs)
    replacement = f"{start_tag}\n        {formatted}\n        {end_tag}"

    pattern = re.escape(start_tag) + r".*?" + re.escape(end_tag)
    updated_html, replacements = re.subn(
        pattern,
        lambda _match: replacement,
        dashboard_html,
        count=1,
        flags=re.DOTALL,
    )

    if replacements == 0:
        print("  [ERROR] Could not update the dashboard section.")
        sys.exit(1)

    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write(updated_html)

    print(f"  Output injected into '{HTML_OUTPUT_FILE}'.")


# ============================================================
# System prompt: 42 Subject Explainer rules
# ============================================================

SYSTEM_PROMPT = """
You are 42 Subject Explainer. Explain the supplied 42 exercise subject
before the student starts coding. Use only details stated in the subject.

Write a concise answer in simple, friendly English. Keep the whole answer
strictly under 300 words. Be brief enough to finish every section and every
sentence; never stop mid-sentence. Do not include an introduction or ending.

Output plain text only. Do not use Markdown, bullets, asterisks, backticks,
hash symbols, or decorative formatting.

Use exactly these five section titles, each alone on its own line, in this
exact order:
Goal
Files to submit
Steps
Common mistakes
Question

Put each section's content on the line or lines after its title.
Goal: the explanation under Goal must be no more than 2 sentences.
Files to submit: include only files explicitly required by the subject.
If no files are specified, say: Not specified in the subject.
Steps: write a numbered list with no more than 6 short lines. Keep each
numbered step on its own line.
Common mistakes: mention only mistakes supported by the stated requirements.
Question: ask exactly one short question that checks understanding.

Never write solution code, pseudocode, or code snippets. Never invent
requirements, filenames, functions, restrictions, or steps. If something
is unclear or absent, say that the subject does not specify it.
Keep filenames and technical terms exactly as written in the subject.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    subject_text = read_subject()

    user_prompt = f"""
Explain this 42 exercise subject using the rules in your system prompt.

Subject text:
---
{subject_text}
---
"""

    result = call_ai(SYSTEM_PROMPT, user_prompt)
    result = clean_output(result)
    print(result)
    inject_into_dashboard(result)
