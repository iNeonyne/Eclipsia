class_name ShardForms
extends Node2D
## Elyra's crystal-shard weapon forms — canon gdd §27 (forms/kits/numbers)
## + §32 (shard-assembled identity law) + §26 (white shards, separate layer).
##
## IDENTITY LAW (§32, binding): the weapon IS Elyra's 12 floating white
## shards holding a weapon-shaped arrangement. Every form below is drawn as
## 12 discrete, countable white shard segments with visible gaps — never a
## solid blade, never a forged hilt/grip/crossguard/shaft, never a scabbard.
## Hands guide the arrangement telekinetically; they grip nothing. On switch /
## skill / ultimate the shards visibly travel, align and lock (the 0.35 s
## morph is that travel, with a per-shard stagger through an orbit detour),
## then scatter back. A still frame must show separated shards or it fails.
##
## STATUS (honest): Gate 1A real = Dual Blades basic chain + Dawnbrand Arc.
## Everything else (Dual S2/S3, Sword, Scythe, all ultimates) is a
## SPEC-STUB labelled CANDIDATE: data, cooldowns, shard layouts and generic
## strike emission exist so the kit can be exercised, but unlocks are gated
## to their canon chapters (Sword Ch.2, Scythe Ch.4, ultimates Ch.8) and
## per-skill behaviour beyond damage/cooldown (shield, mark, pull-in,
## dash-through, burning ground, phantom blades…) is stubbed, not final.
## Art is procedural placeholder/candidate per §27.4 — not production, not
## Final Assets.
##
## Simulation is ticked by Elyra at 60 Hz (tick()); _process only advances
## the visual orbit/swing so shards stay smooth at 120 FPS render.

signal form_changed(form: int)
signal morph_started(from_form: int, to_form: int)
signal morph_finished(form: int)
signal switch_denied(reason: String)
## One emission per hit (multi-hit skills emit per hit). Elyra forwards
## these to its attack_performed / skill_performed signals for Main.
signal strike_requested(is_skill: bool, radius: float, arc_degrees: float, damage: float, skill_id: StringName)
signal skill_used(form: int, slot: int, skill_id: StringName)
signal ultimate_started(form: int, self_damage: float)
signal ultimate_ended(form: int)
signal gauge_changed(gauge: float, maximum: float)

enum Form { DUAL, SWORD, SCYTHE }

const SHARD_COUNT := 12
const MORPH_TIME := 0.35 ## §27.1: 0.35 s (21 ticks) shard travel.
const SWITCH_COOLDOWN := 1.0 ## §27.1: commitment, not a dodge. No i-frames.
const ULT_DURATION := 12.0 ## §27.1/§27.3: form locked for the duration.
const ULT_GAUGE_MAX := 100.0
const ULT_DAMAGE_MULT := 1.35 ## +35% while ultimate is active (§27.3).
const ULT_BURST_MULT := 4.0 ## 400% AP burst on activation (§27.3).
## Ultimate self-damage: capped modest share of max HP, never below 1 HP,
## never lethal (§3.4/§27). Elyra applies the floor; this is the raw cost.
const ULT_SELF_DAMAGE_FRACTION := 0.08
const ATTACK_POWER := 20.0 ## 100% AP in HP. Tuning data (§27.3).
const BASIC_RESET_TIME := 0.9 ## Idle time before the basic chain restarts.
const PX_PER_UNIT := 64.0 ## Canon ranges are in units; slice is in px.

