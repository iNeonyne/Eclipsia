extends SceneTree
## Cycle4 temp-project proof: load compressed atlas variants in Blazium.
## Run in a disposable project with cycle4/ copied to res://cycle4/.
## Prints PASS/FAIL per texture; exits non-zero on any failure.

const NPCS := ["shrine_keeper", "guard_captain", "innkeeper",
	"scout_cartographer", "smith", "messenger_boy"]
const VARIANTS := [
	["atlases_png_lossless", "png"],
	["atlases_webp_lossless", "webp"],
	["atlases_webp_q92", "webp"],
	["atlases_png256", "png"],
]

func _check(path: String, expect: Vector2) -> bool:
	var tex: Texture2D = load(path)
	if tex == null:
		print("FAIL load null ", path)
		return false
	var size := tex.get_size()
	if size != expect:
		print("FAIL size ", path, " got ", size, " want ", expect)
		return false
	print("PASS ", path, " ", size)
	return true

func _init() -> void:
	var failures := 0
	var checked := 0
	for npc in NPCS:
		for v in VARIANTS:
			checked += 1
			var path := "res://cycle4/%s/npc_%s_8dir_atlas_256x384.%s" % [v[0], npc, v[1]]
			if not _check(path, Vector2(1024, 768)):
				failures += 1
	for v in VARIANTS:
		checked += 1
		var path := "res://cycle4/%s/npc_portraits_neutral_talk_atlas_384.%s" % [v[0], v[1]]
		if not _check(path, Vector2(1536, 1152)):
			failures += 1
	print("RESULT failures=", failures, " checked=", checked)
	quit(1 if failures > 0 else 0)
