class_name DialogueState
extends RefCounted
## Narrow game-owned facade exposed to Dialogue Manager as the ONLY extra
## game state (trial rule, 2026-12-30). Dialogue Manager is flow/
## presentation only; the game owns flags and saving. Trusted, in-repo
## .dialogue files only — this facade is not a sandbox for untrusted or
## mod dialogue. Unknown flag ids are rejected and logged, never written.
##
## The flags Dictionary is shared by reference with the demo, so a
## `do set_flag(...)` mutation in dialogue is immediately visible to
## gameplay and to SaveSystem. Reward/flag mutations must run with
## MutationBehaviour.Wait (Skip silently drops mutations by design).

const ALLOWED_FLAGS: Array[String] = [
	"read_signpost",
	"well_ribbon",
	"met_alba",
]
const MAX_FLAG_VALUE_LENGTH := 64

var flags: Dictionary
var rejected: Array[String] = []


func _init(shared_flags: Dictionary = {}) -> void:
	flags = shared_flags


func has_flag(id: String) -> bool:
	if id not in ALLOWED_FLAGS:
		rejected.append("has_flag:" + id)
		return false
	return flags.has(id)


func flag_value(id: String) -> String:
	if id not in ALLOWED_FLAGS:
		rejected.append("flag_value:" + id)
		return ""
	return str(flags.get(id, ""))


func set_flag(id: String, value: String) -> bool:
	if id not in ALLOWED_FLAGS:
		rejected.append("set_flag:" + id)
		return false
	if value.strip_edges() == "" or value.length() > MAX_FLAG_VALUE_LENGTH:
		rejected.append("set_flag_value:" + id)
		return false
	flags[id] = value
	return true


func clear_flag(id: String) -> bool:
	if id not in ALLOWED_FLAGS:
		rejected.append("clear_flag:" + id)
		return false
	flags.erase(id)
	return true
