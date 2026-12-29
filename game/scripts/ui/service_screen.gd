class_name ServiceScreen
extends CanvasLayer
## Player-facing vendor / cooking / crafting screens (integrator).
## One screen, three modes, driven entirely by SysBalance data and
## the systems lane objects (SysInventory/SysCooking/SysCrafting):
## this screen owns no economy rules — every button calls the system
## and shows its honest {ok, reason} verdict. Services (rest/meal/
## heal/repair) are emitted for main to pay + apply, since healing
## and respawn state belong to main/recovery. Opening pauses the
## tree (restores prior state); Back/Close returns to gameplay.
## Rows are >=56px touch targets, disabled rows say why in text
## (never colour alone). Off-tree safe: _build() is idempotent and
## perform_*() APIs are what buttons call, so tests drive them.

signal closed
signal changed(mode: String) ## a transaction succeeded; persist me
signal service_requested(vendor_id: String, service: String)

const BUTTON_H := 56.0 ## design units; button_height() floors at 48dp
const TITLES := {"vendor": "Trade", "cooking": "Cook at the hearth",
	"crafting": "Workbench", "sanctuary": "Sanctuary"}
const REASONS := {
	"insufficient_coin": "not enough coin", "out_of_stock": "sold out",
	"stack_full": "pack full", "not_stocked": "not stocked here",
	"not_for_sale": "not for sale", "unsellable": "cannot be sold",
	"not_owned": "none in pack", "not_learned": "not learned yet",
	"missing_ingredients": "missing ingredients",
	"missing_ingredients_or_room": "missing ingredients or pack full",
	"not_at_hearth": "needs a hearth", "in_combat": "not in combat",
	"chapter_locked": "not yet", "unknown_recipe": "unknown recipe",
	"no_service": "not offered here",
	"not_a_sanctuary": "only at a sanctuary",
	"not_discovered": "sanctuary not yet discovered",
	"unknown_service": "not offered here",
}

var mode := ""
## Test/capture seam: >0 simulates a phone density (units per
## dp) headlessly, where DisplayServer reports no real dpi.
## 0 = live density. Set before opening a mode.
var per_dp_override := 0.0
var vendor_id := ""
var chapter := 1
var last_result: Dictionary = {}
var status_text := ""

var _inv: SysInventory
var _cooking: SysCooking
var _crafting: SysCrafting
var _ctx: Dictionary = {}
var _open := false
var _was_paused := false
var _root: Control
var _panel: PanelContainer
var _title: Label
var _status: Label
var _body: VBoxContainer
var _close_button: Button


static func pretty(id: String) -> String:
	return id.replace("_", " ").capitalize()


static func reason_text(reason: String) -> String:
	return String(REASONS.get(reason, reason.replace("_", " ")))


func _ready() -> void:
	_build()
	if is_inside_tree() and not get_viewport().size_changed.is_connected(_layout):
		get_viewport().size_changed.connect(_layout)
	_layout()


func _build() -> void:
	if _root != null:
		return
	layer = 36
	process_mode = Node.PROCESS_MODE_ALWAYS
	_root = Control.new()
	_root.set_anchors_preset(Control.PRESET_FULL_RECT)
	_root.visible = false
	add_child(_root)
	var dim := ColorRect.new()
	dim.color = Color(UiKit.SCRIM, 0.72)
	dim.set_anchors_preset(Control.PRESET_FULL_RECT)
	_root.add_child(dim)
	_panel = PanelContainer.new()
	_panel.add_theme_stylebox_override("panel",
			UiKit.panel_style(&"settings", 24.0))
	_root.add_child(_panel)
	var outer := VBoxContainer.new()
	outer.add_theme_constant_override("separation", 10)
	_panel.add_child(outer)
	var head := HBoxContainer.new()
	head.add_theme_constant_override("separation", 8)
	outer.add_child(head)
	_title = Label.new()
	_title.add_theme_font_size_override("font_size", 24)
	_title.add_theme_color_override("font_color", UiKit.GOLD)
	_title.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	head.add_child(_title)
	var close_button := Button.new()
	_close_button = close_button
	close_button.text = "Close"
	close_button.custom_minimum_size = Vector2(
		maxf(120.0, 72.0 * _per_dp()), button_height())
	close_button.add_theme_font_size_override("font_size",
		SafeAreaLayout.font_size(19, 1.0, _per_dp()))
	UiKit.style_button(close_button)
	close_button.pressed.connect(close)
	head.add_child(close_button)
	_status = Label.new()
	_status.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_status.add_theme_font_size_override("font_size", 17)
	_status.add_theme_color_override("font_color", UiKit.PAPER_TEXT)
	outer.add_child(_status)
	var scroll := ScrollContainer.new()
	scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	outer.add_child(scroll)
	_body = VBoxContainer.new()
	_body.add_theme_constant_override("separation", 8)
	_body.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	scroll.add_child(_body)


