#!/usr/bin/env python3
"""Cycle4 writer pack checks: speaking cap, bark gates, journal, ageing."""
import pathlib, re, sys
root = pathlib.Path(__file__).parent
lore = (root/"01-lore-west-barks-codex.md").read_text()
sq = (root/"03-side-quest-second-bowl.md").read_text()
fails = []
def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: fails.append(name)

# speaking cap: no ambient roles / lore barks as speech; no 2nd repairer
check("lore ambient speaking roles = 0 stated", "Ambient speaking roles: **0**" in lore)
check("no lore bark table rows", not re.search(r"\| `bark_ch1_", lore))
check("no Another repairer speaker", "Another repairer" not in sq)
check("no repairer/trader bark IDs", not re.search(r"bark_sq_west_second_bowl_(repairer|trader)", sq))
check("ledger 2/2 stated", "cap 2/2" in sq and "2/2 cap, full" in lore)
# bark gates: every quest bark row carries ch1 window
rows = [l for l in sq.splitlines() if l.startswith("| `bark_sq_west")]
check(f"quest bark rows={len(rows)} all ch1-gated", len(rows)==8 and all("ch1" in r for r in rows))
check("alba pre barks after-meal gated", all("after-meal" in r for r in rows[:2]))
# journal future-knowledge
for bad in ["before she knew my name", "Then he ate", "Alba said the invitation keeps",
            "opened the door before I knocked"]:
    check(f"journal defect absent: {bad[:28]}", bad not in sq)
check("title withheld until complete", "title_accept" in sq and "title_complete" in sq)
check("objectives one-stage reveal", "one stage at a time" in sq)
# codex future-knowledge phrases gone
for bad in ["Prices are plain", "follow their orders carefully", "villages remember supper",
            "Banner-menders, water-carriers"]:
    check(f"codex defect absent: {bad[:28]}", bad not in lore)
# late ageing: play window, not completion window
check("play_window ch1 lore+quest", "play_window: ch1" in lore and "play_window: ch1" in sq)
check("no Ch.1-2 bark window", "Ch.1-2 window" not in sq and "Ch.1–2 ordinary" not in sq)
check("late completion blocked pending aged pass", "blocked pending" in sq)
# D-X1 upheld
check("D-X1 upheld both files", "D-X1 upheld" in lore and "D-X1 upheld" in sq)
# lengths: dialogue/bark table strings <=100 (cols with char counts)
over = []
for l in sq.splitlines():
    m = re.match(r"\| `[^`]+` \|[^|]*\| ([^|]+) \| (\d+) \| (\d+) \|", l)
    if m and int(m.group(2)) != len(m.group(1).strip()):
        over.append((l[:60], m.group(2), len(m.group(1).strip())))
check(f"char counts exact (mismatches={len(over)})", not over)
for o in over: print("  mismatch", o)
print("RESULT", "FAIL "+str(fails) if fails else "PASS all")
sys.exit(1 if fails else 0)
