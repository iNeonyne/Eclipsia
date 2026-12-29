class_name CainosCrystalVfx2D
extends Node2D
## Cycle5 Lane3 candidate (NOT integrated, no self-QC final): concept-first
## 2D VFX for the Cainos high top-down Chapter 1. Three readable ideas only:
##  1. Crystal blade hit = white-core/violet-edge flipbook flash (8 frames,
##     additive) + fast spark burst + slower paired sub-layer motes.
##  2. Corruption = dark flat disc UNDER actors (normal blend) + violet rim
##     + slow rising motes. Red stays danger-only, never used here.
##  3. Weather, sparingly and OFF by default = one capped rain emitter +
##     3 drifting soft cloud-shadow blobs. No post glow, no lights.
## All textures are generated procedurally at runtime (no store art).
## CPUParticles2D throughout (GL Compatibility mobile, matches CombatVfx).
## CPUParticles has no true sub-emitter, so the mote layer is a pooled
## paired emitter fired with the burst (honest substitute, same read).
##
## Integrator hooks (not wired by this lane): add as child of the world at
## the actor band; call spawn_crystal_hit(pos, dir) on a confirmed hit tick,
## spawn_corruption_pool(pos, radius, seconds) when a pool is placed, and
## set_weather(rain_0_to_1, camera_centre) when weather state changes.
## Budgets: <=220 estimated live particles, <=8 spark pairs, <=4 pools,
## rain <=110, cloud shadows = 3 sprites. Quality cuts rain/motes first,
## never the corruption rim (gameplay read).

const STATUS := "candidate"
const MAX_LIVE_PARTICLES := 220
const MAX_SPARK_PAIRS := 8
const MAX_FLASHES := 6
const MAX_POOLS := 4
const MAX_RAIN := 110
const CLOUD_COUNT := 3
const SPARKS_PER_HIT := 18
const MOTES_PER_HIT := 8
const POOL_MOTES := 12

const COL_CORE := Color(1.0, 1.0, 1.0)
const COL_CRYSTAL := Color(0.62, 0.45, 1.0)  ## Elyra violet edge
const COL_CORRUPTION := Color(0.13, 0.05, 0.24, 0.88)
const COL_CORRUPTION_RIM := Color(0.55, 0.25, 0.95)
const COL_RAIN := Color(0.75, 0.85, 1.0, 0.55)
const COL_CLOUD := Color(0.10, 0.12, 0.18, 0.22)

@export_range(0, 2) var quality_tier: int = 2  ## 0 low / 1 med / 2 high
@export var reduced_flash: bool = false

var _additive: CanvasItemMaterial
var _flash_frames: SpriteFrames
var _spark_tex: Texture2D
var _rain_tex: Texture2D
var _cloud_tex: Texture2D
var _flashes: Array[AnimatedSprite2D] = []
var _spark_pairs: Array[Dictionary] = []  ## {main, sub, busy}
var _pools: Array[Dictionary] = []  ## {root, motes, busy, tween}
var _rain: CPUParticles2D
var _clouds: Array[Sprite2D] = []
var _weather_anchor := Vector2(640.0, 360.0)
var _rain_intensity := 0.0
var _built := false
var _denied := 0


func _ready() -> void:
	_build()


func _process(delta: float) -> void:
	if _rain_intensity <= 0.0:
		return
	for i in _clouds.size():
		var cloud := _clouds[i]
		cloud.position.x += delta * (6.0 + float(i) * 2.5)
		if cloud.position.x > _weather_anchor.x + 900.0:
			cloud.position.x = _weather_anchor.x - 900.0


func _quality_scale() -> float:
	return [0.4, 0.7, 1.0][clampi(quality_tier, 0, 2)]


## Estimated live particles across active emitters (budget guard + perf).
func live_particle_estimate() -> int:
	var total := 0
	for pair in _spark_pairs:
		if pair["busy"]:
			total += (pair["main"] as CPUParticles2D).amount
			total += (pair["sub"] as CPUParticles2D).amount
	for pool in _pools:
		if pool["busy"]:
			total += (pool["motes"] as CPUParticles2D).amount
	if _rain != null and _rain.emitting:
		total += _rain.amount
	return total


