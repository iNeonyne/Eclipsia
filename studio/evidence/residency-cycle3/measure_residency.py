#!/usr/bin/env python3
"""Residency cycle3 read-only measurement. Reuses residency_audit.collect()
(shipped = .import present + not export-excluded; RGBA MiB = w*h*4, mip
overhead NOT in base number). Adds: shipped-by-dir, preview list, mip/oversize
breakdown, duplicate groups, runtime-reference scan (scripts+scenes only,
.tres ext_resource expansion), boot-load estimate from wired SpriteFrames,
per-action Elyra page groups, non-overlapping exclude waterfall.
No writes. Run from repo root: python3 studio/evidence/residency-cycle3/measure_residency.py
"""
import collections, hashlib, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[3] / "game"
sys.path.insert(0, str(ROOT / "tools"))
import residency_audit as ra
rows = ra.collect()
shipped = [r for r in rows if r["shipped"]]
by_path = {r["path"]: r for r in rows}
def mib(rs): return sum(r["rgba_mib"] for r in rs)
def show(title, items):
    print(f"\n== {title} ==")
    for k, v in items: print(f"  {k}: {v}")

print(f"textures={len(rows)} shipped={len(shipped)} shipped_rgba={mib(shipped):.2f} all_rgba={mib(rows):.2f}")

# shipped by dir (depth 3 under assets/, else depth 2)
d = collections.defaultdict(lambda: [0, 0.0])
for r in shipped:
    p = r["path"].split("/")
    key = "/".join(p[:3]) if p[1] in ("characters", "models") else "/".join(p[:2])
    d[key][0] += 1; d[key][1] += r["rgba_mib"]
show("shipped by dir (count, RGBA MiB)", [(k, f"{v[0]}, {v[1]:.2f}") for k, v in sorted(d.items(), key=lambda x: -x[1][1])])

prev = sorted([r for r in shipped if "preview" in r["path"] or "engine_capture" in r["path"]], key=lambda r: -r["rgba_mib"])
show(f"preview/capture shipped n={len(prev)} total={mib(prev):.2f}", [(r["path"], f"{r['w']}x{r['h']} {r['rgba_mib']:.2f}") for r in prev])

mip2d = [r for r in shipped if r["mips"] and not r["path"].startswith("assets/models/")]
show("mipmapped shipped 2D", [("count", len(mip2d)), ("base_rgba", f"{mib(mip2d):.2f}"),
     ("mip_overhead_est_rgba/3", f"{mib(mip2d)/3:.2f}"), ("dirs", dict(collections.Counter('/'.join(r['path'].split('/')[:4]) for r in mip2d)))])
unmip_model = [r for r in rows if r["path"].startswith("assets/models/") and not r["mips"]]
show("unmipmapped model tex", [(r["path"], f"{r['rgba_mib']:.2f}") for r in unmip_model])

big = [r for r in shipped if max(r["w"], r["h"]) > 2048 and not r["path"].startswith("assets/models/")]
show(f"oversize >2048 shipped n={len(big)} rgba={mib(big):.2f}",
     [("by_dir", {k: (len(v), round(mib(v),2)) for k, v in sorted(collections.defaultdict(list, {kk:[r for r in big if '/'.join(r['path'].split('/')[:3])==kk] for kk in {'/'.join(r['path'].split('/')[:3]) for r in big}}).items())}),
      ("by_dims", dict(collections.Counter(f"{r['w']}x{r['h']}" for r in big).most_common()))])

# duplicates among shipped
by_hash = collections.defaultdict(list)
for r in shipped:
    by_hash[hashlib.sha256((ROOT / r["path"]).read_bytes()).hexdigest()].append(r)
groups = [v for v in by_hash.values() if len(v) > 1]
waste = sum(mib(v[1:]) for v in groups)
waste_bytes = sum(sum((ROOT/x["path"]).stat().st_size for x in v[1:]) for v in groups)/1048576
show(f"duplicate shipped groups={len(groups)} waste_rgba={waste:.2f} waste_file_mib={waste_bytes:.2f}",
     [(f"{len(v)}x {v[0]['w']}x{v[0]['h']} waste={mib(v[1:]):.2f}", [x["path"] for x in v])
      for v in sorted(groups, key=lambda v: -mib(v[1:]))[:12]])
