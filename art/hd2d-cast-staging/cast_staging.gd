class_name Hd2dCastStaging
extends RefCounted
## Lane D HD-2D cast/enemy staging (candidate, S direction only).
## Playbooks: 31 §7.12 (bigger cast, tiers/mirroring), 04 (nearest texel,
## alpha-cut), 05 §16D.3/§16E (fixed-Y billboard, contact blob, baked NPC/
## enemy route), 17 (presentation mirrors AI state; telegraph >= 0.45 s is
## owned by the brain, this module only poses it).
##
## Integrator hook (no existing file edited by this lane):
##   var staging := Hd2dCastStaging.new()
##   var actor := staging.build_actor("nia")          # Node3D at ground origin
##   actor.position = Vector3(-3, 0, -4); add_child(actor)
##   staging.tick_actor(actor, t, speed_mps, "idle"|"walk"|"telegraph", heading)
##   staging.set_boss_phase(actor, 1)                 # 0=100% 1=66% 2=33%
## Copy cast_staging.gd + cast_staging_data.gd into the project and point
## pack_root at wherever the hd2d-cast pack lands (default res://assets/hd2d-cast).
## Absolute filesystem pack_root also works (standalone capture / tools).

const Data := preload("cast_staging_data.gd")

var pack_root := "res://assets/hd2d-cast"
var use_layers := true ## head/torso/legs cutout where the pack has layers (17/25)
var shaded := false ## baked-light sprites start unshaded; A/B shaded=true in town light
var _tex_cache: Dictionary = {}
var _shadow_mat: StandardMaterial3D

const SECTORS := ["S", "SW", "W", "NW", "N", "NE", "E", "SE"] # clockwise from +Z (toward camera-south)

static func entries() -> Array: return Data.ENTRIES
static func briarford_npcs() -> Array: return Data.BRIARFORD_NPCS
static func variant_slots() -> Array: return Data.VARIANT_SLOTS
static func enemy_slots() -> Array: return Data.ENEMY_SLOTS
static func boss_phases() -> Array: return Data.BOSS_PHASES

static func entry(id: String) -> Dictionary:
	for e: Dictionary in Data.ENTRIES:
		if e["id"] == id:
			return e
	return {}

## Direction fallback. Authored today: S only for all 25 — every sector
## resolves to S, flip_h only as a westward travel flip, NEVER labelled
## authored (cast pack README). When art lands, fill authored_dirs in the
## data and this resolves exact -> mirror counterpart -> nearest cardinal
## (4-dir tier) -> S. Hysteresis: keep prev sector within 6 deg of a border.
static func resolve_direction(id: String, heading: Vector3, prev_sector := "") -> Dictionary:
	var e := entry(id)
	var authored: Array = e.get("authored_dirs", ["S"])
	var deg := rad_to_deg(atan2(heading.x, heading.z)) # 0=S(+Z) 90=E(+X) 180=N
	if prev_sector != "":
		var prev_deg := float(SECTORS.find(prev_sector)) * 45.0
		if absf(wrapf(deg - prev_deg, -180.0, 180.0)) <= 28.5: # 22.5 + 6 hysteresis
			deg = prev_deg
	var sector: String = SECTORS[int(round(wrapf(deg, 0.0, 360.0) / 45.0)) % 8]
	if authored.has(sector):
		return {"sector": sector, "use_dir": sector, "flip_h": false, "authored": true}
	var mirror := {"SW": "SE", "W": "E", "NW": "NE", "SE": "SW", "E": "W", "NE": "NW"}
	if mirror.has(sector) and authored.has(mirror[sector]):
		return {"sector": sector, "use_dir": mirror[sector], "flip_h": true, "authored": false}
	# 4-dir tier: diagonals fall to nearest cardinal before giving up to S.
	var cardinal := {"SW": "S", "SE": "S", "NW": "N", "NE": "N"}
	if cardinal.has(sector) and authored.has(cardinal[sector]):
		return {"sector": sector, "use_dir": cardinal[sector],
				"flip_h": sector.ends_with("W"), "authored": false}
	return {"sector": sector, "use_dir": "S",
			"flip_h": heading.x < -0.15, "authored": false}

