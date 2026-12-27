#!/usr/bin/env python3
"""One-command Chapter 1 truth gate (QA-owned; read-only).

Why this exists: `run_validators.py --all` can print PASS while the
benchmark's real Gate 1A FAILs sit outside it, WARN/GAP lines are
truncated to each validator's last 2 lines, the negative (mutation)
tests are not in the gate at all, and parallel teams edit the tree
mid-run so a quoted result has no revision attached. This gate runs
every layer in one command, never truncates a WARN/GAP/FAIL line,
and stamps the tree before and after so a moved tree is reported
instead of silently invalidating the result.

Suites (all read-only; PYTHONDONTWRITEBYTECODE is forced):
  1. run_validators.py --all     (22 validators)
  2. validate_benchmark.py       (30P/11W/5F at 2026-12-27; FAILs are
                                  real Gate 1A gaps, kept visible)
  3. unittest negative tests     (broken data must FAIL)
  4. run_self_tests.sh           (Roslyn compile + Mono self-tests;
                                  skipped only with --fast)

Exit codes:
  0  GREEN            every suite passed, no WARN/GAP, tree frozen
  2  GREEN-WITH-GAPS  no FAIL, but WARN/GAP present (or --fast partial)
  1  RED              at least one suite failed
  3  UNFROZEN         tree changed during the run; result is a
                      snapshot, not a gate verdict (rerun on a
                      frozen tree). Takes precedence over 0/1/2;
                      the verdict line still states RED/GREEN.

Usage:
  python3 Tools/run_gate.py            # full gate (~2 min)
  python3 Tools/run_gate.py --fast     # skip self-tests (partial)
  python3 Tools/run_gate.py --verbose  # full suite output
  python3 Tools/run_gate.py --json     # machine summary at the end
  python3 Tools/run_gate.py --stamp-only
  python3 Tools/run_gate.py --self-test

Stamp scope: Assets + Tools + ProjectSettings + Packages (content
hash per file). Docs/ is excluded (QA/benchmark prose is not the
thing being gated; benchmark reads handoff doc 04/06 state outside
this tree). A stamp proves which tree was tested, nothing more:
static pass != runtime != visual != device.
"""
from __future__ import annotations

import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOLS = ROOT / "Tools"
STAMP_DIRS = ["Assets", "Tools", "ProjectSettings", "Packages"]
NOTABLE = re.compile(r"\[FAIL\]|\[WARN\]|\bGAP\b|art_needed|"
                     r"^FAIL |candidate-unwired|FAILURES PRESENT|"
                     r"EXCEPTION|SKIPPED")


def tree_manifest() -> dict[str, str]:
    manifest: dict[str, str] = {}
    for name in STAMP_DIRS:
        base = ROOT / name
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if not path.is_file():
                continue
            if "__pycache__" in path.parts or path.suffix == ".pyc":
                continue
            digest = hashlib.sha256()
            with path.open("rb") as fh:
                for chunk in iter(lambda: fh.read(1 << 20), b""):
                    digest.update(chunk)
            manifest[str(path.relative_to(ROOT))] = digest.hexdigest()
    return manifest


def stamp_of(manifest: dict[str, str]) -> str:
    digest = hashlib.sha256()
    for rel in sorted(manifest):
        digest.update(rel.encode())
        digest.update(b"\0")
        digest.update(manifest[rel].encode())
        digest.update(b"\n")
    return digest.hexdigest()[:16]


def count_lines(text: str) -> dict[str, int]:
    return {
        "pass": len(re.findall(r"\[PASS\]", text)),
        "fail": len(re.findall(r"\[FAIL\]", text))
        + len(re.findall(r"^FAIL \S", text, re.M)),
        "warn": len(re.findall(r"\[WARN\]", text)),
        "gap": len(re.findall(r"\bGAP\b", text)),
    }


def notable_lines(text: str) -> list[str]:
    seen: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped and NOTABLE.search(stripped) \
                and stripped not in seen:
            seen.append(stripped)
    return seen


def verdict(suites: list[dict], frozen: bool, partial: bool) -> tuple[str, int]:
    failed = [s for s in suites if s["exit"] != 0]
    gaps = sum(s["counts"]["warn"] + s["counts"]["gap"] for s in suites)
    if failed:
        label, code = "RED", 1
    elif gaps or partial:
        label, code = "GREEN-WITH-GAPS" + (" (PARTIAL: --fast)" if partial else ""), 2
    else:
        label, code = "GREEN", 0
    if not frozen:
        return f"{label} + UNFROZEN (tree changed mid-run; snapshot only)", 3
    return label, code


