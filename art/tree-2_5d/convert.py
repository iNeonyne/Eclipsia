from PIL import Image, ImageFilter
import collections, json, os
base=os.path.expanduser('~/workspace/your_files/tree-2_5d')
im=Image.open(f'{base}/tree_render_raw.png').convert('RGB')
print('raw',im.size, collections.Counter(im.getdata()).most_common(5))
# Background is near-white light grey; label ISO top-left small.
# Mask: not background (all channels >225 and low saturation) and exclude label region y<80,x<120
w,h=im.size
mask=Image.new('L',(w,h),0)
px=im.load(); mp=mask.load()
for y in range(h):
 for x in range(w):
  r,g,b=px[x,y]
  bg = (r>218 and g>218 and b>218 and max(r,g,b)-min(r,g,b)<18) 
  if not bg and not (x<140 and y<90):
   mp[x,y]=255
# remove soft shadow: very light grey low-sat pixels already bg; also drop faint shadow (r~200 grey)
# bbox
print('bbox',mask.getbbox())
rgba=im.convert('RGBA'); rgba.putalpha(mask)
crop=rgba.crop(mask.getbbox())
print('crop',crop.size)
# Target native sprite: fit into 256x320 (256 PPU density intent, ~1x1.25 world units display; pixels visible)
# Actually for detailed: 320 wide native? Choose 256x288.
TW,TH=256,320
scale=min((TW-8)/crop.width,(TH-8)/crop.height)
nw,nh=round(crop.width*scale),round(crop.height*scale)
small=crop.resize((nw,nh),Image.LANCZOS)
# binary alpha threshold
a=small.split()[3].point(lambda v:255 if v>110 else 0)
small.putalpha(a)
# Palette cleanup: quantize RGB of opaque pixels to limited palette, remap greens darker/richer
rgb=small.convert('RGB')
# darken/saturate slightly via point? do per-pixel classification to curated palette
palette=[
 (10,24,16),(16,38,24),(22,54,32),(30,72,40),(42,94,48),(62,122,62),(92,150,78), # greens dark->light
 (28,18,12),(48,30,18),(72,44,26),(98,62,36),(128,84,50), # bark
 (20,20,24),(240,170,60),(255,205,90),(190,120,40), # iron/lantern
]
def nearest(c):
 r,g,b=c
 if r>140 and r>g+35 and g>b:
  cand=palette[13:]
  return min(cand,key=lambda p:(r-p[0])**2+(g-p[1])**2+(b-p[2])**2)
 if r>g and r>b: # bark by red luminance band
  idx=0 if r<35 else 1 if r<60 else 2 if r<85 else 3 if r<115 else 4
  return palette[7+idx]
 # greens by green-channel band (keeps 3D shading planes, no black holes)
 idx=0 if g<38 else 1 if g<58 else 2 if g<78 else 3 if g<100 else 4 if g<128 else 5 if g<160 else 6
 return palette[idx]
sp=small.load()
for y in range(nh):
 for x in range(nw):
  r,g,b,al=sp[x,y]
  if al:
   nr,ng,nb=nearest((r,g,b)); sp[x,y]=(nr,ng,nb,255)
# remove studio floor shadow near base: light low-saturation grey -> transparent
sp=small.load()
for y in range(int(nh*0.76),nh):
 for x in range(nw):
  r,g,b,al=sp[x,y]
  # original colour lost after palette map; bright-green puddle pixels are palette[6] in base zone
  if al and ((r,g,b)==palette[6] or (y>nh*0.86 and (r,g,b)==palette[5])):
   sp[x,y]=(0,0,0,0)
# remove isolated single pixels / fill single holes (cleanup)
for _ in range(2):
 src=small.copy(); spx=src.load(); out=small.load()
 for y in range(1,nh-1):
  for x in range(1,nw-1):
   neigh=[spx[x+dx,y+dy] for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))]
   opaque=[n for n in neigh if n[3]]
   if spx[x,y][3] and len(opaque)<=1:
    out[x,y]=(0,0,0,0)
   elif not spx[x,y][3] and len(opaque)==4:
    out[x,y]=collections.Counter(opaque).most_common(1)[0][0]
# dark outline: transparent pixels adjacent to opaque -> outline color (only outer silhouette, 1px)
outline=(8,16,12,255)
src=small.copy(); spx=src.load()
# expand canvas first to fit outline + shadow
canvas=Image.new('RGBA',(TW,TH),(0,0,0,0))
ox=(TW-nw)//2; oy=TH-nh-6
# iso diamond shadow under roots (separate-ish but in preview sprite; also save no-shadow)
shadow=Image.new('RGBA',(TW,TH),(0,0,0,0))
from PIL import ImageDraw
d=ImageDraw.Draw(shadow)
cx,cy=TW//2,TH-18
d.polygon([(cx,cy-20),(cx+72,cy),(cx,cy+20),(cx-72,cy)],fill=(8,14,10,75))
# dither shadow edge: keep simple
canvas.alpha_composite(shadow)
# outline layer
ol=Image.new('RGBA',(nw,nh),(0,0,0,0)); op=ol.load()
for y in range(nh):
 for x in range(nw):
  if not spx[x,y][3]:
   if any(0<=x+dx<nw and 0<=y+dy<nh and spx[x+dx,y+dy][3] for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))):
    op[x,y]=outline
canvas.alpha_composite(ol,(ox,oy))
canvas.alpha_composite(small,(ox,oy))
canvas.save(f'{base}/tree_2_5d_pixel.png')
# no-shadow version
ns=Image.new('RGBA',(TW,TH),(0,0,0,0)); ns.alpha_composite(ol,(ox,oy)); ns.alpha_composite(small,(ox,oy)); ns.save(f'{base}/tree_2_5d_pixel_noshadow.png')
# preview x3 nearest on dark + light checker-ish backgrounds
for name,bg in [('preview_dark',(24,28,34,255)),('preview_light',(238,240,242,255))]:
 prev=Image.new('RGBA',(TW*3,TH*3),bg); prev.alpha_composite(canvas.resize((TW*3,TH*3),Image.NEAREST)); prev.convert('RGB').save(f'{base}/tree_2_5d_{name}.png')
cols=collections.Counter([p for p in canvas.getdata() if p[3]>0])
print('sprite',canvas.size,'content',nw,nh,'offset',ox,oy,'colors',len(cols))
print(cols.most_common())
json.dump({'source':'sculta-tree/tree.sculta (ground removed)','render':'Sculta 0.5.1 iso 2048 AA','sprite':'tree_2_5d_pixel.png','size':[TW,TH],'pivot':[TW//2,TH-18],'colors':len(cols),'alpha':'binary except shadow 75','palette':[list(c) for c in palette]},open(f'{base}/manifest.json','w'),indent=2)
