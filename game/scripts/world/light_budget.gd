class_name LightBudget
extends RefCounted
## Dynamic-light budget + validator (Playbooks 24 §3/§7, 72; BOUNDARIES).
##
## Hard rules, enforced by validate() and by the omni pool:
## - Exactly/at most ONE shadowed DirectionalLight3D outdoors (the sun/moon).
## - No shadowed omni/spot lights outdoors (shadow_enabled must be false).
## - At most MAX_OMNI_PER_SCREEN active omni lights near the focus/screen,
##   and at most MAX_OMNI_PER_CHUNK active in any one world chunk.
## - Every active omni/spot uses distance fade and a bounded range, so a
##   lamp stops costing fragments before it leaves the iso frame.
## - Everything beyond the pool is emissive + fake spill (halo sprite,
##   decal/quad light pool, emissive material) — unlimited count, no light
##   cost. Fake spill is driven by DayNight's emissive factor, never by
##   spawning more real lights.
##
## Pure/static: no autoload, no scene-tree ownership. Callers (level,
## DayNight, CI test) pass a root and, for the per-screen count, a focus
## position (Elyra/camera target). Without a focus the validator is
## conservative: every active omni counts as on-screen.

const MAX_SHADOWED_DIRECTIONAL := 1
const MAX_SHADOWED_OMNI_SPOT := 0
const MAX_OMNI_PER_SCREEN := 3 ## Playbook 24 §3.1 pooled hero lamps.
const MAX_OMNI_PER_CHUNK := 3
const MAX_SPOT_PER_SCREEN := 2
const MAX_ACTIVE_DYNAMIC_PER_SCREEN := 3 ## omni + spot together.
const DEFAULT_CHUNK_SIZE := 32.0 ## metres; ~streaming cell subdivision.
const DEFAULT_SCREEN_RADIUS := 20.0 ## ortho size 12 -> ~24 m ground diagonal.
const MAX_OMNI_RANGE := 12.0
const MAX_SPOT_RANGE := 16.0
const DEFAULT_FADE_BEGIN := 14.0
const DEFAULT_FADE_LENGTH := 6.0

const GROUP_FAKE_SPILL := &"fake_light_spill"
const GROUP_EMISSIVE := &"day_night_emissive"
const META_CHUNK_ID := &"chunk_id"
const META_BASE_ENERGY := &"base_energy"
const META_BASE_ALPHA := &"base_alpha"


static func chunk_id_for_position(pos: Vector3, chunk_size: float = DEFAULT_CHUNK_SIZE) -> String:
	var size := maxf(chunk_size, 1.0)
	return "%d_%d" % [floori(pos.x / size), floori(pos.z / size)]


static func chunk_id_for_node(node: Node, chunk_size: float = DEFAULT_CHUNK_SIZE) -> String:
	if node.has_meta(META_CHUNK_ID):
		return String(node.get_meta(META_CHUNK_ID))
	if node is Node3D:
		return chunk_id_for_position((node as Node3D).global_position, chunk_size)
	return "unknown"


static func _is_active_light(light: Light3D) -> bool:
	return light.visible and light.light_energy > 0.001


static func _collect(root: Node, out: Array[Node]) -> void:
	out.append(root)
	for child: Node in root.get_children():
		_collect(child, out)


## Configure one omni/spot to budget spec: no shadow, bounded range,
## distance fade on. Returns the light for chaining.
static func configure_dynamic_light(light: Light3D, fade_begin: float = DEFAULT_FADE_BEGIN,
		fade_length: float = DEFAULT_FADE_LENGTH) -> Light3D:
	light.shadow_enabled = false
	light.distance_fade_enabled = true
	light.distance_fade_begin = maxf(fade_begin, 0.0)
	light.distance_fade_length = maxf(fade_length, 0.1)
	light.distance_fade_shadow = 0.0
	if light is OmniLight3D:
		var omni := light as OmniLight3D
		omni.omni_range = clampf(omni.omni_range, 0.1, MAX_OMNI_RANGE)
		if omni.omni_attenuation < 0.5:
			omni.omni_attenuation = 1.0
	elif light is SpotLight3D:
		var spot := light as SpotLight3D
		spot.spot_range = clampf(spot.spot_range, 0.1, MAX_SPOT_RANGE)
	return light


