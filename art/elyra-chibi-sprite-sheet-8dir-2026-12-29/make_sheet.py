from PIL import Image, ImageDraw, ImageFont, ImageOps
import numpy as np, json, os
from scipy import ndimage
SRC="/home/hatch/workspace/user/files/1000536793_35_sc5o.png"
OUT="/home/hatch/workspace/Eclipsia/art/elyra-chibi-sprite-sheet-8dir-2026-12-29"
os.makedirs(f"{OUT}/cells",exist_ok=True)
im=Image.open(SRC).convert("RGB")
print("src",im.size)
# sample bg corners / edges
a0=np.asarray(im).astype(float)
BG=np.median(np.concatenate([a0[:40,:40].reshape(-1,3),a0[:40,-40:].reshape(-1,3),a0[-40:,:40].reshape(-1,3),a0[-40:,-40:].reshape(-1,3)]),axis=0)
print("BG",BG)
# 5 figures across 1536, labels above ~110
boxes=[(0,140,340,1024),(285,140,640,1024),(590,140,945,1024),(900,140,1255,1024),(1200,140,1536,1024)]
src_labels=["S","SE","E","NE","N"]
tight={}
for box,label in zip(boxes,src_labels):
    crop=im.crop(box); a=np.asarray(crop).astype(float)
    dist=np.sqrt(((a-BG)**2).sum(axis=2))
    alpha=np.clip((dist-8)/(26-8),0,1)
    mask=alpha>0.5
    lab,n=ndimage.label(mask)
    if n:
        sizes=ndimage.sum(mask,lab,range(1,n+1))
        main=int(np.argmax(sizes))+1
        keep_ids=[main]
        objs=ndimage.find_objects(lab)
        for i,sl in enumerate(objs):
            if sl is None or i+1==main: continue
            h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
            # halo only: wide flat component near top
            if sl[0].start<90 and w>=70 and h<=55 and sizes[i]>200:
                keep_ids.append(i+1)
        keep=np.isin(lab,keep_ids)
        print(label,'components',n,'keep',keep_ids)
    else:
        keep=mask
    alpha=np.where(keep,alpha,0)
    filled=ndimage.binary_fill_holes(keep)
    alpha=np.where(filled,np.maximum(alpha,1.0),alpha)
    rgba=np.dstack([np.asarray(crop),(alpha*255).astype(np.uint8)])
    keyed=Image.fromarray(rgba,"RGBA")
    ys,xs=np.where(alpha>0.05)
    print(label,"bbox",xs.min(),xs.max(),ys.min(),ys.max(),"px",(alpha>0.5).sum())
    t=keyed.crop((max(0,xs.min()-3),max(0,ys.min()-3),min(crop.width,xs.max()+4),min(crop.height,ys.max()+4)))
    tight[label]=t
    t.save(f"{OUT}/cells/source_{label}_tight.png")

CELL_W,CELL_H,PIVOT,TARGET_H=512,768,(256,744),700
order=[("S",None),("SE",None),("E",None),("NE",None),("N",None),("NW","NE"),("W","E"),("SW","SE")]
# manual x offsets to centre body mass (cape trails) - tuned by foot/centroid below print
cells={}
for label,mirror in order:
    base_label=mirror or label
    t=tight[base_label]
    scale=TARGET_H/t.height; nw=max(1,int(round(t.width*scale)))
    r=t.resize((nw,TARGET_H),Image.LANCZOS)
    if mirror:
        r=ImageOps.mirror(r)
    cell=Image.new("RGBA",(CELL_W,CELL_H),(0,0,0,0))
    # align alpha centroid x of lower 60% (body/legs) to pivot, clamped
    arr=np.asarray(r)[:,:,3].astype(float)
    lower=arr[int(TARGET_H*0.4):,:]
    xs=np.arange(nw)
    cx=float((lower.sum(axis=0)*xs).sum()/max(lower.sum(),1))
    x=int(round(PIVOT[0]-cx))
    x=max(-40,min(CELL_W-nw+40,x))
    y=PIVOT[1]-TARGET_H
    print(label,"mirror",mirror,"nw",nw,"centroid_cx",round(cx,1),"x",x)
    cell.alpha_composite(r,(x,y))
    cells[label]=(cell,[x,y,nw,TARGET_H])
    cell.save(f"{OUT}/cells/{order.index((label,mirror))+1}_{label}_512x768.png")

