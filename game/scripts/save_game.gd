class_name SaveGame
extends Node
## Versioned JSON save: sanctuary, HP, crystal form, quest flags/state.
##
## Integrity rules (ui-systems-specs + doc05 payload checksum): atomic
## write via temp file, SHA-256 payload checksum verified on load (a
## checksum mismatch is corruption and falls back; pre-checksum legacy
## saves without the key still load), last good save kept as .bak, load
## tries primary -> backup -> fresh default and reports which source
## won; a newer-schema save is refused, never
## half-loaded; older saves migrate one version at a time; everything is
## validated/sanitised before it can touch live state. Plain data only:
## stable string IDs, numbers, bools. No node paths, no live objects.
##
## Use (instance): var save := SaveGame.new(); add_child(save)
##   var result := save.load_now()      # {ok, source, recovered, state}
##   save.set_flag("flag_first_meal_done", true)
##   save.state["sanctuary_id"] = "western_awakening"; save.save_now()
## Or statelessly: SaveGame.save_state(state) / SaveGame.load_state().

signal saved(path: String)
signal loaded(source: String, recovered: bool)

const SCHEMA_VERSION := 1
const SAVE_PATH := "user://eclipsia_save.json"
## doc05 G5: every written save carries a SHA-256 checksum over the
## canonical payload (this key excluded). Not part of live state:
## validate() drops it, save_state() re-stamps it on every write.
const CHECKSUM_KEY := "payload_checksum"
const FORMS: Array[String] = ["dual_blades", "sword", "scythe"]
const QUEST_ID_SECOND_BOWL := "sq_west_second_bowl"
const QUEST_STATES: Array[String] = ["not_offered", "offered", "active", "abandoned", "complete"]
const POT_STATES: Array[String] = ["kitchen", "carried", "returned"]
const COMPLETION_FLAG_SECOND_BOWL := "state_sq_west_second_bowl_complete"
const CODEX_SECOND_BOWL := "codex_west_alba_soup"
const JOURNAL_SECOND_BOWL_COMPLETE := "jrnl_sq_west_second_bowl_complete"
const JOURNAL_SECOND_BOWL_TITLE_COMPLETE := "jrnl_sq_west_second_bowl_title_complete"
const JOURNAL_SECOND_BOWL_TITLE_ACCEPT := "jrnl_sq_west_second_bowl_title_accept"
const JOURNAL_SECOND_BOWL_ACCEPT := "jrnl_sq_west_second_bowl_accept"
const JOURNAL_SECOND_BOWL_MILLOW := "jrnl_sq_west_second_bowl_millow"
const JOURNAL_SECOND_BOWL_FORD := "jrnl_sq_west_second_bowl_ford"
const JOURNAL_SECOND_BOWL_CART := "jrnl_sq_west_second_bowl_cart"
const JOURNAL_SECOND_BOWL_ABANDON := "jrnl_sq_west_second_bowl_abandon"
const FLAG_SHARED_TABLE_SET := "flag_shared_table_set"
## Chapter 1 progression flag IDs (pinned: dialogue data + Main read
## these exact strings; renaming one is a save-compat break, Q-14).
const FLAG_FIRST_MEAL_DONE := "flag_first_meal_done"
const FLAG_REGION_WEST_OPEN := "flag_region_west_open"
const FLAG_DAWNBRAND_RESONANCE_DONE := "flag_dawnbrand_resonance_done"
const FLAG_CH1_CLOSE_DONE := "flag_ch1_close_done"
## Ch.2/Ch.3 close flags (proto quest machines quest_ch2_cinder_halo.gd /
## quest_chapter3.gd own these exact strings; pinned here for save compat).
const FLAG_CH2_CLOSE_DONE := "flag_ch2_close_done"
const FLAG_CH3_CLOSE_DONE := "flag_ch3_close_done"
## Save pin (Q-14): every ID a shipped save may contain, exact strings.
## Renaming any value is a save-compat break; tests pin this table.
## Skill applied ID is dawnbrand_arc (not dawnbrand); sanctuary IDs are
## the greybox ids (western_awakening is the legacy default alias only).
const PINNED_IDS := {
	"schema_version": SCHEMA_VERSION,
	"quest_second_bowl": QUEST_ID_SECOND_BOWL,
	"codex_second_bowl": CODEX_SECOND_BOWL,
	"journal_second_bowl_complete": JOURNAL_SECOND_BOWL_COMPLETE,
	"journal_second_bowl_title_complete": JOURNAL_SECOND_BOWL_TITLE_COMPLETE,
	"flag_first_meal_done": FLAG_FIRST_MEAL_DONE,
	"flag_region_west_open": FLAG_REGION_WEST_OPEN,
	"flag_dawnbrand_resonance_done": FLAG_DAWNBRAND_RESONANCE_DONE,
	"flag_ch1_close_done": FLAG_CH1_CLOSE_DONE,
	"flag_ch2_close_done": FLAG_CH2_CLOSE_DONE,
	"flag_ch3_close_done": FLAG_CH3_CLOSE_DONE,
	"skill_dawnbrand_arc": "dawnbrand_arc",
	"sanctuary_western_shrine": "western_shrine",
	"sanctuary_briarford": "briarford",
	"form_dual_blades": "dual_blades",
}
## Bounds so a corrupt/hostile save cannot grow state without limit.
const MAX_WORLD_DELTAS := 512
const MAX_PLAIN_DEPTH := 6
## Breadth caps so a corrupt/hostile save cannot grow state without
## limit (depth alone does not bound a 100k-entry list/dict).
const MAX_ID_LIST := 512 ## seen/journal/codex/discovered entries
const MAX_ID_LENGTH := 256
const MAX_QUEST_FLAGS := 512
const MAX_QUESTS := 128
const MAX_PLAIN_BREADTH := 256 ## entries per array/dict in plain data
const MAX_PLAIN_STRING := 4096
const MAX_SCAN := 8192 ## entries scanned per collection, valid or not
const MAX_SANCTUARY_POS := 100000.0 ## |x|,|y| bound; world is ~3400x1500
const MAX_PLAYTIME_SEC := 1000000000.0
const MAX_SAVED_AT_UNIX := 4102444800 ## 2100-01-01
const MAX_SLOTS := 3 ## save slots 0..2, each with own .bak fallback
const MAX_DEATH_LOG := 32 ## recent death causes kept (92: hint trigger)
## S2/S3 crystal-milestone tiers per form (gdd §27: Skill 2/3 unlock
## by crystal upgrade / skill-tree milestones, same arc as the form).
## skill_milestones[form]: 0 = neither, 1 = S2 (slot 1) unlocked,
## 2 = S3 (slot 2) unlocked. S1 is NOT stored here — it derives
## from the resonance flag (Dual) / form-unlock chapter (Sword
## Ch.2, Scythe Ch.4), so the two sources can never disagree.
const SKILL_MILESTONE_MAX := 2

var state: Dictionary = default_state()
var last_load_source := "" ## "primary" | "backup" | "default" after load_now().