# dup waste split: character vs registry vs ui/other
split = collections.Counter()
for v in groups:
    for x in v[1:]:
        split["/".join(x["path"].split("/")[:2])] += x["rgba_mib"]
show("dup waste by area", [(k, f"{v:.2f}") for k, v in split.most_common()])

# runtime references: res:// paths in scripts+scenes (not tools/tests), expand .tres ext_resources 2 levels
ref_re = re.compile(r'res://([A-Za-z0-9_./\-]+)')
direct = set()
for base in ("scripts", "scenes"):
    for f in (ROOT/base).rglob("*"):
        if f.suffix in (".gd", ".tscn", ".tres", ".json") and f.is_file():
            direct.update(ref_re.findall(f.read_text(errors="ignore")))
def expand(paths, depth=2):
    seen, frontier = set(paths), set(paths)
    for _ in range(depth):
        nxt = set()
        for p in frontier:
            f = ROOT/p
            if f.suffix in (".tres", ".tscn") and f.exists():
                nxt.update(ref_re.findall(f.read_text(errors="ignore")))
        nxt -= seen; seen |= nxt; frontier = nxt
    return seen
runtime = expand(direct)
ref_shipped = [r for r in shipped if r["path"] in runtime]
unref_shipped = [r for r in shipped if r["path"] not in runtime]
show("runtime-reference scan (scripts+scenes, tres-expanded)",
     [("direct_res_paths", len(direct)), ("expanded", len(runtime)),
      ("referenced_shipped_tex", f"{len(ref_shipped)}, {mib(ref_shipped):.2f} MiB"),
      ("unreferenced_shipped_tex", f"{len(unref_shipped)}, {mib(unref_shipped):.2f} MiB")])
du = collections.defaultdict(lambda: [0, 0.0])
for r in unref_shipped:
    p = r["path"].split("/"); key = "/".join(p[:3]) if p[1] in ("characters","models") else "/".join(p[:2])
    du[key][0] += 1; du[key][1] += r["rgba_mib"]
show("unreferenced shipped by dir", [(k, f"{v[0]}, {v[1]:.2f}") for k, v in sorted(du.items(), key=lambda x: -x[1][1])[:15]])
# caveat check: dynamic path construction (format/concat) in scripts
dyn = []
for f in (ROOT/"scripts").rglob("*.gd"):
    t = f.read_text(errors="ignore")
    if re.search(r'res://[^"\']*%|"\s*\+\s*\w+\s*\+\s*"\.(png|tres|tscn|glb)', t):
        dyn.append(str(f.relative_to(ROOT)))
show("scripts with dynamic res:// path construction (scan caveat)", [("files", dyn)])

# boot-load: wired SpriteFrames tres (Elyra body+shards, NPC layer specs)
boot_tres = ["assets/characters/elyra_ch1/elyra_body_spriteframes.tres",
             "assets/characters/elyra_ch1/elyra_shards_spriteframes.tres",
             "assets/characters/cast_ch1/alba_spriteframes.tres",
             "assets/characters/cast_ch1/nia_spriteframes.tres",
             "assets/characters/cast_ch1/maren_spriteframes.tres"] + \
            [f"assets/npc_detailed_ch1/spriteframes_y368/npc_{n}_spriteframes.tres"
             for n in ("shrine_keeper","guard_captain","innkeeper","scout_cartographer","smith","messenger_boy")]
boot_tex = {}
for t in boot_tres:
    f = ROOT/t
    tex = [p for p in ref_re.findall(f.read_text(errors="ignore")) if p in by_path] if f.exists() else []
    boot_tex[t] = tex
    show(f"boot tres {t}", [("pages", len(tex)), ("rgba", f"{sum(by_path[p]['rgba_mib'] for p in tex):.2f}"),
         ("mip_overhead_est", f"{sum(by_path[p]['rgba_mib']/3 for p in tex if by_path[p]['mips']):.2f}")])
all_boot = {p for v in boot_tex.values() for p in v}
show("boot character pages unique", [("pages", len(all_boot)), ("rgba", f"{sum(by_path[p]['rgba_mib'] for p in all_boot):.2f}"),
     ("+mip_est", f"{sum(by_path[p]['rgba_mib']*(4/3 if by_path[p]['mips'] else 1) for p in all_boot):.2f}")])

