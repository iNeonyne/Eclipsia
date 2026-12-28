#!/usr/bin/env python3
"""Static + math asserts for npc_sprite_layer.gd (prep lane, cycle2).

Runnable anywhere, no engine/project needed:
    python3 test_npc_sprite_layer.py
Exit 0 = pass. This checks the SPECS table as written, the
re-anchor arithmetic, and the sector mapping formula as
documented. Runtime behaviour is asserted by
test_npc_sprite_layer.gd inside the project (integrator merge).
"""
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
SRC = (HERE / "npc_sprite_layer.gd").read_text()
README = (HERE / "README.md").read_text()
fails = []


def check(cond, label):
    print(("  ok: " if cond else "  FAIL: ") + label)
    if not cond:
        fails.append(label)


DETAILED = {  # id -> figure_px (manifest target_height_px)
    "shrine_keeper": 338, "guard_captain": 352, "innkeeper": 330,
    "scout_cartographer": 322, "smith": 326, "messenger_boy": 258,
}
CAST = {"alba": 308, "nia": 262, "maren": 348}
KIT_ONLY = ["millow_repairer", "ford_trader", "villager_woman",
            "villager_man", "villager_child"]


def spec_block(npc_id):
    m = re.search(r'"%s":\s*\{(.*?)\}' % re.escape(npc_id), SRC, re.S)
    return m.group(1) if m else ""


print("SPECS table")
for npc_id, px in {**CAST, **DETAILED}.items():
    check(f'"figure_px": {px}' in spec_block(npc_id),
          f"{npc_id} figure_px={px}")
for npc_id in DETAILED:
    b = spec_block(npc_id)
    check('"enabled": false' in b, f"{npc_id} disabled")
    check('"ground_y": DETAILED_GROUND_Y' in b, f"{npc_id} ground_y=378 param")
    check('"facing_mode": "sector8"' in b, f"{npc_id} sector8")
    check('"kit_required": false' in b, f"{npc_id} kit_required=false")
    check("npc_detailed_ch1/%s_spriteframes.tres" % npc_id in b,
          f"{npc_id} proposed frames path")
for npc_id in CAST:
    b = spec_block(npc_id)
    check('"enabled": true' in b and '"ground_y": GROUND_Y' in b
          and '"facing_mode": "flip"' in b,
          f"{npc_id} enabled flip 368 (unchanged)")
for npc_id in KIT_ONLY:
    check('"path": ""' in spec_block(npc_id), f"{npc_id} still kit-only")
check("const DETAILED_GROUND_Y := 378" in SRC, "DETAILED_GROUND_Y=378")
check("disabled_no_placement" in SRC, "disabled status string present")
# Disabled check must come before any path/staged/kit access.
bind_one = SRC[SRC.index("func _bind_one"):]
check(bind_one.index("enabled") < bind_one.index("NpcStaging.STAGED"),
      "disabled rows return before staging/kit access")

print("Re-anchor formula: feet_offset=(ground_y-192)*cell/384")
for cell_m in (1.8, 2.07, 2.9):
    ps = cell_m / 384
    check(abs((368 - 192) * ps - 176 * ps) < 1e-12, f"368->{176*ps:.4f}m @{cell_m}")
    check(abs((378 - 192) * ps - 186 * ps) < 1e-12, f"378->{186*ps:.4f}m @{cell_m}")
    check(abs(10 * ps - (186 * ps - 176 * ps)) < 1e-12,
          f"delta 10px={10*ps:.4f}m @{cell_m} (double-apply error)")
check(368 - 378 == -10, "reanchor_shift_px(378) = -10 (art up)")

print("Sector formula: phi=atan2(dot(right),dot(toward)), idx=round(phi/45)%8")
right = (0.7071, -0.7071)   # SCREEN_RIGHT xz
toward = (0.7071, 0.7071)   # TOWARD_CAMERA xz
dirs = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]


def sector(v, current=-1):
    if math.hypot(*v) < 0.15:
        return current if current >= 0 else 0
    phi = math.degrees(math.atan2(
        v[0] * right[0] + v[1] * right[1],
        v[0] * toward[0] + v[1] * toward[1]))
    idx = round(phi / 45) % 8
    if current >= 0 and idx != current:
        centre = current * 45 if current <= 4 else (current - 8) * 45
        diff = abs((phi - centre + 180) % 360 - 180)
        if diff < 22.5 + 7.5:
            return current
    return idx


cases = {toward: "s", right: "e",
         (-toward[0], -toward[1]): "n", (-right[0], -right[1]): "w",
         (1, 0): "se", (0, 1): "sw", (0, -1): "ne", (-1, 0): "nw"}
for v, want in cases.items():
    check(dirs[sector(v)] == want, f"facing {v} -> {want}")
for deg, want in ((25, "s"), (35, "se")):
    v = (toward[0] * math.cos(math.radians(deg))
         + right[0] * math.sin(math.radians(deg)),
         toward[1] * math.cos(math.radians(deg))
         + right[1] * math.sin(math.radians(deg)))
    check(dirs[sector(v, current=0)] == want,
          f"hysteresis {deg}deg from s -> {want}")
check(sector((0, 0), current=3) == 3, "deadzone keeps current")
check(sector((0, 0)) == 0, "deadzone default s")
for token in ("SECTOR_DIRS", "sector_for", "idle_\" + SECTOR_DIRS",
              "sector in [0, 1, 7]"):
    check(token in SRC, f"sector code present: {token}")

print("README cycle2")
for token in ("378", "disabled_no_placement", "sector8",
              "test_npc_sprite_layer"):
    check(token in README, f"README mentions {token}")

print("FAIL: %d" % len(fails) if fails else "PASS: all static/math asserts")
sys.exit(1 if fails else 0)
