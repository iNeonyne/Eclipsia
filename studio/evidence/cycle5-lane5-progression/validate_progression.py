#!/usr/bin/env python3
"""Candidate validator: meaningful progression only (Cycle5 Lane5).

Pure stdlib, no game-code imports. Enforces: no filler/stat-percent
nodes, Chapter 1 = one blade + authored milestones only, every reward
felt immediately, later weapons data-driven and parked, abilities are
modular data, economy currencies have sources/sinks or a named reason.
"""
import json
import sys
from pathlib import Path

ALLOWED_REWARD_KINDS = {"new_weapon", "new_move", "new_choice", "new_traversal"}
BANNED_TOKENS = ("stat_percent", "percent_stat", "damage_percent",
                 "filler", "skill_slot", "mastery_bonus")
ABILITY_REQUIRED = ("purpose", "structure", "effects", "balancing",
                    "visuals", "testing", "iteration")
WEAPON_REQUIRED = ("purpose", "tradeoffs", "ability_ids", "visuals",
                   "iteration", "chapter_min", "status")


def _scan_banned(obj, path, errors):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if any(t in str(k) for t in BANNED_TOKENS):
                errors.append(f"banned_filler_key:{path}.{k}")
            _scan_banned(v, f"{path}.{k}", errors)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            _scan_banned(v, f"{path}[{i}]", errors)
    elif isinstance(obj, str):
        if any(t == obj for t in BANNED_TOKENS):
            errors.append(f"banned_filler_value:{path}={obj}")


def _unique(rows, label, errors):
    ids = [r.get("id", "") for r in rows]
    if "" in ids:
        errors.append(f"{label}_missing_id")
    if len(ids) != len(set(ids)):
        errors.append(f"{label}_duplicate_ids")
    return {r["id"]: r for r in rows if r.get("id")}


