#!/usr/bin/env python3
"""Eclipsia FREEZE FIX 2026-12-27 (internal, candidate not final, no publish).
Sync project canonical banner-fixed files back to ch1 source, rename
banner_cream->banner_navy, delete banner_rust + fence dupes from source,
fix transparent ghost bars, move test frames out of project assets,
declare exact-duplicate aliases, regen manifests + contact sheets,
verify source/project hash identity."""
import collections, hashlib, importlib.util, json, os, shutil
from PIL import Image, ImageDraw

W = os.path.expanduser("~/workspace")
CH1 = f"{W}/your_files/ch1-assets"
GAME = f"{W}/Eclipsia-Godot"
WEST = f"{GAME}/assets/world/west"
R = {"synced": [], "renamed": [], "deleted": [], "moved_out": [],
     "ghost_bars": {}, "aliases": {}, "mismatches": []}

def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def load(p): return json.load(open(p))
def dump(d, p):
    json.dump(d, open(p, "w"), indent=1); open(p, "a").write("\n")

# ---- 1. sync 18 project-canonical files back to ch1 source ----
SYNC = [
 ("buildings/west_gate_village_east.png", "buildings/"),
 ("buildings/west_gate_village_east_flip.png", "buildings/"),
 ("buildings/west_shrine_briarford.png", "buildings/"),
 ("buildings/west_shrine_briarford_flip.png", "buildings/"),
 ("buildings/west_shrine_western.png", "buildings/"),
 ("buildings/west_aldenmere_gate_sealed.png", "buildings/"),  # pediment cross erased, 2nd banner undyed
 ("buildings/west_sanctuary_shrine.png", "buildings/"),
 ("props/west_prop_banner.png", "props/"),
 ("props/west_prop_banner_flip.png", "props/"),
 ("props/west_prop_banner_broken.png", "props/"),
 ("props/west_prop_banner_cream.png", "props/"),  # renamed navy below
 ("props/west_prop_spear_cluster.png", "props/"),
 ("props/west_prop_battlefield_cluster.png", "props/"),
 ("props/west_prop_war_remains.png", "props/"),
 ("props/west_market_stall.png", "props/"),
 ("enemies/boss_corrupted_remnant.png", "cast_enemies_vfx_ui/enemies/"),
 ("enemies/boss_corrupted_remnant_phase66.png", "cast_enemies_vfx_ui/enemies/"),
 ("enemies/boss_corrupted_remnant_phase33.png", "cast_enemies_vfx_ui/enemies/"),
]
assert len(SYNC) == 18
for rel, dst in SYNC:
    src, out = f"{WEST}/{rel}", f"{CH1}/{dst}{os.path.basename(rel)}"
    if not os.path.exists(src):  # already renamed (banner_cream -> navy)
        src = src.replace("banner_cream", "banner_navy")
        out = out.replace("banner_cream", "banner_navy")
    before = sha(out) if os.path.exists(out) else None
    shutil.copy2(src, out)
    R["synced"].append({"file": rel, "source_before": before, "sha256": sha(out)})
    assert sha(src) == sha(out)

# ---- 2. banner_cream -> banner_navy (trio, both trees + .import) ----
for suf in ("", "_n", "_e"):
    old, new = f"west_prop_banner_cream{suf}.png", f"west_prop_banner_navy{suf}.png"
    for base in (f"{WEST}/props", f"{CH1}/props"):
        if os.path.exists(f"{base}/{old}"):
            os.replace(f"{base}/{old}", f"{base}/{new}"); R["renamed"].append(f"{base}/{old} -> {new}")
    imp = f"{WEST}/props/{old}.import"
    if os.path.exists(imp):
        txt = open(imp).read().replace(old, new)
        open(f"{WEST}/props/{new}.import", "w").write(txt); os.remove(imp)

