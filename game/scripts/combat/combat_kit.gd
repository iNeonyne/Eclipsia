class_name CombatKit
extends ShardForms
## Cycle 8 (Q3/Q5/Q9): Sword / Scythe / ultimates made REAL, not stubs.
##
## Extends ShardForms (scripts/shard_forms.gd, untouched — disjoint scope)
## so Dual Blades + Dawnbrand Arc keep their exact Gate 1A behaviour
## (Dawnbrand delegates to super), the 12-shard pool, 0.35 s morph,
## cooldown persistence and §32 countable-shard layouts are inherited.
## This layer adds the per-skill behaviour §27.3 specifies and the stub
## lacked: Twinfall dash-through, Waltz pull-in, Cinder Halo shards-leave
## ring, Emberfall burning ground, Forgeheart shield + burst, Umbral
## per-target mark, Reaper's Toll consume, Grave Orbit timed hits while
## walking, Scythe finisher pull, and all three ultimate enhancements
## (phantom blades / burning arcs + shield+50% + knockback immunity /
## +40% arcs + mark spread + mark-death explosion).
##
## Damage contract (unchanged): strike_requested emissions are resolved
## by the owner (Main/arena) against enemies in radius/arc. Status
## effects (mark/burn/pull) act on `targets` registered by the owner —
## nodes with global_position, hp and take_damage(amount). Integrator:
## register Main's enemy roster here and preload this script in Elyra
## instead of shard_forms.gd (one line, outside this ticket's scope);
## until then scenes/combat/combat_arena.tscn is the integrated proof.
## Unlock gating is inherited: Sword Ch.2, Scythe Ch.4, ults Ch.8;
## debug_unlock_all is QA-only. Art/VFX status: candidate, not final.

signal movement_requested(displacement: Vector2, grants_iframes: bool)
signal shield_changed(shield_hp: float)
signal burn_zone_created(centre: Vector2, radius: float, duration: float)
signal mark_applied(target: Node2D)
signal target_pulled(target: Node2D, distance: float)
signal effect_fired(skill_id: StringName)

## Tuning not fixed by canon (labelled, §27.3 numbers stay in FORMS data).
const MARK_DURATION := 6.0
const BURN_DURATION := 3.0 ## §27.3 Emberfall burning line 3 s.
const BURN_DPS_FRACTION := 0.30 ## 30% AP/s while standing in the line.
const BURN_ZONE_RADIUS := 44.0
const SHIELD_FRACTION := 0.14 ## §27.3: 14% max-HP shield.
const SHIELD_DURATION := 5.0 ## §27.3.
const SHIELD_BURST_MULT := 1.00 ## Burst damage unspecified in canon.
const HALO_DURATION := 0.45
const GRAVE_ORBIT_DURATION := 1.6 ## Two orbits, 4 hits (§27.3).
const TWINTHALL_DISTANCE_UNITS := 3.2 ## §27.3 fixed 3.2u, no i-frames.
const PHANTOM_MULT := 0.40 ## §27.3 phantom blades mirror at 40% AP.
const SCYTHE_ULT_ARC_BONUS := 1.40 ## §27.3 arcs +40% radius.
const MARK_DEATH_EXPLOSION_MULT := 1.50 ## §27.3 150% AP Void.
const PULL_FRACTION := 0.45
## Implementation 12-pool size classes 4L/5M/3S (KI-06: pool size is an
## implementation choice, not a §32 canon count — see shard_forms.gd).
const SHARD_SIZE_CLASSES: Array[String] = ["L", "L", "L", "L",
	"M", "M", "M", "M", "M", "S", "S", "S"]
## Role allocation per state. ONE allocation table for the whole game:
## these rows mirror ShardForms.FORM_ASSIGNMENTS /
## ULTIMATE_ASSIGNMENTS group sizes exactly (the arrangement actually
## drawn by layout_positions), so the 12-pool can never be counted two
## different ways. No "grip" role: §32 forbids a hilt/grip. Orbit is 0
## only in ultimates. Cinder Halo: the 9 weapon shards (blade+guard)
## leave into the ring, the 3 orbit shards stay.
const ROLE_ALLOCATIONS := {
	&"dual_rest": {"left_blade": 4, "right_blade": 4, "orbit": 4},
	&"sword_rest": {"blade": 7, "guard_cluster": 2, "orbit": 3},
	&"scythe_rest": {"shaft": 6, "crescent": 4, "orbit": 2},
	&"twin_seraphim": {"left_blade": 6, "right_blade": 6, "orbit": 0},
	&"cinder_sovereign": {"blade": 10, "guard_cluster": 2, "orbit": 0},
	&"pale_harvest": {"shaft": 6, "crescent": 6, "orbit": 0},
	&"cinder_halo": {"halo_ring": 9, "orbit": 3},
}

