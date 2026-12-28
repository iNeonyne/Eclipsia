#!/usr/bin/env python3
"""Cycle7: NPC patch kept validated vs Elyra integration moving tree.

Read-only vs project; patch apply-checked only on a /tmp copy.
Drift since cycle6: main hooks Elyra (_hook_elyra_hd2d after
_load_world, hd2d_status bound, ELYRA_DISPLAY_CELL_M=2.07 pin set
before add_child/bind) and her controller retargeted mid-prep
from 640x1024 to the same 256x384/y368 cell as the NPC layer.
Asserts merge-patch-cycle7 + capture pack match that reality:
NPC_CELL_M aliased to the Elyra pin, canvas-adaptive parity,
patch still applies/reverse-checks, nothing applied to the tree.
Capture/device/verdict NOT RUN.
Run: python3 test_cycle7_elyra.py"""
import hashlib, pathlib, re, shutil, subprocess, tempfile

H = pathlib.Path.home()
P = H / "workspace/Eclipsia-Godot"
PREP = H / "workspace/your_files/npc-integration-prep"
fails = []
def ok(cond, msg):
    print(("  ok: " if cond else "FAIL: ") + msg)
    if not cond: fails.append(msg)

main = (P / "scripts/main_3d.gd").read_text()
ctrl = (P / "scripts/hd2d/elyra_hd2d_controller.gd").read_text()
patch7 = (PREP / "merge-patch-cycle7.patch").read_text()
patch5 = (PREP / "merge-patch-cycle5.patch").read_text()
script = (PREP / "capture_npc_ab_cycle7.gd").read_text()
proto = (PREP / "CAPTURE-PROTOCOL-CYCLE7.md").read_text()

# --- Elyra integration anchors in the moving tree ---
ok("const ELYRA_DISPLAY_CELL_M := 2.07" in main, "main Elyra pin 2.07")
ok(main.index("\t_load_world()") < main.index("\t_hook_elyra_hd2d()"),
   "hook order _load_world -> _hook_elyra_hd2d (NPC bind independent)")
ok('hd2d_status = "bound"' in main, "main hd2d_status bound state")
hook = main[main.index("func _hook_elyra_hd2d"):]
ok(hook.index("ctrl.set(prop, ELYRA_DISPLAY_CELL_M)")
   < hook.index("add_child(ctrl)")
   < hook.index('ctrl.call("bind_player", player)'),
   "pin set before add_child/bind_player (build derives from 2.07)")
ok("crystals != 12" in hook, "hook enforces 12 crystals / fallback")
ok("const CELL := Vector2i(256, 384)" in ctrl,
   "controller retargeted 256x384 cell (640x1024 rig replaced)")
ok("const FEET_PIVOT := Vector2(128, 368)" in ctrl,
   "Elyra feet pivot y368 = NPC baseline")
ok("@export var display_height_m: float = 2.07" in ctrl,
   "controller display default 2.07 = main pin")
ok("display_height_m / float(CELL.y)" in ctrl,
   "Elyra pixel_size = display/384 (NPC-identical)")
ok('_make_layer("ElyraBillboard"' in ctrl
   and '_make_layer("ElyraShards"' in ctrl,
   "ElyraBillboard + ElyraShards AnimatedSprite3D layers")
ok("const CAMERA_ORTHO_SIZE := 9.0" in main, "ortho 9 lock")

# --- as-shipped Elyra arithmetic (replaces cycle5 31.3% claim) ---
fig_ship = 349.0 * 2.07 / 384.0
ok(abs(fig_ship - 1.88) < 0.01, f"as-shipped Elyra figure {fig_ship:.2f}m")
ok(abs(fig_ship / 9.0 - 0.209) < 0.002, "as-shipped 20.9% of ortho-9")
ok("1.88" in proto and "20.9%" in proto,
   "protocol records as-shipped read")

# --- cycle7 patch: applies, reverse-checks, pin aliased ---
files = ["scripts/world/npc_staging.gd", "scripts/world/npc_sprite_layer.gd",
         "scripts/main_3d.gd", "tests/gdscript/test_cycle8_integrator.gd"]
