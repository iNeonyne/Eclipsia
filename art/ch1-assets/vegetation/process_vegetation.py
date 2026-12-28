import json, hashlib, pathlib, shutil, subprocess
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
D=pathlib.Path.home()/"workspace/your_files/ch1-assets/vegetation"
G=pathlib.Path.home()/"workspace/Eclipsia-Godot/assets/world/west/vegetation"
RAW=D/"raw"; G.mkdir(parents=True,exist_ok=True)
SHEETS=[
 ("sheet_trees_a","media-generation-high-detail-isometric-pixel-ar-0-63f3f65e-df17-4b80-a594-81d8f66f269e.webp","FF00FF",2,2,
  ["west_veg_tree_sage","west_veg_tree_sage_b","west_veg_tree_orchard","west_veg_tree_pine"]),
 ("sheet_trees_b","media-generation-high-detail-isometric-pixel-ar-0-8ac00320-a26e-4120-b83f-2ad09241d93f.webp","FF00FF",2,2,
  ["west_veg_tree_young","west_veg_tree_willow","west_veg_tree_dead","west_veg_tree_autumn"]),
 ("sheet_clusters","media-generation-high-detail-isometric-pixel-ar-0-5a83afc0-ca9f-4927-9cad-bc3c0ade1d64.webp","FF00FF",3,2,
  ["west_veg_bush_flowers","west_veg_bush_plain","west_veg_bush_berry","west_veg_flower_patch","west_veg_grass_tuft","west_veg_fern"]),
 ("sheet_cyan","media-generation-high-detail-isometric-pixel-ar-0-facc8f0a-ec11-4451-beed-5db92d66fa32.webp","00FFFF",2,2,
  ["west_veg_herb_garden","west_veg_ivy_overlay","west_veg_reeds","west_veg_wheat"]),
]
def keyscore(rgb,key):
    r,g,b=[rgb[...,i] for i in range(3)]
    return np.minimum(r,b)-g if key=="FF00FF" else np.minimum(g,b)-r
def despill_choke(rgba,key,thresh=40):
    a=rgba.copy(); rgb=a[...,:3].astype(np.int16); alpha=a[...,3]>0
    m=keyscore(rgb,key)
    for _ in range(2):
        edge=alpha & ~ndimage.binary_erosion(alpha)
        alpha=alpha & ~(edge & (m>thresh))
    band=alpha & ~ndimage.binary_erosion(alpha,iterations=2)
    excess=np.clip(m-10,0,None)
    for c in ((0,2) if key=="FF00FF" else (1,2)):
        rgb[...,c]=np.where(band,rgb[...,c]-excess,rgb[...,c])
    rgb=np.clip(rgb,0,255).astype(np.uint8); rgb[~alpha]=0
    return np.dstack([rgb,(alpha*255).astype(np.uint8)])
def trim_pad(rgba,pad=8):
    ys,xs=np.where(rgba[...,3]>0)
    c=rgba[ys.min():ys.max()+1,xs.min():xs.max()+1]
    out=np.zeros((c.shape[0]+2*pad,c.shape[1]+2*pad,4),np.uint8)
    out[pad:pad+c.shape[0],pad:pad+c.shape[1]]=c; return out
def metrics(rgba,key):
    alpha=rgba[...,3]>0; edge=alpha & ~ndimage.binary_erosion(alpha)
    m=keyscore(rgba[...,:3].astype(np.int16),key)
    return dict(size=[int(rgba.shape[1]),int(rgba.shape[0])],opaque_px=int(alpha.sum()),
      coverage_pct=round(100*float(alpha.mean()),2),edge_px=int(edge.sum()),
      key_fringe_edge_px=int((edge&(m>60)).sum()),key_opaque_px=int((alpha&(m>120)).sum()),
      alpha_values=sorted(np.unique(rgba[...,3]).tolist()))
def drop_specks(rgba,min_px=300):
    lab,n=ndimage.label(rgba[...,3]>0); sizes=ndimage.sum(rgba[...,3]>0,lab,range(1,n+1))
    keep=np.isin(lab,[i+1 for i,s in enumerate(sizes) if s>=min_px])
    out=rgba.copy(); out[~keep]=0; return out,int((sizes<min_px).sum())
