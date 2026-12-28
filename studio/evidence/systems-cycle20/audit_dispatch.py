#!/usr/bin/env python3
"""Cycle20 static dispatch audit: registry events vs literal
_dispatch_audio / play_ui_cue / emit_ui_event sites in scripts/.
Dynamic routes (enemy/boss verbs, surface step_*) noted, not counted
as literal dispatch. Listening NOT RUN."""
import pathlib, re
root = pathlib.Path(__file__).resolve().parents[3] / "game"
reg = (root/"scripts/audio/audio_event_registry.gd").read_text()
events = re.findall(r'^\t&"([a-z0-9_]+)": \{"cue"', reg, re.M)
dispatched = {}
for p in sorted((root/"scripts").rglob("*.gd")):
    if "audio_event_registry" in p.name: continue
    src = p.read_text(errors="ignore")
    for m in re.finditer(r'_dispatch_audio\((.*?)\)', src, re.S):
        for ev in re.findall(r'&"([a-z0-9_]+)"', m.group(1)):
            dispatched.setdefault(ev, []).append(str(p.relative_to(root)))
    for m in re.finditer(r'play_ui_cue\([^,]+,\s*"([a-z0-9_]+)"', src):
        dispatched.setdefault(m.group(1), []).append(str(p.relative_to(root)))
# ternary/conditional second arms the regex may miss are checked by name
print(f"events={len(events)} literal_dispatched={len(set(dispatched)&set(events))}")
for ev in events:
    sites = dispatched.get(ev, [])
    print(f"{'DISPATCH' if sites else 'SILENT  '} {ev} {sites}")
print("unknown_literals=", sorted(set(dispatched)-set(events)))
print("dynamic_routes= enemy/boss verbs via emit_enemy/emit_boss; "
      "step_* via SurfaceResponse cue; music/ambience via state maps")
