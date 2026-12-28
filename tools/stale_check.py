#!/usr/bin/env python3
"""Stale-check for Eclipsia single-source-of-truth files (playbook 136).

Stdlib only. Checks, without modifying anything:
  1. Topic count claimed in workflows/README.md vs actual numbered
     workflows/[0-9]*.md files on disk.
  2. Topic-count mentions in workflows/BOUNDARIES.md vs actual files.
  3. mtime age of studio/CURRENT.md, studio/STATUS.md,
     studio/LEDGER.md, workflows/BOUNDARIES.md (age = WARN, missing
     = FAIL), plus age skew between them.
  4. studio/handoffs/ index (README.md / INDEX.md) vs handoff files:
     unindexed file = WARN, indexed-but-missing file = FAIL.

Prints one PASS/WARN/FAIL line per check plus a summary.
Exit code is nonzero only when at least one check FAILs.

Usage: python3 tools/stale_check.py [--root DIR] [--max-age-hours N]
"""
import argparse
import re
import sys
import time
from pathlib import Path

TOPIC_RE = re.compile(r"(\d+)\s+topics\b")
STATE_FILES = (
    "studio/CURRENT.md",
    "studio/STATUS.md",
    "studio/LEDGER.md",
    "workflows/BOUNDARIES.md",
)
INDEX_NAMES = ("README.md", "INDEX.md", "index.md")


def actual_topic_count(root):
    wf = Path(root) / "workflows"
    if not wf.is_dir():
        return None
    return sum(1 for p in wf.iterdir()
               if p.is_file() and re.match(r"\d+.*\.md$", p.name))


def _read(path):
    try:
        return Path(path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None


def check_readme_count(root):
    actual = actual_topic_count(root)
    if actual is None:
        return ("FAIL", "readme-topic-count", "workflows/ directory missing")
    text = _read(Path(root) / "workflows" / "README.md")
    if text is None:
        return ("FAIL", "readme-topic-count", "workflows/README.md missing")
    m = TOPIC_RE.search(text)
    if not m:
        return ("WARN", "readme-topic-count",
                f"no 'N topics' count in workflows/README.md; actual={actual}")
    claimed = int(m.group(1))
    if claimed == actual:
        return ("PASS", "readme-topic-count",
                f"README claims {claimed} topics, actual {actual}")
    return ("FAIL", "readme-topic-count",
            f"README claims {claimed} topics, actual {actual} "
            f"numbered workflows/*.md files — sync the index/counts")


def check_boundaries_count(root):
    actual = actual_topic_count(root)
    if actual is None:
        return ("FAIL", "boundaries-topic-count", "workflows/ directory missing")
    text = _read(Path(root) / "workflows" / "BOUNDARIES.md")
    if text is None:
        return ("FAIL", "boundaries-topic-count",
                "workflows/BOUNDARIES.md missing")
    mentions = [int(n) for n in TOPIC_RE.findall(text)]
    if not mentions:
        return ("WARN", "boundaries-topic-count",
                f"no 'N topics' mention in BOUNDARIES.md; actual={actual}")
    if all(n == actual for n in mentions):
        return ("PASS", "boundaries-topic-count",
                f"BOUNDARIES mentions {mentions}, actual {actual}")
    if actual in mentions:
        return ("WARN", "boundaries-topic-count",
                f"BOUNDARIES mentions {mentions}, actual {actual}; "
                f"stale/historical count mention(s) present — date or fix them")
    return ("FAIL", "boundaries-topic-count",
            f"BOUNDARIES mentions {mentions}, actual {actual} — sync counts")


def check_state_age(root, now=None, max_age_hours=48.0):
    now = time.time() if now is None else now
    results, mtimes = [], {}
    for rel in STATE_FILES:
        p = Path(root) / rel
        if not p.is_file():
            results.append(("FAIL", f"age:{rel}", "missing"))
            continue
        mtime = p.stat().st_mtime
        mtimes[rel] = mtime
        age_h = (now - mtime) / 3600.0
        if age_h < -1.0:
            results.append(("WARN", f"age:{rel}",
                            f"mtime {-age_h:.1f}h in the future — clock/checkout skew?"))
        elif age_h > max_age_hours:
            results.append(("WARN", f"age:{rel}",
                            f"last modified {age_h:.1f}h ago "
                            f"(> {max_age_hours:g}h) — stale? sync duty owed"))
        else:
            results.append(("PASS", f"age:{rel}",
                            f"last modified {age_h:.1f}h ago"))
    if len(mtimes) >= 2:
        skew_h = (max(mtimes.values()) - min(mtimes.values())) / 3600.0
        if skew_h > max_age_hours:
            results.append(("WARN", "age:skew",
                            f"state files span {skew_h:.1f}h of mtimes "
                            f"(> {max_age_hours:g}h) — one of them was not "
                            f"synced with the others"))
    return results


def check_handoffs(root):
    d = Path(root) / "studio" / "handoffs"
    if not d.is_dir():
        return [("WARN", "handoffs-index", "studio/handoffs/ missing")]
    files = sorted(p.name for p in d.iterdir() if p.is_file())
    index = next((n for n in INDEX_NAMES if n in files), None)
    handoffs = [n for n in files if n != index and not n.startswith("TEMPLATE-")]
    if not handoffs:
        return [("PASS", "handoffs-index",
                 "no handoff files" + (f"; index {index} present" if index else ""))]
    if index is None:
        return [("WARN", "handoffs-index",
                 f"{len(handoffs)} handoff file(s) {handoffs} but no "
                 f"README.md/INDEX.md index")]
    text = _read(d / index) or ""
    results = []
    unindexed = [n for n in handoffs if n not in text]
    if unindexed:
        results.append(("WARN", "handoffs-index",
                        f"not mentioned in {index}: {unindexed}"))
    linked = set(re.findall(r"\]\(([^)\s]+\.md)\)", text))
    missing = sorted(n for n in linked
                     if not (d / Path(n).name).is_file()
                     and not (d / n).is_file())
    if missing:
        results.append(("FAIL", "handoffs-index",
                        f"{index} links missing file(s): {missing}"))
    if not results:
        results.append(("PASS", "handoffs-index",
                        f"{len(handoffs)} handoff(s) all indexed in {index}"))
    return results


def run(root, now=None, max_age_hours=48.0):
    results = [check_readme_count(root), check_boundaries_count(root)]
    results += check_state_age(root, now=now, max_age_hours=max_age_hours)
    results += check_handoffs(root)
    return results


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent),
                    help="repo root (default: parent of tools/)")
    ap.add_argument("--max-age-hours", type=float, default=48.0,
                    help="mtime age above which state files WARN (default 48)")
    args = ap.parse_args(argv)
    results = run(args.root, max_age_hours=args.max_age_hours)
    for status, name, detail in results:
        print(f"{status} {name}: {detail}")
    counts = {s: sum(1 for r in results if r[0] == s)
              for s in ("PASS", "WARN", "FAIL")}
    print(f"SUMMARY: {counts['PASS']} PASS, {counts['WARN']} WARN, "
          f"{counts['FAIL']} FAIL")
    return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
