#!/usr/bin/env python3
"""Eclipsia game-bridge client: one JSON object per line over TCP.

Original Eclipsia tool, protocol idea adapted from
Danm72/ai-gamedev-kit (MIT, https://github.com/Danm72/ai-gamedev-kit);
no code copied. Server side is a dev-only Unity component spec'd in
Playbook 146 s6A; it must be stripped from release/Play builds.

Usage:
  bridge_client.py [--host 127.0.0.1] [--port 47800] ping
  bridge_client.py get_state
  bridge_client.py screenshot '{"path":"/tmp/shot.png"}'
  bridge_client.py sim_input '{"action":"dash"}'
Prints the JSON reply; exit 0 if reply ok:true, 1 otherwise, 2 usage.
Localhost only by default: never expose the bridge on a network.
"""
import json
import socket
import sys


def call(cmd, args=None, host="127.0.0.1", port=47800, timeout=10.0):
    req = {"id": 1, "cmd": cmd, "args": args or {}}
    with socket.create_connection((host, port), timeout=timeout) as s:
        s.sendall((json.dumps(req) + "\n").encode())
        buf = b""
        while not buf.endswith(b"\n"):
            chunk = s.recv(65536)
            if not chunk:
                break
            buf += chunk
    return json.loads(buf.decode() or "{}")


def main(argv):
    host, port, rest = "127.0.0.1", 47800, []
    it = iter(argv)
    for a in it:
        if a == "--host":
            host = next(it, host)
        elif a == "--port":
            port = int(next(it, port))
        else:
            rest.append(a)
    if host not in ("127.0.0.1", "localhost", "::1"):
        print("refusing non-localhost bridge host", file=sys.stderr)
        return 2
    if not rest:
        print(__doc__)
        return 2
    args = json.loads(rest[1]) if len(rest) > 1 else {}
    try:
        reply = call(rest[0], args, host, port)
    except (OSError, ValueError) as e:
        print(json.dumps({"ok": False, "error": str(e)}))
        return 1
    print(json.dumps(reply))
    return 0 if reply.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