def validate(data):
    errors = []
    if data.get("status") != "candidate_not_integrated":
        errors.append("status_must_stay_candidate_until_integrated")
    weapons = _unique(data.get("weapons", []), "weapon", errors)
    abilities = _unique(data.get("abilities", []), "ability", errors)
    nodes = _unique(data.get("progression_nodes", []), "node", errors)
    if not weapons or not abilities or not nodes:
        errors.append("empty_weapons_abilities_or_nodes")

    for wid, w in weapons.items():
        for field in WEAPON_REQUIRED:
            if field not in w:
                errors.append(f"weapon_missing_{field}:{wid}")
        if int(w.get("chapter_min", 0)) < 1:
            errors.append(f"weapon_chapter_min_invalid:{wid}")
        if w.get("visuals", {}).get("idle_crystals") != 0:
            errors.append(f"weapon_idle_crystals_must_be_0:{wid}")
        for aid in w.get("ability_ids", []):
            if aid not in abilities:
                errors.append(f"weapon_unknown_ability:{wid}/{aid}")
            elif abilities[aid].get("weapon_id") != wid:
                errors.append(f"ability_weapon_mismatch:{wid}/{aid}")
        if w.get("status") == "parked_later" and int(w.get("chapter_min", 1)) < 2:
            errors.append(f"parked_weapon_must_be_later_chapter:{wid}")
        if w.get("status") not in ("active", "parked_later"):
            errors.append(f"weapon_status_not_closed:{wid}")

    # Chapter 1: exactly one active weapon, and it is the crystal blade.
    active_ch1 = [w for w in weapons.values()
                  if w.get("status") == "active"
                  and int(w.get("chapter_min", 99)) <= 1]
    if len(active_ch1) != 1:
        errors.append(f"chapter1_active_weapons_must_be_1:got_{len(active_ch1)}")
    elif active_ch1[0]["id"] != "crystal_blade":
        errors.append("chapter1_weapon_must_be_crystal_blade_a114")
    slice_cfg = data.get("chapter1_slice", {})
    if slice_cfg.get("skill_tree") != "none":
        errors.append("chapter1_skill_tree_must_be_none")
    if slice_cfg.get("grind_currency") is not None:
        errors.append("chapter1_grind_currency_must_be_none")

    for aid, a in abilities.items():
        for field in ABILITY_REQUIRED:
            if field not in a:
                errors.append(f"ability_missing_{field}:{aid}")
        if a.get("weapon_id") not in weapons:
            errors.append(f"ability_unknown_weapon:{aid}")
        if not a.get("effects"):
            errors.append(f"ability_no_effects:{aid}")
        structure = a.get("structure", {})
        if not structure.get("input") or not structure.get("slot"):
            errors.append(f"ability_structure_incomplete:{aid}")
        if float(structure.get("cooldown_seconds", -1)) < 0:
            errors.append(f"ability_cooldown_invalid:{aid}")
        if not a.get("testing", {}).get("test_ids"):
            errors.append(f"ability_no_tests:{aid}")
        if not a.get("testing", {}).get("feel_check"):
            errors.append(f"ability_no_feel_check:{aid}")
        if a.get("status") == "parked_later" and int(a.get("chapter_min", 1)) < 2:
            errors.append(f"parked_ability_must_be_later_chapter:{aid}")
        _scan_banned(a.get("effects", []), f"ability.{aid}.effects", errors)

    ch1_nodes = [n for n in nodes.values() if int(n.get("chapter", 0)) == 1]
    if len(ch1_nodes) > int(slice_cfg.get("max_progression_nodes", 3)):
        errors.append("chapter1_too_many_progression_nodes")
    if sum(1 for n in ch1_nodes if n.get("reward_kind") == "new_weapon") != 1:
        errors.append("chapter1_must_grant_exactly_one_weapon")

    for nid, n in nodes.items():
        if n.get("reward_kind") not in ALLOWED_REWARD_KINDS:
            errors.append(f"node_reward_kind_not_meaningful:{nid}")
        if n.get("felt_immediately") is not True:
            errors.append(f"node_not_felt_immediately:{nid}")
        if len(str(n.get("effect_summary", ""))) < 20:
            errors.append(f"node_effect_summary_too_thin:{nid}")
        grants = n.get("grants")
        if n.get("reward_kind") == "new_weapon" and grants not in weapons:
            errors.append(f"node_grants_unknown_weapon:{nid}")
        if n.get("reward_kind") == "new_move" and grants not in abilities:
            errors.append(f"node_grants_unknown_ability:{nid}")
        if n.get("reward_kind") == "new_choice":
            options = n.get("options", [])
            if len(options) < 2 or len(set(options)) != len(options):
                errors.append(f"choice_needs_2_distinct_options:{nid}")
            if n.get("mutually_exclusive") is not True:
                errors.append(f"choice_must_be_mutually_exclusive:{nid}")
            for opt in options:
                if opt not in weapons and opt not in abilities:
                    errors.append(f"choice_unknown_option:{nid}/{opt}")
        unlock = n.get("unlock", {})
        if int(n.get("chapter", 0)) == 1:
            if unlock.get("type") != "authored_milestone":
                errors.append(f"chapter1_node_not_authored_milestone:{nid}")
            if n.get("cost", {}).get("type") != "none":
                errors.append(f"chapter1_node_must_have_no_currency_cost:{nid}")
        for pre in unlock.get("prerequisites", []):
            if pre not in nodes:
                errors.append(f"node_unknown_prerequisite:{nid}/{pre}")
        _scan_banned(n, f"node.{nid}", errors)

    # Prerequisite graph must be acyclic.
    visiting, done = set(), set()

    def visit(nid):
        if nid in done:
            return True
        if nid in visiting:
            return False
        visiting.add(nid)
        ok = all(visit(p) for p in
                 nodes[nid].get("unlock", {}).get("prerequisites", [])
                 if p in nodes)
        visiting.discard(nid)
        done.add(nid)
        return ok

    if not all(visit(nid) for nid in list(nodes)):
        errors.append("node_prerequisite_cycle")

    for row in data.get("economy", []):
        cur = row.get("currency", "?")
        if not row.get("sources"):
            errors.append(f"economy_no_source:{cur}")
        if not row.get("sinks") and not row.get("no_sink_reason"):
            errors.append(f"economy_no_sink_or_reason:{cur}")
        if row.get("farmable") and row.get("gates_progression"):
            errors.append(f"economy_farmable_currency_gates_progression:{cur}")
    if not data.get("economy"):
        errors.append("economy_table_missing")
    return errors


def main(argv):
    path = Path(argv[1]) if len(argv) > 1 else Path(__file__).with_name(
        "progression_data.json")
    errors = validate(json.loads(path.read_text(encoding="utf-8")))
    if errors:
        print("FAIL", len(errors))
        for e in errors:
            print(" -", e)
        return 1
    print("PASS progression_data.json: meaningful rewards only, "
          "Chapter 1 one blade, no filler nodes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
