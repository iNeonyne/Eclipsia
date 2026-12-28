from PIL import Image, ImageDraw, ImageFilter
import os, json
SRC="media-generation-rework-the-character-from-the-0-3e9ea058-4e0e-4daf-aedb-fbd4a795c198.webp"
D=os.path.dirname(os.path.abspath(__file__))
im=Image.open(os.path.join(D,SRC)).convert("RGB")
# key magenta: distance to pure magenta / high R+B low G
px=im.load(); w,h=im.size
out=Image.new("RGBA",(w,h),(0,0,0,0)); op=out.load()
for y in range(h):
 for x in range(w):
  r,g,b=px[x,y]
  if r>170 and b>140 and g<110 and r-g>90 and b-g>60:
   continue
  # despill magenta fringe
  if r>120 and b>100 and g<130:
   r=min(r,g+70); b=min(b,g+60)
  op[x,y]=(r,g,b,255)
bbox=out.getbbox(); out=out.crop(bbox)
# fit into 128x160 cell: sprite height 150 (halo top to cloak tail), feet baseline ~152
target_h=150
scale=target_h/out.height
nw=max(1,round(out.width*scale))
small=out.resize((nw,target_h),Image.LANCZOS)
# binary alpha
a=small.split()[3].point(lambda v:255 if v>110 else 0)
small.putalpha(a)
# quantize RGB to 36 colours, keep alpha
rgb=small.convert("RGB").quantize(colors=36,method=Image.MEDIANCUT).convert("RGB")
body=Image.merge("RGBA",(*rgb.split(),a))
# selout: 1px dark violet around silhouette where transparent neighbour
sel=Image.new("RGBA",body.size,(0,0,0,0))
mask=a.filter(ImageFilter.MaxFilter(3))
sel.paste((24,16,38,255),(0,0),mask)
sel.alpha_composite(body)
body=sel
cell=Image.new("RGBA",(128,160),(0,0,0,0))
x=(128-body.width)//2; y=160-4-body.height
cell.alpha_composite(body,(x,y))
# hand-fix: red eye clusters (quantize washed them out)
for ex in (57,66):
 for dx in range(3):
  for dy in range(2):
   if cell.getpixel((ex+dx,26+dy))[3]>0: cell.putpixel((ex+dx,26+dy),(203,30,46,255))
cell.save(os.path.join(D,"char_elyra_mc_2d_v2_body_128x160.png"))
# separate 12 white shard layer, same cell
sh=Image.new("RGBA",(128,160),(0,0,0,0)); dr=ImageDraw.Draw(sh)
pts=[(20,40,3),(30,22,2),(98,26,3),(108,48,2),(16,72,2),(110,80,3),(20,104,2),(106,110,2),(30,134,3),(96,138,2),(44,12,2),(84,10,2)]
for cx,cy,s in pts:
 dr.polygon([(cx,cy-s*2),(cx+s,cy),(cx,cy+s*2),(cx-s,cy)],fill=(245,248,255,255),outline=(150,160,200,255))
 dr.line([(cx,cy-s*2),(cx,cy+s*2)],fill=(190,200,230,255))
sh.save(os.path.join(D,"char_elyra_mc_2d_v2_shards_128x160.png"))
comp=cell.copy(); comp.alpha_composite(sh)
comp.save(os.path.join(D,"char_elyra_mc_2d_v2_composite_128x160.png"))
# preview: dark + light at 4x nearest, plus actual-size strip
prev=Image.new("RGB",(128*4*2+30,160*4+190),(18,16,28))
prev.paste((242,240,232),(128*4+30,0,128*4*2+30,160*4+190))
big=comp.resize((512,640),Image.NEAREST)
prev.paste(big,(0,0),big); prev.paste(big,(542,0),big)
prev.paste(comp,(20,650),comp)
d2=ImageDraw.Draw(prev); d2.text((170,700),"actual 128x160 cell",fill=(255,255,255))
prev.save(os.path.join(D,"char_elyra_mc_2d_v2_preview.png"))
cols=len(set(cell.convert("RGB").getdata()))
print(json.dumps({"cell":[128,160],"sprite_px":[body.width,body.height],"offset":[x,y],"shards":12,"approx_colours_incl_bg":cols}))