with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td)
    for f in files:
        src = PREP / "npc_sprite_layer.gd" if f.endswith("npc_sprite_layer.gd") else P / f
        (td / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(src, td / f)
    r = subprocess.run(["git", "apply", "--check",
                        str(PREP / "merge-patch-cycle7.patch")],
                       cwd=td, capture_output=True, text=True)
    ok(r.returncode == 0, "git apply --check cycle7 patch vs current tree "
       + r.stderr.strip()[:120])
    subprocess.run(["git", "apply", str(PREP / "merge-patch-cycle7.patch")],
                   cwd=td, check=True)
    r = subprocess.run(["git", "apply", "--reverse", "--check",
                        str(PREP / "merge-patch-cycle7.patch")],
                       cwd=td, capture_output=True, text=True)
    ok(r.returncode == 0, "reverse-check cycle7 patch")
    patched_main = (td / "scripts/main_3d.gd").read_text()
    patched_layer = (td / "scripts/world/npc_sprite_layer.gd").read_text()

ok("const ELYRA_DISPLAY_CELL_M := 2.07" in patched_main,
   "patched main Elyra pin 2.07")
ok("const NPC_CELL_M := ELYRA_DISPLAY_CELL_M" in patched_main,
   "NPC_CELL_M aliases Elyra pin (one scale source, no drift)")
ok(patched_main.count("NpcSpriteLayer.new()") == 1, "single layer hook")
ok("_npc_sprites.bind(npcs, NPC_CELL_M)" in patched_main, "bind hook")
ok("_npc_sprites.set_talking(speaker)" in patched_main, "talk forward")
ok('_npc_sprites.set_talking("")' in patched_main, "talk clear on finish")
# non-main hunks byte-identical to cycle5 (only header+comment moved)
def hunks(patch, marker):
    i = patch.index(marker); return patch[i:]
ok(hunks(patch7, "--- a/scripts/world/npc_staging.gd").split("--- a/scripts/main_3d.gd")[0]
   == hunks(patch5, "--- a/scripts/world/npc_staging.gd").split("--- a/scripts/main_3d.gd")[0],
   "staging+layer hunks byte-identical to cycle5")
ok(hunks(patch7, "--- a/tests/") == hunks(patch5, "--- a/tests/"),
   "cycle8 keep-clear hunk byte-identical to cycle5")
for fn in ["func bind(", "func unbind_all(", "func bound_ids(",
           "func set_talking(", "func tick(", "var manual_mode"]:
    ok(fn in patched_layer, f"patched layer provides {fn.strip()}")

# --- capture pack canvas-adaptive + bound precondition ---
ok('str(main.get("hd2d_status")) != "bound"' in script,
   "capture aborts unless Elyra bound")
ok("_elyra_canvas_h" in script and "1024.0" in script
   and "384.0" in script, "canvas derived, 1024/384 branches")
ok("display = cell_m" in script, "384 cell parity = display=cell")
ok("ELYRA_FIGURE_PX * cell_m / 384.0 / 0.97" in script,
   "1024 canvas parity formula kept")
for cell, disp in [(1.8, 1.687), (2.07, 1.940), (2.9, 2.717)]:
    got = 349.0 * cell / 384.0 / 0.97
    ok(abs(got - disp) < 0.001 and f"{disp:.3f}" in proto,
       f"parity cell {cell} -> {disp:.3f} in protocol")
ok("const ELYRA_PIN_M := 2.07" in script, "capture pin matches main pin")
ok("as_shipped_plaza" in script and "as_shipped_plaza" in proto,
   "as-shipped shot in script+protocol (25 PNGs)")
ok("25 PNGs" in proto, "protocol counts 25 PNGs")
ok("EXPECTED_BOUND := 9" in script, "script asserts 9 bound per cell")
ok("is_equal_approx(cam.size, 9.0)" in script, "script aborts ortho != 9")
shots = re.findall(r'\["(\w+)", Vector3\(', script)
ok(len(shots) == 8 and all(s in proto for s in shots),
   f"8 framings documented ({shots})")

# --- cast idle8dir drift: refreshed, still no talk, SPECS unmoved ---
for cid in ["alba", "nia", "maren"]:
    tres = (P / f"assets/characters/cast_ch1/{cid}_idle8dir_spriteframes.tres").read_text()
    anims = re.findall(r'"name": &"([^"]+)"', tres)
    ok(len(anims) == 8 and all(a.startswith("idle_") for a in anims),
       f"{cid} idle8dir 8 idle dirs, no talk (do not repoint SPECS)")
ok("idle8dir" not in patched_layer, "layer SPECS not repointed at idle8dir")

# --- dialogue drift (dialogue.gd rewritten 05:21 UTC): speakers same ---
import collections
spk = collections.Counter()
for f in (P / "data").rglob("*"):
    if f.is_file():
        spk.update(re.findall(r'"speaker": "([a-z_]+)"',
                              f.read_text(errors="ignore")))
ok(spk["alba"] == 39 and spk["nia"] == 29 and spk["maren"] == 23,
   f"dialogue speakers alba/nia/maren {spk['alba']}/{spk['nia']}/{spk['maren']}")
ok("signal line_shown(line_id: String, speaker: String)"
   in (P / "scripts/dialogue.gd").read_text(), "line_shown signal unchanged")

# --- disjoint: nothing applied/copied into the tree ---
ok("NpcSpriteLayer" not in main, "patch NOT applied to tree (disjoint)")
ok(not (P / "scripts/world/npc_sprite_layer.gd").exists(),
   "layer not in tree yet")
ok(not (P / "assets/npc_detailed_ch1").exists(),
   "detailed assets not in tree yet")
ok(not (P / "tools/capture_npc_ab_cycle7.gd").exists(),
   "capture script not copied into project (integrator step)")
ok("NOT RUN" in proto and "NOT RUN" in script, "capture labelled NOT RUN")
print("tree main sha256", hashlib.sha256(main.encode()).hexdigest()[:12],
      "patch7 sha256",
      hashlib.sha256(patch7.encode()).hexdigest()[:12])
print("FAILURES:", fails if fails else "none")
raise SystemExit(1 if fails else 0)