static func default_state() -> Dictionary:
	return {
		"schema_version": SCHEMA_VERSION,
		"chapter": 1,
		"sanctuary_id": "western_awakening",
		"sanctuary_pos": [292.0, 416.0], ## beside the shrine; integrator may override
		"hp": 100.0,
		"max_hp": 100.0,
		"form": "dual_blades", ## Chapter 1 form; sword/scythe unlock later
		"skill_milestones": {"dual_blades": 0, "sword": 0, "scythe": 0},
			## S2/S3 crystal-milestone tier per form (see
			## SKILL_MILESTONE_MAX); legacy saves without the key
			## validate to all-zero (locked, never invented).
		"quest_flags": {}, ## String -> bool, e.g. flag_first_meal_done
		"quests": {QUEST_ID_SECOND_BOWL: {
			"state": "not_offered", "objective_index": 0,
			"delivered_millow": false, "delivered_ford": false,
			"cart_home": false, "pot": "kitchen", "reward_granted": false,
			"npc_trader_at_briarford": false, "npc_repairer_at_briarford": false,
		}},
		"discovered_sanctuaries": [], ## sanctuary ids; fast-travel set.
			## Empty = none discovered yet (fresh game). Respawn target
			## (sanctuary_id) is always a member once this is non-empty.
		"world_deltas": {}, ## stable_id -> plain Dictionary (streaming
			## world-state deltas; survive cell unload / fast travel)
		"seen_dialogue": [], ## sequence ids already viewed (skip gating)
		"journal_unlocked": [], ## journal entry ids, persist past ch1 close (canon s31.3)
		"codex_unlocked": [], ## codex ids; unlocked stays readable, locked never unlocks late
		"death_log": [], ## [{cause, sanctuary_id}] recent deaths (92)
		"playtime_sec": 0.0,
		"saved_at_unix": 0,
	}


# ------------------------------------------------------------ validation

## Canonical plain-data encoding for the payload checksum: dict keys
## sorted, integral floats collapsed to ints (JSON round-trip turns
## 100 into 100.0), strings JSON-escaped. Deterministic across a
## write -> parse cycle, which is the only equality that matters.
static func _canonical_payload(value: Variant, depth: int = 0) -> String:
	if depth > 32:
		return "<too-deep>"
	match typeof(value):
		TYPE_NIL:
			return "null"
		TYPE_BOOL:
			return "true" if bool(value) else "false"
		TYPE_INT:
			return str(int(value))
		TYPE_FLOAT:
			var f := float(value)
			if not is_finite(f):
				return "<non-finite>"
			if f == floorf(f) and absf(f) <= 9007199254740991.0:
				return str(int(f))
			return String.num(f, 17)
		TYPE_STRING:
			return JSON.stringify(String(value))
		TYPE_ARRAY:
			var parts: Array[String] = []
			for item: Variant in value:
				parts.append(_canonical_payload(item, depth + 1))
			return "[" + ",".join(parts) + "]"
		TYPE_DICTIONARY:
			var keys: Array[String] = []
			for key: Variant in value:
				keys.append(String(key))
			keys.sort()
			var parts: Array[String] = []
			for key: String in keys:
				parts.append(JSON.stringify(key) + ":" \
					+ _canonical_payload(value[key], depth + 1))
			return "{" + ",".join(parts) + "}"
	return "<unsupported>"


## SHA-256 over the canonical payload with CHECKSUM_KEY excluded.
static func payload_checksum(payload: Dictionary) -> String:
	var body := payload.duplicate(true)
	body.erase(CHECKSUM_KEY)
	return _canonical_payload(body).sha256_text()


