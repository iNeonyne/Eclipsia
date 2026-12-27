#!/usr/bin/env python3
"""Ch1 next dressing batch: palette-control the 14 unplaced world-nature
props (34k-154k colours -> <=160, same MEDIANCUT method as
author_ch1_art256.py) + stage 4 already-controlled battlefield/marble
tiles unchanged. Alpha/silhouette/dimensions asserted identical to
source; palette semantics re-measured with asset_pipeline thresholds.
Output: Assets/Presentation/Ch1Next256 + Assets/Resources/Ch1Next256
(candidate, NOT integrated, NOT final; no level/code touched).
Idempotent: re-running reproduces byte-identical PNGs/manifest.
"""
import hashlib, json, os, re, shutil, uuid
import numpy as np
from PIL import Image, ImageDraw

HOME = os.path.expanduser("~")
SRC = f"{HOME}/workspace/your_files/city-world-assets"
OUTS = [f"{HOME}/workspace/Eclipsia/Assets/Presentation/Ch1Next256",
        f"{HOME}/workspace/Eclipsia/Assets/Resources/Ch1Next256"]
DOCS = f"{HOME}/workspace/Eclipsia/Docs"
META_TEMPLATE = (f"{HOME}/workspace/Eclipsia/Assets/Presentation/"
                 "CityWorld256/ENV_WoodenFootbridge_256.png.meta")

# name, source rel path, variant_of (states/variants, not new assets),
# ch1 use, proposed footprint u [w,d] + blocking (integrator decides)
BATCH = [
 ("ENV_MossyBoulderCluster_256","world-nature/03_mossy_boulder_cluster.png",None,"ridge/habitat boulders",[1.4,0.7],True),
 ("ENV_VineRuinWallChunk_256","world-nature/04_vine_ruin_wall_chunk.png",None,"battle-line ruin wall",[2.0,0.6],True),
 ("ENV_ShrubFloweringCream_256","world-nature/05_shrub_flowering_cream.png",None,"Briarford hedgerow/garden",[1.2,0.6],False),
 ("ENV_ShrubDry_256","world-nature/06_shrub_dry.png","ENV_ShrubFloweringCream_256","dry battlefield shrub (state variant)",[1.1,0.6],False),
 ("ENV_CorruptionSpikes_256","world-nature/07_corruption_spikes_cluster.png",None,"corruption hazard (purple, distinct from white crystal)",[1.6,0.8],True),
 ("ENV_CleansedSprout_256","world-nature/08_cleansed_sprout_cluster.png","ENV_CorruptionSpikes_256","cleansed-ground state pair vs corruption",[1.0,0.5],False),
 ("ENV_WarRemainsArmourStakes_256","world-nature/09_war_remains_armour_stakes.png",None,"Western battlefield remains",[1.5,0.7],False),
 ("ENV_AncientMilestone_256","world-nature/10_ancient_milestone_marker.png",None,"route milestone",[0.7,0.4],True),
 ("ENV_ShrubFloweringCreamB_256","world-nature/11_shrub_flowering_cream_variant_b.png","ENV_ShrubFloweringCream_256","tall-oval shrub variant",[0.8,0.5],False),
 ("ENV_MossyBoulderB_256","world-nature/12_mossy_boulder_variant_b.png","ENV_MossyBoulderCluster_256","upright boulder variant",[1.2,0.7],True),
 ("ENV_VineRuinWallB_256","world-nature/13_vine_ruin_wall_variant_b.png","ENV_VineRuinWallChunk_256","damaged/ivy ruin variant",[1.7,0.6],True),
 ("ENV_CorruptionSpikesB_256","world-nature/14_corruption_spikes_variant_b.png","ENV_CorruptionSpikes_256","low-wide corruption variant",[1.4,0.7],True),
 ("ENV_AncientMilestoneB_256","world-nature/15_ancient_milestone_variant_b.png","ENV_AncientMilestone_256","leaning/cracked milestone variant",[0.6,0.4],True),
 ("ENV_FootbridgeDamaged_256","world-nature/16_wooden_footbridge_variant_b.png","ENV_WoodenFootbridge_256 (integrated)","damaged footbridge variant (missing plank)",[1.9,0.9],False),
 ("TIL_AshBattlefield_256","terrain-tiles/tile_ash_battlefield.png",None,"battlefield ground",[2.0,1.0],False),
 ("TIL_AshBattlefieldB_256","terrain-tiles/tile_ash_battlefield_b.png","TIL_AshBattlefield_256","battlefield ground variant b",[2.0,1.0],False),
 ("TIL_MarblePlazaCracked_256","terrain-tiles/tile_marble_plaza_cracked.png",None,"ruined marble plaza ground",[2.0,1.0],False),
 ("TIL_MarblePlazaCrackedB_256","terrain-tiles/tile_marble_plaza_cracked_b.png","TIL_MarblePlazaCracked_256","marble plaza variant b",[2.0,1.0],False),
]