## Deterministic procedural motion (pure; headless-testable). Proposal numbers:
## idle breath bob/sway, walk bob at 2x step freq (stride 0.75 m adult,
## scaled by height), squash instead of rotating the billboard (billboard
## basis would eat node rotation). Telegraph: anticipation squash + emissive
## rise over the AI-owned wind-up; hurt/death are integrator modulate/sink.
static func motion_at(id: String, t: float, speed_mps := 0.0, state := "idle") -> Dictionary:
	var e := entry(id)
	var profile: String = e.get("motion", "npc")
	var phase := float(hash(id) % 628) / 100.0
	var bob_amp := 0.012
	var period := 3.6
	var emissive_mul := 1.0
	match profile:
		"enemy": bob_amp = 0.016; period = 2.4
		"boss": bob_amp = 0.008; period = 4.8
	if float(e.get("emissive_strength", 0.0)) > 0.0:
		emissive_mul = 1.0 + 0.15 * sin(TAU * t / period + phase)
	var bob := bob_amp * (0.5 + 0.5 * sin(TAU * t / period + phase))
	var sway := 0.008 * sin(TAU * t / (period * 1.7) + phase * 1.3)
	var squash := 1.0 + 0.012 * sin(TAU * t / period + phase)
	if state == "walk" or speed_mps > 0.05:
		var stride := 0.75 * float(e.get("world_h_m", 2.0)) / 2.0
		var step_hz := clampf(speed_mps, 0.4, 4.0) / maxf(stride, 0.2)
		bob = 0.035 * absf(sin(PI * step_hz * t + phase))
		sway = 0.02 * sin(PI * step_hz * t + phase)
		squash = 1.0 + 0.02 * sin(TAU * step_hz * t + phase)
	elif state == "telegraph":
		bob *= 0.3; squash = 0.94; emissive_mul *= 1.5
	return {"bob_m": bob + float(e.get("hover_m", 0.0)), "sway_m": sway,
			"squash": squash, "emissive_mul": emissive_mul,
			"shadow_scale": clampf(1.0 - bob * 1.2, 0.8, 1.0)}

func _texture(rel: String) -> Texture2D:
	if rel == "":
		return null
	if _tex_cache.has(rel):
		return _tex_cache[rel]
	var path := pack_root.path_join(rel)
	var tex: Texture2D = null
	if ResourceLoader.exists(path):
		tex = load(path) as Texture2D
	else:
		var img := Image.load_from_file(path) # absolute-path fallback (capture/tools)
		if img != null:
			tex = ImageTexture.create_from_image(img)
	if tex == null:
		push_warning("Hd2dCastStaging: missing texture " + path)
	_tex_cache[rel] = tex
	return tex

func _sprite(e: Dictionary, rel: String, sorting: float) -> Sprite3D:
	var s := Sprite3D.new()
	s.texture = _texture(rel)
	s.pixel_size = float(e["pixel_size"])
	s.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
	s.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	s.alpha_scissor_threshold = 0.5
	s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST_WITH_MIPMAPS
	s.shaded = shaded
	s.double_sided = false
	s.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF # blob is the contact shadow
	s.sorting_offset = sorting
	s.position.y = float(e["foot_lift_m"]) # cell foot row y=960 sits on ground
	return s

