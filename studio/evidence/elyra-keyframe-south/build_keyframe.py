from PIL import Image, ImageFilter, ImageDraw
import numpy as np, json, os
SRC="media-generation-create-one-single-full-body-ga-0-ef518dd0-ca06-4e6c-bcf0-9f7b4ae98aea.webp"
OUT="."
im=Image.open(SRC).convert("RGB"); a=np.asarray(im).astype(int)
r,g,b=a[:,:,0],a[:,:,1],a[:,:,2]
# green key: dominance
dom=g-np.maximum(r,b)
alpha=np.clip((90-dom)/70*255,0,255).astype(np.uint8)
# despill
g2=np.minimum(g,np.maximum(r,b)+12)
rgb=np.dstack([r,g2,b]).astype(np.uint8)
# boost crimson eyes: face region approx x .42-.58, y .10-.16, red-dominant pixels
h,w=r.shape
yy,xx=np.mgrid[0:h,0:w]
eye=(xx>w*.40)&(xx<w*.60)&(yy>h*.09)&(yy<h*.17)&(r>90)&(r>g+30)
rgb[eye]=np.dstack([np.minimum(255,r[eye]*1.25+30),np.minimum(g[eye],45),np.minimum(b[eye],55)])[0] if False else rgb[eye]
rr=rgb[:,:,0].astype(int); gg=rgb[:,:,1].astype(int); bb=rgb[:,:,2].astype(int)
rr[eye]=np.minimum(255,rr[eye]*1.3+35); gg[eye]=np.minimum(gg[eye],42); bb[eye]=np.minimum(bb[eye],52)
rgb=np.dstack([rr,gg,bb]).astype(np.uint8)
rgba=np.dstack([rgb,alpha])
img=Image.fromarray(rgba,"RGBA")
bbox=img.getchannel("A").point(lambda v:255 if v>128 else 0).getbbox()
print("bbox",bbox)
char=img.crop(bbox)
# scale to height 714 (halo top y=22, feet bottom 736)
H=714; W=round(char.width*H/char.height)
char=char.resize((W,H),Image.LANCZOS)
# binary alpha
ca=np.asarray(char).copy(); ca[:,:,3]=np.where(ca[:,:,3]>128,255,0)
char=Image.fromarray(ca,"RGBA")
# quantize to <=120 colours (leave room outline/underpaint)
q=char.convert("RGB").quantize(colors=110,method=Image.MEDIANCUT)
pal=q.getpalette()[:110*3]
qrgb=q.convert("RGB")
char=np.dstack([np.asarray(qrgb),ca[:,:,3]])
# place on 512x768, feet bottom 736, centred x
canvas=np.zeros((768,512,4),dtype=np.uint8)
x0=(512-W)//2; y0=734-H
canvas[y0:y0+H,x0:x0+W]=char
# repaint irises crimson (quantize merged red->brown): brown blob in face region
R0,G0,B0=[canvas[:,:,i].astype(int) for i in range(3)]
Y0,X0=np.mgrid[0:768,0:512]
iris=(canvas[:,:,3]>0)&(Y0>106)&(Y0<130)&(((X0>218)&(X0<254))|((X0>260)&(X0<296)))&(R0>75)&(R0<185)&(G0>35)&(G0<115)&(B0<95)&(R0>G0+28)
print("iris px",int(iris.sum()))
canvas[iris&(Y0<116)]=[122,10,26,255]
canvas[iris&(Y0>=116)&(Y0<126)]=[205,22,44,255]
canvas[iris&(Y0>=126)]=[238,62,78,255]
canvas[:48]=0  # erase generated halo; redraw clean ring below
from scipy import ndimage
lab,n=ndimage.label(canvas[:,:,3]>0)
sizes=ndimage.sum(canvas[:,:,3]>0,lab,range(1,n+1))
small=np.isin(lab,[i+1 for i,sz in enumerate(sizes) if sz<60])
print("stray px removed",int(small.sum())); canvas[small]=0
opaque=canvas[:,:,3]>0
# separation outline: dilate 2px, cool blue-grey, behind character
mask=Image.fromarray((opaque*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))
outline=(np.asarray(mask)>0)&~opaque
# classify layers
R,G,B=[canvas[:,:,i].astype(int) for i in range(3)]
Y,X=np.mgrid[0:768,0:512]
gold=(R>140)&(G>85)&(B<140)&(R>B+55)
pale_gold=(R>185)&(G>140)&(B<190)&(R>B+35)&(G>B+5)
halo=opaque&((Y<48)|((Y<90)&gold)|((Y<72)&pale_gold))
purple=opaque&(B>40)&(B>G+25)&(R>G+12)&(B>R+10)&~halo
body_mask=opaque&~halo&~purple
def layer(mask,src=canvas):
    out=np.zeros_like(canvas); out[mask]=src[mask]; return out
