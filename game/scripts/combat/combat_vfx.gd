class_name CombatVfx
extends Node2D
## Eclipsia combat VFX (Q5 particles/lights/shaders + Q9 signature
## hue/contrast). Candidate, pending independent QC + visual/device proof.
##
## Owns ONLY presentation: pooled particle emitters, pooled PointLight2D,
## shard-trail ribbons, corruption pools and danger-telegraph discs.
## No damage, no timing authority: combat calls in on confirmed events
## (hit tick, telegraph start/lock, pool placed) and drives progress.
## ADAPT reference only (2D): scene + canvas shaders deleted 2026-12-27;
## timing/cue logic salvages into GPUParticles3D/meshes/spatial shaders.
## Lead integrates in the world at
## the ground-decal band (telegraphs above floor, below actors; sparks
## use a higher relative z), then call the spawn_* API below. Nothing
## here touches main/elyra/enemy scenes.
##
## Budgets (performance-and-packages.md + ticket perf cap, binding):
## <=300 live particles HARD cap (ult/boss bursts included; stricter
## than the canon 500 absolute ceiling), <=100 per emitter, <=12
## additive glows, PointLight2D pool <=8 with shadows always off.
## Z-order inside this node: corruption -2 < sparks/trails/rings 3 <
## telegraph disc 4 < lights 5, so decorative VFX never covers a
## telegraph boundary (arena TelegraphDirector at z 5 sits above all).
## Ambient/corruption motes live inside the same cap and are suppressed
## first; telegraph discs are shader polygons (0 particles) and are
## never cut at any quality tier.
##
## Colour law (canon): Elyra's crystals/sparks are WHITE core + element
## edge; corruption is purple/black wrong-growth; RED IS DANGER ONLY
## (telegraph + critical pulse), never a player effect. Q9 checks in
## validate_signature() pin hue windows + luminance contrast so the
## three signatures cannot drift into each other.
##
## Backend: GL Compatibility on mobile -> CPUParticles2D by default
## (AUTO). GPUParticles2D is used only when AUTO sees a non-Compatibility
## renderer off mobile, or when forced. Same API either way.

signal budget_denied(kind: int, requested: int, granted: int)
signal light_denied(requested_priority: int)

enum Backend { AUTO, GPU, CPU }
enum Kind { HIT, TRAIL_STAMP, CORRUPTION_MOTE, BURST, HEAL }
enum Tier { LIGHT, SKILL, HEAVY, KILL }

const STATUS := "candidate"
const MAX_PARTICLES_NORMAL := 300
const MAX_PARTICLES_BURST := 300 ## Hard cap: bursts share the 300 budget.
const MAX_PARTICLES_TOTAL := 300 ## Compat alias (arena/test API).
const MAX_PER_EMITTER := 100
const MAX_ADDITIVE_GLOWS := 12
const MAX_LIGHTS_HARD := 8
const MAX_EMITTERS_PER_KIND := 24
const MAX_TRAIL_POINTS := 28
const MAX_RINGS := 8 ## Pooled hit rings (heavy/kill/crit shape tell).
const TRAIL_SAMPLE_SECONDS := 1.0 / 60.0 ## Fixed sim-tick cadence, not render rate.
const TRAIL_MIN_STEP_PX := 6.0

## Q9 signature palette. White crystal: near-zero saturation, max value.
const COL_CRYSTAL_CORE := Color(1.0, 1.0, 1.0)
const COL_CRYSTAL_EDGE := Color(0.92, 0.95, 1.0)
## Corruption: saturated purple, low value (dark wrong-growth).
const COL_CORRUPTION_DEEP := Color(0.10, 0.03, 0.22)
const COL_CORRUPTION_RIM := Color(0.48, 0.16, 0.85)
const COL_CORRUPTION_EYE := Color(0.78, 0.45, 1.0)
## Danger: saturated red. Used by telegraph/critical only, nowhere else.
const COL_DANGER_FILL := Color(0.85, 0.10, 0.20)
const COL_DANGER_RIM := Color(1.0, 0.30, 0.32)
const COL_SANCTUARY_GOLD := Color(1.0, 0.82, 0.42)


@export var backend: Backend = Backend.AUTO
@export_range(1, MAX_LIGHTS_HARD) var max_lights: int = 8
## 0 low / 1 medium / 2 high. Cuts ambient -> debris -> halo -> sparks;
## telegraphs and danger rim are never cut.
@export_range(0, 2) var quality_tier: int = 2
@export var reduced_flash: bool = false
@export var prewarm: bool = true

var _use_cpu: bool = true
var _live_particles: int = 0
var _peak_particles: int = 0
var _denied_total: int = 0
var _time: float = 0.0
var _next_handle: int = 1
var _diamond_texture: Texture2D
var _white_texture: Texture2D ## Ground polygons need a texture or UV does not interpolate (capture-verified).
var _light_texture: Texture2D
var _pools: Dictionary = {} ## Kind -> Array[Node2D] idle emitters.
var _active: Array[Dictionary] = [] ## Reserved one-shot/continuous emitters.
var _light_pool: Array[PointLight2D] = []
var _lights_active: Array[Dictionary] = []
var _trails: Dictionary = {} ## handle -> Dictionary (Line2D ribbon).
var _ground: Dictionary = {} ## handle -> Dictionary (pool/telegraph).
var _crowd_suppression: float = 0.0 ## 0 none .. 1 max crowd.
var _initialized: bool = false
var _rings: Array[Dictionary] = [] ## Active hit rings (Line2D circles).
var _last_emitter: Node2D = null ## Set by _spawn_particles on success.
## Compat (arena/test API): reduced motion also cuts flash.
var reduced_motion: bool = false:
	set(value):
		reduced_motion = value
		if value:
			reduced_flash = true


func _ready() -> void:
	_ensure_initialized()
	if "--combat-vfx-selftest" in OS.get_cmdline_user_args():
		_run_selftest()


