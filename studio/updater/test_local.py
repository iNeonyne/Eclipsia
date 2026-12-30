#!/usr/bin/env python3
"""Full local updater test: Python sign/verify + GDScript client cross-check
+ real PCK mount + local HTTP download staging. Throwaway RSA-3072 key in
/tmp only, deleted after. Nothing published, no real key touched.

Run: python3 studio/updater/test_local.py   (exit 0 = all PASS)
Env: BLAZIUM=/path/to/blazium (default ~/workspace/tools/bin/blazium)
"""
import copy
import functools
import http.server
import json
import os
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

HERE = Path(__file__).parent
REPO = HERE.parent.parent
sys.path.insert(0, str(HERE))
from updater import sha256_file, sign  # noqa: E402
from test_updater import manifest  # noqa: E402


def run_blazium(fixture: Path, phase: str) -> int:
    blazium = os.environ.get(
        "BLAZIUM", str(Path.home() / "workspace/tools/bin/blazium"))
    r = subprocess.run(
        [blazium, "--headless", "--path", str(REPO / "game3d"),
         "--script", str(HERE / "test_client.gd"), "--", str(fixture), phase],
        capture_output=True, text=True, timeout=180)
    print(r.stdout)
    if r.returncode != 0:
        print(r.stderr[-3000:])
    return r.returncode


def main() -> int:
    failures = 0
    # 1) Python reference tests (9 cases).
    r = subprocess.run([sys.executable, str(HERE / "test_updater.py")],
                       capture_output=True, text=True)
    print(r.stdout)
    failures += r.returncode != 0

    with tempfile.TemporaryDirectory(prefix="eclipsia-updater-local-") as td:
        d = Path(td)
        priv, pub = d / "private.pem", d / "public.pem"
        subprocess.run(["openssl", "genrsa", "-out", str(priv), "3072"],
                       check=True, capture_output=True)
        subprocess.run(["openssl", "rsa", "-in", str(priv), "-pubout",
                        "-out", str(pub)], check=True, capture_output=True)
        pck = d / "preview.2.pck"
        pck.write_bytes(b"GDPC-fake-pck-content" * 4096)
        env = sign(manifest(pck), priv, "test-key-1")
        tampered = d / "tampered.pck"
        data = bytearray(pck.read_bytes()); data[100] ^= 0xFF
        tampered.write_bytes(bytes(data))
        forged = copy.deepcopy(env)
        forged["manifest"]["pck"]["sha256"] = sha256_file(tampered)
        wrong_key = copy.deepcopy(env)
        wrong_key["signature"]["key_id"] = "attacker-key"
        fixtures = {
            "good.json": env, "forged.json": forged,
            "unsigned.json": {"manifest": env["manifest"]},
            "wrongkey.json": wrong_key,
            "highbase.json": sign(manifest(pck, min_base=5), priv, "test-key-1"),
            "replay.json": sign(manifest(pck, version_code=1), priv, "test-key-1"),
            "channel.json": sign(manifest(pck, channel="stable"), priv, "test-key-1"),
        }
        for name, obj in fixtures.items():
            (d / name).write_text(json.dumps(obj))

        # 2) GDScript client phase 1 (verify/rollback/create real PCK).
        failures += run_blazium(d, "1") != 0

        # 3) Sign the real PCK manifest in Python, GDScript verifies+mounts.
        req = json.loads((d / "real_request.json").read_text())
        real_manifest = manifest(d / "real.pck")
        real_manifest["pck"].update(req)
        (d / "real.json").write_text(
            json.dumps(sign(real_manifest, priv, "test-key-1")))
        failures += run_blazium(d, "2") != 0

        # 4) Local HTTP serving of manifest+pack (download path transport).
        handler = functools.partial(
            http.server.SimpleHTTPRequestHandler, directory=str(d))
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        import urllib.request
        port = server.server_address[1]
        body = urllib.request.urlopen(
            f"http://127.0.0.1:{port}/real.json", timeout=10).read()
        ok = json.loads(body)["manifest"]["version_code"] == 2
        print(f"{'PASS' if ok else 'FAIL'}  local HTTP manifest fetch")
        failures += not ok
        server.shutdown()

    print(f"\n{'ALL PASS' if failures == 0 else f'{failures} FAILING STAGE(S)'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
