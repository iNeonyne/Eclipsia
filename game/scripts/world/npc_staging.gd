class_name NpcStaging
extends Node3D
## NPC-01: staging bodies replacing the eight 1-frame Sprite3D
## billboards (slice02 B3). Inventory found NO suitable existing 3D
## NPC/character model in registry/assets (only Elyra GLBs; MC lane
## stopped, untouched), so bodies are candidate low-poly kit builds
## in code from CastCatalog.BODY_SPECS: cloak cone + capsule torso/
## arms + sphere head + hat/hood/hair variant + role extras, merged
## into ONE vertex-colour ArrayMesh per NPC (1 draw each, shared
## material). Clearly candidate staging, not final art; no art QC,
## Neonyne look verdict NOT RUN. Idle sway/breath (per-NPC phase,
## deterministic pose_at) + face-player within FACE_RANGE, else a
## home facing toward the plaza. Nameplates for named cast (47:
## villagers anonymous), one MultiMesh of contact discs, actor
## visibility cull. No collision: interact stays with registry/
## story points, bodies are presence, not blockers.
## Cycle9 (Playbook 47): T3 villagers walk authored POI loops
## (job/place/reason, deterministic route_pose), every body
## sidesteps Elyra instead of blocking her, talk-freeze API for
## the dialogue lane, logic LOD freezes far movers. Named cast
## stays at story posts (findable, 47 s2.1). Disjoint lane file:
## main only needs docs/cycle9_npc_lane_main.patch (freeze hook).
## Cycle10 (Playbooks 47+42): prompt-alignment prep only, still
## disjoint. PROMPT_LINKS names which authored prompt belongs to
## each named body; prompt_alignment() grades body-vs-prompt gap
## from positions the integrator supplies (registry/story points,
## never duplicated here), prompt_anchor_pos() is the marker point
## above the nameplate, prompt_candidate() is the one-target talk
## pick with 42 enter/drop hysteresis. Nothing here shows a prompt
## or moves a body: main/registry wiring is the integrator patch
## in docs/cycle10_npc_lane_patch_draft.md (supersedes cycle9).
## Cycle11 (Playbooks 47+42): orphan service-prompt audit, still
## disjoint. SERVICE_PROMPT_IDS names the person-adjacent prompts
## no named body claims in PROMPT_LINKS; orphan_prompt_audit()
## grades each against its nearest staged body (posts + villager
## route POIs) from caller-supplied positions, so a stall/bench/
## hearth prompt that would read as the wrong person is a graded
## finding, not a guess. Audit only: no body/prompt moves, no
## canon role invented for the unnamed detailed cast; the pending
## integrator patch stays cycle10's (validated, not re-issued).
## Cycle6 (CAST8-04 follow-up): the 6 detailed NPCs join ROUTES
## with short role loops around their DETAILED_STAGED vignette
## posts (first POI = home, longest dwell there, so each stays
## findable at their place most of the loop), so their authored
## walk finally plays in the shipped town via NpcSpriteLayer
## route sync. Legs were physics-probed against the model town
## + dressing collision (sphere r0.30 at body height, 41
## samples/leg). Cycle7 (qc-cycle6 scout FAIL): scout home was
## inside cottage_a (10.2,9.6) main collision at (10.8,7.8);
## home/POIs moved to clear ground on the SE junction north/
## east verge (home (9.6,6.2), by the (9.5,8) signpost, pair
## w/ guard) and every detailed leg re-probed zero hits. Talk-
## freeze now covers detailed ids too (main freezes "all" for
## dialogue; detailed sprites must hold like kit bodies).

const HEIGHT_M := 1.7 ## reference height; per-role in BODY_SPECS
const CULL_END := SysPerfBudget.ACTOR_END
const FACE_RANGE := 6.0 ## m; beyond this, home facing (47 talk)
const NAMES := {
	"alba": "Alba", "nia": "Nia", "maren": "Maren Holt",
	"millow_repairer": "Millow Repairer",
	"ford_trader": "Travelling Trader",
}
## id -> world pos (unchanged story/service staging points).
const STAGED := {
	"alba": Vector3(1.8, 0, -6.8),
	"nia": Vector3(-3.0, 0, -4.0),
	"maren": Vector3(-4.2, 0, -4.6),
	"millow_repairer": Vector3(-14.0, 0, 10.0),
	"ford_trader": Vector3(20.5, 0, 2.2),
	# Cycle4 re-stage (integrator cycle7): woman+child off the inn
	# vendor point (4,2.8) to the well SE rim (Marker_NPC_Well),
	# freeing inn front for the detailed innkeeper. Kit/disc/
	# plate follow STAGED; cycle9 ROUTES first POI = new home.
	"villager_woman": Vector3(1.7, 0, 1.2),
	"villager_man": Vector3(-6.0, 0, 3.0),
	"villager_child": Vector3(2.5, 0, 1.9),
}
## Cycle4 detailed ambient NPCs (npc-detailed-ch1, candidate,
## UNNAMED/non-canon until writers name them: no nameplate, no
## dialogue, public-tier knowledge only). Positions ONLY: no kit
## body/disc is built for these ids (build() iterates STAGED), so
## 8-body/disc contracts stay exact; NpcSpriteLayer spawns the
## sprite (kit_required=false). Missing frames => ambient absent
## + warning; services/quests never depend on these bodies. If
## any id gains canon name/dialogue/quest role, add a BODY_SPECS
## kit fallback instead (Option B, PLACEMENT-CYCLE3.md S5).
const DETAILED_STAGED := {
	"shrine_keeper": Vector3(-10.8, 0, -3.6), # shrine-lane mouth, off ramp
	"guard_captain": Vector3(11.0, 0, 5.2), # E road mouth watch post
	"innkeeper": Vector3(5.2, 0, 2.2), # inn/stall front, tray read
	"scout_cartographer": Vector3(9.6, 0, 6.2), # SE junction N verge, signpost S, pair w/ guard
	"smith": Vector3(-6.4, 0, -1.6), # W of repair bench, mundane tools
	"messenger_boy": Vector3(2.2, 0, 8.6), # S street E verge, satchel read
}

