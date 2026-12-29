extends AutoworkTest
## Updater manifest/verify logic (maker test, independent QC owed).
## Network flow + Android restart NOT RUN here (device owed).

const SHA := "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"


func _manifest_text(patch_version: int, base: String = "0.1.0") -> String:
	return JSON.stringify({
		"schema": 1,
		"base_version": base,
		"patch_version": patch_version,
		"notes": "test",
		"pck": {
			"file": "patch_v%d.pck" % patch_version,
			"url": "https://github.com/iNeonyne/Eclipsia/releases/download/updates/patch_v%d.pck" % patch_version,
			"sha256": SHA,
			"size": 12345,
		},
	})


func test_parse_valid_manifest() -> void:
	var m := EclipsiaUpdater.parse_manifest(_manifest_text(2), "0.1.0")
	assert_false(m.is_empty())
	assert_eq(int(m["patch_version"]), 2)
	assert_eq(String(m["file"]), "patch_v2.pck")
	assert_eq(int(m["size"]), 12345)


func test_rejects_wrong_base_and_garbage() -> void:
	assert_true(EclipsiaUpdater.parse_manifest(_manifest_text(2, "9.9.9"), "0.1.0").is_empty(),
		"patch for another base APK refused")
	assert_true(EclipsiaUpdater.parse_manifest("not json", "0.1.0").is_empty())
	assert_true(EclipsiaUpdater.parse_manifest("{}", "0.1.0").is_empty())
	var traversal := _manifest_text(2).replace("patch_v2.pck", "../evil.pck")
	assert_true(EclipsiaUpdater.parse_manifest(traversal, "0.1.0").is_empty(),
		"path traversal file name refused")
	var http := _manifest_text(2).replace("https://", "http://")
	assert_true(EclipsiaUpdater.parse_manifest(http, "0.1.0").is_empty(),
		"non-https pack URL refused")


func test_should_update_only_newer() -> void:
	var m := EclipsiaUpdater.parse_manifest(_manifest_text(3), "0.1.0")
	assert_true(EclipsiaUpdater.should_update(m, 0))
	assert_true(EclipsiaUpdater.should_update(m, 2))
	assert_false(EclipsiaUpdater.should_update(m, 3))
	assert_false(EclipsiaUpdater.should_update(m, 4))
	assert_false(EclipsiaUpdater.should_update({}, 0))


func test_verify_file_hash_and_size() -> void:
	var path := "user://updater_verify_test.bin"
	var f := FileAccess.open(path, FileAccess.WRITE)
	f.store_string("eclipsia patch payload")
	f.close()
	var sha := FileAccess.get_sha256(path)
	assert_true(EclipsiaUpdater.verify_file(path, sha, 22))
	assert_false(EclipsiaUpdater.verify_file(path, SHA, 22),
		"wrong hash refused")
	assert_false(EclipsiaUpdater.verify_file(path, sha, 999),
		"wrong size refused")
	assert_false(EclipsiaUpdater.verify_file("user://does_not_exist.pck", sha, 22))
	DirAccess.remove_absolute(ProjectSettings.globalize_path(path))
