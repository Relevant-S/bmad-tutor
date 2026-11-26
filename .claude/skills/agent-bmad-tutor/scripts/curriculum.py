#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Read-only curriculum helper for Bernard (agent-bmad-tutor).

It reads two files and never writes anything:
  - assets/curriculum.json       the 45 topics, their areas, tiers and prerequisites
  - TOPICS-MASTERY.md            the learner's status per topic, in the sanctum

Bernard writes TOPICS-MASTERY.md himself, as plain markdown. This script only
answers questions about it, so the prerequisite gate and the "is it fixed yet?"
rule are worked out the same way every time.

Commands (all print JSON, except `list`):
  status            Role, counts, next topic, cold checks due, shaky topics.
  next              The next topic to teach for the learner's role, and why.
  gate TOPIC        Can TOPIC be taught now? Lists blockers and shaky prerequisites.
  due               Topics waiting for a cold check (taught or placed before today).
  can-fix TOPIC     Exit 0 only if TOPIC may be marked `fixed` today.
  check             Lint the mastery file. Exit 1 if anything is wrong.
  list [--area A]   Plain-text table of topics and statuses.
  record-json       The learner/record document for the study map (one line of JSON).

Statuses:
  not-started   never taught, never asked in placement
  gap           placement answer was wrong or "not sure" -> teach in full
  placed        placement answer was right -> counts as known, still needs a cold check
  shaky         taught, but the check showed a hole -> reteach the hole
  provisional   taught and checked in the same session -> needs a cold check later
  fixed         passed a cold check in a later session, in the learner's own words

Exit codes: 0 ok, 1 expected "no" (blocked, cannot fix, lint problems), 2 error.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

STATUSES = ("not-started", "gap", "placed", "shaky", "provisional", "fixed")
NEVER_TAUGHT = ("not-started", "gap")           # these block a topic that depends on them
SATISFIED = ("placed", "provisional", "fixed")  # these let a dependent topic be taught
NEEDS_COLD_CHECK = ("placed", "provisional")
ROLES = ("dev", "ba", "qa", "pm", "other")
SANCTUM_DIR = "bmad-tutor"
EMPTY = ("", "-", "—")


# --------------------------------------------------------------------------
# Loading
# --------------------------------------------------------------------------

def skill_root() -> Path:
    return Path(__file__).resolve().parent.parent


def load_curriculum(path: Path | None = None) -> dict:
    path = path or skill_root() / "assets" / "curriculum.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["by_id"] = {t["id"]: t for t in data["topics"]}
    data["order"] = {t["id"]: i for i, t in enumerate(data["topics"])}
    return data


def find_sanctum(start: Path | None = None) -> Path:
    current = (start or Path.cwd()).resolve()
    for candidate in (current, *current.parents):
        s = candidate / "_bmad" / "memory" / SANCTUM_DIR
        if s.is_dir():
            return s
    return current / "_bmad" / "memory" / SANCTUM_DIR


def parse_date(value: str) -> date | None:
    value = value.strip()
    if value in EMPTY:
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def parse_mastery(path: Path, known_ids: set[str]) -> dict:
    """Read the role code and the topic rows from TOPICS-MASTERY.md.

    A row counts when its first cell is a known topic id (with or without
    backticks). Columns: Topic | Area | Status | Taught | Last check | Evidence.
    """
    text = path.read_text(encoding="utf-8")
    role = None
    m = re.search(r"\*\*Role code:\*\*\s*`?([a-z]+)`?", text)
    if m:
        role = m.group(1)
    rows: dict[str, dict] = {}
    unknown: list[str] = []
    duplicates: list[str] = []
    for line in text.splitlines():
        if not line.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 6:
            continue
        tid = cells[0].strip("`").strip()
        if tid.lower() in ("topic", "") or set(tid) <= set("-: "):
            continue
        if tid not in known_ids:
            if re.fullmatch(r"[a-z0-9-]+", tid):
                unknown.append(tid)
            continue
        if tid in rows:
            duplicates.append(tid)
        rows[tid] = {
            "id": tid,
            "status": cells[2].strip("`").strip(),
            "taught_raw": cells[3],
            "last_check_raw": cells[4],
            "taught": parse_date(cells[3]),
            "last_check": parse_date(cells[4]),
            "evidence": "|".join(cells[5:]).strip(),
        }
    return {"role": role, "rows": rows, "unknown": unknown, "duplicates": duplicates}


