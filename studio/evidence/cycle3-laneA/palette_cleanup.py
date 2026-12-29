from PIL import Image, ImageEnhance
import numpy as np, colorsys, os
src=os.path.expanduser("~/workspace/Eclipsia/studio/evidence/cycle3-laneA/media-generation-high-top-down-2d-pixel-art-rpg-0-c7d329b3-8279-4bd6-941c-696e710ec023.webp")
im=Image.open(src).convert("RGB")
im=ImageEnhance.Brightness(im).enhance(1.18); im=ImageEnhance.Color(im).enhance(0.92)
small=im.resize((427,240), Image.LANCZOS)
a=np.asarray(small).astype(np.float32)/255
h,w,_=a.shape
# HSV vectorized
mx=a.max(2); mn=a.min(2); d=mx-mn
hue=np.zeros((h,w)); 
r,g,b=a[:,:,0],a[:,:,1],a[:,:,2]
mask=d>1e-6
idx=(mx==r)&mask; hue[idx]=(60*((g-b)/np.where(d==0,1,d))[idx])%360
idx=(mx==g)&mask; hue[idx]=60*((b-r)/np.where(d==0,1,d))[idx]+120
idx=(mx==b)&mask; hue[idx]=60*((r-g)/np.where(d==0,1,d))[idx]+240
sat=np.where(mx==0,0,d/np.where(mx==0,1,mx))
L=(0.2126*r+0.7152*g+0.0722*b)*255
def ramp(hexes): return np.array([[int(x[i:i+2],16) for i in (0,2,4)] for x in hexes],dtype=np.uint8)
RAMPS={
 'leaf': ramp("4B5012 575112 606215 6B6D17 72751B 76761E 807F23 888431 8B8632".split()),
 'grassflat': ramp("636917 6B6D17 72751B 787B21 7F8124".split()),
 'stone': ramp("5F554C 665F58 676159 6C675F 767469 7E7C6E 868579 878579 94928B A2A09A".split()),
 'wood': ramp("311512 482413 4F2913 56321C 5A3B27 644630 765B3C 836A4D 957D5D".split()),
 'plaster': ramp("767166 878579 939186 AAA79D C6C4BB D8C9A3".split()),
 'purple': ramp("3E2854 4B2E63 5E3A7A 73508F 8A6BA8".split()),
 'gold': ramp("8A6B2A C6A740 E8C88A".split()),
 'cream': ramp("B8A888 D8C9A3 E3D7B8".split()),
}
# luminance breakpoints per ramp (Cainos L ranges)
def pick(name, Lv, lo, hi):
    pal=RAMPS[name]; t=np.clip((Lv-lo)/(hi-lo),0,1); i=np.round(t*(len(pal)-1)).astype(int)
    return pal[i]
out=np.zeros((h,w,3),dtype=np.uint8)
is_purple=(hue>290)&(sat>0.12)
is_green=(hue>=35)&(hue<95)&(sat>0.25)
is_gold=(hue>=35)&(hue<60)&(sat>0.45)&(L>120)
is_cream=(sat<0.35)&(L>150)
is_neutral=(sat<0.28)
is_wood=~(is_purple|is_green|is_neutral|is_cream)
out[is_wood]=pick('wood',L[is_wood],15,125)
out[is_neutral]=pick('stone',L[is_neutral],35,150)
out[is_cream]=pick('cream',L[is_cream],150,230)
out[is_green]=pick('leaf',L[is_green],15,205)
out[is_gold]=pick('gold',L[is_gold],120,210)
out[is_purple]=pick('purple',L[is_purple],30,150)
# flatten grass fields: very green + mid L -> grass base family (Cainos flat field)
flat=is_green&(L>85)&(L<135)&(sat>0.4)
out[flat]=pick('grassflat',L[flat],70,160)
img=Image.fromarray(out)
img.save("/tmp/clean2_native.png")
img.resize((1280,720),Image.NEAREST).save("/tmp/clean2_1280.png")
cols,counts=np.unique(out.reshape(-1,3),axis=0,return_counts=True)
print("colours",len(cols))
for c,n in sorted(zip(cols,counts),key=lambda x:-x[1])[:12]: print('#%02X%02X%02X'%tuple(c),n)
# --- hand pixel-edit regions (banner + canopies) on native grid ---
out2=np.array(Image.open("/tmp/clean2_native.png"))
yy,xx=np.mgrid[0:h,0:w]
banner=(xx>=344)&(xx<=378)&(yy>=108)&(yy<=186)
gold_emb=banner&(xx>=350)&(xx<=374)&(yy<=158)&(hue>=25)&(hue<65)&(sat>0.45)&(L>75)
purp=banner&~gold_emb&(hue>290)&(sat>0.10)
out2[purp]=pick('purple',L[purp]*1.6,30,150)  # lift folds so cloth reads
out2[gold_emb]=pick('gold',L[gold_emb],55,160)
for (x0,x1,y0,y1) in [(32,118,68,118),(222,308,122,168)]:
    can=(xx>=x0)&(xx<=x1)&(yy>=y0)&(yy<=y1)
    cream=can&(hue>=30)&(hue<70)&(sat>0.25)&(L>175)
    out2[cream]=pick('cream',L[cream],175,240)
    olive=can&is_green&(L>95)
    out2[olive]=pick('leaf',L[olive],40,240)
img2=Image.fromarray(out2); img2.save("/tmp/clean3_native.png")
img2.resize((1280,720),Image.NEAREST).save("/tmp/clean3_1280.png")
cols,counts=np.unique(out2.reshape(-1,3),axis=0,return_counts=True)
print("v3 colours",len(cols))
for c,n in sorted(zip(cols,counts),key=lambda x:-x[1])[:10]: print('#%02X%02X%02X'%tuple(c),n)