## Ambient loops: id -> [[poi_pos, dwell_s], ...] walked in
## order, looping. First POI == home (STAGED for kit villagers,
## DETAILED_STAGED for detailed sprites; cycle8 clearance
## contract unchanged) and carries the longest dwell, so the
## vignette post stays the anchor. Detailed loops (cycle6) are
## role-local (<=4.3 m from home, every POI <=15.2 m from the
## plaza so plaza approach lazy-binds all 6) with staggered
## first dwells so the town never starts walking in sync:
## shrine_keeper tends the shrine-lane mouth (never on the
## 1.8 m ramp corridor x=-12.6), guard_captain patrols the E
## road mouth, innkeeper works inn front -> well -> hearth
## side, scout_cartographer surveys the SE junction/road
## verge, smith bench -> repairer vendor -> plaza edge,
## messenger_boy runs well -> shared table -> S street verge.
## Legs physics-probed clear of model-town/dressing collision
## (cycle7 re-probe: all detailed legs zero hits); POIs keep off
## named posts and, except the intended smith/bench and
## innkeeper/inn adjacencies, off service-prompt points.
const ROUTES := {
	"villager_woman": [[Vector3(1.7, 0, 1.2), 6.0],
		[Vector3(2.2, 0, 4.6), 5.0], [Vector3(-0.6, 0, 3.4), 7.0],
		[Vector3(1.6, 0, 0.6), 4.0]],
	"villager_man": [[Vector3(-6.0, 0, 3.0), 5.0],
		[Vector3(-3.4, 0, 5.2), 6.0], [Vector3(-1.2, 0, 2.4), 4.0],
		[Vector3(-4.4, 0, 0.8), 6.0]],
	"villager_child": [[Vector3(2.5, 0, 1.9), 3.0],
		[Vector3(6.4, 0, 5.4), 3.0], [Vector3(3.2, 0, 6.2), 4.0],
		[Vector3(5.6, 0, 3.8), 2.5]],
	"shrine_keeper": [[Vector3(-10.8, 0, -3.6), 9.0],
		[Vector3(-9.2, 0, -2.2), 5.0],
		[Vector3(-8.2, 0, -4.8), 6.0]],
	"guard_captain": [[Vector3(11.0, 0, 5.2), 8.0],
		[Vector3(12.8, 0, 6.6), 6.0],
		[Vector3(14.0, 0, 4.6), 5.0]],
	"innkeeper": [[Vector3(5.2, 0, 2.2), 11.0],
		[Vector3(3.4, 0, 2.6), 4.0], [Vector3(2.6, 0, 5.2), 4.0],
		[Vector3(4.6, 0, 6.2), 5.0], [Vector3(3.0, 0, 4.6), 3.0]],
	"scout_cartographer": [[Vector3(9.6, 0, 6.2), 7.0],
		[Vector3(12.2, 0, 5.8), 4.0],
		[Vector3(13.2, 0, 8.4), 6.0],
		[Vector3(11.4, 0, 7.0), 5.0]],
	"smith": [[Vector3(-6.4, 0, -1.6), 12.0],
		[Vector3(-5.0, 0, -2.4), 3.0],
		[Vector3(-4.0, 0, -3.4), 5.0],
		[Vector3(-3.8, 0, -0.6), 4.0],
		[Vector3(-5.6, 0, 0.6), 5.0]],
	"messenger_boy": [[Vector3(2.2, 0, 8.6), 6.0],
		[Vector3(0.0, 0, 7.4), 3.0], [Vector3(-0.2, 0, 5.0), 4.0],
		[Vector3(-1.8, 0, 9.2), 4.0],
		[Vector3(1.4, 0, 11.2), 5.0]],
}
const WALK_SPEED := {"villager_woman": 0.85, "villager_man": 0.9,
		"villager_child": 1.15, "shrine_keeper": 0.80,
		"guard_captain": 0.85, "innkeeper": 0.90,
		"scout_cartographer": 0.85, "smith": 0.85,
		"messenger_boy": 1.10} ## m/s, amble not commute (47)
