extends SceneTree
## EF9 look-pack capture (cycle9, maker only): images FOR Neonyne's
## look verdict — this script approves nothing. Real renderer under
## Xvfb (not --headless, which has no pixels), main scene in real
## Briarford, UI hidden except the UI section. No saves touched
## (load_save_on_ready/persist_enabled off, new game in-memory).
## Usage: xvfb-run blazium --path . --resolution 1280x720 \
##   -s tools/capture_ef9_lookpack.gd -- <out_dir_with_trailing_slash>

const Facing16 := preload("res://scripts/hd2d/facing16.gd")
const DIRS := ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
const NAMED := ["alba", "nia", "maren", "millow_repairer",
		"ford_trader"]
const DETAILED := ["shrine_keeper", "guard_captain", "innkeeper",
		"scout_cartographer", "smith", "messenger_boy"]
const ENEMY_SETS := ["banner_warden", "grave_mite", "husk_runner",
		"remnant_soldier", "battlefield_brute", "pool_acolyte",
		"standard_remnant", "corrupted_remnant_boss"]

var _out := ""
var _sections: Array[String] = []
var _fails: Array[String] = []
var _main: Node
var _rig: Node3D
var _cam: Camera3D
var _ctrl: Node3D # ElyraHd2dController
var _player: Node3D
var _staging: Node3D # NpcStaging
var _npcs: Node # NpcSpriteLayer


func _shot(name: String, frames: int = 4) -> bool:
	for i in frames:
		await process_frame
	await RenderingServer.frame_post_draw
	var img := root.get_texture().get_image()
	var err := img.save_png(_out + name + ".png")
	var ok := err == OK and img.get_width() > 0
	print("CAPTURE ", name, " ", "PASS" if ok else "FAIL", " ",
			img.get_size())
	if not ok:
		_fails.append(name)
	return ok


func _want(name: String) -> bool:
	return _sections.is_empty() or _sections.has(name)


func _hide_ui(node: Node) -> void:
	if node is CanvasLayer:
		(node as CanvasLayer).visible = false
	for c in node.get_children():
		_hide_ui(c)


func _frame_at(pos: Vector3, cam_size: float) -> void:
	_rig.global_position = pos
	_cam.size = cam_size


## Deterministic Elyra pose: snap facing, set state/action, step
## the controller clock (manual_mode; no real-time drift).
func _elyra(dir_idx: int, state: int, advance_s: float) -> void:
	var world := Facing16.screen_angle_to_world(
			deg_to_rad(45.0 * float(dir_idx)))
	_ctrl.call("tick", 0.0, Vector3.ZERO, world, state)
	var steps := int(advance_s * 60.0)
	for i in steps:
		_ctrl.call("advance", 1.0 / 60.0)


