#!/usr/bin/env python3
"""Independent QC17: elyra-integrate-cycle17 manifest/loader (static only).

QC-authored; does NOT import/run maker builder or GDScript, writes nothing.
Recomputes every manifest fileinfo (sha256/bytes/dims/alpha bbox) from disk,
atlas geometry/VRAM/framing, dry-run composition, loader-contract simulation
in Python, and cross-checks README/loader claims + controller contract + D24.
Exit 1 if any check FAILs (expected: claim/contract defects, see README).
"""
import hashlib, json, os, re, sys
from collections import Counter, defaultdict
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
EV = os.path.join(ROOT, "studio/evidence/elyra-integrate-cycle17")
results = []
def check(cat, name, ok, detail=""):
    results.append((cat, name, bool(ok), detail))
    print(f"{'PASS' if ok else 'FAIL'} [{cat}] {name} {detail}".rstrip())

man = json.load(open(os.path.join(EV, "spriteframes-manifest.json")))
dry = json.load(open(os.path.join(EV, "dry-run-report.json")))
readme = open(os.path.join(EV, "README.md")).read()
loader = open(os.path.join(EV, "elyra_cycle17_loader.gd")).read()
builder = open(os.path.join(EV, "build_manifest_cycle17.py")).read()
gdlog = open(os.path.join(EV, "gdscript-check.txt")).read()
ctrl = open(os.path.join(ROOT, "game/scripts/hd2d/elyra_hd2d_controller.gd")).read()
anims = man["animations"]
DIRS8 = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]

# --- manifest structure / coverage (exact sets, not sums) ---
check("manifest", "schema/status", man["schema"] == "elyra-spriteframes-manifest/v1"
      and man["status"] == "PREP_ONLY_NOT_ADOPTED")
check("manifest", "41 anims / 211 frames", len(anims) == 41
      and sum(a["frame_count"] for a in anims) == 211
      and all(a["frame_count"] == len(a["frames"]) for a in anims))
check("manifest", "anim names unique", len({a["name"] for a in anims}) == 41)
exp = ({f"idle_{p.lower()}_{d}" for p in "ABC" for d in DIRS8}
       | {f"walk_{d}" for d in DIRS8}
       | {"attack_dual", "attack_dual_weapon", "attack_dual_trail",
          "static_s", "static_n", "static_w",
          "halo_damage_s", "halo_damage_n", "halo_damage_w"})
check("manifest", "exact anim name set", {a["name"] for a in anims} == exp)
spec = {"idle": (4, 6.0, True), "walk": (8, 8.0, True),
        "attack_dual": (11, 12.0, False), "static": (1, 1.0, False),
        "halo_damage": (5, 1.0, False)}
check("manifest", "per-action frames/fps/loop exact",
      all((a["frame_count"], a["fps"], a["loop"]) == spec[a["action"]] for a in anims))
check("manifest", "idle pose/dir fields exact",
      all(a["pose"] == a["name"][5].upper() and a["dir"] == a["name"].split("_", 2)[2]
          for a in anims if a["action"] == "idle"))
check("manifest", "frame indices sequential",
      all([f["index"] for f in a["frames"]] == list(range(a["frame_count"])) for a in anims))
trail = [a for a in anims if a["name"] == "attack_dual_trail"][0]
blanks = [f["index"] for f in trail["frames"] if f.get("blank_if_absent")]
check("manifest", "trail blanks f00/f01/f04/f07/f10, hit frames present",
      blanks == [0, 1, 4, 7, 10]
      and all(f["master"] for f in trail["frames"] if not f["blank_if_absent"])
      and all(f["cell"] is None for f in trail["frames"]))
check("manifest", "attack timing 11f@12fps=0.917s, hit labels f02/f05/f08/f09",
      abs(11 / 12 - 0.9167) < 0.001 and all(
          any(f["label"].startswith(h) for f in trail["frames"])
          for h in ("f02", "f05", "f08", "f09")))

