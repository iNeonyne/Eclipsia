## PROTO greybox only — Ch3 West (roadmap doc06 C3). Primitives/markers/
## collision/Area3D volumes only: NO models, art, dialogue or canon text.
## S->N route: spawn -> scout naming court -> severance-limit pocket ->
## corrupted sanctuary (existing, cleansed in place) -> visible diegetic
## arena gate (no invisible walls) -> Ashwing arena (octagon, boss/Nia-
## shield/Elyra markers) -> exit. Integrator: bind state + persist on
## flag_changed; combat calls resolve_ashwing_survived() (Ashwing lives).
@tool
extends Node3D
signal flag_changed(flag: String, result: Dictionary)
var state: Dictionary = {}
var _gate_body: StaticBody3D
var _gate_mesh: MeshInstance3D

func _ready() -> void:
	if state.is_empty():
		state = SaveGame.default_state()
		state["chapter"] = 3
	_build()

func _mat(c: Color) -> StandardMaterial3D:
	var m := StandardMaterial3D.new(); m.albedo_color = c; m.roughness = 1.0
	if c == Color(1, 0.75, 0.2):
		m.emission_enabled = true; m.emission = c; m.emission_energy_multiplier = 1.6
	return m

func _box(parent: Node3D, n: String, pos: Vector3, size: Vector3, c: Color,
		collide := false, yaw := 0.0) -> MeshInstance3D:
	var bm := BoxMesh.new(); bm.size = size
	var mi := MeshInstance3D.new(); mi.name = n; mi.mesh = bm
	mi.position = pos; mi.rotation.y = yaw; mi.material_override = _mat(c)
	parent.add_child(mi)
	if collide:
		var b := StaticBody3D.new(); b.name = n + "Collision"
		b.position = pos; b.rotation.y = yaw
		var cs := CollisionShape3D.new(); var s := BoxShape3D.new()
		s.size = size; cs.shape = s; b.add_child(cs); parent.add_child(b)
	return mi

func _marker(parent: Node3D, n: String, pos: Vector3) -> Marker3D:
	var mk := Marker3D.new(); mk.name = n; mk.position = pos; parent.add_child(mk)
	_box(mk, "Pole", Vector3(0, 0.5, 0), Vector3(0.08, 1, 0.08), Color(0.4, 0.32, 0.24))
	var sm := SphereMesh.new(); sm.radius = 0.18; sm.height = 0.36
	var mi := MeshInstance3D.new(); mi.name = "Bead"; mi.mesh = sm
	mi.position = Vector3(0, 1.15, 0); mi.material_override = _mat(Color(1, 0.75, 0.2))
	mk.add_child(mi)
	return mk

func _trigger(parent: Node3D, n: String, pos: Vector3, size: Vector3, flag: String) -> Area3D:
	var a := Area3D.new(); a.name = n; a.position = pos
	a.set_meta("ch3_flag", flag)
	var cs := CollisionShape3D.new(); var s := BoxShape3D.new(); s.size = size
	cs.shape = s; a.add_child(cs); parent.add_child(a)
	a.body_entered.connect(_on_trigger.bind(flag))
	return a

func _on_trigger(_body: Node3D, flag: String) -> void:
	advance(flag)

func advance(flag: String) -> Dictionary:
	var r := Chapter3Quest.advance(state, flag)
	if bool(r["ok"]):
		if flag == Chapter3Quest.F_ARENA:
			_set_gate_locked(true) # visible gate closes behind player
		if flag == Chapter3Quest.F_SURVIVED:
			_set_gate_locked(false)
		flag_changed.emit(flag, r)
	return r

func resolve_ashwing_survived() -> Dictionary:
	return advance(Chapter3Quest.F_SURVIVED)

func _set_gate_locked(locked: bool) -> void:
	if _gate_body:
		_gate_body.set_deferred("collision_layer", 1 if locked else 0)
		_gate_mesh.visible = locked

