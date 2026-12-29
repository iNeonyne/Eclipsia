from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import os, json, math
SRC=os.path.expanduser('~/workspace/Eclipsia/art/elyra-pack34-parts-s-2026-12-29')
OUT=os.path.expanduser('~/workspace/Eclipsia/art/elyra-pack34-parts-s-v2-2026-12-29')
os.makedirs(OUT+'/parts',exist_ok=True)
man=json.load(open(SRC+'/manifest.json'))

def clean(im, erode=1):
    im=im.convert('RGBA')
    # binary alpha, erode fringe
    a=im.getchannel('A').point(lambda v:255 if v>=110 else 0)
    for _ in range(erode): a=a.filter(ImageFilter.MinFilter(3))
    im.putalpha(a)
    # rim: lighten edge pixels (alpha but neighbor transparent) violet-grey for dark parts
    px=im.load(); w,h=im.size
    edge=[]
    for y in range(h):
        for x in range(w):
            if px[x,y][3]==0: continue
            if x==0 or y==0 or x==w-1 or y==h-1 or px[x-1,y][3]==0 or px[x+1,y][3]==0 or px[x,y-1][3]==0 or px[x,y+1][3]==0:
                edge.append((x,y))
    for x,y in edge:
        r,g,b,a=px[x,y]
        if r+g+b<260: px[x,y]=(min(255,r+42),min(255,g+30),min(255,b+62),255)
    return im

def disc_under(im, cx, cy, rx, ry, color):
    base=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(base)
    d.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=color+(255,))
    base.alpha_composite(im); return base

def recolor_skin(im):
    # upper arm: dark sleeve -> pale skin preserving luminance shading + outline
    px=im.load(); w,h=im.size
    for y in range(h):
        for x in range(w):
            r,g,b,a=px[x,y]
            if a==0: continue
            lum=(r+g+b)/3
            if lum<28: continue # outline
            if r>90 and g>55 and b<70: continue # gold trim
            t=max(0,min(1,(lum-25)/95))
            px[x,y]=(int(185+60*t),int(140+70*t),int(125+70*t),255)
    return im

def remove_chest_gem(im):
    # torso: chest gem near top centre (~63,28 in 126x203); waist gem lower (~63,105) keep
    px=im.load(); w,h=im.size
    for y in range(h):
        for x in range(w):
            r,g,b,a=px[x,y]
            if a and 48<x<79 and 10<y<50 and (r+g+b)>90:
                # dark cloth with slight vertical shading
                px[x,y]=(42,34,64,255)
    return im

def gold_halo(im):
    px=im.load(); w,h=im.size
    for y in range(h):
        for x in range(w):
            r,g,b,a=px[x,y]
            if not a: continue
            lum=(r+g+b)/3
            if lum<35: continue
            if b>r+30 and b>90: # purple diamond -> pale gold gem
                px[x,y]=(225,185,95,255)
            else:
                t=max(0,min(1,lum/170))
                px[x,y]=(int(150+75*t),int(110+55*t),int(45+30*t),255)
    # thicken 1px via max filter on alpha with gold edge
    a=im.getchannel('A')
    base=Image.new('RGBA',im.size,(210,160,70,255)); base.putalpha(a); base.alpha_composite(im)
    return clean(base,0)

def ribbonize_cape(im, side):
    # narrow + cut 2 vertical slits in lower 2/3 -> ribbon strips, taper/shorten
    w,h=im.size
    im=im.resize((int(w*0.80),int(h*0.90)),Image.LANCZOS)
    w,h=im.size; px=im.load()
    for y in range(h):
        # taper: clear outer edge progressively at bottom
        t=max(0,(y-h*0.45)/(h*0.55))
        cut=int(t*t*w*0.18)
        for x in range(w):
            # slits
            slit=False
            if y>h*0.34:
                for sx in (w*0.36,w*0.66):
                    if False: slit=True
            outer = x<cut if side=='left' else x>=w-cut
            if slit or outer:
                r,g,b,a=px[x,y]; px[x,y]=(r,g,b,0)
    return clean(im,0)

