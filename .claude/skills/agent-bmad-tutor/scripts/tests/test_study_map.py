"""Tests for the study map page (study-map/bmad-study-map.html). Run: python -m unittest discover -s scripts/tests"""

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent
SKILL = SCRIPTS.parent
REPO = SKILL.parents[2]
PAGE = REPO / "study-map" / "bmad-study-map.html"
sys.path.insert(0, str(SCRIPTS))
import placement  # noqa: E402

TEXT = PAGE.read_text(encoding="utf-8")


def const(name):
    i = TEXT.index(f"const {name} = ") + len(f"const {name} = ")
    value, _ = json.JSONDecoder().raw_decode(TEXT[i:])
    return value


class TestLessons(unittest.TestCase):
    def test_one_lesson_per_topic_with_curriculum_prereqs(self):
        cur = json.loads((SKILL / "assets" / "curriculum.json").read_text(encoding="utf-8"))
        tasks = [t for n in ("TASKS_F1", "TASKS_F2", "TASKS_CORE", "TASKS_DEV", "TASKS_BA") for t in const(n)]
        self.assertEqual([t["id"] for t in tasks], [t["id"] for t in cur["topics"]], "lessons must follow the curriculum order")
        by = {t["id"]: t for t in cur["topics"]}
        for t in tasks:
            self.assertEqual(t["prereqs"], by[t["id"]]["prereqs"], t["id"])
            self.assertEqual(t.get("opt", []), by[t["id"]].get("role_optional_for", []), t["id"])
            self.assertGreaterEqual(len(t["cases"]), 2, t["id"])
            for k in t["checks"]:
                self.assertEqual(len(k["opts"]), 4, k["id"])
                self.assertIn(k["a"], range(4), k["id"])

    def test_glossary_terms_exist(self):
        g = const("GLOSSARY")
        for key in set(re.findall(r"\{\{([^}|]+)(?:\|[^}]+)?\}\}", TEXT)):
            self.assertTrue(key.lower() in g, f"{{{{{key}}}}} has no GLOSSARY entry")

    def test_every_abbreviation_has_a_tooltip(self):
        r = subprocess.run([sys.executable, str(REPO / "study-map" / "check-abbreviations.py")], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class TestPlacementMatchesChat(unittest.TestCase):
    def test_same_questions_and_rules_as_placement_md(self):
        p = placement.parse_placement(SKILL / "assets" / "placement.md")
        m = const("PLACEMENT")
        self.assertEqual(m["rules"], p["rules"])
        self.assertEqual([r[0] for r in m["roles"]], [r["code"] for r in p["roles"]])
        self.assertEqual([e[0] for e in m["exp"]], [e["code"] for e in p["exp"]])
        for q in p["questions"]:
            mq = m["questions"][q["id"]]
            self.assertEqual((mq["topic"], mq["q"], mq["opts"], "ABCD"[mq["a"]]), (q["topic"], q["q"], q["options"], q["answer"]), q["id"])


class TestViews(unittest.TestCase):
    def test_whos_who_links(self):
        cats = const("REL_CATS"); nodes = const("REL_NODES"); ids = {n["id"] for n in nodes}
        lesson_ids = {t["id"] for n in ("TASKS_F1", "TASKS_F2", "TASKS_CORE", "TASKS_DEV", "TASKS_BA") for t in const(n)}
        for n in nodes:
            self.assertIn(n["cat"], cats, n["id"])
            for l in n.get("lessons", []):
                self.assertIn(l, lesson_ids, n["id"])
        for a, b, _ in const("REL_EDGES"):
            self.assertIn(a, ids); self.assertIn(b, ids)

    def test_workflow_view_chips_and_lessons(self):
        ids = {n["id"] for n in const("REL_NODES")}
        cats = const("REL_CATS")
        lesson_ids = {t["id"] for n in ("TASKS_F1", "TASKS_F2", "TASKS_CORE", "TASKS_DEV", "TASKS_BA") for t in const(n)}
        chips = [c for st in const("JOURNEY") for c in st["orgs"] + st["rules"]] + const("JOURNEY_OVERSIGHT")
        chips += [c for n in const("JOURNEY_NODES") for c in n.get("orgs", []) + n.get("rules", [])]
        for c in chips:
            self.assertIn(c[1], cats, c)
            if c[2]:
                self.assertIn(c[2], ids, c)
        for st in const("JOURNEY"):
            for l in st["lessons"]:
                self.assertIn(l, lesson_ids, st["name"])
        icons = const("JOURNEY_ICONS")
        for n in const("JOURNEY_NODES"):
            self.assertIn(n["k"], ("step", "dec", "end"), n["id"])
            if n.get("icon"):
                self.assertIn(n["icon"], icons, n["id"])


class TestArtifactBuild(unittest.TestCase):
    def test_strips_wrapper_and_reports_version(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "map.html"
            r = subprocess.run([sys.executable, str(SCRIPTS / "build-map-artifact.py"), str(REPO), "--out", str(out)], capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            body = out.read_text(encoding="utf-8")
            self.assertFalse(body.lstrip().lower().startswith("<!doctype"))
            self.assertNotIn("<body>", body)
            self.assertIn("map_version:", r.stdout)
            self.assertIn('const MAP_VERSION = "', body)


if __name__ == "__main__":
    unittest.main()
