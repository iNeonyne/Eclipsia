class_name UpdateClient
extends RefCounted
## Signed PCK updater client logic (spec: studio/SIGNED-UPDATER.md).
## Pure/static where possible so it is headless-testable. A PCK is code
## execution: unsigned, untrusted-key, tampered, cross-channel, downgrade
## and too-old-base packs are always rejected. Signature is verified
## BEFORE any manifest field is trusted.

const SCHEMA := 1
const SCHEMAS := [1, 2]  # 2 = delta: files/deleted inventory
const ALG := "RS256"  # RSA PKCS#1 v1.5 + SHA-256 (Godot Crypto native)
const CHANNEL := "preview"
const CHANNELS := ["internal", "beta", "preview", "stable"]
# Spec §4: channel pinned in base APK; switching only where the build
# explicitly allows it (internal/beta test builds), never stable release.
const ALLOW_CHANNEL_SWITCH := true
const MANIFEST_URL_TEMPLATE := "https://github.com/iNeonyne/Eclipsia/releases/download/updater-preview/manifest-%s.json"
const BASE_VERSION_CODE := 1
# Operational gaps (spec §7c): expiry grace, metered warn threshold,
# bundled base inventory (first delta), telemetry queue (local until an
# endpoint is configured; empty URL = never sent).
const EXPIRY_GRACE_SEC := 14 * 24 * 3600
const METERED_WARN_BYTES := 50 * 1024 * 1024
const UNKNOWN_WARN_BYTES := 200 * 1024 * 1024
const STORAGE_MARGIN_BYTES := 5 * 1024 * 1024
const BASE_INVENTORY_PATH := "res://base_inventory.json"
const TELEMETRY_URL := ""
const TELEMETRY_MAX_EVENTS := 200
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


static func manifest_url(channel: String) -> String:
	return MANIFEST_URL_TEMPLATE % channel if channel in CHANNELS else ""


static func valid_channel(channel: String) -> bool:
	return channel in CHANNELS


## Signature only, no semantics. Offer/forced decisions must run this
## first: an unsigned manifest must never trigger a forced update.
static func verify_signature(envelope: Dictionary,
		trusted_keys: Dictionary) -> Dictionary:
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
	if not Crypto.new().verify(HashingContext.HASH_SHA256, ctx.finish(),
			sig_bytes, key):
		return _reject("signature verification FAILED")
	return {"ok": true, "reason": "signature verified", "manifest": manifest}


## Manifest freshness (signed expires_at, TUF freeze protection):
## fresh <= expires_at < stale <= +grace < expired. No expires_at = "none"
## (legacy manifests stay offerable; new releases must set it).
static func manifest_freshness(manifest: Dictionary, now: int = -1) -> String:
	if not manifest.has("expires_at"):
		return "none"
	if now < 0:
		now = int(Time.get_unix_time_from_system())
	var expires := int(manifest.get("expires_at", 0))
	if now <= expires:
		return "fresh"
	if now <= expires + EXPIRY_GRACE_SEC:
		return "stale"
	return "expired"


## Stable rollout cohort 0-99 from install id + version (same algorithm
## in updater.py; bucket < rollout_percent gets the update).
static func rollout_bucket(install_id: String, version_code: int) -> int:
	var ctx := HashingContext.new()
	ctx.start(HashingContext.HASH_SHA256)
	ctx.update(("%s:%d" % [install_id, version_code]).to_utf8_buffer())
	var d := ctx.finish()
	return (d[0] * 16777216 + d[1] * 65536 + d[2] * 256 + d[3]) % 100


## Kill switch: signed halted=true or rollout_percent=0 stops offers and
## forced downloads for this version; blacklisted_version_codes kills
## named versions even inside a newer manifest.
static func is_halted(manifest: Dictionary) -> bool:
	return manifest.get("halted", false) == true \
		or int(manifest.get("rollout_percent", 100)) <= 0


