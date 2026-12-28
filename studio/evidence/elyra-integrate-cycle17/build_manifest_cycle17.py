#!/usr/bin/env python3
"""Elyra cycle17 integration PREP: build SpriteFrames manifest + loader dry-run.

Code-only. Reads candidate PNGs under studio/evidence/, writes ONLY this
folder (spriteframes-manifest.json, dry-run-report.json/.md). Copies no
assets into game/, adopts nothing, touches no git/workflows. Adoption of
any frame into the shipped tree needs the user's explicit go (look verdict
owed on every source set).

Sources (honest provenance, see README.md):
  layers  elyra-final-cycle16/layers   front/back/side semantic layers,
                                       halo h0-h4, registered feet 736/368
  colour  elyra-final-cycle16/colour   ALTERNATE look, composites only,
                                       diverges from layers lane (blocker)
  idle    elyra-idlefix-cycle16        s/n/w x poses A/B/C x f0-f3
          elyra-8dir-cycle16           se/e/ne/nw/sw DERIVED (cycle15 base)
  walk    elyra-final-cycle15/walk     S/N/W/E x f0-f7 (no cycle16 cardinal)
          elyra-8dir-cycle16/walk      SE/SW/NE/NW DERIVED-3/4
  weapon  elyra-final-cycle15/weapon-dual  dual daggers, 11f, 1 direction
          (no cycle16 weapon set exists; latest available, labelled as such)
"""
import hashlib, json, os, sys
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.dirname(os.path.abspath(__file__))
EV = "studio/evidence"
DIRS8 = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]  # controller row order
errors, warnings = [], []

def rel(p): return os.path.relpath(p, ROOT)