## Returns {ok, errors, state}: state is a sanitised copy (unknown keys
## dropped, numbers clamped, wrong types replaced by defaults). ok=false
## for unrecoverable shape problems (not a dict, bad/newer version) or
## a present-but-mismatching payload checksum (corruption: the loader
## falls back to .bak instead of sanitising tampered values into live
## state). A missing checksum is a pre-checksum legacy save and loads.
static func validate(raw: Variant) -> Dictionary:
	if typeof(raw) != TYPE_DICTIONARY:
		return {"ok": false, "errors": ["save is not a JSON object"], "state": default_state()}
	var src: Dictionary = raw
	# Strict numeric check: int({}) / float("x") would error or silently
	# coerce; a corrupt save must fall back, never crash the loader.
	var raw_version: Variant = src.get("schema_version", null)
	if not _is_number(raw_version) or float(raw_version) != floorf(float(raw_version)):
		return {"ok": false, "errors": ["missing/invalid schema_version"], "state": default_state()}
	var version := int(raw_version)
	if version < 0:
		return {"ok": false, "errors": ["missing schema_version"], "state": default_state()}
	if version > SCHEMA_VERSION:
		return {"ok": false, "errors": ["save schema v%d is newer than this build v%d; refused" % [version, SCHEMA_VERSION]], "state": default_state()}
	if src.has(CHECKSUM_KEY):
		var stamped := _as_string(src[CHECKSUM_KEY]).to_lower()
		if stamped.length() != 64 or stamped != payload_checksum(src):
			return {"ok": false, "errors": ["payload checksum mismatch; save treated as corrupt"], "state": default_state()}
	var migrated := _migrate(src.duplicate(true), version)
	var out := default_state()
	var errors: Array[String] = []

	# Strict chapter: integral numbers only (JSON 1.0 ok, 1.9 is
	# corrupt and must not truncate to 1); out-of-range clamps.
	if _is_integral(migrated.get("chapter", 1)):
		out["chapter"] = clampi(int(migrated.get("chapter", 1)), 1, 99)
	else:
		errors.append("chapter not an integer; default kept")
	var sanctuary := _as_string(migrated.get("sanctuary_id", "")).strip_edges()
	if sanctuary != "" and sanctuary.length() <= MAX_ID_LENGTH:
		out["sanctuary_id"] = sanctuary
	else:
		errors.append("sanctuary_id empty/oversized; default kept")
	var pos: Variant = migrated.get("sanctuary_pos", [])
	if typeof(pos) == TYPE_ARRAY and (pos as Array).is_empty() \
			and migrated.has("sanctuary_pos"):
		# Explicit [] = no stored position (fallback/re-anchor
		# cleared it): keep [] so the caller uses the sanctuary's
		# own respawn point. Resurrecting the default coordinates
		# would pair them with whatever sanctuary_id now holds.
		out["sanctuary_pos"] = []
	elif typeof(pos) == TYPE_ARRAY and (pos as Array).size() == 2 \
			and _is_number((pos as Array)[0]) and _is_number((pos as Array)[1]) \
			and absf(float((pos as Array)[0])) <= MAX_SANCTUARY_POS \
			and absf(float((pos as Array)[1])) <= MAX_SANCTUARY_POS:
		out["sanctuary_pos"] = [float((pos as Array)[0]), float((pos as Array)[1])]
	elif migrated.has("sanctuary_pos"):
		errors.append("sanctuary_pos invalid/out of bounds; default kept")
	out["max_hp"] = clampf(_as_float(migrated.get("max_hp", 100.0), 100.0), 1.0, 100000.0)
	out["hp"] = clampf(_as_float(migrated.get("hp", out["max_hp"]), float(out["max_hp"])),
		0.0, float(out["max_hp"]))
	var form := _as_string(migrated.get("form", "dual_blades"))
	if form in FORMS:
		out["form"] = form
	else:
		errors.append("unknown form '%s'; dual_blades kept" % form)
	out["skill_milestones"] = _sanitise_skill_milestones(
		migrated.get("skill_milestones", {}), errors)

	var flags: Dictionary = {}
	var raw_flags: Variant = migrated.get("quest_flags", {})
	if typeof(raw_flags) == TYPE_DICTIONARY:
		var scanned_flags := 0
		for key: Variant in (raw_flags as Dictionary):
			scanned_flags += 1
			if scanned_flags > MAX_SCAN \
					or flags.size() >= MAX_QUEST_FLAGS - 3:
				break # reserve slots: completion mirror, shared
				# table, west-open rehydration mirrors below
			var value: Variant = (raw_flags as Dictionary)[key]
			if typeof(value) == TYPE_BOOL and _as_string(key) != "" \
					and String(key).length() <= MAX_ID_LENGTH:
				flags[String(key)] = value
	out["quest_flags"] = flags

	# Discovered sanctuaries (fast-travel set). Legacy v1 saves predate
	# the key: the respawn sanctuary was rested at, so seed it. An
	# explicit empty list (fresh game) stays empty. Invariant: a
	# non-empty list always contains the respawn sanctuary_id.
	if migrated.has("discovered_sanctuaries"):
		out["discovered_sanctuaries"] = _sanitise_id_list(
			migrated.get("discovered_sanctuaries", []), MAX_ID_LIST - 1)
	else:
		out["discovered_sanctuaries"] = [out["sanctuary_id"]]
	var discovered: Array = out["discovered_sanctuaries"]
	if not discovered.is_empty() and not discovered.has(out["sanctuary_id"]):
		discovered.append(out["sanctuary_id"])

	# Chapter increment pin: a save that finished ch1_close before the
	# increment was wired is Chapter 2, not Chapter 1 forever (canon
	# s31.3 play-window retirement keys off this). Idempotent, one-way.
	if int(out["chapter"]) == 1 and bool(flags.get(FLAG_CH1_CLOSE_DONE, false)):
		out["chapter"] = 2
	if int(out["chapter"]) == 2 and bool(flags.get(FLAG_CH2_CLOSE_DONE, false)):
		out["chapter"] = 3
	if int(out["chapter"]) == 3 and bool(flags.get(FLAG_CH3_CLOSE_DONE, false)):
		out["chapter"] = 4
	out["world_deltas"] = _sanitise_world_deltas(migrated.get("world_deltas", {}))

	var quests: Dictionary = (out["quests"] as Dictionary).duplicate(true)
	var raw_quests: Variant = migrated.get("quests", {})
	if typeof(raw_quests) == TYPE_DICTIONARY:
		# Second Bowl first so breadth capping can never evict it.
		var sb_raw: Variant = (raw_quests as Dictionary).get(
			QUEST_ID_SECOND_BOWL, null)
		if typeof(sb_raw) == TYPE_DICTIONARY:
			quests[QUEST_ID_SECOND_BOWL] = _validate_quest(sb_raw)
		var scanned_quests := 0
		for qid: Variant in (raw_quests as Dictionary):
			scanned_quests += 1
			if scanned_quests > MAX_SCAN or quests.size() >= MAX_QUESTS:
				break
			var q: Variant = (raw_quests as Dictionary)[qid]
			if typeof(q) != TYPE_DICTIONARY or _as_string(qid) == "" \
					or String(qid).length() > MAX_ID_LENGTH \
					or String(qid) == QUEST_ID_SECOND_BOWL:
				continue
			# Unknown/future quest: preserve plain data verbatim
			# (sanitised), never mangle it into Second Bowl shape.
			quests[String(qid)] = _sanitise_plain(q, 0)
	out["quests"] = quests

	# Reserve backfill slots (<=15 seen-from-flags, 8 journal,
	# 1 codex) so rehydration below can never push a list past
	# MAX_ID_LIST.
	# A save with no usable seen list at all (legacy/corrupt) is
	# distinct from a current save whose seen list simply lacks an
	# entry; the boss-intro backfill below keys off that.
	var seen_missing := typeof(migrated.get("seen_dialogue")) != TYPE_ARRAY
	out["seen_dialogue"] = _sanitise_id_list(
		migrated.get("seen_dialogue", []), MAX_ID_LIST - 24)
	out["journal_unlocked"] = _sanitise_id_list(
		migrated.get("journal_unlocked", []), MAX_ID_LIST - 8)
	out["codex_unlocked"] = _sanitise_id_list(
		migrated.get("codex_unlocked", []), MAX_ID_LIST - 1)
	# Completion flag is a mirror of quest state, never an independent truth.
	var sb: Dictionary = (out["quests"] as Dictionary).get(QUEST_ID_SECOND_BOWL, {})
	if String(sb.get("state", "")) == "complete":
		flags[COMPLETION_FLAG_SECOND_BOWL] = true
		if int(out["chapter"]) == 1:
			# Backfill pre-reward-guard ch1 completions exactly once.
			for jid: String in [JOURNAL_SECOND_BOWL_TITLE_COMPLETE, JOURNAL_SECOND_BOWL_COMPLETE]:
				if not (out["journal_unlocked"] as Array).has(jid):
					(out["journal_unlocked"] as Array).append(jid)
			if not (out["codex_unlocked"] as Array).has(CODEX_SECOND_BOWL):
				(out["codex_unlocked"] as Array).append(CODEX_SECOND_BOWL)
		# Ch.2+: locked codex/journal must NOT unlock late (s31.3); reward
		# guard was already forced true in _validate_quest.
		flags[FLAG_SHARED_TABLE_SET] = true # world mirror of completion
	else:
		flags.erase(COMPLETION_FLAG_SECOND_BOWL)
	# Rehydrate derived narrative state (Playbook 66 §14): facts with
	# one writer are re-derived on load, never trusted as copies.
	# First meal opens the West atomically; a legacy save with only
	# the meal flag must not strand Second Bowl shut forever.
	if bool(flags.get(FLAG_FIRST_MEAL_DONE, false)):
		flags[FLAG_REGION_WEST_OPEN] = true
	# Journal unlocks implied by quest progress, Ch.1 only (no late
	# unlocks after close). Covers saves written before a journal
	# hook existed or with the unlock list lost/truncated.
	if int(out["chapter"]) == 1:
		var journal: Array = out["journal_unlocked"]
		var qstate := String(sb.get("state", "not_offered"))
		var implied: Array[String] = []
		if qstate in ["active", "abandoned", "complete"]:
			implied.append(JOURNAL_SECOND_BOWL_TITLE_ACCEPT)
			implied.append(JOURNAL_SECOND_BOWL_ACCEPT)
		if bool(sb.get("delivered_millow", false)):
			implied.append(JOURNAL_SECOND_BOWL_MILLOW)
		if bool(sb.get("delivered_ford", false)):
			implied.append(JOURNAL_SECOND_BOWL_FORD)
		if bool(sb.get("cart_home", false)):
			implied.append(JOURNAL_SECOND_BOWL_CART)
		if qstate == "abandoned":
			implied.append(JOURNAL_SECOND_BOWL_ABANDON)
		for jid: String in implied:
			if not journal.has(jid):
				journal.append(jid)
	# Seen-dialogue history implied by story flags (skip gating must
	# not replay a beat whose flag already landed). ch1_boss_intro
	# sets no flag of its own, so any downstream boss/meal/close
	# flag implies it was already viewed; early sequences backfill
	# from their own seen-only flags (never inferred from progress:
	# a player may simply not have visited early).
	var seen: Array = out["seen_dialogue"]
	for pair: Array in [
			["flag_ch1_wake_done", "ch1_wake"],
			["flag_ch1_first_fight_done", "ch1_first_fight"],
			["flag_ch1_found_done", "ch1_found"],
			[FLAG_DAWNBRAND_RESONANCE_DONE, "ch1_sanctuary"],
			["flag_elyra_named", "ch1_naming"],
			["flag_remnant_boss_defeated", "ch1_boss_intro"],
			["flag_remnant_boss_outro_done", "ch1_boss_intro"],
			[FLAG_FIRST_MEAL_DONE, "ch1_boss_intro"],
			[FLAG_CH1_CLOSE_DONE, "ch1_boss_intro"],
			["flag_remnant_boss_outro_done", "ch1_boss_outro"],
			[FLAG_FIRST_MEAL_DONE, "ch1_briarford"],
			[FLAG_CH1_CLOSE_DONE, "ch1_close"],
			["flag_early_briarford_seen", "ch1_early_briarford_solo"],
			["flag_early_briarford_escort_seen",
				"ch1_early_briarford_escort"],
			["flag_early_millow_seen", "ch1_early_millow_solo"],
			["flag_early_millow_escort_seen",
				"ch1_early_millow_escort"],
			["flag_early_veywatch_seen", "ch1_early_veywatch_solo"],
			["flag_early_veywatch_escort_seen",
				"ch1_early_veywatch_escort"]]:
		if bool(flags.get(String(pair[0]), false)) \
				and not seen.has(String(pair[1])):
			seen.append(String(pair[1]))
	# Pre-defeat boss intro on a seen-missing save: no flag
	# distinguishes "intro viewed, boss not yet defeated" from
	# "intro not yet viewed", so a legacy/corrupt save with no
	# seen list at all and naming already landed is treated as
	# intro-viewed rather than re-firing it. Current saves always
	# carry a seen list, so a first viewing is never skipped.
	if seen_missing and bool(flags.get("flag_elyra_named", false)) \
			and not seen.has("ch1_boss_intro"):
		seen.append("ch1_boss_intro")
	out["quest_flags"] = flags
	out["death_log"] = _sanitise_death_log(migrated.get("death_log", []))
	out["playtime_sec"] = clampf(
		_as_float(migrated.get("playtime_sec", 0.0), 0.0),
		0.0, MAX_PLAYTIME_SEC)
	out["saved_at_unix"] = clampi(
		_as_int(migrated.get("saved_at_unix", 0), 0), 0, MAX_SAVED_AT_UNIX)
	return {"ok": true, "errors": errors, "state": out}