# --- every fileinfo entry recomputed from disk ---
entries = []
def walk(o):
    if isinstance(o, dict):
        if "path" in o and "sha256" in o:
            entries.append(o)
        for v in o.values():
            walk(v)
    elif isinstance(o, list):
        for v in o:
            walk(v)
walk(man)
uniq = {e["path"]: e for e in entries}
bad = []
for path, e in sorted(uniq.items()):
    ap = os.path.join(ROOT, path)
    if not os.path.isfile(ap):
        bad.append(f"missing {path}"); continue
    data = open(ap, "rb").read()
    with Image.open(ap) as im:
        w, h = im.size
        bbox = im.convert("RGBA").getchannel("A").getbbox()
    got = {"w": w, "h": h, "bytes": len(data),
           "sha256": hashlib.sha256(data).hexdigest(),
           "alpha_bbox_exclusive": list(bbox) if bbox else None}
    for k, v in got.items():
        if e.get(k) != v:
            bad.append(f"{path} {k}: manifest={e.get(k)} disk={v}")
    # duplicate references to same path must agree with each other
for e in entries:
    if e != uniq[e["path"]]:
        bad.append(f"inconsistent duplicate entry {e['path']}")
check("files", f"all fileinfo recomputed ({len(entries)} entries, {len(uniq)} unique paths)",
      not bad, "; ".join(bad[:5]))
check("files", "cell 256x384 / master 512x768 dims",
      all((e["w"], e["h"]) in ((256, 384), (512, 768)) for e in uniq.values()))

# --- atlas geometry / pages / VRAM ---
regions = [(f["atlas"]["page"], f["atlas"]["col"], f["atlas"]["row"])
           for a in anims for f in a["frames"]]
check("atlas", "211 regions unique (page,col,row)", len(set(regions)) == 211)
check("atlas", "region_cell_px == col/row*cell",
      all(f["atlas"]["region_cell_px"] == [f["atlas"]["col"] * 256, f["atlas"]["row"] * 384, 256, 384]
          for a in anims for f in a["frames"]))
pages = man["proposed_atlas_pages"]
page_bad = []
for pg, v in pages.items():
    frames = [(a, f) for a in anims for f in a["frames"] if f["atlas"]["page"] == pg]
    cols = max(f["atlas"]["col"] for _, f in frames) + 1
    rows = max(f["atlas"]["row"] for _, f in frames) + 1
    w, h = cols * 256, rows * 384
    if not (v["cols"] == cols and v["rows"] == rows and v["page_px"] == [w, h]
            and v["anims"] == sorted({a["name"] for a, _ in frames})
            and v["rgba8_mib"] == round(w * h * 4 / 1048576, 3)
            and v["rgba8_mips_mib"] == round(w * h * 4 * 4 / 3 / 1048576, 3)
            and len(frames) == cols * rows):  # fully packed, no holes
        page_bad.append(pg)
check("atlas", "9 pages dims/anims/VRAM exact + fully packed", len(pages) == 9 and not page_bad,
      str(page_bad))
def mib(pred):
    return round(sum(v["rgba8_mips_mib"] for p, v in pages.items() if pred(p)), 2)
res = mib(lambda p: "idle_a" in p or "walk" in p or "static" in p or "halo" in p)
strm = mib(lambda p: "attack" in p)
check("atlas", "VRAM resident(1 pose) 57.0 / streamed 16.5 / all 105.5 MiB",
      (res, strm, mib(lambda p: True)) == (57.0, 16.5, 105.5), f"{res}/{strm}")
check("claim", "manifest residency: only chosen idle pose resident",
      sum(1 for a in anims if a["action"] == "idle" and a["residency"] == "resident") == 8,
      "all 24 idle anims (A+B+C) residency='resident'; 57.0MiB assumes 1 pose "
             "-> residency field contradicts VRAM/wiring plan (on-demand poses)")
