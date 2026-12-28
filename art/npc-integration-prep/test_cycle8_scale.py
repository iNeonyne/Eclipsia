#!/usr/bin/env python3
"""Cycle8: NPC patch kept validated; char-scale lane cross-check.

Read-only vs project; patch apply-checked only on a /tmp copy.
Drift since cycle7 (~05:25 UTC): patch targets unmoved (hashes
below), but char-scale-256x384 lane landed a settled 05:25 UTC
snapshot proposing a 1.8 m cell standard (pixel_size 0.0046875)
vs the provisional 2.07 Elyra/NPC pin, plus normalized single
frames for the 5 kit-fallback townsfolk. Asserts: cycle7 patch
still applies/reverse-checks, pin unchanged (1.8 stays an A/B
candidate, not silently adopted), manifest figure_px agrees
with SPECS (smith 325 vs 326 = plate-only 1px), townsfolk still
have no SpriteFrames so 9 bound / 5 kit_fallback is unchanged,
nothing applied to the tree. Capture/device/verdict NOT RUN.
Run: python3 test_cycle8_scale.py"""
import hashlib, json, pathlib, shutil, subprocess, tempfile

H = pathlib.Path.home()
P = H / "workspace/Eclipsia-Godot"
PREP = H / "workspace/your_files/npc-integration-prep"
SCALE = H / "workspace/your_files/char-scale-256x384"
fails = []
def ok(cond, msg):
    print(("  ok: " if cond else "FAIL: ") + msg)
    if not cond: fails.append(msg)
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

# --- patch targets unmoved since cycle7 validation ---
ok(sha(P / "scripts/main_3d.gd").startswith("454ced73"),
   "main_3d.gd hash = cycle7 (454ced73)")
ok(sha(P / "scripts/world/npc_staging.gd").startswith("c4e31a24"),
   "npc_staging.gd hash = cycle7 (c4e31a24)")
ok(sha(P / "tests/gdscript/test_cycle8_integrator.gd").startswith("e84110ac"),
   "test_cycle8_integrator.gd unmoved (e84110ac)")
ok(sha(PREP / "merge-patch-cycle7.patch").startswith("8ec16514"),
   "merge-patch-cycle7.patch hash = cycle7 (8ec16514)")

# --- patch still applies + reverse-checks on a /tmp copy ---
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

# --- pin NOT silently moved to char-scale 1.8 ---
ok("const ELYRA_DISPLAY_CELL_M := 2.07" in patched_main,
   "patched Elyra pin still 2.07 provisional")
ok("const NPC_CELL_M := ELYRA_DISPLAY_CELL_M" in patched_main,
   "NPC_CELL_M still aliases Elyra pin (one const flips A/B)")
ok("1.8" not in patched_main.split("NPC_CELL_M")[1].split("\n")[0],
   "1.8 not adopted in patch (A/B candidate only)")

# --- char-scale manifest cross-check vs SPECS figure_px ---
m = json.loads((SCALE / "manifest.json").read_text())
ok(m["cell"] == [256, 384] and m["pivot_feet"] == [128, 368],
   "char-scale cell/pivot = NPC contract 256x384/y368")
ok(abs(m["cell_display_m"] - 1.8) < 1e-9
   and abs(m["pixel_size_m_per_px"] - 1.8 / 384) < 1e-9,
   "char-scale proposes 1.8m cell (recorded, not adopted)")
chars = m["characters"]
specs = {"shrine_keeper": 338, "guard_captain": 352, "innkeeper": 330,
         "scout_cartographer": 322, "smith": 326, "messenger_boy": 258,
         "alba": 308, "nia": 262}
for cid, px in specs.items():
    key = cid if cid in chars else "npc_" + cid
    got = chars[key]["body_h_px"]
    if cid == "smith":
        ok(got == 325 and px - got == 1,
           "smith manifest 325 vs SPECS 326 (plate-only, 5.4mm @2.07)")
    else:
        ok(got == px, f"{cid} figure_px {px} = char-scale manifest")
ok(chars["maren"]["body_h_px"] == 338
   and '"figure_px": 336' in patched_layer,
   "maren 338 pre-squash -> 336 in patch (sy 0.9648, unchanged)")
ok(chars["elyra"]["body_h_px"] == 350,
   "elyra manifest 350 vs controller 349 (1px, plate/parity only)")

# --- 1.8 vs 2.07 arithmetic for the A/B decision ---
for name, px, kit in [("elyra", 350, None), ("alba", 308, 1.66),
                      ("nia", 262, 1.45), ("maren", 336, 1.82)]:
    f18, f207 = px * 1.8 / 384, px * 2.07 / 384
    msg = f"{name}: 1.8->{f18:.2f}m ({f18/9:.1%} ortho9) 2.07->{f207:.2f}m"
    if kit: msg += f" kit {kit}m ({f18/kit-1:+.0%} @1.8)"
    print("  info: " + msg)
ok(abs(350 * 1.8 / 384 / 9 - 0.182) < 0.002,
   "elyra @1.8 = 18.2% ortho-9 (playbook 18-22% band floor)")
ok(308 * 1.8 / 384 < 1.66 * 0.88,
   "alba @1.8 >12% below kit neighbours (cycle5 finding stands)")

# --- townsfolk normalized frames do not change bind outcome ---
for cid in ["millow_repairer", "ford_trader", "villager_woman",
            "villager_man", "villager_child"]:
    ok((SCALE / "normalized" / f"{cid}.png").exists(),
       f"{cid} normalized single frame exists (char-scale lane)")
    ok(f'"{cid}": {{"path": ""' in patched_layer,
       f"{cid} SPECS path still empty -> kit_fallback unchanged")
ok(not list(P.glob("assets/**/millow*")) and not list(P.glob("assets/**/villager*")),
   "no townsfolk SpriteFrames in tree yet (9 bound / 5 fallback holds)")

# --- disjoint: nothing applied ---
main = (P / "scripts/main_3d.gd").read_text()
ok("NPC_CELL_M" not in main, "patch NOT applied to tree (disjoint)")
ok(not (P / "scripts/world/npc_sprite_layer.gd").exists(),
   "layer not in tree yet")
ok(not (P / "assets/npc_detailed_ch1").exists(),
   "detailed assets not in tree yet")

print("FAILURES:", fails if fails else "none")
raise SystemExit(1 if fails else 0)
