extends SceneTree
func _init() -> void:
	var fails := 0
	var sf: SpriteFrames = load("res://assets/characters/elyra/elyra_walk16_spriteframes.tres")
	if sf == null:
		print("FAIL load walk tres"); quit(1); return
	var names := sf.get_animation_names()
	print("walk anims=", names.size())
	if names.size() != 16: fails += 1
	var facing = load("res://elyra_facing16.gd")
	for i in 16:
		var anim: String = "walk_" + facing.DIR_NAMES[i]
		if not sf.has_animation(anim): print("FAIL missing ", anim); fails += 1; continue
		if sf.get_frame_count(anim) != 8: print("FAIL frames ", anim); fails += 1
		if not is_equal_approx(sf.get_animation_speed(anim), 10.0): fails += 1
		if not sf.get_animation_loop(anim): fails += 1
		for f in 8:
			var tex := sf.get_frame_texture(anim, f)
			if tex == null or tex.get_size() != Vector2(256, 384):
				print("FAIL tex ", anim, " ", f); fails += 1
	# AnimatedSprite2D playback advance (manual frame stepping)
	var spr := AnimatedSprite2D.new()
	spr.sprite_frames = sf
	root.add_child(spr)
	spr.play("walk_ese")
	if spr.animation != &"walk_ese" or not spr.is_playing(): fails += 1
	spr.frame = 7
	if spr.frame != 7: fails += 1
	# idle tres still loads alongside (16 anims) - no regression
	var idle: SpriteFrames = load("res://assets/characters/elyra/elyra_idle16_spriteframes.tres")
	if idle == null or idle.get_animation_names().size() != 16: fails += 1
	print("RESULT ", "PASS" if fails == 0 else "FAIL %d" % fails)
	quit(0 if fails == 0 else 1)
