"""Tests for curriculum.py and init-sanctum.py. Run: python -m unittest discover -s scripts/tests"""

import contextlib
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent
SKILL = SCRIPTS.parent
sys.path.insert(0, str(SCRIPTS))
import curriculum  # noqa: E402


def run(argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = curriculum.main(argv)
    return code, out.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        r = subprocess.run([sys.executable, str(SCRIPTS / "init-sanctum.py"), str(self.root), str(SKILL)],
                           capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.sanctum = self.root / "_bmad" / "memory" / "bmad-tutor"
        self.mastery = self.sanctum / "TOPICS-MASTERY.md"

    def tearDown(self):
        self.tmp.cleanup()

    def set_role(self, role):
        t = self.mastery.read_text(encoding="utf-8").replace("**Role code:** `unset`", f"**Role code:** `{role}`")
        self.mastery.write_text(t, encoding="utf-8")

    def set_row(self, tid, status, taught="—", last="—", evidence=""):
        t = self.mastery.read_text(encoding="utf-8")
        new, n = re.subn(rf"^\| {re.escape(tid)} \| ([a-z-]+) \|.*$",
                         lambda m: f"| {tid} | {m.group(1)} | {status} | {taught} | {last} | {evidence} |",
                         t, flags=re.M)
        self.assertEqual(n, 1, tid)
        self.mastery.write_text(new, encoding="utf-8")

    def cli(self, *args, today="2026-11-26"):
        return run(["--sanctum", str(self.sanctum), "--today", today, *args])


class TestInit(Base):
    def test_sanctum_files(self):
        for f in ("PERSONA.md", "CREED.md", "BOND.md", "MEMORY.md", "INDEX.md", "MISCONCEPTIONS.md",
                  "PRACTICAL-TASKS.md", "GLOSSARY.md", "TOPICS-MASTERY.md"):
            self.assertTrue((self.sanctum / f).exists(), f)
        self.assertNotIn("{birth_date}", (self.sanctum / "PERSONA.md").read_text(encoding="utf-8"))

    def test_all_topics_have_rows(self):
        cur = json.loads((SKILL / "assets" / "curriculum.json").read_text(encoding="utf-8"))
        self.assertEqual(len(cur["topics"]), 45)
        text = self.mastery.read_text(encoding="utf-8")
        for t in cur["topics"]:
            self.assertIn(f"| {t['id']} | {t['area']} | not-started |", text)
            self.assertTrue((SKILL / "assets" / "topics" / t["area"] / f"{t['id']}.md").exists(), t["id"])

    def test_second_run_does_not_overwrite(self):
        self.set_role("dev")
        subprocess.run([sys.executable, str(SCRIPTS / "init-sanctum.py"), str(self.root), str(SKILL)], capture_output=True)
        self.assertIn("`dev`", self.mastery.read_text(encoding="utf-8"))

    def test_reset_archives(self):
        subprocess.run([sys.executable, str(SCRIPTS / "init-sanctum.py"), str(self.root), str(SKILL), "--reset"], capture_output=True)
        archives = list((self.root / "_bmad" / "memory").glob("bmad-tutor.archive-*"))
        self.assertEqual(len(archives), 1)
        self.assertTrue(self.mastery.exists())


class TestCurriculum(Base):
    def test_prereqs_exist_and_acyclic(self):
        cur = curriculum.load_curriculum()
        order = cur["order"]
        for t in cur["topics"]:
            for p in t["prereqs"]:
                self.assertIn(p, cur["by_id"])
                self.assertLess(order[p], order[t["id"]], f"{p} should come before {t['id']}")

    def test_practice_topics_are_mechanism_first(self):
        cur = curriculum.load_curriculum()
        flagged = {t["id"] for t in cur["topics"] if t.get("mechanism_first")}
        self.assertEqual(flagged, {"practice-fresh-context", "practice-workflow-vs-research", "practice-scope-stability"})


class TestGateAndNext(Base):
    def test_fresh_dev_starts_at_llm_basics(self):
        self.set_role("dev")
        code, out = self.cli("next")
        self.assertEqual(json.loads(out)["next"]["id"], "llm-basics")

    def test_workflow_map_blocked_when_layout_untaught(self):
        """The case that started this project: the-workflow-map must not be taught or reviewed cold."""
        self.set_role("dev")
        code, out = self.cli("gate", "the-workflow-map")
        data = json.loads(out)
        self.assertEqual(code, 1)
        self.assertFalse(data["can_teach"])
        self.assertIn("bmad-layout-and-help", [b["id"] for b in data["blocked_by"]])
        self.assertEqual(data["teach_first"]["id"], "llm-basics")

    def test_gap_blocks_like_not_started(self):
        self.set_role("dev")
        self.set_row("llm-basics", "gap", "2026-11-20", evidence="placement: not sure")
        _, out = self.cli("gate", "context-window")
        self.assertFalse(json.loads(out)["can_teach"])

    def test_placed_and_provisional_satisfy(self):
        self.set_role("dev")
        self.set_row("llm-basics", "placed", "2026-11-20", evidence="placement: right")
        code, out = self.cli("gate", "context-window")
        self.assertEqual(code, 0)
        self.assertTrue(json.loads(out)["can_teach"])

    def test_shaky_prereq_is_refresh_not_block(self):
        self.set_role("dev")
        self.set_row("llm-basics", "shaky", "2026-11-20", evidence="missed next-token idea")
        _, out = self.cli("gate", "context-window")
        data = json.loads(out)
        self.assertTrue(data["can_teach"])
        self.assertEqual([r["id"] for r in data["refresh_first"]], ["llm-basics"])

    def test_shaky_comes_first_in_next(self):
        self.set_role("dev")
        self.set_row("llm-basics", "provisional", "2026-11-20", evidence="ok")
        self.set_row("context-window", "shaky", "2026-11-21", evidence="thinks window is memory")
        _, out = self.cli("next")
        self.assertEqual(json.loads(out)["next"]["id"], "context-window")

    def test_ba_does_not_require_dev_area_or_optional_foundations(self):
        self.set_role("ba")
        _, out = self.cli("status")
        data = json.loads(out)
        self.assertEqual(data["required_topics"], 18 - 3 + 7 + 9)


class TestColdChecks(Base):
    def test_same_day_cannot_fix(self):
        self.set_role("dev")
        self.set_row("llm-basics", "provisional", "2026-11-26", evidence="ok")
        code, out = self.cli("can-fix", "llm-basics")
        self.assertEqual(code, 1)
        self.assertIn("not cold", out)

    def test_later_day_can_fix(self):
        self.set_role("dev")
        self.set_row("llm-basics", "provisional", "2026-11-20", evidence="ok")
        code, _ = self.cli("can-fix", "llm-basics")
        self.assertEqual(code, 0)

    def test_untaught_cannot_fix(self):
        self.set_role("dev")
        code, out = self.cli("can-fix", "the-workflow-map")
        self.assertEqual(code, 1)
        self.assertIn("never taught", out)

    def test_due_lists_only_taught_or_placed_before_today(self):
        self.set_role("dev")
        self.set_row("llm-basics", "provisional", "2026-11-20", evidence="ok")
        self.set_row("context-window", "provisional", "2026-11-26", evidence="ok")
        self.set_row("prompt-and-system-prompt", "gap", "2026-11-20", evidence="placement: not sure")
        _, out = self.cli("due")
        self.assertEqual([d["id"] for d in json.loads(out)["cold_checks_due"]], ["llm-basics"])


class TestRecordJson(Base):
    def test_record_for_the_map(self):
        self.set_role("dev")
        self.set_row("llm-basics", "provisional", "2026-11-20", evidence="ok")
        code, out = self.cli("record-json")
        d = json.loads(out)
        self.assertEqual(d["role"], "dev")
        self.assertEqual(d["topics"]["llm-basics"], {"status": "provisional", "taught": "2026-11-20"})
        self.assertEqual(d["topics"]["context-window"], {"status": "not-started"})
        self.assertEqual(d["due"], ["llm-basics"])
        self.assertEqual(d["next"], "prompt-and-system-prompt")
        self.assertEqual(len(d["topics"]), 45)


class TestCheck(Base):
    def test_fresh_file_fails_only_on_role(self):
        code, out = self.cli("check")
        self.assertEqual(code, 1)
        self.assertIn("Role code", out)
        self.set_role("dev")
        code, out = self.cli("check")
        self.assertEqual(code, 0, out)

    def test_fixed_needs_later_check(self):
        self.set_role("dev")
        self.set_row("llm-basics", "fixed", "2026-11-20", "2026-11-20", evidence="ok")
        code, out = self.cli("check")
        self.assertEqual(code, 1)
        self.assertIn("same-day check is provisional", out)

    def test_evidence_required(self):
        self.set_role("dev")
        self.set_row("llm-basics", "provisional", "2026-11-20")
        code, out = self.cli("check")
        self.assertEqual(code, 1)
        self.assertIn("needs evidence", out)

    def test_taught_before_prereq(self):
        self.set_role("dev")
        self.set_row("the-workflow-map", "provisional", "2026-11-20", evidence="ok")
        code, out = self.cli("check")
        self.assertEqual(code, 1)
        self.assertIn("never taught", out)


if __name__ == "__main__":
    unittest.main()
