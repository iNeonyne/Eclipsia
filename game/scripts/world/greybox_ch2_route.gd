## PROTO/PREP greybox only — Ch2 route (Playbooks 06 Step 4, 66 flags).
## Roadmap doc06: C2 West/Aldenmere, Gate-Widow, Sword+Cinder Halo; Ch2
## prep authorises no gate/integration claim, dialogue not authorised.
## Route S->N: Briarford edge -> Millow (major POI, no settlement systems)
## -> Aldenmere gate (diegetic lock volume) -> Marble Ruin court ->
## falling-masonry / protect-Nia pocket -> Gate-Widow arena -> return.
## Primitives+collision+markers+Area3D triggers only. NO art/models.
## Integrator: connect zone_event -> Ch2CinderHaloQuest.on_event(state, e).
@tool
extends Node3D

signal zone_event(event: String)

const C_GROUND := Color(0.42, 0.48, 0.38)
const C_ROAD := Color(0.55, 0.50, 0.44)
const C_MARBLE := Color(0.78, 0.76, 0.70)
const C_WALL := Color(0.66, 0.62, 0.58)
const C_ROOF := Color(0.38, 0.32, 0.30)
const C_WOOD := Color(0.45, 0.36, 0.28)
const C_LEAF := Color(0.34, 0.50, 0.32)
const C_MARKER := Color(1.0, 0.75, 0.20)
const C_DANGER := Color(0.85, 0.25, 0.20)
const C_CRYSTAL := Color(0.75, 0.95, 1.0)

var _mats: Dictionary = {}
var _root: Node3D


func _ready() -> void:
	_build()


func _mat(c: Color, emissive: bool = false) -> StandardMaterial3D:
	var key := str(c) + str(emissive)
	if _mats.has(key):
		return _mats[key]
	var m := StandardMaterial3D.new()
	m.albedo_color = c
	m.roughness = 1.0
	if emissive:
		m.emission_enabled = true
		m.emission = c
		m.emission_energy_multiplier = 1.6
	_mats[key] = m
	return m


func _box(parent: Node3D, node_name: String, pos: Vector3, size: Vector3,
		c: Color, rot_y: float = 0.0, collide: bool = false) -> MeshInstance3D:
	var bm := BoxMesh.new()
	bm.size = size
	var mi := MeshInstance3D.new()
	mi.name = node_name
	mi.mesh = bm
	mi.position = pos
	mi.rotation.y = rot_y
	mi.material_override = _mat(c)
	parent.add_child(mi)
	if collide:
		var body := StaticBody3D.new()
		body.name = node_name + "_Collision"
		body.position = pos
		body.rotation.y = rot_y
		var cs := CollisionShape3D.new()
		var s := BoxShape3D.new()
		s.size = size
		cs.shape = s
		body.add_child(cs)
		parent.add_child(body)
	return mi


func _cyl(pos: Vector3, radius: float, height: float, c: Color,
		collide: bool = false, node_name: String = "PROTO_Cyl") -> void:
	var cm := CylinderMesh.new()
	cm.bottom_radius = radius
	cm.top_radius = radius
	cm.height = height
	cm.radial_segments = 14
	var mi := MeshInstance3D.new()
	mi.name = node_name
	mi.mesh = cm
	mi.position = pos
	mi.material_override = _mat(c)
	_root.add_child(mi)
	if collide:
		var body := StaticBody3D.new()
		body.name = node_name + "_Collision"
		body.position = pos
		var cs := CollisionShape3D.new()
		var s := CylinderShape3D.new()
		s.radius = radius
		s.height = height
		cs.shape = s
		body.add_child(cs)
		_root.add_child(body)


func _marker(node_name: String, pos: Vector3, c: Color = C_MARKER) -> void:
	var mk := Marker3D.new()
	mk.name = node_name
	mk.position = pos
	_root.add_child(mk)
	_box(mk, "Pole", Vector3(0, 0.5, 0), Vector3(0.08, 1.0, 0.08), C_WOOD)
	var sm := SphereMesh.new()
	sm.radius = 0.18
	sm.height = 0.36
	var bead := MeshInstance3D.new()
	bead.name = "Bead"
	bead.mesh = sm
	bead.position = Vector3(0, 1.15, 0)
	bead.material_override = _mat(c, true)
	mk.add_child(bead)


## Non-blocking story trigger; quest machine refuses early/out-of-order.
func _trigger(event: String, pos: Vector3, size: Vector3) -> void:
	var area := Area3D.new()
	area.name = "Trigger_" + event
	area.position = pos
	area.set_meta("ch2_event", event)
	var cs := CollisionShape3D.new()
	var s := BoxShape3D.new()
	s.size = size
	cs.shape = s
	area.add_child(cs)
	_root.add_child(area)
	if not Engine.is_editor_hint():
		area.body_entered.connect(func(_b: Node3D) -> void:
			zone_event.emit(event))