const SIDESTEP_RANGE := 1.25 ## m; inside this, yield to Elyra
const SIDESTEP_MAX := 0.55 ## m visual offset, never a shove
const LOGIC_LOD_RANGE := 34.0 ## m; far movers hold their POI

## Cycle10 prompt alignment (42 s4.2 talk radii, s1 one target).
const PROMPT_ENTER_M := 2.4 ## talk prompt appears inside this
const PROMPT_DROP_M := 2.9 ## incumbent held to here (hysteresis)
const PROMPT_ALIGNED_M := 0.75 ## marker reads as on the body
const PROMPT_REACHABLE_M := 2.6 ## authored prompt radius (all
## current NPC prompts: Alba door, vendor, story point = 2.6 m);
## gap beyond this = prompt unreachable while facing the body.
## Named npc id -> [prompt_id, source]. Positions stay owned by
## the source (InteractableRegistry.default_west / main
## STORY_POINTS+ALBA door); this table only says what pairs with
## what, so alignment cannot drift into a second position copy.
## "" prompt = named body with no prompt yet (Nia: meet trigger
## is a zone, not a talk prompt). Villagers are absent on
## purpose: ambient T3 is 42 band 0, barks only, never a prompt.
const PROMPT_LINKS := {
	"alba": ["briarford.door.well_house", "registry"],
	"nia": ["", "none"],
	"maren": ["briarford.vendor.maren", "registry"],
	"millow_repairer": ["sq_second_bowl_millow", "story_point"],
	"ford_trader": ["sq_second_bowl_ford", "story_point"],
}
## Cycle11: person-adjacent service prompts no named body claims
## (stalls/bench/hearth/cart). Object prompts (sanctuary, gates,
## shortcut) are excluded on purpose: they read as the object.
## Ids only, positions stay with registry/main (42 one target:
## a prompt inside PROMPT_REACHABLE_M of an unclaimed body will
## fire while facing that body and read as theirs).
const SERVICE_PROMPT_IDS: Array[String] = [
	"briarford.vendor.market", "briarford.vendor.repairer",
	"briarford.bench.repairer", "briarford.vendor.inn",
	"briarford.hearth.inn", "sq_second_bowl_cart",
]

var staged_ids: Array[String] = []
var placeholder_ids: Array[String] = [] ## detailed ids given simple
## 3D placeholder kit bodies (CastVisualConfig, 2026-12-29);
## empty when sprites are restored. Not in staged_ids: that list
## stays the 8 authored kit bodies contracts grade against.
var missing: Array[String] = [] ## ids with no body spec (honest)
var _base_pos: Dictionary = {}
var _home_yaw: Dictionary = {}
var _yaw: Dictionary = {}
var _shadow_xfs: Array[Transform3D] = []
var _disc_index: Dictionary = {} ## id -> MultiMesh instance
var _discs: MultiMeshInstance3D
var _talk_frozen: Dictionary = {} ## id -> true while in dialogue
var _frozen_pos: Dictionary = {} ## id -> held world pos
var _sidestep: Dictionary = {} ## id -> smoothed Vector3 offset
var _time := 0.0
var _material: StandardMaterial3D
const BOB_M := 0.03
const SWAY_M := 0.02


func _ready() -> void:
	build()


func build() -> void:
	if not staged_ids.is_empty():
		return
	_material = StandardMaterial3D.new()
	_material.vertex_color_use_as_albedo = true
	_material.roughness = 0.9
	for id: String in STAGED:
		var spec := CastCatalog.npc_body_spec(id)
		if spec.is_empty():
			missing.append(id) # reported, never a substitute body
			continue
		_add_body(id, STAGED[id], spec,
				String(NAMES.get(id, "")))
		staged_ids.append(id)
	# Only-3D placeholders (CastVisualConfig): the 6 detailed
	# ambient NPCs have no kit body (sprites were their body), so
	# give each a simple bright kit-shape body + role label at
	# its post; routes/talk-freeze/sidestep drive it via
	# tick_animation exactly like a villager kit body.
	if CastVisualConfig.USE_3D_PLACEHOLDERS:
		for id: String in DETAILED_STAGED:
			_add_body(id, DETAILED_STAGED[id],
					_placeholder_spec(id), id)
			placeholder_ids.append(id)
	_build_shadow_discs()
	tick_animation(0.0)