func stats() -> Dictionary:
	var active_pairs := 0
	for pair in _spark_pairs:
		if pair["busy"]:
			active_pairs += 1
	var active_pools := 0
	for pool in _pools:
		if pool["busy"]:
			active_pools += 1
	return {
		"status": STATUS,
		"live_particles_est": live_particle_estimate(),
		"max_live_particles": MAX_LIVE_PARTICLES,
		"active_spark_pairs": active_pairs,
		"active_pools": active_pools,
		"rain_amount": _rain.amount if _rain != null else 0,
		"rain_intensity": _rain_intensity,
		"cloud_sprites": _clouds.size(),
		"denied_spawns": _denied,
		# One draw per visible emitter/sprite/disc; idle pooled nodes hidden.
		"draws_est":
		(
			active_pairs * 2
			+ active_pools * 3
			+ (1 if _rain != null and _rain.emitting else 0)
			+ (_clouds.size() if _rain_intensity > 0.0 else 0)
		),
	}


## Crystal blade impact. Returns false when the particle budget denies it
## (caller keeps gameplay; only presentation is dropped).
func spawn_crystal_hit(pos: Vector2, dir: Vector2 = Vector2.RIGHT) -> bool:
	_build()
	var scale_q := _quality_scale()
	var sparks := maxi(6, int(round(SPARKS_PER_HIT * scale_q)))
	var motes := maxi(3, int(round(MOTES_PER_HIT * scale_q)))
	if live_particle_estimate() + sparks + motes > MAX_LIVE_PARTICLES:
		_denied += 1
		return false
	var pair := _free_pair()
	if pair.is_empty():
		_denied += 1
		return false
	pair["busy"] = true
	var main := pair["main"] as CPUParticles2D
	var sub := pair["sub"] as CPUParticles2D
	var d := dir.normalized() if dir.length() > 0.01 else Vector2.RIGHT
	main.visible = true
	sub.visible = true
	main.position = pos
	main.amount = sparks
	main.direction = d
	main.restart()
	sub.position = pos
	sub.amount = motes
	sub.direction = d
	sub.restart()
	_play_flash(pos, d)
	return true


## Corruption pool disc + rim + motes for `seconds`, then fades out.
func spawn_corruption_pool(pos: Vector2, radius: float = 56.0, seconds: float = 6.0) -> bool:
	_build()
	var pool: Dictionary = {}
	for candidate in _pools:
		if not candidate["busy"]:
			pool = candidate
			break
	if pool.is_empty():
		_denied += 1
		return false
	pool["busy"] = true
	var root_node := pool["root"] as Node2D
	root_node.position = pos
	root_node.scale = Vector2.ONE * clampf(radius, 20.0, 140.0) / 56.0
	root_node.modulate = Color(1, 1, 1, 0)
	root_node.visible = true
	(pool["motes"] as CPUParticles2D).restart()
	if pool["tween"] != null and (pool["tween"] as Tween).is_valid():
		(pool["tween"] as Tween).kill()
	if is_inside_tree():
		var tween := create_tween()
		pool["tween"] = tween
		tween.tween_property(root_node, "modulate:a", 1.0, 0.25)
		tween.tween_interval(maxf(0.1, seconds))
		tween.tween_property(root_node, "modulate:a", 0.0, 0.6)
		tween.tween_callback(
			func() -> void:
				pool["busy"] = false
				root_node.visible = false
				(pool["motes"] as CPUParticles2D).emitting = false
		)
	else:
		root_node.modulate = Color.WHITE
	return true


## Weather, sparing by design: intensity 0 = fully off (default).
## anchor = camera centre in this node's space; rain spawns above it.
func set_weather(rain_intensity: float, anchor: Vector2) -> void:
	_build()
	_rain_intensity = clampf(rain_intensity, 0.0, 1.0)
	_weather_anchor = anchor
	_rain.position = anchor + Vector2(0.0, -400.0)
	# CPUParticles2D has no amount_ratio (GPU-only): scale amount itself.
	_rain.amount = maxi(1, int(round(MAX_RAIN * _quality_scale() * _rain_intensity)))
	_rain.emitting = _rain_intensity > 0.01
	_rain.visible = _rain.emitting
	for i in _clouds.size():
		var cloud := _clouds[i]
		cloud.visible = _rain_intensity > 0.01
		if cloud.visible and cloud.position == Vector2.ZERO:
			cloud.position = anchor + Vector2(-500.0 + float(i) * 420.0, -180.0 + float(i) * 150.0)


