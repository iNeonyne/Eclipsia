extends Node2D
## Elyra Ch1 capture proof: body + separate shard layer + shadow, 8 dirs x key anims.
## Run: blazium --path <project> res://assets/characters/elyra_ch1/elyra_ch1_capture.tscn
## Saves user://elyra_ch1_engine_capture.png then quits. Not town/quest code.

const DIRS := ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
const ANIMS := ["idle", "walk", "run", "attack_dual", "attack_sword", "attack_scythe", "ultimate", "kneel"]

func _ready() -> void:
	get_tree().root.content_scale_mode = Window.CONTENT_SCALE_MODE_DISABLED
	get_tree().root.size = Vector2i(2048, 1536)
	var body_frames: SpriteFrames = load("res://assets/characters/elyra_ch1/elyra_body_spriteframes.tres")
	var shard_frames: SpriteFrames = load("res://assets/characters/elyra_ch1/elyra_shards_spriteframes.tres")
	assert(body_frames != null and shard_frames != null)
	# validate every anim/dir exists with frames
	var missing := 0
	for anim in ["idle","walk","run","dash","hurt","talk","attack_dual","attack_sword","attack_scythe","ultimate","kneel","death"]:
		for d in DIRS:
			var n: String = anim + "_" + d
			if not body_frames.has_animation(n) or body_frames.get_frame_count(n) == 0:
				missing += 1
			if not shard_frames.has_animation(n) or shard_frames.get_frame_count(n) == 0:
				missing += 1
	print("ELYRA_CH1_MISSING_ANIMS=", missing)
	print("ELYRA_CH1_BODY_ANIMS=", body_frames.get_animation_names().size())
	var bg := ColorRect.new()
	bg.color = Color(0.09, 0.08, 0.15)
	bg.size = Vector2(2048, 1536)
	add_child(bg)
	for row in ANIMS.size():
		for col in DIRS.size():
			var anim: String = ANIMS[row]
			var d: String = DIRS[col]
			var frame := 2 if body_frames.get_frame_count(anim + "_" + d) > 2 else 0
			for layer in 2:
				var spr := Sprite2D.new()
				spr.texture = (body_frames if layer == 0 else shard_frames).get_frame_texture(anim + "_" + d, frame)
				spr.position = Vector2(col * 256 + 128, row * 192 + 96)
				spr.scale = Vector2(0.5, 0.5)
				add_child(spr)
	await get_tree().process_frame
	await get_tree().process_frame
	await RenderingServer.frame_post_draw
	var img := get_viewport().get_texture().get_image()
	var path := "user://elyra_ch1_engine_capture.png"
	img.save_png(path)
	print("ELYRA_CH1_CAPTURE=", ProjectSettings.globalize_path(path), " size=", img.get_size())
	get_tree().quit(0 if missing == 0 else 1)