# ---- 3. delete source dupes (hash-recorded) ----
DEL = [f"{CH1}/props/west_prop_banner_rust{s}.png" for s in ("", "_n", "_e")]
DEL += [f"{CH1}/buildings/west_fence_straight{s}.png" for s in ("", "_n", "_e", "_flip", "_flip_n", "_flip_e")]
DEL += [f"{CH1}/buildings/west_fence_end{s}.png" for s in ("", "_n", "_e")]
for p in DEL:  # canonical props/ copies remain; project already deleted these
    if os.path.exists(p):
        R["deleted"].append({"file": os.path.relpath(p, W), "sha256": sha(p)}); os.remove(p)

# ---- 4. ghost bars: regen translucent (were fully transparent) ----
spec = importlib.util.spec_from_file_location("make_ui", f"{CH1}/ui/_source/make_ui.py")
mu = importlib.util.module_from_spec(spec); spec.loader.exec_module(mu)
for kind, w, h in [("hp",420,36),("energy",360,28),("ult",360,32),("boss",640,40),("xp",420,18)]:
    name = f"bar_{kind}_ghost"
    mu.save(mu.bar(w, h, kind, "ghost"), "bars", name, nine=[28,28,8,8])
    shutil.copy2(f"{CH1}/ui/bars/{name}.png", f"{GAME}/assets/ui/bars/{name}.png")
    im = Image.open(f"{CH1}/ui/bars/{name}.png").convert("RGBA")
    a = im.split()[3]; px = list(a.getdata())
    R["ghost_bars"][name] = {"sha256": sha(f"{CH1}/ui/bars/{name}.png"),
        "nonzero_alpha_px": sum(1 for v in px if v > 0), "max_alpha": max(px)}
    assert R["ghost_bars"][name]["nonzero_alpha_px"] > 0

# ---- 5. test frames + QA sheets out of project assets ----
os.makedirs(f"{CH1}/cast_enemies_vfx_ui/test_frames", exist_ok=True)
TEST = [f"char_elyra_{k}_test_{i}.png" for k in ("idle","walk") for i in range(4)]
TEST += ["char_elyra_body_16dir_contact_sheet.png", "cast_side_by_side_light.png"]
for f in TEST:
    p = f"{WEST}/cast/{f}"
    if os.path.exists(p):
        dst = f"{CH1}/cast_enemies_vfx_ui/test_frames/{f}"
        if os.path.exists(dst): assert sha(p) == sha(dst), f
        else: shutil.copy2(p, dst)
        R["moved_out"].append({"file": f, "sha256": sha(p), "to": os.path.relpath(dst, W)})
        os.remove(p)
    if os.path.exists(p + ".import"): os.remove(p + ".import")

# ---- helpers for manifests ----
UNDYED = ("heraldry ruling (freeze fix 2026-12-27): max ONE navy banner "
          "(small red cross only) per prop/building; grey cloth is UNDYED "
          "extra cloth, not a banner/emblem, and is retained as such")
HERALDRY = {
 "west_gate_village_east": UNDYED, "west_gate_village_east_flip": UNDYED,
 "west_shrine_briarford": UNDYED, "west_shrine_briarford_flip": UNDYED,
 "west_shrine_western": UNDYED, "west_prop_spear_cluster": UNDYED,
 "west_prop_battlefield_cluster": UNDYED, "west_prop_war_remains": UNDYED,
 "west_aldenmere_gate_sealed": UNDYED + "; pediment cross erased (blank medallion), one navy banner left",
 "west_prop_banner": "one navy banner, small red cross only",
 "west_prop_banner_flip": "mirror of west_prop_banner; one navy banner, small red cross only",
 "west_prop_banner_broken": "one navy tattered banner, small red cross remnant",
 "west_prop_banner_navy": "renamed from west_prop_banner_cream (cloth is navy, small red cross); one navy banner",
 "boss_corrupted_remnant": "deep-navy tattered banner, one small muted red remnant, gold cross erased",
 "boss_corrupted_remnant_phase66": "deep-navy tattered banner, one small muted red remnant, gold cross erased",
 "boss_corrupted_remnant_phase33": "deep-navy tattered banner, one small muted red remnant, gold cross erased",
}

