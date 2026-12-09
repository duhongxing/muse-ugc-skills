#!/usr/bin/env python3
"""Offline structure checks only; no API, no media generation."""
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples/lin-jianwei"

class Structure(unittest.TestCase):
    def test_rules(self):
        for name in ("SKILL.md", "steps/0-setup.md", "steps/2-reference.md",
                     "steps/3-master.md", "steps/4-shots.md", "steps/5-frames.md",
                     "steps/6-video.md", "templates/prompts.md"):
            self.assertIn("原创DNA适配 V1.0", (ROOT / name).read_text(encoding="utf-8"))
        self.assertTrue((ROOT / "templates/original-dna.md").is_file())

    def test_example(self):
        p = json.loads((EXAMPLE / "project.json").read_text(encoding="utf-8"))
        d = json.loads((EXAMPLE / "ref/dna.json").read_text(encoding="utf-8"))
        self.assertTrue(p["offline_plan"] and p["human_review"])
        self.assertEqual(p["status"], "blocked_missing_master")
        self.assertFalse(d["human_approved"])
        self.assertIsNone(d["master_sha256"])
        self.assertFalse((EXAMPLE / "ref/master.png").exists())
        self.assertEqual(p["dna_version"], d["version"])
        end = 0
        for s in p["segments"]:
            self.assertEqual(s["start"], end)
            self.assertEqual(s["end"] - s["start"], s["duration"])
            end = s["end"]
            for kind in ("frame", "video"):
                for lang in ("zh", "en"):
                    t = (EXAMPLE / "prompts" / f"{s['id']}_{kind}.{lang}.txt").read_text(encoding="utf-8")
                    self.assertIn("V1.2", t)
                    self.assertIn("9:16", t)
                    if kind == "video":
                        self.assertIn(s["line"], t)
        self.assertEqual(end, p["duration"])
        self.assertEqual(end, 12)

if __name__ == "__main__":
    unittest.main()