func _per_dp() -> float:
	return per_dp_override if per_dp_override > 0.0 \
		else SafeAreaLayout.current_per_dp(self)


## Row height: 56 design units is only ~34dp on a POCO-class
## screen, so floor at 48dp (PB16/29).
func button_height() -> float:
	return SafeAreaLayout.target_units(BUTTON_H, _per_dp())


func _layout() -> void:
	if _panel == null:
		return
	var safe := SafeAreaLayout.current_safe_rect(self)
	var rect := SafeAreaLayout.panel_rect(safe, Vector2(860.0, 700.0),
		SafeAreaLayout.target_units(16.0, _per_dp(), 12.0))
	_panel.position = rect.position
	_panel.size = rect.size
	if _body != null:
		_body.add_theme_constant_override("separation",
			int(ceil(SafeAreaLayout.gap_units(_per_dp()))))
	if _close_button != null:
		_close_button.custom_minimum_size = Vector2(
			maxf(120.0, 72.0 * _per_dp()), button_height())
		_close_button.add_theme_font_size_override("font_size",
			SafeAreaLayout.font_size(19, 1.0, _per_dp()))
	# Cycle16 dp audit: status was a fixed 17 units (~10.3dp on
	# POCO, under the 12dp text floor); floor both header fonts.
	if _title != null:
		_title.add_theme_font_size_override("font_size",
			SafeAreaLayout.font_size(24, 1.0, _per_dp(), 18.0))
	if _status != null:
		_status.add_theme_font_size_override("font_size",
			SafeAreaLayout.font_size(17, 1.0, _per_dp()))


# ------------------------------------------------------------------ API
func is_open() -> bool:
	return _open


func open_vendor(p_vendor_id: String, inv: SysInventory) -> bool:
	if not SysBalance.VENDORS.has(p_vendor_id) or inv == null:
		return false
	vendor_id = p_vendor_id
	_inv = inv
	return _open_mode("vendor")


func open_cooking(cooking: SysCooking, inv: SysInventory,
		ctx: Dictionary) -> bool:
	if cooking == null or inv == null:
		return false
	_cooking = cooking
	_inv = inv
	_ctx = ctx.duplicate()
	return _open_mode("cooking")


func open_crafting(crafting: SysCrafting, inv: SysInventory,
		p_chapter: int) -> bool:
	if crafting == null or inv == null:
		return false
	_crafting = crafting
	_inv = inv
	chapter = maxi(p_chapter, 1)
	return _open_mode("crafting")


## S-12 sanctuary UI (cycle12 stub, cycle16 reachable): repair /
## skill-reset rows. Free services (doc03 free respec); main owns
## the rules via try_sanctuary_service and reports the verdict
## back. The live sanctuary interact rests first (heal + flask +
## respawn anchor + MANUAL save, S-10), then opens this menu —
## unless the resonance dialogue starts, in which case the menu
## waits for the next interact instead of covering the dialogue.
## Repair/reset persist as AUTOSAVE only and never overwrite the
## manual save; the screen says so in text (never colour alone).
var sanctuary_id := ""
var sanctuary_rested := false ## interact already rested us
var sanctuary_manual_saved := false ## manual write actually landed


func open_sanctuary(p_sanctuary_id: String, rested: bool = false,
		manual_saved: bool = false) -> bool:
	if p_sanctuary_id == "":
		return false
	sanctuary_id = p_sanctuary_id
	vendor_id = p_sanctuary_id # service_requested carries it
	sanctuary_rested = rested
	sanctuary_manual_saved = manual_saved
	var opened := _open_mode("sanctuary")
	if opened and rested:
		status_text = "Rested — manual save written here." \
				if manual_saved else \
				"Rested. No manual save was written."
		_status.text = status_text
	return opened


func _open_mode(p_mode: String) -> bool:
	_build()
	mode = p_mode
	if not _open:
		_was_paused = is_inside_tree() and get_tree().paused
		if is_inside_tree():
			get_tree().paused = true
		_open = true
		_root.visible = true
	status_text = ""
	_rebuild()
	_layout()
	return true


