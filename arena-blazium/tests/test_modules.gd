extends AutoworkTest
## Blazium built-in modules smoke: Autowork + SQLite + Tiled importer.
## All three ship inside Blazium 0.9.149 — no addon download/enable needed.


func test_sqlite_module_roundtrip() -> void:
	assert_true(ClassDB.class_exists("SQLite"))
	var res := SQLiteDatabase.new()
	assert_true(res.load_from("user://autowork_smoke.db"))
	var db := SQLite.new()
	db.database = res
	db.execute_query("CREATE TABLE IF NOT EXISTS t (id INTEGER PRIMARY KEY, name TEXT)")
	db.execute_query("INSERT INTO t (name) VALUES ('elyra')")
	assert_true(db.get_tables().has("t"))


func test_tiled_importer_module() -> void:
	assert_true(ClassDB.class_exists("ResourceImporterTiled"))
	assert_true(ClassDB.class_exists("TiledMap"))
	var scene: PackedScene = load("res://maps/arena_test.tmx")
	assert_not_null(scene)


func test_arena_assets_present() -> void:
	for dir_name in ["south", "south-east", "east", "north-east",
			"north", "north-west", "west", "south-west"]:
		assert_true(ResourceLoader.exists("res://assets/elyra/idle/%s.png" % dir_name))
		assert_true(ResourceLoader.exists(
			"res://assets/elyra/walk/%s/frame_000.png" % dir_name))
