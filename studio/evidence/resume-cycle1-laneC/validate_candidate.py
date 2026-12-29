#!/usr/bin/env python3
"""Structural self-check for Lane C candidate (maker check, NOT independent QC).
Mirrors DialogueBox.validate_data rules: speaker ledger, unique ids (incl.
existing main+side files), choice targets, reachability, forbidden terms.
Plus: declared flags have readers; choices are not fake (distinct next+sets).
"""
import json, pathlib, sys
HERE = pathlib.Path(__file__).parent
ROOT = HERE.parents[2]  # studio/evidence/<lane> -> repo root
LEDGER = {"elyra", "nia", "maren", "alba", "repairer", "trader", "stage"}
OBJECTIVE_TYPES = {"reach", "talk", "collect", "deliver", "defeat",
                   "protect", "defend-point", "survive", "cleanse"}
fails = []

def load(p):
    try:
        return json.loads(pathlib.Path(p).read_text())
    except Exception as e:
        fails.append(f"unparseable {p}: {e}")
        return {}

dlg = load(HERE / "dialogue_ch1_branches.candidate.json")
wire = load(HERE / "chapter1_story_wiring.candidate.json")
for key in ("quest_id", "barks", "objectives"):
    if key in dlg:
        fails.append(f"dialogue file has '{key}': would overwrite DialogueBox._side")

existing_ids, existing_seqs = set(), set()
for rel in ("game/data/dialogue_ch1_main.json",
            "game/data/dialogue_sq_west_second_bowl.json"):
    doc = load(ROOT / rel)
    for s in doc.get("sequences", []):
        existing_seqs.add(s["id"])
        for l in s.get("lines", []):
            existing_ids.add(l["id"])

forbidden = load(ROOT / "game/data/dialogue/voice_knowledge_ch1.json") \
    .get("forbidden_in_ch1_player_text", [])

seen, seq_ids = set(), set()
for s in dlg.get("sequences", []):
    if s["id"] in existing_seqs or s["id"] in seq_ids:
        fails.append(f"duplicate sequence id {s['id']}")
    seq_ids.add(s["id"])
    ids = {l["id"] for l in s["lines"]}
    for l in s["lines"]:
        if l["id"] in existing_ids or l["id"] in seen:
            fails.append(f"duplicate line id {l['id']}")
        seen.add(l["id"])
        texts = []
        if l.get("type") == "choice":
            opts = l.get("options", [])
            if len(opts) < 2:
                fails.append(f"choice {l['id']} has <2 options (fake-choice risk)")
            sigs = {(o.get("next"), json.dumps(o.get("sets", {}), sort_keys=True))
                    for o in opts}
            if len(sigs) != len(opts):
                fails.append(f"FAKE CHOICE {l['id']}: options share next+sets")
            for o in opts:
                if o.get("speaker") not in LEDGER:
                    fails.append(f"speaker outside ledger: {o['id']}")
                if o.get("next") not in ids and o.get("next") != "__end__":
                    fails.append(f"choice target missing: {o['id']}")
                if not o.get("sets"):
                    fails.append(f"choice option sets nothing: {o['id']}")
                texts.append(o.get("text", ""))
        else:
            if l.get("speaker") not in LEDGER:
                fails.append(f"speaker outside ledger: {l['id']}")
            if not l.get("text", "").strip():
                fails.append(f"empty text {l['id']}")
            nxt = l.get("next", "")
            if nxt and nxt != "__end__" and nxt not in ids:
                fails.append(f"next target missing: {l['id']}")
            texts.append(l.get("text", ""))
        for t in texts:
            for term in forbidden:
                if term.lower() in t.lower():
                    fails.append(f"forbidden term '{term}' in {l['id']}")
    # reachability from entries (start_lines or first line), fallthrough = next line
    by_id = {l["id"]: i for i, l in enumerate(s["lines"])}
    entries = s.get("start_lines") or [s["lines"][0]["id"]]
    reached, stack = set(), list(entries)
    while stack:
        lid = stack.pop()
        if lid in reached or lid not in by_id:
            continue
        reached.add(lid)
        l = s["lines"][by_id[lid]]
        if l.get("type") == "choice":
            stack += [o["next"] for o in l["options"]]
        elif l.get("next"):
            stack.append(l["next"])
        elif by_id[lid] + 1 < len(s["lines"]):
            stack.append(s["lines"][by_id[lid] + 1]["id"])
    for lid in ids - reached:
        fails.append(f"unreachable line {lid} in {s['id']}")

declared = set(wire.get("flags_declared", []))
blob = json.dumps(wire)
for f in declared:
    if blob.count(f) < 2:
        fails.append(f"flag {f} declared but never read/wired")
for section in ("spine", "branches"):
    for item in wire.get(section, []):
        obj = item.get("objective")
        if obj:
            if obj.get("type") not in OBJECTIVE_TYPES:
                fails.append(f"objective type outside closed list: {obj['id']}")
            if not obj.get("failure") or not obj.get("retry"):
                fails.append(f"objective missing failure/retry: {obj['id']}")
for beat in wire.get("spine", []):
    if beat["type"] == "main" and len(beat.get("ways_to_complete", [])) < 1:
        fails.append(f"main beat no completion way: {beat['beat']}")

print(f"sequences={len(seq_ids)} lines={len(seen)} "
      f"existing_seqs_checked={len(existing_seqs)} forbidden_terms={len(forbidden)}")
if fails:
    print("FAIL"); [print(" -", f) for f in fails]; sys.exit(1)
print("PASS (structural maker self-check only; independent QC NOT RUN)")
