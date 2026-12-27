#!/usr/bin/env python3
"""West placeholder-unreachable gate (repaired 2026-12-26).

History: this validated the West PLACEHOLDER props/tiles pass. That
pass is over -- PlaceholderArt.cs and Resources/Placeholder were
deleted in the no-placeholders pass, villager markers now map to
cast sprites (cast_tomas etc., not prop_marker_villager), and Ch1 is
story-linear wide-linear with authored zones, not open world. The
old validator crashed reading the deleted loader, which made
run_validators --all untrustworthy.

Current checks (no weakening of the real ones):
- every authored prop kind (Gate 1A + West) still has a
  VisualKeyMap mapping case, and the mapping emits the
  current production keys (stale prop_marker_villager must be gone);
- placeholders are unreachable: PlaceholderArt.cs absent,
  Resources/Placeholder absent, no placeholder loader references in
  runtime code, Resources west placeholder sheet absent;
- legacy placeholder files still on disk under
  Presentation/Placeholder/Environment are inventory only: if the
  west_placeholder.json inventory is present its 16 assets keep
  PNG+meta, unique GUIDs, exact sizes, plum outline, diamond-clipped
  tiles and blue/teal ration; absence (retired by owner) also passes
  because reachability above is the gate. Nothing is deleted here;
- builder has no leftover hard-coded Gate 1A tile rects and zones
  stay threaded through bootstrap, WestCellLoader and the
  Addressables cell-scene generator (story-linear authored zones).
Exit 0 = PASS. Proves mapping + unreachability, not Unity rendering,
device performance or production quality (validate_no_placeholders
covers HD coverage of every mapped key).
"""
import json, re, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ENV = ROOT / "Assets/Presentation/Placeholder/Environment"
RES = ROOT / "Assets/Resources/Placeholder"
fails = []
def check(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg)
    if not ok: fails.append(msg)

# Authored kinds from the one-line Prop(...) authoring format.
kinds = set()
for name in ("Gate1ALevel.cs", "WestMapLevel.cs"):
    text = (ROOT / "Assets/Data" / name).read_text()
    kinds |= set(re.findall(
        r'Prop\(level, "[^"]+",[^)]*,\s*[\d.]+f,\s*"(\w+)"\)', text))
check(len(kinds) >= 13, f"authored prop kinds found: {sorted(kinds)}")

vmap = (ROOT / "Assets/Data/VisualKeyMap.cs").read_text()
for kind in sorted(kinds):
    check(f'case "{kind}":' in vmap, f"kind '{kind}' has visual mapping")
for key in ("prop_house_briarford", "prop_house_millow", "prop_house_veywatch",
            "prop_tree_dead", "prop_crystal_corruption", "prop_signpost",
            "prop_gate_marble", "prop_wall_marble", "prop_fence_wood",
            "cast_nia", "cast_maren", "cast_alba", "cast_vey", "cast_tomas",
            "prop_stall_market", "tile_field",
            "tile_corruption_ground", "tile_village_plaza",
            "tile_graves_ground", "tile_road"):
    check(f'"{key}"' in vmap, f"mapping emits {key}")
check("prop_marker_villager" not in vmap,
      "stale prop_marker_villager key gone (markers map to cast sprites)")

# Placeholders unreachable in runtime.
check(not (ROOT / "Assets/Gameplay/PlaceholderArt.cs").exists(),
      "PlaceholderArt.cs absent (deleted loader stays deleted)")
check(not RES.exists(), "Resources/Placeholder absent")
check(not (RES / "west_placeholder_sheet.png").exists(),
      "Resources west placeholder sheet absent")
code = ""
for base in (ROOT / "Assets").rglob("*.cs"):
    if "Placeholder" in base.parts:
        continue
    code += base.read_text(errors="ignore")
check('Resources.Load<Texture2D>("Placeholder/' not in code
      and "PlaceholderArt." not in code.replace("PlaceholderArt.Tile builds", ""),
      "no placeholder loader references in runtime code")

# Legacy inventory integrity (only if still on disk; never deleted here).
inventory = ENV / "west_placeholder.json"
if inventory.exists():
    data = json.loads(inventory.read_text())
    order = data["sheet_grid"]["order"]
    check(data["status"] == "PLACEHOLDER" and len(order) == 16,
          f"legacy west_placeholder.json PLACEHOLDER, 16 assets ({len(order)})")
    guids = set(); total = blue = teal = 0
    for asset in data["assets"]:
        path = ENV / asset["file"]
        check(path.exists() and Path(str(path) + ".meta").exists(),
              f"legacy inventory {asset['file']} + .meta exist")
        if not path.exists(): continue
        guid = re.search(r"guid: ([0-9a-f]{32})",
                         Path(str(path) + ".meta").read_text())
        check(bool(guid) and guid.group(1) not in guids,
              f"legacy inventory {asset['file']} unique guid")
        if guid: guids.add(guid.group(1))
        im = Image.open(path).convert("RGBA")
        check(list(im.size) == asset["size_px"],
              f"legacy inventory {asset['id']} size {im.size}")
        px = list(im.getdata())
        opaque = [p for p in px if p[3] > 10]
        check(any(p[:3] == (43, 26, 46) for p in opaque),
              f"legacy inventory {asset['id']} plum outline present")
        if asset["kind"] == "tile":
            corners = [im.getpixel((0, 0)), im.getpixel((95, 0)),
                       im.getpixel((0, 47)), im.getpixel((95, 47))]
            check(all(c[3] == 0 for c in corners),
                  f"legacy inventory {asset['id']} diamond-clipped (transparent corners)")
        for r, g, b, a in opaque:
            total += 1
            if b > r + 40 and b > g + 20: blue += 1
            if g > r + 30 and b > r + 30 and abs(g - b) < 60: teal += 1
    check(total > 0 and blue / total < 0.05,
          f"legacy inventory blue-dominant {blue/total:.2%} < 5% (navy banner only)")
    check(total > 0 and teal / total < 0.01,
          f"legacy inventory teal {teal/total:.2%} < 1%")
else:
    check(True, "legacy west placeholder inventory retired (absent on disk)")

builder = (ROOT / "Assets/Gameplay/GreyboxLevelBuilder.cs").read_text()
check("gx >= 10f" not in builder and "TileFor(gx" not in builder,
      "no hard-coded Gate 1A tile rects left in builder")
for token in ("VisualKeyMap.TileKeyFor", "VisualKeyMap.PropKeyFor",
              "BuildWallSegments", "ZoneTint", "_cast_shadow", "CliffFace"):
    check(token in builder, f"builder keeps {token}")
for path, token in (
        ("Assets/Presentation/GreyboxBootstrap.cs", "_level.Zones"),
        ("Assets/Gameplay/Streaming/WestCellLoader.cs", "_sourceZones"),
        ("Assets/Editor/AddressablesWestCells.cs", "sourceZones")):
    check(token in (ROOT / path).read_text(),
          f"authored zones threaded through {path} (story-linear)")

print("ALL PASS" if not fails else f"{len(fails)} FAILURE(S)")
sys.exit(1 if fails else 0)
