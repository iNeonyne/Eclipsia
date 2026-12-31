extends SceneTree
## Build a delta PCK with ONLY the listed changed/added files.
## Usage: blazium --headless --path game3d --script <this> -- <out.pck> <paths.txt>
## paths.txt: one res://-relative path per line (delta.py download list).

func _init() -> void:
	var args := OS.get_cmdline_user_args()
	var out := args[0]
	var list := FileAccess.get_file_as_string(args[1]).split("\n", false)
	var packer := PCKPacker.new()
	if packer.pck_start(out) != OK:
		push_error("pck_start failed")
		quit(1)
		return
	var count := 0
	for rel in list:
		var path := rel.strip_edges()
		if path.is_empty():
			continue
		if packer.add_file("res://" + path,
				ProjectSettings.globalize_path("res://" + path)) == OK:
			count += 1
		else:
			push_error("add_file failed: " + path)
			quit(1)
			return
	if packer.flush() != OK:
		push_error("flush failed")
		quit(1)
		return
	print("DELTA_PACK files=", count, " out=", out)
	quit(0)
