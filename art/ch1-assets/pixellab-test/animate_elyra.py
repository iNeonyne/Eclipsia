#!/usr/bin/env python3
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mcp_client import init, call_tool

CHAR = "217fda9c-27e4-42fb-9b14-152c62f34453"
DIRS = ["south","south-east","east","north-east","north","north-west","west","south-west"]
ANIMS = [("walk", "walking"), ("idle", "idle breathing")]
STATE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "animate_state.json")

state = {}
if os.path.exists(STATE_PATH):
    state = json.load(open(STATE_PATH))

def save():
    json.dump(state, open(STATE_PATH, "w"), indent=2)

def find_group(anim_name):
    txt = call_tool("get_character", {"character_id": CHAR, "include_preview": False})
    # look for group id near animation name
    for m in re.finditer(r"\[group:\s*([0-9a-f-]{36})\]", txt):
        window = txt[max(0, m.start()-300):m.end()+100].lower()
        if anim_name in window:
            return m.group(1), txt
    m = re.search(r"group:\s*([0-9a-f-]{36})", txt)
    return (m.group(1) if m else None), txt

init()
for anim_name, template_action in ANIMS:
    entry = state.setdefault(anim_name, {"group_id": None, "done": []})
    for d in DIRS:
        if d in entry["done"]:
            print(f"skip {anim_name} {d}", flush=True)
            continue
        args = {
            "character_id": CHAR,
            "template_action": template_action,
            "mode": "pixminimax",
            "directions": [d],
            "animation_name": anim_name,
        }
        if entry["group_id"]:
            args["animation_group_id"] = entry["group_id"]
        print(f"animate {anim_name} {d} ...", flush=True)
        out = call_tool("animate_character", args)
        print(out[:1500], flush=True)
        if "error" in out.lower()[:200] or "refus" in out.lower():
            save(); sys.exit(f"animate failed {anim_name} {d}")
        wait = call_tool("wait_for_jobs", {"timeout_seconds": 300, "min_finished": 1})
        print(wait[:800], flush=True)
        if "failed" in wait.lower():
            save(); sys.exit(f"job failed {anim_name} {d}: {wait[:500]}")
        entry["done"].append(d)
        if not entry["group_id"]:
            gid, _ = find_group(anim_name)
            entry["group_id"] = gid
            print("group_id:", gid, flush=True)
        save()
print("ALL DONE", json.dumps(state))