sheet=Image.new("RGBA",(CELL_W*8,CELL_H),(0,0,0,0))
manifest={"cell":[CELL_W,CELL_H],"pivot_in_cell":list(PIVOT),"baseline_y":744,"target_height_px":TARGET_H,
 "directions":[o[0] for o in order],"authored":["S","SE","E","NE","N"],"mirrored":{"NW":"NE","W":"E","SW":"SE"},
 "source":"user-supplied 5-view pixel chibi sheet workspace/user/files/1000536793_35_sc5o.png, dark background keyed",
 "status":"candidate only, not final/rig-ready, Gate 1A 0/18, no animation frames","cells":[]}
for i,(label,mirror) in enumerate(order):
    cell,bbox=cells[label]
    sheet.alpha_composite(cell,(i*CELL_W,0))
    manifest["cells"].append({"index":i+1,"direction":label,"mirror_of":mirror,
      "file":f"cells/{i+1}_{label}_512x768.png","rect_in_sheet":[i*CELL_W,0,CELL_W,CELL_H],
      "pivot_in_sheet":[i*CELL_W+256,744],"pivot_in_cell":[256,744],"figure_bbox_in_cell":bbox})
sheet.save(f"{OUT}/elyra_chibi_sprite_sheet_8dir_512x768.png")
json.dump(manifest,open(f"{OUT}/manifest.json","w"),indent=2)

# numbered proof 4x2, checker, no size variants
PW,PH=CELL_W*4, (CELL_H+70)*2
proof=Image.new("RGB",(PW,PH),(24,22,38)); d=ImageDraw.Draw(proof)
for row in range(2):
  for col in range(4):
    i=row*4+col; label=order[i][0]; cell=cells[label][0]
    ox,oy=col*CELL_W,row*(CELL_H+70)
    for yy in range(0,CELL_H,32):
      for xx in range(0,CELL_W,32):
        if ((xx//32)+(yy//32))%2==0: d.rectangle([ox+xx,oy+yy,ox+xx+31,oy+yy+31],fill=(52,50,72))
    proof.paste(cell,(ox,oy),cell)
d=ImageDraw.Draw(proof)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",44)
for row in range(2):
  for col in range(4):
    i=row*4+col; label,mirror=order[i]; ox,oy=col*CELL_W,row*(CELL_H+70)
    d.rectangle([ox,oy,ox+511,oy+767],outline=(255,210,80),width=3)
    d.line([ox,oy+744,ox+512,oy+744],fill=(255,60,60),width=3)
    d.line([ox+238,oy+744,ox+274,oy+744],fill=(0,255,200),width=4)
    d.line([ox+256,oy+726,ox+256,oy+762],fill=(0,255,200),width=4)
    txt=f"{i+1} {label}"+(f" (mirror {mirror})" if mirror else "")
    d.text((ox+18,oy+778),txt,fill=(255,255,255),font=font)
proof.save(f"{OUT}/numbered_proof_8dir_pivots_baseline.png")
open(f"{OUT}/README.md","w").write("""# Elyra chibi 8-dir sprite sheet candidate

Candidate only, not final/rig-ready. Gate 1A 0/18, strictly-final art 0. No animation frames yet.

- Sheet: `elyra_chibi_sprite_sheet_8dir_512x768.png` 4096x768 transparent RGBA, 8 cells 512x768.
- Order: 1 S, 2 SE, 3 E, 4 NE, 5 N, 6 NW (mirror NE), 7 W (mirror E), 8 SW (mirror SE).
- Pivot per cell (256,744), baseline y=744, figure height 700px halo-to-feet.
- Individual cells in `cells/`, `manifest.json` with rects/pivots/mirror source.
- Source: user-supplied 5-view pixel chibi sheet; dark background keyed by colour distance + hole fill.
- Flaws: keying fringe on black outfit/cape edges, halo diamond purple, proportions ~3 heads, mirrored directions flip asymmetric details, manual alpha cleanup needed before production.
""")
print("done")
