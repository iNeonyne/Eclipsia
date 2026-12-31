#!/usr/bin/env python3
"""Operational gaps: expiry/rollout/kill/telemetry/repair/metered/storage/
base inventory (python mirror of client, spec §7c)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from delta import diff_inventories
from updater import (EXPIRY_GRACE_SEC, download_gate, is_halted,
                     manifest_freshness, offer_decision, patch_id,
                     repair_plan, rollout_bucket, telemetry_event,
                     update_requirement)

fails = 0


def check(name, cond):
    global fails
    print(("PASS  " if cond else "FAIL  ") + name)
    fails += 0 if cond else 1


NOW = 1_800_000_000
state = {"active": 4, "blacklist": [], "install_id": "install-abc",
         "channel": "preview"}

# Expiry / freeze
check("no expiry = none", manifest_freshness({}, NOW) == "none")
check("fresh", manifest_freshness({"expires_at": NOW + 10}, NOW) == "fresh")
check("stale in grace",
      manifest_freshness({"expires_at": NOW - 10}, NOW) == "stale")
check("expired beyond grace", manifest_freshness(
    {"expires_at": NOW - EXPIRY_GRACE_SEC - 1}, NOW) == "expired")
check("stale cannot force", not update_requirement(
    {"version_code": 5, "mandatory": True, "expires_at": NOW - 10},
    4, NOW)["forced"])
check("fresh mandatory forces", update_requirement(
    {"version_code": 5, "mandatory": True, "expires_at": NOW + 10},
    4, NOW)["forced"])
check("expired not offered", not offer_decision(
    {"version_code": 5, "expires_at": NOW - EXPIRY_GRACE_SEC - 1},
    state, NOW)["offerable"])
check("stale still offered with warning", offer_decision(
    {"version_code": 5, "expires_at": NOW - 10}, state, NOW)["offerable"])

# Rollout cohort (bucket values cross-checked vs GDScript)
check("bucket abc/5 = 48", rollout_bucket("install-abc", 5) == 48)
check("bucket abc/6 = 82", rollout_bucket("install-abc", 6) == 82)
check("inside 50% rollout", offer_decision(
    {"version_code": 5, "rollout_percent": 50}, state, NOW)["offerable"])
check("outside 50% rollout", not offer_decision(
    {"version_code": 6, "rollout_percent": 50}, state, NOW)["offerable"])
check("100% rollout offered", offer_decision(
    {"version_code": 6, "rollout_percent": 100}, state, NOW)["offerable"])

# Kill switch
check("halted flag", is_halted({"halted": True}))
check("rollout 0 halted", is_halted({"rollout_percent": 0}))
check("halted not offered", not offer_decision(
    {"version_code": 5, "halted": True}, state, NOW)["offerable"])
check("halted cannot force", not update_requirement(
    {"version_code": 5, "mandatory": True, "halted": True}, 4, NOW)["forced"])
check("signed blacklist kills version", not offer_decision(
    {"version_code": 5, "blacklisted_version_codes": [5]},
    state, NOW)["offerable"])
check("signed blacklist spares other version", offer_decision(
    {"version_code": 6, "blacklisted_version_codes": [5]},
    state, NOW)["offerable"])

# Metered / storage gate
MB = 1024 * 1024
check("wifi proceeds", download_gate(80 * MB, "wifi", False, 10**12)["action"] == "proceed")
check("metered big warns", download_gate(80 * MB, "metered", False, 10**12)["action"] == "warn_metered")
check("metered consent proceeds", download_gate(80 * MB, "metered", True, 10**12)["action"] == "proceed")
check("metered small proceeds", download_gate(10 * MB, "metered", False, 10**12)["action"] == "proceed")
check("unknown huge warns", download_gate(300 * MB, "unknown", False, 10**12)["action"] == "warn_metered")
g = download_gate(80 * MB, "wifi", False, 10 * MB)
check("storage blocks", g["action"] == "blocked_storage"
      and g["required_bytes"] == 80 * MB + 80 * MB + 5 * MB)
check("resume needs less", download_gate(80 * MB, "wifi", False, 10**12,
      part_size=79 * MB)["required_bytes"] == 1 * MB + 80 * MB + 5 * MB)
check("unknown free space proceeds",
      download_gate(80 * MB, "wifi", False, -1)["action"] == "proceed")

# Repair plan
files = [{"path": "a.gd", "sha256": "aa" * 32, "size": 10},
         {"path": "b.glb", "sha256": "bb" * 32, "size": 20},
         {"path": "c.png", "sha256": "cc" * 32, "size": 30}]
plan = repair_plan(files, {"a.gd": "aa" * 32, "b.glb": "dd" * 32})
check("repair detects missing+mismatch", not plan["ok"]
      and plan["missing"] == ["c.png"] and plan["mismatched"] == ["b.glb"]
      and plan["redownload_bytes"] == 50 and plan["checked"] == 3)
check("repair clean install ok", repair_plan(
    files, {e["path"]: e["sha256"] for e in files})["ok"])

# Telemetry / patch id
m = {"version_code": 5, "channel": "preview",
     "pck": {"sha256": "abcdef0123456789"}}
check("patch id derived", patch_id(m) == "preview-5-abcdef01")
check("patch id explicit", patch_id({**m, "patch_id": "p-9"}) == "p-9")
ev = telemetry_event("download", m, state, "ok", 123, "", NOW)
check("telemetry event shape", ev["kind"] == "download"
      and ev["patch_id"] == "preview-5-abcdef01" and ev["bytes"] == 123
      and ev["install_id"] == "install-abc" and ev["ts"] == NOW
      and ev["active_version_code"] == 4)

# Bundled base inventory: exists, sane, first delta diffs against it
inv_path = Path(__file__).resolve().parents[2] / "game3d/base_inventory.json"
inv = json.loads(inv_path.read_text())
check("base inventory bundled vc0", inv["version_code"] == 0
      and len(inv["files"]) > 0
      and all(len(e["sha256"]) == 64 for e in inv["files"]))
d = diff_inventories(inv["files"], inv["files"])
check("first delta vs itself downloads nothing",
      d["download"] == [] and d["deleted"] == []
      and len(d["unchanged"]) == len(inv["files"]))

print("ALL PASS" if fails == 0 else f"{fails} FAIL")
sys.exit(1 if fails else 0)
