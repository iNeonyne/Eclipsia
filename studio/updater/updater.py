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
import tempfile
from pathlib import Path

SCHEMA = 1
ALG = "RS256"  # RSA PKCS#1 v1.5 + SHA-256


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
           installed_version_code: int) -> dict:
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
    if manifest.get("schema") != SCHEMA:
        raise Reject(f"unknown manifest schema: {manifest.get('schema')!r}")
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
    if pck_path.stat().st_size != manifest["pck"]["size_bytes"]:
        raise Reject("PCK size mismatch")
    if sha256_file(pck_path) != manifest["pck"]["sha256"]:
        raise Reject("PCK sha256 mismatch (corrupt or tampered download)")
    return manifest


if __name__ == "__main__":
    print(__doc__)
    sys.exit(0)