## Forced update (signed fields only — call after verify_signature):
## mandatory=true, or installed below min_supported_version_code.
## A halted or stale/expired manifest can NEVER force (freeze safety).
static func update_requirement(manifest: Dictionary,
		state: Dictionary, now: int = -1) -> Dictionary:
	var vc := int(manifest.get("version_code", 0))
	var active := int(state.get("active", 0))
	if vc <= active:
		return {"forced": false, "reason": ""}
	if is_halted(manifest):
		return {"forced": false, "reason": "update halted (kill switch)"}
	if manifest_freshness(manifest, now) in ["stale", "expired"]:
		return {"forced": false, "reason": "manifest stale/expired, cannot force"}
	if manifest.get("mandatory", false) == true:
		return {"forced": true, "reason": "mandatory update"}
	var min_supported := int(manifest.get("min_supported_version_code", 0))
	if min_supported > 0 and active < min_supported:
		return {"forced": true,
			"reason": "version %d no longer supported (min %d)" % [active, min_supported]}
	return {"forced": false, "reason": ""}


## Resume plan for a partial .part file vs the signed total size.
static func resume_plan(part_size: int, total_size: int) -> Dictionary:
	if total_size <= 0 or part_size < 0 or part_size > total_size:
		return {"action": "restart", "offset": 0, "range_header": ""}
	if part_size == total_size:
		return {"action": "complete", "offset": part_size, "range_header": ""}
	if part_size == 0:
		return {"action": "fresh", "offset": 0, "range_header": ""}
	return {"action": "resume", "offset": part_size,
		"range_header": "Range: bytes=%d-" % part_size}


static func format_bytes(n: int) -> String:
	if n < 1024:
		return "%d B" % n
	if n < 1024 * 1024:
		return "%.1f KB" % (n / 1024.0)
	return "%.1f MB" % (n / 1048576.0)


## Progress for UI: percent, session speed, ETA seconds (-1 unknown).
static func progress_info(downloaded: int, total: int,
		session_bytes: int, elapsed_sec: float) -> Dictionary:
	var speed := 0.0
	if elapsed_sec > 0.25 and session_bytes > 0:
		speed = session_bytes / elapsed_sec
	var eta := -1.0
	if speed > 0.0 and total > downloaded:
		eta = (total - downloaded) / speed
	return {
		"downloaded": downloaded, "total": total,
		"percent": (100.0 * downloaded / total) if total > 0 else 0.0,
		"speed_bps": speed, "eta_sec": eta,
		"text": "%s / %s" % [format_bytes(downloaded), format_bytes(total)],
	}


## Verify envelope + PCK before load. trusted_keys: {key_id: public PEM}.
## Returns {ok, reason, manifest}.
static func verify(envelope: Dictionary, pck_path: String,
		trusted_keys: Dictionary, base_version_code: int,
		channel: String, installed_version_code: int,
		pack_key: String = "pck") -> Dictionary:
	var sig_check := verify_signature(envelope, trusted_keys)
	if not sig_check["ok"]:
		return sig_check
	var manifest: Dictionary = sig_check["manifest"]
	# Manifest authentic from here; check it applies to this install.
	if int(manifest.get("schema", 0)) not in SCHEMAS:
		return _reject("unknown manifest schema: " + str(manifest.get("schema")))
	if int(manifest.get("schema", 0)) == 2 and not (
			manifest.get("files") is Array and manifest.get("deleted") is Array):
		return _reject("schema 2 manifest missing files/deleted")
	# Operational fields, if present, must be well-typed (signed, so a
	# malformed one means a broken release pipeline: fail closed).
	if manifest.has("expires_at") and int(manifest["expires_at"]) <= 0:
		return _reject("invalid expires_at")
	if manifest.has("rollout_percent") and not (
			int(manifest["rollout_percent"]) >= 0
			and int(manifest["rollout_percent"]) <= 100):
		return _reject("invalid rollout_percent")
	if manifest.has("halted") and not (manifest["halted"] is bool):
		return _reject("halted must be a bool")
	if manifest.has("blacklisted_version_codes") and not (
			manifest["blacklisted_version_codes"] is Array):
		return _reject("blacklisted_version_codes must be an array")
	if String(manifest.get("channel", "")) != channel:
		return _reject("channel mismatch: %s != %s" % [manifest.get("channel"), channel])
	if base_version_code < int(manifest.get("min_base_version_code", 999999)):
		return _reject("base APK too old: %d < min_base %d (full APK update required)"
			% [base_version_code, int(manifest["min_base_version_code"])])
	if int(manifest.get("version_code", 0)) <= installed_version_code:
		return _reject("not newer: %d <= installed %d (downgrade/replay rejected)"
			% [int(manifest.get("version_code", 0)), installed_version_code])
	var pck: Variant = manifest.get(pack_key, {})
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
		"boot_attempts": 0, "blacklist": [], "channel": CHANNEL,
		"install_id": ""}