var targets: Array[Node2D] = []
var owner_max_hp := 100.0
var shield_hp := 0.0
var shield_left := 0.0
var halo_left := 0.0
var grave_orbit_left := 0.0

var _marks: Dictionary = {} ## instance_id -> {target, left}
var _burn_zones: Array[Dictionary] = [] ## {centre, radius, left}
var _grave_hits_left := 0
var _grave_timer := 0.0


static func role_total(state: StringName) -> int:
	var total := 0
	for count: int in (ROLE_ALLOCATIONS.get(state, {}) as Dictionary).values():
		total += count
	return total


## Ultimate self-damage floor (§27): never below 1 HP, never lethal.
static func apply_ult_self_damage(hp: float, max_hp: float) -> float:
	if is_nan(hp):
		return 1.0 ## Safe finite floor; NaN slips past every <= check.
	if hp <= 1.0:
		return hp
	if not is_finite(max_hp) or max_hp <= 0.0:
		return hp ## No computable cost; never poison HP with NaN/INF.
	return maxf(1.0, hp - max_hp * ULT_SELF_DAMAGE_FRACTION)


func register_target(target: Node2D) -> void:
	if target != null and target not in targets:
		targets.append(target)


func unregister_target(target: Node2D) -> void:
	targets.erase(target)
	if target != null:
		_marks.erase(target.get_instance_id())


func is_marked(target: Node2D) -> bool:
	return target != null and _marks.has(target.get_instance_id())


func marked_count() -> int:
	return _marks.size()


func burn_zone_count() -> int:
	return _burn_zones.size()


## Sword ultimate: knockback immunity (not damage immunity, §27.3).
func knockback_immune() -> bool:
	return is_ultimate_active() and current_form == Form.SWORD


func tick(delta: float) -> void:
	if not is_finite(delta) or delta <= 0.0:
		# Negative delta would grow every timer / heal via burn; NaN
		# slips past <= and poisons halo/mark/burn/shield timers to NaN.
		return
	super.tick(delta)
	halo_left = maxf(0.0, halo_left - delta)
	for id: int in _marks.keys():
		_marks[id]["left"] = float(_marks[id]["left"]) - delta
		if float(_marks[id]["left"]) <= 0.0 \
				or not is_instance_valid(_marks[id]["target"]):
			_marks.erase(id)
	var zones: Array[Dictionary] = []
	for zone: Dictionary in _burn_zones:
		zone["left"] = float(zone["left"]) - delta
		if float(zone["left"]) > 0.0:
			zones.append(zone)
			# Duplicate: burn damage can kill -> died handler may
			# unregister the target mid-iteration.
			for target: Node2D in targets.duplicate():
				if _target_alive(target) \
						and target.global_position.distance_to(zone["centre"]) \
						<= float(zone["radius"]):
					if target.has_method("take_damage"):
						# NOTE: burn is Ember, but the target contract
						# is take_damage(amount); element/weakness is
						# not applied to burn ticks (integrator gap).
						target.call("take_damage",
							ATTACK_POWER * BURN_DPS_FRACTION * delta)
	_burn_zones = zones
	if shield_left > 0.0:
		shield_left = maxf(0.0, shield_left - delta)
		if shield_left <= 0.0 and shield_hp > 0.0:
			_burst_shield()
	if grave_orbit_left > 0.0 or _grave_hits_left > 0:
		grave_orbit_left = maxf(0.0, grave_orbit_left - delta)
		_grave_timer -= delta
		# Emit every hit that came due, even if one large tick spans
		# the whole orbit (hitch/pause): 4 hits are owed, not 1.
		while _grave_timer <= 0.0 and _grave_hits_left > 0:
			_grave_hits_left -= 1
			_grave_timer += GRAVE_ORBIT_DURATION / 4.0
			var skill: Dictionary = FORMS[Form.SCYTHE]["skills"][2]
			_note_strike_element(&"void") ## Grave Orbit timed hits.
			strike_requested.emit(true, float(skill["radius"]), 360.0,
				ATTACK_POWER * float(skill["mult"]) * damage_multiplier(),
				skill["id"])


