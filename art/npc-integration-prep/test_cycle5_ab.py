#!/usr/bin/env python3
"""Cycle5: patch-vs-moving-tree re-validation + cell-height A/B arithmetic.

Read-only vs project: applies merge-patch-cycle5.patch only to a /tmp
copy of its 4 target files. Anchor asserts double as drift alarms:
if the tree moves (ortho, door, kit heights, cast manifest, Elyra
controller, detailed counts), this fails and the A/B pack must be
re-derived, not just re-run. Run: python3 test_cycle5_ab.py"""
import json, pathlib, re, shutil, subprocess, sys, tempfile

H = pathlib.Path.home()
P = H / "workspace/Eclipsia-Godot"
PREP = H / "workspace/your_files/npc-integration-prep"
DET = H / "workspace/your_files/npc-detailed-ch1"
fails = []
def ok(cond, msg):
    print(("  ok: " if cond else "FAIL: ") + msg)
    if not cond: fails.append(msg)
def close(a, b, tol=0.005): return abs(a - b) <= tol

# --- patch applies to current tree copy (+ reverse) ---
files = ["scripts/world/npc_staging.gd", "scripts/world/npc_sprite_layer.gd",
         "scripts/main_3d.gd", "tests/gdscript/test_cycle8_integrator.gd"]
