#!/usr/bin/env python3
"""Golden-query tests for find_playbook.py (2026-12-28 locked decisions).

Run: python3 -m unittest workflows/test_find_playbook.py
     (or: python3 workflows/test_find_playbook.py)
"""
import contextlib
import importlib.util
import io
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("find_playbook",
                                              ROOT / "find_playbook.py")
finder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(finder)


def top(query, n=4):
    return [r[2] for _, r in finder.ranked_routes(query)[:n]]


def run(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = finder.main(["find_playbook.py"] + argv)
    return code, out.getvalue() + err.getvalue()


class GoldenRoutingTests(unittest.TestCase):
    def test_save_corruption_104_first_then_20(self):
        tops = top("save corruption", 2)
        self.assertTrue(tops[0][0].startswith("104-"), tops)
        self.assertTrue(tops[1][0].startswith("20-"), tops)
        tops = top("fix save corruption", 2)
        self.assertTrue(tops[0][0].startswith("104-"), tops)
        self.assertTrue(tops[1][0].startswith("20-"), tops)

    def test_elyra_sprite_121_120_31_not_02(self):
        tops = top("Elyra sprite", 3)
        flat = [p for primaries in tops for p in primaries]
        self.assertTrue(tops[0][0].startswith("121-"), tops)
        self.assertTrue(any(p.startswith("120-") for p in tops[1]), tops)
        self.assertTrue(any(p.startswith("31-") for p in tops[2]), tops)
        self.assertFalse(any(p.startswith("02-") for p in flat), tops)

    def test_unfaker_not_track_a_read_first(self):
        for _, route in finder.ranked_routes("make HD-2D character sprite"):
            if route[2] and route[2][0].startswith("120-"):
                self.assertNotIn("tools/unfaker.md", route[2])
                break
        else:
            self.fail("120 route not ranked")
        # Unfaker itself is installed+allowed: no NOT INSTALLED note.
        self.assertEqual(finder._not_installed_notes("unfaker"), [])

    def test_git_lfs_routed(self):
        tops = top("git lfs", 1)
        self.assertIn("tools/git-lfs.md", tops[0])

    def test_accessibility_in_scope(self):
        self.assertIsNone(finder._fence("accessibility"))
        tops = top("accessibility text scale", 1)
        self.assertTrue(tops[0][0].startswith("16-"), tops)

    def test_not_installed_truth(self):
        for tool in ("krita", "inkscape", "audacity", "lmms",
                     "libresprite", "laigter", "sox", "astcenc"):
            self.assertTrue(any("NOT INSTALLED" in n for n in
                                finder._not_installed_notes(tool)), tool)
        for tool in ("unfaker", "tiled", "gltfpack", "oxipng", "pngquant",
                     "ffmpeg", "gitleaks"):
            self.assertEqual(finder._not_installed_notes(tool), [], tool)


class FenceTests(unittest.TestCase):
    def test_desktop_wasd_fenced(self):
        for query in ("desktop WASD controls", "gamepad support",
                      "keyboard controls", "ultrawide desktop port"):
            kind, msg = finder._fence(query)
            self.assertEqual(kind, "excluded", query)
            self.assertIn("mobile-only Android", msg)
            self.assertIn("NOT routed", msg)
        code, out = run(["desktop", "WASD", "controls"])
        self.assertEqual(code, 0)
        self.assertIn("FENCE", out)
        self.assertNotIn("READ FIRST", out)

    def test_excluded_topics_fenced(self):
        for query in ("localization", "marketing", "monetization"):
            kind, msg = finder._fence(query)
            self.assertEqual(kind, "excluded", query)
            self.assertIn("NOT routed", msg)

    def test_banned_tool_query(self):
        kind, msg = finder._fence("use pixel snapper to clean sprites")
        self.assertEqual(kind, "banned")
        self.assertIn("BANNED", msg)
        self.assertIn("Unfaker", msg)
        code, out = run(["pixel", "snapper", "cleanup"])
        self.assertEqual(code, 0)
        self.assertIn("BANNED", out)
        self.assertNotIn("READ FIRST", out)

    def test_empty_query(self):
        code, out = run([""])
        self.assertEqual(code, 2)
        self.assertIn("empty query", out)

    def test_grep_respects_fences(self):
        code, out = run(["--grep", "pixel snapper"])
        self.assertEqual(code, 0)
        self.assertIn("BANNED", out)
        self.assertNotIn("READ FIRST", out)  # fence only, no command lines
        code, out = run(["--grep", "localization"])
        self.assertIn("FENCE", out)
        code, out = run(["--grep", "desktop"])
        self.assertIn("dead scope", out)

    def test_grep_never_returns_snapper_commands(self):
        code, out = run(["--grep", "snapper"])
        for line in out.splitlines():
            if "snapper" in line.lower():
                self.assertRegex(line.lower(),
                                 r"banned|do not|never|not use|strike|delete")


if __name__ == "__main__":
    unittest.main()