def quantize(im, colors=160):
    a = im.getchannel("A")
    rgb = Image.new("RGB", im.size, (0, 0, 0)); rgb.paste(im, mask=a)
    out = rgb.quantize(colors=colors, method=Image.MEDIANCUT).convert("RGBA")
    out.putalpha(a); return out

def measure(im):
    arr = np.asarray(im).astype(np.int16)
    r, g, b, a = arr[...,0], arr[...,1], arr[...,2], arr[...,3]
    op = a >= 250; n = int(op.sum())
    hist = im.getchannel("A").histogram()
    return {
        "colours": len({p[:3] for p in im.getdata() if p[3] > 0}),
        "semi_alpha_px": sum(hist[1:255]), "opaque_px": hist[255],
        "magenta_px": int((op & (r>200) & (b>200) & (g<80)).sum()),
        "vivid_purple_pct": round(100*int((op & (r>90) & (b>90) & (g<r*0.65) & (g<b*0.65)).sum())/max(n,1),3),
        "bright_red_pct": round(100*int((op & (r>170) & (g<70) & (b<70) & ((r-g)>110)).sum())/max(n,1),3),
        "vivid_navy_pct": round(100*int((op & (b>70) & (b>r*1.5) & (g<b*0.8) & (r<90)).sum())/max(n,1),3),
    }

def meta_text(name, pivot_y, folder="Presentation"):
    tpl = open(META_TEMPLATE).read()
    guid = uuid.uuid5(uuid.NAMESPACE_URL, "eclipsia256/ch1next/" + folder + "/" + name).hex
    tpl = re.sub(r"^guid: .*$", f"guid: {guid}", tpl, flags=re.M)
    tpl = tpl.replace("ENV_WoodenFootbridge_256_0", name + "_0")
    tpl = re.sub(r"spritePivot: \{x: 0\.5, y: [0-9.]+\}",
                 f"spritePivot: {{x: 0.5, y: {pivot_y}}}", tpl)
    assert "spritePixelsToUnits: 256" in tpl and "filterMode: 0" in tpl
    return tpl