## One merged kit-shape body + contact disc + optional plate.
func _add_body(id: String, pos: Vector3, spec: Dictionary,
		plate_text: String) -> void:
	var body := MeshInstance3D.new()
	body.name = "NPC_" + id
	body.mesh = _build_body_mesh(spec)
	body.material_override = _material
	body.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	RegionModels._apply_range(body, 0.0, CULL_END)
	body.position = pos
	add_child(body)
	_disc_index[id] = _shadow_xfs.size()
	_shadow_xfs.append(Transform3D(Basis.IDENTITY,
			pos + Vector3(0, 0.02, 0)))
	if plate_text != "":
		var plate := Label3D.new()
		plate.name = "Nameplate_" + id
		plate.text = plate_text
		plate.font_size = 42
		plate.pixel_size = 0.004
		# No billboard: Label3D billboard text renders mirrored
		# under the iso camera; fixed yaw faces the locked rig.
		plate.rotation_degrees.y = 45.0
		plate.no_depth_test = false
		plate.modulate = Color(0.98, 0.94, 0.84)
		plate.outline_size = 8
		plate.outline_modulate = Color(0.10, 0.10, 0.16, 0.85)
		plate.cast_shadow = \
				GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		RegionModels._apply_range(plate, 0.0, CULL_END)
		plate.position = pos + Vector3(0,
				float(spec["height"]) + 0.28, 0)
		add_child(plate)
	_base_pos[id] = pos
	# Home facing: toward plaza centre (model front is +Z).
	var to_plaza := Vector3(0, 0, 2) - pos
	_home_yaw[id] = atan2(to_plaza.x, to_plaza.z)
	_yaw[id] = _home_yaw[id]


## Bright generic spec for a detailed-NPC placeholder body:
## one saturated cloak colour per role so placeholders read as
## placeholders (and apart from each other) at game size.
static func _placeholder_spec(id: String) -> Dictionary:
	const CLOAKS := {
		"shrine_keeper": Color(0.95, 0.75, 0.15),
		"guard_captain": Color(0.15, 0.45, 0.95),
		"innkeeper": Color(0.90, 0.35, 0.15),
		"scout_cartographer": Color(0.15, 0.75, 0.40),
		"smith": Color(0.85, 0.20, 0.55),
		"messenger_boy": Color(0.10, 0.80, 0.85),
	}
	var cloak: Color = CLOAKS.get(id, Color(0.9, 0.9, 0.9))
	return {"height": 1.45 if id == "messenger_boy" else 1.7,
			"cloak": cloak, "torso": cloak.darkened(0.25),
			"skin": Color(0.95, 0.80, 0.65),
			"hair": Color(0.25, 0.18, 0.12),
			"accent": Color(0.12, 0.12, 0.16),
			"flare": 0.34, "hat": "cap", "extras": []}


## Kit parts merged to one vertex-colour mesh. Local origin at feet,
## front +Z. All dims scale from the spec height vs HEIGHT_M.
func _build_body_mesh(spec: Dictionary) -> ArrayMesh:
	var s := float(spec["height"]) / HEIGHT_M
	var cloak: Color = spec["cloak"]
	var torso: Color = spec["torso"]
	var skin: Color = spec["skin"]
	var hair: Color = spec["hair"]
	var accent: Color = spec["accent"]
	var parts: Array = [] # [PrimitiveMesh, Transform3D, Color]
	var add := func(mesh: PrimitiveMesh, pos: Vector3, col: Color,
			rot := Vector3.ZERO, scl := Vector3.ONE) -> void:
		var basis := Basis.from_euler(rot).scaled(scl * s)
		parts.append([mesh, Transform3D(basis, pos * s), col])
	var cone := func(top_r: float, bot_r: float, h: float) -> CylinderMesh:
		var m := CylinderMesh.new()
		m.top_radius = top_r
		m.bottom_radius = bot_r
		m.height = h
		m.radial_segments = 10
		return m
	var ball := func(r: float) -> SphereMesh:
		var m := SphereMesh.new()
		m.radius = r
		m.height = r * 2.0
		m.radial_segments = 10
		m.rings = 6
		return m
	var capsule := func(r: float, h: float) -> CapsuleMesh:
		var m := CapsuleMesh.new()
		m.radius = r
		m.height = h
		m.radial_segments = 8
		m.rings = 3
		return m
	var box := func(size: Vector3) -> BoxMesh:
		var m := BoxMesh.new()
		m.size = size
		return m
	# Cloak/skirt cone, torso, belt, head.
	add.call(cone.call(0.15, float(spec["flare"]), 0.84),
			Vector3(0, 0.42, 0), cloak)
	add.call(capsule.call(0.19, 0.74), Vector3(0, 1.08, 0), torso)
	add.call(capsule.call(0.11, 0.54), Vector3(0, 1.31, 0), torso,
			Vector3(0, 0, PI / 2.0)) # shoulder bar
	add.call(cone.call(0.20, 0.21, 0.08), Vector3(0, 0.84, 0), accent)
	add.call(ball.call(0.155), Vector3(0, 1.55, 0), skin,
			Vector3.ZERO, Vector3(0.92, 1.08, 0.98))
	# Arms angled down-out + skin hands (generic NPC greybox
	# silhouette, 31 — NOT Elyra, who wears black cloth gloves
	# with gold trim per 2026-12-28 lock, LEDGER D15).
	for side in [-1.0, 1.0]:
		add.call(capsule.call(0.065, 0.58), Vector3(0.28 * side, 1.02, 0),
				torso, Vector3(0, 0, -0.16 * side))
		add.call(ball.call(0.052), Vector3(0.33 * side, 0.72, 0.02), skin)
	match String(spec["hat"]):
		"hood":
			add.call(cone.call(0.03, 0.20, 0.32), Vector3(0, 1.65, -0.04),
					cloak, Vector3(-0.12, 0, 0))
			add.call(cone.call(0.20, 0.30, 0.22), Vector3(0, 1.34, 0), cloak)
		"hat":
			add.call(cone.call(0.27, 0.27, 0.035), Vector3(0, 1.63, 0), accent)
			add.call(cone.call(0.10, 0.155, 0.18), Vector3(0, 1.73, 0), cloak)
		"cap":
			add.call(ball.call(0.155), Vector3(0, 1.60, -0.02), accent,
					Vector3.ZERO, Vector3(1, 0.55, 1))
			add.call(box.call(Vector3(0.20, 0.03, 0.14)),
					Vector3(0, 1.60, 0.16), accent)
		"bun":
			add.call(ball.call(0.155), Vector3(0, 1.59, -0.03), hair,
					Vector3.ZERO, Vector3(1, 0.8, 1))
			add.call(ball.call(0.075), Vector3(0, 1.70, -0.11), hair)
		_: # hair bob, offset back so the face reads
			add.call(ball.call(0.16), Vector3(0, 1.58, -0.035), hair,
					Vector3.ZERO, Vector3(1, 0.95, 1))
	for extra: String in spec["extras"]:
		match extra:
			"scarf":
				add.call(cone.call(0.135, 0.16, 0.12),
						Vector3(0, 1.37, 0), accent)
			"apron":
				add.call(box.call(Vector3(0.27, 0.52, 0.04)),
						Vector3(0, 0.96, 0.185), accent, Vector3(0.10, 0, 0))
			"pack":
				add.call(box.call(Vector3(0.30, 0.40, 0.16)),
						Vector3(0, 1.12, -0.24), accent)
			"staff":
				add.call(cone.call(0.02, 0.02, 1.55),
						Vector3(0.37, 0.78, 0.06), hair)
				add.call(ball.call(0.055), Vector3(0.37, 1.60, 0.06), accent)
	return _merge_parts(parts)