def fileinfo(path, expect=None):
    """path relative to repo root. Records dims/bytes/sha256/alpha bbox."""
    ap = os.path.join(ROOT, path)
    if not os.path.isfile(ap):
        errors.append(f"MISSING {path}")
        return {"path": path, "missing": True}
    with Image.open(ap) as im:
        w, h = im.size
        alpha = im.convert("RGBA").getchannel("A")
        bbox = alpha.getbbox()  # exclusive max, None if fully transparent
    if expect and (w, h) != expect:
        errors.append(f"DIMS {path}: {(w, h)} != {expect}")
    data = open(ap, "rb").read()
    return {"path": path, "w": w, "h": h, "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "alpha_bbox_exclusive": list(bbox) if bbox else None}

CELL, MASTER = (256, 384), (512, 768)
anims = []

def add_anim(name, action, direction, fps, loop, residency, source_set,
             provenance, frames, page, row, notes=None, pose=None):
    for i, fr in enumerate(frames):
        fr["index"] = i
        fr["atlas"] = {"page": page, "col": i, "row": row,
                       "region_cell_px": [i * 256, row * 384, 256, 384]}
    anims.append({
        "name": name, "action": action, "pose": pose, "dir": direction,
        "fps": fps, "loop": loop, "residency": residency,
        "source_set": source_set, "provenance": provenance,
        "frame_count": len(frames), "frames": frames,
        "notes": notes or []})

# ---- idle: poses A/B/C x 8 dirs x f0-f3 (composite cells; master layers) --
for pose in "ABC":
    for row, d in enumerate(DIRS8):
        frames = []
        for f in range(4):
            if d in ("s", "n", "w"):
                base = f"{EV}/elyra-idlefix-cycle16"
                src = "elyra-idlefix-cycle16"
                prov = "grounded cardinal, cycle16 tear fix (inverse warp)"
            else:
                base = f"{EV}/elyra-8dir-cycle16/idle"
                src = "elyra-8dir-cycle16"
                prov = ("DERIVED-MIRROR of w" if d == "e" else
                        "DERIVED-3/4 remap of cycle15 cardinal (pre-idlefix base)")
            frames.append({
                "cell": fileinfo(f"{base}/cell256/{pose}/{d}/elyra_idle{pose}_{d}_f{f}_256x384.png", CELL),
                "master": fileinfo(f"{base}/master512/{pose}/{d}/elyra_idle{pose}_{d}_f{f}_512x768.png", MASTER),
                "layers_master_only": {
                    lyr: fileinfo(f"{base}/master512/{pose}/{d}/layers/elyra_idle{pose}_{d}_f{f}_{lyr}_512x768.png", MASTER)
                    for lyr in ("body", "scarf", "halo", "core")},
            })
        add_anim(f"idle_{pose.lower()}_{d}", "idle", d, 6.0, True, "resident",
                 src, prov, frames,
                 f"res://assets/characters/elyra_cycle17/atlas/elyra_idle_{pose.lower()}_body.png",
                 row, pose=pose,
                 notes=["layer taxonomy body/scarf/halo/core; no skirt layer, "
                        "no runtime cell layers (downscale owed if layered runtime)"])

# ---- walk: 8 dirs x f0-f7 --------------------------------------------------
for row, d in enumerate(DIRS8):
    D = d.upper()
    frames = []
    for f in range(8):
        if D in ("S", "N", "W", "E"):
            base, src = f"{EV}/elyra-final-cycle15/walk", "elyra-final-cycle15/walk"
            prov = ("DERIVED-MIRROR of W (cycle15)" if D == "E" else
                    "procedural warp cardinal (cycle15; no cycle16 cardinal walk)")
            cell = f"{base}/frames/{D}/elyra_walk_{D}_f{f}_256x384.png"
            master = f"{base}/frames/{D}/elyra_walk_{D}_f{f}_512x768.png"
            layers = {lyr: fileinfo(f"{base}/layers/{D}/elyra_walk_{D}_f{f}_{lyr}_512x768.png", MASTER)
                      for lyr in ("skirt", "body", "scarf")}
        else:
            base, src = f"{EV}/elyra-8dir-cycle16/walk", "elyra-8dir-cycle16/walk"
            prov = "DERIVED-3/4 remap of cycle15 cardinal walk"
            cell = f"{base}/frames/{D}/elyra_walk_{D}_f{f}_256x384.png"
            master = f"{base}/frames/{D}/elyra_walk_{D}_f{f}_512x768.png"
            layers = {lyr: fileinfo(f"{base}/layers/{D}/elyra_walk_{D}_f{f}_{lyr}_512x768.png", MASTER)
                      for lyr in ("skirt", "body", "scarf")}
        frames.append({"cell": fileinfo(cell, CELL),
                       "master": fileinfo(master, MASTER),
                       "layers_master_only": layers})
    add_anim(f"walk_{d}", "walk", d, 8.0, True, "resident", src, prov, frames,
             "res://assets/characters/elyra_cycle17/atlas/elyra_walk_body.png",
             row, notes=["8 frames vs current controller spec walk=[4,8fps]: "
                         "ACTION_SPEC change owed",
                         "layer taxonomy skirt/body/scarf; halo+core baked into body"])

# ---- weapon: dual attack, single 3/4-front direction, 11 frames -----------
WPN = [("f00", "ready"), ("f01", "hit1_anticipate"), ("f02", "hit1_slash"),
       ("f03", "hit1_follow"), ("f04", "hit2_anticipate"), ("f05", "hit2_backhand"),
       ("f06", "hit2_follow"), ("f07", "hit3_cross_windup"), ("f08", "hit3_cross"),
       ("f09", "hit4_finisher"), ("f10", "recover")]
WB = f"{EV}/elyra-final-cycle15/weapon-dual"
for kind, page_name, cell_fmt, notes in [
    ("attack_dual", "elyra_attack_dual_body.png",
     WB + "/attack/cell256/elyra_dual_{}_{}_256x384.png",
     ["composite body+weapon; single direction only, no 8-dir weapon set"]),
    ("attack_dual_weapon", "elyra_attack_dual_weapon.png",
     WB + "/attack/weapon-layer/elyra_dual_{}_{}_weapon_256x384.png",
     ["separate held-dagger layer; hidden in idle (no floating crystals)"]),
]:
    frames = [{"label": f"{a}_{b}",
               "cell": fileinfo(cell_fmt.format(a, b), CELL),
               "master": fileinfo(cell_fmt.format(a, b).replace("cell256", "master512")
                                  .replace("_256x384", "_512x768")
                                  .replace("/weapon-layer/", "/weapon-layer/"), MASTER)}
              for a, b in WPN]
    add_anim(kind, "attack_dual", "front34", 12.0, False, "streamed",
             "elyra-final-cycle15/weapon-dual",
             "cycle15 candidate (NO cycle16 weapon set exists); body poses "
             "pre-date cycle16 colour/layers registration",
             frames, f"res://assets/characters/elyra_cycle17/atlas/{page_name}", 0,
             notes=notes + ["11 frames vs controller attack_dual=[4,14fps]; "
                            "12fps ~= 0.92s chain, timing lock owed",
                            "hit frames f02/f05/f08/f09 for combat markers"])
# trail: master only, present on hit frames only -> blank cells elsewhere
trail_frames = []
for a, b in WPN:
    p = f"{WB}/attack/trail-layer/elyra_dual_{a}_{b}_trail_512x768.png"
    present = os.path.isfile(os.path.join(ROOT, p))
    trail_frames.append({"label": f"{a}_{b}", "cell": None,
                         "master": fileinfo(p, MASTER) if present else None,
                         "blank_if_absent": not present})
add_anim("attack_dual_trail", "attack_dual", "front34", 12.0, False, "streamed",
         "elyra-final-cycle15/weapon-dual", "optional slash-trail effect layer",
         trail_frames,
         "res://assets/characters/elyra_cycle17/atlas/elyra_attack_dual_trail.png", 0,
         notes=["master only: cell downscale owed; loader inserts generated "
                "transparent frame where blank_if_absent (keeps phase lock)"])

# ---- static views + halo damage from cycle16 layers -----------------------
LB = f"{EV}/elyra-final-cycle16/layers"
VIEW_DIR = {"front": "s", "back": "n", "side": "w"}  # side faces left = w
for view_row, (view, d) in enumerate(VIEW_DIR.items()):
    layers_cell = {lyr: fileinfo(f"{LB}/elyra_{view}_{lyr}_cell_256x384.png", CELL)
                   for lyr in ("skirt", "body", "scarf", "core-glow")}
    layers_cell.update({f"halo_h{i}": fileinfo(
        f"{LB}/elyra_{view}_halo_h{i}_cell_256x384.png", CELL) for i in range(5)})
    add_anim(f"static_{d}", "static", d, 1.0, False, "resident",
             "elyra-final-cycle16/layers",
             "registered semantic layers, composite order skirt>body>scarf>core-glow>halo",
             [{"label": view,
               "cell": fileinfo(f"{LB}/elyra_{view}_cell_256x384.png", CELL),
               "master": fileinfo(f"{LB}/elyra_{view}_master_512x768.png", MASTER),
               "layers_cell": layers_cell}],
             f"res://assets/characters/elyra_cycle17/atlas/elyra_static_body.png",
             view_row,
             notes=["only s/n/w views exist; e/diagonals have no semantic layer split",
                    "core-glow empty on front/side by design (spine core back-only)"])
    add_anim(f"halo_damage_{d}", "halo_damage", d, 1.0, False, "resident",
             "elyra-final-cycle16/layers",
             "H0 full -> H4 gone; story stage selected by frame index, never played",
             [{"label": f"h{i}",
               "cell": fileinfo(f"{LB}/elyra_{view}_halo_h{i}_cell_256x384.png", CELL),
               "master": fileinfo(f"{LB}/elyra_{view}_halo_h{i}_512x768.png", MASTER)}
              for i in range(5)],
             "res://assets/characters/elyra_cycle17/atlas/elyra_halo_damage.png",
             view_row,
             notes=["BLOCKER: halo is baked into idle/walk composites, and this "
                    "halo set is static-view only; overlaying it double-draws. "
                    "Needs per-frame halo separation or h0-h4 composite variants"])

# ---- colour lane: alternate static look, NOT in default frame set ---------
CB = f"{EV}/elyra-final-cycle16/colour"
alternates = [{"view": v, "dir": VIEW_DIR[v],
               "cell": fileinfo(f"{CB}/elyra_{v}_cell_256x384.png", CELL),
               "master": fileinfo(f"{CB}/elyra_{v}_master_512x768.png", MASTER)}
              for v in VIEW_DIR]

# ---- aggregate framing per action (cell alpha bbox bottoms/tops) ----------
def framing(action):
    bots, tops = [], []
    for a in anims:
        if a["action"] != action:
            continue
        if action == "attack_dual" and a["name"] != "attack_dual":
            continue
        for fr in a["frames"]:
            c = fr.get("cell")
            if c and c.get("alpha_bbox_exclusive"):
                tops.append(c["alpha_bbox_exclusive"][1])
                bots.append(c["alpha_bbox_exclusive"][3])
    return {"cell_bbox_top_min": min(tops) if tops else None,
            "cell_bbox_bottom_max": max(bots) if bots else None,
            "cell_bbox_bottom_values": sorted(set(bots))}

pages = {}
for a in anims:
    for fr in a["frames"]:
        pg = fr["atlas"]["page"]
        pages.setdefault(pg, {"cols": 0, "rows": 0, "anims": set()})
        pages[pg]["cols"] = max(pages[pg]["cols"], fr["atlas"]["col"] + 1)
        pages[pg]["rows"] = max(pages[pg]["rows"], fr["atlas"]["row"] + 1)
        pages[pg]["anims"].add(a["name"])
for pg, v in pages.items():
    w, h = v["cols"] * 256, v["rows"] * 384
    v.update({"page_px": [w, h], "rgba8_mib": round(w * h * 4 / 1048576, 3),
              "rgba8_mips_mib": round(w * h * 4 * 4 / 3 / 1048576, 3),
              "anims": sorted(v["anims"])})

manifest = {
    "schema": "elyra-spriteframes-manifest/v1",
    "cycle": "elyra-integrate-cycle17 (prep only)",
    "status": "PREP_ONLY_NOT_ADOPTED",
    "adoption_gate": "No frame may be copied into game/ or shipped without "
                     "the user's explicit go; look/identity verdict owed on "
                     "every source set. This manifest references evidence "
                     "paths only; proposed res:// pages do not exist yet.",
    "runtime_cell_px": [256, 384], "master_px": [512, 768],
    "dirs8_row_order": DIRS8,
    "controller_contract_today": {
        "file": "game/scripts/hd2d/elyra_hd2d_controller.gd",
        "page_dir": "res://assets/characters/elyra_ch1/",
        "cell_px": [256, 384], "feet_pivot_cell_px": [128, 368],
        "action_spec": {"idle": [4, 6.0, True], "walk": [4, 8.0, True],
                        "attack_dual": [4, 14.0, False]},
        "anim_naming": "<action>_<dir8>, AtlasTexture region col=frame row=dir"},
    "framing_measured_cell": {a: framing(a) for a in
                              ("idle", "walk", "attack_dual", "static", "halo_damage")},
    "aliases": {"idle_<dir>": "UNRESOLVED: pose A/B/C selection owed; loader "
                              "takes explicit pose param, no silent default canon",
                "attack_dual_<dir>": "UNRESOLVED: only front34 exists; other dirs "
                                     "must fall back (current art) or mirror by "
                                     "explicit design call, never silently"},
    "animations": anims,
    "proposed_atlas_pages": pages,
    "alternate_look_colour_lane": {
        "status": "BLOCKED_DECISION",
        "why": "colour lane (crimson eyes, desaturated purple, shortened scarf, "
               "black lift, spine channel, 124-col palette) and layers lane "
               "(registration+semantic split, shared-128 palette, old colours) "
               "are divergent edits of cycle15; neither contains the other. "
               "Adopting either look requires merging/re-splitting the other "
               "lane's work first. Colour composites listed for reference only.",
        "static_views": alternates},
    "blockers_and_gaps": [
        "LOOK VERDICT owed (user) on layers/colour/idlefix/8dir/walk/weapon candidates.",
        "COLOUR vs LAYERS divergence (see alternate_look_colour_lane).",
        "REGISTRATION mismatch: layers/static feet cell y=368 (controller pivot) "
        "but idle/walk cell bbox bottoms reach 374-378 (see framing_measured_cell); "
        "unify to one feet line before adoption or accept per-action pivot offsets.",
        "PALETTE: idlefix masters FAIL --elyra-final vs shared-128 (off-palette); "
        "remap owed. 8dir derived from pre-idlefix cycle15 idle (tear-fix not in base).",
        "HALO damage cannot overlay baked-halo composites (see halo_damage notes).",
        "WEAPON single-direction, cycle15 body poses, placeholder-remnant artefacts "
        "noted in its README; sword/scythe paused, no run/dash/hurt/talk/kneel/death/"
        "ultimate in candidate sets -> those actions stay on current art (mixed look) "
        "or are owed as new sets.",
        "LAYER taxonomy inconsistent: idle body/scarf/halo/core, walk skirt/body/scarf, "
        "static skirt/body/scarf/core-glow/halo_h0-h4; runtime cell layers exist only "
        "for static + weapon. Composite-first runtime recommended (README).",
        "SHARD reconciliation: direction lock + current controller show 12 white "
        "shards as separate sprites, but candidate idle/walk bodies have zero "
        "crystals baked and weapon is held daggers. Adoption must state how the "
        "12-shard layer poses over the new bodies (metadata re-author owed), "
        "not silently drop or double-stack it.",
        "DERIVED diagonals/east are remap/mirror candidates, not authored turnaround.",
    ],
}
with open(os.path.join(OUT, "spriteframes-manifest.json"), "w") as fh:
    json.dump(manifest, fh, indent=1)

# ---- loader dry-run (simulates elyra_cycle17_loader.gd logic in Python) ---
checks = []
def check(name, ok, detail=""):
    checks.append({"check": name, "ok": bool(ok), "detail": detail})
    if not ok: errors.append(f"DRYRUN {name}: {detail}")

names = [a["name"] for a in anims]
check("anim names unique", len(names) == len(set(names)), f"{len(names)} anims")
for a in anims:
    check(f"{a['name']} fps>0", a["fps"] > 0)
    for fr in a["frames"]:
        pg = pages[fr["atlas"]["page"]]
        x, y, w, h = fr["atlas"]["region_cell_px"]
        if not (x + w <= pg["page_px"][0] and y + h <= pg["page_px"][1]):
            check(f"{a['name']} f{fr['index']} region in page", False)
check("all atlas regions inside proposed pages", True)
check("idle coverage 3 poses x 8 dirs x 4f",
      sum(a["frame_count"] for a in anims if a["action"] == "idle") == 96)
check("walk coverage 8 dirs x 8f",
      sum(a["frame_count"] for a in anims if a["action"] == "walk") == 64)
check("attack_dual composite+weapon+trail 11f each",
      all(a["frame_count"] == 11 for a in anims if a["action"] == "attack_dual"))
check("halo_damage h0-h4 x s/n/w",
      sum(a["frame_count"] for a in anims if a["action"] == "halo_damage") == 15)
resident = [p for p in pages if "idle_a" in p or "walk" in p or "static" in p or "halo" in p]
streamed = [p for p in pages if "attack" in p]
def mib(ps): return round(sum(pages[p]["rgba8_mips_mib"] for p in ps), 2)
report = {
    "dry_run": "python simulation of loader contract; no engine run, no assets copied",
    "animations": len(anims),
    "frames_total": sum(a["frame_count"] for a in anims),
    "checks_passed": sum(c["ok"] for c in checks), "checks_total": len(checks),
    "checks": checks, "errors": errors, "warnings": warnings,
    "framing_measured_cell": manifest["framing_measured_cell"],
    "vram_estimate_rgba8_mips_mib": {
        "resident_one_idle_pose+walk+static+halo": mib(resident),
        "streamed_attack_dual_3_pages": mib(streamed),
        "all_proposed_pages": mib(list(pages)),
        "note": "uncompressed RGBA8 + full mip chain; ETC2/ASTC import would cut ~4x. "
                "Loading all 3 idle poses resident is not recommended."},
    "proposed_atlas_pages": pages,
    "verdict": "PASS" if not errors else "FAIL",
}
with open(os.path.join(OUT, "dry-run-report.json"), "w") as fh:
    json.dump(report, fh, indent=1)
lines = ["# Elyra cycle17 loader dry-run report", "",
         f"Verdict: **{report['verdict']}** (manifest/loader-contract simulation; "
         "engine playback NOT RUN, nothing adopted)", "",
         f"- Animations: {len(anims)}  Frames: {report['frames_total']}  "
         f"Checks: {report['checks_passed']}/{report['checks_total']}",
         f"- VRAM est. (RGBA8+mips): resident 1 idle pose+walk+static+halo "
         f"{report['vram_estimate_rgba8_mips_mib']['resident_one_idle_pose+walk+static+halo']} MiB; "
         f"streamed attack {report['vram_estimate_rgba8_mips_mib']['streamed_attack_dual_3_pages']} MiB; "
         f"all pages {report['vram_estimate_rgba8_mips_mib']['all_proposed_pages']} MiB",
         "", "## Framing measured (runtime cell alpha bbox)", ""]
for k, v in manifest["framing_measured_cell"].items():
    lines.append(f"- {k}: top>={v['cell_bbox_top_min']} bottoms={v['cell_bbox_bottom_values']}")
lines += ["", "## Errors", ""] + ([f"- {e}" for e in errors] or ["- none"])
lines += ["", "## Proposed atlas pages (do not exist; adoption-gated)", ""]
for p, v in sorted(pages.items()):
    lines.append(f"- `{p}` {v['page_px'][0]}x{v['page_px'][1]} "
                 f"({v['rgba8_mips_mib']} MiB w/mips) anims={len(v['anims'])}")
open(os.path.join(OUT, "dry-run-report.md"), "w").write("\n".join(lines) + "\n")
print(f"anims={len(anims)} frames={report['frames_total']} "
      f"checks={report['checks_passed']}/{report['checks_total']} errors={len(errors)}")
for e in errors[:20]: print("ERROR", e)
sys.exit(1 if errors else 0)
