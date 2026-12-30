class_name UpdateClient
extends RefCounted
## Signed PCK updater client logic (spec: studio/SIGNED-UPDATER.md).
## Pure/static where possible so it is headless-testable. A PCK is code
## execution: unsigned, untrusted-key, tampered, cross-channel, downgrade
## and too-old-base packs are always rejected. Signature is verified
## BEFORE any manifest field is trusted.

const SCHEMA := 1
const ALG := "RS256"  # RSA PKCS#1 v1.5 + SHA-256 (Godot Crypto native)
const CHANNEL := "preview"
const BASE_VERSION_CODE := 1
const UPDATES_DIR := "user://updates"
const STATE_PATH := "user://updates/state.json"
# Pinned public keys {key_id: PEM}. A pack can never introduce a trusted
# key, only a base APK can. Private key lives outside the repo (spec §9);
# owner backup (password manager + offline copy) still owed.
const TRUSTED_KEYS := {
	"eclipsia-update-2026-1": "-----BEGIN PUBLIC KEY-----\nMIIBojANBgkqhkiG9w0BAQEFAAOCAY8AMIIBigKCAYEA5NL5DjP3R2F2+0m6liI1\n7bJJKSX+nK6hhfApdxGh5jddKAgNa/0NyH3ut35JyJuk/n5U0LA7uktfjjTyRfv3\nordGtor2xXMR6hMq+LHb+8qZs4W1oRx1d3M9GOiPX4hQZQt5KxDey20RCtN8I9gD\nHHzrH+5frVWQzHKewJMTnjuIXFJR9IOKNCx0qScoIxiBaBJMZCslYxDUaAMfpzeH\nT9Jh+9z6dI6hBWVLcaMt4+/5IXJJEvrq4v4Zs0pbDhHUvdaFmQscegj/FMIj1JV9\n+lTilcXEn8/Vvs3Srd0gy3fFis86nOw/97G9BZs97sAmr1nDXxLxg7TBihORXbuW\nJd6AuOxX3kYNVWKVXT8dEu7WvcLdh8uub5d33ybBfbfCvqaM8hRITE0m3WOnj2/r\njDzHpROcUgKOns+4P+nlEUSN7+R/yd2mg/EYtHgEl8uTOlfjcyNZBVdcABFtUM0z\nYgH2fKTOFzAhNqjEHc+hGINbg1IfQsTeuezL5z4WX23vAgMBAAE=\n-----END PUBLIC KEY-----\n",
}


static func canonical_json(value: Variant) -> String:
	# Byte-match studio/updater/updater.py:canonical: sorted keys, compact,
	# UTF-8. JSON numbers parse as float in Godot, so integral floats must
	# render as integers or the signature check would never match Python.
	match typeof(value):
		TYPE_DICTIONARY:
			var keys: Array = value.keys()
			keys.sort()
			var parts: PackedStringArray = []
			for k in keys:
				parts.append(JSON.stringify(String(k)) + ":" + canonical_json(value[k]))
			return "{" + ",".join(parts) + "}"
		TYPE_ARRAY:
			var parts: PackedStringArray = []
			for v in value:
				parts.append(canonical_json(v))
			return "[" + ",".join(parts) + "]"
		TYPE_STRING:
			return JSON.stringify(value)
		TYPE_BOOL:
			return "true" if value else "false"
		TYPE_INT:
			return str(value)
		TYPE_FLOAT:
			if value == floor(value) and abs(value) < 9007199254740992.0:
				return str(int(value))
			return JSON.stringify(value)
		TYPE_NIL:
			return "null"
	return JSON.stringify(str(value))


static func _reject(reason: String) -> Dictionary:
	return {"ok": false, "reason": reason, "manifest": {}}