func _house(pos: Vector3, size: Vector3, rot_y: float) -> void:
	var h := Node3D.new()
	h.name = "PROTO_MillowMass"
	h.position = pos
	h.rotation.y = rot_y
	_root.add_child(h)
	_box(h, "Walls", Vector3(0, size.y * 0.5, 0), size, C_WALL, 0, true)
	_box(h, "Roof", Vector3(0, size.y + 0.35, 0),
		Vector3(size.x + 0.6, 0.7, size.z + 0.6), C_ROOF)
	_box(h, "Door", Vector3(0, 0.85, size.z * 0.5 + 0.03),
		Vector3(0.9, 1.7, 0.08), C_WOOD)


func _build() -> void:
	for child in get_children():
		if child.name == "PROTO_Generated":
			child.queue_free()
	_root = Node3D.new()
	_root.name = "PROTO_Generated"
	add_child(_root)

	_box(_root, "PROTO_Ground", Vector3(0, -0.5, -4), Vector3(56, 1, 96),
		C_GROUND, 0, true)
	# Curved-ish road: overlapping slabs S spawn -> Millow -> gate -> court.
	var road := [Vector3(2, 0, 38), Vector3(-2, 0, 26), Vector3(0, 0, 14),
		Vector3(3, 0, 2), Vector3(0, 0, -10), Vector3(0, 0, -24),
		Vector3(0, 0, -38)]
	for i in road.size() - 1:
		var seg: Vector3 = road[i + 1] - road[i]
		_box(_root, "PROTO_RoadSeg", (road[i] + road[i + 1]) * 0.5
			+ Vector3(0, 0.03, 0), Vector3(3.4, 0.06, seg.length() + 1.2),
			C_ROAD, atan2(seg.x, seg.z))

	# Millow major POI: few masses, well, repairer door anchor; off-road.
	_house(Vector3(-8, 0, 16), Vector3(5, 3.2, 4.2), deg_to_rad(15))
	_house(Vector3(8.5, 0, 12), Vector3(4.6, 3.0, 4.0), deg_to_rad(-20))
	_house(Vector3(-7.5, 0, 9), Vector3(4.2, 2.8, 3.8), deg_to_rad(-8))
	_cyl(Vector3(4.5, 0.45, 16), 1.0, 0.9, C_WALL, true, "PROTO_MillowWell")
	for p in [Vector3(-14, 0, 22), Vector3(14, 0, 20), Vector3(-15, 0, 2),
			Vector3(15, 0, -2), Vector3(-13, 0, -18), Vector3(14, 0, -30)]:
		_cyl(p + Vector3(0, 0.7, 0), 0.16, 1.4, C_WOOD, true, "PROTO_Trunk")
		_cyl(p + Vector3(0, 2.6, 0), 1.15, 2.8, C_LEAF, false, "PROTO_Canopy")

	# Aldenmere gate: twin towers + lintel; gate leaf is the diegetic lock
	# (integrator toggles its collision on story state; no invisible wall).
	for sx in [-4.2, 4.2]:
		_box(_root, "PROTO_GateTower", Vector3(sx, 3.0, -10),
			Vector3(3.2, 6.0, 3.2), C_MARBLE, 0, true)
	_box(_root, "PROTO_GateLintel", Vector3(0, 6.4, -10),
		Vector3(11.6, 1.2, 3.4), C_MARBLE, 0, true)
	_box(_root, "PROTO_GateLeaf_DiegeticLock", Vector3(0, 2.2, -10),
		Vector3(5.2, 4.4, 0.35), C_WOOD, 0, true)
	for sx in [-9.5, 9.5]: # flanking ruin walls funnel to the gate
		_box(_root, "PROTO_RuinWall", Vector3(sx, 1.8, -10),
			Vector3(7.5, 3.6, 1.0), C_MARBLE, 0, true)

	# Marble Ruin court: broken colonnade, fallen slabs (masonry source),
	# clear protect pocket centre, sanctuary CANDIDATE side alcove only
	# (not registered respawn/fast-travel; doc06 ledger undecided).
	_cyl(Vector3(0, 0.04, -24), 7.0, 0.08, C_MARBLE, false, "PROTO_Court")
	for i in 6:
		var a := deg_to_rad(30.0 + 60.0 * i)
		var p := Vector3(cos(a), 0, sin(a)) * 6.2 + Vector3(0, 0, -24)
		var h := 4.6 if i % 2 == 0 else 2.2 # broken rhythm
		_cyl(p + Vector3(0, h * 0.5, 0), 0.42, h, C_MARBLE, true,
			"PROTO_Column")
	for spec in [[-3.5, -20.5, 0.5], [3.8, -27.5, -0.4], [-4.2, -28.0, 1.1]]:
		_box(_root, "PROTO_FallenMasonry", Vector3(spec[0], 0.35, spec[1]),
			Vector3(2.6, 0.7, 1.4), C_MARBLE, spec[2], true)
	_box(_root, "PROTO_ThreatLintel", Vector3(0, 5.2, -21.5),
		Vector3(5.0, 0.8, 1.2), C_MARBLE, deg_to_rad(6), true)
	_box(_root, "PROTO_SanctuaryCandidatePlinth", Vector3(11, 0.5, -24),
		Vector3(2.4, 1.0, 2.4), C_MARBLE, 0, true)
	_box(_root, "PROTO_SanctuaryCandidateCrystal", Vector3(11, 1.8, -24),
		Vector3(0.5, 1.4, 0.5), C_CRYSTAL, deg_to_rad(45))

	# Gate-Widow arena N: open pocket, grave-marker slabs at rim (laid
	# down, not looted), two ingress gaps in low rim walls.
	_cyl(Vector3(0, 0.03, -42), 8.0, 0.06, Color(0.58, 0.46, 0.42), false,
		"PROTO_GateWidowArena")
	for sx in [-8.5, 8.5]:
		_box(_root, "PROTO_ArenaRim", Vector3(sx, 1.0, -42),
			Vector3(1.0, 2.0, 13), C_MARBLE, 0, true)
	_box(_root, "PROTO_ArenaRimN", Vector3(0, 1.0, -49.5),
		Vector3(18, 2.0, 1.0), C_MARBLE, 0, true)
	for i in 5:
		_box(_root, "PROTO_GraveMarker", Vector3(-6.0 + 3.0 * i, 0.7, -47.8),
			Vector3(0.9, 1.4, 0.25), C_MARBLE, deg_to_rad(-6 + 3 * i), true)

	# Markers + triggers (ids pinned in data/quests/ch2_cinder_halo.json).
	_marker("Marker_Spawn_Player", Vector3(2, 0, 38), Color(0.3, 1.0, 0.4))
	_marker("Marker_Ch2_MillowRoute", Vector3(0, 0, 14))
	_marker("Marker_NPC_MillowRepairerDoor", Vector3(-5.5, 0, 18.5), C_DANGER)
	_marker("Marker_Ch2_AldenmereGate", Vector3(0, 0, -7))
	_marker("Marker_Ch2_MasonryThreat", Vector3(0, 0, -21.5), C_DANGER)
	_marker("Marker_Ch2_NiaProtect", Vector3(0.8, 0, -23), C_DANGER)
	_marker("Marker_Ch2_CinderHaloShield", Vector3(0, 0, -24), C_CRYSTAL)
	_marker("Marker_SanctuaryCandidate_AldenmereApproach",
		Vector3(11, 0, -21.5), C_CRYSTAL)
	_marker("Marker_Ch2_GateWidowArena", Vector3(0, 0, -42), C_DANGER)
	_marker("Marker_Combat_Ingress_S", Vector3(0, 0, -35), C_DANGER)
	_marker("Marker_Ch2_CloseReturn", Vector3(2, 0, 36))
	_trigger("enter_millow_route", Vector3(0, 1.5, 14), Vector3(10, 3, 8))
	_trigger("enter_aldenmere_ruin", Vector3(0, 1.5, -13), Vector3(8, 3, 5))
	_trigger("masonry_threat", Vector3(0, 1.5, -21.5), Vector3(7, 3, 4))
	_trigger("protect_nia_choice", Vector3(0, 1.5, -23.2), Vector3(5, 3, 3))
	_trigger("cinder_halo_shield_succeeds", Vector3(0, 1.5, -24.6),
		Vector3(5, 3, 2.4))
	_trigger("gate_widow_defeated", Vector3(0, 1.5, -42), Vector3(12, 3, 12))
	_trigger("ch2_close", Vector3(2, 1.5, 36), Vector3(8, 3, 5))

	var label := Label3D.new()
	label.name = "PROTO_Label"
	label.text = "PROTO GREYBOX — Ch2 Millow/Aldenmere (prep, not final art)"
	label.position = Vector3(0, 9.5, -18)
	label.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	label.font_size = 96
	label.pixel_size = 0.01
	label.modulate = Color(1, 0.85, 0.3)
	_root.add_child(label)