## Idempotent: safe pre-tree (tests call _ready()/spawn APIs directly)
## and on tree entry; pools/lights are parented immediately so nothing
## leaks as orphans and first in-tree use never allocates.
func _ensure_initialized() -> void:
	if _initialized:
		return
	_initialized = true
	_use_cpu = _resolve_cpu_backend()
	_diamond_texture = _make_diamond_texture()
	var white := Image.create(256, 256, false, Image.FORMAT_RGBA8)
	white.fill(Color.WHITE)
	_white_texture = ImageTexture.create_from_image(white)
	_light_texture = _make_light_texture()
	for kind: int in Kind.values():
		_pools[kind] = []
	if prewarm:
		# Resident at load so first skill/ult never allocates or compiles.
		for i: int in 8:
			_pools[Kind.HIT].append(_make_emitter(Kind.HIT))
		for i: int in 4:
			_pools[Kind.TRAIL_STAMP].append(_make_emitter(Kind.TRAIL_STAMP))
		for i: int in 4:
			_pools[Kind.CORRUPTION_MOTE].append(_make_emitter(Kind.CORRUPTION_MOTE))
		for i: int in 2:
			_pools[Kind.BURST].append(_make_emitter(Kind.BURST))
		for i: int in 2:
			_pools[Kind.HEAL].append(_make_emitter(Kind.HEAL))
	for i: int in max_lights:
		_light_pool.append(_make_light())


func _process(delta: float) -> void:
	if not is_finite(delta) or delta <= 0.0:
		return ## NaN delta would wedge every emitter in the 300 cap.
	_time += delta
	var i: int = _active.size() - 1
	while i >= 0:
		var entry: Dictionary = _active[i]
		if not bool(entry["continuous"]):
			entry["time_left"] = float(entry["time_left"]) - delta
			if float(entry["time_left"]) <= 0.0:
				_release_active(i)
		i -= 1
	i = _lights_active.size() - 1
	while i >= 0:
		var light_entry: Dictionary = _lights_active[i]
		light_entry["time_left"] = float(light_entry["time_left"]) - delta
		var light: PointLight2D = light_entry["light"]
		var total: float = maxf(float(light_entry["duration"]), 0.001)
		var frac: float = clampf(float(light_entry["time_left"]) / total, 0.0, 1.0)
		light.energy = float(light_entry["energy"]) * frac * frac
		if float(light_entry["time_left"]) <= 0.0:
			light.visible = false
			_light_pool.append(light)
			_lights_active.remove_at(i)
		i -= 1
	_update_trails(delta)
	_update_rings(delta)


# --- Public spawn API (lead calls these on confirmed combat events) -------

## Hit sparks at the confirmed contact point, thrown along the impact
## normal (directional, never a symmetric UI burst). Tier counts follow
## design-specs: light 6-12, skill 10-20, heavy 20-30, kill 30-44.
## Returns particles actually granted under the budget.
func spawn_hit_spark(at: Vector2, impact_normal: Vector2, tier: Tier = Tier.LIGHT,
		element: StringName = &"radiance") -> int:
	var counts: Array[int] = [10, 16, 26, 38]
	var speeds: Array[float] = [190.0, 240.0, 300.0, 340.0]
	var count: int = counts[tier]
	if tier == Tier.HEAVY or tier == Tier.KILL:
		flash_light(at, COL_CRYSTAL_CORE, 0.55, 150.0, 0.16, 2)
		spawn_hit_ring(at, 34.0 if tier == Tier.HEAVY else 52.0, element)
	# Element identity by motion, not colour alone (vfx-deep-merge):
	# Radiance straight outward, Ember flickers up, Void collapses
	# inward (thrown opposite the normal, hard damping), others arc.
	var dir: Vector2 = impact_normal
	var gravity := Vector2(0.0, 520.0)
	var spread := 52.0
	match element:
		&"radiance":
			gravity = Vector2.ZERO
			spread = 38.0
		&"ember":
			gravity = Vector2(0.0, -260.0)
			spread = 64.0
		&"void":
			dir = -impact_normal
			gravity = Vector2.ZERO
			spread = 30.0
	return _spawn_particles(Kind.HIT, at, dir, count, 0.34,
			speeds[tier], spread, gravity, COL_CRYSTAL_CORE,
			element_edge(element), 0.35, 0.75, false, 2)


## Block/shield deflect: flat fan sideways, white core, no red.
func spawn_block_fan(at: Vector2, facing: Vector2, element: StringName = &"radiance") -> int:
	var side: Vector2 = facing.orthogonal()
	var granted: int = _spawn_particles(Kind.HIT, at, side, 7, 0.26, 210.0,
			30.0, Vector2(0.0, 380.0), COL_CRYSTAL_CORE, element_edge(element),
			0.2, 0.42, false, 2)
	granted += _spawn_particles(Kind.HIT, at, -side, 7, 0.26, 210.0, 30.0,
			Vector2(0.0, 380.0), COL_CRYSTAL_CORE, element_edge(element),
			0.2, 0.42, false, 2)
	return granted


## Player hurt: inward red-edge shards at Elyra (danger red is allowed
## here as a damage tell; never telegraph fill on her body).
func spawn_player_hurt(at: Vector2) -> int:
	return _spawn_particles(Kind.HIT, at, Vector2.UP, 12, 0.3, 150.0, 150.0,
			Vector2(0.0, 260.0), COL_DANGER_RIM, COL_DANGER_FILL, 0.22, 0.45,
			false, 3)


## One trail stamp (dash/skill shard afterimage breakup). Prefer the
## ribbon API below for sustained trails; stamps are the cheap extra.
func spawn_shard_trail_stamp(at: Vector2, direction: Vector2,
		element: StringName = &"radiance") -> int:
	return _spawn_particles(Kind.TRAIL_STAMP, at, -direction, 4, 0.3, 60.0,
			36.0, Vector2.ZERO, COL_CRYSTAL_CORE, element_edge(element),
			0.3, 0.62, false, 1)


