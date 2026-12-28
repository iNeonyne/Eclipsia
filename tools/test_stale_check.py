#!/usr/bin/env python3
"""Tests for tools/stale_check.py — tmp fixtures only, stdlib unittest.

Run: python3 tools/test_stale_check.py
"""
import contextlib
import importlib.util
import io
import os
import tempfile
import time
import unittest
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "stale_check", Path(__file__).with_name("stale_check.py"))
sc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sc)

NOW = 1_800_000_000.0  # fixed 'now' so ages are deterministic


def make_repo(root, topics=2, readme_count=2, boundaries_counts=(2,),
              state_age_h=1.0, handoffs=(), index_text=None):
    root = Path(root)
    (root / "workflows").mkdir(parents=True)
    (root / "studio" / "handoffs").mkdir(parents=True)
    for i in range(1, topics + 1):
        (root / "workflows" / f"{i:02d}-topic-{i}.md").write_text("# t\n")
    (root / "workflows" / "README.md").write_text(
        f"Counts: **{readme_count} topics**\n" if readme_count is not None
        else "no count here\n")
    mentions = ", ".join(f"{n} topics" for n in boundaries_counts)
    (root / "workflows" / "BOUNDARIES.md").write_text(
        f"Counts: {mentions}\n" if boundaries_counts else "no count\n")
    for rel in ("studio/CURRENT.md", "studio/STATUS.md", "studio/LEDGER.md",
                "workflows/BOUNDARIES.md"):
        p = root / rel
        if not p.exists():
            p.write_text("# state\n")
        t = NOW - state_age_h * 3600
        os.utime(p, (t, t))
    for name in handoffs:
        (root / "studio" / "handoffs" / name).write_text("# handoff\n")
    if index_text is not None:
        (root / "studio" / "handoffs" / "README.md").write_text(index_text)
    return root


class StaleCheckTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def statuses(self, results):
        return {name: status for status, name, _ in results}

    def test_healthy_repo_all_pass_exit_0(self):
        make_repo(self.root, handoffs=("a.md",),
                  index_text="- [a](a.md)\n")
        results = sc.run(self.root, now=NOW)
        self.assertTrue(all(s == "PASS" for s, _, _ in results), results)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(sc.main(["--root", str(self.root),
                                      "--max-age-hours", "100000"]), 0)

    def test_readme_count_mismatch_fails(self):
        make_repo(self.root, topics=3, readme_count=2,
                  boundaries_counts=(3,))
        status, _, detail = sc.check_readme_count(self.root)
        self.assertEqual(status, "FAIL")
        self.assertIn("claims 2", detail)
        self.assertIn("actual 3", detail)

    def test_readme_missing_count_warns_not_fails(self):
        make_repo(self.root, readme_count=None)
        self.assertEqual(sc.check_readme_count(self.root)[0], "WARN")

    def test_boundaries_all_stale_fails_mixed_warns(self):
        make_repo(self.root, boundaries_counts=(99,))
        self.assertEqual(sc.check_boundaries_count(self.root)[0], "FAIL")
        make_repo(self.root / "mixed", boundaries_counts=(2, 99))
        self.assertEqual(
            sc.check_boundaries_count(self.root / "mixed")[0], "WARN")

    def test_old_state_files_warn_missing_fails(self):
        make_repo(self.root, state_age_h=100.0)
        got = self.statuses(sc.check_state_age(self.root, now=NOW))
        self.assertEqual(got["age:studio/CURRENT.md"], "WARN")
        (self.root / "studio" / "LEDGER.md").unlink()
        got = self.statuses(sc.check_state_age(self.root, now=NOW))
        self.assertEqual(got["age:studio/LEDGER.md"], "FAIL")

    def test_state_skew_warns(self):
        make_repo(self.root, state_age_h=1.0)
        old = NOW - 100 * 3600
        os.utime(self.root / "studio" / "STATUS.md", (old, old))
        got = self.statuses(sc.check_state_age(self.root, now=NOW))
        self.assertEqual(got["age:skew"], "WARN")

    def test_handoffs_unindexed_warns_missing_link_fails(self):
        make_repo(self.root, handoffs=("a.md", "b.md"),
                  index_text="- [a](a.md)\n- [gone](gone.md)\n")
        results = sc.check_handoffs(self.root)
        self.assertEqual(sorted(s for s, _, _ in results), ["FAIL", "WARN"])

    def test_handoffs_no_index_warns_empty_passes(self):
        make_repo(self.root, handoffs=("a.md",))
        self.assertEqual(sc.check_handoffs(self.root)[0][0], "WARN")
        make_repo(self.root / "empty")
        self.assertEqual(sc.check_handoffs(self.root / "empty")[0][0], "PASS")

    def test_main_nonzero_only_on_fail(self):
        # WARN-only repo (old state files, counts correct): exit 0.
        make_repo(self.root, state_age_h=10000.0)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(sc.main(["--root", str(self.root)]), 0)
        # FAIL repo (readme count wrong): exit nonzero.
        make_repo(self.root / "bad", readme_count=42)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(sc.main(["--root", str(self.root / "bad")]), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
