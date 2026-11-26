#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Build the learner's BMad Study Map from the skill and the learner's record.

Reads (never writes) the skill's curriculum, lesson cards and placement
questions, plus the learner's TOPICS-MASTERY.md and BOND.md if a sanctum exists.
Writes two files into {sanctum}/map/ (or --out):

  bmad-study-map.html            a complete page to open in any browser
  bmad-study-map.artifact.html   the same page without the outer <html>/<head>/<body>,
                                 for publishing with the Artifact tool

Statuses on the map are a snapshot of TOPICS-MASTERY.md at build time. Rebuild
after each session so the map matches Bernard's record.

Usage:
    python build-map.py <project-root> [--out DIR] [--today YYYY-MM-DD]

Prints JSON: the two output paths, the map version and the topic count.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
SKILL = SCRIPTS.parent
sys.path.insert(0, str(SCRIPTS))
import curriculum as cur  # noqa: E402

ROLE_LABELS = {"dev": "Developer", "ba": "Business analyst", "qa": "QA / tester", "pm": "Product or project manager", "other": "Other role"}
TOOLS = ["Claude Code", "Cursor", "Codex", "Other"]
PLACEHOLDER = "/*__MAP_DATA__*/"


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


def load_cards() -> dict:
    cards = {}
    for f in sorted((SKILL / "assets" / "map" / "lessons").glob("*.json")):
        for t in json.loads(f.read_text(encoding="utf-8"))["topics"]:
            cards[t["id"]] = {k: v for k, v in t.items() if k != "id"}
    return cards


def bond_name(sanctum: Path) -> str | None:
    bond = sanctum / "BOND.md"
    if not bond.exists():
        return None
    m = re.search(r"\*\*Call them:\*\*\s*(.+)", bond.read_text(encoding="utf-8"))
    name = m.group(1).strip() if m else ""
    return None if (not name or name.startswith("{") or name == "friend") else name


def build(project_root: Path, out_dir: Path | None, today: str | None) -> dict:
    sanctum = project_root / "_bmad" / "memory" / cur.SANCTUM_DIR
    has_record = (sanctum / "TOPICS-MASTERY.md").exists()
    curriculum = cur.load_curriculum()
    args = argparse.Namespace(curriculum=None, sanctum=str(sanctum), role=None, today=today)
    ctx = None
    if has_record:
        ctx = cur.Ctx(args)
    cards = load_cards()
    topics = []
    for t in curriculum["topics"]:
        row = (ctx.m["rows"].get(t["id"]) if ctx else None) or {}
        topics.append({
            "id": t["id"], "area": t["area"], "tier": t["tier"], "title": t["title"], "summary": t["summary"],
            "prereqs": t["prereqs"], "mechanism_first": bool(t.get("mechanism_first")),
            "relevance": ctx.relevance(t) if ctx and ctx.role in cur.ROLES else "required",
            "status": ctx.status_of(t["id"]) if ctx else "not-started",
            "taught": row.get("taught").isoformat() if row.get("taught") else None,
            "lastCheck": row.get("last_check").isoformat() if row.get("last_check") else None,
            "evidence": row.get("evidence") or "",
            "card": cards.get(t["id"]),
        })
    if ctx:
        nxt = cur.compute_next(ctx)
    else:
        nxt ={"next": {"id": curriculum["topics"][0]["id"]}, "reason": "Where everyone starts. Bernard may skip ahead after placement."}
    role = ctx.role if ctx and ctx.role in cur.ROLES else None
    data = {
        "builtAt": (today or date.today().isoformat()),
        "storeKey": hashlib.sha1(str(sanctum).encode("utf-8")).hexdigest()[:10],
        "learner": {"hasRecord": has_record, "name": bond_name(sanctum) or ("You" if has_record else ""), "role": role, "roleLabel": ROLE_LABELS.get(role or "", "")},
        "areas": curriculum["areas"],
        "topics": topics,
        "next": ({"id": nxt["next"]["id"], "reason": nxt["reason"]} if nxt.get("next") else None),
        "due": [{"id": d["id"], "since": d["since"]} for d in (ctx.due() if ctx else [])],
        "placement": parse_placement(SKILL / "assets" / "placement.md"),
    }
    template = (SKILL / "assets" / "map" / "study-map.template.html").read_text(encoding="utf-8")
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    # The version changes when the record, the cards, the placement or the page design change.
    data_version = hashlib.sha1((blob + template).encode("utf-8")).hexdigest()[:8]
    data["version"] = f"{data['builtAt']}-{data_version}"
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")

    if PLACEHOLDER not in template:
        raise ValueError("template has no data placeholder")
    body = template.replace(PLACEHOLDER, blob)
    full = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<style>:root{padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px)}body{margin:0}[hidden]{display:none!important}</style>\n'
            '</head>\n<body>\n' + body + '\n</body>\n</html>\n')
    out = out_dir or (sanctum / "map")
    out.mkdir(parents=True, exist_ok=True)
    (out / "bmad-study-map.html").write_text(full, encoding="utf-8")
    (out / "bmad-study-map.artifact.html").write_text(body, encoding="utf-8")
    return {"html": str(out / "bmad-study-map.html"), "artifact_html": str(out / "bmad-study-map.artifact.html"),
            "map_version": data["version"], "topics": len(topics), "cards": sum(1 for t in topics if t["card"]),
            "has_record": has_record}


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project_root")
    ap.add_argument("--out", help="Output folder (default: {sanctum}/map).")
    ap.add_argument("--today", help="Override today's date (YYYY-MM-DD). For tests.")
    a = ap.parse_args(argv)
    try:
        result = build(Path(a.project_root).resolve(), Path(a.out).resolve() if a.out else None, a.today)
    except (ValueError, KeyError) as e:
        print(json.dumps({"error": str(e)}))
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