## Ultimate / boss signature burst. Priority 3 (never quality-cut),
## but still inside the hard 300 live-particle cap.
func spawn_burst(at: Vector2, element: StringName = &"radiance",
		count: int = 90) -> int:
	flash_light(at, element_edge(element), 0.9, 320.0, 0.35, 3)
	return _spawn_particles(Kind.BURST, at, Vector2.UP, count, 0.7, 380.0,
			180.0, Vector2(0.0, 300.0), COL_CRYSTAL_CORE, element_edge(element),
			0.3, 0.8, true, 3)


## Compat API (combat arena + test_combat_kit): element burst by kind.
## Counts stay inside the hard 300 cap via _spawn_particles budgeting.
func burst(kind: StringName, at: Vector2) -> int:
	_ensure_initialized()
	match kind:
		&"radiance":
			return spawn_hit_spark(at, Vector2.UP, Tier.SKILL, &"radiance")
		&"ember":
			return spawn_hit_spark(at, Vector2.UP, Tier.SKILL, &"ember")
		&"void":
			return spawn_hit_spark(at, Vector2.UP, Tier.SKILL, &"void")
		&"ultimate":
			return spawn_burst(at, &"radiance", 64)
		_:
			return spawn_hit_spark(at, Vector2.UP, Tier.LIGHT, &"radiance")


## Compat API: skill id -> element burst (white core always; unknown
## skills fall back to white radiance shards, never corruption/red).
func burst_for_skill(skill_id: StringName, at: Vector2) -> int:
	match skill_id:
		&"dawnbrand_arc", &"twinfall_cross", &"radiant_waltz", \
		&"phantom_blade":
			return burst(&"radiance", at)
		&"cinder_halo", &"emberfall_cleave", &"forgeheart_aegis", \
		&"forgeheart_burst":
			return burst(&"ember", at)
		&"umbral_lance", &"reapers_toll", &"grave_orbit", \
		&"mark_explosion":
			return burst(&"void", at)
		&"twin_seraphim", &"cinder_sovereign", &"pale_harvest":
			return burst(&"ultimate", at)
		_:
			return burst(&"shard_white", at)


## Worst-case live-particle budget this node will ever reserve.
func total_particle_budget() -> int:
	return MAX_PARTICLES_TOTAL


## Expanding hit ring: shape tell for heavy/kill/crit (vfx-deep-merge).
## One pooled Line2D circle, 0 particles. Returns false at ring cap.
func spawn_hit_ring(at: Vector2, radius_px: float,
		element: StringName = &"radiance") -> bool:
	_ensure_initialized()
	if _rings.size() >= MAX_RINGS:
		return false
	var line := Line2D.new()
	line.width = 5.0 / maxf(radius_px * 0.35, 1.0) ## ~5 px world at spawn.
	line.z_index = 3
	line.default_color = Color(
			element_edge(element).lerp(COL_CRYSTAL_CORE, 0.55),
			0.5 if reduced_flash else 1.0)
	var points := PackedVector2Array()
	for i: int in 33:
		var a: float = TAU * float(i) / 32.0
		points.append(Vector2(cos(a), sin(a) * 0.55)) ## Iso squash.
	line.points = points
	line.position = at
	line.scale = Vector2.ONE * radius_px * 0.35
	add_child(line)
	_rings.append({"line": line, "radius": radius_px, "age": 0.0,
			"life": 0.28})
	return true


func _update_rings(delta: float) -> void:
	var i: int = _rings.size() - 1
	while i >= 0:
		var ring: Dictionary = _rings[i]
		ring["age"] = float(ring["age"]) + delta
		var frac: float = clampf(float(ring["age"]) / float(ring["life"]),
				0.0, 1.0)
		var line: Line2D = ring["line"]
		var r: float = float(ring["radius"]) * lerpf(0.35, 1.0, frac)
		line.scale = Vector2.ONE * r
		line.width = lerpf(5.0, 2.0, frac) / maxf(r, 1.0) ## World ~5->2 px.
		line.modulate.a = 1.0 - frac
		if frac >= 1.0:
			line.queue_free()
			_rings.remove_at(i)
		i -= 1


## Sanctuary/heal gold motes rising. Ambient priority: suppressed first.
func spawn_heal_motes(at: Vector2, count: int = 14) -> int:
	return _spawn_particles(Kind.HEAL, at, Vector2.UP, count, 0.9, 55.0,
			40.0, Vector2(0.0, -70.0), COL_SANCTUARY_GOLD, COL_CRYSTAL_CORE,
			0.2, 0.42, false, 0)


## Corruption pool: shader disc (irregular tendril edge, eye-specks)
## plus dull rising motes inside the particle cap. Returns a handle
## for set_corruption_cleanse()/remove_ground(), or -1 on bad radius.
## Radius is the gameplay radius; the shader rim sits inside it.
func spawn_corruption_pool(at: Vector2, radius: float, seed_value: int = 1) -> int:
	if radius <= 0.0:
		return -1
	var poly: Polygon2D = _make_ground_polygon(at, radius, true, seed_value)
	var mat: ShaderMaterial = ShaderMaterial.new()
	## canvas shader deleted 2026-12-27; spatial re-author owed.
	mat.set_shader_parameter("seed", float(absi(seed_value) % 64) + 0.5)
	mat.set_shader_parameter("pulse_amount", 0.35 if reduced_flash else 1.0)
	mat.set_shader_parameter("cleanse", 0.0)
	poly.material = mat
	poly.z_index = -2
	add_child(poly)
	var mote_count: int = clampi(int(radius / 7.0), 6, 28)
	var granted: int = _spawn_particles(Kind.CORRUPTION_MOTE, at, Vector2.UP,
			mote_count, 1.6, 34.0, 55.0, Vector2(0.0, -46.0),
			COL_CORRUPTION_RIM, COL_CORRUPTION_DEEP, 0.35, 0.8, false, 0, true)
	var handle: int = _next_handle
	_next_handle += 1
	_ground[handle] = {"node": poly, "material": mat, "kind": &"corruption",
			"radius": radius, "motes": granted,
			"mote_emitter": _last_emitter if granted > 0 else null}
	return handle


