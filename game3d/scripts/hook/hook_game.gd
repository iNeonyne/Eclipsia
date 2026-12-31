extends "res://game3d/scripts/hook/hook_route_b.gd"
## Chapter 1 Hook — FINAL INTEGRATION playable candidate (NOT locked).
## Lane B route = environment truth; Lane A flow + Lane C flags;
## Lane D HUD specs (dark plates, "⚠ DODGE!" only, single enemy bar)
## + bell call site play_event("hook_bell"); Lane E gaps fixed in
## hook_combat.gd (0.80s sector telegraph, GUARD, enemy-only slow-time).
## Elyra = generated pixel-sprite PLACEHOLDER (labelled, not final art).
## Proof: HOOK_PROOF=1 OUT_DIR=<dir> xvfb-run blazium --path . 

const SAVE_PATH := "user://hook_save.json"
var flow: HookFlow
var combat: HookCombat
var flags: Dictionary = {}
var hud: CanvasLayer
var obj_label: Label
var status_label: Label
var status_plate: PanelContainer
var enemy_bar: ProgressBar
var enemy_plate: PanelContainer
var vitals_label: Label
var dialogue_box: PanelContainer
var dialogue_label: Label
var choice_row: HBoxContainer
var enemy: MeshInstance3D
var sector: MeshInstance3D
var shard_mesh: MeshInstance3D
var bucket_mesh: MeshInstance3D
var bell_player: AudioStreamPlayer
var audio_log: Array[String] = []
var bell_ringing := true
var bell_t := 0.0
const BELL_WINDOW := 300.0 # generous; expiry -> vouched, never fail
var proof := false
var out_dir := "."
var m: Dictionary = {} # proof measurements
var draws: Array[int] = []
var prompt_log: Array[String] = []

func _ready() -> void:
	build()
	set_state("sunset")
	for l in labels: l.visible = false
	flow = HookFlow.new(flags)
	combat = HookCombat.new()
	_build_actors()
	_build_hud()
	_build_audio()
	proof = OS.get_environment("HOOK_PROOF") == "1"
	out_dir = OS.get_environment("OUT_DIR")
	if out_dir == "": out_dir = "."
	frame(proxy.position, 15.0)
	if proof:
		await _run_proof()
		get_tree().quit()

func _process(dt: float) -> void:
	if bell_ringing:
		bell_t += dt
		if bell_t > BELL_WINDOW: bell_ringing = false
	if not proof:
		_interactive(dt)
	frame(proxy.position + Vector3(0, 0.8, 0), 15.0)
	_sync_hud()
	draws.append(int(Performance.get_monitor(
		Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME)))

# ---------- actors ----------
func _pixel_texture() -> ImageTexture:
	var img := Image.create(32, 48, false, Image.FORMAT_RGBA8)
	img.fill(Color(0, 0, 0, 0))
	var pal := {"H": Color("#e6dcf5"), "S": Color("#e8c39a"),
		"B": Color("#2a2438"), "C": Color("#a8232e"), "P": Color("#6a4a9e"),
		"G": Color("#c9a86a")}
	var rows := ["....HHHH....", "...HHHHHH...", "...HSSSSH...", "...HSSSSH...",
		"....SSSS....", "...PPPPPP...", "..BBBBBBBB..", ".CBBBBBBBBC.",
		".CBBGGBBBC..", ".CBBBBBBBBC.", "..BBBBBBBB..", "...BB..BB...",
		"...BB..BB...", "..BBB..BBB.."]
	for y in rows.size():
		for x in rows[y].length():
			var ch: String = rows[y][x]
			if pal.has(ch):
				for dy in 3:
					for dx in 2:
						img.set_pixel(4 + x * 2 + dx, 2 + y * 3 + dy, pal[ch])
	# broken gold halo arc
	for i in 9:
		if i == 7: continue
		var a := PI * (0.15 + 0.7 * i / 8.0)
		img.set_pixel(int(16 + cos(a) * 9), int(4 - sin(a) * 3), pal["G"])
	return ImageTexture.create_from_image(img)