def main():
    for o in OUTS: os.makedirs(o, exist_ok=True)
    records, fails = [], []
    for name, rel, variant_of, use, footprint, blocking in BATCH:
        src = Image.open(f"{SRC}/{rel}").convert("RGBA")
        is_tile = name.startswith("TIL_")
        before = measure(src)
        out = src if is_tile else quantize(src)  # tiles already 37-40 colours
        after = measure(out)
        # hard invariants
        assert out.size == src.size, name
        assert list(out.getchannel("A").getdata()) == list(src.getchannel("A").getdata()), name
        if is_tile:
            assert src.size == (512, 256) and after["opaque_px"] == 65536, name
        if after["colours"] > 160: fails.append(f"{name}: {after['colours']} colours")
        if after["semi_alpha_px"] or after["magenta_px"] > 20: fails.append(f"{name}: alpha/magenta")
        if after["vivid_purple_pct"] > 0.1 and "corruption" not in rel:
            fails.append(f"{name}: vivid purple {after['vivid_purple_pct']}%")
        if after["bright_red_pct"] > 2.0: fails.append(f"{name}: bright red {after['bright_red_pct']}%")
        if after["vivid_navy_pct"] > 10.0: fails.append(f"{name}: vivid navy {after['vivid_navy_pct']}%")
        # mean abs colour error on opaque px (quantization cost, honest)
        d = np.abs(np.asarray(src).astype(np.int16) - np.asarray(out).astype(np.int16))
        mae = round(float(d[..., :3][np.asarray(src)[..., 3] >= 250].mean()), 2)
        for o in OUTS:
            out.save(f"{o}/{name}.png", optimize=True)
            open(f"{o}/{name}.png.meta", "w").write(meta_text(name, 0.5 if is_tile else 0.0, o.split("/")[-2]))
        records.append({
            "name": name, "source": f"city-world-assets/{rel}",
            "status": "candidate-not-integrated-not-final", "ppu": 256,
            "canvas_px": list(src.size),
            "world_u": [round(src.width/256, 3), round(src.height/256, 3)],
            "pivot": [0.5, 0.5 if is_tile else 0.0],
            "variant_of": variant_of, "ch1_use": use,
            "proposed_footprint_u": footprint, "proposed_blocking": blocking,
            "colours_before": before["colours"], "colours_after": after["colours"],
            "quantize_mae": mae, **{k: after[k] for k in
                ("semi_alpha_px","magenta_px","vivid_purple_pct","bright_red_pct","vivid_navy_pct")},
            "resources_key": f"Ch1Next256/{name}",
            "sha256": hashlib.sha256(open(f"{OUTS[0]}/{name}.png","rb").read()).hexdigest()[:16],
        })
        print(f"{name}: {src.size} colours {before['colours']}->{after['colours']} "
              f"mae {mae} purple {after['vivid_purple_pct']}% red {after['bright_red_pct']}% navy {after['vivid_navy_pct']}%")
    manifest = {"status": "candidate-not-integrated-not-final", "ppu": 256,
        "note": "Palette-controlled next Ch1 dressing batch; see Docs/CH1-NEXT-BATCH-256.md. "
                "Variants/states grouped via variant_of, not new assets. Placement/collision = level team.",
        "assets": records}
    for o in OUTS:
        open(f"{o}/manifest_ch1next256.json", "w").write(json.dumps(manifest, indent=1))
        guid = uuid.uuid5(uuid.NAMESPACE_URL, "eclipsia256/ch1next/"+o.split("/")[-2]+"/manifest").hex
        open(f"{o}/manifest_ch1next256.json.meta", "w").write(
            f"fileFormatVersion: 2\nguid: {guid}\nTextScriptImporter:\n"
            "  externalObjects: {}\n  userData: \n  assetBundleName: \n  assetBundleVariant: \n")
    # contact sheets: props on white/dark; tiles iso-tiled 3x3-ish
    props = [r for r in records if r["name"].startswith("ENV_")]
    for bg, label in [((255,255,255),"white"), ((24,24,32),"dark")]:
        cols, cell = 5, 340
        rows = (len(props)+cols-1)//cols
        sheet = Image.new("RGB", (cols*cell, rows*(cell+22)), bg)
        d = ImageDraw.Draw(sheet)
        for i, r in enumerate(props):
            im = Image.open(f"{OUTS[0]}/{r['name']}.png").convert("RGBA")
            im.thumbnail((cell-16, cell-16))
            x, y = (i%cols)*cell, (i//cols)*(cell+22)
            sheet.paste(im, (x+(cell-im.width)//2, y+22+(cell-im.height)//2), im)
            d.text((x+6, y+5), r["name"].replace("_256",""), fill=(200,0,0) if label=="white" else (255,255,0))
        sheet.save(f"{DOCS}/ch1-next256-contact-{label}.png")
    sheet = Image.new("RGB", (1536, 1024), (40,40,40)); d = ImageDraw.Draw(sheet)
    for t, r in enumerate([r for r in records if r["name"].startswith("TIL_")]):
        im = Image.open(f"{OUTS[0]}/{r['name']}.png").convert("RGBA")
        ox, oy = (t%2)*768, (t//2)*512
        for row in range(3):
            for col in range(3):
                sheet.paste(im, (ox+col*256-128, oy+row*128+30), im)
        d.text((ox+8, oy+6), r["name"]+" iso-tiled", fill=(255,255,0))
    sheet.save(f"{DOCS}/ch1-next256-tiles-tiled.png")
    print(f"\n{len(records)} assets ({len(props)} props quantized, {len(records)-len(props)} tiles unchanged), fails={fails or 'none'}")
    assert not fails

if __name__ == "__main__":
    main()
