extends SceneTree

func _init() -> void:
	var npcs := ["shrine_keeper", "guard_captain", "innkeeper", "scout_cartographer", "smith", "messenger_boy"]
	var variants := ["spriteframes", "spriteframes_y368"]
	var failures := 0
	for variant in variants:
		for npc in npcs:
			var path := "res://assets/npc_detailed_ch1/%s/npc_%s_spriteframes.tres" % [variant, npc]
			var res: Resource = load(path)
			if res == null or not (res is SpriteFrames):
				print("FAIL load ", path, " -> ", res)
				failures += 1
				continue
			var sf := res as SpriteFrames
			var anims := sf.get_animation_names()
			var total_frames := 0
			var bad_tex := 0
			for a in anims:
				var n := sf.get_frame_count(a)
				total_frames += n
				for i in n:
					var tex := sf.get_frame_texture(a, i)
					if tex == null or tex.get_width() <= 0 or tex.get_height() <= 0:
						bad_tex += 1
			var ok := anims.size() == 25 and bad_tex == 0 and sf.has_animation("idle") and sf.has_animation("talk") and sf.has_animation("walk_s") and sf.has_animation("dir_sw")
			if not ok:
				failures += 1
			print(("PASS " if ok else "FAIL "), variant, "/", npc, " anims=", anims.size(), " total_frames=", total_frames, " idle_frames=", sf.get_frame_count("idle"), " walk_s_frames=", sf.get_frame_count("walk_s"), " bad_tex=", bad_tex, " idle_tex_size=", sf.get_frame_texture("idle", 0).get_size())
	print("RESULT failures=", failures, " checked=", variants.size() * npcs.size())
	quit(1 if failures > 0 else 0)