## Validate a scene subtree. config keys (all optional):
## focus_position: Vector3, screen_radius, chunk_size,
## max_omni_per_screen, max_omni_per_chunk, max_spot_per_screen,
## max_active_dynamic_per_screen.
## Returns {ok, counts, per_chunk_active_omni, violations, warnings}.
## Violations are budget breaches; warnings are smells (no focus given,
## inactive-but-shadowed omni that would breach if switched on, ...).
static func validate(root: Node, config: Dictionary = {}) -> Dictionary:
	var chunk_size := float(config.get("chunk_size", DEFAULT_CHUNK_SIZE))
	var screen_radius := float(config.get("screen_radius", DEFAULT_SCREEN_RADIUS))
	var has_focus: bool = config.has("focus_position")
	var focus: Vector3 = config.get("focus_position", Vector3.ZERO)
	var counts := {
		"directional": 0, "shadowed_directional": 0,
		"omni": 0, "omni_active": 0, "omni_active_on_screen": 0,
		"spot": 0, "spot_active": 0, "spot_active_on_screen": 0,
		"shadowed_omni_spot": 0, "fake_spill": 0, "emissive_group": 0,
	}
	var per_chunk: Dictionary = {}
	var violations: Array[String] = []
	var warnings: Array[String] = []
	if root == null:
		return {"ok": false, "counts": counts, "per_chunk_active_omni": per_chunk,
			"violations": ["root is null"], "warnings": warnings}
	if not has_focus:
		warnings.append("no focus_position: all active omni/spot counted as on-screen")

	var nodes: Array[Node] = []
	_collect(root, nodes)
	for node: Node in nodes:
		if node.is_in_group(GROUP_FAKE_SPILL):
			counts["fake_spill"] = int(counts["fake_spill"]) + 1
		if node.is_in_group(GROUP_EMISSIVE):
			counts["emissive_group"] = int(counts["emissive_group"]) + 1
		if node is DirectionalLight3D:
			counts["directional"] = int(counts["directional"]) + 1
			if (node as DirectionalLight3D).shadow_enabled:
				counts["shadowed_directional"] = int(counts["shadowed_directional"]) + 1
		elif node is OmniLight3D or node is SpotLight3D:
			var light := node as Light3D
			var is_omni := node is OmniLight3D
			var kind := "omni" if is_omni else "spot"
			counts[kind] = int(counts[kind]) + 1
			if light.shadow_enabled:
				counts["shadowed_omni_spot"] = int(counts["shadowed_omni_spot"]) + 1
				violations.append("%s '%s' has shadows enabled (budget: 0 shadowed omni/spot)"
					% [kind, node.name])
			if not _is_active_light(light):
				continue
			counts[kind + "_active"] = int(counts[kind + "_active"]) + 1
			var on_screen := true
			if has_focus and node is Node3D:
				on_screen = (node as Node3D).global_position.distance_to(focus) <= screen_radius
			if on_screen:
				counts[kind + "_active_on_screen"] = int(counts[kind + "_active_on_screen"]) + 1
			if is_omni:
				var cid := chunk_id_for_node(node, chunk_size)
				per_chunk[cid] = int(per_chunk.get(cid, 0)) + 1
				if (node as OmniLight3D).omni_range > MAX_OMNI_RANGE + 0.001:
					violations.append("omni '%s' range %.1f > %.1f" % [node.name,
						(node as OmniLight3D).omni_range, MAX_OMNI_RANGE])
			elif (node as SpotLight3D).spot_range > MAX_SPOT_RANGE + 0.001:
				violations.append("spot '%s' range %.1f > %.1f" % [node.name,
					(node as SpotLight3D).spot_range, MAX_SPOT_RANGE])
			if not light.distance_fade_enabled:
				violations.append("%s '%s' active without distance fade" % [kind, node.name])
			elif light.distance_fade_begin > screen_radius:
				warnings.append("%s '%s' fade begins past screen radius" % [kind, node.name])

	if int(counts["shadowed_directional"]) > MAX_SHADOWED_DIRECTIONAL:
		violations.append("shadowed directional count %d > %d"
			% [int(counts["shadowed_directional"]), MAX_SHADOWED_DIRECTIONAL])
	var max_omni_screen := int(config.get("max_omni_per_screen", MAX_OMNI_PER_SCREEN))
	var max_omni_chunk := int(config.get("max_omni_per_chunk", MAX_OMNI_PER_CHUNK))
	var max_spot_screen := int(config.get("max_spot_per_screen", MAX_SPOT_PER_SCREEN))
	var max_dynamic := int(config.get("max_active_dynamic_per_screen", MAX_ACTIVE_DYNAMIC_PER_SCREEN))
	if int(counts["omni_active_on_screen"]) > max_omni_screen:
		violations.append("active omni on screen %d > %d"
			% [int(counts["omni_active_on_screen"]), max_omni_screen])
	if int(counts["spot_active_on_screen"]) > max_spot_screen:
		violations.append("active spot on screen %d > %d"
			% [int(counts["spot_active_on_screen"]), max_spot_screen])
	var dynamic_on_screen := int(counts["omni_active_on_screen"]) + int(counts["spot_active_on_screen"])
	if dynamic_on_screen > max_dynamic:
		violations.append("active dynamic lights on screen %d > %d" % [dynamic_on_screen, max_dynamic])
	for cid: String in per_chunk:
		if int(per_chunk[cid]) > max_omni_chunk:
			violations.append("active omni in chunk %s: %d > %d" % [cid, int(per_chunk[cid]), max_omni_chunk])

	return {"ok": violations.is_empty(), "counts": counts,
		"per_chunk_active_omni": per_chunk, "violations": violations, "warnings": warnings}


