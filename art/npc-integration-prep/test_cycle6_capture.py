#!/usr/bin/env python3
"""Cycle6: capture protocol/script consistency + patch still validated.

Read-only vs project. Asserts the capture pack (script + protocol)
matches the cycle5 A/B arithmetic, covers all 9 bound NPCs + kit
neighbours, only uses post-apply names that the cycle5 patch
actually creates, and that the patch still applies to the current
tree. Capture itself NOT RUN (post-apply, integrator).
Run: python3 test_cycle6_capture.py"""
import pathlib, re, shutil, subprocess, tempfile

H = pathlib.Path.home()
P = H / "workspace/Eclipsia-Godot"
PREP = H / "workspace/your_files/npc-integration-prep"
fails = []
def ok(cond, msg):
    print(("  ok: " if cond else "FAIL: ") + msg)
    if not cond: fails.append(msg)

script = (PREP / "capture_npc_ab_cycle6.gd").read_text()
proto = (PREP / "CAPTURE-PROTOCOL-CYCLE6.md").read_text()

# --- patch still applies to current tree (keep-validated) ---
files = ["scripts/world/npc_staging.gd", "scripts/world/npc_sprite_layer.gd",
         "scripts/main_3d.gd", "tests/gdscript/test_cycle8_integrator.gd"]
with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td)
    for f in files:
        src = PREP / "npc_sprite_layer.gd" if f.endswith("npc_sprite_layer.gd") else P / f
        (td / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(src, td / f)
    r = subprocess.run(["git", "apply", "--check",
                        str(PREP / "merge-patch-cycle5.patch")],
                       cwd=td, capture_output=True, text=True)
    ok(r.returncode == 0, "git apply --check cycle5 patch vs current tree")
    subprocess.run(["git", "apply", str(PREP / "merge-patch-cycle5.patch")],
                   cwd=td, check=True)
    patched_main = (td / "scripts/main_3d.gd").read_text()
    patched_layer = (td / "scripts/world/npc_sprite_layer.gd").read_text()

# --- script only relies on names the patch/tree really provide ---
ok('_npc_sprites.name = "NpcSpriteLayer"' in patched_main,
   "patch creates node NpcSpriteLayer (script lookup)")
ok('npcs.name = "NpcStaging"' in (P / "scripts/main_3d.gd").read_text(),
   "tree creates node NpcStaging (script lookup)")
for fn in ["func bind(", "func unbind_all(", "func bound_ids(",
           "func set_talking(", "func tick(", "var manual_mode"]:
    ok(fn in patched_layer, f"patched layer provides {fn.strip()}")
ctrl = (P / "scripts/hd2d/elyra_hd2d_controller.gd").read_text()
ok('"ElyraBillboard"' in ctrl, "ElyraBillboard node exists")
# Cycle7 re-derivation: 640x1024 canvas replaced by 256x384 cell;
# cycle6 capture parity formula is superseded by cycle7 script.
ok("const CELL := Vector2i(256, 384)" in ctrl,
   "Elyra cell 256x384 (cycle7; cycle6 parity superseded)")
ok("var elyra_hd2d" in (P / "scripts/main_3d.gd").read_text(),
   "main.elyra_hd2d member (script parity retune)")

# --- A/B cells + Elyra parity arithmetic matches cycle5 pack ---
ok("const CELLS := [1.8, 2.07, 2.9]" in script, "cells 1.8/2.07/2.9")
for cell, disp in [(1.8, 1.687), (2.07, 1.940), (2.9, 2.717)]:
    got = 349.0 * cell / 384.0 / 0.97
    ok(abs(got - disp) < 0.001, f"parity cell {cell} -> display {disp} ({got:.3f})")
    ok(f"{disp:.3f}" in proto, f"protocol lists parity {disp:.3f}")
ok("EXPECTED_BOUND := 9" in script, "script asserts 9 bound per cell")
ok("bind\", staging, 2.07" in script, "script restores provisional 2.07 bind")
ok("is_equal_approx(cam.size, 9.0)" in script, "script aborts if ortho != 9")

# --- shot list covers bound ids' vignettes + kit neighbours ---
shots = re.findall(r'\["(\w+)", Vector3\(([-\d.]+), 0, ([-\d.]+)\)\]', script)
ok(len(shots) == 8, f"8 framings ({[s[0] for s in shots]})")
for name, x, z in shots:
    ok(name in proto, f"protocol documents shot {name}")
# each bound NPC within ortho-9 half-span (~6m) of some rig point
bound_pos = {"alba": (1.8, -6.8), "nia": (-3, -4), "maren": (-4.2, -4.6),
             "shrine_keeper": (-10.8, -3.6), "guard_captain": (11, 5.2),
             "innkeeper": (5.2, 2.2), "scout_cartographer": (10.8, 7.8),
             "smith": (-6.4, -1.6), "messenger_boy": (2.2, 8.6)}
rigs = [(float(x), float(z)) for _, x, z in shots]
for npc, (nx, nz) in bound_pos.items():
    d = min(((nx - rx) ** 2 + (nz - rz) ** 2) ** 0.5 for rx, rz in rigs)
    ok(d <= 6.0, f"{npc} within {d:.1f}m of a rig point")
ok('set_talking", "nia"' in script, "talk shot drives nia")

# --- disjoint: nothing applied, protocol says NOT RUN ---
ok("NpcSpriteLayer" not in (P / "scripts/main_3d.gd").read_text(),
   "patch NOT applied to tree (disjoint)")
ok(not (P / "tools/capture_npc_ab_cycle6.gd").exists(),
   "capture script not copied into project (integrator step)")
ok("NOT RUN" in proto and "NOT RUN" in script, "capture labelled NOT RUN")

print("FAILURES:", fails if fails else "none")
raise SystemExit(1 if fails else 0)