## Danger telegraph disc at the TRUE strike radius (drawn = hit area).
## Combat drives set_telegraph_progress() from windup ticks; this node
## never advances progress from render time. 0 particles, never cut.
func spawn_danger_telegraph(at: Vector2, radius: float) -> int:
	if radius <= 0.0:
		return -1
	var poly: Polygon2D = _make_ground_polygon(at, radius, false, 0)
	var mat: ShaderMaterial = ShaderMaterial.new()
	## canvas shader deleted 2026-12-27; spatial re-author owed.
	mat.set_shader_parameter("progress", 0.0)
	mat.set_shader_parameter("pulse_amount", 0.3 if reduced_flash else 1.0)
	poly.material = mat
	poly.z_index = 4 ## Above decorative VFX, below arena director (z 5).
	add_child(poly)
	var handle: int = _next_handle
	_next_handle += 1
	_ground[handle] = {"node": poly, "material": mat, "kind": &"telegraph",
			"radius": radius, "motes": 0}
	return handle


func set_telegraph_progress(handle: int, progress: float) -> void:
	var entry: Dictionary = _ground.get(handle, {})
	if entry.is_empty() or entry["kind"] != &"telegraph":
		return
	(entry["material"] as ShaderMaterial).set_shader_parameter(
			"progress", clampf(progress, 0.0, 1.0))


func set_corruption_cleanse(handle: int, cleanse: float) -> void:
	var entry: Dictionary = _ground.get(handle, {})
	if entry.is_empty() or entry["kind"] != &"corruption":
		return
	(entry["material"] as ShaderMaterial).set_shader_parameter(
			"cleanse", clampf(cleanse, 0.0, 1.0))


## Remove a pool/telegraph and free its mote reservation immediately.
func remove_ground(handle: int) -> void:
	var entry: Dictionary = _ground.get(handle, {})
	if entry.is_empty():
		return
	_ground.erase(handle)
	(entry["node"] as Node).queue_free()
	var mote_emitter: Variant = entry.get("mote_emitter")
	if mote_emitter != null:
		_release_emitter(mote_emitter as Node2D)


# --- Shard trail ribbon -----------------------------------------------------

## Begin a white-crystal trail ribbon. Sample with update_shard_trail()
## from the 60 Hz sim tick; end_shard_trail() fades it out. Dash/skill/
## ult only (no idle trails, canon).
func begin_shard_trail(element: StringName = &"radiance", width_px: float = 14.0) -> int:
	var line: Line2D = Line2D.new()
	line.top_level = true ## Points are world coords; lead transform-safe.
	line.width = width_px
	line.z_index = 3 ## Below telegraph disc (4): never covers boundary.
	line.joint_mode = Line2D.LINE_JOINT_ROUND
	line.begin_cap_mode = Line2D.LINE_CAP_ROUND
	line.end_cap_mode = Line2D.LINE_CAP_ROUND
	var curve: Curve = Curve.new()
	curve.add_point(Vector2(0.0, 0.08))
	curve.add_point(Vector2(1.0, 1.0))
	line.width_curve = curve
	var gradient: Gradient = Gradient.new()
	var edge: Color = element_edge(element)
	gradient.set_color(0, Color(edge, 0.0))
	gradient.set_color(1, Color(COL_CRYSTAL_CORE, 0.95))
	line.gradient = gradient
	var mat: ShaderMaterial = ShaderMaterial.new()
	## canvas shader deleted 2026-12-27; spatial re-author owed.
	mat.set_shader_parameter("edge_color", edge)
	line.material = mat
	# Stretched white texture so shader UV interpolates (0 tail -> 1
	# head, 0..1 across); without a texture Line2D UV is all zero and
	# the facet/across terms collapse (capture-verified dull trail).
	line.texture = _white_texture
	line.texture_mode = Line2D.LINE_TEXTURE_STRETCH
	add_child(line)
	var handle: int = _next_handle
	_next_handle += 1
	_trails[handle] = {"line": line, "fading": false, "fade_left": 0.0,
			"last_sample": -1.0, "last_pos": Vector2.INF}
	return handle


func update_shard_trail(handle: int, at: Vector2) -> void:
	var entry: Dictionary = _trails.get(handle, {})
	if entry.is_empty() or bool(entry["fading"]):
		return
	var line: Line2D = entry["line"]
	var last_pos: Vector2 = entry["last_pos"]
	if line.get_point_count() > 0 and _time - float(entry["last_sample"]) < TRAIL_SAMPLE_SECONDS \
			and last_pos.distance_to(at) < TRAIL_MIN_STEP_PX:
		return
	entry["last_sample"] = _time
	entry["last_pos"] = at
	line.add_point(at)
	while line.get_point_count() > MAX_TRAIL_POINTS:
		line.remove_point(0)


func end_shard_trail(handle: int) -> void:
	var entry: Dictionary = _trails.get(handle, {})
	if entry.is_empty():
		return
	entry["fading"] = true
	entry["fade_left"] = 0.18


# --- Lights -----------------------------------------------------------------

