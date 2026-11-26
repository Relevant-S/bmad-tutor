#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""First Breath: create Bernard's sanctum (his memory folder) for one learner.

Runs once, before the first conversation. It creates
    {project-root}/_bmad/memory/bmad-tutor/
with the starting files filled in from the templates in assets/, and a
TOPICS-MASTERY.md with one row per topic in assets/curriculum.json, all
`not-started`.

The sanctum holds only the learner's data. The teaching rules and the topic
files stay in the skill, so updating the skill updates Bernard for everyone
without touching anyone's progress.

Usage:
    python init-sanctum.py <project-root> <skill-root> [--reset]

    --reset   If a sanctum exists, rename it to bmad-tutor.archive-YYYY-MM-DD-HHMMSS
              (nothing is deleted), then create a fresh one.
"""

import json
import sys
from datetime import date, datetime
from pathlib import Path

SANCTUM_DIR = "bmad-tutor"

# "<name>-template.md" in assets/ becomes "<NAME>.md" in the sanctum.
TEMPLATE_FILES = [
    "PERSONA-template.md",
    "CREED-template.md",
    "BOND-template.md",
    "MEMORY-template.md",
    "INDEX-template.md",
    "misconceptions-template.md",
    "practical-tasks-template.md",
    "glossary-template.md",
]


def read_simple_config(path: Path) -> dict:
    """Top-level `key = value` (TOML) or `key: value` (YAML) scalars only."""
    out: dict = {}
    if not path.exists():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith(("#", "[")):
            continue
        sep = "=" if "=" in line else (":" if ":" in line else None)
        if not sep:
            continue
        key, _, value = line.partition(sep)
        value = value.strip().strip("'\"")
        if value:
            out[key.strip()] = value
    return out


def mastery_file(curriculum: dict, user_name: str) -> str:
    lines = [
        "# Topics Mastery",
        "",
        f"_{user_name}'s status on every topic. Bernard writes this file; `scripts/curriculum.py` reads it._",
        "_Keep one row per topic. Do not add or remove rows. Dates are YYYY-MM-DD. Keep Evidence to one short line._",
        "",
        "- **Role code:** `unset`",
        "",
        "## Statuses",
        "",
        "| Status | Means | What Bernard does next |",
        "|---|---|---|",
        "| `not-started` | Never taught, never asked in placement | Teach it in full when its turn comes |",
        "| `gap` | Placement answer was wrong or \"not sure\" | Teach it in full. Never \"review\" it |",
        "| `placed` | Placement answer was right | Counts as known. Cold check it in a later session |",
        "| `shaky` | Taught, but a check showed a hole | Reteach the hole, then check again |",
        "| `provisional` | Taught and checked in the same session | Cold check it in a later session |",
        "| `fixed` | Passed a cold check in a later session, own words, first try | Done. Watch for the old misconception |",
        "",
        "- **Taught** = the date of the lesson, or the placement date for `gap` and `placed`.",
        "- **Last check** = the date of the most recent cold check. Empty until there is one.",
        "",
    ]
    for area in curriculum["areas"]:
        roles = f" (role: {', '.join(area['roles'])})" if "roles" in area else ""
        lines += [f"## {area['title']}{roles}", "", "| Topic | Area | Status | Taught | Last check | Evidence |", "|---|---|---|---|---|---|"]
        for t in curriculum["topics"]:
            if t["area"] == area["id"]:
                lines.append(f"| {t['id']} | {t['area']} | not-started | — | — | |")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    args = sys.argv[1:]
    reset = "--reset" in args
    args = [a for a in args if a != "--reset"]
    if len(args) != 2:
        print(__doc__)
        return 1
    project_root = Path(args[0]).resolve()
    skill_root = Path(args[1]).resolve()
    sanctum = project_root / "_bmad" / "memory" / SANCTUM_DIR
    assets = skill_root / "assets"

    if sanctum.exists():
        if not reset:
            print(f"Sanctum already exists at {sanctum}. Nothing changed.")
            print("To start over, run again with --reset (the old sanctum is archived, not deleted).")
            return 0
        stamp = datetime.now().strftime("%Y-%m-%d-%H%M%S")
        archive = sanctum.parent / f"{SANCTUM_DIR}.archive-{stamp}"
        sanctum.rename(archive)
        print(f"Archived the old sanctum to {archive}")
        print("To restore it, rename that folder back to bmad-tutor.")

    config: dict = {}
    for name in ("config.toml", "config.user.toml", "config.yaml", "config.user.yaml"):
        config.update(read_simple_config(project_root / "_bmad" / name))
    user_name = config.get("user_name", "friend")
    variables = {
        "user_name": user_name,
        "communication_language": config.get("communication_language", "English"),
        "birth_date": date.today().isoformat(),
        "project_root": str(project_root),
        "sanctum_path": str(sanctum),
    }

    (sanctum / "sessions").mkdir(parents=True, exist_ok=True)
    (sanctum / "handouts").mkdir(exist_ok=True)
    print(f"Created sanctum at {sanctum}")

    for name in TEMPLATE_FILES:
        src = assets / name
        if not src.exists():
            print(f"  Warning: {name} not found, skipped")
            continue
        text = src.read_text(encoding="utf-8")
        for k, v in variables.items():
            text = text.replace("{" + k + "}", v)
        out_name = name.replace("-template", "").upper()[:-3] + ".md"
        (sanctum / out_name).write_text(text, encoding="utf-8")
        print(f"  Created {out_name}")

    curriculum = json.loads((assets / "curriculum.json").read_text(encoding="utf-8"))
    (sanctum / "TOPICS-MASTERY.md").write_text(mastery_file(curriculum, user_name), encoding="utf-8")
    print(f"  Created TOPICS-MASTERY.md ({len(curriculum['topics'])} topics, all not-started)")
    print()
    print("Sanctum ready. First Breath can begin.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
