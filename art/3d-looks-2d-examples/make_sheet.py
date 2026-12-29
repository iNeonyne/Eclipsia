from PIL import Image, ImageDraw, ImageFont
import os
base=os.path.dirname(os.path.abspath(__file__))
items=[("1_toon.jpg","1 TOON 3D LOOKS 2D","Genshin-style cel shade, flat colour, outline"),
("2_detailed.jpg","2 DETAILED ANIME 3D","NieR-style material, muted, realistic-adjacent"),
("3_mix.jpg","3 MIX detailed + toon","Guilty Gear-style detailed shapes, cel shade")]
W,H=1800,760
sheet=Image.new("RGB",(W,H),(18,18,22)); d=ImageDraw.Draw(sheet)
try:
 f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",34)
 s=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",24)
except: f=s=ImageFont.load_default()
for i,(fn,title,sub) in enumerate(items):
 im=Image.open(os.path.join(base,fn)).convert("RGB")
 # center crop 580x520
 tw,th=580,520; scale=max(tw/im.width,th/im.height); im=im.resize((int(im.width*scale),int(im.height*scale)))
 x=(im.width-tw)//2; y=(im.height-th)//2; im=im.crop((x,y,x+tw,y+th))
 px=10+i*600; sheet.paste(im,(px,10))
 d.rectangle([px,540,px+580,750],fill=(35,35,45))
 d.text((px+18,560),title,font=f,fill=(255,255,255))
 # wrap sub
 words=sub.split(); line=""; yy=615
 for w in words:
  if d.textlength(line+" "+w,font=s)>540: d.text((px+18,yy),line,font=s,fill=(210,210,220)); yy+=32; line=w
  else: line=(line+" "+w).strip()
 d.text((px+18,yy),line,font=s,fill=(210,210,220))
sheet.save(os.path.join(base,"3d_looks_2d_numbered.png"))
print("ok")
