import json, hashlib, pathlib
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
D=pathlib.Path.home()/"workspace/your_files/ch1-assets/batch10"
NAMES=["west_orchard_tree","west_well"]

def despill_choke(rgba, thresh=40):
    a=rgba.copy(); rgb=a[...,:3].astype(np.int16); alpha=a[...,3]>0
    m=np.minimum(rgb[...,0],rgb[...,2])-rgb[...,1]
    for _ in range(2):
        edge=alpha & ~ndimage.binary_erosion(alpha)
        alpha=alpha & ~(edge & (m>thresh))
    band=alpha & ~ndimage.binary_erosion(alpha,iterations=2)
    excess=np.clip(m-10,0,None)
    for c in (0,2):
        rgb[...,c]=np.where(band, rgb[...,c]-excess, rgb[...,c])
    rgb=np.clip(rgb,0,255).astype(np.uint8); rgb[~alpha]=0
    return np.dstack([rgb,(alpha*255).astype(np.uint8)])

def trim_pad(rgba,pad=8):
    ys,xs=np.where(rgba[...,3]>0)
    c=rgba[ys.min():ys.max()+1,xs.min():xs.max()+1]
    out=np.zeros((c.shape[0]+2*pad,c.shape[1]+2*pad,4),np.uint8)
    out[pad:pad+c.shape[0],pad:pad+c.shape[1]]=c
    return out,[int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1]

def metrics(rgba):
    alpha=rgba[...,3]>0; edge=alpha & ~ndimage.binary_erosion(alpha)
    rgb=rgba[...,:3].astype(np.int16); m=np.minimum(rgb[...,0],rgb[...,2])-rgb[...,1]
    return dict(size=[int(rgba.shape[1]),int(rgba.shape[0])],opaque_px=int(alpha.sum()),
      coverage_pct=round(100*alpha.mean(),2),edge_px=int(edge.sum()),
      magenta_fringe_edge_px=int((edge&(m>60)).sum()),
      magenta_opaque_px=int((alpha&(m>120)).sum()),
      alpha_values=sorted(np.unique(rgba[...,3]).tolist()))

man={"batch":"batch10","variant":"day","style":"2:1 dimetric iso pixel, neutral midday upper-left, not sunset, solid magenta #FF00FF key (opposite green for tree), no ground/shadow",
 "pipeline":"media.image_gen -> pixfix chroma-key FF00FF tol0.12 --no-quantize --min-confidence 1.0 (no snap) -> combined despill/choke (2x edge choke m>40, 2px despill) -> trim+8px pad, binary alpha -> spritefusion-sprite-normals _n; emissive _e black",
 "assets":{}}
finals={}
for n in NAMES:
    pix=np.asarray(Image.open(D/f"raw/{n}_pixfix_raw.png").convert("RGBA"))
    before=metrics(pix)
    out,bbox=trim_pad(despill_choke(pix))
    finals[n]=out
    Image.fromarray(out).save(D/f"{n}.png")
    Image.fromarray(out).save(D/f"{n}_day.png")
    e=np.zeros_like(out); e[...,3]=out[...,3]
    Image.fromarray(e).save(D/f"{n}_e.png")
    man["assets"][n]=dict(files=[f"{n}.png",f"{n}_day.png",f"{n}_n.png",f"{n}_e.png"],
      source_magenta=f"raw/{n}_magenta.png",pixfix_raw=f"raw/{n}_pixfix_raw.png",
      source_bbox=bbox,before_despill=before,final=metrics(out),
      emissive="black RGB, alpha = base alpha",normal="spritefusion-sprite-normals, OpenGL, alpha forced to base")
# preview day: light + dark rows
def panel(rgba,bg,w=760,h=760):
    p=Image.fromarray(rgba); p.thumbnail((w-40,h-50))
    c=Image.new("RGB",(w,h),bg); c.paste(p,((w-p.width)//2,40),p); return c
sheet=Image.new("RGB",(1520,1520),(240,240,240)); d=ImageDraw.Draw(sheet)
for row,(bg,fg,label) in enumerate([((240,240,240),(0,0,0),"DAY light"),((22,24,34),(255,255,255),"DAY dark")]):
    for col,n in enumerate(NAMES):
        sheet.paste(panel(finals[n],bg),(col*760,row*760))
        d.text((col*760+14,row*760+12),f"{n} - {label}",fill=fg)
sheet.save(D/"preview_day.png")
json.dump(man,open(D/"manifest_tree_well.json","w"),indent=1)
print(json.dumps(man,indent=1))