body=layer(body_mask)
# underpaint: scarf over torso/neck (x 165-350,y<300) and lining interior -> dark dress; tail no underpaint
under=purple&(((X>160)&(X<355)&(Y<310))|((X>150)&(X<365)&(Y>=430)))
body[under]=[34,31,42,255]
# halo overlap over hair -> pale hair underpaint
hover=halo&(Y>58)
pass # no halo underpaint
# outline into body (not around halo top: keep, helps separation; exclude y<20)
body[outline&(Y>=95)]=[98,92,104,255]
scarf=layer(purple)
halo_l=np.zeros_like(canvas)
ell=((X-256)/58.0)**2+((Y-34)/16.0)**2
ring=(ell>0.72)&(ell<1.08)
halo_l[ring&(Y<34)]=[246,214,140,255]
halo_l[ring&(Y>=34)]=[205,158,76,255]
halo_l[ring&(ell>0.98)]=[150,108,48,255]
empty=np.zeros_like(canvas)
lab,n=ndimage.label(body[:,:,3]>0)
sizes=ndimage.sum(body[:,:,3]>0,lab,range(1,n+1))
small=np.isin(lab,[i+1 for i,sz in enumerate(sizes) if sz<60])
print("body stray px removed",int(small.sum())); body[small]=0
layers={"body":body,"core":empty.copy(),"scarf":scarf,"halo":halo_l,"weapon":empty.copy(),"effects":empty.copy()}
# composite in validator order
comp=np.zeros_like(canvas)
for k in ["body","core","scarf","halo","weapon","effects"]:
    m=layers[k][:,:,3]>0; comp[m]=layers[k][m]
os.makedirs("layers",exist_ok=True)
def save(arr,path): Image.fromarray(arr,"RGBA").save(path); print(path, int((arr[:,:,3]>0).sum()))
save(comp,"elyra_idle_s_f0_512x768.png")
for k,v in layers.items(): save(v,f"layers/elyra_idle_s_f0_{k}_512x768.png")
# cell 256x384 nearest (exact partition)
def cell(arr): return np.asarray(Image.fromarray(arr,"RGBA").resize((256,384),Image.NEAREST))
save(cell(comp),"elyra_idle_s_f0_256x384.png")
for k,v in layers.items(): save(cell(v),f"layers/elyra_idle_s_f0_{k}_256x384.png")
# palette exactly 128
cols={}
flat=comp[comp[:,:,3]>0][:,:3]
for c in map(tuple,flat): cols[c]=cols.get(c,0)+1
top=sorted(cols,key=cols.get,reverse=True)
print("colours",len(top))
hexes=["#%02x%02x%02x"%c for c in top[:128]]
for extra in ["#221f2a","#625c68","#7a0a1a","#cd162c","#ee3e4e","#f6d68c","#cd9e4c","#966c30"]:
    if extra not in hexes: hexes.append(extra)
hexes=hexes[:128]
i=0
while len(hexes)<128:
    c="#%02x%02x%02x"%(i,i,i+1); i+=1
    if c not in hexes: hexes.append(c)
json.dump({"count":128,"colours":hexes},open("palette_keyframe.json","w"),indent=1)
# previews: dark, light, layers sheet, vs cycle20
def on_bg(arr,bg):
    base=Image.new("RGBA",(arr.shape[1],arr.shape[0]),bg+(255,))
    base.alpha_composite(Image.fromarray(arr,"RGBA")); return base.convert("RGB")
on_bg(comp,(18,20,28)).save("preview_dark.png")
on_bg(comp,(235,235,238)).save("preview_light.png")
sheet=Image.new("RGB",(512*3,768),(24,26,34))
for i,k in enumerate(["body","scarf","halo"]):
    sheet.paste(on_bg(layers[k],(24,26,34)),(i*512,0))
sheet.resize((1152,576),Image.LANCZOS).save("preview_layers_dark.png")
old=Image.open("../elyra-cycle20/idle/s/elyra_idle_s_f0_512x768.png").convert("RGBA")
vs=Image.new("RGB",(1024,768),(18,20,28))
for i,im2 in enumerate([old,Image.fromarray(comp,"RGBA")]):
    bg=Image.new("RGBA",(512,768),(18,20,28,255)); bg.alpha_composite(im2); vs.paste(bg.convert("RGB"),(i*512,0))
vs.save("preview_vs_cycle20_dark.png")
bb=Image.fromarray(comp,"RGBA").getchannel("A").getbbox(); print("final bbox",bb)