check("claim", "README row=dir8 for all pages",
      all(f["atlas"]["row"] == DIRS8.index(a["dir"]) for a in anims for f in a["frames"]
          if a["action"] in ("idle", "walk"))
      and [a["frames"][0]["atlas"]["row"] for a in anims if a["action"] == "static"] == [0, 1, 2],
      "idle/walk row=dir8 PASS; static/halo rows compact 0/1/2 (s/n/w), attack row0 "
      "-- README grid wording omits exception (loader uses manifest row, so harmless)")

# --- framing recompute ---
def framing(action):
    bots, tops = [], []
    for a in anims:
        if a["action"] != action or (action == "attack_dual" and a["name"] != "attack_dual"):
            continue
        for f in a["frames"]:
            c = f.get("cell")
            if c and c.get("alpha_bbox_exclusive"):
                tops.append(c["alpha_bbox_exclusive"][1]); bots.append(c["alpha_bbox_exclusive"][3])
    return {"cell_bbox_top_min": min(tops), "cell_bbox_bottom_max": max(bots),
            "cell_bbox_bottom_values": sorted(set(bots))}
check("manifest", "framing_measured_cell recomputed exact",
      all(man["framing_measured_cell"][a] == framing(a)
          for a in ("idle", "walk", "attack_dual", "static", "halo_damage")))

# --- dry-run composition ---
kinds = Counter("fps" if c["check"].endswith("fps>0") else c["check"] for c in dry["checks"])
check("dryrun", "47/47 recount, errors empty, verdict PASS",
      dry["checks_passed"] == dry["checks_total"] == 47
      and all(c["ok"] for c in dry["checks"]) and dry["errors"] == [] and dry["verdict"] == "PASS")
check("dryrun", "composition = 41 fps + names + regions + 4 coverage sums",
      kinds["fps"] == 41 and len(dry["checks"]) == 47, str(dict(kinds)))
check("dryrun", "pages/framing identical to manifest",
      dry["proposed_atlas_pages"] == pages
      and dry["framing_measured_cell"] == man["framing_measured_cell"])
check("claim", "dry-run 'simulates loader logic' (builder comment/README)",
      any(k in builder.split("# ---- loader dry-run")[1] for k in
          ("_group_for", "missing_page", "blank_if_absent", "has_animation", "duplicate_anim")),
      "builder dry-run has no grouping/alias/pose-filter/blank/missing-page/validate logic; "
      "region check tautological (pages derived from max col/row, then unconditional True)")

# --- loader contract simulation (QC python mirror of loader.gd logic) ---
def simulate(pose, present_pages):
    groups = defaultdict(dict); errors = []
    for a in anims:
        name = a["name"]
        group = ("weapon" if name == "attack_dual_weapon" else
                 "trail" if name == "attack_dual_trail" else
                 "halo" if name.startswith("halo_damage_") else "body")
        if a["action"] == "idle" and a["pose"] != pose:
            continue
        anim_name = "idle_" + a["dir"] if name.startswith("idle_") else name
        if anim_name in groups[group]:
            errors.append(f"duplicate_anim:{anim_name}"); continue
        n = 0
        for f in a["frames"]:
            if f.get("blank_if_absent") and f.get("master") is None:
                n += 1; continue
            if f["atlas"]["page"] not in present_pages:
                errors.append(f"missing_page:{f['atlas']['page']}")
            n += 1
        groups[group][anim_name] = n
    for d in DIRS8:
        for act in ("idle", "walk"):
            if groups["body"].get(f"{act}_{d}", 0) == 0:
                errors.append(f"missing_anim:{act}_{d}")
    return groups, errors
allpages = set(pages)
for pose in "ABC":
    g, e = simulate(pose, allpages)
    check("loader-sim", f"pose {pose}: body20/weapon1/trail1/halo3, frames 110/11/11/15, no errors",
          {k: len(v) for k, v in g.items()} == {"body": 20, "weapon": 1, "trail": 1, "halo": 3}
          and [sum(g[k].values()) for k in ("body", "weapon", "trail", "halo")] == [110, 11, 11, 15]
          and e == [], str(e[:3]))
g, e = simulate("A", set())
check("loader-sim", "all pages absent -> errors (not silent), idle/walk still named w/ blanks",
      len(e) == 142 and g["body"]["idle_s"] == 4, f"errors={len(e)} (147 pose-filtered frames - 5 trail blanks)")