## Actor: Node3D (ground origin) / Shadow blob / Sprite|Layers / Emissive.
## No collision — presence only, same contract as npc_staging.gd.
func build_actor(id: String) -> Node3D:
	var e := entry(id)
	var actor := Node3D.new()
	actor.name = "HD2D_" + id
	if e.is_empty():
		push_warning("Hd2dCastStaging: unknown id " + id)
		return actor
	actor.set_meta("cast_id", id)
	if _shadow_mat == null:
		_shadow_mat = StandardMaterial3D.new()
		_shadow_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
		_shadow_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
		_shadow_mat.albedo_color = Color(0.02, 0.02, 0.05, 0.42)
	var shadow := MeshInstance3D.new()
	shadow.name = "Shadow"
	var disc := CylinderMesh.new()
	disc.top_radius = 1.0; disc.bottom_radius = 1.0; disc.height = 0.02
	disc.radial_segments = 24
	shadow.mesh = disc
	shadow.material_override = _shadow_mat
	shadow.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	shadow.scale = Vector3(float(e["shadow_rx_m"]), 1.0, float(e["shadow_rz_m"]))
	shadow.position.y = 0.011
	actor.add_child(shadow)
	var visual := Node3D.new()
	visual.name = "Visual"
	actor.add_child(visual)
	var layers: Variant = e.get("layers")
	if use_layers and layers is Dictionary:
		for band: String in ["legs", "torso", "head"]:
			var part := _sprite(e, String(layers[band]), float(["legs", "torso", "head"].find(band)) * 0.01)
			part.name = "Layer_" + band
			visual.add_child(part)
	else:
		var body := _sprite(e, String(e["texture"]), 0.0)
		body.name = "Sprite"
		visual.add_child(body)
	if e.get("emissive") != null:
		var glow := _sprite(e, String(e["emissive"]), 0.05)
		glow.name = "Emissive"
		glow.shaded = false
		var k := float(e["emissive_strength"])
		glow.modulate = Color(k, k, k, 1.0)
		visual.add_child(glow)
	return actor

func tick_actor(actor: Node3D, t: float, speed_mps := 0.0, state := "idle",
		heading := Vector3(0, 0, 1)) -> void:
	var id := String(actor.get_meta("cast_id", ""))
	if id == "":
		return
	var m := motion_at(id, t, speed_mps, state)
	var dir := resolve_direction(id, heading, String(actor.get_meta("sector", "")))
	actor.set_meta("sector", dir["sector"])
	var visual := actor.get_node_or_null("Visual") as Node3D
	if visual != null:
		visual.position = Vector3(float(m["sway_m"]), float(m["bob_m"]), 0.0)
		visual.scale = Vector3(2.0 - float(m["squash"]), float(m["squash"]), 1.0)
		for child: Node in visual.get_children():
			if child is Sprite3D:
				(child as Sprite3D).flip_h = bool(dir["flip_h"])
		var glow := visual.get_node_or_null("Emissive") as Sprite3D
		if glow != null:
			var k := float(entry(id)["emissive_strength"]) * float(m["emissive_mul"])
			glow.modulate = Color(k, k, k, 1.0)
		# Layer lag: head breathes last, legs stay planted (cutout staging only).
		var head := visual.get_node_or_null("Layer_head") as Sprite3D
		if head != null:
			head.position.y = float(entry(id)["foot_lift_m"]) + 0.006 * sin(t * 1.8 + float(hash(id) % 628) / 100.0)
	var shadow := actor.get_node_or_null("Shadow") as MeshInstance3D
	if shadow != null:
		var e := entry(id)
		var ss := float(m["shadow_scale"])
		shadow.scale = Vector3(float(e["shadow_rx_m"]) * ss, 1.0, float(e["shadow_rz_m"]) * ss)

## Boss phase swap (0/1/2 = 100/66/33%): same scale/pivot all phases by pack
## design, so only textures change. Rebuilds the visual children in place.
func set_boss_phase(actor: Node3D, phase: int) -> void:
	var id: String = Data.BOSS_PHASES[clampi(phase, 0, 2)]
	var fresh := build_actor(id)
	var old_visual := actor.get_node_or_null("Visual")
	if old_visual != null:
		actor.remove_child(old_visual)
		old_visual.queue_free()
	var new_visual := fresh.get_node("Visual")
	fresh.remove_child(new_visual)
	actor.add_child(new_visual)
	actor.set_meta("cast_id", id)
	fresh.queue_free()