func _build() -> void:
	for ch in get_children():
		if ch.name == "PROTO_Generated": ch.queue_free()
	var r := Node3D.new(); r.name = "PROTO_Generated"; add_child(r)
	_box(r, "PROTO_Ground", Vector3(0, -0.5, -6), Vector3(44, 1, 76), Color(0.42, 0.46, 0.38), true)
	_box(r, "PROTO_Route", Vector3(0, 0.03, 2), Vector3(5, 0.06, 58), Color(0.55, 0.5, 0.44))
	# Perimeter collision (visible low walls, diegetic bounds).
	for spec in [[Vector3(-21, 1, -6), Vector3(1, 2, 76)], [Vector3(21, 1, -6), Vector3(1, 2, 76)],
			[Vector3(0, 1, 31), Vector3(44, 2, 1)], [Vector3(0, 1, -43), Vector3(44, 2, 1)]]:
		_box(r, "PROTO_BoundWall", spec[0], spec[1], Color(0.5, 0.48, 0.46), true)
	_marker(r, "Spawn_Elyra", Vector3(0, 0, 26))
	_marker(r, "Sanctuary_Respawn", Vector3(-8, 0, 22))
	# Scout naming court: Vey + scouts face Elyra/Nia/Maren (silent) markers.
	_box(r, "PROTO_NamingCourt", Vector3(0, 0.06, 16), Vector3(16, 0.12, 10), Color(0.62, 0.58, 0.52))
	for spec in [["Marker_Vey", Vector3(-3, 0, 12)], ["Marker_ScoutA", Vector3(0, 0, 11)],
			["Marker_ScoutB", Vector3(3, 0, 12)], ["Marker_ElyraNaming", Vector3(0, 0, 18)],
			["Marker_NiaNaming", Vector3(-2, 0, 19)], ["Marker_MarenSilent", Vector3(2.5, 0, 19.5)]]:
		_marker(r, spec[0], spec[1])
	_trigger(r, "Trigger_ScoutsNamed", Vector3(0, 1, 16), Vector3(14, 2, 8), Chapter3Quest.F_SCOUTS)
	# Severance-limit pocket (playable limit before death) + sanctuary.
	_box(r, "PROTO_SeverancePocket", Vector3(-10, 0.06, 2), Vector3(12, 0.12, 10), Color(0.45, 0.4, 0.5))
	_marker(r, "Marker_SeveranceTarget", Vector3(-10, 0, 0))
	_trigger(r, "Trigger_SeveranceLimit", Vector3(-10, 1, 2), Vector3(11, 2, 9), Chapter3Quest.F_SEVERANCE)
	_box(r, "PROTO_CorruptedSanctuary", Vector3(10, 1.5, 2), Vector3(6, 3, 6), Color(0.55, 0.5, 0.62), true)
	_marker(r, "Marker_SanctuaryCleanse", Vector3(10, 0, 7))
	_trigger(r, "Trigger_SanctuaryCleanse", Vector3(10, 1, 6), Vector3(10, 2, 6), Chapter3Quest.F_CLEANSED)
	# Arena gate at z=-12: visible slab, open until arena trigger locks it.
	_box(r, "PROTO_GatePostL", Vector3(-3.5, 1.5, -12), Vector3(1, 3, 1), Color(0.5, 0.48, 0.46), true)
	_box(r, "PROTO_GatePostR", Vector3(3.5, 1.5, -12), Vector3(1, 3, 1), Color(0.5, 0.48, 0.46), true)
	for side in [-1.0, 1.0]:
		_box(r, "PROTO_GateWall", Vector3(side * 12, 1.5, -12), Vector3(18, 3, 1), Color(0.5, 0.48, 0.46), true)
	_gate_mesh = _box(r, "PROTO_ArenaGateSlab", Vector3(0, 1.5, -12), Vector3(6, 3, 0.6), Color(0.35, 0.3, 0.38))
	_gate_body = StaticBody3D.new(); _gate_body.name = "ArenaGateCollision"
	_gate_body.position = Vector3(0, 1.5, -12)
	var gcs := CollisionShape3D.new(); var gs := BoxShape3D.new()
	gs.size = Vector3(6, 3, 0.6); gcs.shape = gs; _gate_body.add_child(gcs); r.add_child(_gate_body)
	_set_gate_locked(false)
	# Ashwing arena: octagon walls r=13 centre (0,-28), gap only at gate side.
	var centre := Vector3(0, 0, -28)
	for i in 8:
		var ang := TAU * float(i) / 8.0
		var p := centre + Vector3(sin(ang), 0, cos(ang)) * 13.0
		if p.z > -16.0: continue # south opening aligns with gate route
		_box(r, "PROTO_ArenaWall", p + Vector3(0, 1.5, 0), Vector3(10.5, 3, 1), Color(0.48, 0.44, 0.44), true, ang)
	_box(r, "PROTO_ArenaFloor", centre + Vector3(0, 0.04, 0), Vector3(24, 0.08, 24), Color(0.58, 0.52, 0.48))
	_marker(r, "Spawn_AshwingBoss", centre + Vector3(0, 0, -7))
	_marker(r, "Marker_ElyraArena", centre + Vector3(0, 0, 6))
	_marker(r, "Marker_NiaShield", centre + Vector3(0, 0, 4.5)) # between boss and Elyra
	_marker(r, "Marker_ExitNorth", Vector3(0, 0, -41))
	_trigger(r, "Trigger_ArenaEntered", Vector3(0, 1, -16), Vector3(10, 2, 5), Chapter3Quest.F_ARENA)
	_trigger(r, "Trigger_NiaShield", centre + Vector3(0, 1, 5), Vector3(8, 2, 5), Chapter3Quest.F_NIA)
	_trigger(r, "Trigger_EntityNoticed", centre + Vector3(0, 1, 2), Vector3(10, 2, 5), Chapter3Quest.F_ENTITY)
	_trigger(r, "Trigger_Ch3Close", Vector3(0, 1, -40), Vector3(10, 2, 5), Chapter3Quest.F_CLOSE)