func _npc_focus(pos: Vector3) -> Vector3:
	# Focus toward the camera side so staged NPCs face the viewer.
	return pos + Vector3(2.1, 0, 2.1)


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	_out = args[0] if args.size() > 0 else "user://ef9_lookpack/"
	if args.size() > 1:
		for part in args[1].split(","):
			_sections.append(part)
	DirAccess.make_dir_recursive_absolute(_out)
	_main = (load("res://scenes/main.tscn") as PackedScene).instantiate()
	_main.set("load_save_on_ready", false)
	_main.set("persist_enabled", false)
	root.add_child(_main)
	for i in 60:
		await process_frame
	if _main.get("front_end") == null:
		print("RESULT FAIL main front_end null (main_3d compile?)")
		quit(1)
		return
	_main.get("front_end").emit_signal("new_game_requested", 0)
	for i in 120:
		await process_frame
	_hide_ui(_main)
	_main.set_process(false) # camera rig must not follow the player
	_rig = _main.get_node("CameraRig") as Node3D
	_cam = _main.get_node("CameraRig/Camera3D") as Camera3D
	_player = _main.get_node("ElyraProto") as Node3D
	_ctrl = _main.get("elyra_hd2d") as Node3D
	_staging = _main.get("npc_staging") as Node3D
	_npcs = _main.get("_npc_sprites") as Node
	print("STATUS hd2d_status=", str(_main.get("hd2d_status")))
	if _ctrl == null:
		print("RESULT FAIL no ElyraHd2dController bound")
		quit(1)
		return
	_ctrl.set("manual_mode", true)
	if _staging != null:
		_staging.set_process(false)
		# Opening dialogue talk-freezes every NPC; release so route
		# poses/walk anims are the live ambient behaviour.
		_staging.call("set_talk_freeze", "all", false)
	if _npcs != null:
		_npcs.set("manual_mode", true)
		print("STATUS npc_sprites=", str(_npcs.get("status")))
	print("STATUS shard_mode=", str(_ctrl.get("shard_mode")),
			" shard_status=", str(_ctrl.get("shard_status")),
			" crystals=", int(_ctrl.call("crystal_count")),
			" display_height_m=",
			str(_ctrl.get("display_height_m")))

	var plaza := Vector3(1.1, 0.05, 3.1)
	if _want("elyra"):
		# --- Elyra 8-dir idle + walk (close framing, plaza) -----------
		_player.global_position = plaza
		_ctrl.global_position = plaza
		_frame_at(plaza, 5.0)
		for di in DIRS.size():
			_elyra(di, 0, 0.35) # State.IDLE
			print("STATUS elyra_idle_", DIRS[di], " dir8=",
					str(_ctrl.call("dir8_name")), " action=",
					str(_ctrl.get("current_action")))
			await _shot("elyra_idle_" + DIRS[di])
		for di in DIRS.size():
			_elyra(di, 1, 0.30) # State.WALK
			print("STATUS elyra_walk_", DIRS[di], " dir8=",
					str(_ctrl.call("dir8_name")), " action=",
					str(_ctrl.get("current_action")))
			await _shot("elyra_walk_" + DIRS[di])

	if _want("shards"):
		# --- Per-crystal shards: orbit + 3 forms + ultimate ------------
		_frame_at(plaza, 5.0)
		_ctrl.call("set_form", 0, false)
		_elyra(0, 0, 0.6)
		await _shot("shards_orbit_idle_s")
		var forms := ["dual", "sword", "scythe"]
		for fi in forms.size():
			_ctrl.call("set_form", fi, true)
			_elyra(1, 0, 0.1) # face SE, idle base
			_ctrl.call("attack_pulse", 1.0) # form attack: shards assemble
			for i in 12:
				_ctrl.call("advance", 1.0 / 60.0)
			print("STATUS form_", forms[fi], " action=",
					str(_ctrl.get("current_action")), " crystals=",
					int(_ctrl.call("crystal_count")))
			await _shot("shards_form_" + forms[fi])
		_ctrl.call("attack_pulse", 1.5) # ultimate
		for i in 18:
			_ctrl.call("advance", 1.0 / 60.0)
		print("STATUS ultimate action=", str(_ctrl.get("current_action")))
		await _shot("shards_ultimate")
		_ctrl.call("set_state", 0)
		_ctrl.call("set_assembled", false)

	if _want("town"):
		# --- Town plaza + banner (heraldry D14 applied cycle9, recapture cycle10) ---
		_elyra(1, 1, 0.3)
		_frame_at(Vector3(0, 0, 2), 9.0) # production ortho
		await _shot("town_plaza_ortho9", 20)
		_frame_at(Vector3(2, 0, 0), 26.0)
		await _shot("town_plaza_wide", 20)
		# NW banner pole ring r=6.2 (SE pole is roof-occluded).
		_frame_at(Vector3(-4.38, 0, -4.38), 7.0)
		await _shot("town_banner_heraldry_d14_applied", 20)

	if _want("named"):
		# --- Named NPCs (Elyra hidden so she cannot photobomb) --------
		_ctrl.visible = false
		for id in NAMED:
			var pos: Vector3 = NpcStaging.STAGED[id]
			if _staging != null:
				_staging.call("tick_animation", 1.0, _npc_focus(pos))
			if _npcs != null:
				_npcs.call("tick", _npc_focus(pos))
			_frame_at(pos, 6.5)
			print("STATUS npc_named_", id, " status=",
					str((_npcs.get("status") as Dictionary).get(id, "?"))
					if _npcs != null else "no_layer")
			await _shot("npc_named_" + id, 10)

	if _want("detailed"):
		# --- Detailed NPCs: home dwell + mid-route walk ---------------
		_ctrl.visible = false
		for id in DETAILED:
			var home: Vector3 = NpcStaging.DETAILED_STAGED[id]
			if _staging != null:
				_staging.call("tick_animation", 1.0, _npc_focus(home))
			if _npcs != null:
				_npcs.call("tick", _npc_focus(home))
			_frame_at(home, 6.5)
			print("STATUS npc_detailed_", id, "_home status=",
					str((_npcs.get("status") as Dictionary).get(id, "?"))
					if _npcs != null else "no_layer")
			await _shot("npc_detailed_" + id + "_home", 10)
		for id in DETAILED:
			# Mid first leg: dwell0 + half the walk to POI 1.
			var legs: Array = NpcStaging.ROUTES[id]
			var a: Vector3 = legs[0][0]
			var b: Vector3 = legs[1][0]
			var speed := float(NpcStaging.WALK_SPEED[id])
			var t := float(legs[0][1]) + 0.5 * a.distance_to(b) / speed
			var pose: Dictionary = NpcStaging.route_pose(id, t)
			var pos: Vector3 = pose["pos"]
			if _staging != null:
				_staging.call("tick_animation", t, pos + Vector3(8, 0, 8))
			if _npcs != null:
				_npcs.call("tick", pos + Vector3(8, 0, 8))
			_frame_at(pos, 6.5)
			print("STATUS npc_detailed_", id, "_route t=", snappedf(t, 0.01),
					" moving=", str(pose["moving"]), " pos=", str(pos),
					" is_moving=",
					str(_npcs.call("is_moving", id)) if _npcs != null else "?")
			await _shot("npc_detailed_" + id + "_route_walk", 10)

	if _want("enemies"):
		# --- Enemies: lineup of all 8 sets + remnant_soldier 8-dir ----
		var holders: Array[Node3D] = []
		var right := Vector3(0.7071, 0, -0.7071) # screen-right
		var centre := Vector3(0, 0, 6)
		for i in ENEMY_SETS.size():
			var holder := Node3D.new()
			holder.position = centre + right * (float(i) - 3.5) * 1.9
			_main.add_child(holder)
			var layer := EnemySpriteLayer.new()
			holder.add_child(layer)
			var st: String = layer.bind("", ENEMY_SETS[i], 2.07, 1.0, 48.0)
			layer.update_visual(0.0, EnemySpriteLayer.ST_IDLE,
					Vector3(0.7071, 0, 0.7071), false) # face viewer (s)
			print("STATUS enemy_", ENEMY_SETS[i], " ", st)
			holders.append(holder)
		_frame_at(centre, 9.0)
		await _shot("enemy_lineup", 20)
		for h in holders:
			h.queue_free()
		for i in 5:
			await process_frame
		var solo := Node3D.new()
		solo.position = plaza
		_main.add_child(solo)
		var solo_layer := EnemySpriteLayer.new()
		solo.add_child(solo_layer)
		print("STATUS enemy_solo ",
				solo_layer.bind("", "remnant_soldier", 2.07, 1.0, 48.0))
		_frame_at(plaza, 5.0)
		for di in DIRS.size():
			var world := Facing16.screen_angle_to_world(
					deg_to_rad(45.0 * float(di)))
			# sector_for holds through hysteresis; two calls at the exact
			# sector centre always land (45deg jump > 22.5+5).
			solo_layer.update_visual(0.0, EnemySpriteLayer.ST_IDLE,
					world, false)
			print("STATUS enemy_remnant_", DIRS[di], " anim=",
					str(solo_layer.current_anim()), " sector=",
					solo_layer.current_sector())
			await _shot("enemy_remnant_soldier_" + DIRS[di])
		solo.queue_free()
		for i in 5:
			await process_frame

	if _want("telegraph"):
		# --- Telegraph red (danger markers on plaza ground) -----------
		var markers: Array[Node3D] = []
		var circle := TelegraphMarker3D.new()
		circle.position = Vector3(0, 0.3, 5.5)
		_main.add_child(circle)
		circle.configure(TelegraphMarker3D.Shape.CIRCLE, 2.2)
		circle.set_progress(0.65)
		circle.set_process(false)
		markers.append(circle)
		_frame_at(Vector3(0, 0, 5.5), 9.0)
		await _shot("telegraph_red_circle", 10)
		var cone := TelegraphMarker3D.new()
		cone.position = Vector3(-3.2, 0.3, 6.5)
		cone.rotation.y = deg_to_rad(-35.0)
		_main.add_child(cone)
		cone.configure(TelegraphMarker3D.Shape.CONE, 3.4, 1.0, 70.0)
		cone.set_progress(0.8)
		cone.set_process(false)
		var line := TelegraphMarker3D.new()
		line.position = Vector3(1.2, 0.3, 8.6)
		line.rotation.y = deg_to_rad(115.0)
		_main.add_child(line)
		line.configure(TelegraphMarker3D.Shape.LINE, 4.5, 1.1)
		line.set_progress(0.55)
		line.set_process(false)
		var ring := TelegraphMarker3D.new()
		ring.position = Vector3(4.6, 0.3, 4.2)
		_main.add_child(ring)
		ring.configure(TelegraphMarker3D.Shape.RING, 1.9, 1.0, 70.0, 0.55)
		ring.set_progress(0.9)
		ring.set_process(false)
		markers.append_array([cone, line, ring])
		_frame_at(Vector3(0.5, 0, 6.2), 11.0)
		await _shot("telegraph_red_cone_line_ring", 10)
		for m in markers:
			m.queue_free()
		for i in 5:
			await process_frame

	if _want("ui"):
		# --- Navy-scrim UI (warm-neutral SCRIM token over live town) --
		_ctrl.visible = true
		_elyra(1, 0, 0.4)
		_frame_at(Vector3(0, 0, 2), 9.0)
		var hud := CompactHud.new()
		root.add_child(hud)
		hud.set_objective("Bring the second bowl to Alba")
		hud.set_hp_fraction(0.72, "72 / 100")
		hud.set_skill_cooldown(&"skill_dawnbrand", 1.0)
		hud.set_skill_cooldown(&"skill_2", 0.45)
		hud.set_skill_cooldown(&"skill_3", 0.0, true)
		hud.set_skill_cooldown(&"ultimate", 0.8)
		await _shot("ui_hud_over_town", 20)
		hud.queue_free()
		for i in 5:
			await process_frame
		var pause := PauseSettingsPanel.new()
		root.add_child(pause)
		pause.open_pause()
		paused = false # visual only; keep frames flowing for capture
		await _shot("ui_scrim_pause", 20)
		pause.close()
		pause.queue_free()
		for i in 5:
			await process_frame
		var map_screen := MapObjectiveJournalScreen.new()
		root.add_child(map_screen)
		map_screen.open(&"map")
		paused = false
		await _shot("ui_scrim_map", 20)
		map_screen.close()
		map_screen.queue_free()
		for i in 5:
			await process_frame
		var fe := FrontEndFlow.new()
		root.add_child(fe)
		fe.set_slot_summaries([{}, {}, {}])
		fe.show_title()
		await _shot("ui_title", 30)
		fe.hide_flow()
		fe.queue_free()

	print("RESULT ", "PASS" if _fails.is_empty()
			else "FAIL " + str(_fails))
	quit(0 if _fails.is_empty() else 1)