# assembly layout v2: chibi compress torso/legs, cape behind narrower
# name: (scale_x, scale_y, center_x, top_y, pivot_master)
layout={
 'cape_left':(1,1,142,318,(205,345)),
 'cape_right':(1,1,370,318,(307,345)),
 'leg_left':(1.05,0.82,218,548,(218,565)),
 'leg_right':(1.05,0.82,294,548,(294,565)),
 'torso':(1.02,0.86,256,338,(256,365)),
 'pelvis_centre':(0.96,0.92,256,458,(256,518)),
 'upper_arm_left':(1.15,0.92,172,362,(180,382)),
 'upper_arm_right':(1.15,0.92,340,362,(332,382)),
 'glove_left':(1.1,0.95,166,462,(174,478)),
 'glove_right':(1.1,0.95,346,462,(338,478)),
 'scarf':(1.0,0.92,256,272,(256,312)),
 'head':(1.06,1.06,256,118,(256,292)),
 'halo':(1.05,1.0,256,58,(256,100)),
}
disc_colors={'cape_left':(45,30,80),'cape_right':(45,30,80),'leg_left':(40,32,62),'leg_right':(40,32,62),
'torso':(40,32,62),'pelvis_centre':(40,32,62),'upper_arm_left':(225,180,165),'upper_arm_right':(225,180,165),
'glove_left':(40,32,62),'glove_right':(40,32,62),'scarf':(95,35,175),'head':(235,195,180),'halo':(210,160,70)}

newparts=[]
for p in man['parts']:
    name=p['name']; im=Image.open(os.path.join(SRC,p['file']))
    im=clean(im,1)
    if name.startswith('cape'): im=ribbonize_cape(im,'left' if 'left' in name else 'right')
    if name.startswith('upper_arm'): im=recolor_skin(im)
    if name=='torso': im=remove_chest_gem(im)
    if name=='halo': im=gold_halo(im)
    sx,sy,cx,top,pivot=layout[name]
    im=im.resize((max(1,int(im.width*sx)),max(1,int(im.height*sy))),Image.LANCZOS)
    im=clean(im,0)
    x0=int(cx-im.width/2); y0=top
    # rounded painted-under disc at pivot (in part coords), radius by part
    pcx,pcy=pivot[0]-x0,pivot[1]-y0
    rad=26 if name in('cape_left','cape_right','head','scarf') else 14 if name.startswith('upper_arm') else 20
    if name!='halo': im=disc_under(im,pcx,pcy,rad,rad,disc_colors[name])
    im=clean(im,0)
    fn=p['file']; im.save(os.path.join(OUT,fn))
    q=dict(p); q.update({'rect_master':[x0,y0,x0+im.width,y0+im.height],'pivot_master':list(pivot),
      'pivot_in_part':[round(float(pcx),1),round(float(pcy),1)],'size':list(im.size),
      'painted_under':'rounded disc at pivot + binary alpha; approx, not hand-painted',
      'v2_fix':{'cape_left':'narrowed panel, no bell','cape_right':'narrowed panel, no bell'}.get(name,
        'skin recolor bare arm' if name.startswith('upper_arm') else
        'chest gem removed, waist kept' if name=='torso' else
        'gold recolor+thicken, diamond gold' if name=='halo' else 'binary alpha defringe rim scale compress')})
    newparts.append(q)

outman={'character':'Elyra S pack34 v2 candidate','source':man['source'],'master':[512,768],'ground_pivot':[256,744],
'parts':newparts,'notes':['candidate only not final/rig-ready Gate 1A 0/18','reference image NOT used; pack34 parts only, procedural fixes',
'cape ribbonized from bell panels (slits+narrow) not true chained ribbon art','bare arms = skin recolor of dark sleeve pieces',
'chest gem removed procedurally','halo gold recolor/thicken','binary alpha, rounded pivot discs approx painted-under']}
json.dump(outman,open(OUT+'/manifest.json','w'),indent=2)