check("loader", "static: schema+pose gate, alias, blank, region bounds, warnings present",
      all(s in loader for s in ('elyra-spriteframes-manifest/v1', 'idle_pose not in ["A", "B", "C"]',
          '"idle_" + String(anim["dir"])', "blank_if_absent", "region_outside_page",
          "attack_dual:front34_only", "missing_anim:")))
check("claim", "loader header: build() returns {} if required page absent",
      "return _result({})" in loader and loader.count("missing_page") > 0
      and "frames.add_frame(anim_name, blank)" not in loader.split("missing_page")[1][:200],
      "missing page -> blank frames + errors + ok=false, groups still returned; "
      "caller ignoring ok/errors gets half-built invisible anims (contract mismatch)")
check("claim", "loader fail-closed on malformed manifest",
      'anim["name"]' not in loader and 'anim["fps"]' not in loader and 'frame["atlas"]' not in loader,
      "direct indexing anim[name/fps/loop/dir], frame[atlas], atlas[page/col/row] -> "
      "runtime error, not errors[]; also negative col/row unchecked")
check("claim", "_validate covers attack/static/halo/frame-counts",
      all(s in loader.split("func _validate")[1].split("func _group_for")[0]
          for s in ('has_animation("attack', 'has_animation("static', 'has_animation("halo')),
      "_validate checks only idle/walk presence; attack named 'attack_dual' (no _<dir8> "
      "controller suffix) passes validation silently, warnings only")
check("claim", "gdscript-check.txt evidences parse PASS (command/exit/errors)",
      bool(re.search(r"check-only|exit|PASS|error", gdlog, re.I)),
      f"log is banner only ({len(gdlog.strip().splitlines())} lines); no command/exit code recorded")
check("loader", "no load() of art, no game/ wiring, pages absent in game/",
      "= load(" not in loader and "preload(" not in loader
      and not os.path.exists(os.path.join(ROOT, "game/assets/characters/elyra_cycle17"))
      and "ElyraCycle17Loader" not in ctrl)

# --- controller contract + D24 cross-check ---
check("controller", "ACTION_SPEC idle[4,6,T] walk[4,8,T] attack_dual[4,14,F], CELL/FEET/PAGE_DIR",
      '"idle": [4, 6.0, true], "walk": [4, 8.0, true]' in ctrl
      and '"attack_dual": [4, 14.0, false]' in ctrl
      and "const CELL := Vector2i(256, 384)" in ctrl
      and "const FEET_PIVOT := Vector2(128, 368)" in ctrl
      and 'const PAGE_DIR := "res://assets/characters/elyra_ch1/"' in ctrl
      and man["controller_contract_today"]["action_spec"] ==
          {"idle": [4, 6.0, True], "walk": [4, 8.0, True], "attack_dual": [4, 14.0, False]})
check("claim", "shard blocker consistent with D24 (crystals ditched/0 idle, weapon OPEN)",
      "direction lock + controller show 12" not in readme
      and "direction lock + current controller show 12" not in json.dumps(man),
      "README/manifest blocker 7: 'direction lock + controller show 12 white shards' -- "
      "lock D24 is opposite for idle (0, ditched/paused, weapon OPEN); controller code "
      "still defaults 12 ON. Reconciliation = decision+code change, not just pose metadata")
check("readme", "blockers: look/colour-layers/registration/palette/halo/weapon/derived stated",
      all(s in readme for s in ("Look verdict owed", "Colour vs layers", "Registration mismatch",
          "off-palette", "double-draws", "single-direction", "not authored turnaround",
          "NOT RUN", "explicit go")))

fails = [r for r in results if not r[2]]
print(f"\nQC17 checks: {len(results) - len(fails)}/{len(results)} PASS, {len(fails)} FAIL")
for cat, name, _, _ in fails:
    print(f"  FAIL [{cat}] {name}")
sys.exit(1 if fails else 0)
