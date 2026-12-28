from PIL import Image, ImageDraw
import random, math, os
OUT=os.path.expanduser("~/workspace/your_files/models-p0/cottage-trees-ground")
S=256; B=4  # 4px pixel blocks
def img(base): return Image.new("RGB",(S,S),base)
def wrap_rect(d,x,y,w,h,c):
 for dx in(-S,0,S):
  for dy in(-S,0,S): d.rectangle([x+dx,y+dy,x+dx+w-1,y+dy+h-1],fill=c)
def wrap_ellipse(d,x,y,w,h,c):
 for dx in(-S,0,S):
  for dy in(-S,0,S): d.ellipse([x+dx,y+dy,x+dx+w-1,y+dy+h-1],fill=c)
def speckle(im,rng,palette,n=900,sz=4):
 d=ImageDraw.Draw(im)
 for _ in range(n):
  x=rng.randrange(0,S//sz)*sz; y=rng.randrange(0,S//sz)*sz
  wrap_rect(d,x,y,sz,sz,rng.choice(palette))
 return im
def cobble(seed,base,mortar,stones,rows=6,cols=5,jit=10):
 rng=random.Random(seed); im=img(mortar); d=ImageDraw.Draw(im)
 rh=S//rows; cw=S//cols
 for r in range(rows):
  off=(cw//2) if r%2 else 0
  for c in range(-1,cols+1):
   x=c*cw+off+rng.randint(-jit//2,jit//2); y=r*rh+rng.randint(-3,3)
   col=rng.choice(stones)
   wrap_ellipse(d,x+3,y+3,cw-6,rh-6,col)
   wrap_ellipse(d,x+8,y+6,cw//2,rh//3,tuple(min(255,v+22) for v in col)) # top-left light
   wrap_rect(d,x+10,y+rh-9,cw-24,4,tuple(max(0,v-28) for v in col))
 speckle(im,rng,[mortar]+stones,350)
 return im
def grass(seed=7):
 rng=random.Random(seed); im=img((62,110,52)); 
 speckle(im,rng,[(52,96,44),(72,124,56),(84,138,62),(46,84,40),(96,150,70)],2600)
 d=ImageDraw.Draw(im)
 for _ in range(700): # blades 4x8/12
  x=rng.randrange(0,64)*4; y=rng.randrange(0,64)*4; h=rng.choice([8,12])
  wrap_rect(d,x,y,4,h,rng.choice([(88,152,66),(104,166,76),(70,128,54)]))
 for _ in range(26): # tiny flowers sparse
  x=rng.randrange(0,64)*4; y=rng.randrange(0,64)*4
  wrap_rect(d,x,y,4,4,rng.choice([(232,220,170),(220,190,200)]))
 return im
def stone_path():
 rng=random.Random(11); im=img((74,96,58)); im.paste(grass(13),(0,0)); d=ImageDraw.Draw(im)
 # large slabs, offset rows, dirt gaps
 for r in range(4):
  for c in range(-1,3):
   x=c*96+(48 if r%2 else 0)+rng.randint(-6,6); y=r*64+rng.randint(-4,4)
   col=rng.choice([(150,146,132),(138,134,122),(160,154,140)])
   wrap_ellipse(d,x+4,y+4,88,56,(96,84,62))
   wrap_ellipse(d,x+8,y+6,80,48,col)
   wrap_ellipse(d,x+16,y+10,36,16,tuple(v+18 for v in col))
 speckle(im,rng,[(120,116,104),(100,92,70)],300)
 return im
def road():
 rng=random.Random(21); im=img((128,104,74))
 speckle(im,rng,[(116,92,64),(140,114,82),(104,82,58),(150,124,90)],2400)
 d=ImageDraw.Draw(im)
 for _ in range(90): # embedded stones
  x=rng.randrange(0,64)*4; y=rng.randrange(0,64)*4
  wrap_ellipse(d,x,y,rng.choice([12,16,20]),rng.choice([8,12]),rng.choice([(146,140,126),(132,126,112)]))
 for band in (52,188): # wheel ruts, wrap in x (horizontal road), periodic
  for x in range(0,S,4):
   y=band+int(6*math.sin(x/S*math.pi*4))
   wrap_rect(d,x,y,4,16,(104,82,56)); wrap_rect(d,x,y+16,4,4,(150,124,90))
 return im
def marble():
 rng=random.Random(31); im=img((226,222,210)); d=ImageDraw.Draw(im)
 # 2x2 large slabs, grout lines at edges/centre (seamless)
 for x in(0,128):
  for y in(0,128):
   wrap_rect(d,x+3,y+3,122,122,rng.choice([(232,228,216),(224,220,206),(236,232,222)]))
   wrap_rect(d,x+3,y+3,122,4,(246,244,236)); wrap_rect(d,x+3,y+121,122,4,(196,192,178))
 for _ in range(46): # veins: short diagonal pixel runs, wrapped
  x=rng.randrange(0,64)*4; y=rng.randrange(0,64)*4
  for i in range(rng.randint(4,12)):
   wrap_rect(d,x+i*4,y+i*2,4,4,rng.choice([(188,186,176),(204,200,188),(172,174,170)]))
 # faint gold inlay diamond at slab centres (sanctuary, restrained)
 for cx,cy in[(64,64),(192,64),(64,192),(192,192)]:
  for i in range(-3,4):
   wrap_rect(d,cx+i*4,cy-abs(i)*4-12,4,4,(196,164,96)); wrap_rect(d,cx+i*4,cy+abs(i)*4+8,4,4,(196,164,96))
 speckle(im,rng,[(238,234,224),(216,212,198)],250)
 return im
def edge():
 g=grass(17); c=cobble(5,(0,0,0),(88,84,76),[(150,146,134),(138,134,124),(162,156,142),(128,126,118)])
 im=Image.new("RGB",(S,S)); px_g=g.load(); px_c=c.load(); out=im.load()
 for x in range(S):
  boundary=128+int(22*math.sin(x/S*math.pi*4)+10*math.sin(x/S*math.pi*10+1.3))  # periodic in x
  for y in range(S):
   out[x,y]=px_g[x,y] if y<boundary else px_c[x,y]
 d=ImageDraw.Draw(im)
 for x in range(0,S,4): # dirt lip + grass tufts over cobble
  b=128+int(22*math.sin(x/S*math.pi*4)+10*math.sin(x/S*math.pi*10+1.3))
  d.rectangle([x,b-4,x+3,b+3],fill=(96,80,56))
  if (x//4)%3==0: d.rectangle([x,b+4,x+3,b+11],fill=(84,140,62))
 return im
def wall_stone():
 rng=random.Random(41); im=img((150,128,102)); d=ImageDraw.Draw(im) # mortar
 for r in range(8):
  for c in range(-1,5):
   x=c*64+(32 if r%2 else 0); y=r*32
   col=rng.choice([(176,156,124),(164,144,112),(188,166,134),(154,134,104)])
   wrap_rect(d,x+3,y+3,58,26,col); wrap_rect(d,x+3,y+3,58,4,tuple(v+20 for v in col)); wrap_rect(d,x+3,y+25,58,4,tuple(v-24 for v in col))
 speckle(im,rng,[(140,120,94),(196,176,144)],500); return im
def roof_tile():
 rng=random.Random(43); im=img((120,52,40)); d=ImageDraw.Draw(im)
 for r in range(8):
  for c in range(-1,9):
   x=c*32+(16 if r%2 else 0); y=r*32
   col=rng.choice([(168,74,52),(156,64,46),(180,84,58),(146,58,42)])
   wrap_rect(d,x+2,y,28,30,col); wrap_rect(d,x+2,y,6,30,tuple(v+26 for v in col)); wrap_rect(d,x+24,y,6,30,tuple(v-30 for v in col)); wrap_rect(d,x+2,y+26,28,4,tuple(v-36 for v in col))
 speckle(im,rng,[(190,96,66),(130,52,38)],350); return im
def timber():
 rng=random.Random(47); im=img((110,76,48)); d=ImageDraw.Draw(im)
 for c in range(4):
  x=c*64; wrap_rect(d,x+2,0,60,S,rng.choice([(122,84,52),(114,78,48),(130,90,56)])); wrap_rect(d,x+2,0,4,S,(140,100,64)); wrap_rect(d,x+58,0,4,S,(88,58,36))
 for _ in range(160):
  x=rng.randrange(0,64)*4; y=rng.randrange(0,64)*4; wrap_rect(d,x,y,4,rng.choice([12,20]),(96,64,40))
 return im
ground={
 "tex_ground_plaza_cobble_256.png":cobble(3,None,(86,82,74),[(152,148,136),(140,136,126),(164,158,144),(130,128,120),(146,138,122)]),
 "tex_ground_grass_256.png":grass(),
 "tex_ground_stone_path_256.png":stone_path(),
 "tex_ground_road_worn_256.png":road(),
 "tex_ground_sanctuary_marble_256.png":marble(),
 "tex_ground_grass_plaza_edge_256.png":edge(),
}
for n,im in ground.items(): im.save(f"{OUT}/ground/{n}")
for n,im in {"tex_cottage_stone_wall_256.png":wall_stone(),"tex_cottage_roof_tile_256.png":roof_tile(),"tex_cottage_timber_256.png":timber()}.items():
 im.save(f"{OUT}/textures/{n}")
# preview sheet: each 2x2 tiled (seam check) labelled
from PIL import ImageFont
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",22)
except: font=ImageFont.load_default()
sheet=Image.new("RGB",(3*340,2*380+40),(28,28,32)); d=ImageDraw.Draw(sheet)
d.text((16,8),"Eclipsia ground set — each shown 2x2 tiled (seam check), 256px, tile=4m @64px/m",fill=(240,240,240),font=font)
for i,(n,im) in enumerate(ground.items()):
 x=(i%3)*340+16; y=48+(i//3)*380
 tile=Image.new("RGB",(512,512))
 for a in(0,256):
  for b in(0,256): tile.paste(im,(a,b))
 sheet.paste(tile.resize((308,308),Image.NEAREST),(x,y))
 d.text((x,y+314),n.replace("tex_ground_","").replace("_256.png",""),fill=(255,255,255),font=font)
sheet.save(f"{OUT}/ground/ground_preview_sheet.png")
print("textures done",list(ground))
