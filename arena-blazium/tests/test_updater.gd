extends AutoworkTest
## Arena updater pure-logic tests (no network).


func _manifest_text() -> String:
	return JSON.stringify({
		"schema": 1,
		"base_version": "0.1.0-arena-preview.2",
		"patch_version": 1,
		"notes": "test",
		"pck": {
			"file": "patch_v1.pck",
			"url": "https://github.com/iNeonyne/Eclipsia/releases/download/arena-updates/patch_v1.pck",
			"sha256": "a".repeat(64),
			"size": 12345,
		},
	})


func test_parse_manifest_ok() -> void:
	var m := ArenaUpdater.parse_manifest(_manifest_text(), ArenaUpdater.BASE_VERSION)
	assert_eq(int(m.get("patch_version", 0)), 1)
	assert_eq(String(m.get("file", "")), "patch_v1.pck")
	assert_true(ArenaUpdater.should_update(m, 0))
	assert_false(ArenaUpdater.should_update(m, 1))


func test_parse_manifest_rejects_wrong_base_and_host() -> void:
	assert_true(ArenaUpdater.parse_manifest(_manifest_text(), "other").is_empty())
	var bad := _manifest_text().replace("github.com/iNeonyne/Eclipsia", "evil.example/x")
	assert_true(ArenaUpdater.parse_manifest(bad, ArenaUpdater.BASE_VERSION).is_empty())
	var traversal := _manifest_text().replace("patch_v1.pck", "../patch_v1.pck")
	assert_true(ArenaUpdater.parse_manifest(traversal, ArenaUpdater.BASE_VERSION).is_empty())


func test_verify_file_hash_and_size() -> void:
	var path := "user://updater_test.bin"
	var f := FileAccess.open(path, FileAccess.WRITE)
	f.store_string("eclipsia")
	f.close()
	var sha := FileAccess.get_sha256(path)
	assert_true(ArenaUpdater.verify_file(path, sha, 8))
	assert_false(ArenaUpdater.verify_file(path, sha, 9))
	assert_false(ArenaUpdater.verify_file(path, "b".repeat(64), 8))