def run_suite(name: str, cmd: list[str], cwd: pathlib.Path,
              verbose: bool) -> dict:
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    start = time.time()
    try:
        proc = subprocess.run(cmd, cwd=cwd, capture_output=True,
                              text=True, timeout=900, env=env)
        output = proc.stdout + proc.stderr
        code = proc.returncode
    except subprocess.TimeoutExpired as exc:
        output = (exc.stdout or b"").decode(errors="replace") \
            + f"\nTIMEOUT after 900s: {name}"
        code = 124
    seconds = round(time.time() - start, 1)
    counts = count_lines(output)
    print(f"== {name}: exit {code} in {seconds}s "
          f"([PASS] {counts['pass']} / [FAIL] {counts['fail']} / "
          f"[WARN] {counts['warn']} / GAP {counts['gap']})")
    if verbose:
        print(output)
    else:
        for line in notable_lines(output):
            print(f"   {line}")
    return {"name": name, "exit": code, "seconds": seconds,
            "counts": counts, "notable": notable_lines(output)}


def self_test() -> int:
    sample = ("[PASS] a\n[FAIL] b\n[WARN] c\nGAP: d\n"
              "FAIL validate_x.py\nart_needed specs\n[PASS] e\n")
    counts = count_lines(sample)
    assert counts == {"pass": 2, "fail": 2, "warn": 1, "gap": 1}, counts
    assert len(notable_lines(sample)) == 5, notable_lines(sample)
    green = [{"exit": 0, "counts": {"warn": 0, "gap": 0}}]
    gappy = [{"exit": 0, "counts": {"warn": 1, "gap": 0}}]
    red = [{"exit": 1, "counts": {"warn": 0, "gap": 0}}]
    assert verdict(green, True, False) == ("GREEN", 0)
    assert verdict(gappy, True, False)[1] == 2
    assert verdict(green, True, True)[1] == 2  # --fast never plain green
    assert verdict(red, True, False) == ("RED", 1)
    assert verdict(red, False, False)[1] == 3
    assert verdict(green, False, False)[1] == 3
    print("run_gate self-test: PASS (parser + verdict/exit logic)")
    return 0


def main(argv: list[str]) -> int:
    if "--self-test" in argv:
        return self_test()
    verbose = "--verbose" in argv
    partial = "--fast" in argv

    before = tree_manifest()
    stamp_before = stamp_of(before)
    print(f"tree stamp (before): {stamp_before} "
          f"({len(before)} files: {'+'.join(STAMP_DIRS)})")
    if "--stamp-only" in argv:
        return 0

    suites = [
        run_suite("validators --all",
                  [sys.executable, str(TOOLS / "run_validators.py"), "--all"],
                  ROOT, verbose),
        run_suite("benchmark (Gate 1A truth)",
                  [sys.executable, str(TOOLS / "validate_benchmark.py")],
                  ROOT, verbose),
        run_suite("negative tests (unittest)",
                  [sys.executable, "-m", "unittest",
                   "test_validators", "test_difficulty_chapter1"],
                  TOOLS, verbose),
    ]
    if partial:
        print("== self-tests: SKIPPED (--fast; verdict is partial)")
    else:
        suites.append(run_suite(
            "self-tests (Roslyn + Mono)",
            ["bash", str(TOOLS / "run_self_tests.sh")], ROOT, verbose))

    after = tree_manifest()
    stamp_after = stamp_of(after)
    changed = sorted(rel for rel in set(before) | set(after)
                     if before.get(rel) != after.get(rel))
    frozen = not changed
    print(f"tree stamp (after):  {stamp_after}")
    if changed:
        print(f"UNFROZEN: {len(changed)} file(s) changed during the gate:")
        for rel in changed[:20]:
            print(f"   {rel}")
        if len(changed) > 20:
            print(f"   ... and {len(changed) - 20} more")

    label, code = verdict(suites, frozen, partial)
    failed = [s["name"] for s in suites if s["exit"] != 0]
    print(f"TRUTH GATE: {label} "
          f"(suites {len(suites) - len(failed)}/{len(suites)} passed"
          + (f"; failed: {', '.join(failed)}" if failed else "")
          + f"; stamp {stamp_before})")
    print("Reminder: static/headless only. Candidate != final; "
          "Gate 1A needs independent QC + playtest + POCO proof.")
    if "--json" in argv:
        print(json.dumps({
            "verdict": label, "exit": code, "frozen": frozen,
            "partial": partial, "stamp_before": stamp_before,
            "stamp_after": stamp_after, "changed_files": changed,
            "suites": suites,
        }, indent=1))
    return code


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