## Random per-install id: rollout cohort + telemetry correlation only.
## No device/account identifiers. Generated once, persisted in state.
static func ensure_install_id(state: Dictionary) -> Dictionary:
	if String(state.get("install_id", "")).is_empty():
		state["install_id"] = Crypto.new().generate_random_bytes(16).hex_encode()
	return state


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
	if String(s.get("channel", "")) not in CHANNELS:
		s["channel"] = CHANNEL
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


## Full offer decision with reason (telemetry/UI): newer, not locally
## blacklisted, not halted/kill-switched, not signed-blacklisted, not
## expired beyond grace, inside the rollout cohort.
static func offer_decision(manifest: Dictionary, state: Dictionary,
		now: int = -1) -> Dictionary:
	var vc := int(manifest.get("version_code", 0))
	var freshness := manifest_freshness(manifest, now)
	var bucket := rollout_bucket(String(state.get("install_id", "")), vc)
	var base := {"offerable": false, "reason": "", "freshness": freshness,
		"bucket": bucket, "version_code": vc}
	if vc <= int(state.get("active", 0)):
		base["reason"] = "not newer"
		return base
	if vc in state.get("blacklist", []):
		base["reason"] = "locally blacklisted (rolled back before)"
		return base
	for b in manifest.get("blacklisted_version_codes", []):
		if int(b) == vc:
			base["reason"] = "signed blacklist (kill switch)"
			return base
	if is_halted(manifest):
		base["reason"] = "halted (kill switch / rollout 0)"
		return base
	if freshness == "expired":
		base["reason"] = "manifest expired beyond grace"
		return base
	if bucket >= int(manifest.get("rollout_percent", 100)):
		base["reason"] = "outside rollout cohort (%d%%)" \
			% int(manifest.get("rollout_percent", 100))
		return base
	base["offerable"] = true
	base["reason"] = "offered" + (" (stale manifest)" if freshness == "stale" else "")
	return base


static func is_offerable(manifest: Dictionary, state: Dictionary,
		now: int = -1) -> bool:
	return offer_decision(manifest, state, now)["offerable"]


static func pack_path(version_code: int) -> String:
	return UPDATES_DIR.path_join("pack-%d.pck" % version_code)


static func envelope_path(version_code: int) -> String:
	return UPDATES_DIR.path_join("pack-%d.manifest.json" % version_code)


# --- Delta (schema 2) -------------------------------------------------------
## Delta PCK holds only changed/added files vs delta_from_version_code.
## Clients on another version must take full_pck (never a partial delta).
static func choose_pack(manifest: Dictionary, installed_vc: int) -> String:
	if int(manifest.get("schema", 1)) == 2 \
			and installed_vc != int(manifest.get("delta_from_version_code", -1)):
		return "full_pck" if manifest.has("full_pck") else ""
	return "pck"


## Plan vs installed inventory [{path,sha256,size}]: only changed/added
## download; removed paths are tombstones (PCK overlay cannot delete
## base files, so content lookups honour is_deleted()).
static func delta_plan(installed_files: Array, manifest: Dictionary) -> Dictionary:
	var old := {}
	for e in installed_files:
		old[String(e.get("path", ""))] = String(e.get("sha256", ""))
	var download: Array = []
	var unchanged := 0
	var bytes := 0
	var seen := {}
	for e in manifest.get("files", []):
		var path := String(e.get("path", ""))
		seen[path] = true
		if old.get(path, "") == String(e.get("sha256", "")):
			unchanged += 1
		else:
			download.append(path)
			bytes += int(e.get("size", 0))
	var deleted: Array = []
	for path in old:
		if not seen.has(path):
			deleted.append(path)
	deleted.sort()
	download.sort()
	return {"download": download, "deleted": deleted,
		"unchanged": unchanged, "download_bytes": bytes}


