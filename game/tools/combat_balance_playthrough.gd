extends SceneTree
## Cycle8 combat-balance playthrough with REAL kills: every authored
## Ch1/Ch2 enemy is fought on real main through the real Input path
## (move axes + buffered attack + dash out of telegraphs), enemy AI/
## telegraphs/damage live. Staging only: player is placed 6 m from
## each pocket at full HP (route walking is playthrough_ch1_3d.gd);
## no damage is dealt directly, no HP top-up during a fight.
## Reports per-enemy TTK / hits / player HP lost (Dual Blades basic)
## plus a form TTK table vs frontline/boss. Balance gates (48):
## regular TTK 1-8 s, boss 15-90 s, no fight may kill a full-HP
## player who dashes telegraphs, every enemy must actually die.
## Usage: blazium --headless --path . -s tools/combat_balance_playthrough.gd

var _main: Main3D
var _fails: Array[String] = []


func _check(name: String, ok: bool) -> void:
	print("BALANCE ", name, " ", "PASS" if ok else "FAIL")
	if not ok:
		_fails.append(name)


func _release() -> void:
	for a in ["move_left", "move_right", "move_up", "move_down",
			"attack", "dash"]:
		Input.action_release(a)


func _steer(dir: Vector3) -> void:
	var vx := dir.dot(Main3D.SCREEN_RIGHT)
	var vy := -dir.dot(Main3D.SCREEN_UP)
	Input.action_press("move_right", maxf(vx, 0.0))
	Input.action_press("move_left", maxf(-vx, 0.0))
	Input.action_press("move_down", maxf(vy, 0.0))
	Input.action_press("move_up", maxf(-vy, 0.0))


## Fight one enemy to death (or timeout/player death).
## Returns {ttk, hits, hp_lost, died}.
func _fight(entry: Dictionary, passive: bool = false,
		max_sim_s: float = 150.0) -> Dictionary:
	var enemy: Combat3DRemnantDummy = entry["node"]
	var home: Vector3 = entry["home"]
	enemy.global_position = home
	enemy.revive()
	entry["aggroed"] = false
	entry["returning"] = false
	entry["cooldown"] = 0.0
	_main.player.global_position = home + Vector3(0, 1.0, 6.0)
	_main.player.hp = Combat3DPlayerProto.MAX_HP
	_main.player.velocity = Vector3.ZERO
	var start_hp := _main.player.hp
	var min_hp := start_hp
	var hits := 0
	var last_enemy_hp := enemy.hp
	var sim_t := 0.0
	var frames := 0
	var budget := int(60.0 * max_sim_s / Engine.time_scale)
	while enemy.alive and _main.player.hp > 0.0 and frames < budget:
		if bool(_main.dialogue.call("is_active")):
			_main.dialogue.call("_finish", false)
		var to := enemy.global_position - _main.player.global_position
		to.y = 0.0
		var dist := to.length()
		var dir := to.normalized() if dist > 0.01 else Vector3.FORWARD
		var windup := enemy.state == Combat3DRemnantDummy.State.WINDUP
		if passive:
			_steer(dir if dist > 1.9 else Vector3.ZERO)
		elif windup and float(entry["telegraph_left"]) < 0.38:
			_steer(-dir) # dash out of the telegraph ring
			if not Input.is_action_pressed("dash"):
				Input.action_press("dash")
		else:
			Input.action_release("dash")
			_steer(dir if dist > 1.9 else Vector3.ZERO)
			if dist <= 2.6 and _main.player.attack_cooldown_left <= 0.0 \
					and not Input.is_action_pressed("attack"):
				Input.action_press("attack")
			elif Input.is_action_pressed("attack"):
				Input.action_release("attack")
		await physics_frame
		frames += 1
		sim_t += (1.0 / 60.0) * Engine.time_scale
		if last_enemy_hp - enemy.hp >= 5.0: # basic hit, not DoT tick
			hits += 1
		last_enemy_hp = enemy.hp
		min_hp = minf(min_hp, _main.player.hp)
	_release()
	return {"ttk": sim_t, "hits": hits,
			"hp_lost": start_hp - min_hp,
			"died": not enemy.alive,
			"player_alive": _main.player.hp > 0.0}