## Pooled PointLight2D flash. Shadows always off. Returns false when the
## light budget is full and no lower-priority light can be preempted;
## callers must not depend on a light for gameplay readability.
## Note for lead: lights read best over a darkened CanvasModulate; with
## none they still add, but verify in scene (visual NOT RUN here).
func flash_light(at: Vector2, color: Color, energy: float, radius_px: float,
		duration: float, priority: int = 1) -> bool:
	if _lights_active.size() >= mini(max_lights, MAX_LIGHTS_HARD):
		var worst: int = -1
		var worst_priority: int = priority
		for i: int in _lights_active.size():
			if int(_lights_active[i]["priority"]) < worst_priority:
				worst_priority = int(_lights_active[i]["priority"])
				worst = i
		if worst < 0:
			light_denied.emit(priority)
			return false
		var stolen: PointLight2D = _lights_active[worst]["light"]
		stolen.visible = false
		_light_pool.append(stolen)
		_lights_active.remove_at(worst)
	if _light_pool.is_empty():
		light_denied.emit(priority)
		return false
	var light: PointLight2D = _light_pool.pop_back()
	light.position = at
	light.color = color
	light.texture_scale = clampf(radius_px / 64.0, 0.25, 8.0)
	light.visible = true
	var scaled_energy: float = energy * (0.5 if reduced_flash else 1.0)
	light.energy = scaled_energy
	_lights_active.append({"light": light, "time_left": duration,
			"duration": duration, "energy": scaled_energy, "priority": priority})
	return true


# --- Budget / quality controls ----------------------------------------------

## Crowd suppression 0..1 (max enemies + telegraphs): decorative counts
## shrink before anything gameplay-readable is touched.
func set_crowd_suppression(value: float) -> void:
	_crowd_suppression = clampf(value, 0.0, 1.0)


func set_quality_tier(tier: int) -> void:
	quality_tier = clampi(tier, 0, 2)


func set_reduced_flash(enabled: bool) -> void:
	reduced_flash = enabled


func live_particle_count() -> int:
	return _live_particles


func stats() -> Dictionary:
	return {
		"live_particles": _live_particles,
		"peak_particles": _peak_particles,
		"cap_normal": MAX_PARTICLES_NORMAL,
		"cap_burst": MAX_PARTICLES_BURST,
		"active_emitters": _active.size(),
		"active_lights": _lights_active.size(),
		"max_lights": mini(max_lights, MAX_LIGHTS_HARD),
		"active_trails": _trails.size(),
		"active_ground": _ground.size(),
		"denied_total": _denied_total,
		"backend_cpu": _use_cpu,
		"quality_tier": quality_tier,
	}


## Scene change / death / disable: everything returns to rest, no
## reservation or light leaks into the next area.
func clear_all() -> void:
	for i: int in range(_active.size() - 1, -1, -1):
		_release_active(i)
	for entry: Dictionary in _lights_active:
		(entry["light"] as PointLight2D).visible = false
		_light_pool.append(entry["light"])
	_lights_active.clear()
	for handle: int in _trails.keys():
		(_trails[handle]["line"] as Node).queue_free()
	_trails.clear()
	for handle: int in _ground.keys():
		(_ground[handle]["node"] as Node).queue_free()
	_ground.clear()
	for ring: Dictionary in _rings:
		(ring["line"] as Node).queue_free()
	_rings.clear()
	_live_particles = 0


# --- Q9 signature hue/contrast ----------------------------------------------
# Shape+motion carry element identity too (vfx-deep-merge): Radiance rays
# outward, Ember upward flicker, Void inward collapse, corruption pooling
# tendrils. Hue windows below only stop colour drift; greyscale shape
# test is still owed in visual QC (NOT RUN).

## Element edge colour. Core is always white crystal; edge never enters
## the danger-red window and Void edge stays pale (high value, low
## saturation) so it cannot read as dark saturated corruption purple.
static func element_edge(element: StringName) -> Color:
	match element:
		&"radiance":
			return Color(1.0, 0.85, 0.45) ## Gold-white.
		&"ember":
			return Color(1.0, 0.52, 0.16) ## Orange, deliberately not red.
		&"void":
			return Color(0.86, 0.78, 1.0) ## Pale white-violet.
		&"frost":
			return Color(0.72, 1.0, 0.90)
		&"storm":
			return Color(0.98, 0.95, 0.62)
		&"verdance":
			return Color(0.62, 0.92, 0.45)
		&"tide":
			return Color(0.40, 0.85, 0.82)
		&"stone":
			return Color(0.78, 0.68, 0.52)
		_:
			return COL_CRYSTAL_EDGE


static func hue_distance(a: Color, b: Color) -> float:
	var d: float = absf(a.h - b.h)
	return minf(d, 1.0 - d)


static func relative_luminance(c: Color) -> float:
	var r: float = _linearise(c.r)
	var g: float = _linearise(c.g)
	var b: float = _linearise(c.b)
	return 0.2126 * r + 0.7152 * g + 0.0722 * b


static func contrast_ratio(a: Color, b: Color) -> float:
	var la: float = relative_luminance(a)
	var lb: float = relative_luminance(b)
	return (maxf(la, lb) + 0.05) / (minf(la, lb) + 0.05)


static func _linearise(v: float) -> float:
	return v / 12.92 if v <= 0.04045 else pow((v + 0.055) / 1.055, 2.4)


## True if a colour sits in the danger-red window (hue near 0, saturated).
static func is_danger_red(c: Color) -> bool:
	return hue_distance(c, Color(1.0, 0.0, 0.0)) < 0.045 and c.s > 0.55


## Q9 gate: returns {ok: bool, failures: Array[String]}. Lead/autotest
## can call CombatVfx.validate_signature() without instancing the node.
static func validate_signature() -> Dictionary:
	var failures: Array[String] = []
	if COL_CRYSTAL_CORE.s > 0.12 or COL_CRYSTAL_CORE.v < 0.9:
		failures.append("crystal core must be white (low saturation, high value)")
	if COL_CORRUPTION_RIM.h < 0.70 or COL_CORRUPTION_RIM.h > 0.88:
		failures.append("corruption rim hue outside purple window 0.70-0.88")
	if COL_CORRUPTION_RIM.s < 0.45 or COL_CORRUPTION_RIM.v > 0.9:
		failures.append("corruption rim must stay saturated and darker than crystal")
	if not is_danger_red(COL_DANGER_FILL) or not is_danger_red(COL_DANGER_RIM):
		failures.append("danger colours must sit in the red window")
	if hue_distance(COL_CORRUPTION_RIM, COL_DANGER_RIM) < 0.15:
		failures.append("corruption/danger hue separation < 0.15")
	if contrast_ratio(COL_CRYSTAL_CORE, COL_CORRUPTION_DEEP) < 4.5:
		failures.append("white crystal vs corruption-deep contrast < 4.5")
	if contrast_ratio(COL_CRYSTAL_CORE, COL_DANGER_FILL) < 3.0:
		failures.append("white crystal vs danger-fill contrast < 3.0")
	for element: StringName in [&"radiance", &"ember", &"void", &"frost",
			&"storm", &"verdance", &"tide", &"stone"]:
		var edge: Color = element_edge(element)
		if is_danger_red(edge):
			failures.append("element edge enters danger-red window: " + String(element))
		if hue_distance(edge, COL_CORRUPTION_RIM) < 0.06 and edge.v < 0.9 and edge.s > 0.4:
			failures.append("element edge reads as corruption purple: " + String(element))
	return {"ok": failures.is_empty(), "failures": failures}