## Kit data (§27.3). mult = %AP per hit as a fraction; hits emitted singly.
## status: "real" = Gate 1A implemented; "candidate" = spec-stub.
const FORMS: Array = [
	{
		"id": &"dual", "name": "Dual Blades", "element": "Radiance",
		"unlock_chapter": 1, "status": "real",
		"edge": Color(1.0, 0.85, 0.45), ## Warm white-gold edge light.
		"basic": {"mults": [0.60, 0.60, 0.70, 1.20], "step_time": 0.23,
			"radius": 92.0, "arc": 100.0}, ## 4 hits / 0.92 s.
		"skills": [
			{"id": &"dawnbrand_arc", "name": "Dawnbrand Arc", "hits": 2,
				"mult": 1.10, "cooldown": 5.0, "radius": 158.0, "arc": 150.0,
				"status": "real"},
			{"id": &"twinfall_cross", "name": "Twinfall Cross", "hits": 3,
				"mult": 0.80, "cooldown": 7.0, "radius": 120.0, "arc": 90.0,
				"status": "candidate"}, ## Dash-through 3.2u: stubbed.
			{"id": &"radiant_waltz", "name": "Radiant Waltz", "hits": 5,
				"mult": 0.55, "cooldown": 10.0, "radius": 1.6 * PX_PER_UNIT,
				"arc": 360.0, "status": "candidate"}, ## Pull-in: stubbed.
		],
		"ultimate": {"id": &"twin_seraphim", "name": "Eclipse Requiem: Twin Seraphim",
			"status": "candidate"},
	},
	{
		"id": &"sword", "name": "Sword", "element": "Ember",
		"unlock_chapter": 2, "status": "candidate",
		"edge": Color(1.0, 0.55, 0.2), ## Ember-orange, skills/ult only; idle white.
		"basic": {"mults": [0.90, 1.00, 1.40], "step_time": 0.39,
			"radius": 108.0, "arc": 130.0}, ## 3 hits / 1.16 s.
		"skills": [
			{"id": &"cinder_halo", "name": "Cinder Halo", "hits": 1,
				"mult": 1.60, "cooldown": 8.0, "radius": 140.0, "arc": 360.0,
				"status": "candidate"}, ## Shards leave + rejoin: visual stub.
			{"id": &"emberfall_cleave", "name": "Emberfall Cleave", "hits": 1,
				"mult": 2.20, "cooldown": 9.0, "radius": 2.4 * PX_PER_UNIT,
				"arc": 80.0, "status": "candidate"}, ## Burning line: stubbed.
			{"id": &"forgeheart_aegis", "name": "Forgeheart Aegis", "hits": 1,
				"mult": 1.20, "cooldown": 12.0, "radius": 2.2 * PX_PER_UNIT,
				"arc": 360.0, "status": "candidate"}, ## Shield: Elyra stub.
		],
		"ultimate": {"id": &"cinder_sovereign", "name": "Eclipse Requiem: Cinder Sovereign",
			"status": "candidate"},
	},
	{
		"id": &"scythe", "name": "Scythe", "element": "Void",
		"unlock_chapter": 4, "status": "candidate",
		"edge": Color(0.25, 0.2, 0.55), ## Void indigo-black edge, white rim.
		"basic": {"mults": [1.10, 1.20, 1.70], "step_time": 0.48,
			"radius": 124.0, "arc": 200.0}, ## 3 hits / 1.45 s, 200° arcs.
		"skills": [
			{"id": &"umbral_lance", "name": "Umbral Lance", "hits": 1,
				"mult": 3.00, "cooldown": 12.0, "radius": 220.0, "arc": 24.0,
				"status": "candidate"}, ## Pierce + mark: mark stubbed.
			{"id": &"reapers_toll", "name": "Reaper's Toll", "hits": 1,
				"mult": 1.80, "cooldown": 9.0, "radius": 2.6 * PX_PER_UNIT,
				"arc": 360.0, "status": "candidate"}, ## Marked +50%: stubbed.
			{"id": &"grave_orbit", "name": "Grave Orbit", "hits": 4,
				"mult": 0.45, "cooldown": 11.0, "radius": 2.4 * PX_PER_UNIT,
				"arc": 360.0, "status": "candidate"}, ## Orbit-while-walking: stubbed.
		],
		"ultimate": {"id": &"pale_harvest", "name": "Eclipse Requiem: Pale Harvest",
			"status": "candidate"},
	},
]