func _merge_parts(parts: Array) -> ArrayMesh:
	var verts := PackedVector3Array()
	var normals := PackedVector3Array()
	var colors := PackedColorArray()
	var indices := PackedInt32Array()
	for part: Array in parts:
		var arrays: Array = (part[0] as PrimitiveMesh).get_mesh_arrays()
		var xf: Transform3D = part[1]
		var col: Color = part[2]
		var pv: PackedVector3Array = arrays[Mesh.ARRAY_VERTEX]
		var pn: PackedVector3Array = arrays[Mesh.ARRAY_NORMAL]
		var base := verts.size()
		for i in pv.size():
			verts.append(xf * pv[i])
			normals.append((xf.basis * pn[i]).normalized())
			colors.append(col)
		var pi: Variant = arrays[Mesh.ARRAY_INDEX]
		if pi != null and not (pi as PackedInt32Array).is_empty():
			for idx: int in pi:
				indices.append(base + idx)
		else:
			for i in pv.size():
				indices.append(base + i)
	var out: Array = []
	out.resize(Mesh.ARRAY_MAX)
	out[Mesh.ARRAY_VERTEX] = verts
	out[Mesh.ARRAY_NORMAL] = normals
	out[Mesh.ARRAY_COLOR] = colors
	out[Mesh.ARRAY_INDEX] = indices
	var mesh := ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, out)
	return mesh


## All NPC contact discs in one MultiMesh draw (unchanged).
func _build_shadow_discs() -> void:
	if _shadow_xfs.is_empty():
		return
	var disc := CylinderMesh.new()
	disc.top_radius = 0.34
	disc.bottom_radius = 0.34
	disc.height = 0.02
	disc.radial_segments = 16
	var smat := StandardMaterial3D.new()
	smat.albedo_color = Color(0.08, 0.09, 0.07, 0.42)
	smat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	smat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	disc.material = smat
	var mm := MultiMesh.new()
	mm.transform_format = MultiMesh.TRANSFORM_3D
	mm.mesh = disc
	mm.instance_count = _shadow_xfs.size()
	var disc_aabb := AABB(Vector3(-0.34, -0.01, -0.34),
			Vector3(0.68, 0.02, 0.68))
	var aabb := _shadow_xfs[0] * disc_aabb
	for i in _shadow_xfs.size():
		mm.set_instance_transform(i, _shadow_xfs[i])
		aabb = aabb.merge(_shadow_xfs[i] * disc_aabb)
	for id: String in ROUTES: # movers carry their disc with them
		for leg: Array in ROUTES[id]:
			aabb = aabb.merge(Transform3D(Basis.IDENTITY,
					(leg[0] as Vector3) + Vector3(0, 0.02, 0))
					* disc_aabb)
	var mmi := MultiMeshInstance3D.new()
	mmi.name = "NpcShadowDiscs"
	mmi.multimesh = mm
	mmi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	mmi.custom_aabb = aabb.grow(0.25)
	_discs = mmi
	RegionModels._apply_range(mmi, 0.0, CULL_END)
	add_child(mmi)