static func _validate_quest(q: Dictionary) -> Dictionary:
	var base: Dictionary = (default_state()["quests"] as Dictionary)[QUEST_ID_SECOND_BOWL]
	var out := base.duplicate()
	var qstate := _as_string(q.get("state", "not_offered"))
	out["state"] = qstate if qstate in QUEST_STATES else "not_offered"
	for key: String in ["delivered_millow", "delivered_ford", "cart_home", "reward_granted", "npc_trader_at_briarford", "npc_repairer_at_briarford"]:
		# Strict bool: bool("false") == true would fake a delivery.
		out[key] = q.get(key, false) if typeof(q.get(key, false)) == TYPE_BOOL else false
	var pot := _as_string(q.get("pot", "kitchen"))
	out["pot"] = pot if pot in POT_STATES else "kitchen"
	# Cross-field sanity: completion implies the cart came home, and the
	# once-only reward can never be granted a second time.
	if out["cart_home"]:
		# Backfill: cart home implies both NPCs arrived (old saves, no softlock).
		out["npc_trader_at_briarford"] = true
		out["npc_repairer_at_briarford"] = true
	if out["state"] == "complete":
		out["cart_home"] = true
		out["delivered_millow"] = true
		out["delivered_ford"] = true
		out["reward_granted"] = true
		out["pot"] = "returned"
	# objective_index is DERIVED coarse phase only (deliveries are either
	# order; delivered_* bools are authoritative). Stored value ignored.
	out["objective_index"] = derived_objective_index(out)
	return out


## Coarse phase: 0 pot, 1 deliveries pending (either/both), 3 cart, 4 sit.
static func derived_objective_index(quest: Dictionary) -> int:
	if String(quest.get("state", "")) == "complete" or bool(quest.get("cart_home", false)):
		return 4
	if bool(quest.get("delivered_millow", false)) and bool(quest.get("delivered_ford", false)):
		return 3
	if String(quest.get("pot", "kitchen")) == "carried" \
			or bool(quest.get("delivered_millow", false)) \
			or bool(quest.get("delivered_ford", false)):
		return 1
	return 0


## S2/S3 milestone tiers: known forms only, integral tiers clamped
## 0..SKILL_MILESTONE_MAX. A corrupt tier (string/bool/1.5/NaN)
## locks that form's S2/S3 rather than truncating into an unlock;
## unknown form keys are dropped, missing forms default locked.
static func _sanitise_skill_milestones(raw: Variant,
		errors: Array[String]) -> Dictionary:
	var out: Dictionary = {}
	for form_id: String in FORMS:
		out[form_id] = 0
	if typeof(raw) != TYPE_DICTIONARY:
		errors.append("skill_milestones not an object; all locked")
		return out
	for form_id: String in FORMS:
		if not (raw as Dictionary).has(form_id):
			continue
		var tier: Variant = (raw as Dictionary)[form_id]
		if _is_integral(tier):
			out[form_id] = clampi(int(tier), 0, SKILL_MILESTONE_MAX)
		else:
			errors.append(
				"skill_milestones.%s not an integer tier; locked"
				% form_id)
	return out


## Milestone tier (0..2) for a form in any (even unvalidated) state
## dict; unknown form / corrupt value reads locked (0).
static func skill_milestone(state: Dictionary, form_id: String) -> int:
	if form_id not in FORMS:
		return 0
	var raw: Variant = state.get("skill_milestones", {})
	if typeof(raw) != TYPE_DICTIONARY:
		return 0
	var tier: Variant = (raw as Dictionary).get(form_id, 0)
	return clampi(int(tier), 0, SKILL_MILESTONE_MAX) \
		if _is_integral(tier) else 0


## True when the crystal milestone for skill `slot` (1 = S2,
## 2 = S3) is recorded. Slot 0 (S1) is never a milestone — it
## derives from resonance/chapter — so this returns false for it;
## callers OR it with their S1 derivation, never replace it.
static func has_skill_milestone(state: Dictionary, form_id: String,
		slot: int) -> bool:
	if slot < 1 or slot > SKILL_MILESTONE_MAX:
		return false
	return skill_milestone(state, form_id) >= slot


## Death log: plain {cause, sanctuary_id} dicts only, newest kept.
static func _sanitise_death_log(raw: Variant) -> Array:
	var out: Array = []
	if typeof(raw) == TYPE_ARRAY:
		for item_v: Variant in raw:
			if typeof(item_v) != TYPE_DICTIONARY:
				continue
			var cause := _as_string((item_v as Dictionary).get("cause", ""))
			var sid := _as_string(
				(item_v as Dictionary).get("sanctuary_id", ""))
			if cause == "" or cause.length() > 64 \
					or sid.length() > MAX_ID_LENGTH:
				continue
			out.append({"cause": cause, "sanctuary_id": sid})
	while out.size() > MAX_DEATH_LOG:
		out.pop_front()
	return out


static func _sanitise_id_list(raw: Variant,
		limit: int = MAX_ID_LIST) -> Array:
	var out: Array = []
	if typeof(raw) == TYPE_ARRAY:
		var scanned := 0
		for item: Variant in raw:
			scanned += 1
			if scanned > MAX_SCAN or out.size() >= limit:
				break
			if typeof(item) == TYPE_STRING and String(item) != "" \
					and String(item).length() <= MAX_ID_LENGTH \
					and not out.has(item):
				out.append(item)
	return out


## True only for finite int/float (JSON numbers). Bools, strings,
## containers and NaN/INF are not numbers for save purposes.
static func _is_number(value: Variant) -> bool:
	return (typeof(value) == TYPE_INT or typeof(value) == TYPE_FLOAT) \
		and is_finite(float(value))


static func _as_float(value: Variant, fallback: float) -> float:
	return float(value) if _is_number(value) else fallback


## Integral finite number only: 2 and 2.0 pass, 1.9 does not
## (truncating a corrupt chapter/timestamp would fake valid data).
static func _is_integral(value: Variant) -> bool:
	return _is_number(value) and float(value) == floorf(float(value)) \
		and absf(float(value)) <= 9007199254740991.0


static func _as_int(value: Variant, fallback: int) -> int:
	return int(value) if _is_integral(value) else fallback


static func _as_string(value: Variant) -> String:
	return value if typeof(value) == TYPE_STRING else ""


## Plain-data copy: only bool/finite number/string/array/dict survive,
## depth-capped; anything else (objects, callables) becomes null.
static func _sanitise_plain(value: Variant, depth: int) -> Variant:
	if depth > MAX_PLAIN_DEPTH:
		return null
	match typeof(value):
		TYPE_BOOL:
			return value
		TYPE_STRING:
			return String(value).substr(0, MAX_PLAIN_STRING)
		TYPE_INT, TYPE_FLOAT:
			return value if _is_number(value) else null
		TYPE_ARRAY:
			var out: Array = []
			for item: Variant in value:
				if out.size() >= MAX_PLAIN_BREADTH:
					break
				out.append(_sanitise_plain(item, depth + 1))
			return out
		TYPE_DICTIONARY:
			var out: Dictionary = {}
			var scanned := 0
			for key: Variant in value:
				scanned += 1
				if scanned > MAX_SCAN or out.size() >= MAX_PLAIN_BREADTH:
					break
				if _as_string(key) != "" \
						and String(key).length() <= MAX_ID_LENGTH:
					out[String(key)] = _sanitise_plain(value[key], depth + 1)
			return out
	return null