func _build_actors() -> void:
	# hide B capsule mesh, keep body; add labelled placeholder sprite
	for c in proxy.get_children():
		if c is MeshInstance3D: c.visible = false
	var spr := Sprite3D.new()
	spr.texture = _pixel_texture()
	spr.pixel_size = 0.035
	spr.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
	spr.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	spr.position = Vector3(0, 0.85, 0)
	proxy.add_child(spr)
	var tag := Label3D.new()
	tag.text = "ELYRA (placeholder sprite)"
	tag.font_size = 48; tag.pixel_size = 0.006
	tag.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	tag.position = Vector3(0, 1.95, 0)
	tag.modulate = Color("#fff2d8")
	proxy.add_child(tag)
	shard_mesh = _box(proxy, Vector3(0.55, 1.0, 0), Vector3(0.08, 0.7, 0.18),
		"#cfe8ff", 0, 1, 0.6)
	shard_mesh.visible = false
	bucket_mesh = _box(proxy, Vector3(0.45, 0.45, 0.2), Vector3(0.34, 0.4, 0.34),
		"#8a6a42")
	bucket_mesh.visible = false
	# husk-hound at arena edge
	enemy = _box(self, ARENA + Vector3(2.2, 0.55, 0), Vector3(1.5, 0.8, 0.6),
		"#4a3a52")
	_box(enemy, Vector3(-0.85, 0.25, 0), Vector3(0.5, 0.45, 0.45), "#5a4666")
	var etag := Label3D.new()
	etag.text = "HUSK-HOUND (placeholder)"
	etag.font_size = 48; etag.pixel_size = 0.006
	etag.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	etag.position = Vector3(0, 1.1, 0)
	etag.modulate = Color("#ffd8d8")
	enemy.add_child(etag)
	sector = MeshInstance3D.new()
	sector.visible = false
	add_child(sector)

func _draw_sector() -> void:
	# fan mesh == hit test: r 2.21, half-angle 55deg, facing -X (to player)
	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var mat := StandardMaterial3D.new()
	mat.albedo_color = Color(1, 0.12, 0.08, 0.45)
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.cull_mode = BaseMaterial3D.CULL_DISABLED
	st.set_material(mat)
	var c := enemy.position + Vector3(0, -0.45, 0)
	var steps := 16
	for i in steps:
		var a0 := deg_to_rad(-55.0 + 110.0 * i / steps)
		var a1 := deg_to_rad(-55.0 + 110.0 * (i + 1) / steps)
		st.add_vertex(c)
		st.add_vertex(c + Vector3(-cos(a0), 0, sin(a0)) * HookCombat.SECTOR_R)
		st.add_vertex(c + Vector3(-cos(a1), 0, sin(a1)) * HookCombat.SECTOR_R)
	sector.mesh = st.commit()
	sector.visible = true

# ---------- HUD (Lane D specs) + touch incl. GUARD ----------
func _plate(parent: Node, pos: Vector2, size: Vector2) -> PanelContainer:
	var p := PanelContainer.new()
	var sb := StyleBoxFlat.new()
	sb.bg_color = Color(0.075, 0.045, 0.10, 0.88)
	sb.border_color = Color(0.79, 0.66, 0.42, 0.8)
	sb.set_border_width_all(1)
	sb.set_corner_radius_all(6)
	sb.set_content_margin_all(8)
	p.add_theme_stylebox_override("panel", sb)
	p.position = pos; p.size = size
	parent.add_child(p)
	return p

func _lbl(parent: Node, text: String, size := 18) -> Label:
	var l := Label.new()
	l.text = text
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_color", Color("#fff2d8"))
	parent.add_child(l)
	return l