## Pure idle pose offset for one NPC at time t (seconds).
static func pose_at(id: String, t: float) -> Vector3:
	var phase := float(hash(id) % 628) / 100.0
	return Vector3(sin(t * 0.9 + phase) * SWAY_M,
			absf(sin(t * 1.8 + phase)) * BOB_M, 0.0)


## Pure ambient pose for a route NPC at time t: walks ROUTES
## legs at WALK_SPEED, dwells at each POI facing the plaza.
## Returns {pos, yaw, moving}; named/unknown ids hold home.
static func route_pose(id: String, t: float) -> Dictionary:
	if not ROUTES.has(id):
		var home: Vector3 = STAGED.get(id,
				DETAILED_STAGED.get(id, Vector3.ZERO))
		return {"pos": home, "yaw": atan2(-home.x, 2.0 - home.z),
				"moving": false}
	var legs: Array = ROUTES[id]
	var speed := float(WALK_SPEED.get(id, 0.85))
	var period := 0.0
	for i in legs.size():
		var a: Vector3 = legs[i][0]
		var b: Vector3 = legs[(i + 1) % legs.size()][0]
		period += float(legs[i][1]) + a.distance_to(b) / speed
	var tt := fposmod(t, period)
	for i in legs.size():
		var a: Vector3 = legs[i][0]
		var b: Vector3 = legs[(i + 1) % legs.size()][0]
		var dwell := float(legs[i][1])
		if tt < dwell:
			var to_plaza := Vector3(0, 0, 2) - a
			return {"pos": a, "moving": false,
					"yaw": atan2(to_plaza.x, to_plaza.z)}
		tt -= dwell
		var walk := a.distance_to(b) / speed
		if tt < walk:
			var dir := b - a
			return {"pos": a.lerp(b, tt / walk), "moving": true,
					"yaw": atan2(dir.x, dir.z)}
		tt -= walk
	return {"pos": legs[0][0], "yaw": 0.0, "moving": false}


## Live ambient pose for sprite layers (CAST8-04): route_pose
## at this staging's clock plus flat velocity (zero on dwell /
## talk-freeze, WALK_SPEED along the leg while travelling), so
## a bound sprite plays walk vs idle by actual speed and its
## node follows the same pose as the kit body. Non-route ids
## hold their staged home at speed 0.
func ambient_pose(id: String) -> Dictionary:
	var pose := route_pose(id, _time)
	var velocity := Vector3.ZERO
	if bool(pose["moving"]) and not is_talk_frozen(id):
		var yaw := float(pose["yaw"])
		velocity = Vector3(sin(yaw), 0.0, cos(yaw)) \
				* float(WALK_SPEED.get(id, 0.85))
	if is_talk_frozen(id):
		pose["pos"] = _frozen_pos.get(id, pose["pos"])
		pose["moving"] = false
	pose["velocity"] = velocity
	pose["speed"] = velocity.length()
	return pose


static func route_period(id: String) -> float:
	if not ROUTES.has(id):
		return 0.0
	var legs: Array = ROUTES[id]
	var speed := float(WALK_SPEED.get(id, 0.85))
	var period := 0.0
	for i in legs.size():
		period += float(legs[i][1]) + (legs[i][0] as Vector3) \
				.distance_to(legs[(i + 1) % legs.size()][0]) / speed
	return period


## Yield offset: push body away from focus inside SIDESTEP_RANGE,
## scaled to SIDESTEP_MAX at contact, zero beyond (47 never-block).
static func sidestep_offset(body: Vector3, focus: Vector3) -> Vector3:
	var away := body - focus
	away.y = 0.0
	var d := away.length()
	if d >= SIDESTEP_RANGE:
		return Vector3.ZERO
	if d < 0.05: # dead-on: step toward plaza side, deterministic
		away = Vector3(0.7, 0, 0.7)
		d = away.length()
	return away / d * SIDESTEP_MAX * (1.0 - d / SIDESTEP_RANGE)


## Dialogue lane hook: hold one NPC (or "all") in place + facing
## player while talked to; release resumes the loop in phase.
## "all" covers kit bodies AND detailed route sprites (cycle6:
## main freezes everyone for dialogue, so a detailed walker
## must hold mid-leg too, not stroll through the conversation).
func set_talk_freeze(id: String, frozen: bool) -> void:
	if id == "all":
		for sid: String in staged_ids:
			set_talk_freeze(sid, frozen)
		for sid: String in DETAILED_STAGED:
			set_talk_freeze(sid, frozen)
		return
	if frozen and (staged_ids.has(id)
			or DETAILED_STAGED.has(id)):
		_talk_frozen[id] = true
		# Capture the route pose, not the body node: placeholder
		# detailed bodies follow ambient_pose with bob/sidestep
		# and may not have ticked at this clock yet.
		_frozen_pos[id] = ambient_pose(id)["pos"] \
				if ROUTES.has(id) else npc_world_pos(id)
	else:
		_talk_frozen.erase(id)
		_frozen_pos.erase(id)


