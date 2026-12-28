#!/usr/bin/env python3
"""D13 apply cycle9 (user approved 2026-12-28 14:43): export excludes for
unreferenced shipped sets + mipmap policy. No file deletion. Asserts no
runtime-referenced texture (incl dynamic Elyra PAGE_DIR pages, crystal
shard, boss phases) matches a new exclude pattern. Idempotent."""
import fnmatch, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[3] / "game"
sys.path.insert(0, str(ROOT / "tools"))
import residency_audit as ra

PLAIN_CAST = ["alba", "maren", "nia", "banner_warden", "battlefield_brute",
              "corrupted_remnant_boss", "grave_mite", "husk_runner",
              "pool_acolyte", "remnant_soldier", "standard_remnant"]
NEW_PATTERNS = [
    "*assets/characters/elyra_ch1/elyra_ch1_preview.png",
    "*assets/characters/elyra_ch1/elyra_ch1_engine_capture.png",
    "*assets/characters/elyra_hd2d_volume/*",
    "*assets/characters/elyra_lane3_256/*",
    "*assets/characters/elyra_hd2d_16dir/*",
    "*assets/characters/elyra_hd2d_8dir/elyra_*.png",
    "*assets/characters/elyra_ch1/emissive/*",
    "*assets/characters/elyra_ch1/shadow/*",
    "*assets/characters/elyra_ch1/rig_layers/*",
    "*assets/characters/cast_ch1/*_idle8dir_atlas.png",
    "*assets/characters/cast_ch1/*_idle8dir_spriteframes.tres",
    "*assets/characters/cast_ch1/telegraphs_atlas.png",
    "*assets/npc_detailed_ch1/sprites_y368/*_8dir_atlas_256x384.png",
] + [f"*assets/characters/cast_ch1/{n}_atlas.png" for n in PLAIN_CAST] \
  + [f"*assets/characters/cast_ch1/{n}_spriteframes.tres" for n in PLAIN_CAST]

# runtime-referenced set (same scan as analyze_refs.py + dynamic pages)
ref_re = re.compile(r'res://([A-Za-z0-9_./\-]+)')
direct = set()
for base in ("scripts", "scenes"):
    for f in (ROOT/base).rglob("*"):
        if f.suffix in (".gd", ".tscn", ".tres", ".json", ".cfg") and f.is_file():
            direct.update(ref_re.findall(f.read_text(errors="ignore")))
direct.update(ref_re.findall((ROOT/"project.godot").read_text(errors="ignore")))
direct.add("assets/characters/cast_ch1/corrupted_remnant_boss_phases_spriteframes.tres")
seen, frontier = set(direct), set(direct)
for _ in range(4):
    nxt = set()
    for p in frontier:
        f = ROOT/p
        if f.suffix in (".tres", ".tscn") and f.exists():
            nxt.update(ref_re.findall(f.read_text(errors="ignore")))
    nxt -= seen; seen |= nxt; frontier = nxt
# dynamic: Elyra controller PAGE_DIR atlas/shards pages (12 actions each)
for p in list((ROOT/"assets/characters/elyra_ch1/atlas").glob("*.png")) + \
         list((ROOT/"assets/characters/elyra_ch1/shards").glob("*.png")):
    seen.add(str(p.relative_to(ROOT)))

rows = ra.collect()
def matches(rel, pats):
    return any(fnmatch.fnmatch(rel, p) or fnmatch.fnmatch("/"+rel, p) for p in pats)
bad = [p for p in seen if matches(p, NEW_PATTERNS)]
assert not bad, f"REFERENCED paths would be excluded: {bad}"
hit = [r for r in rows if r["shipped"] and matches(r["path"], NEW_PATTERNS)]
print(f"new patterns={len(NEW_PATTERNS)} shipped textures excluded="
      f"{len(hit)} {sum(r['rgba_mib'] for r in hit):.2f} MiB RGBA")
for pat in NEW_PATTERNS:
    h = [r for r in hit if matches(r["path"], [pat])]
    if h: print(f"  {pat}: {len(h)} tex {sum(r['rgba_mib'] for r in h):.2f} MiB")

preset = ROOT / "export_presets.cfg"
text = preset.read_text()
m = re.search(r'exclude_filter="([^"]*)"', text)
cur = [p.strip() for p in m.group(1).split(",") if p.strip()]
add = [p for p in NEW_PATTERNS if p not in cur]
if add:
    new = m.group(1) + ", " + ", ".join(add)
    preset.write_text(text[:m.start(1)] + new + text[m.end(1):])
    print(f"export_presets.cfg: appended {len(add)} patterns")
else:
    print("export_presets.cfg: patterns already present")

# mipmap policy: 2D pages off, model textures on (audit Q-10/Q-11)
flipped_off, flipped_on = [], []
for r in rows:
    imp = ROOT / (r["path"] + ".import")
    t = imp.read_text(errors="ignore")
    if r["mips"] and not r["path"].startswith("assets/models/"):
        imp.write_text(t.replace("mipmaps/generate=true", "mipmaps/generate=false"))
        flipped_off.append(r["path"])
    elif not r["mips"] and r["path"].startswith("assets/models/"):
        imp.write_text(t.replace("mipmaps/generate=false", "mipmaps/generate=true"))
        flipped_on.append(r["path"])
print(f"mipmaps off (2D): {len(flipped_off)}")
for p in flipped_off: print(f"  off {p}")
print(f"mipmaps on (model): {len(flipped_on)}")
for p in flipped_on: print(f"  on  {p}")