## Death/respawn clears kit state too (shield/halo/grave/marks/burn),
## silently: no shield burst from beyond death.
func reset_for_respawn() -> void:
	super.reset_for_respawn()
	shield_hp = 0.0
	shield_left = 0.0
	halo_left = 0.0
	grave_orbit_left = 0.0
	_grave_hits_left = 0
	_grave_timer = 0.0
	_marks.clear()
	_burn_zones.clear()
	shield_changed.emit(0.0)


## Shield absorbs before HP; returns damage remaining for the owner.
## Negative/NaN damage never heals through the shield.
func absorb_damage(amount: float) -> float:
	if not is_finite(amount) or amount <= 0.0:
		return 0.0
	if shield_hp <= 0.0:
		return amount
	var absorbed := minf(shield_hp, amount)
	shield_hp -= absorbed
	shield_changed.emit(shield_hp)
	if shield_hp <= 0.0:
		shield_left = 0.0
		_burst_shield()
	return amount - absorbed


func _burst_shield() -> void:
	shield_hp = 0.0
	shield_changed.emit(0.0)
	var radius := 2.2 * PX_PER_UNIT
	_note_strike_element(&"ember") ## Forgeheart burst.
	strike_requested.emit(true, radius, 360.0,
		ATTACK_POWER * SHIELD_BURST_MULT * damage_multiplier(),
		&"forgeheart_burst")
	effect_fired.emit(&"forgeheart_burst")


func try_basic() -> bool:
	if grave_orbit_left > 0.0:
		return false ## §27.3: no basics during Grave Orbit.
	if basic_cooldown > 0.0 or is_morphing() \
			or not is_form_unlocked(current_form):
		return false
	var basic: Dictionary = form_data()["basic"]
	var mults: Array = basic["mults"]
	var step := basic_step % mults.size()
	var radius := float(basic["radius"])
	if current_form == Form.SCYTHE and is_ultimate_active():
		radius *= SCYTHE_ULT_ARC_BONUS
	basic_step = (basic_step + 1) % mults.size()
	_basic_idle_left = BASIC_RESET_TIME
	basic_cooldown = float(basic["step_time"])
	_start_swing(0.22, float(basic["arc"]), false)
	_note_strike_element(&"neutral") ## Basics element-neutral (§4.3).
	strike_requested.emit(false, radius, float(basic["arc"]),
		ATTACK_POWER * float(mults[step]) * damage_multiplier(), &"basic")
	if current_form == Form.DUAL and is_ultimate_active():
		## Phantom 3rd/4th blades mirror the basic at 40% AP (§27.3).
		strike_requested.emit(false, radius, float(basic["arc"]),
			ATTACK_POWER * PHANTOM_MULT * damage_multiplier(),
			&"phantom_blade")
	if current_form == Form.SWORD and is_ultimate_active():
		_add_burn_zone(global_position + facing * radius * 0.6)
	if current_form == Form.SCYTHE and step == mults.size() - 1:
		_pull_targets(radius, float(basic["arc"])) ## Finisher pull-in.
	add_ult_gauge(4.0)
	return true


