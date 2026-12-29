import numpy as np, math, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
SRC=Path.home()/"workspace/user/files/1000536792_0_wrvz.webp"
OUT=Path(__file__).resolve().parent
im=np.array(Image.open(SRC).convert("RGB")).astype(float)
BG=np.array([24,22,36],float)
dist=np.sqrt(((im-BG)**2).sum(2))
# S figure bounds (1920x1280, gaps between figures)
x0,x1=0,420
mask=dist[:,x0:x1]>12
mask[1145:,:]=dist[1145:,x0:x1]>24
mask[:300,:]=False
lab,n=ndimage.label(mask); sizes=ndimage.sum(mask,lab,range(1,n+1))
keep=np.zeros_like(mask)
for i,s in enumerate(sizes,1):
    if s==max(sizes): keep[lab==i]=True
holes=ndimage.binary_fill_holes(keep)&~keep
hl,hn=ndimage.label(holes)
if hn:
    hs=ndimage.sum(holes,hl,range(1,hn+1))
    for i,sz in enumerate(hs,1):
        if sz<200: keep[hl==i]=True
ys,xs=np.where(keep); y0,y1,xa,xb=ys.min(),ys.max(),xs.min(),xs.max()
crop=im[y0:y1+1,x0+xa:x0+xb+1]; a=keep[y0:y1+1,xa:xb+1].astype(float)
print("bbox",x0+xa,y0,x0+xb,y1,crop.shape)
# downscale to height 220 premultiplied
TH=220; scale=TH/crop.shape[0]; nw=round(crop.shape[1]*scale)
prem=np.dstack([crop*a[...,None],a*255]).astype(np.uint8)
small=np.array(Image.fromarray(prem,"RGBA").resize((nw,TH),Image.LANCZOS)).astype(float)
alpha=small[...,3]; rgb=np.zeros_like(small[...,:3]); nz=alpha>0
rgb[nz]=np.clip(small[...,:3][nz]*255/alpha[nz,None],0,255)
ba=(alpha>=110).astype(np.uint8)*255
rgba=np.dstack([rgb,ba]).astype(np.uint8); rgba[ba==0]=0
sprite=Image.fromarray(rgba,"RGBA")
sprite.save(OUT/"elyra_s_whole_sprite.png")
# frames
W=H=320; frames=[]
rng=np.random.default_rng(7)
speck=[(rng.integers(10,W-10),rng.integers(0,H),rng.integers(2,5)) for _ in range(70)]
for f in range(8):
    ph=2*math.pi*f/8; s=math.sin(ph)
    bob=-abs(math.sin(ph))*10  # two steps per cycle? abs gives 2 bobs
    # actually 8f: contacts at 0,4
    tilt=3.4*s; sway=7*s; squash=1-0.018*math.cos(2*ph)
    fr=Image.new("RGBA",(W,H),(24,22,36,255))
    d=ImageDraw.Draw(fr)
    # ground speckles moving down (walking toward viewer)
    for (x,y,r) in speck:
        yy=(y+f*14)%H
        if yy>238: d.ellipse([x,yy,x+r,yy+r//2+1],fill=(74,70,92,255))
    # shadow
    sh_w=118-abs(math.sin(ph))*10
    d.ellipse([W/2-sh_w/2,272,W/2+sh_w/2,292],fill=(12,11,20,255))
    sp=sprite.resize((nw,round(TH*squash)),Image.NEAREST)
    sp=sp.rotate(tilt, resample=Image.NEAREST, center=(sp.width/2,sp.height-4))
    fr.alpha_composite(sp,(round(W/2-sp.width/2+sway),round(286-sp.height+bob)))
    frames.append(fr)
    fr.save(OUT/f"walk_s_frame_{f+1}.png")
big=[f.resize((640,640),Image.NEAREST) for f in frames]
big[0].save(OUT/"elyra_walk_s.gif",save_all=True,append_images=big[1:],duration=110,loop=0)
# numbered proof 4x2
cell=320; proof=Image.new("RGBA",(cell*4,(cell+36)*2),(24,22,36,255))
d=ImageDraw.Draw(proof)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",26)
except: font=ImageFont.load_default()
for i,fr in enumerate(frames):
    cx,cy=(i%4)*cell,(i//4)*(cell+36)
    proof.alpha_composite(fr,(cx,cy+36)); d.text((cx+12,cy+5),f"{i+1}",fill=(255,255,255,255),font=font)
proof.save(OUT/"numbered_proof_walk_s.png")
(OUT/"README.md").write_text("# Elyra walk (uploaded ref)\nWhole-sprite S front, 8 frames, 110ms, bob/sway/tilt/squash + shadow/ground motion. No layers, no leg redraw — procedural candidate, not final.\n")
print("done",nw,TH)
