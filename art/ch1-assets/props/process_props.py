import json, shutil, subprocess, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance
from scipy import ndimage
from pathlib import Path
D=Path.home()/"workspace/your_files/ch1-assets/props"; RAW=D/"raw"
GODOT=Path.home()/"workspace/Eclipsia-Godot/assets/world/west/props"; GODOT.mkdir(parents=True,exist_ok=True)
B10=Path.home()/"workspace/your_files/ch1-assets/batch10"
SHEETS={
 "A":("media-generation-high-detail-clustered-pixel-ar-0-b89cbb05-2e80-40c6-a9d3-8aa41df9cc22.webp",3,3,
   ["west_prop_crater","west_prop_column_tall","west_prop_column_ruined","west_prop_column_fallen","west_prop_banner_broken","west_prop_war_remains","west_prop_spear_cluster","west_prop_corruption_spike",None]),
 "B":("media-generation-high-detail-clustered-pixel-ar-0-c98f5b02-de4b-47a7-8833-9dc086308d21.webp",3,3,
   ["west_prop_route_marker","west_prop_rock","west_prop_rubble_large","west_prop_fence_gate","west_prop_crates_barrels","west_prop_signpost","west_prop_grave_stone","west_prop_carry_pot",None]),
 "C":("media-generation-high-detail-clustered-pixel-ar-0-22c57f2b-eaed-44db-a64d-ee3e782ef369.webp",2,3,
   ["west_prop_cart","west_prop_haystack","west_prop_shared_table","west_prop_repair_bench","west_prop_trader_cart","west_prop_wall_broken"]),
 "D":("media-generation-high-detail-clustered-pixel-ar-0-f631da82-3eb8-4da9-b26d-18ef90c79aa1.webp",3,3,
   ["west_prop_fence_corner","west_prop_fence_end","west_prop_lamp_double","west_prop_signpost_short","west_prop_banner_navy"  # sheet cell was cream cloth; heraldry fix A recoloured navy + small red cross (freeze_fix.py syncs canonical),"west_prop_barrel_cluster","west_prop_crates_stack","west_prop_rock_flowers",None]),
}
REUSE={"west_prop_banner":"west_banner_pole","west_prop_well":"west_well","west_prop_fence_straight":"west_fence_straight","west_prop_lamp_post":"west_lamp_post","west_prop_market_stall":"west_market_stall"}
EMISSIVE_WARM={"west_prop_lamp_post","west_prop_lamp_double"}  # amber glass
EMISSIVE_VIOLET={"west_prop_corruption_spike"}

def despill_choke(rgba):
    a=rgba.copy(); rgb=a[...,:3].astype(np.int16); alpha=a[...,3]>0
    m=np.minimum(rgb[...,0],rgb[...,2])-rgb[...,1]
    for _ in range(2):
        edge=alpha & ~ndimage.binary_erosion(alpha)
        alpha=alpha & ~(edge&(m>40))
    band=alpha & ~ndimage.binary_erosion(alpha,iterations=2)
    excess=np.clip(m-10,0,None)
    for c in (0,2): rgb[...,c]=np.where(band,rgb[...,c]-excess,rgb[...,c])
    return np.dstack([np.clip(rgb,0,255).astype(np.uint8),(alpha*255).astype(np.uint8)])
def trim(rgba,pad=4):
    ys,xs=np.where(rgba[...,3]>0)
    y0,y1,x0,x1=max(0,ys.min()-pad),min(rgba.shape[0],ys.max()+1+pad),max(0,xs.min()-pad),min(rgba.shape[1],xs.max()+1+pad)
    return rgba[y0:y1,x0:x1],(int(xs.min()-x0),int(ys.max()-y0))
def metrics(rgba):
    alpha=rgba[...,3]>0; edge=alpha&~ndimage.binary_erosion(alpha)
    rgb=rgba[...,:3].astype(np.int16); m=np.minimum(rgb[...,0],rgb[...,2])-rgb[...,1]
    return dict(size=[int(rgba.shape[1]),int(rgba.shape[0])],opaque=int(alpha.sum()),
      magenta_fringe_edge_m_gt_60=int((edge&(m>60)).sum()),alpha_values=sorted(np.unique(rgba[...,3]).tolist()))
def emissive(rgba,name):
    rgb=rgba[...,:3].astype(np.int16); alpha=rgba[...,3]>0
    out=np.zeros_like(rgba); out[...,3]=rgba[...,3]
    if name in EMISSIVE_WARM:
        mask=alpha&(rgb[...,0]>150)&(rgb[...,1]>70)&(rgb[...,1]<210)&(rgb[...,2]<110)&(rgb[...,0]-rgb[...,2]>90)
    elif name in EMISSIVE_VIOLET:
        mask=alpha&(rgb[...,2]>110)&(rgb[...,0]>60)&(rgb[...,1]<110)&(rgb[...,2]-rgb[...,1]>70)
    else: mask=np.zeros_like(alpha)
    # keep only large components (glass/cracks, not rust specks)
    lab,n=ndimage.label(mask)
    if n:
        sizes=ndimage.sum(mask,lab,range(1,n+1)); keep=np.isin(lab,[i+1 for i,s in enumerate(sizes) if s>=80])
        mask=keep
    out[...,:3]=np.where(mask[...,None],np.clip(rgb*1.15,0,255),0).astype(np.uint8)
    return out,int(mask.sum())
def save_asset(name,rgba,source,extra=None):
    rgba,pivot=trim(despill_choke(rgba))
    # drop specks <40px
    lab,n=ndimage.label(rgba[...,3]>0)
    if n>1:
        sizes=ndimage.sum(rgba[...,3]>0,lab,range(1,n+1))
        keep=np.isin(lab,[i+1 for i,s in enumerate(sizes) if s>=40])
        rgba[...,3]=np.where(keep,255,0).astype(np.uint8); rgba,pivot=trim(rgba)
    Image.fromarray(rgba).save(D/f"{name}.png")
    em,epx=emissive(rgba,name); Image.fromarray(em).save(D/f"{name}_e.png")
    e=dict(name=name,file=f"{name}.png",normal=f"{name}_n.png",emissive=f"{name}_e.png",emissive_px=epx,
      variant="day",pivot_bottom_front=[int(rgba.shape[1]//2),int(rgba.shape[0]-1)],pivot_bbox=list(pivot),
      transparent=True,ground_shadow=False,light_direction="upper-left",lighting="neutral midday",
      projection="2:1 dimetric isometric",key="FF00FF magenta (opposite subject)",
      cutout="pixfix chroma FF00FF tol0.25 no-quantize grid2 + despill/choke 2pass, binary alpha, trim",
      source=source,status="candidate, not final (independent QC pending)",**metrics(rgba))
    if extra: e.update(extra)
    return e

entries=[]
# pixfix sheets then split by grid cell
for sid,(fn,cols,rows,names) in SHEETS.items():
    src=RAW/fn; mag=RAW/f"sheet{sid}_magenta.png"
    Image.open(src).convert("RGB").save(mag)
    out=RAW/f"sheet{sid}_pixfix.png"
    subprocess.run([str(Path.home()/"workspace/tools/bin/pixfix"),"--no-config","process",str(mag),str(out),
      "--chroma-key","FF00FF","--chroma-tolerance","0.25","--no-quantize","--grid-size","2","--overwrite"],
      check=True,capture_output=True,text=True)
    # pixfix output naming: find pngs
    cands=sorted(RAW.glob(f"sheet{sid}_pixfix*.png"))+sorted(out.glob("*.png")) if out.is_dir() else sorted(RAW.glob(f"sheet{sid}_pixfix*.png"))
    print(sid,"pixfix out",cands)
    sheet=np.asarray(Image.open(cands[0]).convert("RGBA"))
    H,W=sheet.shape[:2]
    for i,name in enumerate(names):
        if not name: continue
        r,c=divmod(i,cols)
        cell=sheet[r*H//rows:(r+1)*H//rows, c*W//cols:(c+1)*W//cols].copy()
        entries.append(save_asset(name,cell,f"sheet{sid}:{fn} cell r{r}c{c}"))
# reuse batch10 (already pixfix+despill, fringe0 in their manifests) - re-run despill/choke idempotent-ish, keep their emissive for lamp
for name,srcname in REUSE.items():
    rgba=np.asarray(Image.open(B10/f"{srcname}.png").convert("RGBA"))
    e=save_asset(name,rgba,f"batch10 reuse {srcname}.png (pass: fringe0 manifest)")
    if name=="west_prop_lamp_post":  # preserve proven emissive, resized to trimmed size if needed
        em=Image.open(B10/f"{srcname}_e.png").convert("RGBA")
        if em.size!=tuple(e["size"]): em=em.resize(tuple(e["size"]))
        em.save(D/f"{name}_e.png"); e["emissive_px"]=int((np.asarray(em)[...,:3].sum(axis=2)>0).sum())
    entries.append(e)
# variations: flips + palette swaps + clusters (derived, labelled)
by={e["name"]:e for e in entries}
def load(n): return np.asarray(Image.open(D/f"{n}.png").convert("RGBA"))
def variant(new,base,fn,desc):
    rgba=fn(load(base).copy())
    entries.append(save_asset(new,rgba,f"derived from {base}: {desc}"))
variant("west_prop_fence_straight_flip","west_prop_fence_straight",lambda a:a[:,::-1].copy(),"horizontal flip (opposite diagonal run)")
variant("west_prop_wall_broken_flip","west_prop_wall_broken",lambda a:a[:,::-1].copy(),"horizontal flip")
variant("west_prop_banner_flip","west_prop_banner",lambda a:a[:,::-1].copy(),"horizontal flip")
variant("west_prop_signpost_flip","west_prop_signpost",lambda a:a[:,::-1].copy(),"horizontal flip (boards swap)")
variant("west_prop_lamp_post_flip","west_prop_lamp_post",lambda a:a[:,::-1].copy(),"horizontal flip (arm other side)")
variant("west_prop_rock_flip","west_prop_rock",lambda a:a[:,::-1].copy(),"horizontal flip")
variant("west_prop_crates_barrels_flip","west_prop_crates_barrels",lambda a:a[:,::-1].copy(),"horizontal flip arrangement")
variant("west_prop_column_ruined_flip","west_prop_column_ruined",lambda a:a[:,::-1].copy(),"horizontal flip")
def palette_swap(a,cond,fn):
    rgb=a[...,:3].astype(np.int16); m=cond(rgb)&(a[...,3]>0)
    a[...,:3]=np.where(m[...,None],fn(rgb),rgb).astype(np.uint8); return a
# banner navy -> muted rust; fence weathered grey-brown; stall awning rust->sage
variant("west_prop_fence_weathered","west_prop_fence_straight",lambda a:palette_swap(a,lambda r:(r[...,0]>r[...,2])&(r[...,0]>70),lambda r:np.dstack([(r[...,0]+r[...,1])//2,(r[...,0]+r[...,1])//2-5,r[...,2]+15])),"palette swap wood to weathered grey-brown")
variant("west_prop_market_stall_sage","west_prop_market_stall",lambda a:palette_swap(a,lambda r:(r[...,0]>120)&(r[...,0]-r[...,1]>45)&(r[...,0]-r[...,2]>60),lambda r:np.dstack([r[...,1]*0.8,np.clip(r[...,0]*0.72,0,255),r[...,2]*0.9])),"palette swap awning rust to sage")
# cluster variant: rock + rubble + grave flowers grouping via compositing existing cutouts
def cluster(new,parts,desc):
    W=sum(Image.open(D/f"{p}.png").width for p,_ in parts)//2+300; H=max(Image.open(D/f"{p}.png").height for p,_ in parts)+80
    canvas=Image.new("RGBA",(W,H),(0,0,0,0)); x=0
    for p,scale in parts:
        im=Image.open(D/f"{p}.png").convert("RGBA"); im=im.resize((int(im.width*scale),int(im.height*scale)),Image.LANCZOS)
        canvas.alpha_composite(im,(x,H-im.height)); x+=int(im.width*0.62)
    entries.append(save_asset(new,np.asarray(canvas),desc))
cluster("west_prop_ruin_cluster",[("west_prop_rubble_large",0.8),("west_prop_column_fallen",0.55),("west_prop_rock",0.8)],"cluster composite rubble+fallen column+rock")
cluster("west_prop_storage_cluster",[("west_prop_barrel_cluster",0.85),("west_prop_crates_stack",0.8),("west_prop_carry_pot",0.9)],"cluster composite barrels+crates+pot")
cluster("west_prop_battlefield_cluster",[("west_prop_war_remains",0.9),("west_prop_spear_cluster",0.75),("west_prop_rock_flowers",0.7)],"cluster composite remains+spears+rock")

# normals for all
names=[e["name"] for e in entries]
subprocess.run([str(Path.home()/"workspace/tools/bin/spritefusion-sprite-normals"),"--force","--output-dir",str(D)]+[str(D/f"{n}.png") for n in names],check=True,capture_output=True,text=True)
# copy to godot
for n in names:
    for suf in [".png","_n.png","_e.png"]: shutil.copy(D/f"{n}{suf}",GODOT/f"{n}{suf}")
manifest=dict(batch="props P1-P26 + variants",variant="day",count=len(entries),assets=sorted(entries,key=lambda e:e["name"]),
  normal_tool="spritefusion-sprite-normals defaults OpenGL",notes="Candidate, not final; independent QC pending. No baked shadow/glow; emissive separate (_e black where unlit).")
json.dump(manifest,open(D/"manifest.json","w"),indent=1)
json.dump(manifest,open(GODOT/"manifest.json","w"),indent=1)
# contact sheet internal
cols=6; cell=300; rows=(len(names)+cols-1)//cols
sheet=Image.new("RGB",(cols*cell,rows*(cell+22)),(38,42,48)); d=ImageDraw.Draw(sheet)
for i,n in enumerate(sorted(names)):
    im=Image.open(D/f"{n}.png").convert("RGBA"); im.thumbnail((cell-16,cell-16))
    x,y=(i%cols)*cell,(i//cols)*(cell+22)
    sheet.paste(im,(x+(cell-im.width)//2,y+20),im); d.text((x+6,y+4),n.replace("west_prop_",""),fill=(255,255,180))
sheet.save(D/"contact_sheet_props.png")
print(json.dumps([(e["name"],e["size"],e["magenta_fringe_edge_m_gt_60"],e["emissive_px"]) for e in entries],indent=0))
print("TOTAL",len(entries))
# west_prop_banner_rust REMOVED freeze fix 2026-12-27: palette-swap duplicate, non-canonical colour; do not regenerate.
