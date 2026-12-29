extends Resource
## Elyra crystal blade data (Lane B2, resume cycle 1). Candidate only.
## A-114 RULED by user 2026-12-29: ONE crystal blade in Chapter 1, shards
## appear on attack only, Dual/Sword/Scythe forms later, NO idle floating
## crystals. Numbers are starting defaults to tune on device, not canon
## beyond that ruling. Data in a Resource, behaviour in elyra_blade.gd
## (ability-system pattern).

## Blade VFX colours: violet/cyan crystal. NEVER red — red is enemy-only
## telegraph language (Lane B). Tests assert no colour here reads red.
const CRYSTAL_CORE := Color(0.72, 0.45, 1.0)  # vivid violet
const CRYSTAL_EDGE := Color(0.45, 0.85, 1.0)  # cyan edge / sparkle
const CRYSTAL_TRAIL := Color(0.55, 0.35, 1.0, 0.30)  # swing arc trail
const GOLD_ACCENT := Color(1.0, 0.82, 0.35)  # small hilt accent only

const FORM_CRYSTAL_BLADE := &"crystal_blade"

## Later forms: data stubs ONLY, clearly disabled in Chapter 1. No form
## switching, no ultimates implemented. Unlock chapter > 1 for all.
const LATER_FORMS := {
	&"dual": {"enabled": false, "unlock_chapter": 2},
	&"sword": {"enabled": false, "unlock_chapter": 2},
	&"scythe": {"enabled": false, "unlock_chapter": 3},
}

## 3-hit combo. assemble = shards fly in and form the blade (no hitbox),
## swing = hitbox live, recovery = shards disperse (no hitbox).
## arc_sign flips so hit 2 sweeps back the other way.
const COMBO: Array[Dictionary] = [
	{
		"assemble": 0.12, "swing": 0.14, "recovery": 0.18,
		"damage": 10.0, "knockback": 140.0,
		"arc_length": 120.0, "arc_half_angle_deg": 50.0, "arc_sign": 1.0,
		"hitstop": 0.03,
	},
	{
		"assemble": 0.08, "swing": 0.14, "recovery": 0.18,
		"damage": 12.0, "knockback": 160.0,
		"arc_length": 125.0, "arc_half_angle_deg": 55.0, "arc_sign": -1.0,
		"hitstop": 0.03,
	},
	{
		"assemble": 0.10, "swing": 0.18, "recovery": 0.32,
		"damage": 18.0, "knockback": 300.0,
		"arc_length": 140.0, "arc_half_angle_deg": 65.0, "arc_sign": 1.0,
		"hitstop": 0.06,
	},
]

## Press again within this window after recovery to continue the combo
## (shards have dispersed by then; they re-assemble for the next hit).
const COMBO_WINDOW_SECONDS := 0.35
## After the finisher's recovery: no attack for this long (shards gone).
const FINISHER_COOLDOWN_SECONDS := 0.45
## Input buffer: a press this early before recovery ends still chains.
const INPUT_BUFFER_SECONDS := 0.10

const SHARD_COUNT := 7
const ELLIPSE_SQUASH := 0.45  # matches Lane B ground squash (high top-down)

## Physics layers (candidate; integrator registers names in project.godot).
## Lane B uses enemy hitbox 4 / player hurtbox 8. Blade needs its own pair:
## player hitbox 16 (bit 5) masks enemy hurtbox 32 (bit 6). Enemy dummy
## currently has NO hurtbox — integrator adds one on layer 32.
const PLAYER_HITBOX_LAYER := 16
const ENEMY_HURTBOX_LAYER := 32


static func combo_step(index: int) -> Dictionary:
	return COMBO[clampi(index, 0, COMBO.size() - 1)]


static func is_form_enabled(form: StringName, chapter: int) -> bool:
	if form == FORM_CRYSTAL_BLADE:
		return chapter >= 1
	if LATER_FORMS.has(form):
		var stub: Dictionary = LATER_FORMS[form]
		return bool(stub["enabled"]) and chapter >= int(stub["unlock_chapter"])
	return false
