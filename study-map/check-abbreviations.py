#!/usr/bin/env python3
"""
Check that every abbreviation in the study map has a tooltip definition.

The map adds tooltips automatically for every GLOSSARY entry whose name is an
abbreviation (two or more capitals, no spaces). So the rule is simple: any
abbreviation used in the map's text needs a GLOSSARY entry (or an alias in
ABBR_ALIASES). This script lists the ones that don't have one.

Usage:  python check-abbreviations.py
Exit code 1 if anything is missing.
"""

import re
import sys
from pathlib import Path

# Capitalised words that aren't abbreviations (Roman numerals, emphasis).
# Capitalised words in BMad content that are names, file names or status words, not abbreviations.
NOT_ABBREVIATIONS = {"II", "III", "NOT", "BMad", "ChatGPT", "GitHub", "AGENTS", "CLAUDE", "README", "SKILL", "SPEC", "IMPORTANT", "OpenAI", "PASS", "CONCERNS", "FAIL"}

page = Path(__file__).with_name("bmad-study-map.html").read_text(encoding="utf-8")
script = page[page.index("<script>"):]
data = script[:script.index("/* ---------- State ---------- */")]
# the Who's who view's bubbles and their explanations
if "const REL_NODES" in script:
    data += script[script.index("const REL_CATS"):script.index("const relEl")]

names = {m.group(1) for m in re.finditer(r'"[^"]+":\s*\["([^"]+)"', script)}
aliases = re.search(r"const ABBR_ALIASES = \{([^}]*)\}", script)
if aliases:
    names |= set(re.findall(r'"([^"]+)":', aliases.group(1)))

strings = re.findall(r'"((?:[^"\\]|\\.)*)"', data)
text = " ".join(strings)
text = re.sub(r"<[^>]+>", " ", text)
text = re.sub(r"https?://\S+", " ", text)

missing = {}
for token in re.findall(r"\b[A-Za-z][A-Za-z0-9&]*[A-Z0-9][A-Za-z0-9&+]*\b", text):
    if sum(c.isupper() for c in token) < 2 or token in NOT_ABBREVIATIONS:
        continue
    if re.fullmatch(r"[DFS]\d+(\.\d+)?|F", token):
        continue  # the map's own lesson and setting codes
    base = token[:-1] if token.endswith("s") else token
    if token not in names and base not in names:
        missing[token] = missing.get(token, 0) + 1

if missing:
    print("Abbreviations without a tooltip definition (add them to GLOSSARY):")
    for token, count in sorted(missing.items()):
        print(f"  {token}  ({count}x)")
    sys.exit(1)
print("OK: every abbreviation in the map has a tooltip definition.")
