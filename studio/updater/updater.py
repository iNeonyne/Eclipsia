#!/usr/bin/env python3
"""Eclipsia signed-PCK updater prototype (spec: studio/SIGNED-UPDATER.md).

Release-side sign + client-side verify logic, stdlib only. RSA PKCS#1 v1.5
with SHA-256 ("RS256") via the openssl CLI, chosen because Blazium/Godot's
built-in Crypto class verifies exactly this scheme in GDScript with no
GDExtension. The game client re-implements verify() in GDScript; this file
is the reference implementation and the release tool.

NEVER commit a private key. Keys live outside the repo (see spec §9);
tests generate throwaway keys in /tmp.
"""
import base64
import hashlib
import json
import subprocess
import sys
import time
import tempfile
from pathlib import Path

SCHEMA = 1
SCHEMAS = (1, 2)  # 2 = delta (files/deleted inventory, delta.py)
ALG = "RS256"  # RSA PKCS#1 v1.5 + SHA-256
CHANNELS = ("internal", "beta", "preview", "stable")
# Operational gaps (spec §7c), mirrored in update_client.gd.
EXPIRY_GRACE_SEC = 14 * 24 * 3600
METERED_WARN_BYTES = 50 * 1024 * 1024
UNKNOWN_WARN_BYTES = 200 * 1024 * 1024
STORAGE_MARGIN_BYTES = 5 * 1024 * 1024


