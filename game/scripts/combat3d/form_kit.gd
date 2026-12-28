class_name Combat3DFormKit
extends RefCounted
## Form/skill/ultimate data (Playbooks 07 §7.1, 70 §4.3/§9/§10, 76).
## Pure data + lookup; numbers are tuning proposals (48 owns balance),
## structure is locked: 3 forms x (basic + 3 skills + ultimate).
## Skill ids ARE the canon ids (gdd §27.3 / ShardForms.FORMS);
## "kind" is the mechanic this 3D proto actually implements today,
## "canon" is the §27.3 spec (hits x mult of 20 AP, cooldown), and
## "mechanic_status" is honest: every skill below is a candidate
## mechanic that does NOT yet match its canon behaviour (inventory
## in studio/evidence/combat-cycle2/REPORT.md). Cooldowns are
## aligned to canon; damage is NOT canon damage applied to a
## non-canon mechanic (that would overbuff e.g. a sweep AoE at
## Umbral Lance's single-target 300% AP) — apply canon damage only
## when the canon mechanic lands. Status ids are
## Combat3DStatus.Kind values (-1 = none);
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
	# Dual reach 2.6->2.9 (cycle2): canon radius ratio dual/sword
	# is 92/108=0.85; 2.9/3.4=0.85 (was 0.76, boss intake 66 HP).
	Form.DUAL: {"damage": 12.0, "reach": 2.9, "cooldown": 0.32,
			"poise": 8.0, "arc_deg": 70.0, "aoe": false,
			"status": 1, "buildup": 34.0}, # sever
	Form.SWORD: {"damage": 18.0, "reach": 3.4, "cooldown": 0.48,
			"poise": 16.0, "arc_deg": 90.0, "aoe": false,
			"status": 2, "buildup": 34.0}, # exposed
	# Scythe cooldown 0.62->0.52 (cycle2): basic DPS 25.8->30.8,
	# ratio to Dual 0.69->0.82 = canon chain ratio (55/67 DPS);
	# boss TTK was 33.6 s vs Sword 20.3 s on basics alone.
	Form.SCYTHE: {"damage": 16.0, "reach": 3.6, "cooldown": 0.52,
			"poise": 12.0, "arc_deg": 160.0, "aoe": true,
			"status": 3, "buildup": 34.0}, # slow
}

## kind: gap_close|cross_aoe|counter|lane|thrust|launch|sweep|pull|ring
## (implemented mechanic, candidate — see header inventory note)
const SKILLS := {
	Form.DUAL: [
		{"id": "dawnbrand_arc", "canon_name": "Dawnbrand Arc",
				"kind": "gap_close", "damage": 20.0,
				"reach": 5.0, "cooldown": 5.0, "poise": 10.0,
				"status": 1, "buildup": 50.0,
				"canon": {"hits": 2, "mult": 1.10, "cooldown": 5.0},
				"mechanic_status": "candidate_mismatch"},
		{"id": "twinfall_cross", "canon_name": "Twinfall Cross",
				"kind": "cross_aoe", "damage": 16.0,
				"reach": 2.8, "cooldown": 7.0, "poise": 10.0,
				"status": 1, "buildup": 50.0,
				"canon": {"hits": 3, "mult": 0.80, "cooldown": 7.0},
				"mechanic_status": "candidate_mismatch"},
		{"id": "radiant_waltz", "canon_name": "Radiant Waltz",
				"kind": "counter", "damage": 26.0,
				"reach": 3.0, "cooldown": 10.0, "poise": 24.0,
				"status": -1, "buildup": 0.0,
				"canon": {"hits": 5, "mult": 0.55, "cooldown": 10.0},
				"mechanic_status": "candidate_mismatch"},
	],
	Form.SWORD: [
		{"id": "cinder_halo", "canon_name": "Cinder Halo",
				"kind": "lane", "damage": 22.0,
				"reach": 5.5, "cooldown": 8.0, "poise": 14.0,
				"status": 2, "buildup": 50.0,
				"canon": {"hits": 1, "mult": 1.60, "cooldown": 8.0},
				"mechanic_status": "candidate_mismatch"},
		{"id": "emberfall_cleave", "canon_name": "Emberfall Cleave",
				"kind": "thrust", "damage": 24.0,
				"reach": 3.6, "cooldown": 9.0, "poise": 60.0,
				"status": 2, "buildup": 50.0,
				"canon": {"hits": 1, "mult": 2.20, "cooldown": 9.0},
				"mechanic_status": "candidate_mismatch"},
		{"id": "forgeheart_aegis", "canon_name": "Forgeheart Aegis",
				"kind": "launch", "damage": 20.0,
				"reach": 3.2, "cooldown": 12.0, "poise": 30.0,
				"status": -1, "buildup": 0.0,
				"canon": {"hits": 1, "mult": 1.20, "cooldown": 12.0},
				"mechanic_status": "candidate_mismatch"},
	],
	Form.SCYTHE: [
		{"id": "umbral_lance", "canon_name": "Umbral Lance",
				"kind": "sweep", "damage": 22.0,
				"reach": 3.8, "cooldown": 12.0, "poise": 18.0,
				"status": 3, "buildup": 50.0,
				"canon": {"hits": 1, "mult": 3.00, "cooldown": 12.0},
				"mechanic_status": "candidate_mismatch"},
		{"id": "reapers_toll", "canon_name": "Reaper's Toll",
				"kind": "pull", "damage": 10.0,
				"reach": 5.5, "cooldown": 9.0, "poise": 8.0,
				"status": 3, "buildup": 50.0,
				"canon": {"hits": 1, "mult": 1.80, "cooldown": 9.0},
				"mechanic_status": "candidate_mismatch"},
		{"id": "grave_orbit", "canon_name": "Grave Orbit",
				"kind": "ring", "damage": 26.0,
				"reach": 3.4, "cooldown": 11.0, "poise": 20.0,
				"status": 0, "buildup": 100.0, # burn, instant trigger
				"canon": {"hits": 4, "mult": 0.45, "cooldown": 11.0},
				"mechanic_status": "candidate_mismatch"},
	],
}

## Canon ultimate ids per form (§27.3); proto ultimate is one
## shared enhance-current-form mechanic, not the three canon
## Eclipse Requiem behaviours (candidate_mismatch, same rule).
const ULTIMATE_IDS := ["twin_seraphim", "cinder_sovereign",
		"pale_harvest"]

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

static func skill_id(form: int, slot: int) -> String:
	return String(skill(form, slot).get("id", ""))

static func ultimate_id(form: int) -> String:
	return ULTIMATE_IDS[form] if form >= 0 \
			and form < ULTIMATE_IDS.size() else ""