static func _sanitise_world_deltas(raw: Variant) -> Dictionary:
	var out: Dictionary = {}
	if typeof(raw) != TYPE_DICTIONARY:
		return out
	var scanned := 0
	for key: Variant in raw:
		scanned += 1
		if scanned > MAX_SCAN or out.size() >= MAX_WORLD_DELTAS:
			break
		if _as_string(key) != "" and String(key).length() <= MAX_ID_LENGTH \
				and typeof(raw[key]) == TYPE_DICTIONARY:
			out[String(key)] = _sanitise_plain(raw[key], 0)
	return out


## Ordered one-step migrations, kept forever. v0 was a pre-release shape
## with flat "flags"; add v1->v2 here when SCHEMA_VERSION moves.
static func _migrate(src: Dictionary, from_version: int) -> Dictionary:
	var version := from_version
	var out := src
	while version < SCHEMA_VERSION:
		match version:
			0:
				if not out.has("quest_flags") and out.has("flags"):
					out["quest_flags"] = out["flags"]
				out.erase("flags")
				if not out.has("form"):
					out["form"] = "dual_blades"
			_:
				break
		version += 1
		out["schema_version"] = version
	return out


# --------------------------------------------------------------- save IO

## Schema version of a save file, or -1 when unreadable/not an
## object/no integral version. Read-only; never mutates the file.
static func _file_schema_version(path: String) -> int:
	if not FileAccess.file_exists(path):
		return -1
	var json := JSON.new()
	if json.parse(FileAccess.get_file_as_string(path)) != OK \
			or typeof(json.data) != TYPE_DICTIONARY:
		return -1
	var version: Variant = (json.data as Dictionary).get(
		"schema_version", null)
	return int(version) if _is_integral(version) else -1


## True when the file at `path` parses and validates as a save this
## build can load. Only such a primary may rotate into .bak.
static func _file_validates(path: String) -> bool:
	if not FileAccess.file_exists(path):
		return false
	var json := JSON.new()
	if json.parse(FileAccess.get_file_as_string(path)) != OK:
		return false
	return bool(validate(json.data)["ok"])


## Atomic (PB20 §6.3): write .tmp, read it back and verify, rotate
## the current primary to .bak ONLY if it validates (a corrupt
## primary must never overwrite the last good backup), then rename
## tmp over the primary in one step — the primary is never removed
## first, so readers see the whole old or whole new file. A
## newer-schema primary is refused byte-identical (PB20 §7: an
## older build must never clobber a future save). On any failure
## the previous primary/backup is left intact.
## Returns {ok, error, path}.
static func save_state(raw_state: Dictionary, path: String = SAVE_PATH) -> Dictionary:
	var checked := validate(raw_state)
	if not bool(checked["ok"]):
		return {"ok": false, "error": str(checked["errors"]), "path": path}
	if _file_schema_version(path) > SCHEMA_VERSION:
		return {"ok": false, "path": path,
			"error": "existing save schema is newer than this build; refused"}
	var to_write: Dictionary = checked["state"]
	to_write["saved_at_unix"] = int(Time.get_unix_time_from_system())
	to_write[CHECKSUM_KEY] = payload_checksum(to_write)
	var tmp_path := path + ".tmp"
	var bak_path := path + ".bak"
	var file := FileAccess.open(tmp_path, FileAccess.WRITE)
	if file == null:
		return {"ok": false, "error": "cannot open temp save: " + str(FileAccess.get_open_error()), "path": path}
	file.store_string(JSON.stringify(to_write, "\t"))
	file.flush()
	var write_err := file.get_error()
	file.close()
	if write_err != OK or not _file_validates(tmp_path):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(tmp_path))
		return {"ok": false, "error": "temp save write/verify failed: " + str(write_err), "path": path}
	if _file_validates(path):
		var copy_err := DirAccess.copy_absolute(
			ProjectSettings.globalize_path(path), ProjectSettings.globalize_path(bak_path))
		if copy_err != OK:
			DirAccess.remove_absolute(ProjectSettings.globalize_path(tmp_path))
			return {"ok": false, "error": "backup copy failed: " + str(copy_err), "path": path}
	var rename_err := DirAccess.rename_absolute(
		ProjectSettings.globalize_path(tmp_path), ProjectSettings.globalize_path(path))
	if rename_err != OK:
		# Primary was never removed, so the old save is still whole.
		DirAccess.remove_absolute(ProjectSettings.globalize_path(tmp_path))
		return {"ok": false, "error": "rename into place failed: " + str(rename_err), "path": path}
	return {"ok": true, "error": "", "path": path}


## Load primary, fall back to .bak, then to a fresh default. Corrupt,
## truncated or newer-schema files never half-apply.
## Returns {ok, source, recovered, errors, state}. ok=false only when
## even the default had to be used (no usable save existed).
static func load_state(path: String = SAVE_PATH) -> Dictionary:
	var errors: Array[String] = []
	for candidate: Array in [[path, "primary"], [path + ".bak", "backup"]]:
		var candidate_path: String = candidate[0]
		if not FileAccess.file_exists(candidate_path):
			errors.append(candidate[1] + ": no file")
			continue
		# Newer schema: refuse the slot outright (PB20 §7). Falling
		# back to an older .bak would let the next autosave clobber
		# the future save; the file stays byte-identical.
		if _file_schema_version(candidate_path) > SCHEMA_VERSION:
			errors.append(candidate[1] + ": save schema newer than this build; refused")
			return {"ok": false, "source": "default", "recovered": true,
				"errors": errors, "state": default_state()}
		var json := JSON.new() # JSON.new().parse stays quiet on corrupt saves
		if json.parse(FileAccess.get_file_as_string(candidate_path)) != OK:
			errors.append(candidate[1] + ": corrupt JSON")
			continue
		var checked := validate(json.data)
		if not bool(checked["ok"]):
			errors.append_array(checked["errors"])
			continue
		errors.append_array(checked["errors"])
		return {"ok": true, "source": candidate[1],
			"recovered": candidate[1] != "primary",
			"errors": errors, "state": checked["state"]}
	return {"ok": false, "source": "default", "recovered": true,
		"errors": errors, "state": default_state()}


# --------------------------------------------------------------- slots
## Slot paths are disjoint files: corrupting one slot (or its .bak)
## can never touch another slot. Slot 0 is the legacy single save.
static func slot_path(slot: int) -> String:
	if slot < 0 or slot >= MAX_SLOTS:
		return ""
	# Test isolation only: parallel Autowork lanes share one user://
	# dir, so slot tests in concurrent processes corrupting/clearing
	# the REAL slots fail each other's asserts (and could eat a
	# player's save). run_blazium.sh sets a per-run prefix for
	# autowork/autotest; unset (production) paths are unchanged.
	var prefix := OS.get_environment("ECLIPSIA_SAVE_SLOT_PREFIX")
	if prefix.is_valid_identifier():
		return "user://%s_slot%d.json" % [prefix, slot]
	return SAVE_PATH if slot == 0 else \
		"user://eclipsia_save_slot%d.json" % slot


static func save_slot(raw_state: Dictionary, slot: int) -> Dictionary:
	var path := slot_path(slot)
	if path == "":
		return {"ok": false, "error": "invalid_slot", "path": ""}
	var r := save_state(raw_state, path)
	r["slot"] = slot
	return r