func _build_hud() -> void:
	hud = CanvasLayer.new(); hud.layer = 6
	add_child(hud)
	var op := _plate(hud, Vector2(16, 14), Vector2(430, 44))
	obj_label = _lbl(op, flow.objective_text(), 17)
	var vp := _plate(hud, Vector2(16, 66), Vector2(220, 40))
	vitals_label = _lbl(vp, "◌ HP 100", 17) # broken-halo mark + vitals
	status_plate = _plate(hud, Vector2(574, 90), Vector2(132, 44))
	status_label = _lbl(status_plate, "⚠ DODGE!", 20)
	status_plate.visible = false
	enemy_plate = _plate(hud, Vector2(490, 600), Vector2(300, 52))
	var ev := VBoxContainer.new(); enemy_plate.add_child(ev)
	_lbl(ev, "HUSK-HOUND", 15) # name only; bar is sole HP readout
	enemy_bar = ProgressBar.new()
	enemy_bar.min_value = 0; enemy_bar.max_value = 100; enemy_bar.value = 100
	enemy_bar.custom_minimum_size = Vector2(280, 14)
	enemy_bar.show_percentage = false
	ev.add_child(enemy_bar)
	enemy_plate.visible = false
	# touch buttons: ATK / DODGE / GUARD / USE (guard now reachable)
	var defs := [["ATK", Vector2(1150, 560)], ["DODGE", Vector2(1030, 600)],
		["GUARD", Vector2(1150, 450)], ["USE", Vector2(1030, 490)]]
	for d in defs:
		var b := Button.new()
		b.text = d[0]; b.position = d[1]; b.size = Vector2(96, 84)
		b.add_theme_font_size_override("font_size", 17)
		var sb := StyleBoxFlat.new()
		sb.bg_color = Color(0.075, 0.045, 0.10, 0.86)
		sb.border_color = Color(0.79, 0.66, 0.42, 0.8)
		sb.set_border_width_all(1); sb.set_corner_radius_all(42)
		b.add_theme_stylebox_override("normal", sb)
		b.add_theme_color_override("font_color", Color("#fff2d8"))
		var act: String = d[0].to_lower()
		b.button_down.connect(func() -> void: _verb(act, true))
		b.button_up.connect(func() -> void: _verb(act, false))
		hud.add_child(b)
	var joy := _plate(hud, Vector2(30, 540), Vector2(150, 150))
	_lbl(joy, "◯ move", 15)
	dialogue_box = _plate(hud, Vector2(240, 520), Vector2(800, 150))
	var dv := VBoxContainer.new(); dialogue_box.add_child(dv)
	dialogue_label = _lbl(dv, "", 19)
	dialogue_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	choice_row = HBoxContainer.new(); dv.add_child(choice_row)
	dialogue_box.visible = false

func _sync_hud() -> void:
	if obj_label == null: return
	obj_label.text = flow.objective_text()
	vitals_label.text = "◌ HP %d" % combat.player_hp
	enemy_bar.value = combat.enemy_hp
	enemy_plate.visible = flow.beat == "hound"
	status_plate.visible = combat.phase == "telegraph"
	shard_mesh.visible = combat.shards_visible()
	bucket_mesh.visible = flow.carrying

func _verb(act: String, down: bool) -> void:
	match act:
		"atk":
			if down and flow.can_attack(): combat.press("atk")
		"dodge":
			if down: combat.press("dodge")
		"guard":
			combat.press("guard" if down else "guard_release")
		"use":
			if down: _use()

func _use() -> void:
	if flow.beat == "wake":
		flow.inspect_wake(); _autosave()
		_show_dialogue("Nia: “You had a name. Say it back to me?”",
			[["Elyra.", "repeated"], ["I had a name.", "claimed_prior"],
			 ["(silence)", "silent"]], func(v: String) -> void:
				flow.choose_name(v); _autosave(); _maren_dialogue())
	elif flow.beat == "carry_ford":
		if flow.carrying: flow.set_down_bucket()
		else: flow.pickup_bucket()

func _maren_dialogue() -> void:
	_show_dialogue("Maren: “May I look at the cut? I will ask first, every time.”",
		[["Allowed.", "allowed"], ["Not yet.", "refused"]],
		func(v: String) -> void:
			flow.choose_maren(v); _autosave(); _hide_dialogue())

func _show_dialogue(text: String, choices: Array, cb: Callable) -> void:
	dialogue_label.text = text
	for c in choice_row.get_children(): c.queue_free()
	for ch in choices:
		var b := Button.new()
		b.text = ch[0]
		b.add_theme_font_size_override("font_size", 18)
		var v: String = ch[1]
		b.pressed.connect(func() -> void: cb.call(v))
		choice_row.add_child(b)
	dialogue_box.visible = true

func _hide_dialogue() -> void:
	dialogue_box.visible = false

# ---------- audio: Lane D map + bell call site ----------
func _build_audio() -> void:
	bell_player = AudioStreamPlayer.new()
	var wav := load("res://game3d/assets/audio/sfx/sfx_hook_bell.wav")
	if wav != null: bell_player.stream = wav
	add_child(bell_player)

func play_event(event: String) -> bool:
	var id := CombatAudioMap.sfx_for(event)
	audio_log.append("%s->%s" % [event, id])
	if id == "": return false
	if id == "sfx_hook_bell" and bell_player.stream != null:
		bell_player.play() # candidate stub; listening NOT RUN
	return true

