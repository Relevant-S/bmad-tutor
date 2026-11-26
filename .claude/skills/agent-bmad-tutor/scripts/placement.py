#!/usr/bin/env python3
"""Read the placement questions and rules from assets/placement.md.

Used by the study map's build step and by the tests, so the map's placement and
Bernard's chat placement always ask the same questions. Not run by Bernard.
"""

from __future__ import annotations

import re
from pathlib import Path

ROLE_LABELS = {"dev": "Developer", "ba": "Business analyst", "qa": "QA / tester", "pm": "Product or project manager", "other": "Other role"}
TOOLS = ["Claude Code", "Cursor", "Codex", "Other"]


def table_rows(text: str, header_start: str) -> list[list[str]]:
    """Rows of the first markdown table whose header row starts with header_start."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith(header_start):
            rows = []
            for row in lines[i + 2:]:
                if not row.startswith("|"):
                    break
                rows.append([c.strip() for c in row.strip().strip("|").split("|")])
            return rows
    raise ValueError(f"table not found: {header_start}")


def ids_in(line: str) -> list[str]:
    return re.findall(r"\b([fcdb]\d+)\b", line)


def parse_placement(path: Path) -> dict:
    """Read roles, experience, selection rules and questions from placement.md, so the map and Bernard ask the same thing."""
    text = path.read_text(encoding="utf-8")
    roles = [{"code": r[0].strip("`"), "label": r[1]} for r in table_rows(text, "| Code | Role |")]
    exp = [{"code": r[0].strip("`"), "label": r[1].replace("`", "")} for r in table_rows(text, "| Code | Experience |")]
    rules = {"everyone": [], "agent": [], "bmad": [], "dev": [], "ba": []}
    for line in text.splitlines():
        if line.startswith("- **Everyone:**"):
            rules["everyone"] = ids_in(line)
        elif line.startswith("- **If `e_agent`"):
            rules["agent"] = ids_in(line.split(":**", 1)[1])
        elif line.startswith("- **If `e_bmad`"):
            rules["bmad"] = ids_in(line.split(":**", 1)[1])
        elif line.startswith("- **Role `dev`:**"):
            dev_part, _, ba_part = line.partition("**Role `ba`:**")
            rules["dev"] = ids_in(dev_part.split(":**", 1)[1])
            rules["ba"] = ids_in(ba_part)
    questions = []
    for r in table_rows(text, "| Id | Topic | Question |"):
        opts = [re.sub(r"^[A-D]\)\s*", "", o.strip()) for o in r[3].split(" · ")]
        if len(opts) != 4:
            raise ValueError(f"placement {r[0]}: expected 4 options, got {len(opts)}")
        questions.append({"id": r[0], "topic": r[1].strip("`"), "q": r[2], "options": opts, "answer": r[4]})
    asked = {q["id"] for q in questions}
    for k, v in rules.items():
        missing = [x for x in v if x not in asked]
        if not v or missing:
            raise ValueError(f"placement rule '{k}' is empty or names unknown questions: {missing}")
    return {"roles": roles, "tools": TOOLS, "exp": exp, "rules": rules, "questions": questions}