def canonical(manifest: dict) -> bytes:
    """Bytes that get signed: manifest JSON, sorted keys, compact, UTF-8."""
    return json.dumps(manifest, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _openssl(args: list, data: bytes) -> subprocess.CompletedProcess:
    return subprocess.run(["openssl", *args], input=data,
                          capture_output=True)


def sign(manifest: dict, private_key_pem: Path, key_id: str) -> dict:
    """Return the envelope {manifest, signature} ready to publish."""
    with tempfile.NamedTemporaryFile(delete=False) as tf:
        sig_path = tf.name
    try:
        r = _openssl(["dgst", "-sha256", "-sign", str(private_key_pem),
                      "-out", sig_path], canonical(manifest))
        if r.returncode != 0:
            raise RuntimeError(f"openssl sign failed: {r.stderr.decode()}")
        sig = Path(sig_path).read_bytes()
    finally:
        Path(sig_path).unlink(missing_ok=True)
    return {
        "manifest": manifest,
        "signature": {
            "alg": ALG,
            "key_id": key_id,
            "value": base64.b64encode(sig).decode("ascii"),
        },
    }


class Reject(Exception):
    """Update must not be loaded. Message is the player/log reason."""


def verify(envelope: dict, pck_path: Path, trusted_keys: dict,
           base_version_code: int, channel: str,
           installed_version_code: int, pack_key: str = "pck") -> dict:
    """Verify before load. Returns manifest on success, raises Reject.

    trusted_keys: {key_id: public_key_pem_path} pinned in the base APK.
    Order matters: signature first (nothing in the manifest is trusted
    until it passes), then semantics, then the PCK hash.
    """
    sig = envelope.get("signature") or {}
    manifest = envelope.get("manifest")
    if not manifest or not sig.get("value"):
        raise Reject("unsigned manifest rejected")
    if sig.get("alg") != ALG:
        raise Reject(f"unsupported signature alg: {sig.get('alg')!r}")
    pub = trusted_keys.get(sig.get("key_id"))
    if pub is None:
        raise Reject(f"untrusted key_id: {sig.get('key_id')!r}")
    try:
        sig_bytes = base64.b64decode(sig["value"], validate=True)
    except Exception:
        raise Reject("signature is not valid base64")
    with tempfile.NamedTemporaryFile(delete=False) as tf:
        tf.write(sig_bytes)
        sig_path = tf.name
    try:
        r = _openssl(["dgst", "-sha256", "-verify", str(pub),
                      "-signature", sig_path], canonical(manifest))
    finally:
        Path(sig_path).unlink(missing_ok=True)
    if r.returncode != 0:
        raise Reject("signature verification FAILED")

    # Manifest is authentic from here on; check it applies to this install.
    if manifest.get("schema") not in SCHEMAS:
        raise Reject(f"unknown manifest schema: {manifest.get('schema')!r}")
    if manifest.get("schema") == 2:
        files, deleted = manifest.get("files"), manifest.get("deleted")
        if not isinstance(files, list) or not isinstance(deleted, list) or \
                any(not isinstance(e, dict) or not e.get("path") or
                    len(str(e.get("sha256", ""))) != 64 for e in files) or \
                any(not isinstance(x, str) for x in deleted):
            raise Reject("schema 2 manifest missing/invalid files/deleted")
    if manifest.get("channel") not in CHANNELS:
        raise Reject(f"unknown channel: {manifest.get('channel')!r}")
    if not isinstance(manifest.get("mandatory", False), bool):
        raise Reject("mandatory must be a bool")
    if "expires_at" in manifest and int(manifest["expires_at"]) <= 0:
        raise Reject("invalid expires_at")
    if "rollout_percent" in manifest and not (
            0 <= int(manifest["rollout_percent"]) <= 100):
        raise Reject("invalid rollout_percent")
    if "halted" in manifest and not isinstance(manifest["halted"], bool):
        raise Reject("halted must be a bool")
    if "blacklisted_version_codes" in manifest and not isinstance(
            manifest["blacklisted_version_codes"], list):
        raise Reject("blacklisted_version_codes must be an array")
    if manifest.get("channel") != channel:
        raise Reject(f"channel mismatch: {manifest.get('channel')!r} != {channel!r}")
    if base_version_code < manifest["min_base_version_code"]:
        raise Reject(
            f"base APK too old: {base_version_code} < "
            f"min_base {manifest['min_base_version_code']} (full APK update required)")
    if manifest["version_code"] <= installed_version_code:
        raise Reject(
            f"not newer: {manifest['version_code']} <= installed "
            f"{installed_version_code} (downgrade/replay rejected)")
    if pck_path.stat().st_size != manifest[pack_key]["size_bytes"]:
        raise Reject("PCK size mismatch")
    if sha256_file(pck_path) != manifest[pack_key]["sha256"]:
        raise Reject("PCK sha256 mismatch (corrupt or tampered download)")
    return manifest


def manifest_freshness(manifest: dict, now: int = -1) -> str:
    """fresh <= expires_at < stale <= +grace < expired; none = legacy."""
    if "expires_at" not in manifest:
        return "none"
    if now < 0:
        now = int(time.time())
    expires = int(manifest["expires_at"])
    if now <= expires:
        return "fresh"
    if now <= expires + EXPIRY_GRACE_SEC:
        return "stale"
    return "expired"


def rollout_bucket(install_id: str, version_code: int) -> int:
    """Stable cohort 0-99; same algorithm as UpdateClient.rollout_bucket."""
    d = hashlib.sha256(f"{install_id}:{version_code}".encode()).digest()
    return int.from_bytes(d[:4], "big") % 100


def is_halted(manifest: dict) -> bool:
    return manifest.get("halted") is True or \
        int(manifest.get("rollout_percent", 100)) <= 0


def offer_decision(manifest: dict, state: dict, now: int = -1) -> dict:
    vc = int(manifest.get("version_code", 0))
    freshness = manifest_freshness(manifest, now)
    bucket = rollout_bucket(str(state.get("install_id", "")), vc)
    base = {"offerable": False, "reason": "", "freshness": freshness,
            "bucket": bucket, "version_code": vc}
    if vc <= int(state.get("active", 0)):
        base["reason"] = "not newer"
    elif vc in state.get("blacklist", []):
        base["reason"] = "locally blacklisted (rolled back before)"
    elif vc in [int(b) for b in manifest.get("blacklisted_version_codes", [])]:
        base["reason"] = "signed blacklist (kill switch)"
    elif is_halted(manifest):
        base["reason"] = "halted (kill switch / rollout 0)"
    elif freshness == "expired":
        base["reason"] = "manifest expired beyond grace"
    elif bucket >= int(manifest.get("rollout_percent", 100)):
        base["reason"] = f"outside rollout cohort ({manifest.get('rollout_percent', 100)}%)"
    else:
        base["offerable"] = True
        base["reason"] = "offered" + (" (stale manifest)" if freshness == "stale" else "")
    return base


def update_requirement(manifest: dict, active_version_code: int,
                       now: int = -1) -> dict:
    """Forced-update decision; signed fields only (call after verify).
    Halted or stale/expired manifests can never force."""
    if manifest.get("version_code", 0) <= active_version_code:
        return {"forced": False, "reason": ""}
    if is_halted(manifest):
        return {"forced": False, "reason": "update halted (kill switch)"}
    if manifest_freshness(manifest, now) in ("stale", "expired"):
        return {"forced": False,
                "reason": "manifest stale/expired, cannot force"}
    if manifest.get("mandatory") is True:
        return {"forced": True, "reason": "mandatory update"}
    min_supported = int(manifest.get("min_supported_version_code", 0))
    if min_supported and active_version_code < min_supported:
        return {"forced": True, "reason":
                f"version {active_version_code} no longer supported "
                f"(min {min_supported})"}
    return {"forced": False, "reason": ""}


def resume_plan(part_size: int, total_size: int) -> dict:
    """Mirror of UpdateClient.resume_plan (Range resume)."""
    if total_size <= 0 or part_size < 0 or part_size > total_size:
        return {"action": "restart", "offset": 0, "range_header": ""}
    if part_size == total_size:
        return {"action": "complete", "offset": part_size, "range_header": ""}
    if part_size == 0:
        return {"action": "fresh", "offset": 0, "range_header": ""}
    return {"action": "resume", "offset": part_size,
            "range_header": f"Range: bytes={part_size}-"}


if __name__ == "__main__":
    print(__doc__)
    sys.exit(0)


def download_gate(size_bytes: int, connection: str, metered_consent: bool,
                  free_bytes: int, part_size: int = 0) -> dict:
    """Mirror of UpdateClient.download_gate (metered/storage)."""
    remaining = max(size_bytes - part_size, 0)
    required = remaining + size_bytes + STORAGE_MARGIN_BYTES
    if part_size >= size_bytes and size_bytes > 0:
        required = STORAGE_MARGIN_BYTES
    if 0 <= free_bytes < required:
        return {"action": "blocked_storage", "required_bytes": required,
                "reason": f"not enough free space: need {required}, have {free_bytes}"}
    if not metered_consent and remaining > 0 and (
            (connection == "metered" and remaining > METERED_WARN_BYTES)
            or (connection == "unknown" and remaining > UNKNOWN_WARN_BYTES)):
        return {"action": "warn_metered", "required_bytes": required,
                "reason": f"{remaining} download on {connection} connection"}
    return {"action": "proceed", "required_bytes": required, "reason": ""}


def repair_plan(files: list, actual_hashes: dict) -> dict:
    """Mirror of UpdateClient.repair_plan."""
    missing, mismatched, nbytes = [], [], 0
    for e in files:
        path = e.get("path", "")
        if path not in actual_hashes:
            missing.append(path)
            nbytes += int(e.get("size", 0))
        elif str(actual_hashes[path]).lower() != str(e.get("sha256", "")).lower():
            mismatched.append(path)
            nbytes += int(e.get("size", 0))
    return {"ok": not missing and not mismatched,
            "missing": sorted(missing), "mismatched": sorted(mismatched),
            "redownload_bytes": nbytes, "checked": len(files)}


def patch_id(manifest: dict) -> str:
    if manifest.get("patch_id"):
        return str(manifest["patch_id"])
    sha = str((manifest.get("pck") or {}).get("sha256", ""))
    return f"{manifest.get('channel', 'preview')}-{manifest.get('version_code', 0)}-{sha[:8]}"


def telemetry_event(kind: str, manifest: dict, state: dict,
                    result: str = "", nbytes: int = 0,
                    error_code: str = "", now: int = -1) -> dict:
    """Mirror of UpdateClient.telemetry_event; no personal data."""
    if now < 0:
        now = int(time.time())
    return {"kind": kind, "patch_id": patch_id(manifest),
            "version_code": int(manifest.get("version_code", 0)),
            "active_version_code": int(state.get("active", 0)),
            "channel": manifest.get("channel", state.get("channel", "preview")),
            "result": result, "bytes": nbytes, "error_code": error_code,
            "install_id": str(state.get("install_id", "")), "ts": now}