func is_talk_frozen(id: String) -> bool:
	return bool(_talk_frozen.get(id, false))


## Current body position (route/sidestep aware) for prompt or
## staging alignment by the integrator; home if not staged.
## Detailed route sprites have no kit node: their live ambient
## pose (talk-freeze aware) is the position, never origin.
func npc_world_pos(id: String) -> Vector3:
	var body := get_node_or_null("NPC_" + id) as MeshInstance3D
	if body != null:
		return body.position
	if ROUTES.has(id) or DETAILED_STAGED.has(id):
		return ambient_pose(id)["pos"]
	return STAGED.get(id, Vector3.ZERO)


## Ground-plane distance (prompt radii are flat, main _near_alba).
static func flat_gap(a: Vector3, b: Vector3) -> float:
	var d := a - b
	d.y = 0.0
	return d.length()


## Grade every named body against its authored prompt. Caller
## supplies prompt_id -> Vector3 from the owning source, so this
## stays honest when registry/main positions move. One row per
## named NPC: {npc_id, prompt_id, source, status, gap_m,
## body_pos, recommended_pos}. Status: aligned (marker on body),
## reachable (prompt fires facing body, marker off body),
## misaligned (unreachable from body), no_prompt, or
## missing_position (link exists, caller gave no position).
## recommended_pos is always the body post: named cast is
## findable there (47), so the prompt moves, never the person.
func prompt_alignment(prompt_positions: Dictionary) -> Array:
	var rows: Array = []
	for id: String in NAMES:
		var link: Array = PROMPT_LINKS.get(id, ["", "none"])
		var prompt_id := String(link[0])
		var row := {"npc_id": id, "prompt_id": prompt_id,
				"source": String(link[1]), "status": "no_prompt",
				"gap_m": -1.0, "body_pos": STAGED[id],
				"recommended_pos": STAGED[id]}
		if prompt_id != "":
			if not prompt_positions.has(prompt_id):
				row["status"] = "missing_position"
			else:
				var gap := flat_gap(STAGED[id],
						prompt_positions[prompt_id])
				row["gap_m"] = gap
				row["status"] = "aligned" \
						if gap <= PROMPT_ALIGNED_M else (
						"reachable" if gap <= PROMPT_REACHABLE_M
						else "misaligned")
		rows.append(row)
	return rows


## World marker point for a prompt over this body: live position
## (sidestep/route aware) above the nameplate. ZERO if unknown;
## check STAGED.has(id) first, never render a marker at origin.
func prompt_anchor_pos(id: String) -> Vector3:
	if not STAGED.has(id):
		return Vector3.ZERO
	var spec := CastCatalog.npc_body_spec(id)
	var height := float(spec.get("height", HEIGHT_M))
	return npc_world_pos(id) + Vector3(0, height + 0.55, 0)


## One-target talk pick (42 s1/s5): nearest named NPC inside
## PROMPT_ENTER_M of focus, incumbent kept inside PROMPT_DROP_M
## unless a challenger is clearly nearer (0.3 m persistence, so
## standing between Nia/Maren cannot flicker the prompt).
## positions: npc_id -> Vector3 (live or staged); ambient
## villagers and unknown ids are never candidates. "" = none.
static func prompt_candidate(focus: Vector3,
		positions: Dictionary, current_id := "") -> String:
	var ids: Array = positions.keys()
	ids.sort() # deterministic tie-break: smaller id wins
	var best := ""
	var best_dist := INF
	var current_dist := INF
	for id: String in ids:
		if not NAMES.has(id):
			continue
		var dist := flat_gap(focus, positions[id])
		if id == current_id:
			current_dist = dist
		if dist <= PROMPT_ENTER_M and dist < best_dist:
			best = id
			best_dist = dist
	if current_id != "" and NAMES.has(current_id) \
			and current_dist <= PROMPT_DROP_M \
			and (best == "" or best == current_id
			or best_dist >= current_dist - 0.3):
		return current_id
	return best


## prompt_candidate over live staged bodies (named cast only).
func prompt_candidate_at(focus: Vector3,
		current_id := "") -> String:
	var positions := {}
	for id: String in NAMES:
		if staged_ids.has(id):
			positions[id] = npc_world_pos(id)
	return prompt_candidate(focus, positions, current_id)


## Every body post the audit grades against: kit STAGED +
## detailed DETAILED_STAGED. Villager route POIs are added by
## orphan_prompt_audit itself (movers pass prompts transiently).
static func all_body_posts() -> Dictionary:
	var posts := {}
	for id: String in STAGED:
		posts[id] = STAGED[id]
	for id: String in DETAILED_STAGED:
		posts[id] = DETAILED_STAGED[id]
	return posts