assets={}; finals={}
for sheet,src,key,cols,rows,names in SHEETS:
    Image.open(RAW/src).convert("RGB").save(RAW/f"{sheet}_{key}.png")
    subprocess.run([str(pathlib.Path.home()/"workspace/tools/bin/pixfix"),"--no-config","process",
      str(RAW/f"{sheet}_{key}.png"),str(RAW/f"{sheet}_pixfix_raw.png"),"--chroma-key",key,
      "--chroma-tolerance","0.25","--no-quantize","--grid-size","2","--overwrite"],check=True,capture_output=True,text=True)
    pix=np.asarray(Image.open(RAW/f"{sheet}_pixfix_raw.png").convert("RGBA"))
    H,W=pix.shape[:2]
    for i,name in enumerate(names):
        r,c=divmod(i,cols)
        cell=pix[r*H//rows:(r+1)*H//rows, c*W//cols:(c+1)*W//cols]
        before=metrics(cell,key)
        out,dropped=drop_specks(despill_choke(cell,key))
        out=trim_pad(out); finals[name]=out
        assets[name]=dict(variant="day",key=key,source_sheet=f"raw/{sheet}_{key}.png",cell=[r,c],
          dropped_speck_components=dropped,before_despill=before,final=metrics(out,key))
# --- derived variants ---
def save(name,out,note,key="FF00FF",emissive=None):
    finals[name]=out
    assets[name]=dict(variant="day",key=key,derived=note,final=metrics(out,key))
    if emissive is not None: finals[name+"__e"]=emissive
for src,dst in [("west_veg_tree_sage","west_veg_tree_sage_flip"),("west_veg_tree_pine","west_veg_tree_pine_flip"),
                ("west_veg_bush_plain","west_veg_bush_plain_flip"),("west_veg_grass_tuft","west_veg_grass_tuft_flip"),
                ("west_veg_tree_dead","west_veg_tree_dead_flip")]:
    save(dst,finals[src][:,::-1].copy(),f"horizontal flip of {src} (light flips with sprite; use sparingly/mirrored placement)")
for src,dst,scale in [("west_veg_tree_sage","west_veg_tree_sage_small",0.62),("west_veg_tree_pine","west_veg_tree_pine_small",0.65),
                      ("west_veg_bush_flowers","west_veg_bush_flowers_small",0.6)]:
    im=Image.fromarray(finals[src]); im=im.resize((round(im.width*scale),round(im.height*scale)),Image.LANCZOS)
    a=np.asarray(im).copy(); a[...,3]=(a[...,3]>128)*255; a[a[...,3]==0]=0
    save(dst,a,f"size variant {scale}x of {src} (lossy downscale, binary alpha restored)")
# canopy palette: deep-summer sage (green hue deepen) + spring pale young
def palette_shift(rgba,gr,gg,gb,only_green=True):
    out=rgba.copy(); rgb=out[...,:3].astype(np.float32)
    green=(rgb[...,1]>rgb[...,0])&(rgb[...,1]>rgb[...,2]) if only_green else np.ones(rgb.shape[:2],bool)
    for i,gain in enumerate((gr,gg,gb)):
        rgb[...,i]=np.where(green,rgb[...,i]*gain,rgb[...,i])
    out[...,:3]=np.clip(rgb,0,255).astype(np.uint8); out[out[...,3]==0]=0; return out
save("west_veg_tree_sage_deep",palette_shift(finals["west_veg_tree_sage_b"],0.72,0.92,1.08),"canopy palette variant: deep summer blue-green from sage_b")
save("west_veg_tree_young_spring",palette_shift(finals["west_veg_tree_young"],1.12,1.08,0.72),"canopy palette variant: pale spring yellow-green from young")
# corruption tree from dead: violet-dark bark + emissive purple veins in dark crevices
dead=finals["west_veg_tree_dead"].copy(); rgb=dead[...,:3].astype(np.float32)
lum=rgb.mean(2,keepdims=True)
tinted=np.dstack([lum[...,0]*0.62+38,lum[...,0]*0.42+10,lum[...,0]*0.85+55])
mix=np.clip(1.15-lum[...,0]/255,0.35,0.9)[...,None]
corr=dead.copy(); corr[...,:3]=np.clip(rgb*(1-mix)+tinted*mix,0,255).astype(np.uint8); corr[corr[...,3]==0]=0
em=np.zeros_like(corr); vein=(corr[...,3]>0)&(lum[...,0]<95)
em[vein]=[150,40,220,255]
save("west_veg_tree_corruption",corr,"corruption variant derived from dead tree: violet-dark bark, emissive violet veins (corruption front only)",emissive=em)
# --- write base/day/emissive, normals, manifest, copy ---
for name in list(assets):
    out=finals[name]
    Image.fromarray(out).save(D/f"{name}.png"); Image.fromarray(out).save(D/f"{name}_day.png")
    e=finals.get(name+"__e")
    if e is None: e=np.zeros_like(out); e[...,3]=out[...,3]
    Image.fromarray(e).save(D/f"{name}_e.png")
    assets[name]["files"]=[f"{name}.png",f"{name}_day.png",f"{name}_n.png",f"{name}_e.png"]
    assets[name]["emissive"]="violet veins" if name=="west_veg_tree_corruption" else "black RGB, alpha = base alpha"
    assets[name]["sha256"]=hashlib.sha256((D/f"{name}.png").read_bytes()).hexdigest()
subprocess.run([str(pathlib.Path.home()/"workspace/tools/bin/spritefusion-sprite-normals"),"--force",
  "--output-dir",str(D)]+[str(D/f"{n}.png") for n in assets],check=True,capture_output=True,text=True)
for name in assets:  # force normal alpha = base alpha
    base=np.asarray(Image.open(D/f"{name}.png").convert("RGBA")); nrm=np.asarray(Image.open(D/f"{name}_n.png").convert("RGBA")).copy()
    nrm[...,3]=base[...,3]; nrm[base[...,3]==0]=0; Image.fromarray(nrm).save(D/f"{name}_n.png")
    for suf in ("","_day","_n","_e"): shutil.copy2(D/f"{name}{suf}.png",G/f"{name}{suf}.png")
man=dict(batch="vegetation",variant="day",status="candidate (independent QC pending, makers do not self-QC)",
 style="high-detail iso pixel, volumetric clustered leaf masses, bright yellow-green top-left, deep blue-green shadow right/underside, gnarled trunk/roots, neutral midday upper-left, no ground/shadow baked",
 pipeline="media.image_gen 4 sheets (magenta FF00FF key for foliage; cyan 00FFFF for herb/ivy/reeds/wheat where purple/pink must survive) -> pixfix chroma-key tol0.25 --no-quantize --grid-size 2 -> slice grid cells -> despill/choke 2-pass -> speck drop -> trim+8px pad binary alpha -> spritefusion-sprite-normals _n (alpha=base); emissive _e black except corruption veins",
 pivot="trunk/base front-centre (bottom centre of trimmed sprite)",assets=assets)
json.dump(man,open(D/"manifest.json","w"),indent=1); shutil.copy2(D/"manifest.json",G/"manifest.json")
# contact sheet light+dark (internal QC only)
names=list(assets); cols=6; rows=(len(names)+cols-1)//cols; cw,ch=340,380
for bg,tag in [((240,240,240),"light"),((22,24,34),"dark")]:
    sheet=Image.new("RGB",(cols*cw,rows*ch),bg); d=ImageDraw.Draw(sheet)
    for i,n in enumerate(names):
        p=Image.fromarray(finals[n]); p.thumbnail((cw-16,ch-34))
        x,y=(i%cols)*cw,(i//cols)*ch; sheet.paste(p,(x+(cw-p.width)//2,y+26),p)
        d.text((x+6,y+6),n.replace("west_veg_",""),fill=(0,0,0) if tag=="light" else (255,255,255))
    sheet.save(D/f"preview_{tag}.png")
print("assets",len(assets))
for n,a in assets.items(): print(n,a["final"]["size"],"fringe",a["final"]["key_fringe_edge_px"],"keyopaque",a["final"]["key_opaque_px"])
