from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
import numpy as np
from scipy import ndimage
import os

ROOT='/home/hatch/workspace/Eclipsia'
OUT=f'{ROOT}/studio/evidence/elyra-iso-mock-2026-12-29'
SRC='/home/hatch/workspace/user/files/1000536770_21_pels.png'

# --- extract front sprite (cell 1, top-left of 4x2 sheet) ---
sheet=Image.open(SRC).convert('RGB')
cell=sheet.crop((0,0,384,512))
a=np.array(cell).astype(int)
# near-white, low saturation = background candidate
mx=a.max(axis=2); mn=a.min(axis=2)
cand=(mn>222)&((mx-mn)<28)
lab,n=ndimage.label(cand)
border=np.unique(np.concatenate([lab[0,:],lab[-1,:],lab[:,0],lab[:,-1]]))
bg=np.isin(lab,border[border>0])
alpha=np.where(bg,0,255).astype(np.uint8)
# erode 1px to kill white fringe, then feather
alpha=ndimage.binary_erosion(alpha>0,iterations=1).astype(np.uint8)*255
sprite=cell.convert('RGBA'); sprite.putalpha(Image.fromarray(alpha).filter(ImageFilter.GaussianBlur(0.6)))
bbox=sprite.getbbox(); sprite=sprite.crop(bbox)
sprite.save(f'{OUT}/sprite_front_extracted.png')
print('sprite',sprite.size,'bbox',bbox)

def scaled(h):
    w=round(sprite.width*h/sprite.height)
    s=sprite.resize((w,h),Image.LANCZOS)
    s=ImageEnhance.Sharpness(s).enhance(1.35)
    s=ImageEnhance.Color(s).enhance(1.05)
    return s

def grade(img, warm=0.0, bright=1.0, sat=1.0, vig=0.0, tint=None):
    img=ImageEnhance.Brightness(img).enhance(bright)
    img=ImageEnhance.Color(img).enhance(sat)
    if warm:
        r,g,b=img.split()
        r=r.point(lambda v:min(255,int(v*(1+warm))))
        b=b.point(lambda v:int(v*(1-warm*0.9)))
        img=Image.merge('RGB',(r,g,b))
    if tint:
        img=Image.blend(img,Image.new('RGB',img.size,tint),0.12)
    if vig:
        w,h=img.size
        y,x=np.mgrid[0:h,0:w]
        d=np.sqrt(((x-w/2)/(w/2))**2+((y-h/2)/(h/2))**2)
        f=np.clip(1-vig*np.clip(d-0.55,0,None)**1.5,0.55,1)
        img=Image.fromarray((np.array(img)*f[...,None]).astype(np.uint8))
    return img

def place(bg_path, feet, h, shadow_alpha=110, **g):
    img=grade(Image.open(bg_path).convert('RGB'),**g).convert('RGBA')
    s=scaled(h); fx,fy=feet
    # contact shadow: iso ellipse offset right/down
    sh=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(sh)
    sw=s.width*0.62
    d.ellipse([fx-sw/2+6,fy-11,fx+sw/2+6,fy+11],fill=(10,8,20,shadow_alpha))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    img.alpha_composite(s,(fx-s.width//2,fy-h+4))
    return img.convert('RGB')

variants=[
 # file, bg, feet, height, grade, label
 ('variant1_plaza_grey_160.png', f'{ROOT}/studio/evidence/m2-ch1-build-2026-12-29/town_plaza.png',(455,492),160,
  dict(bright=1.0,sat=0.92,vig=0.18), '1  GREY PLAZA - neutral light - sprite 160px'),
 ('variant2_market_warm_185.png', f'{ROOT}/studio/evidence/m2-ch1-build-2026-12-29/town_market.png',(468,612),185,
  dict(warm=0.07,bright=1.03,sat=1.08,vig=0.30), '2  MARKET - warm toon grade - sprite 185px'),
 ('variant3_shrine_dusk_210.png', f'{ROOT}/studio/evidence/m2-ch1-build-2026-12-29/town_shrine.png',(655,648),210,
  dict(warm=-0.03,bright=0.94,sat=1.02,vig=0.38,tint=(38,34,72)), '3  SHRINE - dusk grade - sprite 210px'),
]
imgs=[]
for fn,bg,feet,h,g,label in variants:
    im=place(bg,feet,h,**g); im.save(f'{OUT}/{fn}'); imgs.append((im,label)); print(fn,im.size)

# numbered sheet: label strip above each 1280x720
try: font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
except: font=ImageFont.load_default()
sheet_img=Image.new('RGB',(1280,3*(720+56)),(18,18,28))
d=ImageDraw.Draw(sheet_img)
for i,(im,label) in enumerate(imgs):
    y=i*(720+56)
    d.text((24,y+12),label,font=font,fill=(240,238,255))
    sheet_img.paste(im,(0,y+56))
sheet_img.save(f'{OUT}/elyra_iso_mock_numbered.png')
print('numbered',sheet_img.size)
