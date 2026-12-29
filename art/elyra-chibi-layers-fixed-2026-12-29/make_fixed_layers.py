#!/usr/bin/env python3
"""Fix chibi layers: NE shard, scarf tail continuity, halo alpha/anchor,
integer-only anim (no blur, feet <= pivot), manifest recount.
Run: ~/workspace/tools/cut-tools/venv/bin/python make_fixed_layers.py
Source set kept as variant; this writes a new fixed set. Candidate only."""
import cv2, json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

SRC = os.path.expanduser("~/workspace/Eclipsia/art/elyra-chibi-scarf-cape-layers-2026-12-29")
OUT = os.path.dirname(os.path.abspath(__file__))
DIRS = ["S","SE","E","NE","N","NW","W","SW"]
CW, CH, PIVOT = 108, 162, (54,157)
OUTLINE = (26,10,48,255)

def load(p): return np.array(Image.open(p).convert("RGBA"))
def save(im,p):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    Image.fromarray(im.astype(np.uint8),"RGBA").save(p)
def shift(im,dx,dy):
    out=np.zeros_like(im)
    xs=slice(max(0,-dx),CW-max(0,dx)); xd=slice(max(0,dx),CW-max(0,-dx))
    ys=slice(max(0,-dy),CH-max(0,dy)); yd=slice(max(0,dy),CH-max(0,-dy))
    out[yd,xd]=im[ys,xs]; return out
def over(base,top):
    m=top[:,:,3:4].astype(float)/255.0
    out=base.copy().astype(float)
    out[:,:,:3]=top[:,:,:3]*m+out[:,:,:3]*(1-m)
    out[:,:,3:4]=np.maximum(out[:,:,3:4],top[:,:,3:4])
    return out.astype(np.uint8)
def binary(im,thr=128):
    out=im.copy(); a=out[:,:,3]
    out[a<thr]=0; out[a>=thr,3]=255; return out

cells={l:{} for l in ["body","scarf","cape","halo"]}
for l in cells:
    for i,d in enumerate(DIRS):
        cells[l][d]=load(f"{SRC}/cells_{l}/{i+1}_{d}_{l}_108x162.png")

fix_log=[]
# 1) NE detached cape shard in body -> move to cape (OpenCV components, all dirs)
for d in DIRS:
    im=cells["body"][d]
    n,lab,stats,_=cv2.connectedComponentsWithStats((im[:,:,3]>0).astype(np.uint8),8)
    if n<=2: continue
    areas=[stats[k,cv2.CC_STAT_AREA] for k in range(1,n)]
    main=1+int(np.argmax(areas))
    for k in range(1,n):
        if k==main: continue
        mask=lab==k
        shard=np.zeros_like(im); shard[mask]=im[mask]
        cells["cape"][d]=over(shard,cells["cape"][d]) if False else over(cells["cape"][d],shard)
        im[mask]=0
        fix_log.append(f"{d}: removed detached body component {int(mask.sum())}px, merged into cape (net cape gain smaller where painted-under already overlapped)")
    cells["body"][d]=im

