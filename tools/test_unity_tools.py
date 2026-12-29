#!/usr/bin/env python3
"""Tests for unity_guard / bridge_client / engine_slot (stdlib only)."""
import json
import socket
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import bridge_client  # noqa: E402
import unity_guard  # noqa: E402


def test_guard():
    with tempfile.TemporaryDirectory() as d:
        bad = Path(d) / "Bad.cs"
        bad.write_text("var x = FindObjectsOfType<Enemy>();\n"
                       "// FindObjectsOfType in comment is fine\n"
                       "var y = Resources.Load(\"a\");\n")
        f = unity_guard.check(bad)
        levels = [lvl for _ln, lvl, _m in f]
        assert levels == ["error", "warn"], f
        yaml = Path(d) / "Town.unity"
        yaml.write_text("%YAML\n")
        assert unity_guard.check(yaml)[0][1] == "error"
        clean = Path(d) / "Clean.cs"
        clean.write_text("var x = FindObjectsByType<Enemy>(FindObjectsSortMode.None);\n")
        assert unity_guard.check(clean) == []
    print("guard PASS")


def test_bridge():
    srv = socket.socket()
    srv.bind(("127.0.0.1", 0))
    port = srv.getsockname()[1]
    srv.listen(1)

    def serve():
        conn, _ = srv.accept()
        req = json.loads(conn.recv(65536).decode())
        assert req["cmd"] == "get_state"
        conn.sendall(b'{"id":1,"ok":true,"result":{"hp":42}}\n')
        conn.close()
        srv.close()

    threading.Thread(target=serve, daemon=True).start()
    reply = bridge_client.call("get_state", {}, port=port)
    assert reply["ok"] and reply["result"]["hp"] == 42, reply
    # non-localhost refused by CLI
    r = subprocess.run([sys.executable, str(HERE / "bridge_client.py"),
                        "--host", "8.8.8.8", "ping"],
                       capture_output=True, text=True)
    assert r.returncode == 2, r
    print("bridge PASS")


def test_slot():
    with tempfile.TemporaryDirectory() as d:
        env = {"ENGINE_SLOT_MAX": "1", "ENGINE_SLOT_DIR": d,
               "ENGINE_SLOT_WAIT": "1", "PATH": "/usr/bin:/bin"}
        ok = subprocess.run(["bash", str(HERE / "engine_slot.sh"),
                             "run", "lane-a", "--", "true"],
                            env=env, capture_output=True, text=True)
        assert ok.returncode == 0, ok
        assert not list(Path(d).iterdir()), "slot not released"
    print("slot PASS")


if __name__ == "__main__":
    test_guard()
    test_bridge()
    test_slot()
    print("ALL PASS")
