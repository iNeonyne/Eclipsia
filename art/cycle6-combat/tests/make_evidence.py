#!/usr/bin/env python3
"""Headless readability proxy evidence (NOT in-engine/device/human).
Renders telegraph tiers (fill checker from Core pattern + two-tone
edge) on core grounds at phone-reference scale, plus grayscale and
CVD-simulated copies. Internal pack evidence only."""
import os
from PIL import Image, ImageDraw
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,"..","evidence")
os.makedirs(OUT,exist_ok=True)
BAYER=[[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]
TIERS=[("Light",.17,(255,112,51)),("Standard",.33,(255,112,51)),
       ("Heavy",.61,(255,112,51)),("Signature",.78,(204,56,115))]
GROUNDS=[("marble",(232,224,204)),("grass",(90,122,58)),
         ("dark",(56,49,42)),("corruption",(107,47,160))]
CELL=8  # px per 1/16u texel -> 128px per ground unit, enlarged proxy
W,H=4*260,4*260
img=Image.new("RGB",(W,H),(0,0,0)); d=ImageDraw.Draw(img)
for gi,(gname,g) in enumerate(GROUNDS):
  for ti,(tname,cov,hue) in enumerate(TIERS):
    ox,oy=ti*260,gi*260
    d.rectangle([ox,oy,ox+259,oy+259],fill=g)
    cx,cy,r=ox+130,oy+130,105
    for y in range(oy,oy+260):
      for x in range(ox,ox+260):
        dx,dy=x-cx,y-cy; dist=(dx*dx+dy*dy)**.5
        if dist<=r:
          tx,ty=(x-ox)//CELL,(y-oy)//CELL
          on=(BAYER[ty&3][tx&3]+.5)/16<cov
          dark=((tx+(ty>>1))&1)==1
          tone=.20 if (on and dark) else 1.0
          a=.62*(1.0 if on else .22)
          col=tuple(int(a*tone*hue[i]+(1-a)*g[i]) for i in range(3))
          img.putpixel((x,y),col)
    # two-tone edge: dark outer, bright inner (widths scaled by tier)
    ew=[7,8,10,13][ti]
    d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=(36,3,10),width=ew//2)
    d.ellipse([cx-r+ew//2,cy-r+ew//2,cx+r-ew//2,cy+r-ew//2],
              outline=(255,224,184),width=ew-ew//2)
    if tname=="Signature":
      d.ellipse([cx-r+26,cy-r+26,cx+r-26,cy+r-26],
                outline=(36,3,10),width=5)
    d.text((ox+8,oy+8),f"{tname} on {gname}",fill=(255,255,255))
img.save(os.path.join(OUT,"telegraph-tiers-grounds.png"))
img.convert("L").convert("RGB").save(os.path.join(OUT,"telegraph-tiers-grayscale.png"))
# phone shrink proxy: 25% linear
img.resize((W//4,H//4),Image.LANCZOS).save(os.path.join(OUT,"telegraph-tiers-phone25.png"))
CVD={"deutan":[[.367322,.860646,-.227968],[.280085,.672501,.047413],[-.011820,.042940,.968881]],
     "protan":[[.152286,1.052583,-.204868],[.114503,.786281,.099216],[-.003882,-.048116,1.051998]],
     "tritan":[[1.255528,-.076749,-.178779],[-.078411,.930809,.147602],[.004733,.691367,.303900]]}
small=img.resize((W//2,H//2),Image.LANCZOS)
for name,m in CVD.items():
  px=small.load(); out=Image.new("RGB",small.size); op=out.load()
  for y in range(small.height):
    for x in range(small.width):
      r,g,b=[c/255 for c in px[x,y]]
      op[x,y]=tuple(max(0,min(255,int(255*sum(m[i][j]*v for j,v in enumerate((r,g,b)))))) for i in range(3))
  out.save(os.path.join(OUT,f"telegraph-tiers-cvd-{name}.png"))
print("evidence written:",sorted(os.listdir(OUT)))