func close() -> void:
	if not _open:
		return
	if mode == "crafting" and _crafting != null:
		_crafting.end_session() # bench undo window ends on leave (93)
	_open = false
	_root.visible = false
	if is_inside_tree():
		get_tree().paused = _was_paused
	closed.emit()


func handle_back() -> bool:
	if not _open:
		return false
	close()
	return true


func _unhandled_input(event: InputEvent) -> void:
	# KEY_BACK parity with front-end/map/pause screens: Android
	# Back is not guaranteed to arrive as ui_cancel.
	var back_key: bool = event is InputEventKey and event.pressed \
		and (event as InputEventKey).keycode == KEY_BACK
	if _open and (back_key or event.is_action_pressed("ui_cancel")):
		if handle_back() and is_inside_tree():
			get_viewport().set_input_as_handled()


# ------------------------------------------------------------- actions
## What the row buttons call; also the test surface.
func perform_buy(item_id: String) -> Dictionary:
	last_result = _inv.buy(vendor_id, item_id, 1)
	_after("Bought %s." % pretty(item_id))
	return last_result


func perform_sell(item_id: String) -> Dictionary:
	last_result = _inv.sell(item_id, 1)
	_after("Sold %s." % pretty(item_id))
	return last_result


func perform_service(service: String) -> void:
	service_requested.emit(vendor_id, service)


func perform_cook(recipe_id: String) -> Dictionary:
	last_result = _cooking.cook(recipe_id, _inv, _ctx)
	_after("Shared meal: %s blessing." % pretty(
			String(last_result.get("buff", ""))))
	return last_result


func perform_craft(recipe_id: String) -> Dictionary:
	last_result = _crafting.craft(recipe_id, _inv, chapter, 1)
	_after("Made %s." % pretty(String(
			SysBalance.CRAFT_RECIPES[recipe_id].get("output", ""))))
	return last_result


func perform_undo() -> Dictionary:
	var ok := _crafting.undo_last(_inv)
	last_result = {"ok": ok, "reason": "" if ok else "nothing_to_undo"}
	_after("Undone — ingredients returned.")
	return last_result


## Main reports a paid/applied service back for display + refresh.
func report_service(result: Dictionary, text: String) -> void:
	last_result = result
	status_text = text if bool(result.get("ok", false)) \
			else "Cannot: %s." % reason_text(String(result.get("reason", "")))
	if bool(result.get("ok", false)):
		changed.emit(mode)
	_rebuild()


func _after(success_text: String) -> void:
	if bool(last_result.get("ok", false)):
		status_text = success_text
		changed.emit(mode)
	else:
		status_text = "Cannot: %s." % reason_text(
				String(last_result.get("reason", "")))
	_rebuild()


# ----------------------------------------------------------------- body
func _rebuild() -> void:
	if _body == null:
		return
	for child: Node in _body.get_children():
		_body.remove_child(child)
		child.queue_free()
	_title.text = String(TITLES.get(mode, ""))
	if mode == "sanctuary" and sanctuary_id != "":
		_title.text += " — " + pretty(sanctuary_id)
	if mode == "vendor":
		_title.text += " — " + pretty(vendor_id.trim_prefix("vendor_")
				.trim_prefix("service_"))
	_status.text = status_text
	match mode:
		"vendor":
			_build_vendor()
		"cooking":
			_build_cooking()
		"crafting":
			_build_crafting()
		"sanctuary":
			_build_sanctuary()


func _label(text: String) -> void:
	var label := Label.new()
	label.text = text
	label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	label.add_theme_font_size_override("font_size",
		SafeAreaLayout.font_size(17, 1.0, _per_dp()))
	label.add_theme_color_override("font_color", UiKit.PAPER_TEXT)
	_body.add_child(label)


func _row(text: String, on_pressed: Callable, enabled: bool) -> Button:
	var button := Button.new()
	button.text = text
	button.disabled = not enabled
	button.custom_minimum_size = Vector2(0.0, button_height())
	button.add_theme_font_size_override("font_size",
		SafeAreaLayout.font_size(18, 1.0, _per_dp()))
	button.clip_text = true
	button.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
	UiKit.style_button(button)
	button.pressed.connect(on_pressed)
	_body.add_child(button)
	return button