static func load_slot(slot: int) -> Dictionary:
	var path := slot_path(slot)
	if path == "":
		return {"ok": false, "source": "default", "recovered": true,
			"errors": ["invalid_slot"], "state": default_state(),
			"slot": slot}
	var r := load_state(path)
	r["slot"] = slot
	return r


## S-10 autosave/manual separation (doc05: "Autosave: own slot,
## safe boundaries, throttled, never clobbering manual saves";
## doc06 Save row: "autosave never clobbers manual saves"). Each
## manual slot has a disjoint autosave file; autosave writes land
## ONLY there, manual/explicit save points write ONLY the slot
## file. Load picks the newer valid of the two (tie = autosave).
## Never-mid-combat gating lives in Main3D._persist (defer +
## flush on combat exit, 2026-12-29); throttle interval is a
## ruling owed, not implemented.
static func autosave_path(slot: int) -> String:
	if slot < 0 or slot >= MAX_SLOTS:
		return ""
	var prefix := OS.get_environment("ECLIPSIA_SAVE_SLOT_PREFIX")
	if prefix.is_valid_identifier():
		return "user://%s_slot%d_autosave.json" % [prefix, slot]
	return "user://eclipsia_save_slot%d_autosave.json" % slot


static func save_autosave(raw_state: Dictionary, slot: int) -> Dictionary:
	var path := autosave_path(slot)
	if path == "":
		return {"ok": false, "error": "invalid_slot", "path": ""}
	var r := save_state(raw_state, path)
	r["slot"] = slot
	r["save_kind"] = "autosave"
	return r


static func load_autosave(slot: int) -> Dictionary:
	var path := autosave_path(slot)
	if path == "":
		return {"ok": false, "source": "default", "recovered": true,
			"errors": ["invalid_slot"], "state": default_state(),
			"slot": slot, "save_kind": "autosave"}
	var r := load_state(path)
	r["slot"] = slot
	r["save_kind"] = "autosave"
	return r


## Remove a slot's autosave (+ .bak/.tmp). New-game claim and slot
## delete must clear it: a stale autosave from the previous
## profile in the slot must never resurrect over a fresh manual.
static func clear_autosave(slot: int) -> void:
	var path := autosave_path(slot)
	if path == "":
		return
	for suffix: String in ["", ".bak", ".tmp"]:
		if FileAccess.file_exists(path + suffix):
			DirAccess.remove_absolute(
				ProjectSettings.globalize_path(path + suffix))


## Manual + autosave merged load for Continue/Load. Newer valid
## wins (saved_at_unix; tie = autosave, because an autosave is by
## construction written after the manual it follows in a session
## and a same-second manual syncs the same live state anyway —
## new-game claim clears the autosave, so no stale profile can
## tie-win); a corrupt manual
## with a valid autosave recovers from the autosave and says so
## (recovered=true, save_kind="autosave"); both invalid returns
## the manual result so refusal handling is unchanged.
static func load_slot_with_autosave(slot: int) -> Dictionary:
	var manual := load_slot(slot)
	manual["save_kind"] = "manual"
	var auto := load_autosave(slot)
	if not bool(auto.get("ok", false)):
		return manual
	if not bool(manual.get("ok", false)):
		auto["recovered"] = true
		return auto
	var manual_at := int((manual["state"] as Dictionary).get(
		"saved_at_unix", 0))
	var auto_at := int((auto["state"] as Dictionary).get(
		"saved_at_unix", 0))
	return auto if auto_at >= manual_at else manual


## Pure slot classification for load screens. A slot whose files
## exist but none validate is "corrupt" — never "empty": presenting
## it as empty lets New Game silently overwrite recoverable data.
static func slot_status(ok: bool, source: String,
		primary_exists: bool, backup_exists: bool) -> String:
	if ok:
		return "recovered" if source == "backup" else "occupied"
	return "corrupt" if primary_exists or backup_exists else "empty"


## Read-only slot summary for a load screen; never mutates live state.
## status: empty|occupied|recovered|corrupt; errors carries why a
## corrupt/recovered slot did not load cleanly (surface, don't hide).
static func slot_summary(slot: int) -> Dictionary:
	# S-10: summary reflects what Continue would load (newer of
	# manual/autosave). A slot with only a valid autosave is
	# "recovered", never "empty" — empty would invite a silent
	# New Game overwrite of real progress.
	var r := load_slot_with_autosave(slot)
	var s: Dictionary = r["state"]
	var path := slot_path(slot)
	var status := "invalid" if path == "" else slot_status(
		bool(r["ok"]), String(r["source"]),
		FileAccess.file_exists(path),
		FileAccess.file_exists(path + ".bak"))
	if status == "empty" and bool(r.get("ok", false)):
		status = "recovered" # autosave-only slot
	if status == "occupied" and bool(r.get("recovered", false)):
		status = "recovered" # manual damaged, autosave carries it
	return {"slot": slot, "ok": bool(r["ok"]),
		# An out-of-range slot is "invalid", never "empty": empty
		# invites a New Game write to a slot that does not exist.
		"status": status,
		"errors": (r["errors"] as Array).duplicate(),
		"source": String(r["source"]),
		"save_kind": String(r.get("save_kind", "manual")),
		"chapter": int(s.get("chapter", 1)),
		"skill_milestones": (s.get("skill_milestones", {})
			as Dictionary).duplicate(),
		"sanctuary_id": String(s.get("sanctuary_id", "")),
		"playtime_sec": float(s.get("playtime_sec", 0.0)),
		"saved_at_unix": int(s.get("saved_at_unix", 0))}


## Death respawn (92/95): wake at the last sanctuary, full HP, cause
## logged; story flags, quest state and carried quest items persist
## untouched. Repeated same-cause deaths (>=3) raise hint=true for
## the integrator's hint/rest suggestion; difficulty never changes
## silently. Non-combat failure recovers in place (quest fail_*),
## never through here. Mutates and returns the respawn contract.
## known_sanctuary_ids (optional, main passes its teleportable set):
## an anchor outside it (stale/corpus id, e.g. sanctuary_banner_road)
## cannot be woken at — the caller would heal in place where Elyra
## died. Fall back to the first known id, re-anchor the state, drop
## unknown ids from the discovered set, and report the fallback.
## validate() still preserves unknown ids verbatim (Q-14 corpus pin);
## only the respawn act resolves them. Empty list = legacy behaviour.
static func respawn_at_sanctuary(state: Dictionary,
		cause: String = "unknown",
		known_sanctuary_ids: Array = []) -> Dictionary:
	var checked := validate(state)
	if not bool(checked["ok"]):
		# Unvalidatable state (e.g. newer schema): leave the caller's
		# dict untouched. Wiping it to a fresh default here would
		# destroy story progress while claiming it was preserved,
		# and the integrator's persist would then save the wipe.
		return {"ok": false, "reason": "state_not_validatable",
			"errors": checked["errors"],
			"sanctuary_id": _as_string(state.get("sanctuary_id", "")),
			# Full HP for the in-session wake; nothing is persisted
			# from a state this build cannot validate.
			"sanctuary_pos": [],
			"hp": clampf(_as_float(state.get("max_hp", 100.0), 100.0),
				1.0, 100000.0),
			"cause": cause,
			"death_count_same_cause": 0, "hint": false,
			"story_preserved": true}
	var s: Dictionary = checked["state"]
	s["hp"] = s["max_hp"]
	var sid := String(s.get("sanctuary_id", "western_awakening"))
	var sanctuary_fallback := false
	var original_sid := sid
	var discovered: Array = s.get("discovered_sanctuaries", [])
	if not known_sanctuary_ids.is_empty():
		var known: Array[String] = []
		for id_v: Variant in known_sanctuary_ids:
			if _as_string(id_v) != "":
				known.append(String(id_v))
		if not known.is_empty():
			if sid not in known:
				sid = known[0]
				sanctuary_fallback = true
				s["sanctuary_id"] = sid
				# The stored pos belonged to the unknown anchor;
				# keeping it would wake Elyra at the old place
				# under the fallback's name. Clear it: [] tells
				# the caller to use the fallback sanctuary's own
				# respawn point (integrator SANCTUARY_POS/node).
				s["sanctuary_pos"] = []
			discovered = discovered.filter(
					func(id_v: Variant) -> bool:
						return String(id_v) in known)
	if not discovered.has(sid):
		discovered.append(sid) # respawn anchor is a discovered node
	s["discovered_sanctuaries"] = discovered
	var clean_cause := cause.strip_edges().substr(0, 64)
	if clean_cause == "":
		clean_cause = "unknown"
	var log: Array = s.get("death_log", [])
	log.append({"cause": clean_cause, "sanctuary_id": sid})
	while log.size() > MAX_DEATH_LOG:
		log.pop_front()
	s["death_log"] = log
	var same := 0
	for entry_v: Variant in log:
		if String((entry_v as Dictionary).get("cause", "")) == clean_cause:
			same += 1
	# Write back into the caller's dict (integrator holds the ref).
	state.clear()
	for key: Variant in s:
		state[key] = s[key]
	return {"ok": true, "sanctuary_id": sid,
		"sanctuary_fallback": sanctuary_fallback,
		"original_sanctuary_id": original_sid,
		"sanctuary_pos": (s.get("sanctuary_pos", []) as Array).duplicate(),
		"hp": float(s["hp"]), "cause": clean_cause,
		"death_count_same_cause": same, "hint": same >= 3,
		"story_preserved": true}