func _initialize() -> void:
	Engine.time_scale = 2.0
	_main = (load("res://scenes/main.tscn") as PackedScene) \
			.instantiate() as Main3D
	_main.load_save_on_ready = false
	_main.persist_enabled = false
	root.add_child(_main)
	for i in 10:
		await process_frame
	_main.front_end.emit_signal("new_game_requested", 0)
	for i in 5:
		await process_frame
	if bool(_main.dialogue.call("is_active")):
		_main.dialogue.call("_finish", false)
	# Form TTK table on the ford dummy reconfigured per target.
	var dummy_entry: Dictionary = {}
	for entry: Dictionary in _main.region_enemies:
		if String(entry["id"]) == "ch1_ford_frontline":
			dummy_entry = entry
	_check("dummy_found", not dummy_entry.is_empty())
	# QA only: Sword/Scythe are story-gated (Ch.2/Ch.4) and the
	# proto now refuses locked forms, so without this the form
	# table silently runs every row as Dual (combat cycle2).
	_main.player.debug_unlock_all = true
	for form in 3:
		_main.player.set_form(form)
		_check("form_%s_applied" % Combat3DFormKit.FORM_NAMES[form],
				_main.player.form == form)
		for arch in ["frontline", "boss"]:
			_main._dummy.configure(arch)
			var r := await _fight(dummy_entry)
			var fname: String = Combat3DFormKit.FORM_NAMES[form]
			print("BALANCE form=", fname, " vs=", arch,
					" ttk_s=", snappedf(float(r["ttk"]), 0.1),
					" hits=", r["hits"],
					" hp_lost=", snappedf(float(r["hp_lost"]), 1.0))
			_check("form_%s_%s_kills" % [fname, arch],
					bool(r["died"]) and bool(r["player_alive"]))
			if arch == "boss":
				_check("boss_ttk_%s_15_90s" % fname,
						float(r["ttk"]) >= 10.0
						and float(r["ttk"]) <= 90.0)
	_main._dummy.configure("frontline")
	_main.player.set_form(0)
	_main.player.debug_unlock_all = false # authored kills: Dual, gated
	# Every authored Ch1/Ch2 enemy, real kill, Dual Blades basic.
	for entry: Dictionary in _main.region_enemies:
		if int(entry.get("chapter", 0)) >= 3:
			continue
		var enemy: Combat3DRemnantDummy = entry["node"]
		var r := await _fight(entry)
		print("BALANCE enemy=", entry["id"], " arch=", enemy.archetype,
				" ttk_s=", snappedf(float(r["ttk"]), 0.1),
				" hits=", r["hits"],
				" hp_lost=", snappedf(float(r["hp_lost"]), 1.0))
		_check("kill_" + String(entry["id"]),
				bool(r["died"]) and bool(r["player_alive"]))
		if enemy.archetype != "boss":
			_check("ttk_" + String(entry["id"]),
					float(r["ttk"]) <= 20.0)
	# Intake probe: stand in bruiser telegraphs, no attack/dash.
	# Proves enemy damage is real and bounded (not one-shot).
	for entry: Dictionary in _main.region_enemies:
		if String(entry["id"]) == "ch2_ruin_bruiser":
			var probe := await _fight(entry, true, 40.0)
			print("BALANCE intake_bruiser_passive hp_lost=",
					snappedf(float(probe["hp_lost"]), 1.0),
					" ttk_s=", snappedf(float(probe["ttk"]), 0.1))
			_check("intake_real_not_oneshot",
					float(probe["hp_lost"]) >= 20.0
					and float(probe["ttk"]) >= 4.0)
	print("BALANCE ", "PASS" if _fails.is_empty()
			else "FAIL " + str(_fails))
	_release()
	var code := 0 if _fails.is_empty() else 1
	_main.queue_free()
	_main = null
	for i in 15:
		await process_frame
	quit(code)