func _free_pair() -> Dictionary:
	for pair in _spark_pairs:
		if not pair["busy"]:
			return pair
	return {}


func _play_flash(pos: Vector2, dir: Vector2) -> void:
	for flash in _flashes:
		if flash.visible:
			continue
		flash.position = pos
		flash.rotation = dir.angle()
		flash.modulate = Color(1, 1, 1, 0.45 if reduced_flash else 0.95)
		flash.scale = Vector2.ONE * (1.0 if reduced_flash else 1.6)
		flash.visible = true
		flash.play(&"hit")
		return


func _build() -> void:
	if _built:
		return
	_built = true
	_additive = CanvasItemMaterial.new()
	_additive.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	_spark_tex = _make_diamond_texture(16)
	_rain_tex = _make_rain_texture()
	_cloud_tex = _make_blob_texture(128)
	_flash_frames = _make_flash_frames()
	for i in MAX_FLASHES:
		var flash := AnimatedSprite2D.new()
		flash.sprite_frames = _flash_frames
		flash.material = _additive
		flash.z_index = 6
		flash.visible = false
		flash.animation_finished.connect(func() -> void: flash.visible = false)
		add_child(flash)
		_flashes.append(flash)
	for i in MAX_SPARK_PAIRS:
		var pair := {
			"main": _make_emitter(_spark_tex, 0.42, 260.0, 55.0, 6),
			"sub": _make_emitter(_spark_tex, 0.9, 70.0, 90.0, 5),
			"busy": false,
		}
		(pair["sub"] as CPUParticles2D).color = Color(0.75, 0.6, 1.0, 0.8)
		(pair["main"] as CPUParticles2D).finished.connect(func() -> void: pair["busy"] = false)
		_spark_pairs.append(pair)
	for i in MAX_POOLS:
		_pools.append(_make_pool())
	_rain = CPUParticles2D.new()
	_rain.texture = _rain_tex
	_rain.amount = MAX_RAIN
	_rain.lifetime = 0.55
	_rain.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	_rain.emission_rect_extents = Vector2(760.0, 8.0)
	_rain.direction = Vector2(-0.18, 1.0)
	_rain.spread = 4.0
	_rain.initial_velocity_min = 620.0
	_rain.initial_velocity_max = 760.0
	_rain.gravity = Vector2.ZERO
	_rain.scale_amount_min = 0.8
	_rain.scale_amount_max = 1.3
	_rain.color = COL_RAIN
	_rain.z_index = 8
	_rain.emitting = false
	_rain.visible = false
	add_child(_rain)
	for i in CLOUD_COUNT:
		var cloud := Sprite2D.new()
		cloud.texture = _cloud_tex
		cloud.modulate = COL_CLOUD
		cloud.scale = Vector2(7.0 + float(i) * 1.6, 3.4 + float(i) * 0.7)
		cloud.z_index = 7
		cloud.visible = false
		add_child(cloud)
		_clouds.append(cloud)


func _make_emitter(
	tex: Texture2D, lifetime: float, speed: float, spread: float, z: int
) -> CPUParticles2D:
	var emitter := CPUParticles2D.new()
	emitter.texture = tex
	emitter.material = _additive
	emitter.amount = SPARKS_PER_HIT
	emitter.lifetime = lifetime
	emitter.one_shot = true
	emitter.explosiveness = 0.92
	emitter.direction = Vector2.RIGHT
	emitter.spread = spread
	emitter.initial_velocity_min = speed * 0.55
	emitter.initial_velocity_max = speed
	emitter.gravity = Vector2(0.0, 140.0)
	emitter.damping_min = 60.0
	emitter.damping_max = 140.0
	emitter.scale_amount_min = 0.9
	emitter.scale_amount_max = 1.9
	emitter.color = COL_CORE
	emitter.z_index = z
	emitter.emitting = false
	emitter.visible = false
	add_child(emitter)
	return emitter


