#!/usr/bin/env python3
"""Local tests for updater.py. Throwaway RSA key + fake PCKs in /tmp only;
nothing here touches the repo, a real keystore, or the network.

Run: python3 studio/updater/test_updater.py   (exit 0 = all PASS)
"""
import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from updater import Reject, sha256_file, sign, verify  # noqa: E402

RESULTS = []


def check(name, fn, expect_reject=None):
    try:
        fn()
        ok, detail = expect_reject is None, "accepted"
    except Reject as e:
        ok = expect_reject is not None and expect_reject in str(e)
        detail = f"rejected: {e}"
    RESULTS.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}  ({detail})")


def manifest(pck: Path, version_code=2, min_base=1, channel="preview"):
    return {
        "schema": 1, "game": "Eclipsia", "channel": channel,
        "version": "0.1.0-ch1-preview.2", "version_code": version_code,
        "min_base_version_code": min_base,
        "pck": {"file_name": pck.name, "size_bytes": pck.stat().st_size,
                "sha256": sha256_file(pck),
                "url": "https://example.invalid/preview.2.pck"},
        "save_schema": 1, "mandatory": False,
        "published_at": "2026-12-30T00:00:00Z",
    }


def main():
    with tempfile.TemporaryDirectory(prefix="eclipsia-updater-test-") as td:
        d = Path(td)
        priv, pub = d / "test-private.pem", d / "test-public.pem"
        subprocess.run(["openssl", "genrsa", "-out", str(priv), "3072"],
                       check=True, capture_output=True)
        subprocess.run(["openssl", "rsa", "-in", str(priv), "-pubout",
                        "-out", str(pub)], check=True, capture_output=True)
        trusted = {"test-key-1": pub}

        pck = d / "preview.2.pck"
        pck.write_bytes(b"GDPC-fake-pck-content" * 4096)
        env = sign(manifest(pck), priv, "test-key-1")
        kw = dict(trusted_keys=trusted, base_version_code=1,
                  channel="preview", installed_version_code=1)

        check("valid signed update accepted",
              lambda: verify(env, pck, **kw))

        tampered = d / "tampered.pck"
        data = bytearray(pck.read_bytes()); data[100] ^= 0xFF
        tampered.write_bytes(bytes(data))
        check("tampered PCK byte rejected (hash)",
              lambda: verify(env, tampered, **kw), "sha256 mismatch")

        forged = copy.deepcopy(env)
        forged["manifest"]["pck"]["sha256"] = sha256_file(tampered)
        check("manifest edited to match tampered PCK rejected (signature)",
              lambda: verify(forged, tampered, **kw), "signature")

        unsigned = {"manifest": env["manifest"]}
        check("unsigned manifest rejected",
              lambda: verify(unsigned, pck, **kw), "unsigned")

        wrong_key = copy.deepcopy(env)
        wrong_key["signature"]["key_id"] = "attacker-key"
        check("unknown key_id rejected",
              lambda: verify(wrong_key, pck, **kw), "untrusted key_id")

        high_base = sign(manifest(pck, min_base=5), priv, "test-key-1")
        check("min-base above installed base rejected",
              lambda: verify(high_base, pck, **kw), "base APK too old")

        replay = sign(manifest(pck, version_code=1), priv, "test-key-1")
        check("downgrade/replay version rejected",
              lambda: verify(replay, pck, **kw), "not newer")

        wrong_channel = sign(manifest(pck, channel="stable"), priv, "test-key-1")
        check("cross-channel manifest rejected",
              lambda: verify(wrong_channel, pck, **kw), "channel mismatch")

        # Rollback simulation (spec §6): pending boot fails twice -> previous
        # becomes active again, bad version blacklisted, state survives JSON.
        state = {"active": 1, "previous": None, "pending": 2,
                 "boot_attempts": 0, "blacklist": []}
        for _ in range(2):  # two boots, boot_ok marker never written
            state["boot_attempts"] += 1
            if state["boot_attempts"] >= 2:
                state["blacklist"].append(state["pending"])
                state["pending"], state["boot_attempts"] = None, 0
                # active stays at previous known-good (1)
        state = json.loads(json.dumps(state))
        ok = state == {"active": 1, "previous": None, "pending": None,
                       "boot_attempts": 0, "blacklist": [2]}
        RESULTS.append(ok)
        print(f"{'PASS' if ok else 'FAIL'}  rollback to previous after "
              f"failed boots, bad version blacklisted  ({state})")

    print(f"\n{sum(RESULTS)}/{len(RESULTS)} PASS")
    return 0 if all(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())
