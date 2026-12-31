#!/usr/bin/env python3
"""Concept -> character fine-tune tools (generated/script, no hand-drawn).

Subcommands:
  anchor-sheet  parametric proportion/anchor guide PNG + JSON spec
  simplify-check  will a concept survive 128px? measured flags, not art QC
  sprite-check  160-cell sprite mechanical gate (anchor survival proxies)
  variant       deterministic palette variants (easy variants, no redraw)
  compare-routes  weighted 2D vs 3D vs hybrid decision from measured inputs

Pillow + numpy only. Mechanical checks never replace independent QC
(current bar 85+85) or owner verdict. POCO proof is not a lane blocker.
"""
import argparse, colorsys, json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

CELL, SPRITE_H, ANCHOR = 160, 128, (80, 144)

def load_rgba(p):
    return Image.open(p).convert("RGBA")

def alpha_bbox(a):
    ys, xs = np.where(a > 8)
    if len(xs) == 0: return None
    return int(xs.min()), int(ys.min()), int(xs.max())+1, int(ys.max())+1

def colours(img):
    a = np.asarray(img)
    m = a[...,3] > 8
    if not m.any(): return 0, []
    px = a[m][:, :3]
    uniq, counts = np.unique(px, axis=0, return_counts=True)
    order = np.argsort(-counts)
    return len(uniq), [(tuple(map(int,uniq[i])), int(counts[i])) for i in order]

def erode(mask):
    m = mask.copy()
    m[1:,:] &= mask[:-1,:]; m[:-1,:] &= mask[1:,:]
    m[:,1:] &= mask[:,:-1]; m[:,:-1] &= mask[:,1:]
    return m

