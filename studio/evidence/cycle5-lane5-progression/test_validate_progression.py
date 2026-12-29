#!/usr/bin/env python3
"""Tests for validate_progression. Run: python3 -m unittest -v"""
import copy
import json
import unittest
from pathlib import Path

from validate_progression import validate

DATA = json.loads((Path(__file__).with_name("progression_data.json"))
                  .read_text(encoding="utf-8"))


def mutated(fn):
    data = copy.deepcopy(DATA)
    fn(data)
    return validate(data)


class ProgressionValidatorTest(unittest.TestCase):
    def test_shipped_candidate_data_passes(self):
        self.assertEqual(validate(copy.deepcopy(DATA)), [])

    def test_chapter1_has_exactly_one_active_weapon(self):
        active = [w["id"] for w in DATA["weapons"]
                  if w["status"] == "active" and w["chapter_min"] <= 1]
        self.assertEqual(active, ["crystal_blade"])

    def test_chapter1_nodes_are_blade_then_new_move(self):
        kinds = [n["reward_kind"] for n in DATA["progression_nodes"]
                 if n["chapter"] == 1]
        self.assertEqual(kinds, ["new_weapon", "new_move"])

    def test_second_active_chapter1_weapon_rejected(self):
        errors = mutated(lambda d: d["weapons"][1].update(
            status="active", chapter_min=1))
        self.assertTrue(any("chapter1_active_weapons" in e for e in errors))

    def test_parked_weapon_in_chapter1_rejected(self):
        errors = mutated(lambda d: d["weapons"][1].update(chapter_min=1))
        self.assertTrue(any("parked_weapon" in e for e in errors))

    def test_stat_percent_filler_node_rejected(self):
        def add(d):
            d["progression_nodes"].append({
                "id": "plus_two_percent", "chapter": 1,
                "reward_kind": "stat_percent", "grants": "crystal_blade",
                "felt_immediately": True,
                "effect_summary": "Damage up a little bit forever.",
                "unlock": {"type": "authored_milestone",
                           "milestone_id": "x", "prerequisites": []},
                "cost": {"type": "none", "amount": 0}})
        errors = mutated(add)
        self.assertTrue(any("not_meaningful" in e or "banned_filler" in e
                            for e in errors))

    def test_skill_slot_tier_rejected(self):
        errors = mutated(lambda d: d["progression_nodes"][1].update(
            grants="skill_slot_2"))
        self.assertTrue(any("unknown_ability" in e for e in errors))

    def test_reward_not_felt_immediately_rejected(self):
        errors = mutated(lambda d: d["progression_nodes"][1].update(
            felt_immediately=False))
        self.assertTrue(any("not_felt_immediately" in e for e in errors))

    def test_chapter1_currency_cost_rejected(self):
        errors = mutated(lambda d: d["progression_nodes"][1].update(
            cost={"type": "resonance", "amount": 3}))
        self.assertTrue(any("no_currency_cost" in e for e in errors))

    def test_chapter1_grind_unlock_rejected(self):
        errors = mutated(lambda d: d["progression_nodes"][1]["unlock"]
                         .update(type="kill_count"))
        self.assertTrue(any("authored_milestone" in e for e in errors))

    def test_skill_tree_in_slice_rejected(self):
        errors = mutated(lambda d: d["chapter1_slice"].update(
            skill_tree="small_tree"))
        self.assertTrue(any("skill_tree" in e for e in errors))

    def test_idle_crystals_rejected(self):
        errors = mutated(lambda d: d["weapons"][0]["visuals"].update(
            idle_crystals=4))
        self.assertTrue(any("idle_crystals" in e for e in errors))

    def test_ability_missing_modular_fields_rejected(self):
        def strip(d):
            for field in ("purpose", "visuals", "testing", "iteration"):
                d["abilities"][1].pop(field, None)
        errors = mutated(strip)
        self.assertTrue(any("ability_missing" in e for e in errors))

    def test_unknown_ability_reference_rejected(self):
        errors = mutated(lambda d: d["weapons"][0].update(
            ability_ids=["blade_basic_chain", "nope"]))
        self.assertTrue(any("unknown_ability" in e for e in errors))

    def test_prerequisite_cycle_rejected(self):
        errors = mutated(lambda d: d["progression_nodes"][0]["unlock"]
                         .update(prerequisites=["ch1_unlock_dawnbrand_arc"]))
        self.assertTrue(any("cycle" in e for e in errors))

    def test_meaningful_later_choice_accepted(self):
        def add(d):
            d["progression_nodes"].append({
                "id": "later_weapon_choice", "chapter": 2,
                "reward_kind": "new_choice", "mutually_exclusive": True,
                "options": ["dual_blades", "sword_form"],
                "felt_immediately": True,
                "effect_summary": "Pick fast dash-through or wide guard arc.",
                "unlock": {"type": "authored_milestone",
                           "milestone_id": "ch2_weapon_beat",
                           "prerequisites": ["ch1_unlock_dawnbrand_arc"]},
                "cost": {"type": "none", "amount": 0}})
        self.assertEqual(mutated(add), [])

    def test_fake_choice_one_option_rejected(self):
        def add(d):
            d["progression_nodes"].append({
                "id": "fake_choice", "chapter": 2,
                "reward_kind": "new_choice", "mutually_exclusive": True,
                "options": ["dual_blades"],
                "felt_immediately": True,
                "effect_summary": "Only one option is not a choice at all.",
                "unlock": {"type": "authored_milestone",
                           "milestone_id": "x", "prerequisites": []},
                "cost": {"type": "none", "amount": 0}})
        errors = mutated(add)
        self.assertTrue(any("2_distinct_options" in e for e in errors))

    def test_economy_currency_without_sink_rejected(self):
        errors = mutated(lambda d: d["economy"].append({
            "currency": "gems", "sources": ["drops"], "sinks": [],
            "farmable": True, "gates_progression": False}))
        self.assertTrue(any("no_sink" in e for e in errors))

    def test_farmable_currency_gating_progression_rejected(self):
        errors = mutated(lambda d: d["economy"][0].update(
            farmable=True, gates_progression=True))
        self.assertTrue(any("farmable_currency_gates" in e for e in errors))

    def test_duplicate_ids_rejected(self):
        errors = mutated(lambda d: d["weapons"].append(
            copy.deepcopy(d["weapons"][0])))
        self.assertTrue(any("duplicate" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