def refresh(entry, base):
    """Refresh sha/size/opaque for file/normal/emissive style keys."""
    for fk, sk in (("file","sha256"), ("normal","normal_sha256"), ("emissive","emissive_sha256"),
                   ("normal_file","normal_sha256"), ("emissive_file","emissive_sha256")):
        if entry.get(fk) and os.path.exists(os.path.join(base, entry[fk])):
            p = os.path.join(base, entry[fk])
            if sk in entry or fk == "file": entry[sk] = sha(p)
            if fk == "file":
                im = Image.open(p).convert("RGBA")
                if "size" in entry: entry["size"] = list(im.size)
                if "opaque" in entry: entry["opaque"] = sum(1 for v in im.split()[3].getdata() if v > 0)
                if "opaque_px" in entry: entry["opaque_px"] = sum(1 for v in im.split()[3].getdata() if v > 0)
                if "alpha_values" in entry: entry["alpha_values"] = sorted(set(im.split()[3].getdata()))
                if "nonbinary_alpha_px" in entry:
                    entry["nonbinary_alpha_px"] = sum(1 for v in im.split()[3].getdata() if 0 < v < 255)
    # cast/enemies: normal/emissive are sibling _normal/_emissive files
    if entry.get("file") and "normal_sha256" in entry and not entry.get("normal") and not entry.get("normal_file"):
        stem = entry["file"][:-4]
        for suf, sk in (("_normal","normal_sha256"), ("_emissive","emissive_sha256")):
            p = os.path.join(base, stem + suf + ".png")
            if os.path.exists(p): entry[sk] = sha(p)

def aliases_in(root):
    groups = collections.defaultdict(list)
    for dp, _, fs in os.walk(root):
        for f in fs:
            if f.endswith(".png"):
                p = os.path.join(dp, f)
                groups[sha(p)].append(os.path.relpath(p, root))
    return {k[:16]: sorted(v) for k, v in sorted(groups.items()) if len(v) > 1}

# ---- 6a. props manifest (source == project) ----
pm = load(f"{CH1}/props/manifest.json")
pm["assets"] = [a for a in pm["assets"] if a["name"] != "west_prop_banner_rust"]
for a in pm["assets"]:
    if a["name"] == "west_prop_banner_cream":
        a["name"] = "west_prop_banner_navy"
        a["file"] = "west_prop_banner_navy.png"; a["normal"] = "west_prop_banner_navy_n.png"
        a["emissive"] = "west_prop_banner_navy_e.png"
        a["source"] = str(a.get("source","")).replace("banner_cream", "banner_navy")
    if a["name"] in HERALDRY: a["heraldry"] = HERALDRY[a["name"]]
    refresh(a, f"{CH1}/props")
if not any(a["name"] == "west_market_stall" for a in pm["assets"]):
    base = next(a for a in pm["assets"] if a["name"] == "west_prop_market_stall")
    e = dict(base); e.update(name="west_market_stall", file="west_market_stall.png",
        normal=None, emissive=None,
        heraldry="batch10 stall alias id used by west_layout plaza slots; distinct diffuse from west_prop_market_stall, no banner")
    refresh(e, f"{CH1}/props"); pm["assets"].append(e)
pm["count"] = len(pm["assets"])
pm["notes"] = ("Candidate, not final; independent QC pending. No baked shadow/glow; "
  "emissive separate (_e black where unlit). " + UNDYED +
  ". west_prop_banner_rust deleted project+source 2026-12-27 (palette-swap duplicate, "
  "non-canonical colour). west_prop_banner_cream renamed west_prop_banner_navy 2026-12-27.")
