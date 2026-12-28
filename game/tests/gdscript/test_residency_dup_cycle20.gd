extends AutoworkTest
## Cycle20 duplicate-waste fix: detailed-NPC walk frame 3 was
## byte-identical to frame 1 in all 6 sets x 5 authored dirs
## (30 shipped copies, 11.25 MiB RGBA of the audit's 12.54).
## SpriteFrames now alias frame 3 to the frame-1 texture
## (same pixels, same timing) and the unreferenced *_3.png
## copies are export-excluded, not deleted: if art later
## authors a distinct frame 3, re-point the tres and drop
## the exclude. Remaining dup waste (briar shared x2 dirs,
## UI primary/secondary + locked icons, manifest/GLB-uri
## referenced) is documented in
## studio/evidence/residency-gate-cycle20/.

const DETAILED := [
	"npc_guard_captain", "npc_innkeeper", "npc_messenger_boy",
	"npc_scout_cartographer", "npc_shrine_keeper", "npc_smith"]
const WALK_DIRS := ["s", "se", "e", "ne", "n"]


func test_walk_frame3_aliases_frame1_texture() -> void:
	for npc in DETAILED:
		var path := "res://assets/npc_detailed_ch1/" \
				+ "spriteframes_y368/%s_spriteframes.tres" % npc
		var frames := load(path) as SpriteFrames
		assert_true(frames != null, path)
		if frames == null:
			continue
		for dir in WALK_DIRS:
			var anim: String = "walk_" + dir
			assert_true(frames.has_animation(anim),
					npc + " " + anim)
			assert_eq(frames.get_frame_count(anim), 4,
					npc + " " + anim + " keeps 4 frames")
			var f1 := frames.get_frame_texture(anim, 1)
			var f3 := frames.get_frame_texture(anim, 3)
			assert_true(f1 != null and f1 == f3,
					npc + " " + anim + " f3 aliases f1")
			assert_true(f1.resource_path.ends_with(
					"_walk_%s_1.png" % dir),
					npc + " " + anim + " f1 path")


func test_no_tres_references_walk_frame3_files() -> void:
	for npc in DETAILED:
		var text := FileAccess.get_file_as_string(
				"res://assets/npc_detailed_ch1/"
				+ "spriteframes_y368/%s_spriteframes.tres" % npc)
		assert_false("_walk_s_3.png" in text, npc)
		assert_false("_walk_se_3.png" in text, npc)
		assert_false("_walk_e_3.png" in text, npc)
		assert_false("_walk_ne_3.png" in text, npc)
		assert_false("_walk_n_3.png" in text, npc)


func test_export_excludes_unreferenced_walk_frame3() -> void:
	var presets := FileAccess.get_file_as_string(
			"res://export_presets.cfg")
	assert_true("*assets/npc_detailed_ch1/sprites_y368/"
			+ "*_walk_*_3.png" in presets,
			"walk frame3 copies export-excluded")
	# Frame 1 (the aliased canonical) still ships.
	assert_false("*_walk_*_1.png" in presets,
			"walk frame1 not excluded")
