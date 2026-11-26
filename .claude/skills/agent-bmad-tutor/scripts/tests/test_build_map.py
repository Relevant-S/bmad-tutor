"""Tests for build-map.py and the lesson cards. Run: python -m unittest discover -s scripts/tests"""

import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent
SKILL = SCRIPTS.parent
spec = importlib.util.spec_from_file_location("build_map", SCRIPTS / "build-map.py")
build_map = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_map)


def map_data(html: str) -> dict:
    m = re.search(r'<script type="application/json" id="map-data">(.*?)</script>', html, re.S)
    return json.loads(m.group(1))


class TestCards(unittest.TestCase):
    def test_every_topic_has_a_card(self):
        cards = build_map.load_cards()
        cur = json.loads((SKILL / "assets" / "curriculum.json").read_text(encoding="utf-8"))
        self.assertEqual(sorted(cards), sorted(t["id"] for t in cur["topics"]))
        for tid, c in cards.items():
            self.assertTrue(3 <= len(c["keyIdeas"]) <= 5, tid)
            self.assertEqual(len(c["selfCheck"]), 2, tid)
            blob = json.dumps(c)
            for bad in ("ask them", "looking for", "{project-root}", "progress.py"):
                self.assertNotIn(bad, blob.lower(), f"{tid}: tutor-only text '{bad}'")


class TestPlacement(unittest.TestCase):
    def test_parses_all_questions_and_rules(self):
        p = build_map.parse_placement(SKILL / "assets" / "placement.md")
        self.assertEqual(len(p["questions"]), 17)
        self.assertEqual(p["rules"]["everyone"], ["f1", "f2", "f4", "f7", "c1", "c2", "c3"])
        self.assertEqual(p["rules"]["dev"], ["d1", "d2"])
        self.assertEqual(p["rules"]["ba"], ["b1", "b2"])
        for q in p["questions"]:
            self.assertIn(q["answer"], "ABCD")
            self.assertEqual(len(q["options"]), 4)
        letters = [q["answer"] for q in p["questions"]]
        self.assertLessEqual(max(letters.count(x) for x in "ABCD"), 6, "answer letters too uneven")


class TestBuild(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_without_a_sanctum(self):
        out = self.root / "out"
        r = build_map.build(self.root, out, "2026-11-26")
        self.assertFalse(r["has_record"])
        html = (out / "bmad-study-map.html").read_text(encoding="utf-8")
        self.assertTrue(html.startswith("<!doctype html>"))
        d = map_data(html)
        self.assertEqual(len(d["topics"]), 45)
        self.assertTrue(all(t["status"] == "not-started" for t in d["topics"]))
        art = (out / "bmad-study-map.artifact.html").read_text(encoding="utf-8")
        self.assertTrue(art.startswith("<title>"))
        self.assertNotIn("<body>", art)

    def test_with_a_record(self):
        subprocess.run([sys.executable, str(SCRIPTS / "init-sanctum.py"), str(self.root), str(SKILL)], capture_output=True, check=True)
        m = self.root / "_bmad" / "memory" / "bmad-tutor" / "TOPICS-MASTERY.md"
        t = m.read_text(encoding="utf-8").replace("`unset`", "`ba`")
        t = re.sub(r"^\| llm-basics \| foundations \|.*$", "| llm-basics | foundations | provisional | 2026-11-20 | — | ok |", t, flags=re.M)
        m.write_text(t, encoding="utf-8")
        r = build_map.build(self.root, None, "2026-11-26")
        d = map_data(Path(r["html"]).read_text(encoding="utf-8"))
        self.assertEqual(d["learner"]["role"], "ba")
        self.assertEqual([x["id"] for x in d["due"]], ["llm-basics"])
        self.assertEqual(d["next"]["id"], "prompt-and-system-prompt")
        rel = {t["id"]: t["relevance"] for t in d["topics"]}
        self.assertEqual(rel["dev-role-in-bmad"], "optional")
        self.assertEqual(rel["subagents"], "optional")
        self.assertEqual(rel["ba-boundary"], "required")

    def test_no_raw_closing_script_tag_in_data(self):
        out = self.root / "out"
        build_map.build(self.root, out, "2026-11-26")
        html = (out / "bmad-study-map.html").read_text(encoding="utf-8")
        block = re.search(r'id="map-data">(.*?)</script>', html, re.S).group(1)
        self.assertNotIn("<", block)


if __name__ == "__main__":
    unittest.main()
