import json, hashlib, os, subprocess, shutil
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

ROOT=os.path.expanduser("~/workspace/your_files/ch1-assets")
OUT=f"{ROOT}/buildings"; B10=f"{ROOT}/batch10"
GAME=os.path.expanduser("~/workspace/Eclipsia-Godot/assets/world/west/buildings")
os.makedirs(OUT,exist_ok=True); os.makedirs(GAME,exist_ok=True)
PIXFIX=os.path.expanduser("~/workspace/tools/bin/pixfix")
NORM=os.path.expanduser("~/workspace/tools/bin/spritefusion-sprite-normals")

SHEETS=[
 ("media-generation-match-the-high-detail-clustere-0-28de7350-d9fa-4c62-803a-b54413f58133.webp",
  ["west_shrine_briarford","west_house_inn","west_house_cottage_b"],"x"),
 ("media-generation-match-the-high-detail-clustere-0-c4ec582e-3e44-4de1-b849-8ee4dc716ab1.webp",
  ["west_gate_chokepoint","west_millow_farmhouse","west_millow_barn"],"x"),
 ("media-generation-match-the-high-detail-clustere-0-1d00cf7f-4cf2-4c3f-bded-61d74c31d4b7.webp",
  ["west_veywatch_post","west_aldenmere_gate_sealed","west_aldenmere_vista"],"vista"),
 ("media-generation-match-the-high-detail-clustere-0-7b9eed28-29d2-41c4-9af3-d50bdf818b52.webp",
  ["west_wall_broken","west_terrace_wall","west_stone_steps"],"x"),
]
REUSE=[("west_sanctuary_shrine","west_shrine_western","B1"),
       ("west_house_cottage","west_house_cottage_a","B3"),
       ("west_house_workshop","west_house_workshop","B6"),
       ("west_village_gate","west_gate_village_east","B8"),
       ("west_fence_straight","west_fence_straight","P14-run-base")]
IDS={"west_shrine_western":"B1","west_shrine_briarford":"B2","west_house_cottage_a":"B3",
 "west_house_inn":"B4","west_house_cottage_b":"B5","west_house_workshop":"B6",
 "west_gate_chokepoint":"B7","west_gate_village_east":"B8","west_wall_broken":"B9",
 "west_terrace_wall":"B10","west_stone_steps":"B11","west_millow_farmhouse":"B12",
 "west_millow_barn":"B13","west_veywatch_post":"B14","west_aldenmere_gate_sealed":"B15",
 "west_aldenmere_vista":"B16"}

def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def despill_choke(rgba):
    a=rgba.copy(); rgb=a[...,:3].astype(np.int16); alpha=a[...,3]>0
    m=np.minimum(rgb[...,0],rgb[...,2])-rgb[...,1]
    for _ in range(2):
        edge=alpha & ~ndimage.binary_erosion(alpha)
        alpha=alpha & ~(edge & (m>40))
    band=alpha & ~ndimage.binary_erosion(alpha,iterations=2)
    excess=np.clip(m-10,0,None)
    for c in (0,2): rgb[...,c]=np.where(band,rgb[...,c]-excess,rgb[...,c])
    rgb=np.where(alpha[...,None],rgb,0)
    return np.dstack([np.clip(rgb,0,255).astype(np.uint8),(alpha*255).astype(np.uint8)])
def trim(rgba):
    ys,xs=np.where(rgba[...,3]>0)
    return rgba[ys.min():ys.max()+1,xs.min():xs.max()+1]
def metrics(rgba):
    alpha=rgba[...,3]>0; edge=alpha & ~ndimage.binary_erosion(alpha)
    rgb=rgba[...,:3].astype(np.int16); m=np.minimum(rgb[...,0],rgb[...,2])-rgb[...,1]
    return dict(size=[int(rgba.shape[1]),int(rgba.shape[0])],opaque_px=int(alpha.sum()),
      magenta_fringe_edge_gt60=int((edge&(m>60)).sum()),
      magenta_opaque_gt120=int((alpha&(m>120)).sum()),
      alpha_values=sorted(np.unique(rgba[...,3]).tolist()))
