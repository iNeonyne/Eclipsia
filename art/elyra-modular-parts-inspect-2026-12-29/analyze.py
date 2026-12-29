import pathlib, collections, re
from PIL import Image, ImageFile, ImageDraw, ImageFont
ImageFile.LOAD_TRUNCATED_IMAGES=True
p=pathlib.Path('workspace/Eclipsia/art/elyra-modular-parts-inspect-2026-12-29/extracted/Elyra_Modular_Art/Reference/elyra_modular_parts_atlas.png')
data=p.read_bytes()
# caBX strings
cabx=data[41:41+21881]
strs=re.findall(rb'[ -~]{6,}',cabx)
print('caBX strings sample:')
for s in strs[:40]:
    print(' ',s[:200].decode('latin1'))
im=Image.open(p).convert('RGBA'); im.load()
a=im.getchannel('A')
hist=a.histogram()
print('alpha nonzero buckets:',[(i,hist[i]) for i in range(256) if hist[i]>0][:20],'... max',max(i for i in range(256) if hist[i]>0))
print('alpha >=200',sum(hist[200:]),'100-199',sum(hist[100:200]),'1-99',sum(hist[1:100]))
# column alpha profile in recovered rows 0-136, find gaps
px=a.load()
col=[sum(1 for y in range(137) if px[x,y]>10) for x in range(im.size[0])]
# segments where col>0
segs=[]; s=None
for x,c in enumerate(col+[0]):
    if c>0 and s is None: s=x
    if c==0 and s is not None:
        if x-s>3: segs.append((s,x-1))
        s=None
print('column segments (alpha>10, rows0-136):',segs)
for (x0,x1) in segs:
    crop=a.crop((x0,0,x1+1,137))
    print(f' seg x{x0}-{x1} w{x1-x0+1} bbox',crop.getbbox())
# Contact sheet: numbered crops of segments, checker, plus game-size 150px tall reference scale note
# Use segment crops from original RGBA
crops=[]
for (x0,x1) in segs:
    if x1-x0<10: continue
    crops.append((x0,im.crop((x0,0,x1+1,150))))
cell_w,cell_h=220,230
cols=5
rows=(len(crops)+cols-1)//cols
sheet=Image.new('RGB',(cols*cell_w,rows*cell_h+70),(28,28,36))
d=ImageDraw.Draw(sheet)
try: font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28)
except: font=ImageFont.load_default()
try: font2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
except: font2=font
d.text((16,14),'RECOVERED TOP STRIP ONLY - zip truncated, rest missing',fill=(255,220,120),font=font2)
for i,(x0,crop) in enumerate(crops):
    cx=(i%cols)*cell_w; cy=70+(i//cols)*cell_h
    # checker
    for yy in range(cy,cy+cell_h,22):
        for xx in range(cx,cx+cell_w,22):
            if ((xx//22)+(yy//22))%2==0: d.rectangle([xx,yy,xx+21,yy+21],fill=(58,58,70))
    # scale crop to fit height 150 (game size reference: full character 150, head part smaller - shown enlarged for inspection, label actual)
    scale=min((cell_w-20)/crop.size[0],150/crop.size[1],1.6)
    nw,nh=int(crop.size[0]*scale),int(crop.size[1]*scale)
    r=crop.resize((nw,nh),Image.NEAREST)
    sheet.paste(r,(cx+(cell_w-nw)//2,cy+8),r)
    d.rectangle([cx+6,cy+6,cx+46,cy+46],fill=(180,30,40))
    d.text((cx+16,cy+10),str(i+1),fill=(255,255,255),font=font)
    d.text((cx+10,cy+cell_h-34),f'x={x0} {crop.size[0]}x{crop.size[1]}',fill=(255,255,255),font=font2)
out=pathlib.Path('workspace/Eclipsia/art/elyra-modular-parts-inspect-2026-12-29/contact/numbered_recovered_parts.png')
sheet.save(out)
print('saved',out,sheet.size,'crops',len(crops))
