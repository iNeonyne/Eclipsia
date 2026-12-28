extends Node3D
## Standalone Lane D capture (NOT the game project): all 25 cast entries at
## world scale on a ground plane, iso ortho camera pitch -35.264 yaw 45,
## fixed-Y billboards + blob shadows + emissive overlays via cast_staging.gd.
## Run: xvfb-run blazium --path . --resolution 1920x1080
## Writes capture_lineup.png next to this script, then quits.

const Staging := preload("cast_staging.gd")

func _ready() -> void:
	var staging := Staging.new()
	staging.pack_root = ProjectSettings.globalize_path("res://../hd2d-cast")
	# Ground + plaza disc (staging set only, no town art claimed)
	var ground := MeshInstance3D.new()
	var plane := PlaneMesh.new()
	plane.size = Vector2(60, 60)
	ground.mesh = plane
	var gm := StandardMaterial3D.new()
	gm.albedo_color = Color(0.23, 0.26, 0.22)
	gm.roughness = 1.0
	ground.material_override = gm
	add_child(ground)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-50, -35, 0)
	sun.light_energy = 0.9
	add_child(sun)
	var env := WorldEnvironment.new()
	var e := Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Color(0.10, 0.11, 0.16)
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color(0.7, 0.72, 0.8)
	e.ambient_light_energy = 0.7
	env.environment = e
	add_child(env)
	# Rows: NPCs+variants (16) back, enemies+boss phases (9) front.
	var npc_ids: Array[String] = []
	var foe_ids: Array[String] = []
	for entry: Dictionary in Staging.entries():
		if entry["kind"] in ["enemy", "boss"]:
			foe_ids.append(entry["id"])
		else:
			npc_ids.append(entry["id"])
	_place_row(staging, npc_ids, -3.2, 1.36)
	_place_row(staging, foe_ids, 1.6, 2.1)
	var cam := Camera3D.new()
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	cam.size = 12.5
	add_child(cam)
	cam.position = Vector3(14, 14, 14)
	cam.look_at(Vector3(0, 0.6, 0), Vector3.UP)
	cam.current = true
	await get_tree().process_frame
	await get_tree().process_frame
	await RenderingServer.frame_post_draw
	var img := get_viewport().get_texture().get_image()
	var out := ProjectSettings.globalize_path("res://capture_lineup.png")
	var err := img.save_png(out)
	print("CAPTURE ", out, " err=", err, " size=", img.get_size(),
			" npcs=", npc_ids.size(), " foes=", foe_ids.size())
	get_tree().quit(0 if err == OK else 1)

func _place_row(staging: RefCounted, ids: Array[String], z: float, spacing: float) -> void:
	for i in ids.size():
		var actor: Node3D = staging.build_actor(ids[i])
		# Row along camera-right axis so the line-up reads horizontal at yaw 45.
		var right := Vector3(0.7071, 0, -0.7071)
		var depth := Vector3(0.7071, 0, 0.7071)
		actor.position = right * ((float(i) - float(ids.size() - 1) / 2.0) * spacing) + depth * z
		add_child(actor)
		staging.tick_actor(actor, 1.0 + float(i) * 0.37, 0.0, "idle")
		var label := Label3D.new()
		label.text = ids[i].replace("townsfolk_", "tf_").replace("enemy_", "").replace("boss_corrupted_remnant", "boss")
		label.font_size = 48
		label.pixel_size = 0.004
		label.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
		label.position = Vector3(0, float(Staging.entry(ids[i])["nameplate_h_m"]) + 0.15, 0)
		label.modulate = Color(1, 1, 1, 0.9)
		label.outline_size = 8
		actor.add_child(label)
