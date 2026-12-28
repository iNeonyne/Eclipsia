from PIL import Image, ImageDraw
import random, math, os
random.seed(7)
OUT=os.path.join(os.path.dirname(__file__),'textures'); S=512
def base(c): return Image.new('RGB',(S,S),c)
def noise(im,amt=6,n=9000):
 d=ImageDraw.Draw(im)
 for _ in range(n):
  x,y=random.randrange(S),random.randrange(S); v=random.randint(-amt,amt)
  p=im.getpixel((x,y)); d.point((x,y),tuple(max(0,min(255,p[i]+v)) for i in range(3)))
 return im
def weave(im,c1,c2,step=4):
 d=ImageDraw.Draw(im)
 for y in range(0,S,step): d.line([(0,y),(S,y)],fill=c1)
 for x in range(0,S,step): d.line([(x,0),(x,S)],fill=c2)
 return im
def save(im,n): im.save(os.path.join(OUT,n)); print(n)
# cloak void black-violet, faint stars + diamond chain
im=weave(base((18,16,24)),(24,20,36),(14,12,20)); d=ImageDraw.Draw(im)
for _ in range(110):
 x,y=random.randrange(S),random.randrange(S); r=random.choice([1,1,2]); d.ellipse([x-r,y-r,x+r,y+r],fill=(74,68,104))
for gx in range(32,S,128):
 for gy in range(32,S,128): d.polygon([(gx,gy-14),(gx+10,gy),(gx,gy+14),(gx-10,gy)],outline=(52,44,34))
save(noise(im,4),'tex_cloak.png')
# purple lining
im=weave(base((42,22,78)),(56,32,102),(34,16,62)); save(noise(im,5),'tex_lining.png')
# scarf deep violet + gold specks
im=weave(base((58,30,104)),(76,42,130),(46,22,84)); d=ImageDraw.Draw(im)
for _ in range(140):
 x,y=random.randrange(S),random.randrange(S); d.point((x,y),(201,164,77)); d.point((x+1,y),(160,128,55))
save(noise(im,5),'tex_scarf.png')
# dark armor panels, seams, rivets, faint gold filigree
im=noise(base((26,22,38)),5); d=ImageDraw.Draw(im)
for i in range(0,S+1,128):
 d.line([(i,0),(i,S)],fill=(12,10,18),width=3); d.line([(0,i),(S,i)],fill=(12,10,18),width=3)
 d.line([(i+3,0),(i+3,S)],fill=(58,50,80),width=1)
for gx in range(64,S,128):
 for gy in range(64,S,128):
  d.polygon([(gx,gy-26),(gx+18,gy),(gx,gy+26),(gx-18,gy)],outline=(104,84,46),width=1)
  d.ellipse([gx-3,gy-3,gx+3,gy+3],fill=(201,164,77))
save(im,'tex_armor.png')
# bone ceramic
im=noise(base((238,236,228)),4); d=ImageDraw.Draw(im)
for i in range(0,S+1,170):
 d.line([(i,0),(i,S)],fill=(196,192,178),width=2); d.line([(0,i),(S,i)],fill=(196,192,178),width=2)
for gx in range(85,S,170):
 for gy in range(85,S,170): d.polygon([(gx,gy-20),(gx+14,gy),(gx,gy+20),(gx-14,gy)],outline=(185,152,84),width=2)
save(im,'tex_ceramic.png')
# hair silver strands vertical
im=base((232,233,238)); d=ImageDraw.Draw(im)
for x in range(S):
 v=int(8*math.sin(x*0.55)+random.randint(-4,4)); d.line([(x,0),(x,S)],fill=(232+v,233+v,238+v))
for _ in range(90):
 x=random.randrange(S); d.line([(x,0),(x+random.randint(-14,14),S)],fill=(214,216,224),width=2)
save(im,'tex_hair.png')
# skin subtle
save(noise(base((243,216,200)),4,14000),'tex_skin.png')
# brushed gold
im=base((201,164,77)); d=ImageDraw.Draw(im)
for y in range(S):
 v=int(16*math.sin(y*0.8)+random.randint(-10,10)); d.line([(0,y),(S,y)],fill=(201+v,164+v,77+v//2))
save(im,'tex_gold.png')
# WHITE crystal facets (canon: shards white, not purple)
im=base((246,248,252)); d=ImageDraw.Draw(im)
cols=[(255,255,255),(232,238,248),(214,224,240),(240,244,250),(222,230,244)]
for _ in range(90):
 cx,cy=random.randrange(S),random.randrange(S); r=random.randint(28,95)
 pts=[(cx+r*math.cos(a),cy+r*math.sin(a)) for a in [random.uniform(0,6.28) for _ in range(3)]]
 d.polygon(pts,fill=random.choice(cols),outline=(198,208,226))
save(im,'tex_crystal_white.png')
# purple gem facets (small gems only)
im=base((96,44,180)); d=ImageDraw.Draw(im)
cols=[(124,64,220),(80,32,160),(150,92,240),(64,24,130)]
for _ in range(70):
 cx,cy=random.randrange(S),random.randrange(S); r=random.randint(24,80)
 pts=[(cx+r*math.cos(a),cy+r*math.sin(a)) for a in [random.uniform(0,6.28) for _ in range(3)]]
 d.polygon(pts,fill=random.choice(cols),outline=(180,140,255))
save(im,'tex_gem.png')