var current_form: int = Form.DUAL
## Canon unlocks: Gate 1A has Dual only; Form button hidden until Ch.2.
var unlocked_forms: Array[int] = [Form.DUAL]
## Skills unlocked per form (S1 on form unlock; S2/S3 by crystal milestones).
var unlocked_skill_count: Array[int] = [1, 1, 1]
var ultimates_unlocked := false ## Ch.8 Eclipse Requiem memory.
## Debug/QA only: exercise candidate kits before their chapters. Never set
## by normal play; integrator/autotest may set it explicitly.
var debug_unlock_all := false

var facing := Vector2.RIGHT ## Kept in sync by Elyra each tick.
var morph_left := 0.0
var switch_cooldown_left := 0.0
var ult_gauge := 0.0
var ult_left := 0.0
var basic_step := 0
var basic_cooldown := 0.0
var mark_left := 0.0 ## Scythe mark stub timer.

var _morph_from: int = Form.DUAL
var _morph_from_positions: Array[Vector2] = []
var _cooldowns: Dictionary = {} ## "form:slot" -> seconds left. Persists
## across forms and keeps ticking while another form is active (§27.1).
var _basic_idle_left := 0.0
var _orbit_angle := 0.0
var _swing_left := 0.0
var _swing_time := 0.22
var _swing_arc := 100.0
var _swing_is_skill := false
var _time := 0.0


func _init() -> void:
	z_index = 1 ## Shards are a separate layer above the body (§26), laid out
	## to avoid covering face/core.


# ---------------------------------------------------------------------------
# Queries
# ---------------------------------------------------------------------------

func form_data(form: int = -1) -> Dictionary:
	return FORMS[current_form if form < 0 else form]


func is_form_unlocked(form: int) -> bool:
	return debug_unlock_all or form in unlocked_forms


func is_skill_unlocked(form: int, slot: int) -> bool:
	return debug_unlock_all or slot < unlocked_skill_count[form]


func is_morphing() -> bool:
	return morph_left > 0.0


func is_ultimate_active() -> bool:
	return ult_left > 0.0


func damage_multiplier() -> float:
	return ULT_DAMAGE_MULT if is_ultimate_active() else 1.0


func skill_cooldown_left(form: int, slot: int) -> float:
	return float(_cooldowns.get("%d:%d" % [form, slot], 0.0))


func set_skill_cooldown(form: int, slot: int, seconds: float) -> void:
	_cooldowns["%d:%d" % [form, slot]] = maxf(0.0, seconds)


func add_ult_gauge(amount: float) -> void:
	var before := ult_gauge
	ult_gauge = clampf(ult_gauge + amount, 0.0, ULT_GAUGE_MAX)
	if ult_gauge != before:
		gauge_changed.emit(ult_gauge, ULT_GAUGE_MAX)


# ---------------------------------------------------------------------------
# Simulation tick (60 Hz, driven by Elyra)
# ---------------------------------------------------------------------------

func tick(delta: float) -> void:
	_time += delta
	# Cooldowns persist across forms and never pause on switch (§27.1).
	# Ultimate doubles cooldown speed (§27.3).
	var cd_rate := 2.0 if is_ultimate_active() else 1.0
	for key: String in _cooldowns.keys():
		_cooldowns[key] = maxf(0.0, float(_cooldowns[key]) - delta * cd_rate)
	basic_cooldown = maxf(0.0, basic_cooldown - delta * cd_rate)
	switch_cooldown_left = maxf(0.0, switch_cooldown_left - delta)
	mark_left = maxf(0.0, mark_left - delta)
	if morph_left > 0.0:
		morph_left = maxf(0.0, morph_left - delta)
		if morph_left <= 0.0:
			morph_finished.emit(current_form)
	if ult_left > 0.0:
		ult_left = maxf(0.0, ult_left - delta)
		if ult_left <= 0.0:
			ultimate_ended.emit(current_form)
	if basic_step > 0:
		_basic_idle_left -= delta
		if _basic_idle_left <= 0.0:
			basic_step = 0


