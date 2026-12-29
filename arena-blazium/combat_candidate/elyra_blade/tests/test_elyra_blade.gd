extends SceneTree
## Headless tests, Lane B2 Elyra crystal blade. Run from arena-blazium/:
##   ~/workspace/tools/bin/blazium --headless --path . \
##     --script res://combat_candidate/elyra_blade/tests/test_elyra_blade.gd
## Exit 0 = all pass. Deterministic advance() ticks, no frame waits.

const BladeData := preload("res://combat_candidate/elyra_blade/blade_data.gd")
const BladeScript := preload("res://combat_candidate/elyra_blade/elyra_blade.gd")
const TouchAttack := preload(
		"res://combat_candidate/elyra_blade/touch_attack_button.gd")
const HealthScript := preload("res://combat_candidate/health_component.gd")
const TouchScript := preload("res://combat_candidate/touch_controls.gd")

var _pass := 0
var _fail := 0


func check(name: String, ok: bool) -> void:
	if ok:
		_pass += 1
		print("PASS ", name)
	else:
		_fail += 1
		print("FAIL ", name)


func _enemy_hp():
	var hp = HealthScript.new()
	hp.setup(100.0, 0.0)  # enemy i-frames 0 or combo hits get eaten
	return hp


func _init() -> void:
	# --- A-114 invariant: idle/walk = no blade, no shards, ever. ---
	var blade = BladeScript.new()
	blade.global_position = Vector2.ZERO
	blade.facing_angle = 0.0
	check("idle: no shards visible", not blade.shards_visible())
	check("idle: no blade visible", not blade.blade_visible())
	check("idle: shard positions empty (not just faded)",
			blade.current_shard_positions().is_empty())
	check("idle: shard alpha 0", blade.shard_alpha() == 0.0)
	check("idle: hitbox not live", not blade.is_hitbox_live())
	check("idle: full move speed", blade.move_speed_factor() == 1.0)
	blade.advance(2.0)  # walking/idling for a while changes nothing
	check("idle after 2s: still no shards",
			not blade.shards_visible() and blade.state_name() == &"idle")

	# --- Attack: shards assemble, then blade + hit window. ---
	var hp = _enemy_hp()
	check("attack starts", blade.try_attack()
			and blade.state_name() == &"assemble")
	check("assemble: shards visible, blade not yet formed",
			blade.shards_visible() and not blade.blade_visible())
	check("assemble: 7 shards", blade.current_shard_positions().size() == 7)
	check("assemble: no hit yet (shards only)",
			not blade.try_hit(&"dummy", Vector2(80, 0), hp)
			and hp.health == 100.0)
	check("assemble: rooted", blade.move_speed_factor() == 0.0)
	blade.advance(0.06)
	var mid_shards: PackedVector2Array = blade.current_shard_positions()
	var scattered := BladeScript.shard_positions(0.0)
	var spine := BladeScript.shard_positions(1.0)
	check("shards move toward blade spine while assembling",
			mid_shards[3].distance_to(spine[3])
			< scattered[3].distance_to(spine[3]))
	blade.advance(0.07)  # total 0.13 > assemble 0.12
	check("swing after 0.12s assemble", blade.state_name() == &"swing")
	check("swing: blade + shards visible, hitbox live",
			blade.blade_visible() and blade.shards_visible()
			and blade.is_hitbox_live())
	check("swing: shard alpha full", blade.shard_alpha() == 1.0)
	check("hit lands in arc during swing (10 dmg, Lane B DamageData)",
			blade.try_hit(&"dummy", Vector2(80, 0), hp)
			and hp.health == 90.0)
	check("same swing cannot hit same target twice",
			not blade.try_hit(&"dummy", Vector2(80, 0), hp)
			and hp.health == 90.0)
	check("arc rejects behind Elyra",
			not blade.try_hit(&"dummy2", Vector2(-80, 0), hp))
	check("arc rejects beyond blade length",
			not blade.try_hit(&"dummy3", Vector2(200, 0), hp))

	# Buffer hit 2 late in swing, chain through recovery.
	blade.advance(0.05)  # swing left ~0.02, inside buffer window
	check("press late in swing buffers combo", blade.try_attack())
	blade.advance(0.09)
	check("recovery after 0.14s swing", blade.state_name() == &"recovery")
	check("recovery: blade gone, shards dispersing, hitbox dead",
			not blade.blade_visible() and blade.shards_visible()
			and not blade.is_hitbox_live())
	check("recovery: no hit", not blade.try_hit(&"dummy4", Vector2(80, 0), hp))
	check("recovery: slow move", blade.move_speed_factor() == 0.4)
	blade.advance(0.10)
	check("recovery: shard alpha fading", blade.shard_alpha() < 0.5)
	blade.advance(0.08)  # recovery done -> buffered hit 2 assembles
	check("buffered combo chains to hit 2 assemble",
			blade.state_name() == &"assemble" and blade.combo_index == 1)
	blade.advance(0.08)  # assemble2 0.08
	check("hit 2 swing", blade.state_name() == &"swing")
	check("hit 2 damage 12", blade.try_hit(&"dummy", Vector2(80, 0), hp)
			and hp.health == 78.0)

	# No buffer this time: combo window keeps step 3 alive, shards gone.
	blade.advance(0.15 + 0.19)  # swing2 + recovery2
	check("after recovery: idle, shards dispersed (A-114)",
			blade.state_name() == &"idle" and not blade.shards_visible()
			and blade.current_shard_positions().is_empty())
	check("combo window holds finisher step", blade.combo_index == 2)
	blade.advance(0.20)
	check("attack inside combo window = finisher",
			blade.try_attack() and blade.combo_index == 2
			and blade.state_name() == &"assemble")
	blade.advance(0.11)  # assemble3 0.10
	check("finisher swing", blade.state_name() == &"swing")
	check("finisher damage 18", blade.try_hit(&"dummy", Vector2(90, 0), hp)
			and hp.health == 60.0)
	check("no buffering past finisher", not blade.try_attack())
	blade.advance(0.19 + 0.33)  # swing3 + recovery3
	check("finisher -> cooldown, shards gone",
			blade.state_name() == &"cooldown" and not blade.shards_visible()
			and blade.current_shard_positions().is_empty())
	check("cooldown remaining ~0.45", blade.cooldown_remaining() > 0.40)
	check("cannot attack during cooldown", not blade.try_attack())
	blade.advance(0.46)
	check("idle after cooldown, combo reset",
			blade.state_name() == &"idle" and blade.combo_index == 0
			and blade.cooldown_remaining() == 0.0)
	check("can attack again after cooldown", blade.try_attack())

	# --- Combo drop: window expires, back to hit 1, shards never idle. ---
	var b2 = BladeScript.new()
	b2.try_attack()
	b2.advance(0.13 + 0.15 + 0.19)  # full hit 1, no buffer
	check("combo window open after hit 1", b2.combo_index == 1
			and b2.state_name() == &"idle" and not b2.shards_visible())
	b2.advance(0.36)
	check("combo drops after 0.35s window", b2.combo_index == 0)

	# --- Early press in swing does not buffer (buffer window honoured). ---
	var b3 = BladeScript.new()
	b3.try_attack()
	b3.advance(0.13)  # just entered swing, ~0.13 left > 0.10 buffer
	check("press early in swing does not buffer", not b3.try_attack())
	b3.advance(0.06)  # ~0.07 left, inside buffer window
	check("press late in swing buffers", b3.try_attack())
	var b4 = BladeScript.new()
	b4.try_attack()
	check("press during assemble refused (no double-start)",
			not b4.try_attack() and b4.state_name() == &"assemble")

	# --- Enemy i-frames trap: default 0.60 setup eats combo hit 2. ---
	var hp_iframes = HealthScript.new()
	hp_iframes.setup(100.0)  # Lane B default, wrong for enemies vs combo
	var b5 = BladeScript.new()
	b5.try_attack()
	b5.advance(0.13)
	b5.try_hit(&"dummy", Vector2(80, 0), hp_iframes)
	b5.advance(0.05)
	b5.try_attack()
	b5.advance(0.36)  # swing rest + recovery + assemble2 -> swing2
	check("documented trap: 0.60 enemy i-frames eat combo hit 2",
			b5.state_name() == &"swing"
			and not b5.try_hit(&"dummy", Vector2(80, 0), hp_iframes))

	# --- Forms: no switching in Chapter 1, stubs disabled. ---
	check("current form is the one crystal blade",
			blade.current_form == &"crystal_blade")
	check("dual form refused in Ch.1", not blade.try_switch_form(&"dual"))
	check("sword form refused in Ch.1", not blade.try_switch_form(&"sword"))
	check("scythe form refused in Ch.1", not blade.try_switch_form(&"scythe"))
	check("unknown form refused", not blade.try_switch_form(&"railgun"))
	check("later forms are disabled stubs with unlock chapter > 1",
			not BladeData.is_form_enabled(&"dual", 1)
			and not BladeData.is_form_enabled(&"scythe", 1))

	# --- Colour law: blade VFX never reads red (enemy-only). ---
	for c in [BladeData.CRYSTAL_CORE, BladeData.CRYSTAL_EDGE,
			BladeData.CRYSTAL_TRAIL]:
		check("blade colour not red %s" % str(c),
				not (c.r > 0.9 and c.g < 0.2 and c.b < 0.2))

	# --- Hitbox layers: own pair, monitoring only in swing. ---
	var hb := BladeScript.make_blade_hitbox()
	check("blade hitbox layer 16 mask 32, starts dead",
			hb.collision_layer == 16 and hb.collision_mask == 32
			and not hb.monitoring)

	# --- Touch attack button: placement vs Lane B buttons. ---
	var touch = TouchAttack.new()
	var lane_b = TouchScript.new()
	var atk: Vector2 = touch.attack_centre()
	check("attack button hits at centre", touch.press_hits_attack(atk))
	check("attack button misses far away",
			not touch.press_hits_attack(Vector2(100, 100)))
	check("attack does not overlap Dodge",
			atk.distance_to(lane_b.dodge_centre())
			> TouchAttack.ATTACK_RADIUS + TouchScript.BUTTON_RADIUS)
	check("attack does not overlap Interact",
			atk.distance_to(lane_b.interact_centre())
			> TouchAttack.ATTACK_RADIUS + TouchScript.BUTTON_RADIUS)
	check("attack radius bigger than dodge (primary action)",
			TouchAttack.ATTACK_RADIUS > TouchScript.BUTTON_RADIUS)

	print("RESULT pass=%d fail=%d" % [_pass, _fail])
	quit(0 if _fail == 0 else 1)
