class_name JournalCodex
extends RefCounted
## Journal/codex UI hooks (Ch.1 non-art): pure entry builder over a
## SaveGame state + DialogueBox.side_quest_data(). No nodes, no art.
##
## Canon s31.3: unlocked journal/codex stays readable past Chapter 1
## close as historical text; locked entries never expose their text
## (locked = id + locked flag only) and never unlock late here — this
## builder is read-only and grants nothing.


## Returns {journal: [{id, text, unlocked}], codex: [...],
## main_quest: {place, person, reason}, chapter: int}.
## Journal order follows authored data order; unknown unlocked ids
## (future chapters) are preserved after known entries, text empty
## until their data ships, so an unlock is never silently dropped.
static func entries(state: Dictionary, side_data: Dictionary) -> Dictionary:
	var journal_unlocked: Array = state.get("journal_unlocked", [])
	var codex_unlocked: Array = state.get("codex_unlocked", [])
	var journal: Array[Dictionary] = []
	var seen_journal := {}
	for item_v: Variant in side_data.get("journal", []):
		if typeof(item_v) != TYPE_DICTIONARY:
			continue
		var item: Dictionary = item_v
		var id := String(item.get("id", ""))
		if id == "" or seen_journal.has(id):
			continue
		seen_journal[id] = true
		var unlocked := journal_unlocked.has(id)
		journal.append({"id": id, "unlocked": unlocked,
			"text": String(item.get("text", "")) if unlocked else ""})
	for id_v: Variant in journal_unlocked:
		var id := String(id_v)
		if id != "" and not seen_journal.has(id):
			seen_journal[id] = true
			journal.append({"id": id, "unlocked": true, "text": ""})

	# Codex text lives in the reward bundle (title + body rows); the
	# unlock id is the pinned SaveGame constant, never the row id.
	var codex_title := ""
	var codex_body := ""
	for item_v: Variant in side_data.get("reward", []):
		if typeof(item_v) != TYPE_DICTIONARY:
			continue
		var item: Dictionary = item_v
		var kind := String(item.get("kind", "")).to_lower()
		if kind.begins_with("codex") and kind.contains("title"):
			codex_title = String(item.get("text", ""))
		elif kind == "codex body":
			codex_body = String(item.get("text", ""))
	var codex: Array[Dictionary] = []
	var seen_codex := {}
	if codex_title != "" or codex_body != "":
		var unlocked := codex_unlocked.has(SaveGame.CODEX_SECOND_BOWL)
		seen_codex[SaveGame.CODEX_SECOND_BOWL] = true
		codex.append({"id": SaveGame.CODEX_SECOND_BOWL,
			"unlocked": unlocked,
			"title": codex_title if unlocked else "",
			"text": codex_body if unlocked else ""})
	for id_v: Variant in codex_unlocked:
		var id := String(id_v)
		if id != "" and not seen_codex.has(id):
			seen_codex[id] = true
			codex.append({"id": id, "unlocked": true, "title": "", "text": ""})

	return {"journal": journal, "codex": codex,
		"main_quest": main_quest(state),
		"chapter": int(state.get("chapter", 1))}


## Main-quest journal line: place + person + story reason (roadmap
## guidance rule), derived from flags only — never a pin-chase and
## never ahead of what Elyra has witnessed.
static func main_quest(state: Dictionary) -> Dictionary:
	var flags: Dictionary = state.get("quest_flags", {})
	if bool(flags.get("flag_ch1_close_done", false)):
		return {"place": "Briarford / the open West", "person": "—",
			"reason": "Chapter 1 is closed; the west is open to explore."}
	if bool(flags.get("flag_first_meal_done", false)):
		return {"place": "Alba's house, Briarford", "person": "Sister Alba",
			"reason": "Rest where you were fed; the road waits after."}
	if bool(flags.get("flag_remnant_boss_defeated", false)):
		return {"place": "Alba's kitchen, Briarford", "person": "Sister Alba",
			"reason": "The remnant is cleansed; Briarford's door is open."}
	if bool(flags.get("flag_elyra_named", false)):
		return {"place": "Remnant arena, east road", "person": "the corrupted remnant",
			"reason": "Cleanse what corruption left on the battlefield."}
	if bool(flags.get("flag_ch1_found_done", false)):
		return {"place": "Western shrine sanctuary", "person": "Nia and Maren",
			"reason": "Rest at the shrine; something there knows your shards."}
	return {"place": "Banner road, east", "person": "whoever is out there",
		"reason": "Follow the shrine light and the road east."}


## Plain-text rendering for the HUD panel (text only, no art).
static func render_text(data: Dictionary) -> String:
	var mq: Dictionary = data.get("main_quest", {})
	var lines: Array[String] = [
		"— Main quest (Chapter %d) —" % int(data.get("chapter", 1)),
		"%s · %s" % [String(mq.get("place", "")), String(mq.get("person", ""))],
		String(mq.get("reason", "")), "", "— Journal —"]
	var any_journal := false
	for entry: Dictionary in data.get("journal", []):
		if bool(entry.get("unlocked", false)) \
				and String(entry.get("text", "")) != "":
			lines.append("• " + String(entry["text"]))
			any_journal = true
	if not any_journal:
		lines.append("(nothing written yet)")
	lines.append("")
	lines.append("— Codex —")
	var any_codex := false
	for entry: Dictionary in data.get("codex", []):
		if bool(entry.get("unlocked", false)):
			var title := String(entry.get("title", ""))
			var body := String(entry.get("text", ""))
			if title != "" or body != "":
				lines.append("• " + (title + " — " if title != "" else "") + body)
				any_codex = true
	if not any_codex:
		lines.append("(no codex entries yet)")
	return "\n".join(lines)