static func inventory_path(version_code: int) -> String:
	return UPDATES_DIR.path_join("inventory-%d.json" % version_code)


static func save_inventory(version_code: int, manifest: Dictionary,
		pack_key: String = "pck") -> bool:
	DirAccess.make_dir_recursive_absolute(
		ProjectSettings.globalize_path(UPDATES_DIR))
	var f := FileAccess.open(inventory_path(version_code), FileAccess.WRITE)
	if f == null:
		return false
	f.store_string(JSON.stringify({"files": manifest.get("files", []),
		"deleted": manifest.get("deleted", []), "pack_key": pack_key}))
	f.close()
	return true


## Bundled base inventory shipped in the APK (res://base_inventory.json,
## generated by studio/updater/make_base_inventory.py at release build):
## lets the FIRST update delta against bundled content. version_code 0
## = bundled, so first manifest delta_from_version_code must be 0.
static func load_bundled_inventory() -> Dictionary:
	if not FileAccess.file_exists(BASE_INVENTORY_PATH):
		return {"files": [], "deleted": [], "pack_key": "pck", "bundled": false}
	var parsed: Variant = JSON.parse_string(
		FileAccess.get_file_as_string(BASE_INVENTORY_PATH))
	if not (parsed is Dictionary) or not (parsed.get("files") is Array):
		return {"files": [], "deleted": [], "pack_key": "pck", "bundled": false}
	return {"files": parsed["files"], "deleted": [],
		"pack_key": "pck", "bundled": true,
		"version_code": int(parsed.get("version_code", 0))}


static func load_inventory(version_code: int) -> Dictionary:
	if version_code <= 0:
		return load_bundled_inventory()
	if not FileAccess.file_exists(inventory_path(version_code)):
		return {"files": [], "deleted": []}
	var parsed: Variant = JSON.parse_string(
		FileAccess.get_file_as_string(inventory_path(version_code)))
	return parsed if parsed is Dictionary else {"files": [], "deleted": []}


static func is_deleted(path: String, inventory: Dictionary) -> bool:
	return path in inventory.get("deleted", [])


# --- Resumable download state ----------------------------------------------
## staging/download.json pins a .part file to one signed pack (vc+hash+size)
## so an interrupted download resumes only against the same manifest.
static func download_state_path() -> String:
	return UPDATES_DIR.path_join("staging/download.json")


static func save_download_state(info: Dictionary) -> bool:
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(
		download_state_path().get_base_dir()))
	var f := FileAccess.open(download_state_path(), FileAccess.WRITE)
	if f == null:
		return false
	f.store_string(JSON.stringify(info))
	f.close()
	return true


static func load_download_state() -> Dictionary:
	if not FileAccess.file_exists(download_state_path()):
		return {}
	var parsed: Variant = JSON.parse_string(
		FileAccess.get_file_as_string(download_state_path()))
	return parsed if parsed is Dictionary else {}


static func clear_download_state() -> void:
	if FileAccess.file_exists(download_state_path()):
		DirAccess.remove_absolute(
			ProjectSettings.globalize_path(download_state_path()))


static func part_matches(info: Dictionary, vc: int, sha256: String,
		size_bytes: int, channel: String) -> bool:
	return int(info.get("version_code", 0)) == vc \
			and String(info.get("sha256", "")).to_lower() == sha256.to_lower() \
			and int(info.get("size_bytes", 0)) == size_bytes \
			and String(info.get("channel", "")) == channel


# --- Metered / storage gate (spec §7c) -------------------------------------
## connection: "wifi" | "metered" | "unknown" (platform layer supplies it;
## Godot has no reliable metered API, so unknown warns only when huge).
## free_bytes < 0 = unknown. Required covers remaining download + a full
## segment file (range-ignored worst case) + margin; previous pack stays.
static func download_gate(size_bytes: int, connection: String,
		metered_consent: bool, free_bytes: int,
		part_size: int = 0) -> Dictionary:
	var remaining := maxi(size_bytes - part_size, 0)
	var required := remaining + size_bytes + STORAGE_MARGIN_BYTES
	if part_size >= size_bytes and size_bytes > 0:
		required = STORAGE_MARGIN_BYTES
	if free_bytes >= 0 and free_bytes < required:
		return {"action": "blocked_storage", "required_bytes": required,
			"reason": "not enough free space: need %s, have %s"
				% [format_bytes(required), format_bytes(free_bytes)]}
	if not metered_consent and remaining > 0 and (
			(connection == "metered" and remaining > METERED_WARN_BYTES)
			or (connection == "unknown" and remaining > UNKNOWN_WARN_BYTES)):
		return {"action": "warn_metered", "required_bytes": required,
			"reason": "%s download on %s connection"
				% [format_bytes(remaining), connection]}
	return {"action": "proceed", "required_bytes": required, "reason": ""}


