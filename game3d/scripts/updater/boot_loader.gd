extends Node
## Boot loader = base APK main scene (spec §5). Verifies + loads the
## active/pending signed pack (or falls back to bundled content), then
## hands over to the game main scene and marks boot-ok. With no pinned
## trusted key (dev builds) no downloaded pack can load: bundled only.

const GAME_SCENE := "res://scenes/main.tscn"

var _manager: UpdateManager


func _ready() -> void:
	_manager = UpdateManager.new()
	add_child(_manager)
	if not OS.has_feature("editor"):
		_manager.boot_load()
	_start_game.call_deferred()


func _start_game() -> void:
	var err := get_tree().change_scene_to_file(GAME_SCENE)
	if err != OK:
		push_error("Boot loader: could not load game scene (%d)" % err)
		return
	# Scene change succeeded: this pack booted. (Full game: mark after
	# menu + save load; proof scene has neither yet.)
	_manager.mark_boot_ok()
