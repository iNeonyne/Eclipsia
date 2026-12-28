import json, hashlib, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

D="/home/hatch/workspace/your_files/ch1-assets/batch10/"
ASSETS=[
 ("west_house_cottage","raw/west_house_cottage_magenta.webp","raw/west_house_cottage_pixfix_raw.png"),
 ("west_house_workshop","raw/west_house_workshop_magenta.webp","raw/west_house_workshop_pixfix_raw.png"),
]

def despill_choke(rgba, choke_thresh=40):
    a=rgba.copy(); rgb=a[...,:3].astype(np.int16); alpha=a[...,3]>0
    m=np.minimum(rgb[...,0],rgb[...,2])-rgb[...,1]
    edge=alpha & ~ndimage.binary_erosion(alpha)
    kill=edge & (m>choke_thresh)
    alpha2=alpha & ~kill
    edge2=alpha2 & ~ndimage.binary_erosion(alpha2)
    kill2=edge2 & (m>choke_thresh)
    alpha2=alpha2 & ~kill2
    band=alpha2 & ~ndimage.binary_erosion(alpha2,iterations=2)
    excess=np.clip(m-10,0,None)
    for c in (0,2):
        rgb[...,c]=np.where(band, rgb[...,c]-excess, rgb[...,c])
    # zero rgb where transparent for clean binary alpha
    rgb=np.where(alpha2[...,None], rgb, 0)
    return np.dstack([np.clip(rgb,0,255).astype(np.uint8),(alpha2*255).astype(np.uint8)])

def trim(rgba):
    ys,xs=np.where(rgba[...,3]>0)
    return rgba[ys.min():ys.max()+1, xs.min():xs.max()+1], (int(xs.min()),int(ys.min()))

def metrics(rgba):
    alpha=rgba[...,3]>0
    edge=alpha & ~ndimage.binary_erosion(alpha)
    rgb=rgba[...,:3].astype(np.int16)
    m=np.minimum(rgb[...,0],rgb[...,2])-rgb[...,1]
    return dict(size=[int(rgba.shape[1]),int(rgba.shape[0])],opaque=int(alpha.sum()),
        edge=int(edge.sum()),magenta_fringe_edge_gt60=int((edge&(m>60)).sum()),
        magenta_fringe_edge_gt40=int((edge&(m>40)).sum()),
        magenta_opaque_gt120=int((alpha&(m>120)).sum()),
        alpha_values=sorted(np.unique(rgba[...,3]).tolist()))

def emissive(rgba):
    rgb=rgba[...,:3].astype(np.int16); alpha=rgba[...,3]>0
    R,G,B=rgb[...,0],rgb[...,1],rgb[...,2]
    # saturated amber glow only: windows/lantern/forge. Strict B/R-B excludes sunlit plaster/stone
    mask=alpha&(R>180)&(G>80)&(B<85)&((R-B)>140)&((G-B)>55)
    dil=ndimage.binary_dilation(mask,iterations=2)&alpha
    lab,n=ndimage.label(dil)
    if n:
        sizes=ndimage.sum(dil,lab,range(1,n+1))
        keep=np.isin(lab,[i+1 for i,s in enumerate(sizes) if s>=150])
        mask=keep & ndimage.binary_dilation(mask,iterations=1) & alpha
    out=np.zeros_like(rgba[...,:3])
    # keep original warm colour, boosted a touch
    boosted=np.clip(rgb.astype(np.float32)*1.15,0,255).astype(np.uint8)
    out[mask]=boosted[mask]
    return out, int(mask.sum())

entries=[]; previews=[]
for name,src,pix in ASSETS:
    raw=np.asarray(Image.open(D+pix).convert("RGBA"))
    before=metrics(trim(raw.copy())[0])
    cut,offset=trim(despill_choke(raw.copy()))
    Image.fromarray(cut).save(D+name+".png")
    em,em_px=emissive(cut)
    Image.fromarray(em).save(D+name+"_e.png")
    met=metrics(cut)
    h=hashlib.sha256(open(D+src,'rb').read()).hexdigest()
    w,hh=met["size"]
    entries.append({
        "name":name,"variant":"day","key_colour":"magenta","key_color":"#FF00FF",
        "file":name+".png","normal_file":name+"_n.png","emissive_file":name+"_e.png",
        "source":src,"source_sha256":h,
        "size":met["size"],"pivot":[w//2,hh-1],"pivot_anchor":"bottom",
        "transparent":True,"ground_shadow":False,"ground_patch":False,
        "light_direction":"upper-left","lighting":"neutral midday daylight, not sunset",
        "status":"candidate, not final (independent QC pending)",
        "cutout":"pixfix --no-config process --chroma-key FF00FF --chroma-tolerance 0.25 --no-quantize --grid-size 2 --overwrite + despill/choke (make_combined.py) + trim, binary alpha",
        "trim_offset":list(offset),
        "opaque_px":met["opaque"],"edge_px":met["edge"],
        "magenta_fringe_edge_gt60":met["magenta_fringe_edge_gt60"],
        "magenta_fringe_edge_gt40":met["magenta_fringe_edge_gt40"],
        "magenta_opaque_gt120":met["magenta_opaque_gt120"],
        "alpha_values":met["alpha_values"],
        "pixfix_raw_fringe_edge_gt60":before["magenta_fringe_edge_gt60"],
        "emissive_px":em_px,
    })
    previews.append((name,cut,em))
    print(name,met,"emissive_px",em_px,"before_fringe",before["magenta_fringe_edge_gt60"])

# manifest: merge into batch10/manifest.json if other agents created one, replacing our names
mp=D+"manifest.json"
existing=[]
if os.path.exists(mp):
    try:
        old=json.load(open(mp))
        existing=old.get("assets",[]) if isinstance(old,dict) else old
    except Exception:
        existing=[]
ours={e["name"] for e in entries}
merged=[e for e in existing if isinstance(e,dict) and e.get("name") not in ours]+entries
json.dump({"variant":"day","key_colour":"magenta","assets":merged},open(mp,"w"),indent=1)
# also standalone manifest for these two
json.dump({"variant":"day","key_colour":"magenta","assets":entries},open(D+"manifest_cottage_workshop.json","w"),indent=1)

# preview dark: both assets + emissive row
panel_w,panel_h=720,620
sheet=Image.new("RGB",(panel_w*2,panel_h+40),(18,18,28)); d=ImageDraw.Draw(sheet)
for i,(name,cut,em) in enumerate(previews):
    p=Image.fromarray(cut); p.thumbnail((panel_w-40,panel_h-80))
    sheet.paste(p,(i*panel_w+(panel_w-p.width)//2,40),p)
    d.text((i*panel_w+12,10),f"{name} {cut.shape[1]}x{cut.shape[0]} day/magenta-key",fill=(255,255,255))
sheet.save(D+"preview_dark_cottage_workshop.png")
print("preview",sheet.size)