class Ctx:
    def __init__(self, args: argparse.Namespace):
        self.cur = load_curriculum(Path(args.curriculum) if args.curriculum else None)
        self.sanctum = Path(args.sanctum).resolve() if args.sanctum else find_sanctum()
        self.mastery_path = self.sanctum / "TOPICS-MASTERY.md"
        self.today = date.fromisoformat(args.today) if args.today else date.today()
        if not self.mastery_path.exists():
            raise MissingSanctum(str(self.mastery_path))
        self.m = parse_mastery(self.mastery_path, set(self.cur["by_id"]))
        self.role = args.role or self.m["role"]

    def status_of(self, tid: str) -> str:
        row = self.m["rows"].get(tid)
        s = row["status"] if row else "not-started"
        return s if s in STATUSES else "not-started"

    def relevance(self, topic: dict) -> str:
        """required | optional, for the learner's role."""
        role = self.role
        area = next(a for a in self.cur["areas"] if a["id"] == topic["area"])
        if "roles" in area and role not in area["roles"]:
            return "optional"
        if role in topic.get("role_optional_for", []):
            return "optional"
        return "required"

    def brief(self, tid: str) -> dict:
        t = self.cur["by_id"][tid]
        return {
            "id": tid,
            "title": t["title"],
            "area": t["area"],
            "status": self.status_of(tid),
            "file": f"assets/topics/{t['area']}/{tid}.md",
        }

    def blockers(self, tid: str) -> list[str]:
        """Every never-taught topic underneath tid, at any depth, in catalog order."""
        seen: set[str] = set()
        out: set[str] = set()

        def walk(x: str) -> None:
            for p in self.cur["by_id"][x]["prereqs"]:
                if p in seen:
                    continue
                seen.add(p)
                if self.status_of(p) in NEVER_TAUGHT:
                    out.add(p)
                walk(p)

        walk(tid)
        return sorted(out, key=self.cur["order"].get)

    def teach_first(self, tid: str) -> str | None:
        """The earliest blocker whose own prerequisites are all taught."""
        for b in self.blockers(tid):
            if not self.blockers(b):
                return b
        return None

    def due(self) -> list[dict]:
        out = []
        for tid, row in self.m["rows"].items():
            if row["status"] not in NEEDS_COLD_CHECK:
                continue
            since = row["last_check"] or row["taught"]
            if since and since < self.today:
                item = self.brief(tid)
                item["since"] = since.isoformat()
                out.append(item)
        return sorted(out, key=lambda r: r["since"])


class MissingSanctum(Exception):
    pass


# --------------------------------------------------------------------------
# Commands
# --------------------------------------------------------------------------

def compute_next(c: Ctx) -> dict:
    topics = c.cur["topics"]
    shaky = [t for t in topics if c.status_of(t["id"]) == "shaky" and c.relevance(t) == "required"]
    if shaky:
        t = shaky[0]
        return {"next": c.brief(t["id"]), "reason": "shaky: taught before, but a check showed a hole. Reteach the hole first."}
    for pool_name in ("required", "optional"):
        pool = [t for t in topics if c.relevance(t) == pool_name and c.status_of(t["id"]) in NEVER_TAUGHT]
        for t in pool:
            if not c.blockers(t["id"]):
                why = "gap: placement showed this is not known yet." if c.status_of(t["id"]) == "gap" else "not started, and every prerequisite is taught."
                if pool_name == "optional":
                    why += " (Optional for this role; every required topic is done.)"
                return {"next": c.brief(t["id"]), "reason": why}
    return {"next": None, "reason": "Nothing left to teach for this role. Offer cold checks on anything still provisional or placed."}