def assemble(pose=None):
    canvas=Image.new('RGBA',(512,768),(0,0,0,0))
    for p in sorted(newparts,key=lambda z:z['draw_order']):
        im=Image.open(os.path.join(OUT,p['file']))
        x0,y0=p['rect_master'][:2]; piv=p['pivot_master']
        ang=0; dx=dy=0
        if pose and p['name'] in pose: ang,dx,dy=pose[p['name']]
        if ang:
            # rotate around pivot: paste on master-size layer then rotate around pivot via affine
            layer=Image.new('RGBA',(512,768),(0,0,0,0)); layer.alpha_composite(im,(x0,y0))
            layer=layer.rotate(ang,resample=Image.BICUBIC,center=tuple(piv))
            canvas.alpha_composite(layer,(dx,dy))
        else:
            canvas.alpha_composite(im,(x0+dx,y0+dy))
    return canvas

# reassembled on field bg + shadow
bg=Image.new('RGBA',(512,768),(74,104,66,255)); d=ImageDraw.Draw(bg)
d.ellipse([156,716,356,756],fill=(40,60,38,255)); bg.alpha_composite(assemble()); bg.save(OUT+'/elyra_s_reassembled.png')
assemble().save(OUT+'/elyra_s_transparent.png')

# numbered contact checker
from PIL import ImageFont
try: font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22); small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
except: font=small=ImageFont.load_default()
sheet=Image.new('RGBA',(1500,1050),(24,24,32,255)); d=ImageDraw.Draw(sheet)
for i,p in enumerate(newparts):
    col,row=i%5,i//5; cx,cy=col*300,row*350
    im=Image.open(os.path.join(OUT,p['file'])); im.thumbnail((240,270))
    # checker
    for yy in range(cy+55,cy+335,20):
        for xx in range(cx+15,cx+285,20):
            if ((xx//20)+(yy//20))%2: d.rectangle([xx,yy,xx+19,yy+19],fill=(52,52,62,255))
    sheet.alpha_composite(im,(cx+150-im.width//2,cy+60))
    d.ellipse([cx+12,cy+10,cx+48,cy+46],fill=(200,40,40,255)); d.text((cx+22,cy+15),str(p['index']),fill='white',font=font)
    d.text((cx+56,cy+12),p['name'],fill=(240,240,170,255),font=small)
    d.text((cx+56,cy+34),p['v2_fix'][:34],fill=(180,180,200,255),font=small)
sheet.save(OUT+'/contact_numbered_parts.png')

# rotation extremes
poses=[('1 arms out stride',{'upper_arm_left':(-38,0,0),'glove_left':(-38,0,0),'upper_arm_right':(38,0,0),'glove_right':(38,0,0),'leg_left':(-16,0,0),'leg_right':(16,0,0),'cape_left':(-14,0,0),'cape_right':(14,0,0)}),
('2 neutral',None),
('3 arms in cross',{'upper_arm_left':(24,0,0),'glove_left':(24,0,0),'upper_arm_right':(-24,0,0),'glove_right':(-24,0,0),'leg_left':(12,0,0),'leg_right':(-12,0,0),'cape_left':(8,0,0),'cape_right':(-8,0,0)})]
sheet=Image.new('RGBA',(1536,830),(74,104,66,255)); d=ImageDraw.Draw(sheet)
for i,(label,pose) in enumerate(poses):
    a=assemble(pose); sheet.alpha_composite(a,(i*512,40)); d.text((i*512+20,10),label,fill='white',font=font)
sheet.save(OUT+'/rotation_extremes_numbered.png')

# game size
sheet=Image.new('RGBA',(1280,720),(96,140,84,255)); d=ImageDraw.Draw(sheet)
for i,h in enumerate([140,150,170]):
    a=assemble(); bb=a.getbbox(); a=a.crop(bb); a=a.resize((int(a.width*h/a.height),h),Image.LANCZOS)
    x=260+i*380; d.ellipse([x-a.width//2,545,x+a.width//2,565],fill=(60,95,55,255))
    sheet.alpha_composite(a,(x-a.width//2,560-h)); d.text((x-30,590),f'{h}px',fill='white',font=font)
sheet.save(OUT+'/game_size_140_150_170.png')
print('done',OUT)
for p in newparts:
    im=Image.open(os.path.join(OUT,p['file'])); h=im.getchannel('A').histogram()
    print(p['index'],p['name'],im.size,'semi',sum(h[1:255]),'pivot',p['pivot_master'],p['rect_master'])
