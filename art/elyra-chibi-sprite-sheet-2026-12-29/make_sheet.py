from PIL import Image, ImageDraw, ImageFont
import numpy as np, json, os
from scipy import ndimage
SRC="/home/hatch/workspace/imagine_media/media-generation-fist-show-me-front-back-sides-0-fa2eb956-06c4-4831-b780-ca252edd5511.webp"
OUT="/home/hatch/workspace/Eclipsia/art/elyra-chibi-sprite-sheet-2026-12-29"
im=Image.open(SRC).convert("RGB")
boxes=[(0,170,480,1280),(480,170,960,1280),(960,170,1440,1280),(1440,170,1920,1280)]
labels=["1_FRONT_S","2_SIDE_W","3_SIDE_E","4_BACK_N"]
BG=np.array([18.,16.,29.])
cells=[]
for box,label in zip(boxes,labels):
    crop=im.crop(box); a=np.asarray(crop).astype(float)
    dist=np.sqrt(((a-BG)**2).sum(axis=2))
    alpha=np.clip((dist-9)/(24-9),0,1)
    # keep largest component of alpha>0.5, plus halo (connected? halo separated from head!) keep components >200px
    mask=alpha>0.5
    lab,n=ndimage.label(mask)
    sizes=ndimage.sum(mask,lab,range(1,n+1))
    keep=np.isin(lab,[i+1 for i,s in enumerate(sizes) if s>150])
    alpha=np.where(keep,alpha,0)
    # fill enclosed holes
    filled=ndimage.binary_fill_holes(keep)
    alpha=np.where(filled,np.maximum(alpha,1.0),alpha)
    rgba=np.dstack([np.asarray(crop),(alpha*255).astype(np.uint8)])
    keyed=Image.fromarray(rgba,"RGBA")
    ys,xs=np.where(alpha>0.05)
    print(label,xs.min(),xs.max(),ys.min(),ys.max(),(alpha>0.5).sum())
    tight=keyed.crop((max(0,xs.min()-4),max(0,ys.min()-4),min(480,xs.max()+5),min(keyed.height,ys.max()+5)))
    tight.save(f"{OUT}/cells/{label}_tight.png"); cells.append((label,tight))

CELL_W,CELL_H,PIVOT,TARGET_H=512,768,(256,744),700
sheet=Image.new("RGBA",(CELL_W*4,CELL_H),(0,0,0,0))
manifest={"cell":[CELL_W,CELL_H],"pivot_in_cell":list(PIVOT),"baseline_y":744,"target_height_px":TARGET_H,"source":"concept candidate front/sides/back sheet","status":"candidate only, not final/rig-ready, Gate 1A 0/18","cells":[]}
normalized=[]
for i,(label,tight) in enumerate(cells):
    scale=TARGET_H/tight.height; nw=int(tight.width*scale)
    r=tight.resize((nw,TARGET_H),Image.LANCZOS)
    cell=Image.new("RGBA",(CELL_W,CELL_H),(0,0,0,0))
    a=np.asarray(tight)[:,:,3]; rows=a[-40:,:]>40; xs=np.where(rows.any(axis=0))[0]
    foot_cx=(xs.min()+xs.max())/2*scale if len(xs) else nw/2
    x=int(PIVOT[0]-foot_cx)+{'1_FRONT_S':0,'2_SIDE_W':42,'3_SIDE_E':-30,'4_BACK_N':0}[label]; y=PIVOT[1]-TARGET_H
    print(label,'foot_cx_scaled',foot_cx,'x',x)
    cell.alpha_composite(r,(x,y)); cell.save(f"{OUT}/cells/{label}_512x768.png")
    sheet.alpha_composite(cell,(i*CELL_W,0)); normalized.append(cell)
    manifest["cells"].append({"index":i+1,"label":label,"file":f"cells/{label}_512x768.png","rect_in_sheet":[i*CELL_W,0,CELL_W,CELL_H],"pivot_in_sheet":[i*CELL_W+256,744],"pivot_in_cell":[256,744],"figure_bbox_in_cell":[x,y,nw,TARGET_H]})
sheet.save(f"{OUT}/elyra_chibi_sprite_sheet_4dir_512x768.png")
json.dump(manifest,open(f"{OUT}/manifest.json","w"),indent=2)
# proof
proof=Image.new("RGB",(2048,858),(24,22,38)); d=ImageDraw.Draw(proof)
for yy in range(0,768,32):
 for xx in range(0,2048,32):
  if ((xx//32)+(yy//32))%2==0: d.rectangle([xx,yy,xx+31,yy+31],fill=(52,50,72))
proof.paste(sheet,(0,0),sheet); d=ImageDraw.Draw(proof)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",42)
for i,(label,_) in enumerate(cells):
 x0=i*512; d.rectangle([x0,0,x0+511,767],outline=(255,210,80),width=3)
 d.line([x0,744,x0+512,744],fill=(255,60,60),width=3)
 d.line([x0+238,744,x0+274,744],fill=(0,255,200),width=4); d.line([x0+256,726,x0+256,762],fill=(0,255,200),width=4)
 d.text((x0+18,780),label,fill=(255,255,255),font=font)
proof.save(f"{OUT}/numbered_proof_pivots_baseline.png")
# game size
field=Image.new("RGB",(1280,720),(122,168,92)); d=ImageDraw.Draw(field); d.rectangle([0,500,1280,720],fill=(96,140,72))
font2=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",30)
for j,hgt in enumerate([140,150,170]):
 fig=normalized[0].crop(normalized[0].getbbox()); s=hgt/fig.height; r=fig.resize((int(fig.width*s),hgt),Image.LANCZOS)
 field.paste(r,(140+j*260-r.width//2,560-hgt),r); d.text((100+j*260,580),f"{hgt}px",fill=(255,255,255),font=font2)
for j,idx in enumerate([2,3]):
 fig=normalized[idx].crop(normalized[idx].getbbox()); s=150/fig.height; r=fig.resize((int(fig.width*s),150),Image.LANCZOS)
 field.paste(r,(940+j*220-r.width//2,410),r); d.text((890+j*220,580),labels[idx],fill=(255,255,255),font=font2)
field.save(f"{OUT}/game_size_140_150_170.png")
# README
open(f"{OUT}/README.md","w").write("# Elyra chibi sprite sheet candidate\n\nCandidate only, not final/rig-ready. Gate 1A 0/18, strictly-final art 0.\n\n- Sheet: `elyra_chibi_sprite_sheet_4dir_512x768.png` 2048x768 transparent, 4 cells 512x768: 1 front S, 2 side W, 3 side E, 4 back N.\n- Pivot per cell (256,744), baseline y=744, figure height 700px halo-to-feet.\n- Individual cells in `cells/`, manifest.json with rects/pivots.\n- Source: concept candidate front/sides/back image; dark background keyed by colour distance + hole fill.\n- Flaws: keying fringe on black outfit/cape edges, no diagonals (SE/NE), no animation frames, proportions ~3 heads, halo diamond purple, manual alpha cleanup needed before production.\n")
print("done")