pm["freeze_fix_2026_12_27"] = "banner-fixed project files synced to source; hashes refreshed; aliases declared"
pm["exact_duplicate_aliases"] = {k: v for k, v in aliases_in(f"{WEST}/props").items()}
dump(pm, f"{CH1}/props/manifest.json"); dump(pm, f"{WEST}/props/manifest.json")

# ---- 6b. buildings manifest (source; project has none) ----
bm = load(f"{CH1}/buildings/manifest.json")
bm["assets"] = [a for a in bm["assets"] if a["name"] not in
                ("west_fence_straight", "west_fence_straight_flip", "west_fence_end")]
for a in bm["assets"]:
    if a["name"] in HERALDRY: a["heraldry"] = HERALDRY[a["name"]]
    refresh(a, f"{CH1}/buildings")
if not any(a["name"] == "west_sanctuary_shrine" for a in bm["assets"]):
    base = next(a for a in bm["assets"] if a["name"] == "west_shrine_briarford")
    e = dict(base); e.update(name="west_sanctuary_shrine", id="west_sanctuary_shrine",
        file="west_sanctuary_shrine.png", normal_file=None, emissive_file=None,
        heraldry="batch10 sanctuary shrine fallback id (west_world sanctuary slots); no banner change in freeze fix")
    refresh(e, f"{CH1}/buildings"); bm["assets"].append(e)
bm["freeze_fix_2026_12_27"] = ("banner-fixed project files synced to source (incl. Aldenmere "
  "pediment cross erased); fence straight/end dupes deleted source (canonical props/west_prop_fence_*); "
  "hashes refreshed; aliases declared. " + UNDYED)
bm["exact_duplicate_aliases"] = aliases_in(f"{WEST}/buildings")
dump(bm, f"{CH1}/buildings/manifest.json")

# ---- 6c. west manifest (project, list) + cast source manifest ----
for mp, base, is_project in ((f"{WEST}/manifest.json", WEST, True),
                             (f"{CH1}/cast_enemies_vfx_ui/manifest.json",
                              f"{CH1}/cast_enemies_vfx_ui", False)):
    rows = load(mp)
    if is_project:  # test/QA frames no longer in project assets
        rows = [a for a in rows if "_test_" not in a["name"] and "contact_sheet" not in a["name"]]
    for a in rows:
        if a["name"] in HERALDRY: a["heraldry"] = HERALDRY[a["name"]]
        if not is_project and ("_test_" in a["name"] or "contact_sheet" in a["name"]):
            a["status"] = "test_only_not_in_project_assets"
            a["file"] = "test_frames/" + os.path.basename(a["file"])
            a["notes"] = (a.get("notes","") + " Freeze fix 2026-12-27: moved out of "
                          "project assets to cast_enemies_vfx_ui/test_frames/.").strip()
        refresh(a, base)
    dump(rows, mp)

# ---- 6d. vegetation aliases declaration (source == project hashes) ----
for mp in (f"{CH1}/vegetation/manifest.json", f"{WEST}/vegetation/manifest.json"):
    if os.path.exists(mp):
        d = load(mp)
        d["exact_duplicate_aliases"] = aliases_in(f"{WEST}/vegetation")
        d["alias_ruling"] = ("*_day.png are exact-duplicate day-variant aliases of the "
            "base file (loader classify _day -> day, first registration wins); shared "
            "_n/_e across palette variants are declared duplicates, retained for "
            "per-variant normal/emissive lookup. Freeze fix 2026-12-27.")
        assets = d.get("assets", [])
        for a in (assets.values() if isinstance(assets, dict) else assets):
            if isinstance(a, dict): refresh(a, os.path.dirname(mp))
        dump(d, mp)