## Verify envelope + PCK before load. trusted_keys: {key_id: public PEM}.
## Returns {ok, reason, manifest}.
static func verify(envelope: Dictionary, pck_path: String,
		trusted_keys: Dictionary, base_version_code: int,
		channel: String, installed_version_code: int) -> Dictionary:
	var sig: Variant = envelope.get("signature", {})
	var manifest: Variant = envelope.get("manifest", {})
	if not (manifest is Dictionary) or manifest.is_empty() \
			or not (sig is Dictionary) or String(sig.get("value", "")).is_empty():
		return _reject("unsigned manifest rejected")
	if String(sig.get("alg", "")) != ALG:
		return _reject("unsupported signature alg: " + String(sig.get("alg", "")))
	var pem := String(trusted_keys.get(String(sig.get("key_id", "")), ""))
	if pem.is_empty():
		return _reject("untrusted key_id: " + String(sig.get("key_id", "")))
	var sig_bytes := Marshalls.base64_to_raw(String(sig["value"]))
	if sig_bytes.is_empty():
		return _reject("signature is not valid base64")
	var key := CryptoKey.new()
	if key.load_from_string(pem, true) != OK:
		return _reject("pinned public key failed to load")
	var ctx := HashingContext.new()
	if ctx.start(HashingContext.HASH_SHA256) != OK:
		return _reject("hashing unavailable")
	ctx.update(canonical_json(manifest).to_utf8_buffer())
	var digest := ctx.finish()
	if not Crypto.new().verify(HashingContext.HASH_SHA256, digest, sig_bytes, key):
		return _reject("signature verification FAILED")
	# Manifest authentic from here; check it applies to this install.
	if int(manifest.get("schema", 0)) != SCHEMA:
		return _reject("unknown manifest schema: " + str(manifest.get("schema")))
	if String(manifest.get("channel", "")) != channel:
		return _reject("channel mismatch: %s != %s" % [manifest.get("channel"), channel])
	if base_version_code < int(manifest.get("min_base_version_code", 999999)):
		return _reject("base APK too old: %d < min_base %d (full APK update required)"
			% [base_version_code, int(manifest["min_base_version_code"])])
	if int(manifest.get("version_code", 0)) <= installed_version_code:
		return _reject("not newer: %d <= installed %d (downgrade/replay rejected)"
			% [int(manifest.get("version_code", 0)), installed_version_code])
	var pck: Variant = manifest.get("pck", {})
	if not (pck is Dictionary):
		return _reject("manifest missing pck entry")
	if not FileAccess.file_exists(pck_path):
		return _reject("PCK file missing")
	var f := FileAccess.open(pck_path, FileAccess.READ)
	var size := f.get_length()
	f.close()
	if size != int(pck.get("size_bytes", -1)):
		return _reject("PCK size mismatch")
	if FileAccess.get_sha256(pck_path).to_lower() != String(pck.get("sha256", "")).to_lower():
		return _reject("PCK sha256 mismatch (corrupt or tampered download)")
	return {"ok": true, "reason": "verified", "manifest": manifest}


# --- State / rollback (spec §6) -------------------------------------------

static func default_state() -> Dictionary:
	return {"active": 0, "previous": 0, "pending": 0,
		"boot_attempts": 0, "blacklist": []}


static func load_state(path: String = STATE_PATH) -> Dictionary:
	if not FileAccess.file_exists(path):
		return default_state()
	var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(path))
	if not (parsed is Dictionary):
		return default_state()
	var s := default_state()
	for k in s.keys():
		if parsed.has(k):
			s[k] = parsed[k]
	# JSON numbers parse as float; normalise version codes back to int.
	for k in ["active", "previous", "pending", "boot_attempts"]:
		s[k] = int(s[k])
	var bl: Array = []
	for v in s["blacklist"]:
		bl.append(int(v))
	s["blacklist"] = bl
	return s


static func save_state(state: Dictionary, path: String = STATE_PATH) -> bool:
	DirAccess.make_dir_recursive_absolute(
		ProjectSettings.globalize_path(path.get_base_dir()))
	var f := FileAccess.open(path, FileAccess.WRITE)
	if f == null:
		return false
	f.store_string(JSON.stringify(state, "\t"))
	f.close()
	return true


## Call before loading any pack. Returns {action, version_code, state}:
## action = "load_pending" | "load_active" | "bundled" | "rollback".
## Two pending boots without boot-ok -> blacklist + rollback to previous.
static func begin_boot(state: Dictionary) -> Dictionary:
	var pending := int(state.get("pending", 0))
	if pending > 0:
		if pending in state.get("blacklist", []):
			state["pending"] = 0
			state["boot_attempts"] = 0
			return {"action": "rollback", "version_code": int(state["active"]), "state": state}
		state["boot_attempts"] = int(state.get("boot_attempts", 0)) + 1
		if int(state["boot_attempts"]) >= 2:
			var bl: Array = state.get("blacklist", [])
			if pending not in bl:
				bl.append(pending)
			state["blacklist"] = bl
			state["pending"] = 0
			state["boot_attempts"] = 0
			# active stays at previous known-good; never a boot loop.
			return {"action": "rollback", "version_code": int(state["active"]), "state": state}
		return {"action": "load_pending", "version_code": pending, "state": state}
	if int(state.get("active", 0)) > 0:
		return {"action": "load_active", "version_code": int(state["active"]), "state": state}
	return {"action": "bundled", "version_code": 0, "state": state}


## Game reached menu/save: pending becomes active, old active is previous.
static func mark_boot_ok(state: Dictionary) -> Dictionary:
	var pending := int(state.get("pending", 0))
	if pending > 0:
		state["previous"] = int(state.get("active", 0))
		state["active"] = pending
		state["pending"] = 0
	state["boot_attempts"] = 0
	return state


static func is_offerable(manifest: Dictionary, state: Dictionary) -> bool:
	var vc := int(manifest.get("version_code", 0))
	return vc > int(state.get("active", 0)) and vc not in state.get("blacklist", [])


static func pack_path(version_code: int) -> String:
	return UPDATES_DIR.path_join("pack-%d.pck" % version_code)


static func envelope_path(version_code: int) -> String:
	return UPDATES_DIR.path_join("pack-%d.manifest.json" % version_code)