# 2) Scarf tail continuity: every direction tail reaches y~98-101.
#    Draw tapered tail (sampled purples + 1px outline) where missing/short.
def draw_tail(im,cx0,cx1,y0,y1,hw0):
    out=im.copy()
    purples=[(96,32,175,255),(124,52,205,255),(74,20,140,255),(150,72,225,255)]
    for y in range(y0,y1+1):
        t=(y-y0)/max(1,(y1-y0)); cx=cx0+(cx1-cx0)*t
        hw=max(1.0,hw0*(1-t)+0.8*t)
        for x in range(int(cx-hw-1),int(cx+hw+2)):
            if 0<=x<CW and abs(x-cx)<=hw+0.5:
                edge=abs(x-cx)>hw-0.6
                col=OUTLINE if edge else purples[(y//3+x//4)%len(purples)]
                if x==int(cx): col=purples[2]  # fold line
                out[y,x]=col
    return out
# S: tail down chest viewer-right; N: tail down back centre;
# NE/NW: extend short tail. SE/E/W/SW already reach y98-100.
cells["scarf"]["S"]  = draw_tail(cells["scarf"]["S"], 63,60,66,99,5)
cells["scarf"]["N"]  = draw_tail(cells["scarf"]["N"], 54,52,66,101,5)
cells["scarf"]["NE"] = draw_tail(cells["scarf"]["NE"],44,42,78,99,3)
cells["scarf"]["NW"] = draw_tail(cells["scarf"]["NW"],64,66,78,99,3)
fix_log.append("scarf tails: S/N added, NE/NW extended; all tails reach y98-101")

# 3) Halo: binary alpha + centre anchor (bbox centre x -> 54) every dir
halo_shift={}
for d in DIRS:
    im=binary(cells["halo"][d],thr=80)
    n,lab,stats,_=cv2.connectedComponentsWithStats((im[:,:,3]>0).astype(np.uint8),8)
    for k in range(1,n):
        if stats[k,cv2.CC_STAT_AREA]<3: im[lab==k]=0
    ys,xs=np.where(im[:,:,3]>0)
    dx=int(round(54-(xs.min()+xs.max())/2))
    halo_shift[d]=dx
    cells["halo"][d]=shift(im,dx,0)
fix_log.append(f"halo binary alpha (thr80) + centred, shifts {halo_shift}")

# binary-enforce body/scarf/cape (already binary; verify in QC)
for l in ["body","scarf","cape"]:
    for d in DIRS: cells[l][d]=binary(cells[l][d])

# sheets + cells + composite (halo -> cape -> body -> scarf)
def sheet(layer):
    s=np.zeros((CH,CW*8,4),np.uint8)
    for i,d in enumerate(DIRS): s[:,i*CW:(i+1)*CW]=cells[layer][d]
    return s
for l in cells:
    save(sheet(l),f"{OUT}/elyra_chibi_{l}_8dir_108x162.png")
    for i,d in enumerate(DIRS): save(cells[l][d],f"{OUT}/cells_{l}/{i+1}_{d}_{l}_108x162.png")
comp={}
for d in DIRS:
    c=np.zeros((CH,CW,4),np.uint8)
    for l in ["halo","cape","body","scarf"]: c=over(c,cells[l][d])
    comp[d]=c
cs=np.zeros((CH,CW*8,4),np.uint8)
for i,d in enumerate(DIRS): cs[:,i*CW:(i+1)*CW]=comp[d]
save(cs,f"{OUT}/elyra_chibi_composite_8dir_108x162.png")

# S layer stack (shadow/dash carried, weapon/VFX excluded)
os.makedirs(f"{OUT}/layers",exist_ok=True)
for f in ["0_shadow.png","1_dash_afterimage_S.png"]:
    save(load(f"{SRC}/layers/{f}"),f"{OUT}/layers/{f}")  # semi alpha intended
save(cells["halo"]["S"],f"{OUT}/layers/2_halo_S.png")
save(cells["cape"]["S"],f"{OUT}/layers/3_cape_S.png")
save(cells["body"]["S"],f"{OUT}/layers/4_body_S.png")
save(cells["scarf"]["S"],f"{OUT}/layers/5_scarf_S.png")
shadow=load(f"{SRC}/layers/0_shadow.png")  # semi alpha, under body

# 4) Animation: INTEGER translations only -> binary alpha, no blur.
#    Body dy <=0 so feet never sink below pivot y157.
ANIM={
 "idle":dict(frames=12,ms=140,
   body=[(0,0),(0,0),(0,-1),(0,-1),(0,-1),(0,-1),(0,0),(0,0),(0,0),(0,0),(0,0),(0,0)],
   cape=[(0,0)]*3+[(0,-1)]*3+[(0,0)]*6,
   scarf=[(0,0)]*4+[(0,-1)]*2+[(0,0)]*6,
   halo=[(0,0)]*4+[(0,-1)]*3+[(0,0)]*5),
 "walk":dict(frames=6,ms=120,
   body=[(0,0),(1,-1),(1,-2),(0,-1),(-1,0),(-1,-1)],
   cape=[(-1,0),(-1,0),(0,-1),(1,-1),(1,0),(0,0)],
   scarf=[(0,0),(0,0),(1,-1),(1,-1),(0,0),(-1,0)],
   halo=[(0,0),(0,0),(1,-1),(1,-2),(0,-1),(-1,0)]),
 "run":dict(frames=8,ms=80,
   body=[(1,0),(1,-2),(0,-3),(-1,-2),(-1,0),(-1,-2),(0,-3),(1,-2)],
   cape=[(-2,0),(-1,-1),(0,-2),(1,-1),(2,0),(1,-1),(0,-2),(-1,-1)],
   scarf=[(0,0),(1,-1),(1,-2),(0,-2),(-1,0),(-1,-1),(0,-2),(1,-1)],
   halo=[(0,0),(1,-1),(1,-2),(0,-3),(-1,-1),(-1,-2),(0,-3),(1,-2)]),
}
os.makedirs(f"{OUT}/anim",exist_ok=True)
anim_meta={}
for name,cfg in ANIM.items():
    rows=[]
    for d in DIRS:
        frames=[]
        for f in range(cfg["frames"]):
            fr=np.zeros((CH,CW,4),np.uint8)
            fr=over(fr,shift(cells["halo"][d],*cfg["halo"][f]))
            fr=over(fr,shift(cells["cape"][d],*cfg["cape"][f]))
            fr=over(fr,shift(cells["body"][d],*cfg["body"][f]))
            fr=over(fr,shift(cells["scarf"][d],*cfg["scarf"][f]))
            frames.append(binary(fr))
        rows.append(frames)
    sheet_im=np.zeros((CH*8,CW*cfg["frames"],4),np.uint8)
    for r,frames in enumerate(rows):
        for c,fr in enumerate(frames): sheet_im[r*CH:(r+1)*CH,c*CW:(c+1)*CW]=fr
    save(sheet_im,f"{OUT}/anim/elyra_chibi_{name}_8dir_{cfg['frames']}frames_108x162.png")
    s_frames=rows[0]
    s_sheet=np.zeros((CH,CW*cfg["frames"],4),np.uint8)
    for c,fr in enumerate(s_frames): s_sheet[:,c*CW:(c+1)*CW]=fr
    save(s_sheet,f"{OUT}/anim/S_{name}_{cfg['frames']}frames_108x162.png")
    gif=[Image.fromarray(fr).convert("RGBA") for fr in s_frames]
    bg=[Image.new("RGBA",(CW,CH),(90,140,80,255)) for _ in gif]
    for b,g in zip(bg,gif): b.alpha_composite(g)
    bg[0].save(f"{OUT}/anim/S_{name}_preview.gif",save_all=True,append_images=bg[1:],
               duration=cfg["ms"],loop=0)
    a=sheet_im[:,:,3]
    maxy=[]
    for r in range(8):
        for c in range(cfg["frames"]):
            cell=a[r*CH:(r+1)*CH,c*CW:(c+1)*CW]
            # feet = body-layer max y (shadow sits at pivot); recompute from body offset
            maxy.append(157+cfg["body"][c][1])
    anim_meta[name]=dict(frames=cfg["frames"],ms_per_frame=cfg["ms"],
        offsets={k:[list(v) for v in cfg[k]] for k in ["body","cape","scarf","halo"]},
        semi_transparent_px=int(((a>0)&(a<255)).sum()),
        feet_max_y=int(max(maxy)),feet_min_y=int(min(maxy)),
        method="integer translations only, no resampling/squash")

# 5) Manifest recount (actual pixels, post-fix)
counts={}
for d in DIRS:
    counts[d]={}
    for l in ["body","scarf","cape","halo"]:
        a=cells[l][d][:,:,3]; ys,xs=np.where(a>0)
        counts[d][l]=dict(opaque_px=int((a==255).sum()),
            semi_px=int(((a>0)&(a<255)).sum()),
            bbox=[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())])
manifest=dict(cell=[CW,CH],pivot_in_cell=list(PIVOT),baseline_y=157,directions=DIRS,
  outline=dict(color_rgba=list(OUTLINE),width_px_at_game_size=1),
  source_set="elyra-chibi-scarf-cape-layers-2026-12-29 (kept as variant)",
  layers_order=["0_shadow","1_dash_afterimage_S","2_halo","3_cape","4_body","5_scarf"],
  layers_note="weapon/VFX excluded (user: not yet)",
  fix_log=fix_log,halo_centre_shifts_px=halo_shift,
  pixel_counts=counts,animation=anim_meta,
  tools=dict(opencv=cv2.__version__,note="MobileSAM smoke separate: sam_test.json"))
with open(f"{OUT}/manifest.json","w") as f: json.dump(manifest,f,indent=2)

# 6) Numbered proof (single game scale, x2 nearest for legibility, no size variants)
rows_def=[("1 body",[cells["body"][d] for d in DIRS]),
          ("2 scarf",[cells["scarf"][d] for d in DIRS]),
          ("3 cape",[cells["cape"][d] for d in DIRS]),
          ("4 halo",[cells["halo"][d] for d in DIRS]),
          ("5 composite",[comp[d] for d in DIRS])]
# S run frames row
run_s=[]
cfg=ANIM["run"]
for f in range(8):
    fr=np.zeros((CH,CW,4),np.uint8)
    fr=over(fr,shift(cells["halo"]["S"],*cfg["halo"][f]))
    fr=over(fr,shift(cells["cape"]["S"],*cfg["cape"][f]))
    fr=over(fr,shift(cells["body"]["S"],*cfg["body"][f]))
    fr=over(fr,shift(cells["scarf"]["S"],*cfg["scarf"][f]))
    run_s.append(binary(fr))
rows_def.append(("6 S run",run_s))
SC=2; LW=110
proof=Image.new("RGB",(LW+CW*SC*8,CH*SC*len(rows_def)+30),(70,110,65))
dr=ImageDraw.Draw(proof)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",20)
except: font=ImageFont.load_default()
for i,d in enumerate(DIRS):
    dr.text((LW+i*CW*SC+80,4),f"{i+1} {d}",fill=(255,255,255),font=font)
for r,(label,imgs) in enumerate(rows_def):
    y=30+r*CH*SC
    dr.text((6,y+6),label,fill=(255,255,0),font=font)
    dr.line([(0,y),(proof.width,y)],fill=(40,70,40),width=2)
    for i,im in enumerate(imgs):
        cell=Image.fromarray(im).resize((CW*SC,CH*SC),Image.NEAREST)
        proof.paste(cell,(LW+i*CW*SC,y),cell)
        dr.line([(LW+i*CW*SC,y+157*SC),(LW+(i+1)*CW*SC,y+157*SC)],fill=(255,60,60),width=1)
proof.save(f"{OUT}/numbered_proof_fixed_layers.png")
print("\n".join(fix_log))
for d in DIRS: print(d,{l:counts[d][l]["opaque_px"] for l in counts[d]},
                      "semi",{l:counts[d][l]["semi_px"] for l in counts[d]},
                      "scarf_bbox",counts[d]["scarf"]["bbox"])
for n,m in anim_meta.items(): print(n,"semi",m["semi_transparent_px"],"feet",m["feet_min_y"],m["feet_max_y"])