func _make_pool() -> Dictionary:
	var root_node := Node2D.new()
	root_node.z_index = -2  ## under actors, above ground
	root_node.visible = false
	add_child(root_node)
	var disc := Polygon2D.new()
	var points := PackedVector2Array()
	for i in 28:
		var angle := TAU * float(i) / 28.0
		# Slightly irregular edge: wrong-growth, not a clean UI circle.
		var r := 56.0 * (1.0 + 0.07 * sin(angle * 3.0 + 1.3))
		points.append(Vector2(cos(angle) * r, sin(angle) * r * 0.62))
	disc.polygon = points
	disc.color = COL_CORRUPTION
	root_node.add_child(disc)
	var rim := Line2D.new()
	var rim_points := points.duplicate()
	rim_points.append(points[0])
	rim.points = rim_points
	rim.width = 3.0
	rim.default_color = COL_CORRUPTION_RIM
	root_node.add_child(rim)
	var motes := CPUParticles2D.new()
	motes.texture = _spark_tex
	motes.material = _additive
	motes.amount = POOL_MOTES
	motes.lifetime = 1.6
	motes.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	motes.emission_rect_extents = Vector2(44.0, 16.0)
	motes.direction = Vector2(0.0, -1.0)
	motes.spread = 24.0
	motes.initial_velocity_min = 14.0
	motes.initial_velocity_max = 34.0
	motes.gravity = Vector2.ZERO
	motes.scale_amount_min = 0.35
	motes.scale_amount_max = 0.8
	motes.color = Color(0.72, 0.45, 1.0, 0.85)
	motes.z_index = 1
	motes.emitting = false
	root_node.add_child(motes)
	return {"root": root_node, "motes": motes, "busy": false, "tween": null}


## 8-frame flipbook: 4-point crystal star, white core -> violet edge,
## growing then thinning. 64x64/frame, generated once, shared by pool.
func _make_flash_frames() -> SpriteFrames:
	var frames := SpriteFrames.new()
	frames.remove_animation(&"default")
	frames.add_animation(&"hit")
	frames.set_animation_speed(&"hit", 30.0)
	frames.set_animation_loop(&"hit", false)
	for f in 8:
		var t := float(f) / 7.0
		var img := Image.create(64, 64, false, Image.FORMAT_RGBA8)
		var reach := lerpf(10.0, 30.0, sin(t * PI * 0.5))
		var fade := 1.0 - t * t
		for y in 64:
			for x in 64:
				var p := Vector2(float(x) - 31.5, float(y) - 31.5)
				var star := (
					maxf(0.0, 1.0 - absf(p.x) / reach) * maxf(0.0, 1.0 - absf(p.y) / (reach * 0.30))
					+ (
						maxf(0.0, 1.0 - absf(p.y) / reach)
						* maxf(0.0, 1.0 - absf(p.x) / (reach * 0.30))
					)
				)
				var a := clampf(star, 0.0, 1.0) * fade
				if a <= 0.01:
					continue
				var core := clampf(1.0 - p.length() / (reach * 0.55), 0.0, 1.0)
				var col := COL_CRYSTAL.lerp(COL_CORE, core)
				col.a = a
				img.set_pixel(x, y, col)
		frames.add_frame(&"hit", ImageTexture.create_from_image(img))
	return frames


func _make_diamond_texture(size: int) -> Texture2D:
	var img := Image.create(size, size, false, Image.FORMAT_RGBA8)
	var half := float(size) * 0.5
	for y in size:
		for x in size:
			var p := Vector2(float(x) - half + 0.5, float(y) - half + 0.5)
			var d := (absf(p.x) + absf(p.y)) / half
			if d >= 1.0:
				continue
			var col := COL_CRYSTAL.lerp(COL_CORE, clampf(1.0 - d * 1.6, 0.0, 1.0))
			col.a = clampf((1.0 - d) * 1.8, 0.0, 1.0)
			img.set_pixel(x, y, col)
	return ImageTexture.create_from_image(img)


func _make_rain_texture() -> Texture2D:
	var img := Image.create(4, 18, false, Image.FORMAT_RGBA8)
	for y in 18:
		var a := sin(PI * float(y) / 17.0) * 0.9
		img.set_pixel(1, y, Color(1, 1, 1, a))
		img.set_pixel(2, y, Color(1, 1, 1, a * 0.6))
	return ImageTexture.create_from_image(img)


func _make_blob_texture(size: int) -> Texture2D:
	var img := Image.create(size, size, false, Image.FORMAT_RGBA8)
	var half := float(size) * 0.5
	for y in size:
		for x in size:
			var d := Vector2(float(x) - half, float(y) - half).length() / half
			var a := clampf(1.0 - d, 0.0, 1.0)
			img.set_pixel(x, y, Color(1, 1, 1, a * a))
	return ImageTexture.create_from_image(img)