# ---------------------------------------------------------- instance API

func load_now(path: String = SAVE_PATH) -> Dictionary:
	var result := load_state(path)
	state = result["state"]
	last_load_source = String(result["source"])
	loaded.emit(last_load_source, bool(result["recovered"]))
	return result


func save_now(path: String = SAVE_PATH) -> Dictionary:
	var result := save_state(state, path)
	if bool(result["ok"]):
		# Canonicalise live state to what was written: derived
		# mirrors/rehydrated unlocks/objective_index are visible
		# immediately, not only after a reload.
		var checked := validate(state)
		if bool(checked["ok"]):
			state = checked["state"]
		saved.emit(path)
	return result


func get_flag(flag: String, fallback: bool = false) -> bool:
	return bool((state.get("quest_flags", {}) as Dictionary).get(flag, fallback))


func set_flag(flag: String, value: bool = true) -> void:
	if flag == "" or flag.length() > MAX_ID_LENGTH:
		return
	var flags: Dictionary = state.get("quest_flags", {})
	if not flags.has(flag) and flags.size() >= MAX_QUEST_FLAGS:
		return
	flags[flag] = value
	# First meal opens the West atomically (§36): the pair lands in
	# the same call, never diverged in live state until a reload.
	# One-way: clearing the meal flag never re-closes the West.
	# The mirror bypasses the cap (validate reserves slots for it).
	if flag == FLAG_FIRST_MEAL_DONE and value:
		flags[FLAG_REGION_WEST_OPEN] = true
	state["quest_flags"] = flags


## Advance exactly one chapter (ch1_close -> 2). One-way and
## idempotent per call site: returns the new chapter, or the current
## chapter unchanged when already past `from_chapter` (replayed close
## beats / legacy saves can never skip or rewind chapters).
func advance_chapter(from_chapter: int) -> int:
	var current := int(state.get("chapter", 1))
	if current == from_chapter:
		state["chapter"] = current + 1
		return current + 1
	return current


## Discovered sanctuaries = fast-travel destinations. Returns true
## only when newly discovered (once-only guard for callers).
func discover_sanctuary(sanctuary_id: String) -> bool:
	if sanctuary_id == "" or sanctuary_id.length() > MAX_ID_LENGTH:
		return false
	var ids: Array = state.get("discovered_sanctuaries", [])
	if ids.has(sanctuary_id) or ids.size() >= MAX_ID_LIST:
		return false
	ids.append(sanctuary_id)
	state["discovered_sanctuaries"] = ids
	return true


func is_sanctuary_discovered(sanctuary_id: String) -> bool:
	return (state.get("discovered_sanctuaries", []) as Array).has(sanctuary_id)


func discovered_sanctuaries() -> Array:
	return (state.get("discovered_sanctuaries", []) as Array).duplicate()


## Set respawn sanctuary (+ optional respawn position) and discover
## it, keeping the validate() invariant in live state too.
## Re-anchoring to a DIFFERENT sanctuary without a valid pos clears
## sanctuary_pos: the old coordinates belong to the old anchor and
## must never be paired with the new id ([] = use that sanctuary's
## own respawn point). Same-id rest without pos keeps the pos.
func set_respawn_sanctuary(sanctuary_id: String, pos: Variant = null) -> void:
	if sanctuary_id == "":
		return
	if sanctuary_id.length() > MAX_ID_LENGTH:
		return
	var reanchored := String(state.get("sanctuary_id", "")) != sanctuary_id
	state["sanctuary_id"] = sanctuary_id
	if typeof(pos) == TYPE_VECTOR2 and is_finite((pos as Vector2).x) \
			and is_finite((pos as Vector2).y) \
			and absf((pos as Vector2).x) <= MAX_SANCTUARY_POS \
			and absf((pos as Vector2).y) <= MAX_SANCTUARY_POS:
		state["sanctuary_pos"] = [(pos as Vector2).x, (pos as Vector2).y]
	elif reanchored:
		state["sanctuary_pos"] = []
	discover_sanctuary(sanctuary_id)


## S2/S3 crystal milestone tier for a form (0 locked, 1 = S2,
## 2 = S3). One-way: recording a milestone never re-locks a higher
## tier already earned. Returns true only when the tier rose, so
## the milestone beat can fire its unlock presentation once.
## Static over a state dict (quest/dialogue beats hold state, not a
## SaveGame instance). The whole field is rewritten sanitised:
## corrupt tiers on other forms lock to 0 instead of being carried
## forward verbatim, unknown form keys drop (validate() parity).
## Tier ordering (S3 only after S2) is the beat layer's rule
## (SecondBowlQuest.grant_milestone_beat), not enforced here.
static func grant_skill_milestone(state: Dictionary, form_id: String,
		tier: int) -> bool:
	if form_id not in FORMS:
		return false
	var current := skill_milestone(state, form_id)
	var next := clampi(maxi(current, tier), 0, SKILL_MILESTONE_MAX)
	var milestones: Dictionary = {}
	for known_form: String in FORMS:
		milestones[known_form] = skill_milestone(state, known_form)
	milestones[form_id] = next
	state["skill_milestones"] = milestones
	return next > current


func record_skill_milestone(form_id: String, tier: int) -> bool:
	return grant_skill_milestone(state, form_id, tier)


func get_skill_milestone(form_id: String) -> int:
	return skill_milestone(state, form_id)


## Streaming world-state deltas, keyed by stable ID. Bounded.
func set_world_delta(stable_id: String, delta: Dictionary) -> bool:
	if stable_id == "" or stable_id.length() > MAX_ID_LENGTH:
		return false
	var deltas: Dictionary = state.get("world_deltas", {})
	if not deltas.has(stable_id) and deltas.size() >= MAX_WORLD_DELTAS:
		return false
	deltas[stable_id] = _sanitise_plain(delta, 0)
	state["world_deltas"] = deltas
	return true


func get_world_delta(stable_id: String) -> Dictionary:
	var delta: Variant = (state.get("world_deltas", {}) as Dictionary).get(stable_id, {})
	return (delta as Dictionary).duplicate(true) if typeof(delta) == TYPE_DICTIONARY else {}


func quest_state(quest_id: String = QUEST_ID_SECOND_BOWL) -> Dictionary:
	return (state.get("quests", {}) as Dictionary).get(quest_id, {})


