#!/usr/bin/env python3
"""Tests for tools/asset_manifest.py (workflows/129 §3).

Black-box CLI tests in temporary directories; no repo files touched.
Run: python3 -m unittest tools.test_asset_manifest  (from repo root)
 or: python3 tools/test_asset_manifest.py
"""
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "asset_manifest.py"


class AssetManifestTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        self.manifest = self.repo / "studio" / "manifests" / "assets.jsonl"

    def run_cli(self, *argv):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *argv],
            cwd=self.repo, capture_output=True, text=True)

    def write_asset(self, rel, data=b"fake-png-bytes"):
        path = self.repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path

    def add(self, rel, *extra):
        return self.run_cli(
            "add", rel, "--repo-root", str(self.repo),
            "--source", "studio-authored; test fixture",
            "--status", "candidate", "--licence", "studio-authored",
            "--verdict", "NOT RUN",
            "--recorded", "2026-12-28 studio/handoffs/test.md", *extra)

    def rows(self):
        return [json.loads(line) for line in
                self.manifest.read_text(encoding="utf-8").splitlines() if line.strip()]

    def test_add_appends_schema_row_and_creates_dirs(self):
        data = b"\x89PNG fake"
        self.write_asset("art/elyra_idle_s.png", data)
        result = self.add("art/elyra_idle_s.png")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(self.manifest.is_file())  # dirs were created
        (row,) = self.rows()
        self.assertEqual(list(row), ["path", "bytes", "sha256", "source",
                                     "status", "user_verdict", "licence",
                                     "recorded"])
        self.assertEqual(row["path"], "art/elyra_idle_s.png")
        self.assertEqual(row["bytes"], len(data))
        self.assertEqual(row["sha256"], hashlib.sha256(data).hexdigest())
        self.assertEqual(row["status"], "candidate")
        self.assertEqual(row["user_verdict"], "NOT RUN")
        self.assertEqual(row["licence"], "studio-authored")

    def test_add_second_row_appends_not_overwrites(self):
        self.write_asset("art/a.png", b"a")
        self.write_asset("art/b.png", b"bb")
        self.assertEqual(self.add("art/a.png").returncode, 0)
        self.assertEqual(self.add("art/b.png").returncode, 0)
        self.assertEqual([r["path"] for r in self.rows()],
                         ["art/a.png", "art/b.png"])

    def test_verify_passes_clean_manifest(self):
        self.write_asset("art/a.png", b"a")
        self.write_asset("art/b.png", b"bb")
        self.add("art/a.png")
        self.add("art/b.png")
        result = self.run_cli("verify", "--repo-root", str(self.repo))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PASS art/a.png", result.stdout)
        self.assertIn("PASS art/b.png", result.stdout)
        # Positional manifest argument works too.
        result = self.run_cli("verify", str(self.manifest),
                              "--repo-root", str(self.repo))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_verify_empty_manifest_says_no_assets_verified(self):
        self.manifest.parent.mkdir(parents=True, exist_ok=True)
        self.manifest.write_text("")
        result = self.run_cli("verify", "--repo-root", str(self.repo))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("0 manifest row(s)", result.stdout)
        self.assertIn("no assets verified", result.stdout)

    def test_verify_detects_tampered_bytes(self):
        path = self.write_asset("art/a.png", b"original")
        self.add("art/a.png")
        path.write_bytes(b"tampered!")  # same length class, different hash
        result = self.run_cli("verify", "--repo-root", str(self.repo))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("FAIL art/a.png", result.stdout)
        self.assertIn("sha256 mismatch", result.stdout)

    def test_verify_detects_missing_file(self):
        path = self.write_asset("art/a.png", b"a")
        self.add("art/a.png")
        path.unlink()
        result = self.run_cli("verify", "--repo-root", str(self.repo))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("FAIL art/a.png", result.stdout)
        self.assertIn("missing", result.stdout)

    def test_verify_missing_manifest_fails(self):
        result = self.run_cli("verify", "--repo-root", str(self.repo))
        self.assertNotEqual(result.returncode, 0)

    def test_snapshot_sorted_sha_path_bytes(self):
        self.write_asset("art/b.png", b"bb")
        self.write_asset("art/a.png", b"a")
        self.add("art/b.png")  # inserted out of order on purpose
        self.add("art/a.png")
        result = self.run_cli("snapshot", "--repo-root", str(self.repo))
        self.assertEqual(result.returncode, 0, result.stderr)
        expected = [
            f"{hashlib.sha256(b'a').hexdigest()}  art/a.png  1",
            f"{hashlib.sha256(b'bb').hexdigest()}  art/b.png  2",
        ]
        self.assertEqual(result.stdout.splitlines(), expected)

    def test_add_rejects_absolute_path(self):
        path = self.write_asset("art/a.png", b"a")
        result = self.add(str(path))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("absolute", result.stderr)
        self.assertFalse(self.manifest.exists())

    def test_add_rejects_escaping_path_and_missing_file(self):
        self.assertNotEqual(self.add("../outside.png").returncode, 0)
        self.assertNotEqual(self.add("art/nope.png").returncode, 0)

    def test_add_rejects_invalid_status(self):
        self.write_asset("art/a.png", b"a")
        result = self.run_cli(
            "add", "art/a.png", "--repo-root", str(self.repo),
            "--status", "final")
        self.assertNotEqual(result.returncode, 0)

    def test_production_guard_blocks_unknown_licence(self):
        self.write_asset("art/a.png", b"a")
        result = self.run_cli(
            "add", "art/a.png", "--repo-root", str(self.repo),
            "--source", "external", "--status", "production",
            "--licence", "unknown", "--verdict", "PASS",
            "--recorded", "2026-12-28 studio/handoffs/test.md")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("licence", result.stderr)
        self.assertFalse(self.manifest.exists())

    def test_production_guard_blocks_non_pass_verdict(self):
        self.write_asset("art/a.png", b"a")
        for verdict in ("NOT RUN", "FAIL"):
            result = self.run_cli(
                "add", "art/a.png", "--repo-root", str(self.repo),
                "--source", "studio-authored", "--status", "production",
                "--licence", "studio-authored", "--verdict", verdict,
                "--recorded", "2026-12-28 studio/handoffs/test.md")
            self.assertNotEqual(result.returncode, 0, verdict)
            self.assertIn("verdict PASS", result.stderr)

    def test_production_allowed_with_known_licence_and_pass(self):
        self.write_asset("art/a.png", b"a")
        result = self.run_cli(
            "add", "art/a.png", "--repo-root", str(self.repo),
            "--source", "studio-authored", "--status", "production",
            "--licence", "studio-authored", "--verdict", "PASS",
            "--recorded", "2026-12-28 studio/handoffs/test.md")
        self.assertEqual(result.returncode, 0, result.stderr)
        (row,) = self.rows()
        self.assertEqual(row["status"], "production")
        verify = self.run_cli("verify", "--repo-root", str(self.repo))
        self.assertEqual(verify.returncode, 0, verify.stdout)

    def test_verify_rejects_hand_edited_production_row(self):
        # A row edited to production/unknown must fail verify (§3.2(3)),
        # even when hash and size still match.
        self.write_asset("art/a.png", b"a")
        self.add("art/a.png")
        (row,) = self.rows()
        row.update(status="production", licence="unknown")
        self.manifest.write_text(json.dumps(row) + "\n", encoding="utf-8")
        result = self.run_cli("verify", "--repo-root", str(self.repo))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("FAIL art/a.png", result.stdout)


if __name__ == "__main__":
    unittest.main()