## Grade unclaimed service prompts against their nearest body.
## Caller supplies prompt_id -> Vector3 from the owning source;
## prompts claimed in PROMPT_LINKS are skipped (cycle10 grades
## those), unknown/absent ids are skipped (never guessed).
## One row per audited prompt, sorted by prompt_id:
## {prompt_id, nearest_body, gap_m, status}. Status:
## near_unclaimed_body (gap <= PROMPT_REACHABLE_M: prompt fires
## facing that body, reads as theirs — level/cast decision:
## claim it, move it, or accept the pairing) or orphan_clear
## (stall/object prompt with no body in reach, by design or
## awaiting a body). Nearest gap for T3 villagers is the min
## over home + route POIs, so transient pass-bys are graded too.
static func orphan_prompt_audit(prompt_positions: Dictionary) -> Array:
	var claimed: Array[String] = []
	for id: String in PROMPT_LINKS:
		var prompt_id := String(PROMPT_LINKS[id][0])
		if prompt_id != "":
			claimed.append(prompt_id)
	var posts := all_body_posts()
	var ids: Array = prompt_positions.keys()
	ids.sort() # deterministic row order
	var rows: Array = []
	for prompt_id: String in ids:
		if claimed.has(prompt_id):
			continue
		var prompt_pos: Vector3 = prompt_positions[prompt_id]
		var nearest := ""
		var gap := INF
		for body_id: String in posts:
			var d := flat_gap(prompt_pos, posts[body_id])
			if ROUTES.has(body_id):
				for leg: Array in ROUTES[body_id]:
					d = minf(d, flat_gap(prompt_pos, leg[0]))
			if d < gap or (d == gap and body_id < nearest):
				gap = d
				nearest = body_id
		rows.append({"prompt_id": prompt_id,
				"nearest_body": nearest, "gap_m": gap,
				"status": "near_unclaimed_body" \
						if gap <= PROMPT_REACHABLE_M
						else "orphan_clear"})
	return rows


## Sway/breath + face focus (player pos) when near, else home yaw.
## T3 villagers follow route_pose; talk-frozen hold position;
## movers beyond LOGIC_LOD_RANGE of focus hold (logic LOD, 47).
## focus null = no player known (tests/capture), home facing.
func tick_animation(t: float, focus: Variant = null) -> void:
	_time = t
	for id: String in staged_ids + placeholder_ids:
		var body := get_node_or_null("NPC_" + id) as MeshInstance3D
		if body == null:
			continue
		var base: Vector3 = _base_pos[id]
		var target_yaw := float(_home_yaw[id])
		var moving := false
		if ROUTES.has(id):
			var far: bool = focus is Vector3 and \
					(base - (focus as Vector3)).length() \
					> LOGIC_LOD_RANGE
			if not far:
				var pose := route_pose(id, t)
				base = pose["pos"]
				target_yaw = float(pose["yaw"])
				moving = bool(pose["moving"])
		if is_talk_frozen(id):
			base = _frozen_pos.get(id, base)
			moving = false
		# Sidestep yield, smoothed so bodies glide, never pop.
		var want := Vector3.ZERO
		if focus is Vector3 and not is_talk_frozen(id):
			want = sidestep_offset(base, focus)
		var cur: Vector3 = _sidestep.get(id, Vector3.ZERO)
		cur = cur.lerp(want, 0.18)
		_sidestep[id] = cur
		if focus is Vector3 and not moving:
			var to_focus: Vector3 = (focus as Vector3) - base
			to_focus.y = 0.0
			if to_focus.length() <= FACE_RANGE \
					and to_focus.length() > 0.05:
				target_yaw = atan2(to_focus.x, to_focus.z)
		_yaw[id] = lerp_angle(float(_yaw[id]), target_yaw, 0.12)
		var phase := float(hash(id) % 628) / 100.0
		var breath := 1.0 + sin(t * 1.8 + phase) * 0.012
		var roll := sin(t * 0.9 + phase) * 0.025
		var bob := pose_at(id, t)
		if moving: # walk bob replaces idle sway while travelling
			bob = Vector3(0, absf(sin(t * 7.0 + phase)) * 0.035, 0)
		body.position = base + cur + bob
		body.basis = Basis(Vector3.UP, float(_yaw[id])) \
				* Basis(Vector3.BACK, roll) \
				* Basis.from_scale(Vector3(1.0, breath, 1.0))
		if _discs != null and _disc_index.has(id):
			_discs.multimesh.set_instance_transform(
					int(_disc_index[id]), Transform3D(
							Basis.IDENTITY, base + cur
							+ Vector3(0, 0.02, 0)))


func _process(delta: float) -> void:
	if staged_ids.is_empty():
		return
	var focus: Variant = null
	var parent := get_parent()
	if parent != null:
		var player := parent.get_node_or_null("ElyraProto") as Node3D
		if player != null:
			focus = player.global_position - global_position
	tick_animation(_time + delta, focus)