func try_skill(slot: int) -> bool:
	## Dawnbrand Arc is Gate 1A-real: delegate so it cannot drift.
	if current_form == Form.DUAL and slot == 0:
		return super.try_skill(slot)
	if is_morphing() or slot < 0 or slot > 2:
		return false
	if not is_skill_unlocked(current_form, slot):
		return false
	if skill_cooldown_left(current_form, slot) > 0.0:
		return false
	var skill: Dictionary = form_data()["skills"][slot]
	var skill_id: StringName = skill["id"]
	set_skill_cooldown(current_form, slot, float(skill["cooldown"]))
	var radius := float(skill["radius"])
	if current_form == Form.SCYTHE and is_ultimate_active():
		radius *= SCYTHE_ULT_ARC_BONUS
	var mult := float(skill["mult"])
	match skill_id:
		&"twinfall_cross":
			## Dash-through 3.2u, explicitly NOT a dodge (no i-frames).
			movement_requested.emit(
				facing * TWINTHALL_DISTANCE_UNITS * PX_PER_UNIT, false)
		&"radiant_waltz":
			_pull_targets(radius, 360.0)
		&"cinder_halo":
			halo_left = HALO_DURATION ## Shards leave sword, ring, rejoin.
		&"emberfall_cleave":
			for i in 3: ## Burning line along the cone axis, 3 s.
				_add_burn_zone(global_position
					+ facing * (radius * (0.35 + 0.3 * float(i))))
		&"forgeheart_aegis":
			var shield := owner_max_hp * SHIELD_FRACTION
			if is_ultimate_active():
				shield *= 1.5 ## §27.3 shields +50% in Cinder Sovereign.
			shield_hp = shield
			shield_left = SHIELD_DURATION
			shield_changed.emit(shield_hp)
		&"umbral_lance":
			for target: Node2D in _targets_in_shape(radius, float(skill["arc"])):
				_apply_mark(target)
		&"reapers_toll":
			var marked := _targets_in_shape(radius, 360.0).filter(
				func(t: Node2D) -> bool: return is_marked(t))
			if not marked.is_empty():
				# KNOWN GAP: one strike emission carries one damage
				# value for every target in radius, so this +50%
				# (§27.3 marked only) also hits unmarked targets.
				# Per-target strike damage is an integrator API gap.
				mult *= 1.5 ## §27.3 marked +50%, mark consumed…
				if not is_ultimate_active(): ## …unless Pale Harvest.
					for target: Node2D in marked:
						_marks.erase(target.get_instance_id())
		&"grave_orbit":
			grave_orbit_left = GRAVE_ORBIT_DURATION
			_grave_hits_left = int(skill["hits"])
			_grave_timer = 0.0 ## First orbit hit lands immediately.
			_start_swing(0.38, 360.0, true)
			_note_strike_element(element_for_form(current_form))
			skill_used.emit(current_form, slot, skill_id)
			effect_fired.emit(skill_id)
			add_ult_gauge(6.0)
			return true ## Hits are scheduled in tick(), not instant.
	_start_swing(0.38, float(skill["arc"]), true)
	_note_strike_element(element_for_form(current_form))
	for hit in int(skill["hits"]):
		strike_requested.emit(true, radius, float(skill["arc"]),
			ATTACK_POWER * mult * damage_multiplier(), skill_id)
	if current_form == Form.SWORD and is_ultimate_active():
		_add_burn_zone(global_position + facing * radius * 0.6)
	skill_used.emit(current_form, slot, skill_id)
	effect_fired.emit(skill_id)
	add_ult_gauge(6.0)
	return true


func try_ultimate(max_hp: float, current_hp: float = -1.0) -> float:
	var self_damage := super.try_ultimate(max_hp, current_hp)
	if self_damage < 0.0:
		return self_damage
	if is_finite(max_hp) and max_hp > 0.0:
		owner_max_hp = max_hp ## NaN max HP must not poison shield maths.
	if current_form == Form.SCYTHE:
		## Pale Harvest burst marks everything it hits (§27.3).
		var radius := float(form_data()["basic"]["radius"]) * 1.6
		for target: Node2D in _targets_in_shape(radius, 360.0):
			_apply_mark(target)
	effect_fired.emit(form_data()["ultimate"]["id"])
	return self_damage


## Owner reports a death; Pale Harvest marked deaths explode 150% AP
## Void and spread the mark to nearby targets (§27.3).
func notify_target_died(target: Node2D) -> void:
	if target == null or not is_instance_valid(target):
		return
	var was_marked := is_marked(target)
	_marks.erase(target.get_instance_id())
	if was_marked and current_form == Form.SCYTHE and is_ultimate_active():
		# KNOWN GAP: strike_requested has no centre parameter, so the
		# owner resolves this explosion around Elyra, not around the
		# dead target (mark spread below does use the corpse). Fixing
		# needs a centred-strike API in the integrator's scope.
		_note_strike_element(&"void") ## Mark-death explosion.
		strike_requested.emit(true, 2.6 * PX_PER_UNIT, 360.0,
			ATTACK_POWER * MARK_DEATH_EXPLOSION_MULT, &"mark_explosion")
		for other: Node2D in targets:
			if other != target and is_instance_valid(other) \
					and other.global_position.distance_to(
						target.global_position) <= 2.6 * PX_PER_UNIT:
				_apply_mark(other)


func _apply_mark(target: Node2D) -> void:
	_marks[target.get_instance_id()] = {"target": target, "left": MARK_DURATION}
	mark_left = MARK_DURATION ## Keep inherited HUD-facing timer truthful.
	mark_applied.emit(target)


func _add_burn_zone(centre: Vector2) -> void:
	_burn_zones.append({"centre": centre, "radius": BURN_ZONE_RADIUS,
		"left": BURN_DURATION})
	burn_zone_created.emit(centre, BURN_ZONE_RADIUS, BURN_DURATION)


static func _target_alive(target: Node2D) -> bool:
	if target == null or not is_instance_valid(target):
		return false
	var hp_value: Variant = target.get("hp")
	return hp_value == null or float(hp_value) > 0.0