## Pick which omni lights may be real lights: nearest to focus first,
## respecting per-screen and per-chunk caps. Deterministic tie-break by
## name so pool membership does not flicker between equal-distance lamps.
static func select_active_omnis(candidates: Array, focus: Vector3, config: Dictionary = {}) -> Array:
	var chunk_size := float(config.get("chunk_size", DEFAULT_CHUNK_SIZE))
	var max_screen := int(config.get("max_omni_per_screen", MAX_OMNI_PER_SCREEN))
	var max_chunk := int(config.get("max_omni_per_chunk", MAX_OMNI_PER_CHUNK))
	var sorted: Array = candidates.duplicate()
	sorted.sort_custom(func(a: Variant, b: Variant) -> bool:
		var da := (a as Node3D).global_position.distance_squared_to(focus) if a is Node3D else INF
		var db := (b as Node3D).global_position.distance_squared_to(focus) if b is Node3D else INF
		if not is_equal_approx(da, db):
			return da < db
		return String((a as Node).name) < String((b as Node).name))
	var chosen: Array = []
	var per_chunk: Dictionary = {}
	for node: Variant in sorted:
		if chosen.size() >= max_screen:
			break
		var cid := chunk_id_for_node(node as Node, chunk_size)
		if int(per_chunk.get(cid, 0)) >= max_chunk:
			continue
		per_chunk[cid] = int(per_chunk.get(cid, 0)) + 1
		chosen.append(node)
	return chosen


## Apply the pool under root: nearest omni lights on (budget-configured),
## the rest off. Their emissive/fake-spill siblings are untouched, so a
## pooled-out lamp still glows — it just stops lighting neighbours.
## Returns {enabled: [names], disabled: [names]}.
static func apply_omni_pool(root: Node, focus: Vector3, config: Dictionary = {}) -> Dictionary:
	var nodes: Array[Node] = []
	_collect(root, nodes)
	var omnis: Array = []
	for node: Node in nodes:
		if node is OmniLight3D:
			omnis.append(node)
	var chosen := select_active_omnis(omnis, focus, config)
	var enabled: Array[String] = []
	var disabled: Array[String] = []
	for node: Variant in omnis:
		var omni := node as OmniLight3D
		if chosen.has(node):
			configure_dynamic_light(omni)
			omni.visible = true
			if omni.light_energy <= 0.001:
				omni.light_energy = float(omni.get_meta(META_BASE_ENERGY, 1.0))
			enabled.append(omni.name)
		else:
			if omni.light_energy > 0.001 and not omni.has_meta(META_BASE_ENERGY):
				omni.set_meta(META_BASE_ENERGY, omni.light_energy)
			omni.visible = false
			disabled.append(omni.name)
	return {"enabled": enabled, "disabled": disabled}


## Drive emissive fake spill (group "fake_light_spill") by a 0..1+ factor
## (DayNight emissive_factor). Handles unique StandardMaterial3D overrides
## on MeshInstance3D, Decal modulate and Sprite3D/Label3D modulate alpha.
## Shared materials would move together — author spill materials unique.
static func apply_fake_spill(root: Node, factor: float) -> int:
	if root == null or not root.is_inside_tree():
		return 0
	var touched := 0
	for node: Node in root.get_tree().get_nodes_in_group(GROUP_FAKE_SPILL):
		if not root.is_ancestor_of(node) and node != root:
			continue
		if node is MeshInstance3D:
			var mesh := node as MeshInstance3D
			for surface: int in mesh.get_surface_override_material_count():
				var mat := mesh.get_surface_override_material(surface) as StandardMaterial3D
				if mat != null:
					if not mesh.has_meta(META_BASE_ENERGY):
						mesh.set_meta(META_BASE_ENERGY, mat.emission_energy_multiplier)
					mat.emission_enabled = true
					mat.emission_energy_multiplier = float(mesh.get_meta(META_BASE_ENERGY)) * factor
					touched += 1
		elif node is Decal:
			var decal := node as Decal
			if not decal.has_meta(META_BASE_ALPHA):
				decal.set_meta(META_BASE_ALPHA, decal.modulate.a)
			var c := decal.modulate
			c.a = clampf(float(decal.get_meta(META_BASE_ALPHA)) * factor, 0.0, 1.0)
			decal.modulate = c
			touched += 1
		elif node is Sprite3D:
			var sprite := node as Sprite3D
			if not sprite.has_meta(META_BASE_ALPHA):
				sprite.set_meta(META_BASE_ALPHA, sprite.modulate.a)
			var c := sprite.modulate
			c.a = clampf(float(sprite.get_meta(META_BASE_ALPHA)) * factor, 0.0, 1.0)
			sprite.modulate = c
			touched += 1
	return touched