# --- Internals ----------------------------------------------------------------

func _resolve_cpu_backend() -> bool:
	if backend == Backend.CPU:
		return true
	if backend == Backend.GPU:
		return false
	# AUTO: Compatibility renderer (Eclipsia mobile target) -> CPU
	# particles, the documented safe path; GPU only off that path.
	var method: String = String(ProjectSettings.get_setting(
			"rendering/renderer/rendering_method", "gl_compatibility"))
	return method == "gl_compatibility" or OS.has_feature("mobile")


func _quality_scale(priority: int) -> float:
	if priority >= 3:
		return 1.0 ## Danger/ult readability is never quality-cut.
	var base: float = [0.4, 0.7, 1.0][quality_tier]
	if priority == 0: ## Ambient first suppressed, then decorative.
		base *= 1.0 - 0.8 * _crowd_suppression
	elif priority == 1:
		base *= 1.0 - 0.5 * _crowd_suppression
	if reduced_flash and priority <= 1:
		base *= 0.7
	return base


func _spawn_particles(kind: Kind, at: Vector2, direction: Vector2, count: int,
		lifetime: float, speed: float, spread_deg: float, gravity: Vector2,
		core: Color, edge: Color, scale_min: float, scale_max: float,
		burst_allowed: bool, priority: int, continuous: bool = false) -> int:
	_ensure_initialized()
	_last_emitter = null
	# Additive glow cap (<=12): decorative additive emitters are denied
	# or steal the oldest lower-priority glow; corruption motes are
	# dull-blended and exempt. Priority 3 may always steal.
	if kind != Kind.CORRUPTION_MOTE and _active_additive_count() >= MAX_ADDITIVE_GLOWS:
		if priority < 2 or not _steal_oldest_additive(priority):
			_denied_total += count
			budget_denied.emit(kind, count, 0)
			return 0
	var wanted: int = clampi(int(round(float(count) * _quality_scale(priority))),
			0, MAX_PER_EMITTER)
	if wanted <= 0:
		return 0
	var cap: int = MAX_PARTICLES_BURST if burst_allowed else MAX_PARTICLES_NORMAL
	# High priority may reclaim budget from ambient/decorative emitters.
	while _live_particles + wanted > cap and priority >= 2:
		if not _steal_oldest_low_priority(priority):
			break
	var granted: int = mini(wanted, cap - _live_particles)
	if granted < wanted:
		_denied_total += wanted - granted
		budget_denied.emit(kind, wanted, maxi(granted, 0))
	if granted <= 0:
		return 0
	var emitter: Node2D = _acquire_emitter(kind, priority)
	if emitter == null:
		_denied_total += granted
		budget_denied.emit(kind, wanted, 0)
		return 0
	_configure_emitter(emitter, kind, granted, lifetime, speed, spread_deg,
			gravity, core, edge, scale_min, scale_max, continuous)
	emitter.position = at
	emitter.rotation = direction.angle() if direction.length_squared() > 0.001 else 0.0
	emitter.visible = true
	if emitter is GPUParticles2D:
		(emitter as GPUParticles2D).restart()
	else:
		(emitter as CPUParticles2D).restart()
	_last_emitter = emitter
	_live_particles += granted
	_peak_particles = maxi(_peak_particles, _live_particles)
	_active.append({"emitter": emitter, "kind": kind, "count": granted,
			"time_left": lifetime + 0.08, "priority": priority,
			"continuous": continuous})
	return granted


func _active_additive_count() -> int:
	var total: int = 0
	for entry: Dictionary in _active:
		if int(entry["kind"]) != Kind.CORRUPTION_MOTE:
			total += 1
	return total


func _steal_oldest_additive(priority: int) -> bool:
	for i: int in _active.size():
		if int(_active[i]["kind"]) != Kind.CORRUPTION_MOTE \
				and int(_active[i]["priority"]) < priority:
			_release_active(i)
			return true
	return false


## Release one specific emitter reservation (ground motes on removal).
func _release_emitter(emitter: Node2D) -> void:
	for i: int in _active.size():
		if (_active[i]["emitter"] as Node2D) == emitter:
			_release_active(i)
			return


func _steal_oldest_low_priority(priority: int) -> bool:
	for i: int in _active.size():
		if int(_active[i]["priority"]) < priority:
			_release_active(i)
			return true
	return false


func _release_active(index: int) -> void:
	var entry: Dictionary = _active[index]
	_active.remove_at(index)
	_live_particles = maxi(0, _live_particles - int(entry["count"]))
	var emitter: Node2D = entry["emitter"]
	if emitter is GPUParticles2D:
		(emitter as GPUParticles2D).emitting = false
	else:
		(emitter as CPUParticles2D).emitting = false
	emitter.visible = false
	(_pools[entry["kind"]] as Array).append(emitter)


func _stop_continuous_at(at: Vector2) -> void:
	for i: int in range(_active.size() - 1, -1, -1):
		var entry: Dictionary = _active[i]
		if bool(entry["continuous"]) and \
				(entry["emitter"] as Node2D).position.distance_squared_to(at) < 1.0:
			_release_active(i)
			return