func _targets_in_shape(radius: float, arc_degrees: float) -> Array[Node2D]:
	var out: Array[Node2D] = []
	for target: Node2D in targets:
		if not _target_alive(target):
			continue
		var to_target := target.global_position - global_position
		if to_target.length() > radius:
			continue
		if arc_degrees < 360.0 and to_target.length() > 1.0 and absf(
				facing.angle_to(to_target.normalized())) \
				> deg_to_rad(arc_degrees) * 0.5:
			continue
		out.append(target)
	return out


func _pull_targets(radius: float, arc_degrees: float) -> void:
	for target: Node2D in _targets_in_shape(radius, arc_degrees):
		var to_self := global_position - target.global_position
		var distance := to_self.length()
		if distance < 28.0:
			continue
		var step := minf(distance * PULL_FRACTION, distance - 28.0)
		target.global_position += to_self.normalized() * step
		target_pulled.emit(target, step)


## §32: during Cinder Halo the 9 weapon shards (blade + guard cluster)
## visibly leave the sword arrangement and hold a ring; the 3 orbit
## shards stay on the back arc. Positions stay indexed by shard id, so
## each shard keeps its size class (4L/5M/3S) in the ring.
func shard_positions() -> Array[Vector2]:
	if halo_left > 0.0 and current_form == Form.SWORD:
		var out: Array[Vector2] = super.shard_positions()
		var ring_ids: Array = []
		for group in [0, 1]:
			ring_ids.append_array(assignments_for(Form.SWORD, false)[group])
		var anchor := Vector2(0.0, -36.0)
		for slot in ring_ids.size():
			var angle := _orbit_angle * 2.0 + TAU * float(slot) / float(ring_ids.size())
			out[int(ring_ids[slot])] = anchor + Vector2(cos(angle) * 58.0, sin(angle) * 24.0)
		return relax_separation(out)
	return super.shard_positions()


## Countable shards with 4L/5M/3S size classes (§32 freeze-frame test:
## discrete white diamonds, length < layout spacing, gaps visible).
func _draw() -> void:
	for zone: Dictionary in _burn_zones:
		var local: Vector2 = zone["centre"] - global_position
		draw_circle(local, float(zone["radius"]),
			Color(1.0, 0.45, 0.15, 0.16))
		draw_arc(local, float(zone["radius"]), 0.0, TAU, 40,
			Color(1.0, 0.55, 0.2, 0.7), 2.0)
	if shield_hp > 0.0:
		draw_arc(Vector2(0.0, -38.0), 46.0, 0.0, TAU, 40,
			Color(1.0, 0.65, 0.3, 0.6), 2.5)
	var positions := shard_positions()
	var edge: Color = form_data()["edge"]
	if current_form == Form.SWORD and not (_swing_is_skill
			and _swing_left > 0.0) and not is_ultimate_active():
		edge = Color(0.82, 0.84, 0.9) ## Idle Sword is white (§27.3).
	# Same shard rendering as ShardForms._draw (one size table, one
	# direction rule): lengths 11/9/6.5 stay below layout spacing so
	# gaps survive; only orbit-reserve shards bob.
	var ultimate := is_ultimate_active()
	for i in positions.size():
		var p := positions[i]
		var dir := shard_direction(positions, current_form, ultimate, i, facing, _orbit_angle)
		if group_index_for_shard(current_form, ultimate, i) == 2:
			p.y += sin(_time * 3.0 + float(i) * 1.7) * 1.2
		var dims := shard_dimensions(i)
		var perp := Vector2(-dir.y, dir.x)
		var points := PackedVector2Array([
			p + dir * dims.x * 0.5, p + perp * dims.y * 0.5,
			p - dir * dims.x * 0.5, p - perp * dims.y * 0.5])
		draw_colored_polygon(points, Color(0.97, 0.98, 1.0))
		# Dark under-outline first: white shards must stay countable on
		# light marble/tan floors, not only on dark ground.
		var outline := PackedVector2Array([points[0], points[1], points[2], points[3], points[0]])
		draw_polyline(outline, Color(0.13, 0.11, 0.2, 0.9), 2.8)
		draw_polyline(outline, edge, 1.4)
		draw_line(p - dir * dims.x * 0.28, p + dir * dims.x * 0.28,
			Color(1.0, 1.0, 1.0), 1.6)
		if is_marked_visual(i):
			draw_circle(p, 2.0, edge)

func is_marked_visual(_i: int) -> bool:
	return is_ultimate_active() ## Wing/crown shards flare in ultimate.
