#!/usr/bin/env python3
"""Cycle2 Lane C: integrate cycle1 candidate dialogue into game data.

Transforms studio/evidence/resume-cycle1-laneC candidate (31 lines,
text unchanged) into game/data/dialogue_ch1_branches.json with
runner-safety fixes, adds trigger rules, updates dialogue index.
Idempotent: re-running replaces the 5 branch rules / index entry.
No canon text change; candidate status + user verdict owed kept.
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
CAND = ROOT / "studio/evidence/resume-cycle1-laneC/dialogue_ch1_branches.candidate.json"
OUT = ROOT / "game/data/dialogue_ch1_branches.json"
TRIG = ROOT / "game/data/dialogue/triggers_ch1.json"
INDEX = ROOT / "game/data/dialogue_index.json"

doc = json.loads(CAND.read_text())
doc["status"] = ("CANDIDATE cycle2 Lane C integrated data (runner-wired; "
                 "not canon-final, user story verdict owed, independent QC owed)")
doc["source"] = ("resume-cycle1 Lane C candidate, text unchanged; cycle2 fixes: "
                 "conditional bundle declared, exclusive choice sets clear siblings, "
                 "corruption mark/cleanse clear each other (retry-safe). "
                 "Sequences-only on purpose: quest_id/barks/objectives keys here "
                 "would overwrite DialogueBox._side (Second Bowl extras).")

# Exclusive choice sets: choosing one side clears the sibling flag, so a
# corrupt/replayed state can never carry both sides of a choice.
SIBLING = {
    "flag_gate_opened_by_resonance": "flag_gate_opened_by_crank",
    "flag_gate_opened_by_crank": "flag_gate_opened_by_resonance",
    "flag_banner_raised": "flag_banner_left_resting",
    "flag_banner_left_resting": "flag_banner_raised",
    "flag_graves_tended": "flag_graves_witnessed",
    "flag_graves_witnessed": "flag_graves_tended",
    "flag_corruption_pocket_engaged": "flag_corruption_pocket_marked",
    "flag_corruption_pocket_marked": "flag_corruption_pocket_engaged",
}
for seq in doc["sequences"]:
    if seq["id"] == "ch1_branch_readers":
        seq["conditional"] = True  # start_line only, enforced data-driven
    for line in seq["lines"]:
        for opt in line.get("options", []):
            sets = dict(opt.get("sets", {}))
            for flag in list(sets):
                if flag in SIBLING:
                    sets[SIBLING[flag]] = False
            opt["sets"] = sets

OUT.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")

RULES = [
    {
        "sequence_id": "ch1_resonance_gate", "kind": "main",
        "source_trigger": "resonance_gate_interact",
        "event": "resonance_gate_interact", "location": "resonance_gate_causeway",
        "actors_present": ["elyra", "nia", "maren"],
        "requires_flags": ["flag_elyra_named"],
        "forbids_flags": ["flag_resonance_gate_open"],
        "sets_on_finish": [],
        "choice_sets": ["flag_resonance_gate_open",
                        "flag_gate_opened_by_resonance",
                        "flag_gate_opened_by_crank"],
        "choice_required_flags_any": ["flag_resonance_gate_open"],
        "flag_readers": {
            "flag_resonance_gate_open": "SecondBowlQuest.boss_entry_variant + this rule forbids (once)",
            "flag_gate_opened_by_resonance": "boss_entry_variant=alerted + branch_reader_lines ch1_reader_gate_resonance",
            "flag_gate_opened_by_crank": "boss_entry_variant=quiet + branch_reader_lines ch1_reader_gate_crank",
        },
        "objective": {"id": "obj_ch1_resonance_gate", "type": "reach",
                      "text": "Open the resonance gate.",
                      "failure": "none_no_timer", "retry": "retry_in_place"},
        "repeat": "once", "play_window": "ch1", "retire_at": "chapter1_close",
        "skip": "retry_until_choice_lands",
        "quest_guard": "SecondBowlQuest.can_start_main_sequence authoritative (kind=main branch file)",
        "pending_world_wiring": "gate interact trigger + boss alerted/quiet staging owed by world/integrator lane; boss_intro does NOT hard-require flag_resonance_gate_open until that trigger exists (else current build soft-locks)",
    },
    {
        "sequence_id": "ch1_banner_shrine", "kind": "branch",
        "source_trigger": "banner_shrine_examine",
        "event": "banner_shrine_examine", "location": "banner_road_shrine",
        "actors_present": ["elyra", "nia", "maren"],
        # requires found: Nia/Maren speak, so solo pre-found staging
        # would teleport companions Elyra has not met (cycle2 fix).
        "requires_flags": ["flag_ch1_found_done"],
        "forbids_flags": ["flag_banner_raised", "flag_banner_left_resting"],
        "sets_on_finish": [],
        "choice_sets": ["flag_banner_raised", "flag_banner_left_resting"],
        "choice_required_flags_any": ["flag_banner_raised", "flag_banner_left_resting"],
        "flag_readers": {
            "flag_banner_raised": "branch_reader_lines ch1_reader_banner_raised + world banner state swap (pending)",
            "flag_banner_left_resting": "branch_reader_lines ch1_reader_banner_left + world banner state swap (pending)",
        },
        "objective": {"id": "obj_ch1_banner_shrine", "type": "reach",
                      "text": "Look at the fallen banner.",
                      "failure": "none_no_timer", "retry": "retry_in_place"},
        "repeat": "once", "play_window": "ch1", "retire_at": "chapter1_close",
        "skip": "retry_until_choice_lands",
        "quest_guard": "SecondBowlQuest.can_start_main_sequence authoritative (kind=branch)",
    },
    {
        "sequence_id": "ch1_graves", "kind": "branch",
        "source_trigger": "graves_examine",
        "event": "graves_examine", "location": "west_graves",
        "actors_present": ["elyra", "nia", "maren"],
        "requires_flags": ["flag_ch1_found_done"],
        "forbids_flags": ["flag_graves_tended", "flag_graves_witnessed"],
        "sets_on_finish": [],
        "choice_sets": ["flag_graves_tended", "flag_graves_witnessed"],
        "choice_required_flags_any": ["flag_graves_tended", "flag_graves_witnessed"],
        "flag_readers": {
            "flag_graves_tended": "branch_reader_lines ch1_reader_graves_tended (Alba, public-tier) + world markers swap (pending)",
            "flag_graves_witnessed": "branch_reader_lines ch1_reader_graves_witnessed (Alba, public-tier)",
        },
        "objective": {"id": "obj_ch1_graves", "type": "reach",
                      "text": "Stop at the old markers.",
                      "failure": "none_no_timer", "retry": "retry_in_place"},
        "repeat": "once", "play_window": "ch1", "retire_at": "chapter1_close",
        "skip": "retry_until_choice_lands",
        "quest_guard": "SecondBowlQuest.can_start_main_sequence authoritative (kind=branch)",
    },
    {
        "sequence_id": "ch1_corruption_pocket", "kind": "branch",
        "source_trigger": "corruption_pocket_interact",
        "event": "corruption_pocket_interact", "location": "west_corruption_pocket",
        "actors_present": ["elyra", "nia"],
        "requires_flags": ["flag_dawnbrand_resonance_done"],
        # Only cleansed forbids: engaged/marked must never retry-lock.
        "forbids_flags": ["flag_corruption_pocket_cleansed"],
        "sets_on_finish": [],
        "choice_sets": ["flag_corruption_pocket_engaged",
                        "flag_corruption_pocket_marked"],
        "resolution_sets": ["flag_corruption_pocket_cleansed"],
        "flag_readers": {
            "flag_corruption_pocket_engaged": "corruption_pocket_state + resolve_corruption_pocket (combat outcome)",
            "flag_corruption_pocket_marked": "corruption_pocket_state (marker; return later, no timer)",
            "flag_corruption_pocket_cleansed": "this rule forbids + corruption_pocket_state",
        },
        "objective": {"id": "obj_ch1_corruption_pocket", "type": "cleanse",
                      "text": "Cleanse the corruption pocket.",
                      "failure": "pocket_remains_no_timer_no_penalty",
                      "retry": "retry_in_place_or_mark_and_return"},
        "repeat": "repeat_until_resolved", "play_window": "ch1",
        "retire_at": "chapter1_close",
        "skip": "skip_before_choice_no_state_change; skip_after_choice_keeps_engaged_or_marked",
        "quest_guard": "SecondBowlQuest.can_start_main_sequence + resolve_corruption_pocket authoritative; single authored Ch1 pocket (per-pocket ids owed before adding more)",
    },
    {
        "sequence_id": "ch1_branch_readers", "kind": "conditional",
        "source_trigger": "integrator_selects_single_line_only",
        "event": "branch_reader_line", "location": "briarford_or_road_by_context",
        "actors_present": ["elyra", "nia", "maren", "alba"],
        "requires_flags": [], "forbids_flags": [], "sets_on_finish": [],
        "repeat": "repeat_conditional_line", "play_window": "ch1",
        "retire_at": "chapter1_close", "skip": "single_line_only",
        "conditional": True, "play_mode": "start_line_only",
        "quest_guard": "SecondBowlQuest.branch_reader_lines(state, context) authoritative; never play bundle whole",
    },
]

trig = json.loads(TRIG.read_text())
new_ids = {r["sequence_id"] for r in RULES}
trig["sequences"] = [r for r in trig["sequences"]
                     if r["sequence_id"] not in new_ids] + RULES
# Boss intro reads gate method for staging variant; hard gate
# enforcement pending world trigger (see gate rule note).
for rule in trig["sequences"]:
    if rule["sequence_id"] == "ch1_boss_intro":
        rule["flag_readers"] = {
            "flag_resonance_gate_open": "boss_entry_variant gate_open (staging)",
            "flag_gate_opened_by_resonance": "boss_entry_variant=alerted (staging, pending world wiring)",
            "flag_gate_opened_by_crank": "boss_entry_variant=quiet (staging, pending world wiring)",
        }
        rule["pending_gate_enforcement"] = (
            "add flag_resonance_gate_open to requires_flags only after "
            "world lane wires resonance_gate_interact before the arena")
TRIG.write_text(json.dumps(trig, indent=1, ensure_ascii=False) + "\n")

index = json.loads(INDEX.read_text())
if "dialogue_ch1_branches.json" not in index["files"]:
    index["files"].append("dialogue_ch1_branches.json")
index["counts"]["branch_sequences"] = 5
index["counts"]["branch_entries"] = 31
index["counts"]["branch_spoken_lines"] = 35
index["counts"]["branch_counting_rule"] = (
    "31 entries = 27 spoken lines + 4 choice nodes; "
    "spoken incl. 8 choice options = 35")
index["status"] = ("candidate (Cycle 6 writer + cycle2 Lane C branches "
                   "runner-wired; independent QC + user story verdict owed)")
INDEX.write_text(json.dumps(index, indent=1, ensure_ascii=False) + "\n")
print("wrote", OUT.name, "rules", len(trig["sequences"]), "index files", index["files"])