with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td)
    for f in files:
        src = PREP / "npc_sprite_layer.gd" if f.endswith("npc_sprite_layer.gd") else P / f
        (td / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(src, td / f)
    r = subprocess.run(["git", "apply", "--check", str(PREP / "merge-patch-cycle5.patch")],
                       cwd=td, capture_output=True, text=True)
    ok(r.returncode == 0, "git apply --check cycle5 patch vs current tree " + r.stderr.strip())
    subprocess.run(["git", "apply", str(PREP / "merge-patch-cycle5.patch")], cwd=td, check=True)
    patched = {f: (td / f).read_text() for f in files}
    r = subprocess.run(["git", "apply", "--check", "-R", str(PREP / "merge-patch-cycle5.patch")],
                       cwd=td, capture_output=True, text=True)
    ok(r.returncode == 0, "reverse-check cycle5 patch")
main = patched["scripts/main_3d.gd"]
ok("const NPC_CELL_M := 2.07" in main, "patched main NPC_CELL_M=2.07 provisional")
ok("NPC_CELL_M := 2.9" not in main, "no stale 2.9 cell default")
ok(main.count("NpcSpriteLayer.new()") == 1, "single layer hook")

# --- tree anchors the A/B rests on (drift alarms) ---
main_tree = (P / "scripts/main_3d.gd").read_text()
ok("const CAMERA_ORTHO_SIZE := 9.0" in main_tree, "ortho 9 lock in main")
ok("size = 9.0" in (P / "scenes/main.tscn").read_text(), "ortho 9 in main.tscn")
ok("NpcSpriteLayer" not in main_tree, "patch NOT applied to tree (disjoint)")
ok(not (P / "scripts/world/npc_sprite_layer.gd").exists(), "layer not in tree yet")
ok(not (P / "assets/npc_detailed_ch1").exists(), "detailed assets not in tree yet")
ctrl = (P / "scripts/hd2d/elyra_hd2d_controller.gd").read_text()
# Cycle7 re-derivation: controller retargeted 640x1024/2.9 ->
# 256x384 cell, display 2.07 (same cell/pivot as NPC layer).
ok("const CELL := Vector2i(256, 384)" in ctrl, "Elyra ctrl cell 256x384 (cycle7)")
ok("display_height_m: float = 2.07" in ctrl, "Elyra ctrl display 2.07 (cycle7)")
ok("const ELYRA_DISPLAY_CELL_M := 2.07" in main_tree, "main Elyra pin 2.07 (cycle7)")
grey = (P / "scripts/world/greybox_briarford.gd").read_text()
ok("Vector3(0.9, 1.7, 0.08)" in grey, "greybox door 0.9x1.7m anchor")
catalog = (P / "scripts/ui/cast_catalog.gd").read_text()
kit = {}
for i in ["alba", "nia", "maren", "millow_repairer", "ford_trader",
          "villager_woman", "villager_man", "villager_child"]:
    m = re.search(rf'"{i}": \{{"height": ([\d.]+)', catalog)
    kit[i] = float(m.group(1)) if m else None
ok(kit == {"alba": 1.66, "nia": 1.45, "maren": 1.82, "millow_repairer": 1.70,
           "ford_trader": 1.74, "villager_woman": 1.62, "villager_man": 1.76,
           "villager_child": 1.08}, f"kit BODY_SPECS heights {kit}")
manifest = json.loads((P / "assets/characters/cast_ch1/manifest.json").read_text())
ok(manifest["cell"] == [256, 384] and manifest["ground_y"] == 368, "cast cell/baseline")
fig = {i: manifest["characters"][i]["body_px"][1] for i in ["alba", "nia", "maren"]}
ok(fig == {"alba": 308, "nia": 262, "maren": 336}, f"cast figure px {fig}")
fig.update({"shrine_keeper": 338, "guard_captain": 352, "innkeeper": 330,
            "scout_cartographer": 322, "smith": 326, "messenger_boy": 258,
            "elyra": 349})
ok(len(list((DET / "sprites_y368").glob("*"))) == 198, "detailed sprites_y368 = 198")
ok(len(list((DET / "spriteframes_y368").glob("*.tres"))) == 6, "detailed tres = 6")
ok(len(list((DET / "portraits").glob("*"))) == 12, "detailed portraits = 12")
# cast idle8dir landed during cycle5 window: flip-mode patch unaffected,
# sector8 upgrade is an option, not a requirement (no talk anim there).
idle8 = (P / "assets/characters/cast_ch1/alba_idle8dir_spriteframes.tres").read_text()
ok("idle_s" in idle8 and '"talk"' not in idle8, "cast idle8dir exists, no talk (option only)")

# --- A/B arithmetic: cell -> figure m, % of ortho-9 screen ---
expect = {  # cell: (elyra_m, alba_m, guard_m, nia_m)
    1.8: (1.636, 1.444, 1.650, 1.228),
    2.07: (1.881, 1.660, 1.897, 1.412),
    2.9: (2.636, 2.326, 2.658, 1.979),
}
for cell, (e, a, g, n) in expect.items():
    ps = cell / 384
    ok(close(fig["elyra"] * ps, e) and close(fig["alba"] * ps, a)
       and close(fig["guard_captain"] * ps, g) and close(fig["nia"] * ps, n),
       f"cell {cell}: elyra/alba/guard/nia figure m")
    ok(close(176 * ps, {1.8: 0.825, 2.07: 0.949, 2.9: 1.329}[cell]),
       f"cell {cell}: feet offset {176*ps:.3f}m")
# 2.07 is kit parity; 1.8 shrinks ~13-15%, 2.9 inflates ~40% vs kit neighbours
for i in ["alba", "nia", "maren"]:
    ok(abs(fig[i] * 2.07 / 384 / kit[i] - 1) < 0.03, f"2.07 kit parity {i}")
    ok(fig[i] * 1.8 / 384 / kit[i] < 0.88, f"1.8 shrinks {i} >12% vs kit")
    ok(fig[i] * 2.9 / 384 / kit[i] > 1.35, f"2.9 inflates {i} >35% vs kit")
# Elyra parity: today same 384 cell (display = cell). Conversion
# below is the pre-retarget 1024-canvas revert guard only:
# NPC cell C matches Elyra figure 349px; ctrl display = 349*C/384/0.97
for cell, disp in [(1.8, 1.687), (2.07, 1.940), (2.9, 2.717)]:
    ok(close(349 * cell / 384 / 0.97, disp), f"cell {cell} <-> Elyra ctrl display {disp}")
ok(close(349 * 2.07 / 384 / 9, 0.209, 0.001),
   "current Elyra figure 1.88m = 20.9% of ortho-9 (cycle7)")

print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