func set_quest_state(quest: Dictionary, quest_id: String = QUEST_ID_SECOND_BOWL) -> void:
	if quest_id == "" or quest_id.length() > MAX_ID_LENGTH:
		return
	var quests: Dictionary = state.get("quests", {})
	if not quests.has(quest_id) and quests.size() >= MAX_QUESTS:
		return
	# Only Second Bowl has a bespoke shape; future (Ch.2+) quests keep
	# their plain data verbatim, matching validate()'s unknown-quest
	# path instead of being mangled into Second Bowl fields.
	quests[quest_id] = _validate_quest(quest) \
			if quest_id == QUEST_ID_SECOND_BOWL \
			else _sanitise_plain(quest, 0)
	state["quests"] = quests


## Returns true only when newly unlocked (once-only guard for callers).
func unlock_journal(entry_id: String) -> bool:
	return _unlock_id("journal_unlocked", entry_id)


func unlock_codex(codex_id: String) -> bool:
	return _unlock_id("codex_unlocked", codex_id)


func has_journal(entry_id: String) -> bool:
	return (state.get("journal_unlocked", []) as Array).has(entry_id)


func has_codex(codex_id: String) -> bool:
	return (state.get("codex_unlocked", []) as Array).has(codex_id)


func _unlock_id(key: String, entry_id: String) -> bool:
	if entry_id == "" or entry_id.length() > MAX_ID_LENGTH:
		return false
	var ids: Array = state.get(key, [])
	if ids.has(entry_id) or ids.size() >= MAX_ID_LIST:
		return false
	ids.append(entry_id)
	state[key] = ids
	return true


# -------------------------------------------------------------- self-test

## Round-trip + corrupt-primary backup fallback + both-corrupt default +
## newer-schema refusal + v0 migration + sanitisation. Uses its own
## user:// files and cleans them up. Returns {ok, failures, checks}.
static func self_test() -> Dictionary:
	var failures: Array[String] = []
	var checks := 0
	var path := "user://eclipsia_save_selftest.json"
	_cleanup(path)

	var original := default_state()
	original["sanctuary_id"] = "briarford"
	original["hp"] = 42.0
	original["quest_flags"] = {"flag_first_meal_done": true}
	(original["quests"] as Dictionary)[QUEST_ID_SECOND_BOWL] = {
		"state": "active", "objective_index": 2, "delivered_millow": true,
		"delivered_ford": false, "cart_home": false, "pot": "carried"}
	checks += 1
	if not bool(save_state(original, path)["ok"]):
		failures.append("initial save failed")
	# Second save so .bak holds the first good state.
	var second := original.duplicate(true)
	second["hp"] = 77.0
	checks += 1
	if not bool(save_state(second, path)["ok"]):
		failures.append("second save failed")
	var loaded := load_state(path)
	checks += 1
	if String(loaded["source"]) != "primary" or float((loaded["state"] as Dictionary)["hp"]) != 77.0:
		failures.append("round-trip mismatch: " + str(loaded["source"]))
	checks += 1
	var flags: Dictionary = (loaded["state"] as Dictionary)["quest_flags"]
	var quest: Dictionary = ((loaded["state"] as Dictionary)["quests"] as Dictionary)[QUEST_ID_SECOND_BOWL]
	if not bool(flags.get("flag_first_meal_done", false)) or String(quest["pot"]) != "carried":
		failures.append("flags/quest state did not round-trip")

	_write_raw(path, "{ truncated corrupt")
	loaded = load_state(path)
	checks += 1
	if String(loaded["source"]) != "backup" or not bool(loaded["recovered"]) \
			or float((loaded["state"] as Dictionary)["hp"]) != 42.0:
		failures.append("corrupt primary did not fall back to backup")

	_write_raw(path + ".bak", "not json at all")
	loaded = load_state(path)
	checks += 1
	if String(loaded["source"]) != "default" or bool(loaded["ok"]):
		failures.append("both corrupt did not yield fresh default")

	_cleanup(path)
	var future := default_state()
	future["schema_version"] = SCHEMA_VERSION + 1
	_write_raw(path, JSON.stringify(future))
	loaded = load_state(path)
	checks += 1
	if String(loaded["source"]) != "default":
		failures.append("newer-schema save was not refused")

	_write_raw(path, JSON.stringify({"schema_version": 0, "hp": 5.0,
		"flags": {"flag_region_west_open": true}}))
	loaded = load_state(path)
	checks += 1
	var migrated_flags: Dictionary = (loaded["state"] as Dictionary)["quest_flags"]
	if not bool(migrated_flags.get("flag_region_west_open", false)) \
			or String((loaded["state"] as Dictionary)["form"]) != "dual_blades":
		failures.append("v0 migration failed")

	var dirty := validate({"schema_version": SCHEMA_VERSION, "hp": 99999.0,
		"max_hp": 100.0, "form": "laser", "sanctuary_id": "",
		"quest_flags": {"good": true, "bad": "yes"}})
	checks += 1
	var clean: Dictionary = dirty["state"]
	if float(clean["hp"]) != 100.0 or String(clean["form"]) != "dual_blades" \
			or (clean["quest_flags"] as Dictionary).has("bad"):
		failures.append("sanitisation failed")

	# Ch1 flag trio + discovered sanctuaries + world deltas round-trip.
	var prog := default_state()
	prog["quest_flags"] = {FLAG_FIRST_MEAL_DONE: true,
		FLAG_REGION_WEST_OPEN: true, FLAG_DAWNBRAND_RESONANCE_DONE: true}
	prog["sanctuary_id"] = "briarford"
	prog["discovered_sanctuaries"] = ["western_shrine", "briarford"]
	prog["world_deltas"] = {"cell_1_0": {"cleansed": true}}
	save_state(prog, path)
	loaded = load_state(path)
	checks += 1
	var pflags: Dictionary = (loaded["state"] as Dictionary)["quest_flags"]
	if not (bool(pflags.get(FLAG_FIRST_MEAL_DONE, false))
			and bool(pflags.get(FLAG_REGION_WEST_OPEN, false))
			and bool(pflags.get(FLAG_DAWNBRAND_RESONANCE_DONE, false))
			and ((loaded["state"] as Dictionary)["discovered_sanctuaries"] as Array).size() == 2
			and bool((((loaded["state"] as Dictionary)["world_deltas"] as Dictionary)
				.get("cell_1_0", {}) as Dictionary).get("cleansed", false))):
		failures.append("flag trio / discovered / world delta round-trip failed")

	# Hostile types must sanitise, never crash the loader.
	var hostile := validate({"schema_version": 1, "hp": {"x": 1},
		"max_hp": "lots", "chapter": [3], "sanctuary_id": 42,
		"sanctuary_pos": ["a", null], "form": ["sword"],
		"quests": {QUEST_ID_SECOND_BOWL: {"state": "active",
			"delivered_millow": "false", "pot": 7}}})
	checks += 1
	var hstate: Dictionary = hostile["state"]
	var hquest: Dictionary = (hstate["quests"] as Dictionary)[QUEST_ID_SECOND_BOWL]
	if not bool(hostile["ok"]) or float(hstate["hp"]) != 100.0 \
			or bool(hquest["delivered_millow"]) or String(hquest["pot"]) != "kitchen":
		failures.append("hostile-type sanitisation failed")

	_cleanup(path)
	return {"ok": failures.is_empty(), "failures": failures, "checks": checks}


static func _write_raw(path: String, content: String) -> void:
	var file := FileAccess.open(path, FileAccess.WRITE)
	file.store_string(content)
	file.close()


static func _cleanup(path: String) -> void:
	for suffix: String in ["", ".bak", ".tmp"]:
		if FileAccess.file_exists(path + suffix):
			DirAccess.remove_absolute(ProjectSettings.globalize_path(path + suffix))
