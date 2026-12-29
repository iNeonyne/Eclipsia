extends Resource
## Eclipsia combat candidate (Lane B, resume cycle 1). Fresh code from the
## godot-combat-system pattern (LGPL reference/adapt; no upstream script copied).
## Candidate only: combat canon A-114 still owed, numbers are starting defaults.

enum DamageType { PHYSICAL = 1, FIRE = 2, ICE = 4, LIGHTNING = 8, POISON = 16 }

@export var amount: float = 12.0
@export_flags("Physical", "Fire", "Ice", "Lightning", "Poison")
var damage_types: int = DamageType.PHYSICAL
@export var knockback: Vector2 = Vector2.ZERO
var source_id: StringName = &""
var swing_id: int = 0


static func make(p_amount: float, p_source: StringName, p_swing: int,
		p_knockback: Vector2 = Vector2.ZERO,
		p_types: int = DamageType.PHYSICAL):
	var d = load("res://combat_candidate/damage_data.gd").new()
	d.amount = p_amount
	d.source_id = p_source
	d.swing_id = p_swing
	d.knockback = p_knockback
	d.damage_types = p_types
	return d


func is_valid() -> bool:
	return amount > 0.0 and damage_types != 0 and source_id != &""