func _process(delta: float) -> void:
	_orbit_angle += delta * 2.2
	_swing_left = maxf(0.0, _swing_left - delta)
	queue_redraw()


# ---------------------------------------------------------------------------
# Actions. Each returns true only if it actually fired, so Elyra's input
# buffer can keep a press alive (200 ms) until it can be consumed.
# ---------------------------------------------------------------------------

## Cycle to the next unlocked form. Morph 0.35 s, switch cooldown 1.0 s,
## no i-frames, cancels basic recovery only (§27.1). Denied while the
## ultimate locks the form, while morphing, or on switch cooldown.
func try_switch() -> bool:
	if is_ultimate_active():
		switch_denied.emit("ultimate locks form")
		return false
	if is_morphing() or switch_cooldown_left > 0.0:
		return false
	var next := current_form
	for i in FORMS.size():
		next = (next + 1) % FORMS.size()
		if is_form_unlocked(next):
			break
	if next == current_form:
		switch_denied.emit("only one form unlocked")
		return false
	_morph_from = current_form
	_morph_from_positions = shard_positions()
	current_form = next
	basic_step = 0
	basic_cooldown = 0.0 ## Switching cancels basic recovery only.
	morph_left = MORPH_TIME
	switch_cooldown_left = SWITCH_COOLDOWN
	morph_started.emit(_morph_from, current_form)
	form_changed.emit(current_form)
	return true


func try_basic() -> bool:
	if basic_cooldown > 0.0 or is_morphing():
		return false
	var basic: Dictionary = form_data()["basic"]
	var mults: Array = basic["mults"]
	var mult := float(mults[basic_step % mults.size()])
	basic_step = (basic_step + 1) % mults.size()
	_basic_idle_left = BASIC_RESET_TIME
	basic_cooldown = float(basic["step_time"])
	_start_swing(0.22, float(basic["arc"]), false)
	strike_requested.emit(false, float(basic["radius"]), float(basic["arc"]),
		ATTACK_POWER * mult * damage_multiplier(), &"basic")
	add_ult_gauge(4.0)
	return true


func try_skill(slot: int) -> bool:
	if is_morphing() or slot < 0 or slot > 2:
		return false
	if not is_skill_unlocked(current_form, slot):
		return false
	if skill_cooldown_left(current_form, slot) > 0.0:
		return false
	var skill: Dictionary = form_data()["skills"][slot]
	set_skill_cooldown(current_form, slot, float(skill["cooldown"]))
	var mult := float(skill["mult"])
	# Scythe mark stub (candidate): Umbral Lance marks, Reaper's Toll
	# consumes the mark for +50% (Pale Harvest stops consuming — stubbed
	# as: no consume while ultimate is active).
	if skill["id"] == &"umbral_lance":
		mark_left = 6.0
	elif skill["id"] == &"reapers_toll" and mark_left > 0.0:
		mult *= 1.5
		if not is_ultimate_active():
			mark_left = 0.0
	_start_swing(0.38, float(skill["arc"]), true)
	for hit in int(skill["hits"]):
		strike_requested.emit(true, float(skill["radius"]), float(skill["arc"]),
			ATTACK_POWER * mult * damage_multiplier(), skill["id"])
	skill_used.emit(current_form, slot, skill["id"])
	add_ult_gauge(6.0)
	return true


