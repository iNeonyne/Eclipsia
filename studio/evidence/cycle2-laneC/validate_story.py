#!/usr/bin/env python3
"""Cycle2 Lane C offline story validator (maker self-check, not QC).

Cross-checks dialogue data (index files), trigger contract, flag
writer/reader matrix, choice declarations, staging requires,
corruption retry rules, spine order, forbidden Ch1 terms, A-114 /
appearance locks in branch text. Exit 1 on any failure.
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
DATA = ROOT / "game/data"
fails, notes = [], []

def load(p): return json.loads((DATA / p).read_text())
index = load("dialogue_index.json")
seqs, speakers_by_seq, choice_keys = {}, {}, {}
for fname in index["files"]:
    doc = load(fname)
    if fname == "dialogue_ch1_branches.json" and (
            {"quest_id", "barks", "objectives"} & set(doc)):
        fails.append("branches file not sequences-only (_side overwrite trap)")
    for seq in doc["sequences"]:
        if seq["id"] in seqs: fails.append(f"duplicate sequence {seq['id']}")
        seqs[seq["id"]] = seq
        sp, keys = set(), set()
        for line in seq["lines"]:
            if line.get("speaker") not in (None, "stage"): sp.add(line["speaker"])
            for opt in line.get("options", []):
                if opt.get("speaker") != "stage": sp.add(opt["speaker"])
                keys |= {k for k in opt.get("sets", {}) if k.startswith("flag_")}
                for k, v in opt.get("sets", {}).items():
                    if k.startswith("flag_") and not isinstance(v, bool):
                        fails.append(f"non-bool flag set {k} in {opt['id']}")
        speakers_by_seq[seq["id"]], choice_keys[seq["id"]] = sp, keys

rules = {r["sequence_id"]: r for r in load("dialogue/triggers_ch1.json")["sequences"]}
if set(seqs) != set(rules):
    fails.append(f"sequence/rule mismatch: only-data={set(seqs)-set(rules)} only-rules={set(rules)-set(seqs)}")

LEDGER = {"elyra", "nia", "maren", "alba", "repairer", "trader", "stage"}
forbidden = load("dialogue/voice_knowledge_ch1.json")["forbidden_in_ch1_player_text"]
writers, readers, waived = {}, {}, set()
for sid, rule in rules.items():
    seq = seqs.get(sid, {})
    if rule.get("source_trigger") != seq.get("trigger"):
        fails.append(f"source_trigger mismatch {sid}")
    if bool(rule.get("conditional")) != bool(seq.get("conditional")) \
            and sid not in ("sq_second_bowl_progress", "sq_second_bowl_abandon_reaccept"):
        fails.append(f"conditional mismatch {sid}")
    if seq.get("conditional") and not seq.get("start_lines"):
        fails.append(f"conditional without start_lines {sid}")
    for sp in speakers_by_seq.get(sid, set()):
        if sp not in LEDGER: fails.append(f"speaker outside ledger {sp} in {sid}")
        if sp not in rule.get("actors_present", []):
            fails.append(f"speaker not staged {sp} in {sid}")
    declared = set(rule.get("choice_sets", []))
    if declared != choice_keys.get(sid, set()):
        fails.append(f"choice_sets drift {sid}: declared={declared} authored={choice_keys.get(sid)}")
    for f in rule.get("sets_on_finish", []) + rule.get("choice_sets", []) \
            + rule.get("resolution_sets", []):
        writers.setdefault(f, []).append(sid)
    for f in rule.get("requires_flags", []) + rule.get("forbids_flags", []):
        readers.setdefault(f, []).append(sid)
    for f, who in rule.get("flag_readers", {}).items():
        if not who.strip(): fails.append(f"unnamed flag reader {f} in {sid}")
        readers.setdefault(f, []).append(sid)
    waived |= set(rule.get("flag_reader_waivers", {}))
    obj = rule.get("objective")
    if obj and (obj["type"] not in {"reach","talk","collect","deliver","defeat",
            "protect","defend-point","survive","cleanse"}
            or not obj.get("failure") or not obj.get("retry")):
        fails.append(f"objective contract invalid {sid}")
    for line in seq.get("lines", []):
        texts = [line.get("text", "")] + [o.get("text", "") for o in line.get("options", [])]
        for t in texts:
            for term in forbidden:
                if term in t.lower(): fails.append(f"forbidden '{term}' in {line['id']}")
        if line.get("type") == "choice" and len(line["options"]) >= 2 \
                and not line.get("choice_waiver"):
            sigs = {(o.get("next"), json.dumps(o.get("sets", {}), sort_keys=True))
                    for o in line["options"]}
            if len(sigs) < 2: fails.append(f"fake choice {line['id']}")

for f in readers:
    if f not in writers: fails.append(f"flag read-never-set {f}")
for f in writers:
    if f not in readers and f not in waived: fails.append(f"flag set-never-read {f}")

# Spine order crater->sanctuary/Dawnbrand->gate->Remnant->meal->close
spine = [("ch1_wake", []), ("ch1_first_fight", ["flag_ch1_wake_done"]),
         ("ch1_found", ["flag_ch1_first_fight_done"]),
         ("ch1_sanctuary", ["flag_ch1_found_done"]),
         ("ch1_naming", ["flag_dawnbrand_resonance_done"]),
         ("ch1_resonance_gate", ["flag_elyra_named"]),
         ("ch1_boss_intro", ["flag_elyra_named"]),
         ("ch1_boss_outro", ["flag_elyra_named"]),
         ("ch1_briarford", ["flag_remnant_boss_outro_done"]),
         ("ch1_close", ["flag_first_meal_done"])]
for sid, req in spine:
    if not set(req) <= set(rules[sid].get("requires_flags", [])):
        fails.append(f"spine requires missing {sid}: {req}")
notes.append("boss gate hard-require pending world trigger (declared in rule, anti-soft-lock)")

# Shrine/graves staging conflict: companion speakers => require found.
for sid in ("ch1_banner_shrine", "ch1_graves"):
    if "flag_ch1_found_done" not in rules[sid]["requires_flags"]:
        fails.append(f"{sid} speakers not staged pre-found (requires found missing)")

# Corruption retry-lock: only cleansed forbids, repeat until resolved,
# mark/cleanse clear each other, resolution writer declared.
corr = rules["ch1_corruption_pocket"]
if corr["forbids_flags"] != ["flag_corruption_pocket_cleansed"]:
    fails.append("corruption forbids must be cleansed only (retry-lock)")
if corr.get("repeat") != "repeat_until_resolved":
    fails.append("corruption repeat must be repeat_until_resolved")
if corr.get("resolution_sets") != ["flag_corruption_pocket_cleansed"]:
    fails.append("corruption resolution writer undeclared")

# Exclusive choice pairs clear siblings in authored sets.
pairs = [("flag_gate_opened_by_resonance", "flag_gate_opened_by_crank"),
         ("flag_banner_raised", "flag_banner_left_resting"),
         ("flag_graves_tended", "flag_graves_witnessed"),
         ("flag_corruption_pocket_engaged", "flag_corruption_pocket_marked")]
all_opts = [o for s in seqs.values() for l in s["lines"] for o in l.get("options", [])]
for a, b in pairs:
    for x, y in ((a, b), (b, a)):
        if not any(o.get("sets", {}).get(x) is True
                   and o.get("sets", {}).get(y) is False for o in all_opts):
            fails.append(f"exclusive pair not cleared: {x} must clear {y}")

# Appearance/A-114 locks in branch text: purple scarf, no spine
# cores / floating crystals / dual blades in Ch1 branch lines.
branch_text = " ".join(
    (l.get("text", "") + " " + " ".join(o.get("text", "") for o in l.get("options", [])))
    for sid in ("ch1_resonance_gate", "ch1_banner_shrine", "ch1_graves",
                "ch1_corruption_pocket", "ch1_branch_readers")
    for l in seqs[sid]["lines"]).lower()
if "purple scarf" not in branch_text: fails.append("purple scarf lock missing in branch text")
for bad in ("spine core", "floating crystal", "dual blade", "aevon"):
    if bad in branch_text: fails.append(f"lock violation in branch text: {bad}")

print(f"sequences={len(seqs)} rules={len(rules)} writers={len(writers)} readers={len(readers)}")
for n in notes: print("NOTE:", n)
if fails:
    print("FAIL"); [print(" -", f) for f in fails]; sys.exit(1)
print("PASS (structural maker self-check only; independent QC NOT RUN)")
