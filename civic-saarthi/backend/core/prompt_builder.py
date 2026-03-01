import os
from pathlib import Path

# Get backend directory for path resolution
BACKEND_DIR = Path(__file__).parent.parent
PROMPT_DIR = BACKEND_DIR / "prompts"

def read_file(filename):
    file_path = PROMPT_DIR / filename
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

SYSTEM_PROMPT = read_file("system.txt")
EXPLAIN_SIMPLE = read_file("mode_explain_simple.txt")
FORM_HELPER = read_file("mode_form_helper.txt")
ELIGIBILITY = read_file("mode_eligibility.txt")

def build_prompt(query, context_chunks, mode="default"):
    context_text = ""

    for c in context_chunks:
        context_text += f"\n[Source chunk]\n{c['text']}\n"

    mode_prompt = ""
    if mode == "explain":
        mode_prompt = EXPLAIN_SIMPLE
    elif mode == "form":
        mode_prompt = FORM_HELPER
    elif mode == "eligibility":
        mode_prompt = ELIGIBILITY

    user_prompt = f"""
User Query:
{query}

Context from documents:
{context_text}

Task Mode:
{mode_prompt}
"""

    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt}
    ]