## Activate the current form's ultimate. Returns the self-damage Elyra must
## apply with a 1 HP floor, or -1.0 if it cannot fire. Locks the form for
## ULT_DURATION; burst strike is emitted here.
func try_ultimate(max_hp: float) -> float:
	if not (ultimates_unlocked or debug_unlock_all):
		return -1.0
	if is_ultimate_active() or is_morphing() or ult_gauge < ULT_GAUGE_MAX:
		return -1.0
	ult_gauge = 0.0
	gauge_changed.emit(ult_gauge, ULT_GAUGE_MAX)
	ult_left = ULT_DURATION
	var basic: Dictionary = form_data()["basic"]
	_start_swing(0.5, 360.0, true)
	strike_requested.emit(true, float(basic["radius"]) * 1.6, 360.0,
		ATTACK_POWER * ULT_BURST_MULT, form_data()["ultimate"]["id"])
	var self_damage := max_hp * ULT_SELF_DAMAGE_FRACTION
	ultimate_started.emit(current_form, self_damage)
	return self_damage


## Dash cancels basic recovery (never skill startup — skills here are
## instant-emit, so there is no startup state to protect yet).
func cancel_basic_recovery() -> void:
	basic_cooldown = 0.0


func reset_for_respawn() -> void:
	morph_left = 0.0
	switch_cooldown_left = 0.0
	ult_left = 0.0
	basic_step = 0
	basic_cooldown = 0.0
	mark_left = 0.0
	# Skill cooldowns and ult gauge persist through death (separate pools).


func _start_swing(duration: float, arc_degrees: float, is_skill: bool) -> void:
	_swing_time = duration
	_swing_left = duration
	_swing_arc = arc_degrees
	_swing_is_skill = is_skill


# ---------------------------------------------------------------------------
# Shard layout — 12 discrete shards, visible gaps, never solid (§32).
# Positions are local to Elyra (foot pivot origin, body centre ≈ (0,-38)).
# ---------------------------------------------------------------------------

func shard_positions() -> Array[Vector2]:
	var target := _layout(current_form)
	if is_morphing() and _morph_from_positions.size() == SHARD_COUNT:
		# Visibly forming: each shard travels from the old arrangement,
		# detouring out to the orbit ring, staggered, then locks in.
		var t := 1.0 - morph_left / MORPH_TIME
		var out: Array[Vector2] = []
		for i in SHARD_COUNT:
			var local_t := clampf((t - float(i) * 0.03) / 0.67, 0.0, 1.0)
			var eased := local_t * local_t * (3.0 - 2.0 * local_t)
			var orbit := _orbit_position(i)
			var mid := _morph_from_positions[i].lerp(orbit, 0.85)
			var p := mid.lerp(target[i], eased) if eased > 0.0 else _morph_from_positions[i].lerp(mid, clampf(t * 3.0, 0.0, 1.0))
			out.append(p)
		return out
	return target


func _orbit_position(i: int) -> Vector2:
	var angle := _orbit_angle + float(i) * TAU / float(SHARD_COUNT)
	# Ellipse around the torso, wide enough to clear face (y≈-56) and core.
	return Vector2(cos(angle) * 40.0, -36.0 + sin(angle) * 15.0)