# --- Repair / verify install (spec §7c) ------------------------------------
## Pure plan: inventory files vs actual hashes {path: sha256}. Missing or
## mismatched files are the re-download set (bytes = their target size).
static func repair_plan(files: Array, actual_hashes: Dictionary) -> Dictionary:
	var missing: Array = []
	var mismatched: Array = []
	var bytes := 0
	for e in files:
		var path := String(e.get("path", ""))
		if not actual_hashes.has(path):
			missing.append(path)
			bytes += int(e.get("size", 0))
		elif String(actual_hashes[path]).to_lower() \
				!= String(e.get("sha256", "")).to_lower():
			mismatched.append(path)
			bytes += int(e.get("size", 0))
	missing.sort()
	mismatched.sort()
	return {"ok": missing.is_empty() and mismatched.is_empty(),
		"missing": missing, "mismatched": mismatched,
		"redownload_bytes": bytes, "checked": files.size()}


# --- Telemetry (spec §7c) ----------------------------------------------------
## Minimal, no personal data: kind, patch id, version, channel, result,
## bytes, error code, install id (random), timestamp. Queued locally as
## JSON lines (capped); sent only if an endpoint is configured.
static func patch_id(manifest: Dictionary) -> String:
	var pid := String(manifest.get("patch_id", ""))
	if not pid.is_empty():
		return pid
	var sha := String(manifest.get("pck", {}).get("sha256", ""))
	return "%s-%d-%s" % [String(manifest.get("channel", CHANNEL)),
		int(manifest.get("version_code", 0)), sha.substr(0, 8)]


static func telemetry_event(kind: String, manifest: Dictionary,
		state: Dictionary, result: String = "", bytes: int = 0,
		error_code: String = "", now: int = -1) -> Dictionary:
	if now < 0:
		now = int(Time.get_unix_time_from_system())
	return {"kind": kind, "patch_id": patch_id(manifest),
		"version_code": int(manifest.get("version_code", 0)),
		"active_version_code": int(state.get("active", 0)),
		"channel": String(manifest.get("channel",
			state.get("channel", CHANNEL))),
		"result": result, "bytes": bytes, "error_code": error_code,
		"install_id": String(state.get("install_id", "")), "ts": now}


static func telemetry_path() -> String:
	return UPDATES_DIR.path_join("telemetry.jsonl")


static func append_telemetry(event: Dictionary) -> bool:
	DirAccess.make_dir_recursive_absolute(
		ProjectSettings.globalize_path(UPDATES_DIR))
	var lines: Array = []
	if FileAccess.file_exists(telemetry_path()):
		for line in FileAccess.get_file_as_string(telemetry_path()).split("\n"):
			if not line.strip_edges().is_empty():
				lines.append(line)
	lines.append(JSON.stringify(event))
	while lines.size() > TELEMETRY_MAX_EVENTS:
		lines.pop_front()
	var f := FileAccess.open(telemetry_path(), FileAccess.WRITE)
	if f == null:
		return false
	f.store_string("\n".join(PackedStringArray(lines)) + "\n")
	f.close()
	return true


static func load_telemetry_queue() -> Array:
	var out: Array = []
	if not FileAccess.file_exists(telemetry_path()):
		return out
	for line in FileAccess.get_file_as_string(telemetry_path()).split("\n"):
		if line.strip_edges().is_empty():
			continue
		var parsed: Variant = JSON.parse_string(line)
		if parsed is Dictionary:
			out.append(parsed)
	return out


static func clear_telemetry_queue() -> void:
	if FileAccess.file_exists(telemetry_path()):
		DirAccess.remove_absolute(
			ProjectSettings.globalize_path(telemetry_path()))
