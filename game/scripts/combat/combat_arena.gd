extends Node2D
## Cycle 8 combat arena — integrated proof scene for CombatKit +
## TelegraphDirector + CombatVfx (scenes/combat/combat_arena.tscn).
## QA arena only: debug_unlock_all so Sword/Scythe/ultimates can be
## exercised before their canon chapters; this changes no progression
## gating in the real game. Strike resolution uses the director's
## sector polygon (drawn = strike), enemy telegraphs obey ≤3/≤6 caps,
## boss dummy phases at 66%/33%, ultimate self-damage floors at 1 HP.
## Controls: WASD move, J attack, L/I/O skills, Q form, R ultimate.

const KitScript := preload("res://scripts/combat/combat_kit.gd")
const DirectorScript := preload("res://scripts/combat/telegraph_director.gd")
const VfxScript := preload("res://scripts/combat/combat_vfx.gd")


class Dummy:
	extends Node2D
	var hp := 300.0
	var max_hp := 300.0
	var is_boss := false
	signal died(dummy: Dummy)

	func take_damage(amount: float) -> bool:
		if hp <= 0.0:
			return false
		hp = maxf(0.0, hp - amount)
		queue_redraw()
		if hp <= 0.0:
			died.emit(self)
		return true

	func _draw() -> void:
		var body := Color(0.35, 0.15, 0.5) if hp > 0.0 \
			else Color(0.2, 0.2, 0.2, 0.4) ## Corruption purple: enemy only.
		draw_circle(Vector2(0.0, -24.0), 26.0 if is_boss else 18.0, body)
		draw_arc(Vector2(0.0, -24.0), 26.0 if is_boss else 18.0, 0.0, TAU,
			32, Color(0.8, 0.3, 0.9), 2.0)
		var fraction := hp / max_hp
		draw_rect(Rect2(-24.0, -58.0, 48.0, 5.0), Color(0.1, 0.1, 0.1))
		draw_rect(Rect2(-24.0, -58.0, 48.0 * fraction, 5.0),
			Color(0.9, 0.25, 0.3))


var player_hp := 100.0
var player_max_hp := 100.0
var player_pos := Vector2(360.0, 420.0)
var kit: CombatKit
var director: TelegraphDirector
var vfx: CombatVfx
var dummies: Array[Dummy] = []
var boss: Dummy
var _telegraph_timer := 0.0


func _ready() -> void:
	vfx = VfxScript.new()
	add_child(vfx)
	director = DirectorScript.new()
	director.z_index = 5 ## Telegraphs above player VFX (§27.4).
	add_child(director)
	kit = KitScript.new()
	kit.debug_unlock_all = true ## QA arena only, labelled.
	kit.ultimates_unlocked = true
	kit.owner_max_hp = player_max_hp
	kit.position = player_pos
	kit.add_ult_gauge(CombatKit.ULT_GAUGE_MAX)
	add_child(kit)
	kit.strike_requested.connect(_on_strike)
	kit.movement_requested.connect(_on_movement)
	kit.effect_fired.connect(
		func(id: StringName) -> void: vfx.burst_for_skill(id, player_pos))
	for i in 6: ## Exactly the canon cap: 5 normal + 1 boss.
		var dummy := Dummy.new()
		dummy.is_boss = i == 5
		if dummy.is_boss:
			dummy.max_hp = 900.0
			dummy.hp = 900.0
			boss = dummy
		dummy.position = Vector2(560.0 + float(i % 3) * 150.0,
			300.0 + float(i / 3) * 220.0)
		add_child(dummy)
		dummies.append(dummy)
		director.register_enemy(dummy)
		kit.register_target(dummy)
		dummy.died.connect(func(d: Dummy) -> void:
			kit.notify_target_died(d)
			director.unregister_enemy(d))


func _physics_process(delta: float) -> void:
	var move := Input.get_vector("move_left", "move_right",
		"move_up", "move_down")
	if move.length() > 0.05:
		player_pos += move * 235.0 * delta
		kit.facing = move.normalized()
	kit.position = player_pos
	kit.tick(delta)
	if Input.is_action_just_pressed("attack"):
		kit.try_basic()
	elif Input.is_action_just_pressed("skill_dawnbrand"):
		kit.try_skill(0)
	elif Input.is_action_just_pressed("skill_2"):
		kit.try_skill(1)
	elif Input.is_action_just_pressed("skill_3"):
		kit.try_skill(2)
	elif Input.is_action_just_pressed("form_switch"):
		kit.try_switch()
	elif Input.is_action_just_pressed("ultimate"):
		fire_ultimate()
	_telegraph_timer -= delta
	if _telegraph_timer <= 0.0:
		_telegraph_timer = 1.4
		for dummy: Dummy in dummies:
			if dummy.hp > 0.0 and dummy.position.distance_to(player_pos) < 260.0:
				var facing := (player_pos - dummy.position).normalized()
				director.start_telegraph(dummy,
					TelegraphDirector.sector_polygon(
						dummy.position, facing, 150.0, 90.0), 0.7)
	for record: Dictionary in director.tick(delta):
		if TelegraphDirector.shape_contains(record["polygon"], player_pos):
			player_hp = maxf(0.0, player_hp - kit.absorb_damage(12.0))
	queue_redraw()


func fire_ultimate() -> bool:
	var self_damage := kit.try_ultimate(player_max_hp)
	if self_damage < 0.0:
		return false
	player_hp = CombatKit.apply_ult_self_damage(player_hp, player_max_hp)
	return true


func _on_strike(_is_skill: bool, radius: float, arc_degrees: float,
		damage: float, _skill_id: StringName) -> void:
	## Drawn = strike: damage only dummies inside the sector polygon.
	var polygon := TelegraphDirector.sector_polygon(
		player_pos, kit.facing, radius, arc_degrees)
	for dummy: Dummy in dummies:
		if dummy.hp > 0.0 and TelegraphDirector.shape_contains(
				polygon, dummy.position):
			dummy.take_damage(damage)
			if dummy == boss:
				director.update_boss_hp(boss, boss.hp, boss.max_hp)


func _on_movement(displacement: Vector2, _grants_iframes: bool) -> void:
	player_pos += displacement ## Twinfall: movement, never i-frames.
	kit.position = player_pos


func _draw() -> void:
	draw_rect(Rect2(0.0, 0.0, 1280.0, 720.0), Color(0.08, 0.07, 0.12))
	draw_circle(player_pos + Vector2(0.0, -30.0), 16.0,
		Color(0.95, 0.9, 0.85))
	draw_arc(player_pos + Vector2(0.0, -48.0), 12.0, PI, TAU, 20,
		Color(1.0, 0.78, 0.28), 3.0) ## Gold halo.
	draw_string(ThemeDB.fallback_font, Vector2(24.0, 36.0),
		"Combat arena QA — HP %.0f  form %s  ult %.0f%%  boss phase %d"
		% [player_hp, kit.form_data()["name"], kit.ult_gauge,
			director.boss_phase()],
		HORIZONTAL_ALIGNMENT_LEFT, -1.0, 20, Color.WHITE)
