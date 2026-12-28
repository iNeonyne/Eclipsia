#!/usr/bin/env python3
"""Cycle4 static validation: merge-patch-cycle4.patch vs current tree.
Read-only: applies the patch only to a /tmp copy of the 4 files.
Run: python3 test_cycle4_patch.py  (exit 0 = PASS)"""
import pathlib, re, shutil, subprocess, sys, tempfile

H = pathlib.Path.home()
P = H / "workspace/Eclipsia-Godot"
PREP = H / "workspace/your_files/npc-integration-prep"
DET = H / "workspace/your_files/npc-detailed-ch1"
fails = []
def ok(cond, msg):
    print(("  ok: " if cond else "FAIL: ") + msg)
    if not cond: fails.append(msg)

files = ["scripts/world/npc_staging.gd", "scripts/world/npc_sprite_layer.gd",
         "scripts/main_3d.gd", "tests/gdscript/test_cycle8_integrator.gd"]
with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td)
    for f in files:
        src = PREP / "npc_sprite_layer.gd" if f.endswith("npc_sprite_layer.gd") else P / f
        (td / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(src, td / f)
    r = subprocess.run(["git", "apply", "--check", str(PREP / "merge-patch-cycle4.patch")],
                       cwd=td, capture_output=True, text=True)
    ok(r.returncode == 0, "git apply --check cycle4 patch " + r.stderr.strip())
    subprocess.run(["git", "apply", str(PREP / "merge-patch-cycle4.patch")], cwd=td, check=True)
    patched = {f: (td / f).read_text() for f in files}

staging, layer, main, cycle8 = (patched[f] for f in files)
ok(staging.count('"villager_woman": Vector3(1.7, 0, 1.2)') == 1, "woman re-staged to well")
ok(staging.count('"villager_child": Vector3(2.5, 0, 1.9)') == 1, "child re-staged to well")
ok("const DETAILED_STAGED" in staging, "DETAILED_STAGED present")
for i in ["shrine_keeper","guard_captain","innkeeper","scout_cartographer","smith","messenger_boy"]:
    ok(f'"{i}": Vector3(' in staging, f"detailed staged {i}")
    ok(f"res://assets/npc_detailed_ch1/spriteframes_y368/npc_{i}_spriteframes.tres" in layer,
       f"layer path {i}")
    tres = DET / f"spriteframes_y368/npc_{i}_spriteframes.tres"
    anims = re.findall(r'"name": &"([^"]+)"', tres.read_text())
    need = ["idle","talk"] + [f"idle_{d}" for d in ["s","se","e","ne","n","nw","w","sw"]]
    ok(all(a in anims for a in need), f"tres anims idle/talk/idle_<dir> {i}")
    ext = re.findall(r'path="([^"]+)"', tres.read_text())
    ok(all((DET / e.removeprefix("res://assets/npc_detailed_ch1/")).exists() for e in ext),
       f"tres ext_resources resolve {i} ({len(ext)})")
ok('"figure_px": 336' in layer and '"figure_px": 348' not in layer, "maren figure_px 336 (refit)")
ok(layer.count('"enabled": true') == 14, "14 enabled rows (3 cast + 5 kit-only + 6 detailed)")
ok("static func _is_staged" in layer and "static func _ground" in layer, "_is_staged/_ground helpers")
ok("NpcStaging.STAGED[id]" in layer, "STAGED read only inside _ground")
ok(layer.count("NpcStaging.STAGED[id]") == 1, "no direct STAGED[id] outside _ground")
ok("const NPC_CELL_M := 2.9" in main, "main NPC_CELL_M const")
ok("_npc_sprites.bind(npcs, NPC_CELL_M)" in main, "main bind hook")
ok("_npc_sprites.set_talking(speaker)" in main, "main talk forward")
ok('_npc_sprites.set_talking("")' in main, "main talk clear on finish")
ok("DETAILED_STAGED" in cycle8, "cycle8 keep-clear covers detailed")
# cast frames in tree are 256 wide now
for i in ["alba","nia","maren"]:
    t = (P / f"assets/characters/cast_ch1/{i}_spriteframes.tres").read_text()
    ok("region = Rect2(0, 0, 256, 384)" in t, f"cast {i} cell 256x384 in tree")
print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