def emissive(rgba,crystal=False):
    rgb=rgba[...,:3].astype(np.int16); alpha=rgba[...,3]>0
    R,G,B=rgb[...,0],rgb[...,1],rgb[...,2]
    mask=alpha&(R>205)&(G>110)&(B<60)&((R-B)>165)&((G-B)>70)
    if crystal: mask=mask|(alpha&(R>205)&(G>215)&(B>235)&((B-R)>18))
    dil=ndimage.binary_dilation(mask,iterations=2)&alpha
    lab,n=ndimage.label(dil)
    if n:
        sizes=ndimage.sum(dil,lab,range(1,n+1))
        keep=np.isin(lab,[i+1 for i,s in enumerate(sizes) if s>=120])
        mask=keep & ndimage.binary_dilation(mask,iterations=1) & alpha
    out=np.zeros((rgba.shape[0],rgba.shape[1],4),dtype=np.uint8)
    boosted=np.clip(rgb.astype(np.float32)*1.15,0,255).astype(np.uint8)
    out[...,:3][mask]=boosted[mask]; out[...,3]=rgba[...,3]
    return out,int(mask.sum())
def save_asset(name,rgba,entries,source,key="magenta #FF00FF",kind="generated",em=None,note=""):
    rgba=trim(rgba)
    Image.fromarray(rgba).save(f"{OUT}/{name}.png")
    if em is None: em,em_px=emissive(rgba,crystal=("shrine" in name))
    else: em=trim(em); em_px=int((em[...,:3].sum(axis=2)>0).sum())
    # emissive must match diffuse size; if transforms cropped differently, pad/crop
    if em.shape[:2]!=rgba.shape[:2]:
        e=np.zeros_like(rgba); h=min(em.shape[0],rgba.shape[0]); w=min(em.shape[1],rgba.shape[1])
        e[:h,:w]=em[:h,:w]; em=e
    em[...,3]=rgba[...,3]
    Image.fromarray(em).save(f"{OUT}/{name}_e.png")
    met=metrics(rgba); w,h=met["size"]
    entries.append(dict(name=name,id=IDS.get(name,"variation"),variant="day",kind=kind,
      key_colour=key,file=f"{name}.png",normal_file=f"{name}_n.png",emissive_file=f"{name}_e.png",
      source=source,size=met["size"],pivot=[w//2,h-1],pivot_anchor="bottom-front footprint",
      transparent=True,ground_shadow=False,light_direction="upper-left" if "flip" not in name else "upper-right (mirrored variant)",
      lighting="neutral midday daylight, not sunset",projection="2:1 dimetric 26.565",
      status="candidate, not final (independent QC pending)",emissive_px=em_px,note=note,**{k:met[k] for k in
      ("opaque_px","magenta_fringe_edge_gt60","magenta_opaque_gt120","alpha_values")},
      sha256=sha(f"{OUT}/{name}.png")))
    print(name,met,"em",em_px)
    return rgba

entries=[]
# --- reuse batch10 (hash-checked) ---
for src,dst,bid in REUSE:
    for suf in ("","_n","_e"):
        shutil.copy(f"{B10}/{src}{suf}.png",f"{OUT}/{dst}{suf}.png")
    rgba=np.asarray(Image.open(f"{OUT}/{dst}.png").convert("RGBA"))
    met=metrics(rgba); w,h=met["size"]
    entries.append(dict(name=dst,id=bid,variant="day",kind="reused batch10 (hash-checked, no duplicate generation)",
      key_colour="magenta #FF00FF",file=f"{dst}.png",normal_file=f"{dst}_n.png",emissive_file=f"{dst}_e.png",
      source=f"batch10/{src}.png",source_sha256=sha(f"{B10}/{src}.png"),size=met["size"],
      pivot=[w//2,h-1],pivot_anchor="bottom-front footprint",transparent=True,ground_shadow=False,
      light_direction="upper-left",lighting="neutral midday daylight, not sunset",
      projection="2:1 dimetric 26.565",status="candidate, not final (independent QC pending)",
      sha256=sha(f"{OUT}/{dst}.png"),**{k:met[k] for k in ("opaque_px","magenta_fringe_edge_gt60","magenta_opaque_gt120","alpha_values")}))
    print("reuse",dst,met)

# --- new sheets: pixfix chroma -> despill/choke -> cluster slice ---
for sheet,names,mode in SHEETS:
    src=f"{OUT}/raw/{sheet}"; png=src.rsplit('.',1)[0]+".png"
    Image.open(src).convert("RGB").save(png)
    raw=png.replace(".png","_pixfix_raw.png")
    subprocess.run([PIXFIX,"--no-config","process",png,raw,"--chroma-key","FF00FF",
      "--chroma-tolerance","0.25","--no-quantize","--grid-size","2","--overwrite"],
      check=True,capture_output=True,text=True)
    cut=despill_choke(np.asarray(Image.open(raw).convert("RGBA")))
    alpha=cut[...,3]>0
    dil=ndimage.binary_dilation(alpha,iterations=18)
    lab,n=ndimage.label(dil)
    clusters=[]
    for i in range(1,n+1):
        m=(lab==i)&alpha; cnt=int(m.sum())
        if cnt<25000: continue
        ys,xs=np.where(m)
        clusters.append((cnt,xs.min(),ys.min(),xs.max(),ys.max(),m))
    clusters.sort(key=lambda c:-c[0]); clusters=clusters[:3]
    assert len(clusters)==3,(sheet,[c[0] for c in clusters])
    if mode=="vista":
        vista=max(clusters,key=lambda c:c[3]-c[1]); rest=[c for c in clusters if c is not vista]
        rest.sort(key=lambda c:c[1]); ordered=rest+[vista]
    else:
        ordered=sorted(clusters,key=lambda c:c[1])
    for name,c in zip(names,ordered):
        _,x0,y0,x1,y1,m=c
        sub=cut[y0:y1+1,x0:x1+1].copy(); sub[~m[y0:y1+1,x0:x1+1]]=0
        save_asset(name,sub,entries,f"raw/{sheet} (3-asset magenta sheet, cluster-sliced)",
                   note="combined pixfix chroma FF00FF tol0.25 grid2 + despill/choke 2 passes + binary trim")

# --- variations (programmatic, from canonical bases) ---
def load(name,suf=""): return np.asarray(Image.open(f"{OUT}/{name}{suf}.png").convert("RGBA"))
def flip(rgba,normal=False):
    f=rgba[:,::-1].copy()
    if normal:  # invert X of normal map
        a=f[...,3]>0; f[...,0]=np.where(a,255-f[...,0],0)
    return f
def variant(name,base,fn,note):
    rgba=fn(load(base)); em=fn(load(base,"_e"))
    save_asset(name,rgba,entries,f"derived from {base}",kind="variation",em=em,note=note)
    # normal via same transform
    nrm=fn(load(base,"_n")) if ("flip" not in name and "corner" not in name and os.path.exists(f"{OUT}/{base}_n.png")) else None
    if nrm is not None:
        nrm=trim(nrm); Image.fromarray(nrm).save(f"{OUT}/{name}_n.png")

for base in ["west_house_cottage_a","west_house_cottage_b","west_house_inn","west_house_workshop",
             "west_millow_farmhouse","west_millow_barn","west_shrine_briarford","west_gate_chokepoint",
             "west_gate_village_east","west_wall_broken","west_terrace_wall","west_stone_steps","west_fence_straight"]:
    variant(base+"_flip",base,lambda a: flip(a),"mirror flip; light becomes upper-right, normal X inverted in post")

def roof_recolor(rgba,target):
    a=rgba.copy(); rgb=a[...,:3].astype(np.float32); R,G,B=rgb[...,0],rgb[...,1],rgb[...,2]
    mask=(a[...,3]>0)&(R>110)&((R-G)>45)&((R-B)>60)
    lum=(0.35*R+0.5*G+0.15*B)[...,None]/170.0
    tgt=np.array(target,dtype=np.float32)
    rgb[mask]=np.clip(tgt*lum[mask],0,255)
    a[...,:3]=rgb.astype(np.uint8); return a
variant("west_house_cottage_a_roof_slate","west_house_cottage_a",lambda a: roof_recolor(a,(96,104,112)),"roof palette swap red->slate grey (not navy)")
variant("west_house_cottage_a_roof_terracotta","west_house_cottage_a",lambda a: roof_recolor(a,(168,96,66)),"roof palette swap saturated red->muted terracotta (lore correction)")
variant("west_house_inn_roof_terracotta","west_house_inn",lambda a: roof_recolor(a,(170,98,68)),"roof palette swap brown->muted terracotta")
def wall_tint(rgba):
    a=rgba.copy(); rgb=a[...,:3].astype(np.float32); R,G,B=rgb[...,0],rgb[...,1],rgb[...,2]
    mask=(a[...,3]>0)&(R>150)&(np.abs(R-G)<45)&(np.abs(G-B)<45)
    rgb[mask]*=np.array([1.0,0.88,0.78],dtype=np.float32)
    a[...,:3]=np.clip(rgb,0,255).astype(np.uint8); return a
variant("west_house_cottage_a_wall_rose","west_house_cottage_a",wall_tint,"wall palette swap whitewash->warm rose plaster")
variant("west_millow_farmhouse_wall_rose","west_millow_farmhouse",wall_tint,"wall palette swap ->warm rose plaster")
def dry_steps(rgba):
    a=rgba.copy(); rgb=a[...,:3].astype(np.float32); R,G,B=rgb[...,0],rgb[...,1],rgb[...,2]
    mask=(a[...,3]>0)&(G>R+12)&(G>B)
    rgb[mask]*=np.array([1.15,0.95,0.7],dtype=np.float32)
    a[...,:3]=np.clip(rgb,0,255).astype(np.uint8); return a
variant("west_stone_steps_dry","west_stone_steps",dry_steps,"moss->dry straw palette variant")

# fence corner: straight + mirrored joined at shared end post; fence end: crop end segment
def compose_corner(base):
    a=load(base); f=flip(a); h=max(a.shape[0],f.shape[0]); overlap=a.shape[1]//5
    W=a.shape[1]+f.shape[1]-overlap
    canvas=np.zeros((h,W,4),dtype=np.uint8)
    for img,x0 in ((f,0),(a,f.shape[1]-overlap)):
        y0=h-img.shape[0]; reg=canvas[y0:y0+img.shape[0],x0:x0+img.shape[1]]
        m=img[...,3]>0; reg[m]=img[m]; canvas[y0:y0+img.shape[0],x0:x0+img.shape[1]]=reg
    return canvas
for base,out in [("west_fence_straight","west_fence_corner"),("west_terrace_wall","west_terrace_wall_corner")]:
    save_asset(out,compose_corner(base),entries,f"composed {base}+mirror",kind="variation",
               note="corner run composed from straight run + mirror, shared end overlap")
def end_crop(base,frac=0.34):
    a=load(base); return a[:,:int(a.shape[1]*frac)].copy()
for base,out in [("west_fence_straight","west_fence_end"),("west_terrace_wall","west_terrace_wall_end"),
                 ("west_wall_broken","west_wall_end")]:
    save_asset(out,end_crop(base),entries,f"end segment cropped from {base}",kind="variation",
               note="run end/terminator segment")

# --- normals for everything lacking one (flips: transform base normal + invert X) ---
for e in entries:
    name=e["name"]; npth=f"{OUT}/{name}_n.png"
    if os.path.exists(npth) and os.path.getmtime(npth)>=os.path.getmtime(f"{OUT}/{name}.png"): continue
    if name.endswith("_flip"):
        base=name[:-5]
        Image.fromarray(trim(flip(load(base,"_n"),normal=True))).save(npth)
    elif name in ("west_fence_corner","west_terrace_wall_corner"):
        base="west_fence_straight" if "fence" in name else "west_terrace_wall"
        a=load(base,"_n"); f=flip(a,normal=True); h=max(a.shape[0],f.shape[0]); ov=a.shape[1]//5
        canvas=np.zeros((h,a.shape[1]+f.shape[1]-ov,4),dtype=np.uint8)
        for img,x0 in ((f,0),(a,f.shape[1]-ov)):
            y0=h-img.shape[0]; reg=canvas[y0:y0+img.shape[0],x0:x0+img.shape[1]]
            m=img[...,3]>0; reg[m]=img[m]; canvas[y0:y0+img.shape[0],x0:x0+img.shape[1]]=reg
        Image.fromarray(trim(canvas)).save(npth)
    elif name.endswith("_end"):
        base={"west_fence_end":"west_fence_straight","west_terrace_wall_end":"west_terrace_wall",
              "west_wall_end":"west_wall_broken"}[name]
        Image.fromarray(trim(end_crop(base) if False else load(base,"_n")[:,:int(load(base).shape[1]*0.34)])).save(npth)
    else:
        subprocess.run([NORM,"-o",npth,"--force",f"{OUT}/{name}.png"],check=True,capture_output=True,text=True)
    # normal size must equal diffuse
    d=Image.open(f"{OUT}/{name}.png"); nn=Image.open(npth)
    if nn.size!=d.size:
        canvas=Image.new("RGBA",d.size,(0,0,0,0)); canvas.paste(nn,(0,0)); canvas.save(npth)

# dedupe hash check
hashes={}
for e in entries: hashes.setdefault(e["sha256"],[]).append(e["name"])
dupes={h:v for h,v in hashes.items() if len(v)>1}
print("entries",len(entries),"dupes",dupes)

json.dump(dict(variant="day",category="buildings B1-B16 + variations",
  status="candidate, not final (independent QC pending)",assets=entries),
  open(f"{OUT}/manifest.json","w"),indent=1)

# contact sheet (internal): B1-B16 only, dark+light rows
core=[e["name"] for e in entries if e["id"].startswith("B") and len(e["id"])<=3]
core=sorted(set(core),key=lambda n:int(IDS[n][1:]))
cols=4; cell=460; rows=(len(core)+cols-1)//cols
sheet=Image.new("RGB",(cols*cell,rows*(cell+28)),(24,26,38)); d=ImageDraw.Draw(sheet)
for i,name in enumerate(core):
    im=Image.open(f"{OUT}/{name}.png"); im.thumbnail((cell-20,cell-20))
    x,y=(i%cols)*cell,(i//cols)*(cell+28)
    sheet.paste(im,(x+(cell-im.width)//2,y+24),im)
    d.text((x+10,y+6),f"{IDS[name]} {name}",fill=(255,255,255))
sheet.save(f"{OUT}/contact_sheet_buildings.png")
print("contact",core)

# copy to game dir
overwritten=[]
for e in entries:
    for suf in ("","_n","_e"):
        dst=f"{GAME}/{e['name']}{suf}.png"
        if os.path.exists(dst) and sha(dst)!=sha(f"{OUT}/{e['name']}{suf}.png"): overwritten.append(os.path.basename(dst))
        shutil.copy(f"{OUT}/{e['name']}{suf}.png",dst)
print("copied to game, overwritten differing:",overwritten)