func _layout(form: int) -> Array[Vector2]:
	var fwd := facing.normalized() if facing.length() > 0.01 else Vector2.RIGHT
	var side := Vector2(-fwd.y, fwd.x)
	# Swing sweep: rotate the whole arrangement around the hand anchor and
	# push it outward mid-swing, so segments fan/lag instead of reading as
	# one rigid prop (§32.3).
	var swing_t := 0.0
	if _swing_left > 0.0:
		swing_t = 1.0 - _swing_left / _swing_time
	var sweep := deg_to_rad(minf(_swing_arc, 200.0)) * (swing_t - 0.5) if _swing_left > 0.0 else 0.0
	var reach := 1.0 + (0.35 * sin(swing_t * PI) if _swing_left > 0.0 else 0.0)
	var anchor := Vector2(0.0, -36.0)
	var pts: Array[Vector2] = []
	match form:
		Form.DUAL:
			# Two short arrangements of 4 separated segments at her hands
			# (§32.4) + 4 reserve shards still orbiting her.
			for hand in [-1.0, 1.0]:
				for i in 4:
					pts.append(anchor + side * hand * 20.0
						+ fwd * (8.0 + float(i) * 14.0) * reach
						+ side * hand * float(i) * 2.5)
			for i in 4:
				pts.append(_orbit_position(i * 3))
		Form.SWORD:
			# One long segmented arrangement: 8 blade segments with gaps,
			# 2 crossguard-cluster shards, 2 floating grip shards behind
			# the hand — a telekinetic grip, never a physical hilt (§32.4).
			for i in 8:
				pts.append(anchor + side * 14.0 + fwd * (10.0 + float(i) * 13.0) * reach)
			pts.append(anchor + side * 14.0 + side * 13.0 + fwd * 4.0)
			pts.append(anchor + side * 14.0 - side * 13.0 + fwd * 4.0)
			pts.append(anchor + side * 14.0 - fwd * 10.0)
			pts.append(anchor + side * 14.0 - fwd * 23.0)
		Form.SCYTHE:
			# Segmented shard shaft (6, gapped — never a pole) + crescent
			# of 6 overlapping-but-separated segments (§32.4).
			var shaft_dir := (fwd * 0.8 + side * 0.6).normalized()
			var shaft_side := Vector2(-shaft_dir.y, shaft_dir.x)
			for i in 6:
				pts.append(anchor + shaft_dir * (-14.0 + float(i) * 15.0) * reach)
			var tip: Vector2 = pts[5]
			for i in 6:
				var a := -0.4 + float(i) * 0.42
				pts.append(tip + (shaft_side * cos(a) + shaft_dir * sin(a)) * (16.0 + float(i) * 11.0) * reach)
	# Apply swing rotation + a slight per-shard lag/fan in motion.
	var out: Array[Vector2] = []
	for i in pts.size():
		var lag := sweep * (0.82 + 0.03 * float(i))
		out.append(anchor + (pts[i] - anchor).rotated(lag))
	# Ultimate: shard wings — reserve/orbit shards flare wider and higher.
	if is_ultimate_active():
		for i in out.size():
			out[i] += Vector2(signf(out[i].x) * 6.0, -4.0 - float(i % 3) * 2.0)
	return out


func _draw() -> void:
	var positions := shard_positions()
	var data := form_data()
	# White shards always (§26); element colour is edge-light only, and
	# Sword idle is white — Ember glow appears on skills/ult only (§27.3).
	var edge: Color = data["edge"]
	if current_form == Form.SWORD and not (_swing_is_skill and _swing_left > 0.0) and not is_ultimate_active():
		edge = Color(0.82, 0.84, 0.9)
	var fwd := facing.normalized() if facing.length() > 0.01 else Vector2.RIGHT
	for i in positions.size():
		var p := positions[i]
		# Orient each shard along the arrangement's local direction.
		var dir := fwd
		if i + 1 < positions.size():
			var to_next := positions[i + 1] - p
			if to_next.length() > 4.0 and to_next.length() < 40.0:
				dir = to_next.normalized()
		var bob := sin(_time * 3.0 + float(i) * 1.7) * 1.2
		p.y += bob
		var length := 9.5 if i % 3 != 0 else 11.0
		var width := 4.2
		var perp := Vector2(-dir.y, dir.x)
		# Discrete elongated diamond — gaps between neighbours stay visible
		# because segment length (9.5–11) < spacing (13–15) in every layout.
		var points := PackedVector2Array([
			p + dir * length * 0.5,
			p + perp * width * 0.5,
			p - dir * length * 0.5,
			p - perp * width * 0.5,
		])
		draw_colored_polygon(points, Color(0.97, 0.98, 1.0))
		draw_polyline(PackedVector2Array([points[0], points[1], points[2], points[3], points[0]]),
			edge, 1.4)
		# Bright core facet so shards read white, never corruption purple.
		draw_line(p - dir * length * 0.28, p + dir * length * 0.28,
			Color(1.0, 1.0, 1.0), 1.6)
