extends SceneTree
## Build the preview patch PCK: game3d code/scene/shader files at their
## res:// paths (imported assets stay in the base APK). Usage:
## blazium --headless --path game3d --script <this> -- <out.pck>

const ROOTS := ["scripts", "scenes", "shaders", "godrays"]
const EXTS := ["gd", "tscn", "gdshader", "gdshaderinc", "tres", "uid"]


func _init() -> void:
	var out := OS.get_cmdline_user_args()[0]
	var packer := PCKPacker.new()
	if packer.pck_start(out) != OK:
		push_error("pck_start failed")
		quit(1)
		return
	var count := 0
	for root in ROOTS:
		count += _add_dir(packer, root)
	if packer.flush() != OK:
		push_error("flush failed")
		quit(1)
		return
	print("PACK files=", count, " out=", out)
	quit(0)


func _add_dir(packer: PCKPacker, rel: String) -> int:
	var dir := DirAccess.open("res://" + rel)
	if dir == null:
		return 0
	var count := 0
	for name in dir.get_files():
		if name.get_extension() in EXTS:
			var path := rel.path_join(name)
			if packer.add_file("res://" + path,
					ProjectSettings.globalize_path("res://" + path)) == OK:
				count += 1
	for name in dir.get_directories():
		count += _add_dir(packer, rel.path_join(name))
	return count