# ---- 6e. UI manifests ghost entries ----
for mp in (f"{CH1}/ui/manifest.json", f"{GAME}/assets/ui/manifest.json"):
    rows = load(mp)
    for a in rows:
        if a["id"].endswith("_ghost"):
            p = os.path.join(os.path.dirname(mp), a["file"])
            a["sha256"] = sha(p); a["key"] = "none (RGBA direct, soft alpha)"
            a["alpha_policy"] = "soft_alpha_exempt: translucent ghost/damage-trail bar (alpha<=110); freeze fix 2026-12-27, was fully transparent after magenta-key cut"
            a["nonbinary_alpha_px"] = sum(1 for v in Image.open(p).convert("RGBA").split()[3].getdata() if 0 < v < 255)
            a["note"] = "ghost bar regenerated RGBA-direct; see ui/_source/make_ui.py save()"
    dump(rows, mp)

# ---- 7. contact sheets regen (source buildings/props) ----
def contact(folder, out, title):
    files = sorted(f for f in os.listdir(folder) if f.endswith(".png")
                   and not f.endswith(("_n.png", "_e.png")) and not f.startswith("contact_"))
    cols, cw, ch = 6, 300, 270
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols*cw, rows*ch + 30), (238,238,238))
    d = ImageDraw.Draw(sheet); d.text((8, 8), title, fill=(0,0,0))
    for i, f in enumerate(files):
        im = Image.open(os.path.join(folder, f)).convert("RGBA"); im.thumbnail((cw-12, ch-34))
        x, y = (i % cols)*cw, 30 + (i // cols)*ch
        sheet.paste(im, (x+6, y+24), im); d.text((x+6, y+6), f, fill=(0,0,0))
    sheet.save(out); return len(files)
R["contact"] = {
 "buildings": contact(f"{CH1}/buildings", f"{CH1}/buildings/contact_sheet_buildings.png",
                      "Eclipsia Ch1 buildings - freeze fix 2026-12-27 (candidate)"),
 "props": contact(f"{CH1}/props", f"{CH1}/props/contact_sheet_props.png",
                  "Eclipsia Ch1 props - freeze fix 2026-12-27 (candidate)")}

# ---- 8. verify source/project hash identity (canonical trees) ----
PAIRS = [(f"{CH1}/buildings", f"{WEST}/buildings"), (f"{CH1}/props", f"{WEST}/props"),
         (f"{CH1}/vegetation", f"{WEST}/vegetation"), (f"{CH1}/ground", f"{WEST}/ground"),
         (f"{CH1}/cast_enemies_vfx_ui/cast", f"{WEST}/cast"),
         (f"{CH1}/cast_enemies_vfx_ui/enemies", f"{WEST}/enemies"),
         (f"{CH1}/cast_enemies_vfx_ui/vfx", f"{WEST}/vfx"),
         (f"{CH1}/ui/bars", f"{GAME}/assets/ui/bars")]
checked = 0
for sdir, pdir in PAIRS:
    for f in sorted(os.listdir(pdir)):
        if not f.endswith(".png"): continue
        sp = os.path.join(sdir, f); checked += 1
        if not os.path.exists(sp): R["mismatches"].append(f"project-only {pdir}/{f}")
        elif sha(sp) != sha(os.path.join(pdir, f)): R["mismatches"].append(f"hash-diff {f}")
    for f in sorted(os.listdir(sdir)):
        if f.endswith(".png") and not f.startswith("contact_") and not os.path.exists(os.path.join(pdir, f)):
            R["mismatches"].append(f"source-only {sdir}/{f}")
R["hash_checked_project_pngs"] = checked
R["aliases"] = {"props": pm["exact_duplicate_aliases"], "buildings": bm["exact_duplicate_aliases"],
                "vegetation_count": len(aliases_in(f"{WEST}/vegetation"))}
os.makedirs(f"{GAME}/.qc/freeze_fix", exist_ok=True)
dump(R, f"{GAME}/.qc/freeze_fix/report.json")
print(json.dumps({k: (len(v) if isinstance(v, list) else v) for k, v in R.items()
                  if k not in ("synced","aliases")}, indent=1))
print("synced", len(R["synced"]), "mismatches", R["mismatches"])
