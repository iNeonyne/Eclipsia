#!/usr/bin/env python3
"""D13 apply cycle9: fresh runtime-reference scan vs cycle3 waterfall.
Read-only. Run from repo root."""
import collections, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[3] / "game"
sys.path.insert(0, str(ROOT / "tools"))
import residency_audit as ra
rows = ra.collect(); shipped = [r for r in rows if r["shipped"]]
ref_re = re.compile(r'res://([A-Za-z0-9_./\-]+)')
direct = set()
for base in ("scripts", "scenes"):
    for f in (ROOT/base).rglob("*"):
        if f.suffix in (".gd", ".tscn", ".tres", ".json", ".cfg") and f.is_file():
            direct.update(ref_re.findall(f.read_text(errors="ignore")))
direct.update(ref_re.findall((ROOT/"project.godot").read_text(errors="ignore")))
direct.update(ref_re.findall((ROOT/"export_presets.cfg").read_text(errors="ignore")))
# boss phases path is split across lines in enemy_sprite_layer.gd:129
direct.add("assets/characters/cast_ch1/corrupted_remnant_boss_phases_spriteframes.tres")
seen, frontier = set(direct), set(direct)
for _ in range(4):
    nxt = set()
    for p in frontier:
        f = ROOT/p
        if f.suffix in (".tres", ".tscn") and f.exists():
            nxt.update(ref_re.findall(f.read_text(errors="ignore")))
    nxt -= seen; seen |= nxt; frontier = nxt
def mib(rs): return sum(r["rgba_mib"] for r in rs)
print(f"shipped={len(shipped)} {mib(shipped):.2f} MiB; runtime refs expanded={len(seen)}")
steps = [
 ("preview/capture", lambda p: "preview" in p or "engine_capture" in p),
 ("volume+lane3", lambda p: "/elyra_hd2d_volume/" in p or "/elyra_lane3_256/" in p),
 ("16dir", lambda p: "/elyra_hd2d_16dir/" in p),
 ("8dir_alt", lambda p: "/elyra_hd2d_8dir/" in p),
 ("elyra_ch1 emissive/shadow/rig", lambda p: bool(re.search(r'elyra_ch1/(emissive|shadow|rig_layers)/', p))),
 ("cast cast8dir/core8dir/idle8dir", lambda p: "/cast_ch1/" in p and bool(re.search(r'(cast8dir|core8dir|idle8dir)', p))),
 ("cast rest", lambda p: "/cast_ch1/" in p),
 ("npc_detailed 8dir dup", lambda p: "npc_detailed" in p and "8dir" in p),
]
remaining = {r["path"]: r for r in shipped}
for name, pred in steps:
    hit = [r for p, r in remaining.items() if pred(p)]
    ref = [r for r in hit if r["path"] in seen]
    unref = [r for r in hit if r["path"] not in seen]
    print(f"\n{name}: hit={len(hit)} {mib(hit):.2f} | REFERENCED={len(ref)} {mib(ref):.2f} | unref={len(unref)} {mib(unref):.2f}")
    for r in sorted(ref, key=lambda x: -x["rgba_mib"]):
        print(f"  KEEP(ref) {r['rgba_mib']:.2f} {r['path']}")
    for r in sorted(unref, key=lambda x: -x["rgba_mib"])[:40]:
        print(f"  excl      {r['rgba_mib']:.2f} {r['path']}")
    for r in hit: del remaining[r["path"]]
print(f"\nremaining shipped after all steps (incl referenced kept in steps): {len(remaining)} {mib(remaining.values()):.2f}")
# cast_ch1 full detail
print("\ncast_ch1 shipped detail:")
for r in sorted([r for r in shipped if "/cast_ch1/" in r["path"]], key=lambda x: x["path"]):
    print(f"  {'REF ' if r['path'] in seen else 'unref'} {r['rgba_mib']:6.2f} {r['w']}x{r['h']} {r['path']}")
print("\nnpc_detailed shipped by subdir:")
d = collections.defaultdict(lambda: [0, 0.0, 0, 0.0])
for r in shipped:
    if "npc_detailed" in r["path"]:
        k = "/".join(r["path"].split("/")[:3]); d[k][0] += 1; d[k][1] += r["rgba_mib"]
        if r["path"] in seen: d[k][2] += 1; d[k][3] += r["rgba_mib"]
for k, v in sorted(d.items()): print(f"  {k}: n={v[0]} {v[1]:.2f} ref_n={v[2]} ref={v[3]:.2f}")
print("\nelyra_ch1 shipped by subdir:")
d = collections.defaultdict(lambda: [0, 0.0, 0, 0.0])
for r in shipped:
    if "/elyra_ch1/" in r["path"]:
        k = "/".join(r["path"].split("/")[:4]); d[k][0] += 1; d[k][1] += r["rgba_mib"]
        if r["path"] in seen: d[k][2] += 1; d[k][3] += r["rgba_mib"]
for k, v in sorted(d.items()): print(f"  {k}: n={v[0]} {v[1]:.2f} ref_n={v[2]} ref={v[3]:.2f}")
print("\nmipmapped 2D shipped:")
for r in sorted([r for r in shipped if r["mips"] and not r["path"].startswith("assets/models/")], key=lambda x: x["path"]):
    print(f"  {'REF ' if r['path'] in seen else 'unref'} {r['rgba_mib']:.2f} {r['path']}")
print("\noversize shipped referenced:")
for r in sorted([r for r in shipped if max(r["w"], r["h"]) > 2048 and not r["path"].startswith("assets/models/")], key=lambda x: x["path"]):
    print(f"  {'REF ' if r['path'] in seen else 'unref'} {r['w']}x{r['h']} {r['rgba_mib']:.2f} {r['path']}")
