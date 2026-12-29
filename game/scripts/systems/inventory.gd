class_name SysInventory
extends RefCounted
## Inventory + coin + vendor buy/sell (82). Closed item list from
## SysBalance; unknown ids and gear (nonexistent category) rejected.
## Staples never stock out; sell-back always at a loss; gift/key/
## quest items unsellable and never vendor stock (validator-enforced).

var coin: int = 0
var _items: Dictionary = {} # id -> count
var _stock_left: Dictionary = {} # "vendor/item" -> remaining (limited only)


func count(id: String) -> int:
	return int(_items.get(id, 0))


## Add up to stack cap; returns amount actually added.
func add(id: String, amount: int) -> int:
	var d := SysBalance.item(id)
	if d.is_empty() or amount <= 0:
		return 0
	var room := int(d["stack"]) - count(id)
	var added := clampi(amount, 0, maxi(room, 0))
	if added > 0:
		_items[id] = count(id) + added
	return added


func remove(id: String, amount: int) -> bool:
	if amount <= 0 or count(id) < amount:
		return false
	_items[id] = count(id) - amount
	if _items[id] == 0:
		_items.erase(id)
	return true


func has_all(ingredients: Dictionary) -> bool:
	for id: String in ingredients:
		# Negative/zero ingredient counts are invalid recipes, not
		# free passes (consume_all would silently no-op them).
		if int(ingredients[id]) < 1 \
				or count(id) < int(ingredients[id]):
			return false
	return true


## Atomic consume (recipes): all-or-nothing, never partial.
func consume_all(ingredients: Dictionary) -> bool:
	if not has_all(ingredients):
		return false
	for id: String in ingredients:
		if not remove(id, int(ingredients[id])):
			return false
	return true


func _stock_entry(vendor_id: String, item_id: String) -> Dictionary:
	var v: Dictionary = SysBalance.VENDORS.get(vendor_id, {})
	for s: Dictionary in v.get("stock", []):
		if String(s.get("item", "")) == item_id:
			return s
	return {}


func stock_left(vendor_id: String, item_id: String) -> int:
	var s := _stock_entry(vendor_id, item_id)
	if s.is_empty():
		return 0
	if int(s["limit"]) < 0:
		return -1 # staple: infinite, anti-softlock (82/96)
	return int(_stock_left.get(vendor_id + "/" + item_id, int(s["limit"])))


## Restock limited goods on rest/phase (78/82); staples unaffected.
func restock() -> void:
	_stock_left.clear()


## Buy n; returns {ok, reason, spent}. Price never scales with level.
func buy(vendor_id: String, item_id: String, n: int = 1) -> Dictionary:
	var d := SysBalance.item(item_id)
	var s := _stock_entry(vendor_id, item_id)
	if d.is_empty() or s.is_empty() or n < 1:
		return {"ok": false, "reason": "not_stocked"}
	var price := int(s.get("price_override", int(d["buy"])))
	if price <= 0:
		return {"ok": false, "reason": "not_for_sale"}
	var left := stock_left(vendor_id, item_id)
	if left >= 0 and left < n:
		return {"ok": false, "reason": "out_of_stock"}
	if coin < price * n:
		return {"ok": false, "reason": "insufficient_coin"}
	if count(item_id) + n > int(d["stack"]):
		return {"ok": false, "reason": "stack_full"}
	coin -= price * n
	add(item_id, n)
	if left >= 0:
		_stock_left[vendor_id + "/" + item_id] = left - n
	return {"ok": true, "reason": "", "spent": price * n}


func sell(item_id: String, n: int = 1) -> Dictionary:
	var d := SysBalance.item(item_id)
	if d.is_empty() or n < 1 or count(item_id) < n:
		return {"ok": false, "reason": "not_owned"}
	if String(d["category"]) in SysBalance.UNSELLABLE or int(d["sell"]) <= 0:
		return {"ok": false, "reason": "unsellable"}
	remove(item_id, n)
	coin += int(d["sell"]) * n
	return {"ok": true, "reason": "", "gained": int(d["sell"]) * n}


## Pay a vendor service (rest/meal/heal/repair) from the closed table.
func pay_service(vendor_id: String, service: String) -> Dictionary:
	var v: Dictionary = SysBalance.VENDORS.get(vendor_id, {})
	var services: Dictionary = v.get("services", {})
	if service not in services:
		return {"ok": false, "reason": "no_service"}
	var price := int(services[service])
	if price < 0:
		return {"ok": false, "reason": "invalid_price"} # never mint coin
	if coin < price:
		return {"ok": false, "reason": "insufficient_coin"}
	coin -= price
	return {"ok": true, "reason": "", "spent": price}


func to_dict() -> Dictionary:
	return {"coin": coin, "items": _items.duplicate(),
		"stock_left": _stock_left.duplicate()}


func from_dict(d: Dictionary) -> void:
	# Corrupt-save types fail closed (SysRecovery pattern): a plain-
	# sanitised save can still carry strings/arrays in these slots.
	var raw_coin: Variant = d.get("coin", 0)
	coin = maxi(int(raw_coin), 0) \
			if typeof(raw_coin) in [TYPE_INT, TYPE_FLOAT] \
			and is_finite(float(raw_coin)) else 0
	_items.clear()
	var raw: Variant = d.get("items", {})
	if typeof(raw) == TYPE_DICTIONARY:
		for id: Variant in raw: # drop unknown ids / clamp to stack
			if typeof(raw[id]) in [TYPE_INT, TYPE_FLOAT] \
					and is_finite(float(raw[id])):
				add(String(id), int(raw[id]))
	_stock_left.clear()
	var raw_stock: Variant = d.get("stock_left", {})
	if typeof(raw_stock) == TYPE_DICTIONARY:
		for key: Variant in raw_stock:
			# Only known limited vendor lines, clamped 0..limit:
			# a negative value would read as infinite staple stock
			# in buy(), an over-limit value as infinite limited.
			var parts := String(key).split("/", false, 1)
			if parts.size() != 2 \
					or typeof(raw_stock[key]) not in [TYPE_INT, TYPE_FLOAT] \
					or not is_finite(float(raw_stock[key])):
				continue
			var entry := _stock_entry(parts[0], parts[1])
			if entry.is_empty() or int(entry["limit"]) < 0:
				continue
			_stock_left[String(key)] = clampi(int(raw_stock[key]),
					0, int(entry["limit"]))
