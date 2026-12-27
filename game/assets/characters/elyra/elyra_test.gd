extends Node2D
## Internal AnimatedSprite2D proof: 16 directions x actions, body + separate
## shard layer, foot pivot at node origin. Captures one frame to
## res://assets/characters/elyra/elyra_engine_capture.png when run with
## --elyra-capture (internal QC only, not for chat/publish).

const DIRS := ["e","ese","se","sse","s","ssw","sw","wsw","w","wnw","nw","nnw","n","nne","ne","ene"]
const ACTIONS := ["idle","walk","run","dash","attack","hurt"]
var _t := 0.0

func _ready() -> void:
	var body_frames: SpriteFrames = load("res://assets/characters/elyra/elyra_spriteframes.tres")
	var shard_frames: SpriteFrames = load("res://assets/characters/elyra/elyra_shards_spriteframes.tres")
	# 16-dir idle row + action row (SE), display scale 112/148.
	for i in 16:
		_spawn(body_frames, shard_frames, "idle_" + DIRS[i], Vector2(70 + i * 76, 300))
	for i in ACTIONS.size():
		_spawn(body_frames, shard_frames, ACTIONS[i] + "_se", Vector2(140 + i * 170, 560))
	if "--elyra-capture" in OS.get_cmdline_user_args():
		await get_tree().create_timer(0.6).timeout
		await RenderingServer.frame_post_draw
		var img := get_viewport().get_texture().get_image()
		img.save_png("res://assets/characters/elyra/elyra_engine_capture.png")
		print("ELYRA_CAPTURE_SAVED ", img.get_size())
		get_tree().quit()

func _spawn(bf: SpriteFrames, sf: SpriteFrames, anim: String, pos: Vector2) -> void:
	for frames in [bf, sf]:
		var s := AnimatedSprite2D.new()
		s.sprite_frames = frames
		s.animation = anim
		# Cell 160x168, foot pivot (80,160): offset so origin = foot centre.
		s.offset = Vector2(0, 84 - 160)
		s.scale = Vector2.ONE * (112.0 / 148.0)
		s.position = pos
		s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		add_child(s)
		s.play()
	var label := Label.new()
	label.text = anim
	label.position = pos + Vector2(-34, 6)
	label.add_theme_font_size_override("font_size", 13)
	add_child(label)
	var shadow := Polygon2D.new()
	shadow.polygon = PackedVector2Array([Vector2(-26,0),Vector2(0,-7),Vector2(26,0),Vector2(0,7)])
	shadow.color = Color(0,0,0,0.35)
	shadow.position = pos
	shadow.z_index = -1
	add_child(shadow)
