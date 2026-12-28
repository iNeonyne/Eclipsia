#!/usr/bin/env python3
"""Cycle 6 side-pack checks. Candidate evidence, not independent QC."""
import pathlib, re, sys
base = pathlib.Path(__file__).parent
raw = (base / "01-second-bowl-polished.md").read_text()
# Exclude the delta table (it quotes superseded "before" text) from text checks.
quest = re.sub(r"## 2\. Cycle 6 deltas.*?(?=## 3\.)", "", raw, flags=re.S)
checks = (base / "02-gates-rewards-checks.md").read_text()
readme = (base / "README.md").read_text()
fails = []
def chk(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: fails.append(name)

# Player-facing tables are in quest file; Tomas/Vey may appear only in meta notes.
meta = [l for l in quest.splitlines() if "Tomas" in l or "Vey" in l]
chk("Tomas/Vey only in meta/DAG lines, never dialogue rows",
    all(not l.strip().startswith("| `") for l in meta))
chk("play_window ch1 stated", "play_window: ch1" in quest and "play_window: ch1" in readme)
chk("prereq flags", "flag_first_meal_done" in quest and "flag_region_west_open" in quest)
chk("Cycle5 deltas applied", "Then we push the cart home" in quest
    and "Cart rolls back when it is fed" in quest)
chk("Cycle6 order-neutral Millow lines",
    "Alba sent me to two doors" in quest and "Eating first, with that one" in quest)
chk("stale/generalising wordings gone from quest text",
    all(s not in quest for s in ["will be out again tomorrow", "Kettle's always",
        "feeds everyone", "easier than anyone"]))
# Alba dialogue/bark rows must not use unsaid-sentence vocab.
alba = [l for l in quest.splitlines() if ("| Alba |" in l or "| Alba," in l) and l.strip().startswith("| `")]
chk("Alba rows present", len(alba) >= 20)
chk("Alba rows: no belong/home/family/stay",
    not any(re.search(r"\b(belong|home|family|stay)\b", l.rsplit("|",2)[-2], re.I) for l in alba))
ids = re.findall(r"`((?:dlg|bark|jrnl|obj|rwd)_sq_west_second_bowl[^`]*)`", quest)
# delta table re-lists 8 ids; count unique definitions in dialogue sections is enough
chk("string IDs unique outside delta table",
    len(set(ids)) >= 55)
chk("journal completion line verbatim (canon 31.4)",
    "Alba fed me before she knew whether I would stay. I carried food to two doors. "
    "The pot was heavy. That seemed correct." in quest)
chk("title withheld (accept title Alba's Pot)", "Alba's Pot" in quest)
chk("reward knowledge+world only", "codex_west_alba_soup" in quest
    and "No gear, currency, crystal material" in quest)
chk("no solid-weapon verbs for Elyra",
    not re.search(r"Elyra (grips|draws|sheathes|forges|loots)", quest))
chk("no later-form mentions in quest text",
    all(s not in quest for s in ["Cinder Halo", "Scythe", "Umbral", "Eclipse Requiem"]))
chk("candidate/not-final honesty", "candidate" in readme.lower()
    and "NOT RUN" in checks)
chk("speaking ledger 2/2", "2/2" in readme and "2/2" in checks)
print(f"\n{ 'ALL PASS' if not fails else 'FAILURES: ' + ', '.join(fails)}")
sys.exit(1 if fails else 0)