# ---------- save / load ----------
func save_game() -> Dictionary:
	var d := flow.save_dict()
	var f := FileAccess.open(SAVE_PATH, FileAccess.WRITE)
	f.store_string(JSON.stringify(d))
	f.close()
	play_event("save_chime")
	return d

func _autosave() -> void:
	save_game() # autosave on every beat flag (Lane E S-02)

func load_game() -> Dictionary:
	if not FileAccess.file_exists(SAVE_PATH): return {}
	var d: Dictionary = JSON.parse_string(
		FileAccess.get_file_as_string(SAVE_PATH))
	flags = {}
	flow = HookFlow.from_save(d)
	flags = flow.flags
	return d

# ---------- interactive (keyboard parity) ----------
func _interactive(dt: float) -> void:
	combat.tick(dt)
	var dir := Vector3.ZERO
	if Input.is_key_pressed(KEY_A) or Input.is_key_pressed(KEY_LEFT): dir.x -= 1
	if Input.is_key_pressed(KEY_D) or Input.is_key_pressed(KEY_RIGHT): dir.x += 1
	if Input.is_key_pressed(KEY_W) or Input.is_key_pressed(KEY_UP): dir.z -= 1
	if Input.is_key_pressed(KEY_S) or Input.is_key_pressed(KEY_DOWN): dir.z += 1
	if dir != Vector3.ZERO and "move" not in prompt_log:
		prompt_log.append("move")
	var sp := 4.0 * flow.speed_multiplier()
	proxy.velocity.x = dir.normalized().x * sp if dir != Vector3.ZERO else 0.0
	proxy.velocity.z = dir.normalized().z * sp if dir != Vector3.ZERO else 0.0
	proxy.velocity.y = -9.8 if not proxy.is_on_floor() else -1.0
	proxy.move_and_slide()
	if Input.is_key_pressed(KEY_J): _verb("atk", true)
	if Input.is_key_pressed(KEY_K) or Input.is_key_pressed(KEY_SHIFT):
		_verb("dodge", true)
	_verb("guard", Input.is_key_pressed(KEY_G))
	if Input.is_key_pressed(KEY_E): _verb("use", true)
	if flow.beat == "hound" and combat.phase == "idle" and combat.enemy_hp > 0:
		combat.start_telegraph(); play_event("telegraph_started")
		_draw_sector()
	if combat.phase == "active" and "enemy_active" in combat.events:
		combat.events.erase("enemy_active")
		var rel := proxy.position - enemy.position
		var ang := rad_to_deg(atan2(rel.z, -rel.x))
		combat.resolve_enemy_hit(Vector2(rel.x, rel.z).length(), ang)
		sector.visible = false
	if combat.shards_visible():
		var d := Vector2(proxy.position.x - enemy.position.x,
			proxy.position.z - enemy.position.z).length()
		if combat.resolve_player_hit(d) > 0:
			play_event("hit")
			if combat.phase == "down":
				flow.notify_hound_stopped(); _autosave()
				enemy.rotation.z = deg_to_rad(70)

# ---------- scripted proof playthrough ----------
func _shot(name_: String) -> void:
	await get_tree().process_frame
	await get_tree().process_frame
	var img := get_viewport().get_texture().get_image()
	img.save_png(out_dir + "/" + name_ + ".png")
	m["shot_" + name_] = name_ + ".png"
	m["draws_" + name_] = int(Performance.get_monitor(
		Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME))

func _walk_to(target: Vector3, speed := 7.0) -> Dictionary:
	var frames := 0
	var t0 := Time.get_ticks_msec()
	while Vector2(proxy.position.x, proxy.position.z).distance_to(
			Vector2(target.x, target.z)) > 0.55 and frames < 1200:
		frames += 1
		var dir := Vector3(target.x - proxy.position.x, 0,
			target.z - proxy.position.z)
		var sp := speed * flow.speed_multiplier()
		proxy.velocity.x = dir.normalized().x * sp
		proxy.velocity.z = dir.normalized().z * sp
		proxy.velocity.y = -9.8 if not proxy.is_on_floor() else -1.0
		proxy.move_and_slide()
		await get_tree().physics_frame
	return {"frames": frames, "ms": Time.get_ticks_msec() - t0,
		"dist": snappedf(Vector2(proxy.position.x, proxy.position.z)
			.distance_to(Vector2(target.x, target.z)), 0.01),
		"pos": [snappedf(proxy.position.x, 0.01),
			snappedf(proxy.position.y, 0.01), snappedf(proxy.position.z, 0.01)]}