def cmd_status(c: Ctx) -> int:
    counts = {s: 0 for s in STATUSES}
    required = [t for t in c.cur["topics"] if c.relevance(t) == "required"]
    for t in required:
        counts[c.status_of(t["id"])] += 1
    taught = sum(counts[s] for s in SATISFIED)
    out = {
        "role": c.role,
        "today": c.today.isoformat(),
        "required_topics": len(required),
        "counts_in_required": counts,
        "known_or_taught": taught,
        "fixed": counts["fixed"],
        "next": compute_next(c),
        "cold_checks_due": c.due(),
        "shaky": [c.brief(t["id"]) for t in c.cur["topics"] if c.status_of(t["id"]) == "shaky"],
    }
    if c.role not in ROLES:
        out["warning"] = "No valid **Role code:** in TOPICS-MASTERY.md. Using the full curriculum as required."
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


def cmd_next(c: Ctx) -> int:
    print(json.dumps(compute_next(c), indent=2, ensure_ascii=False))
    return 0


def cmd_gate(c: Ctx, tid: str) -> int:
    if tid not in c.cur["by_id"]:
        print(json.dumps({"error": "unknown-topic", "topic": tid, "known": list(c.cur["by_id"])}, indent=2))
        return 2
    t = c.cur["by_id"][tid]
    blockers = c.blockers(tid)
    first = c.teach_first(tid)
    out = {
        "topic": c.brief(tid),
        "relevance": c.relevance(t),
        "mechanism_first": bool(t.get("mechanism_first")),
        "can_teach": not blockers,
        "blocked_by": [c.brief(b) for b in blockers],
        "teach_first": c.brief(first) if first else None,
        "refresh_first": [c.brief(p) for p in t["prereqs"] if c.status_of(p) == "shaky"],
        "terms": t.get("terms", []),
        "row": {k: v for k, v in (c.m["rows"].get(tid) or {}).items() if k in ("status", "taught_raw", "last_check_raw", "evidence")},
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0 if not blockers else 1


def cmd_due(c: Ctx) -> int:
    print(json.dumps({"today": c.today.isoformat(), "cold_checks_due": c.due()}, indent=2, ensure_ascii=False))
    return 0


def cmd_can_fix(c: Ctx, tid: str) -> int:
    if tid not in c.cur["by_id"]:
        print(f"NO: unknown topic '{tid}'.")
        return 2
    row = c.m["rows"].get(tid)
    status = c.status_of(tid)
    if status == "fixed":
        print(f"NO: '{tid}' is already fixed.")
        return 1
    if status not in NEEDS_COLD_CHECK:
        print(f"NO: '{tid}' is '{status}'. Only a provisional or placed topic can become fixed. "
              "A topic that was never taught cannot be fixed by a check.")
        return 1
    since = (row["last_check"] or row["taught"]) if row else None
    if since is None:
        print(f"NO: '{tid}' has no Taught date, so there is no way to tell whether this check is cold.")
        return 1
    if since >= c.today:
        print(f"NO: '{tid}' was taught or checked on {since.isoformat()}. A check on the same day is not cold. "
              "Keep it provisional and check again in a later session.")
        return 1
    print(f"YES: '{tid}' was last taught or checked on {since.isoformat()}. "
          "If the learner explains it now, in their own words, on the first try, mark it fixed.")
    return 0


def cmd_check(c: Ctx) -> int:
    problems: list[str] = []
    ids = c.cur["by_id"]
    if c.role not in ROLES:
        problems.append(f"Role code is missing or invalid ({c.role!r}). Use one of: {', '.join(ROLES)}.")
    for tid in c.m["unknown"]:
        problems.append(f"Row '{tid}' is not a topic in the curriculum.")
    for tid in c.m["duplicates"]:
        problems.append(f"Topic '{tid}' has more than one row.")
    for tid in ids:
        if tid not in c.m["rows"]:
            problems.append(f"Topic '{tid}' has no row.")
    for tid, r in c.m["rows"].items():
        s = r["status"]
        if s not in STATUSES:
            problems.append(f"{tid}: status '{s}' is not one of {', '.join(STATUSES)}.")
            continue
        for col in ("taught", "last_check"):
            raw = r[f"{col}_raw"].strip()
            if raw not in EMPTY and r[col] is None:
                problems.append(f"{tid}: {col.replace('_', ' ')} '{raw}' is not a YYYY-MM-DD date.")
        if s in ("placed", "shaky", "provisional", "fixed") and r["evidence"] in EMPTY:
            problems.append(f"{tid}: status '{s}' needs evidence (what the learner actually said or did).")
        if s in ("placed", "shaky", "provisional", "fixed") and r["taught"] is None:
            problems.append(f"{tid}: status '{s}' needs a Taught date (the lesson or placement date).")
        if s == "fixed":
            if r["last_check"] is None:
                problems.append(f"{tid}: 'fixed' needs a Last check date.")
            elif r["taught"] and r["last_check"] <= r["taught"]:
                problems.append(f"{tid}: 'fixed' needs a Last check after the Taught date. A same-day check is provisional, not fixed.")
        if s in NEVER_TAUGHT and r["last_check"] is not None:
            problems.append(f"{tid}: '{s}' has a Last check date. A topic that was never taught cannot have a cold check.")
        if s in SATISFIED + ("shaky",):
            missing = [p for p in ids[tid]["prereqs"] if c.status_of(p) in NEVER_TAUGHT]
            if missing and s != "placed":
                problems.append(f"{tid}: taught while prerequisites {', '.join(missing)} were never taught.")
    if problems:
        print("PROBLEMS:")
        for p in problems:
            print(f"- {p}")
        return 1
    print("OK: the mastery file is consistent.")
    return 0


def cmd_record_json(c: Ctx) -> int:
    """The learner/record document for the study map: Bernard writes it with ArtifactData."""
    topics = {}
    for tid in c.cur["by_id"]:
        row = c.m["rows"].get(tid) or {}
        entry = {"status": c.status_of(tid)}
        if row.get("taught"):
            entry["taught"] = row["taught"].isoformat()
        if row.get("last_check"):
            entry["lastCheck"] = row["last_check"].isoformat()
        topics[tid] = entry
    nxt = compute_next(c)["next"]
    out = {
        "role": c.role if c.role in ROLES else None,
        "topics": topics,
        "next": nxt["id"] if nxt else None,
        "due": [d["id"] for d in c.due()],
        "updatedAt": c.today.isoformat(),
    }
    print(json.dumps(out, ensure_ascii=False))
    return 0


def cmd_list(c: Ctx, area: str | None) -> int:
    print(f"{'tier':<5}{'area':<12}{'topic':<34}{'status':<13}role")
    for t in c.cur["topics"]:
        if area and t["area"] != area:
            continue
        print(f"{t['tier']:<5}{t['area']:<12}{t['id']:<34}{c.status_of(t['id']):<13}{c.relevance(t)}")
    return 0


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # topic titles contain dashes; Windows consoles default to cp1252
    ap =argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sanctum", help="Path to _bmad/memory/bmad-tutor (default: found by walking up from cwd).")
    ap.add_argument("--curriculum", help="Path to curriculum.json (default: the skill's own).")
    ap.add_argument("--role", choices=ROLES, help="Override the role code in the mastery file.")
    ap.add_argument("--today", help="Override today's date (YYYY-MM-DD). For tests.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    sub.add_parser("next")
    g = sub.add_parser("gate"); g.add_argument("topic")
    sub.add_parser("due")
    f = sub.add_parser("can-fix"); f.add_argument("topic")
    sub.add_parser("check")
    lst = sub.add_parser("list"); lst.add_argument("--area")
    sub.add_parser("record-json")
    args = ap.parse_args(argv)
    try:
        c = Ctx(args)
    except MissingSanctum as e:
        print(json.dumps({"error": "sanctum-missing", "expected": str(e),
                          "hint": "Run scripts/init-sanctum.py first (First Breath)."}, indent=2))
        return 1
    if args.cmd == "status":
        return cmd_status(c)
    if args.cmd == "next":
        return cmd_next(c)
    if args.cmd == "gate":
        return cmd_gate(c, args.topic)
    if args.cmd == "due":
        return cmd_due(c)
    if args.cmd == "can-fix":
        return cmd_can_fix(c, args.topic)
    if args.cmd == "check":
        return cmd_check(c)
    if args.cmd == "list":
        return cmd_list(c, args.area)
    if args.cmd == "record-json":
        return cmd_record_json(c)
    return 2


if __name__ == "__main__":
    sys.exit(main())
