import sys; sys.path.insert(0,'/tmp/batchc')
# patch functions by re-running textures with edits via sed-like replacements is messy; just regenerate 4
exec(open('/tmp/batchc/textures.py').read().split('ground={')[0])
def cobble2(seed):
 rng=random.Random(seed); im=img((84,80,72)); d=ImageDraw.Draw(im)
 y=0
 while y<S:
  rh=rng.choice([36,42,48]); x=-rng.randint(0,30)
  while x<S:
   w=rng.choice([44,52,60,68]); col=rng.choice([(152,148,136),(140,136,126),(164,158,144),(132,130,122),(148,140,124)])
   wrap_ellipse(d,x+2,y+2,w-4,rh-4,col)
   wrap_rect(d,x+8,y+5,w//3,4,tuple(min(255,v+20) for v in col))
   wrap_rect(d,x+8,y+rh-8,w-20,4,tuple(max(0,v-26) for v in col))
   x+=w
  y+=rh
 speckle(im,rng,[(96,92,84),(170,164,150)],400); return im
def path2():
 rng=random.Random(11); im=grass(13); d=ImageDraw.Draw(im)
 for r in range(3):
  for c in range(-1,3):
   x=c*104+(52 if r%2 else 0)+rng.randint(-8,8); y=r*86+rng.randint(-6,6)
   col=rng.choice([(150,146,132),(140,136,124),(160,154,140)])
   wrap_ellipse(d,x,y,96,72,(92,80,58)); wrap_ellipse(d,x+5,y+4,86,62,col)
   wrap_rect(d,x+16,y+12,36,6,tuple(v+18 for v in col)); wrap_rect(d,x+20,y+52,44,5,tuple(v-24 for v in col))
 speckle(im,rng,[(120,116,104)],250); return im
def road2():
 rng=random.Random(21); im=img((128,104,74))
 speckle(im,rng,[(116,92,64),(140,114,82),(104,82,58),(150,124,90)],2400)
 d=ImageDraw.Draw(im)
 for _ in range(70):
  x=rng.randrange(0,64)*4; y=rng.randrange(0,64)*4
  wrap_ellipse(d,x,y,rng.choice([12,16]),8,rng.choice([(146,140,126),(132,126,112)]))
 for band in (56,184):
  for x in range(0,S,4):
   if rng.random()<0.25: continue
   y=band+int(4*math.sin(x/S*math.pi*2))
   wrap_rect(d,x,y,4,12,(112,90,62))
 return im
def marble2():
 rng=random.Random(31); im=img((214,210,198)); d=ImageDraw.Draw(im)
 for x in(0,128):
  for y in(0,128):
   wrap_rect(d,x+3,y+3,122,122,rng.choice([(232,228,216),(226,222,208),(236,232,222)]))
   wrap_rect(d,x+3,y+3,122,4,(246,244,236)); wrap_rect(d,x+3,y+121,122,4,(198,194,180))
 for _ in range(14):
  x=rng.randrange(0,64)*4; y=rng.randrange(0,64)*4
  for i in range(rng.randint(3,7)):
   wrap_rect(d,x+i*4,y+i*2,4,4,(206,202,190))
 for cx,cy in[(64,64),(192,64),(64,192),(192,192)]:
  for i in range(-3,4):
   wrap_rect(d,cx+i*4,cy-abs(i)*4-12,4,4,(198,166,98)); wrap_rect(d,cx+i*4,cy+abs(i)*4+8,4,4,(198,166,98))
 speckle(im,rng,[(238,234,224),(220,216,202)],200); return im
def edge2():
 g=grass(17); c=cobble2(5); im=Image.new("RGB",(S,S)); pg,pc,out=g.load(),c.load(),im.load()
 for x in range(S):
  b=128+int(22*math.sin(x/S*math.pi*4)+10*math.sin(x/S*math.pi*10+1.3))
  for y in range(S): out[x,y]=pg[x,y] if y<b else pc[x,y]
 d=ImageDraw.Draw(im)
 for x in range(0,S,4):
  b=128+int(22*math.sin(x/S*math.pi*4)+10*math.sin(x/S*math.pi*10+1.3))
  d.rectangle([x,b-4,x+3,b+3],fill=(96,80,56))
  if (x//4)%3==0: d.rectangle([x,b+4,x+3,b+11],fill=(84,140,62))
 return im
ground={"tex_ground_plaza_cobble_256.png":cobble2(3),"tex_ground_grass_256.png":grass(),
"tex_ground_stone_path_256.png":path2(),"tex_ground_road_worn_256.png":road2(),
"tex_ground_sanctuary_marble_256.png":marble2(),"tex_ground_grass_plaza_edge_256.png":edge2()}
for n,im in ground.items(): im.save(f"{OUT}/ground/{n}")
from PIL import ImageFont
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",22)
sheet=Image.new("RGB",(3*340,2*380+40),(28,28,32)); d=ImageDraw.Draw(sheet)
d.text((16,8),"Eclipsia ground set - 2x2 tiled seam check, 256px, tile=4m @64px/m",fill=(240,240,240),font=font)
for i,(n,im) in enumerate(ground.items()):
 x=(i%3)*340+16; y=48+(i//3)*380; tile=Image.new("RGB",(512,512))
 for a in(0,256):
  for b in(0,256): tile.paste(im,(a,b))
 sheet.paste(tile.resize((308,308),Image.NEAREST),(x,y))
 d.text((x,y+314),n.replace("tex_ground_","").replace("_256.png",""),fill=(255,255,255),font=font)
sheet.save(f"{OUT}/ground/ground_preview_sheet.png"); print("ok")