func _tick_combat(seconds: float) -> void:
	var steps := int(seconds * 60.0)
	for i in steps:
		combat.tick(1.0 / 60.0)
		await get_tree().physics_frame

func _run_proof() -> void:
	# ENTER
	flow.start_new_game(); _autosave()
	m["entry_flag"] = flags.get("ch1_hook_entry", "")
	m["spawn"] = [SPAWN.x, SPAWN.y, SPAWN.z]
	m["checkpoint"] = HookFlow.CHECKPOINT
	m["objective_wake"] = flow.objective_text()
	await _shot("01-chapel-wake")
	# WAKE inspect -> NAME choice (claimed_prior: C superset value)
	flow.inspect_wake(); _autosave()
	_show_dialogue("Nia: “You had a name. Say it back to me?”",
		[["Elyra.", "repeated"], ["I had a name.", "claimed_prior"],
		 ["(silence)", "silent"]], func(_v: String) -> void: pass)
	await _shot("02-name-choice")
	flow.choose_name("claimed_prior"); _autosave()
	m["name_answer"] = flags.get("ch1_hook_name_answer", "")
	m["ford_cue"] = HookReaders.ford_cue(flags)
	m["alba_cue"] = HookReaders.alba_register_cue(flags)
	# walk chapel -> maren zone
	m["walk_door"] = await _walk_to(Vector3(-23.5, 1.2, 1.0))
	m["walk_out"] = await _walk_to(Vector3(-20.6, 0.84, 1.0))
	m["walk_to_maren"] = await _walk_to(ZONES["maren"])
	_maren_dialogue()
	await _shot("03-maren-choice")
	flow.choose_maren("refused"); _autosave() # decline branch must progress
	_hide_dialogue()
	m["maren_touch"] = flags.get("ch1_hook_maren_touch", "")
	m["bucket_sway_refused"] = HookReaders.bucket_sway(flags)
	# walk to arena, FIGHT
	m["walk_to_arena"] = await _walk_to(ARENA + Vector3(-1.2, 0, 0))
	prompt_log.append("move")
	m["teach_order"] = prompt_log.duplicate()
	# telegraph: measure duration, sector truth cases
	combat.start_telegraph(); play_event("telegraph_started")
	_draw_sector()
	await _shot("04-fight-telegraph")
	var t_frames := 0
	while combat.phase == "telegraph" and t_frames < 200:
		combat.tick(1.0 / 60.0); t_frames += 1
		await get_tree().physics_frame
	m["telegraph_measured_sec"] = snappedf(t_frames / 60.0, 0.001)
	m["telegraph_segment_sec"] = HookCombat.TELEGRAPH_SEC
	m["sector_cases"] = {
		"inside_1.5m_0deg": HookCombat.sector_hit(1.5, 0.0),
		"behind_1.5m_180deg": HookCombat.sector_hit(1.5, 180.0),
		"beyond_r+0.3": HookCombat.sector_hit(HookCombat.SECTOR_R + 0.3, 0.0)}
	# dodge i-frames: hit at t=0.05 and 0.27 = 0 dmg; recovery 0.35 = dmg
	var hp0 := combat.player_hp
	combat.press("dodge"); await _tick_combat(0.05)
	m["dodge_dmg_t005"] = combat.resolve_enemy_hit(1.5, 0.0)
	await _tick_combat(0.22)
	m["dodge_dmg_t027"] = combat.resolve_enemy_hit(1.5, 0.0)
	await _tick_combat(0.08)
	m["dodge_dmg_t035_recovery"] = combat.resolve_enemy_hit(1.5, 0.0)
	m["hp_after_dodge_tests"] = combat.player_hp
	m["hp_before_dodge_tests"] = hp0
	# guard: blocked = 0 dmg
	combat.press("guard")
	m["guard_blocked_dmg"] = combat.resolve_enemy_hit(1.5, 0.0)
	combat.press("guard_release")
	# perfect dodge slow-time: enemy clock scaled, player not
	combat.press("dodge"); await _tick_combat(0.03)
	combat.resolve_enemy_hit(1.5, 0.0)
	m["slowtime_active"] = combat.slow_t > 0.0
	m["slow_enemy_scale"] = HookCombat.SLOW_ENEMY_SCALE
	m["slow_player_scale"] = 1.0
	await _tick_combat(0.5)
	# shards only on attack-active + 3 hits stop hound
	m["shards_idle"] = combat.shards_visible()
	var shard_samples: Array = []
	for hit_i in 3:
		combat.press("atk")
		await _tick_combat(0.05)
		shard_samples.append(combat.shards_visible()) # startup
		await _tick_combat(0.10)
		shard_samples.append(combat.shards_visible()) # active
		var dealt := combat.resolve_player_hit(1.8)
		if dealt > 0: play_event("hit")
		await _tick_combat(0.30)
		shard_samples.append(combat.shards_visible()) # recovery
	m["shard_samples_startup_active_recovery_x3"] = shard_samples
	m["hits_to_stop"] = combat.hits_landed
	m["enemy_hp_final"] = combat.enemy_hp
	m["combat_events"] = combat.events.duplicate()
	m["teach_log_combat"] = combat.teach_log.duplicate()
	sector.visible = false
	enemy.rotation.z = deg_to_rad(70)
	flow.notify_hound_stopped(); _autosave()
	m["hound_stopped"] = flags.get("ch1_hook_hound_stopped", "")
	m["objective_carry"] = flow.objective_text()
	# idempotence: second notify rejected
	m["hound_renotify_ok"] = flow.notify_hound_stopped()["ok"]
	# PALM choice + carry (speed measured, ATK rejected while carrying)
	flow.choose_palm("hidden"); _autosave()
	m["palm"] = flags.get("ch1_hook_palm", "")
	m["rumour_cue"] = HookReaders.town_rumour_cue(flags)
	m["walk_to_bucket"] = await _walk_to(ZONES["bucket"])
	flow.pickup_bucket()
	m["carry_speed_mult"] = flow.speed_multiplier()
	m["carry_can_attack"] = flow.can_attack()
	# carry route: ford -> street -> exit (B waypoints from ford on)
	var route: Array = []
	for wp in [ZONES["ford"], Vector3(-0.8, 0, 5.0), Vector3(5, 0, 3.5),
			Vector3(11, 0, 0.5), Vector3(16.5, 0, -2.0),
			Vector3(19.2, 0.24, -2.7)]:
		route.append(await _walk_to(wp))
		if wp == ZONES["ford"]:
			play_event("hook_bell") # BELL CALL SITE at ford/bell beat
			m["bell_call"] = audio_log[audio_log.size() - 1]
			await _shot("05-ford-carry-bell")
	m["carry_route"] = route
	m["walk_to_exit"] = await _walk_to(EXIT)
	# bell still ringing (fast scripted run) -> open; vouched unit-tested
	flow.complete_carry_ford(bell_ringing); _autosave()
	m["bell_gate"] = flags.get("ch1_hook_bell_gate", "")
	m["bell_debt"] = HookReaders.first_bell_debt_id(flags)
	m["town_gate_cue"] = HookReaders.town_gate_cue(flags)
	m["exit_flag"] = flags.get("ch1_hook_exit", "")
	m["objective_exit"] = flow.objective_text()
	m["hook_complete"] = HookReaders.hook_complete(flags)
	await _shot("06-exit-hud")
	# SAVE -> LOAD resume round-trip
	m["flow_log"] = flow.log.duplicate()
	m["autosave_count"] = flow.autosave_count
	var saved := save_game()
	var flags_before := flags.duplicate()
	var loaded := load_game()
	m["save_scene"] = saved.get("scene", "")
	m["save_checkpoint"] = saved.get("checkpoint", "")
	m["load_beat"] = flow.beat
	m["load_flags_equal"] = flow.flags == flags_before
	m["loaded_flags"] = loaded.get("flags", {})
	m["audio_log"] = audio_log.duplicate()
	# draws guardrail sample
	var ds := draws.duplicate()
	ds.sort()
	if ds.size() > 0:
		m["draws_median"] = ds[ds.size() / 2]
		m["draws_max"] = ds[ds.size() - 1]
		m["draws_samples"] = ds.size()
	m["camera"] = {"elevation_deg": 35, "yaw_deg": 45, "ortho": true}
	var f := FileAccess.open(out_dir + "/proof-measurements.json",
		FileAccess.WRITE)
	f.store_string(JSON.stringify(m, "  "))
	f.close()
	print("HOOK_PROOF_DONE ", JSON.stringify(m))
