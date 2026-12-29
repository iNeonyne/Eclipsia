from PIL import Image, ImageFilter
import numpy as np, os
base=os.path.dirname(os.path.abspath(__file__))
src=Image.open(f'{base}/source-turnaround.jpg').convert('RGB')
cut=Image.open(f'{base}/cutout-anime.png').convert('RGBA')
# Use original RGB (rembg RGB is premultiplied/darkened where alpha<255).
# Boost alpha: black dress panels on dark bg got alpha ~120 (ghosting).
from scipy import ndimage
a0=np.array(cut)[:,:,3].astype(np.float32)
mask=a0>40
# anime model gave alpha=0 on side-view black dress; recover via distance
# from the smooth background gradient (per-row median colour)
srcf=np.array(src).astype(float)
bg=np.median(srcf,axis=1,keepdims=True)
dist=np.sqrt(((srcf-bg)**2).sum(axis=2))
mask2=dist>13
# kill horizontal grid-line rows (mask spans most of the width there)
cov=mask2.mean(axis=1)
for y in range(1,len(cov)-1):
    if cov[y]>0.6:
        mask2[y]=mask2[y-1]&mask2[y+1]
mask2=ndimage.binary_opening(mask2,structure=np.ones((3,3)))
mask2[:115]=False  # halo glow would thicken the ring
mask2[698:]=False  # floor shadow
mask2[:,:356]=False; mask2[:,987:]=False  # front/back alpha already clean; dist mask only for sides
mask=mask|mask2
# drop large bg-coloured slabs (leg/arm gaps) but keep small dress highlights
low=mask&(dist<5)
llab,ln=ndimage.label(low)
lsizes=ndimage.sum(low,llab,range(1,ln+1))
lkeep=np.zeros(ln+1,bool); lkeep[1:]=lsizes>250
mask=mask&~lkeep[llab]
# drop small stray components (floor streaks/shadows), keep halo+figures
lab,n=ndimage.label(mask)
sizes=ndimage.sum(mask,lab,range(1,n+1))
keep=np.zeros(n+1,bool); keep[1:]=sizes>150
for i in range(1,n+1):  # drop floor-shadow components near the ground line
    ys,xs=np.where(lab==i)
    if len(ys) and ys.min()>685: keep[i]=False
mask=keep[lab]
# fill enclosed ghost holes (black dress panels got low alpha) but not true
# background holes (halo interior, leg gap: alpha ~0 there)
filled=ndimage.binary_fill_holes(mask)
holes=filled & ~mask
hlab,hn=ndimage.label(holes)
a=a0.copy()
for i in range(1,hn+1):
    h=hlab==i
    ys,xs=np.where(h)
    side=356<=xs.mean()<987
    if (side and h.sum()<=60) or (h.sum()>20 and (dist[h].mean()>6 and (a0[h].mean()>22 or (side and dist[h].mean()>9 and ys.min()>200 and ys.max()<650)))):
        a[h]=255
        print('filled hole',int(h.sum()),'mean alpha',round(float(a0[h].mean()),1))
a=np.where(mask,np.maximum(a,200),a)
a=np.clip((a-35)/(115-35),0,1)
a=(a*a*(3-2*a)*255).astype(np.uint8)  # smoothstep
alpha=Image.fromarray(a).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.6))
fig_all=src.convert('RGBA'); fig_all.putalpha(alpha)
regions={'front':(0,356),'right':(356,672),'left':(672,987),'back':(987,1344)}
BG=(176,176,176); SIZE=1024; SCALE=880/632; BASELINE=952
outs={}
for name,(x0,x1) in regions.items():
    crop=fig_all.crop((x0,58,x1,714))  # excludes title + labels
    aa=np.array(crop)[:,:,3]
    ys,xs=np.where(aa>20)
    box=(max(xs.min()-6,0),max(ys.min()-6,0),min(xs.max()+7,crop.width),min(ys.max()+7,crop.height))
    fig=crop.crop(box)
    nw,nh=round(fig.width*SCALE),round(fig.height*SCALE)
    fig=fig.resize((nw,nh),Image.LANCZOS)
    canvas=Image.new('RGB',(SIZE,SIZE),BG)
    canvas.paste(fig,((SIZE-nw)//2,BASELINE-nh),fig)
    canvas.save(f'{base}/elyra-tripo-{name}.png')
    outs[name]=canvas
    print(name,'srcbox',box,'scaled',nw,nh)
sheet=Image.new('RGB',(2048,512),BG)
for i,name in enumerate(['front','right','left','back']):
    sheet.paste(outs[name].resize((512,512),Image.LANCZOS),(i*512,0))
sheet.save(f'{base}/elyra-tripo-contact-sheet.png')
print('done')
