"""Import-before-autotest enforcement in the headless runners.

Uses a stub Blazium binary that logs its argv, so ordering and
fail-closed behaviour are proven without importing the real tree
(a real import mutates .import sidecars; full suite is a gate run,
not a unit test). Scripts are copied into a temp project layout
because they derive PROJECT from their own location; proof_ladder's
STATIC rung then points at a missing residency_audit.py and FAILs,
which is fine — these tests assert only import/autotest ordering.
"""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent

STUB = """#!/usr/bin/env bash
echo "$@" >> "$STUB_LOG"
case "$*" in
  *--version*) echo "stub-0.0" ;;
  *--import*) [ -n "${STUB_FAIL_IMPORT:-}" ] && exit 3 ;;
esac
exit 0
"""


class RunnerImportOrderTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        tools = self.tmp / "game" / "tools"
        tools.mkdir(parents=True)
        for name in ("run_blazium.sh", "proof_ladder.sh"):
            shutil.copy(TOOLS / name, tools / name)
        self.stub = self.tmp / "blazium-stub"
        self.stub.write_text(STUB)
        self.stub.chmod(0o755)
        self.log = self.tmp / "stub.log"

    def run_script(self, script, *args, fail_import=False):
        env = dict(os.environ, BLAZIUM=str(self.stub), STUB_LOG=str(self.log))
        if fail_import:
            env["STUB_FAIL_IMPORT"] = "1"
        proc = subprocess.run(
            ["bash", str(self.tmp / "game" / "tools" / script), *args],
            capture_output=True, text=True, env=env, timeout=60,
        )
        calls = self.log.read_text().splitlines() if self.log.exists() else []
        return proc, calls

    @staticmethod
    def kinds(calls):
        out = []
        for call in calls:
            if "--import" in call:
                out.append("import")
            elif "--aw-dir" in call:
                out.append("autotest")
            elif "playthrough" in call:
                out.append("playthrough")
            elif "--quit-after" in call:
                out.append("run")
        return out

    def test_autotest_imports_first(self):
        proc, calls = self.run_script("run_blazium.sh", "autotest")
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual(self.kinds(calls), ["import", "autotest"])

    def test_autowork_imports_first(self):
        proc, calls = self.run_script("run_blazium.sh", "autowork")
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual(self.kinds(calls), ["import", "autotest"])

    def test_playthrough_and_run_import_first(self):
        for cmd, kind in (("playthrough", "playthrough"), ("run", "run")):
            with self.subTest(cmd=cmd):
                self.log.unlink(missing_ok=True)
                proc, calls = self.run_script("run_blazium.sh", cmd)
                self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
                self.assertEqual(self.kinds(calls), ["import", kind])

    def test_all_imports_exactly_once(self):
        proc, calls = self.run_script("run_blazium.sh", "all")
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual(
            self.kinds(calls), ["import", "autotest", "playthrough", "run"]
        )

    def test_import_failure_blocks_autotest(self):
        proc, calls = self.run_script(
            "run_blazium.sh", "autotest", fail_import=True
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertEqual(self.kinds(calls), ["import"])

    def test_proof_ladder_imports_before_autotest(self):
        proc, calls = self.run_script("proof_ladder.sh")
        self.assertEqual(self.kinds(calls), ["import", "autotest", "run"])
        self.assertIn("AUTOTEST PASS", proc.stdout)

    def test_proof_ladder_import_failure_blocks_downstream(self):
        proc, calls = self.run_script("proof_ladder.sh", fail_import=True)
        self.assertNotEqual(proc.returncode, 0)
        self.assertEqual(self.kinds(calls), ["import"])
        self.assertIn("AUTOTEST NOT RUN (blocked: IMPORTED FAIL", proc.stdout)
        self.assertIn("RUNTIME NOT RUN (blocked: IMPORTED FAIL", proc.stdout)


if __name__ == "__main__":
    unittest.main()
