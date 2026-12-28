class_name Combat3DFormKit
extends RefCounted
## Form/skill/ultimate data (Playbooks 07 §7.1, 70 §4.3/§9/§10, 76).
## Pure data + lookup; numbers are tuning proposals (48 owns balance),
## structure is locked: 3 forms x (basic + 3 skills + ultimate).
## Skill working labels from 70 §9 are presentation shorthand, not
## canon names. Status ids are Combat3DStatus.Kind values (-1 = none);
## forms are not element-coded (76 §4) — statuses ride on skills.

enum Form { DUAL, SWORD, SCYTHE }

const FORM_NAMES := ["dual_blades", "sword", "scythe"]
## Shard allocation per form (70 §4.3); always sums to 12.
const ALLOCATIONS := {
	Form.DUAL: [6, 6], # two clusters
	Form.SWORD: [10, 2], # blade line + counterweight orbit
	Form.SCYTHE: [9, 3], # crescent + inner counter-arc
}

const BASICS := {
	Form.DUAL: {"damage": 12.0, "reach": 2.6, "cooldown": 0.32,
			"poise": 8.0, "arc_deg": 70.0, "aoe": false,
			"status": 1, "buildup": 34.0}, # sever
	Form.SWORD: {"damage": 18.0, "reach": 3.4, "cooldown": 0.48,
			"poise": 16.0, "arc_deg": 90.0, "aoe": false,
			"status": 2, "buildup": 34.0}, # exposed
	Form.SCYTHE: {"damage": 16.0, "reach": 3.6, "cooldown": 0.62,
			"poise": 12.0, "arc_deg": 160.0, "aoe": true,
			"status": 3, "buildup": 34.0}, # slow
}

## kind: gap_close|cross_aoe|counter|lane|thrust|launch|sweep|pull|ring
const SKILLS := {
	Form.DUAL: [
		{"id": "dual_gap_close", "kind": "gap_close", "damage": 20.0,
				"reach": 5.0, "cooldown": 5.0, "poise": 10.0,
				"status": 1, "buildup": 50.0},
		{"id": "dual_cross_aoe", "kind": "cross_aoe", "damage": 16.0,
				"reach": 2.8, "cooldown": 7.0, "poise": 10.0,
				"status": 1, "buildup": 50.0},
		{"id": "dual_counter", "kind": "counter", "damage": 26.0,
				"reach": 3.0, "cooldown": 9.0, "poise": 24.0,
				"status": -1, "buildup": 0.0},
	],
	Form.SWORD: [
		{"id": "sword_arc_wave", "kind": "lane", "damage": 22.0,
				"reach": 5.5, "cooldown": 6.0, "poise": 14.0,
				"status": 2, "buildup": 50.0},
		{"id": "sword_guard_break", "kind": "thrust", "damage": 24.0,
				"reach": 3.6, "cooldown": 8.0, "poise": 60.0,
				"status": 2, "buildup": 50.0},
		{"id": "sword_rising_launch", "kind": "launch", "damage": 20.0,
				"reach": 3.2, "cooldown": 9.0, "poise": 30.0,
				"status": -1, "buildup": 0.0},
	],
	Form.SCYTHE: [
		{"id": "scythe_sweep_clear", "kind": "sweep", "damage": 22.0,
				"reach": 3.8, "cooldown": 6.0, "poise": 18.0,
				"status": 3, "buildup": 50.0},
		{"id": "scythe_pull_in", "kind": "pull", "damage": 10.0,
				"reach": 5.5, "cooldown": 8.0, "poise": 8.0,
				"status": 3, "buildup": 50.0},
		{"id": "scythe_ground_ring", "kind": "ring", "damage": 26.0,
				"reach": 3.4, "cooldown": 11.0, "poise": 20.0,
				"status": 0, "buildup": 100.0}, # burn, instant trigger
	],
}

## Ultimate enhances current form, damages Elyra, floor 1 HP (canon,
## 70 §10). cost_frac of max HP; paid fraction scales the bonus.
const ULTIMATE := {"cost_frac": 0.15, "duration": 8.0, "cooldown": 20.0,
		"damage_mult_max": 1.5, "reach_bonus": 0.6}

static func basic(form: int) -> Dictionary:
	return BASICS.get(form, BASICS[Form.DUAL])

static func skill(form: int, slot: int) -> Dictionary:
	var list: Array = SKILLS.get(form, [])
	if slot < 0 or slot >= list.size():
		return {}
	return list[slot]

static func allocation_sum(form: int) -> int:
	var total := 0
	for n in ALLOCATIONS.get(form, []):
		total += int(n)
	return total