# Elyra per-action page groups (body+shards)
act = collections.defaultdict(float)
for t in boot_tres[:2]:
    for p in boot_tex[t]:
        m = re.search(r'elyra_([a-z_]+?)_(body|shards?)\.png$', p)
        act[m.group(1) if m else p] += by_path[p]["rgba_mib"]
show("Elyra body+shards RGBA by action", [(k, f"{v:.2f}") for k, v in sorted(act.items(), key=lambda x: -x[1])])
loco = sum(act[a] for a in ("idle","walk","run","dash","talk","hurt","kneel") if a in act)
show("Elyra action subsets", [("locomotion+talk+hurt+kneel", f"{loco:.2f}"),
     ("attacks x3 + ultimate + death", f"{sum(act[a] for a in ('attack_dual','attack_sword','attack_scythe','ultimate','death') if a in act):.2f}")])

# non-overlapping waterfall from audit worst-resident model (always+briar+west)
# sequential excludes applied to shipped set; registry/region unchanged (6.63)
steps = [
 ("preview/capture", lambda p: "preview" in p or "engine_capture" in p),
 ("elyra_hd2d_volume+lane3_256 (unreferenced)", lambda p: "/elyra_hd2d_volume/" in p or "/elyra_lane3_256/" in p),
 ("elyra_hd2d_16dir (comment-only ref)", lambda p: "/elyra_hd2d_16dir/" in p),
 ("elyra_hd2d_8dir (1 tex runtime-ref: crystal_shard_2d)", lambda p: "/elyra_hd2d_8dir/" in p and "crystal_shard_2d" not in p),
 ("elyra_ch1 emissive+shadow+rig_layers (not loaded by controller)", lambda p: re.search(r'elyra_ch1/(emissive|shadow|rig_layers)/', p)),
 ("cast_ch1 unwired gens cast8dir/core8dir/idle8dir", lambda p: "/cast_ch1/" in p and re.search(r'(cast8dir|core8dir|idle8dir)', p)),
 ("cast_ch1 remaining unwired (enemy/boss _atlas+phases; alba/maren/nia wired kept)", lambda p: "/cast_ch1/" in p and not re.search(r'/(alba|maren|nia)_atlas\.png$', p)),
 ("npc_detailed duplicate 8dir atlases (tres uses frames)", lambda p: "npc_detailed" in p and "8dir" in p),
]
remaining = {r["path"]: r for r in shipped}
print("\n== waterfall (sequential, non-overlapping; shipped RGBA) ==")
print(f"  start shipped={mib(shipped):.2f} (audit worst-resident 2063.85 = always 2057.23 + briar 4.19 + west 2.44; shipped 2084.41 incl. screen-UI/registry not in always)")
for name, pred in steps:
    hit = [r for p, r in remaining.items() if pred(p)]
    for r in hit: del remaining[r["path"]]
    print(f"  -{mib(hit):8.2f} ({len(hit):3d} files) {name} -> remaining shipped {mib(remaining.values()):.2f}")
dr = collections.defaultdict(lambda: [0, 0.0])
for r in remaining.values():
    p = r["path"].split("/"); key = "/".join(p[:3]) if p[1] in ("characters","models") else "/".join(p[:2])
    dr[key][0] += 1; dr[key][1] += r["rgba_mib"]
show("remaining shipped by dir after waterfall", [(k, f"{v[0]}, {v[1]:.2f}") for k, v in sorted(dr.items(), key=lambda x: -x[1][1])])
reg = [r for r in shipped if r["path"].startswith("assets/models/registry/")]
show("registry shipped total (streamed per region, audit briar 4.19 + worst west 2.44)",
     [("files", len(reg)), ("rgba", f"{mib(reg):.2f}")])
screen = [r for r in shipped if r["path"].startswith(("assets/ui/skilltree/","assets/ui/settings/","assets/ui/inventory/","assets/ui/sanctuary/")) or r["path"].startswith("assets/ui/ui_")]
show("screen-UI shipped (excluded from audit always)", [("files", len(screen)), ("rgba", f"{mib(screen):.2f}")])