func _acquire_emitter(kind: Kind, priority: int) -> Node2D:
	var pool: Array = _pools[kind]
	if not pool.is_empty():
		return pool.pop_back()
	var total: int = 0
	for entry: Dictionary in _active:
		if int(entry["kind"]) == kind:
			total += 1
	if total < MAX_EMITTERS_PER_KIND:
		return _make_emitter(kind) ## _make_emitter parents itself.
	# Pool exhausted: high priority steals the oldest emitter of its kind.
	if priority >= 2:
		for i: int in _active.size():
			if int(_active[i]["kind"]) == kind:
				_release_active(i)
				return (_pools[kind] as Array).pop_back()
	return null


func _make_emitter(kind: Kind) -> Node2D:
	var emitter: Node2D
	if _use_cpu:
		var cpu: CPUParticles2D = CPUParticles2D.new()
		cpu.texture = _diamond_texture
		cpu.local_coords = true ## Static emitters; false misplaces pooled spawns.
		# No visibility_rect on CPUParticles2D in Blazium 0.9.149
		# (Autowork-verified); CPU particles are not culled by rect.
		cpu.emission_shape = CPUParticles2D.EMISSION_SHAPE_SPHERE
		cpu.emission_sphere_radius = 6.0
		emitter = cpu
	else:
		var gpu: GPUParticles2D = GPUParticles2D.new()
		gpu.texture = _diamond_texture
		gpu.local_coords = true
		gpu.visibility_aabb = AABB(Vector3(-640.0, -640.0, -1.0),
				Vector3(1280.0, 1280.0, 2.0))
		var process: ParticleProcessMaterial = ParticleProcessMaterial.new()
		process.emission_shape = ParticleProcessMaterial.EMISSION_SHAPE_SPHERE
		process.emission_sphere_radius = 6.0
		gpu.process_material = process
		emitter = gpu
	emitter.z_index = 3 ## Below telegraph disc (4) / director (5).
	emitter.visible = false
	# Additive cores/halos only; corruption motes stay dull blended so
	# they never glow like crystal. Hit/burst quads get the spark shader.
	if kind == Kind.CORRUPTION_MOTE:
		var blend: CanvasItemMaterial = CanvasItemMaterial.new()
		blend.blend_mode = CanvasItemMaterial.BLEND_MODE_MIX
		emitter.material = blend
	else:
		var mat: ShaderMaterial = ShaderMaterial.new()
		pass ## canvas shader deleted 2026-12-27; spatial re-author owed.
		emitter.material = mat
	var gradient: Gradient = Gradient.new()
	gradient.set_color(0, Color(1.0, 1.0, 1.0, 1.0))
	gradient.set_color(1, Color(1.0, 1.0, 1.0, 0.0))
	var ramp: GradientTexture1D = GradientTexture1D.new()
	ramp.gradient = gradient
	emitter.set_meta("ramp", ramp)
	emitter.set_meta("gradient", gradient)
	if emitter.get_parent() == null:
		add_child(emitter) ## Parent pre-tree too: no orphan leaks.
	return emitter


func _configure_emitter(emitter: Node2D, kind: Kind, count: int, lifetime: float,
		speed: float, spread_deg: float, gravity: Vector2, core: Color,
		edge: Color, scale_min: float, scale_max: float, continuous: bool) -> void:
	var gradient: Gradient = emitter.get_meta("gradient")
	gradient.set_color(0, Color(core, 1.0))
	gradient.set_color(1, Color(edge, 0.0))
	if emitter.material is ShaderMaterial:
		var mat: ShaderMaterial = emitter.material
		mat.set_shader_parameter("core_color", core)
		mat.set_shader_parameter("edge_color", edge)
	if emitter is CPUParticles2D:
		var cpu: CPUParticles2D = emitter
		cpu.amount = count
		cpu.lifetime = lifetime
		cpu.one_shot = not continuous
		cpu.explosiveness = 0.0 if continuous else 0.92
		cpu.randomness = 0.45
		cpu.direction = Vector2.RIGHT
		cpu.spread = spread_deg
		cpu.gravity = gravity
		cpu.initial_velocity_min = speed * 0.45
		cpu.initial_velocity_max = speed
		cpu.damping_min = 140.0
		cpu.damping_max = 320.0
		cpu.scale_amount_min = scale_min
		cpu.scale_amount_max = scale_max
		cpu.color_ramp = emitter.get_meta("ramp")
	else:
		var gpu: GPUParticles2D = emitter
		var process: ParticleProcessMaterial = gpu.process_material
		gpu.amount = count
		gpu.lifetime = lifetime
		gpu.one_shot = not continuous
		gpu.explosiveness = 0.0 if continuous else 0.92
		gpu.randomness = 0.45
		process.direction = Vector3.RIGHT
		process.spread = spread_deg
		process.gravity = Vector3(gravity.x, gravity.y, 0.0)
		process.initial_velocity_min = speed * 0.45
		process.initial_velocity_max = speed
		process.damping_min = 140.0
		process.damping_max = 320.0
		process.scale_min = scale_min
		process.scale_max = scale_max
		process.color_ramp = emitter.get_meta("ramp")


func _make_light() -> PointLight2D:
	var light: PointLight2D = PointLight2D.new()
	light.texture = _light_texture
	light.shadow_enabled = false ## Hard rule: no 2D light shadows on mobile.
	light.blend_mode = Light2D.BLEND_MODE_ADD
	light.energy = 0.0
	light.visible = false
	light.z_index = 5
	add_child(light)
	return light