def anchor_sheet(heads, out_png, out_json, name="character"):
    """Guide at x4: cell, baseline, head units, anchor zones."""
    s, W, H = 4, CELL*4, CELL*4
    img = Image.new("RGBA", (W,H), (24,24,32,255)); d = ImageDraw.Draw(img)
    top = (ANCHOR[1]-SPRITE_H)*s; base = ANCHOR[1]*s; cx = ANCHOR[0]*s
    d.rectangle([0,0,W-1,H-1], outline=(90,90,110,255), width=2)
    head = SPRITE_H/heads
    zones = {}
    for i in range(int(heads)+1):
        y = top + i*head*s
        d.line([0,y,W,y], fill=(70,120,180,255), width=2)
        d.text((8,y+4), f"{i} head", fill=(180,210,255,255))
    # anchor zones in sprite px: (x0,y0,x1,y1) relative cell
    hz = head
    zones = {
      "halo": [cx//s-22, ANCHOR[1]-SPRITE_H-14, cx//s+22, ANCHOR[1]-SPRITE_H+2],
      "face": [cx//s-11, int(ANCHOR[1]-SPRITE_H+hz*0.35), cx//s+11, int(ANCHOR[1]-SPRITE_H+hz*0.95)],
      "scarf_clasp": [cx//s-8, int(ANCHOR[1]-SPRITE_H+hz*1.0), cx//s+8, int(ANCHOR[1]-SPRITE_H+hz*1.35)],
      "cape_hem": [cx//s-30, ANCHOR[1]-34, cx//s+30, ANCHOR[1]-4],
      "blade_hand": [cx//s+16, int(ANCHOR[1]-SPRITE_H+hz*1.7), cx//s+34, int(ANCHOR[1]-SPRITE_H+hz*2.2)],
      "feet": [cx//s-18, ANCHOR[1]-10, cx//s+18, ANCHOR[1]],
    }
    cols = {"halo":(240,200,80),"face":(240,120,120),"scarf_clasp":(180,120,255),
            "cape_hem":(255,110,60),"blade_hand":(120,220,255),"feet":(140,255,160)}
    for k,(x0,y0,x1,y1) in zones.items():
        d.rectangle([x0*s,y0*s,x1*s,y1*s], outline=cols[k]+(255,), width=3)
        d.text((x0*s+4,y0*s+4), k, fill=cols[k]+(255,))
    d.line([0,base,W,base], fill=(255,255,255,255), width=3)
    d.line([cx,0,cx,H], fill=(255,255,255,120), width=1)
    img.save(out_png)
    spec = {"name":name,"heads":heads,"head_px":round(head,2),"cell":CELL,
      "sprite_h":SPRITE_H,"anchor":ANCHOR,"zones_sprite_px":zones,
      "min_feature_px":{"eye_w":4,"eye_h":3,"halo_thickness":2,"halo_break":3,
        "halo_air_gap":3,"clasp":5,"cape_tongue_w":8,"blade_w":4,"trim":2},
      "rules":["anchors exaggerated before conversion, never after",
        "face: red eye+lash+brow+mouth only, no nose detail/no blush",
        "halo: chunky segments, visible breaks in EVERY view incl front",
        "cape: 5-7 large irregular flame tongues, narrow magenta, no stripes",
        "dark-on-dark anchors need rim/value separation >=40 luminance",
        "concept simplified sheet must pass simplify-check before sprite build"]}
    Path(out_json).write_text(json.dumps(spec,indent=2))
    return spec

def simplify_check(path):
    img = load_rgba(path); a = np.asarray(img)[...,3]
    bb = alpha_bbox(a)
    if not bb: return {"pass":False,"flags":["empty alpha"]}
    crop = img.crop(bb)
    # scale crop to sprite height 128 (what conversion must survive)
    w = max(1, round(crop.width*SPRITE_H/crop.height))
    small = crop.resize((w,SPRITE_H), Image.LANCZOS)
    arr = np.asarray(small); m = arr[...,3] > 128
    ncols,_ = colours(small)
    # thin-feature survival: fraction of mask surviving 1px erosion
    surv = float(erode(m).sum()/max(1,m.sum()))
    # dark merge: share of opaque pixels luminance <45
    lum = arr[...,:3].astype(float) @ [0.299,0.587,0.114]
    dark = float(((lum<45)&m).sum()/max(1,m.sum()))
    # edge density: gradient magnitude proxy
    gx = np.abs(np.diff(lum,axis=1)); edge = float((gx>40).mean())
    flags=[]
    if ncols>400: flags.append(f"colour explosion {ncols} at 128px: simplify palette/gradients")
    if surv<0.55: flags.append(f"thin features vanish: erosion survival {surv:.2f} <0.55 (halo/trim/face at risk)")
    if dark>0.45: flags.append(f"dark merge {dark:.2f}: bodysuit/cape/scarf/hair will merge, add rim/value separation")
    if edge>0.18: flags.append(f"detail noise edge density {edge:.2f}: cut detail, enlarge anchors")
    if w>110: flags.append(f"silhouette too wide {w}px at 128h: cape/blade will clip 160 cell")
    return {"file":str(path),"bbox":bb,"scaled_w":w,"colours_at_128":ncols,
      "erosion_survival":round(surv,3),"dark_share":round(dark,3),
      "edge_density":round(edge,3),"flags":flags,"pass":not flags}

def sprite_check(path, max_colours=34):
    img = load_rgba(path); a=np.asarray(img); m=a[...,3]>8
    bb=alpha_bbox(a[...,3]); ncols,_=colours(img)
    flags=[]
    if img.size!=(CELL,CELL): flags.append(f"cell {img.size} != 160x160")
    if not bb: flags.append("empty")
    else:
        h=bb[3]-bb[1]
        if abs(bb[3]-ANCHOR[1])>2: flags.append(f"feet baseline {bb[3]} != anchor 144±2")
        if not (110<=h<=150): flags.append(f"bbox height {h} outside 110-150 (128 + halo headroom)")
    semi=float(((a[...,3]>8)&(a[...,3]<247)).mean())
    if semi>0.005: flags.append(f"semi-transparent fringe {semi:.3f}: binary alpha required")
    if ncols>max_colours: flags.append(f"colours {ncols} > {max_colours}")
    surv=float(erode(m).sum()/max(1,m.sum())) if m.any() else 0
    if surv<0.5: flags.append(f"thin-feature survival {surv:.2f}: halo/trim likely broken")
    return {"file":str(path),"size":img.size,"bbox":bb,"colours":ncols,
      "semi_alpha_share":round(semi,4),"erosion_survival":round(surv,3),
      "flags":flags,"pass":not flags}

def variant(path, out_dir, count=4, hue_step=0.08):
    """Deterministic hue-rotate variants of saturated pixels only.
    Skin/dark outline protected by saturation+value gates."""
    img=load_rgba(path); a=np.asarray(img).astype(float)
    out=Path(out_dir); out.mkdir(parents=True,exist_ok=True); made=[]
    for i in range(1,count+1):
        b=a.copy(); rgb=b[...,:3]/255.0
        mx=rgb.max(2); mn=rgb.min(2); sat=np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)
        gate=(sat>0.35)&(mx>0.15)&(b[...,3]>8)
        ys,xs=np.where(gate)
        for y,x in zip(ys,xs):
            h,s,v=colorsys.rgb_to_hsv(*rgb[y,x])
            r,g,bl=colorsys.hsv_to_rgb((h+hue_step*i)%1.0,s,v)
            b[y,x,:3]=[r*255,g*255,bl*255]
        p=out/f"variant_{i:02d}.png"; Image.fromarray(b.astype(np.uint8)).save(p); made.append(str(p))
    return made

def compare_routes(data):
    """data: {route:{identity,consistency_8dir,animation_cost,variants,normal_quality}} 0-10, cost lower better inverted here as ease."""
    w={"identity":0.35,"consistency_8dir":0.25,"animation_ease":0.15,"variants":0.15,"normal_quality":0.10}
    scored={r:round(sum(w[k]*float(v.get(k,0)) for k in w),2) for r,v in data.items()}
    best=max(scored,key=scored.get) if scored else None
    return {"scores":scored,"recommended":best,"weights":w,
      "rule":"decide on measured identity+8dir consistency first; cost never overrides identity"}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest="cmd",required=True)
    p=sub.add_parser("anchor-sheet"); p.add_argument("--heads",type=float,default=3.7)
    p.add_argument("--name",default="elyra"); p.add_argument("--out",default="anchor_sheet.png")
    p.add_argument("--json",default="anchor_spec.json")
    for n in ("simplify-check","sprite-check"):
        p=sub.add_parser(n); p.add_argument("files",nargs="+")
    p=sub.add_parser("variant"); p.add_argument("file"); p.add_argument("--out",default="variants")
    p.add_argument("--count",type=int,default=4)
    p=sub.add_parser("compare-routes"); p.add_argument("json_file")
    a=ap.parse_args()
    if a.cmd=="anchor-sheet": print(json.dumps(anchor_sheet(a.heads,a.out,a.json,a.name),indent=2))
    elif a.cmd=="simplify-check":
        r=[simplify_check(f) for f in a.files]; print(json.dumps(r,indent=2))
        sys.exit(0 if all(x["pass"] for x in r) else 1)
    elif a.cmd=="sprite-check":
        r=[sprite_check(f) for f in a.files]; print(json.dumps(r,indent=2))
        sys.exit(0 if all(x["pass"] for x in r) else 1)
    elif a.cmd=="variant": print(json.dumps(variant(a.file,a.out,a.count),indent=2))
    elif a.cmd=="compare-routes":
        print(json.dumps(compare_routes(json.loads(Path(a.json_file).read_text())),indent=2))

if __name__=="__main__": main()