func _build_vendor() -> void:
	var vendor: Dictionary = SysBalance.VENDORS[vendor_id]
	_label("Coin: %d. Prices never change; staples never run out."
			% _inv.coin)
	for s: Dictionary in vendor.get("stock", []):
		var item_id := String(s["item"])
		var price := int(SysBalance.item(item_id)["buy"])
		var left := _inv.stock_left(vendor_id, item_id)
		var stock := "in stock" if left < 0 else "%d left" % left
		var why := "" if left != 0 and _inv.coin >= price \
				else " (%s)" % ("sold out" if left == 0
				else "not enough coin")
		_row("Buy %s — %d coin, %s, pack %d%s" % [pretty(item_id),
				price, stock, _inv.count(item_id), why],
				func() -> void: perform_buy(item_id),
				left != 0 and _inv.coin >= price)
	var services: Dictionary = vendor.get("services", {})
	for service: String in services:
		var price := int(services[service])
		_row("%s — %d coin%s" % [pretty(service), price,
				"" if _inv.coin >= price else " (not enough coin)"],
				func() -> void: perform_service(service),
				_inv.coin >= price)
	_label("Sell from your pack (gift, key and quest items never sell):")
	var any_sellable := false
	for item_id: String in SysBalance.ITEMS:
		var d: Dictionary = SysBalance.item(item_id)
		if _inv.count(item_id) > 0 and int(d["sell"]) > 0 \
				and String(d["category"]) not in SysBalance.UNSELLABLE:
			any_sellable = true
			_row("Sell %s — %d coin, pack %d" % [pretty(item_id),
					int(d["sell"]), _inv.count(item_id)],
					func() -> void: perform_sell(item_id), true)
	if not any_sellable:
		_label("Nothing sellable in your pack.")


func _build_sanctuary() -> void:
	_label("Rest, repair and skill resets are free here. " \
		+ "Crystal ranks are permanent and never reset.")
	# S-10 distinction in plain text: resting here is the manual
	# save point; the services below autosave only.
	_label("Resting at a sanctuary writes your manual save. " \
		+ "Repair and skill reset autosave only — they never " \
		+ "overwrite your manual save.")
	_row("Repair — full restore, flask refilled (free)",
		func() -> void: perform_service("repair"), true)
	_row("Reset skills — free, crystal ranks remain",
		func() -> void: perform_service("skill_reset"), true)
	# Thumb-reachable exit at the bottom of the list, not only
	# the header Close (same >=48dp row floor as every row).
	_row("Leave sanctuary", func() -> void: close(), true)


func _ingredients_text(ingredients: Dictionary) -> String:
	var parts: Array[String] = []
	for item_id: String in ingredients:
		parts.append("%s %d/%d" % [pretty(item_id),
				_inv.count(item_id), int(ingredients[item_id])])
	return ", ".join(parts)


func _build_cooking() -> void:
	var buff := _cooking.active_buff
	_label("One meal blessing at a time; cooking is never required.%s"
			% ("" if buff == "" else " Current: %s." % pretty(buff)))
	if bool(_ctx.get("in_combat", false)):
		_label("Not while enemies are near.")
	for recipe_id: String in SysBalance.COOKING_RECIPES:
		var r: Dictionary = SysBalance.COOKING_RECIPES[recipe_id]
		var learned := recipe_id in _cooking.learned
		var have := _inv.has_all(r["ingredients"])
		var why := "" if learned and have else " (%s)" % (
				"learn from %s" % pretty(String(r["teacher"]))
				if not learned else "missing ingredients")
		_row("Cook %s — %s blessing; %s%s" % [pretty(recipe_id),
				pretty(String(r["buff"])),
				_ingredients_text(r["ingredients"]), why],
				func() -> void: perform_cook(recipe_id),
				learned and have
				and not bool(_ctx.get("in_combat", false)))


func _build_crafting() -> void:
	_label("Care, not grind: authored recipes, no gear, undo before "
			+ "you leave the bench.")
	for recipe_id: String in SysBalance.CRAFT_RECIPES:
		var r: Dictionary = SysBalance.CRAFT_RECIPES[recipe_id]
		var learned := recipe_id in _crafting.learned
		var locked := chapter < int(r["chapter_min"])
		var makeable := _crafting.max_makeable(recipe_id, _inv)
		var why := ""
		if not learned:
			why = " (learn from %s)" % pretty(String(r["teacher"]))
		elif locked:
			why = " (not yet)"
		elif makeable < 1:
			why = " (missing ingredients)"
		_row("Make %s — %s; can make %d%s" % [
				pretty(String(r["output"])),
				_ingredients_text(r["ingredients"]), makeable, why],
				func() -> void: perform_craft(recipe_id),
				learned and not locked and makeable >= 1)
	_row("Undo last make", func() -> void: perform_undo(), true)