func _make_ground_polygon(at: Vector2, radius: float, irregular: bool,
		seed_value: int) -> Polygon2D:
	var rng: RandomNumberGenerator = RandomNumberGenerator.new()
	rng.seed = seed_value * 2654435761 + 97
	var points: PackedVector2Array = PackedVector2Array()
	var uvs: PackedVector2Array = PackedVector2Array()
	var segments: int = 44
	for i: int in segments:
		var angle: float = TAU * float(i) / float(segments)
		var r: float = radius
		if irregular:
			r *= rng.randf_range(0.84, 1.0)
		var point: Vector2 = Vector2(cos(angle), sin(angle)) * r
		points.append(point)
		# Polygon2D uv is texture-pixel space (capture-verified egg
		# distortion otherwise); shader UV then spans 0..1 as authored.
		uvs.append((point / (radius * 2.0) + Vector2(0.5, 0.5)) * 256.0)
	var poly: Polygon2D = Polygon2D.new()
	poly.position = at
	poly.polygon = points
	poly.uv = uvs
	poly.texture = _white_texture
	poly.color = Color.WHITE
	return poly


func _update_trails(delta: float) -> void:
	var done: Array[int] = []
	for handle: int in _trails.keys():
		var entry: Dictionary = _trails[handle]
		if not bool(entry["fading"]):
			continue
		entry["fade_left"] = float(entry["fade_left"]) - delta
		var line: Line2D = entry["line"]
		line.modulate.a = clampf(float(entry["fade_left"]) / 0.18, 0.0, 1.0)
		if float(entry["fade_left"]) <= 0.0:
			done.append(handle)
	for handle: int in done:
		(_trails[handle]["line"] as Node).queue_free()
		_trails.erase(handle)


## Hard diamond sprite generated in code: no asset dependency, nearest
## filtering comes from project settings, alpha-test friendly shape.
func _make_diamond_texture() -> Texture2D:
	var size: int = 16
	var image: Image = Image.create(size, size, false, Image.FORMAT_RGBA8)
	for y: int in size:
		for x: int in size:
			var d: float = absf(float(x) - 7.5) + absf(float(y) - 7.5)
			image.set_pixel(x, y, Color(1, 1, 1, 1) if d <= 7.0 else Color(1, 1, 1, 0))
	return ImageTexture.create_from_image(image)


## Soft radial falloff for PointLight2D only (lights are the one place
## a smooth gradient is correct; pixel effects stay hard-stepped).
func _make_light_texture() -> Texture2D:
	var size: int = 128
	var image: Image = Image.create(size, size, false, Image.FORMAT_RGBA8)
	for y: int in size:
		for x: int in size:
			var d: float = Vector2(float(x) - 63.5, float(y) - 63.5).length() / 63.5
			var a: float = clampf(1.0 - d, 0.0, 1.0)
			image.set_pixel(x, y, Color(1, 1, 1, a * a))
	return ImageTexture.create_from_image(image)


## Headless self-check: `blazium --headless --path . res://scenes/vfx/combat_vfx.tscn
## --quit-after 90 -- --combat-vfx-selftest`. Exercises every spawn path
## and the budget caps; prints one PASS/FAIL line. Visual/device NOT RUN.
func _run_selftest() -> void:
	var failures: Array[String] = []
	var signature: Dictionary = validate_signature()
	if not bool(signature["ok"]):
		failures.append_array(signature["failures"])
	spawn_hit_spark(Vector2(100, 100), Vector2.RIGHT, Tier.LIGHT)
	spawn_hit_spark(Vector2(140, 100), Vector2.RIGHT, Tier.KILL, &"ember")
	spawn_block_fan(Vector2(180, 100), Vector2.RIGHT)
	spawn_player_hurt(Vector2(220, 100))
	spawn_shard_trail_stamp(Vector2(260, 100), Vector2.RIGHT)
	spawn_heal_motes(Vector2(300, 100))
	var trail: int = begin_shard_trail(&"radiance")
	for i: int in 12:
		update_shard_trail(trail, Vector2(100.0 + float(i) * 18.0, 220.0))
	end_shard_trail(trail)
	var pool: int = spawn_corruption_pool(Vector2(420, 240), 90.0, 7)
	set_corruption_cleanse(pool, 0.5)
	var tele: int = spawn_danger_telegraph(Vector2(620, 240), 88.0)
	set_telegraph_progress(tele, 0.85)
	if _live_particles > MAX_PARTICLES_NORMAL:
		failures.append("normal cap exceeded: %d" % _live_particles)
	# Flood bursts: live count must never pass the hard 300 cap.
	for i: int in 12:
		spawn_burst(Vector2(500, 400), &"void", 100)
		if _live_particles > MAX_PARTICLES_BURST:
			failures.append("burst cap exceeded: %d" % _live_particles)
			break
	if _active_additive_count() > MAX_ADDITIVE_GLOWS:
		failures.append("additive glow cap exceeded: %d" % _active_additive_count())
	# Compat API used by the combat arena must stay inside budget.
	burst_for_skill(&"cinder_halo", Vector2(120, 520))
	burst_for_skill(&"unknown_skill", Vector2(200, 520))
	if total_particle_budget() > MAX_PARTICLES_TOTAL:
		failures.append("total_particle_budget over cap")
	if _live_particles > MAX_PARTICLES_NORMAL:
		failures.append("compat burst broke 300 cap: %d" % _live_particles)
	# Light budget: more requests than the pool must be denied/preempted.
	var granted_lights: int = 0
	for i: int in MAX_LIGHTS_HARD + 4:
		if flash_light(Vector2(80.0 * float(i), 520), COL_CRYSTAL_CORE, 0.5, 120.0, 0.4, 1):
			granted_lights += 1
	if _lights_active.size() > MAX_LIGHTS_HARD:
		failures.append("light cap exceeded: %d" % _lights_active.size())
	remove_ground(pool)
	remove_ground(tele)
	clear_all()
	if _live_particles != 0 or not _lights_active.is_empty():
		failures.append("clear_all leaked reservations")
	if failures.is_empty():
		print("COMBAT_VFX_SELFTEST PASS stats=", stats())
	else:
		for failure: String in failures:
			push_error("COMBAT_VFX_SELFTEST FAIL: " + failure)
		print("COMBAT_VFX_SELFTEST FAIL ", failures)
