from PIL import Image, ImageDraw, ImageFont, ImageOps
import pathlib, json, zipfile, math, statistics
home=pathlib.Path.home()
out=home/"workspace/Eclipsia/art/elyra-pack34-parts-s-2026-12-29"
(out/"parts").mkdir(parents=True,exist_ok=True)
src=pathlib.Path("/tmp/pack34/parts")
def load(n): return Image.open(src/n).convert("RGBA")
def alpha_clean(im):
    a=im.getchannel('A').point(lambda v: 0 if v<35 else 255 if v>185 else int((v-35)*255/150))
    im.putalpha(a); return im
def largest(im):
    from collections import deque
    a=im.getchannel('A'); w,h=im.size; pix=a.load(); seen=set(); best=[]
    for y in range(h):
        for x in range(w):
            if pix[x,y]>10 and (x,y) not in seen:
                q=deque([(x,y)]); seen.add((x,y)); comp=[]
                while q:
                    cx,cy=q.popleft(); comp.append((cx,cy))
                    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                        nx,ny=cx+dx,cy+dy
                        if 0<=nx<w and 0<=ny<h and (nx,ny) not in seen and pix[nx,ny]>10:
                            seen.add((nx,ny)); q.append((nx,ny))
                if len(comp)>len(best): best=comp
    mask=Image.new('L',(w,h),0); mp=mask.load()
    for x,y in best: mp[x,y]=255
    out=im.copy(); out.putalpha(Image.composite(a,Image.new('L',(w,h),0),mask)); return out
def trim(im):
    bbox=im.getchannel('A').getbbox()
    return im.crop(bbox) if bbox else im
def scale(im,s):
    return im.resize((max(1,round(im.width*s)),max(1,round(im.height*s))),Image.LANCZOS)
def median_color(im):
    px=[p[:3] for p in im.getdata() if p[3]>180]
    if not px: return (40,30,60)
    return tuple(int(statistics.median([p[i] for p in px])) for i in range(3))
def add_disc(im,pivot,r,color=None):
    # pad
    pad=r+4
    canvas=Image.new("RGBA",(im.width+pad*2,im.height+pad*2),(0,0,0,0))
    d=ImageDraw.Draw(canvas); cx,cy=pivot[0]+pad,pivot[1]+pad
    col=color or median_color(im)
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=col+(255,))
    canvas.alpha_composite(im,(pad,pad))
    return trim(canvas), (cx,cy)  # pivot approx before trim adjust later via bbox
# Better: keep padded canvas, record pivot padded, then crop to bbox adjusting
def with_disc(im,pivot,r,color=None):
    pad=r+6
    canvas=Image.new("RGBA",(im.width+pad*2,im.height+pad*2),(0,0,0,0))
    d=ImageDraw.Draw(canvas); cx,cy=pivot[0]+pad,pivot[1]+pad
    col=color or median_color(im)
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=col+(255,))
    canvas.alpha_composite(im,(pad,pad))
    bbox=canvas.getchannel('A').getbbox()
    cropped=canvas.crop(bbox)
    return cropped,(cx-bbox[0],cy-bbox[1])

# source pieces
cape=largest(alpha_clean(trim(load("part_039.png"))))
capeL=cape.crop((0,0,cape.width//2+18,cape.height)); capeR=cape.crop((cape.width//2-18,0,cape.width,cape.height))
armLsrc=alpha_clean(trim(load("part_089.png"))); armRsrc=alpha_clean(trim(load("part_090.png")))
def split_arm(im):
    h=im.height; upper=im.crop((0,0,im.width,int(h*0.58))); glove=im.crop((0,int(h*0.42),im.width,h))
    return trim(upper),trim(glove)
upL,glL=split_arm(armLsrc); upR,glR=split_arm(armRsrc)

# definition: name, image, scale, pivot_master, pivot_frac_in_image, bone, order, disc_r, disc_color
defs=[
 ("cape_left","part_039.png left half",capeL,1.45,(205,330),(0.85,0.06),"cape_l",0,34,None),
 ("cape_right","part_039.png right half",capeR,1.45,(307,330),(0.15,0.06),"cape_r",1,34,None),
 ("leg_left","part_130.png",alpha_clean(trim(load("part_130.png"))),1.22,(218,545),(0.5,0.05),"leg_l",2,26,None),
 ("leg_right","part_131.png",alpha_clean(trim(load("part_131.png"))),1.22,(294,545),(0.5,0.05),"leg_r",3,26,None),
 ("torso","part_070.png",alpha_clean(trim(load("part_070.png"))),1.42,(256,355),(0.5,0.08),"spine",4,30,None),
 ("pelvis_centre","part_133.png",largest(alpha_clean(trim(load("part_133.png")))),1.35,(256,505),(0.5,0.08),"hips",5,30,None),
 ("upper_arm_left","part_089.png top",upL,1.25,(178,370),(0.5,0.08),"arm_l",6,20,None),
 ("upper_arm_right","part_090.png top",upR,1.25,(334,370),(0.5,0.08),"arm_r",7,20,None),
 ("glove_left","part_089.png bottom",glL,1.25,(172,465),(0.5,0.10),"forearm_l",8,18,None),
 ("glove_right","part_090.png bottom",glR,1.25,(340,465),(0.5,0.10),"forearm_r",9,18,None),
 ("scarf","part_059.png",alpha_clean(trim(load("part_059.png"))),1.32,(256,300),(0.5,0.25),"neck",10,26,(90,30,160)),
 ("head","part_006.png",alpha_clean(trim(load("part_006.png"))),1.28,(256,285),(0.5,0.88),"head",11,16,(240,210,200)),
 ("halo","part_003.png",alpha_clean(trim(load("part_003.png"))),1.35,(256,105),(0.5,0.55),"halo",12,3,(180,140,80)),
]
parts=[]; images={}
for i,(name,source,im,s,pm,pf,bone,order,dr,dc) in enumerate(defs,1):
    im=scale(im,s)
    pivot=(im.width*pf[0],im.height*pf[1])
    im,pivot_in=with_disc(im,pivot,dr,dc)
    # final alpha clean again disc already opaque
    fname=f"{i:02d}_{name}.png"; im.save(out/"parts"/fname); images[name]=im
    rect=[round(pm[0]-pivot_in[0]),round(pm[1]-pivot_in[1]),round(pm[0]-pivot_in[0])+im.width,round(pm[1]-pivot_in[1])+im.height]
    parts.append({"index":i,"name":name,"file":f"parts/{fname}","source_pack34":source,"bone":bone,"draw_order":order,"rect_master":rect,"pivot_master":list(pm),"pivot_in_part":[round(pivot_in[0],1),round(pivot_in[1],1)],"size":[im.width,im.height],"scale_from_source":s,"painted_under":"rounded joint disc nearest/median colour (approx, not hand-painted)"})
manifest={"character":"Elyra S direction candidate","source":"Elyra_360_Modular_Art_Pack_34_io2x.zip parts only (user-sent); reference image NOT used","master":[512,768],"ground_pivot":[256,744],"parts":parts,"notes":["13 parts","cape is pack34 bell/panel cape split L/R, not chained ribbon","arms are dark sleeve/glove pieces from pack34; bare upper arms not separate in pack","torso part_070 has extra chest gem vs one-waist-gem lock","alpha threshold-cleaned; painted-under discs are approximation","candidate only, not final/rig-ready, Gate 1A 0/18"]}
(out/"manifest.json").write_text(json.dumps(manifest,indent=2))

def assemble(rot=None,bg=(38,52,44,255)):
    rot=rot or {}
    canvas=Image.new("RGBA",(512,768),bg)
    # ground ellipse
    d=ImageDraw.Draw(canvas); d.ellipse([150,720,362,758],fill=(20,30,22,255))
    for p in sorted(parts,key=lambda x:x['draw_order']):
        im=images[p['name']]; pm=p['pivot_master']; piv=p['pivot_in_part']
        ang=rot.get(p['name'],0)
        if ang:
            # rotate around pivot: pad to square centered pivot
            R=int(math.hypot(im.width,im.height))+10
            sq=Image.new("RGBA",(R*2,R*2),(0,0,0,0)); sq.alpha_composite(im,(R-round(piv[0]),R-round(piv[1])))
            sq=sq.rotate(ang,resample=Image.BICUBIC,center=(R,R))
            canvas.alpha_composite(sq,(pm[0]-R,pm[1]-R))
        else:
            canvas.alpha_composite(im,(round(pm[0]-piv[0]),round(pm[1]-piv[1])))
    return canvas

try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",28); small=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",20)
except: font=ImageFont.load_default(); small=font

reassembled=assemble(); reassembled.save(out/"elyra_s_reassembled.png")
# contact numbered
cols=5; cellw,cellh=300,340; rowsn=3
contact=Image.new("RGB",(cols*cellw,rowsn*cellh),(24,24,32)); d=ImageDraw.Draw(contact)
for i,p in enumerate(parts):
    im=images[p['name']].copy(); im.thumbnail((cellw-20,cellh-60))
    x=(i%cols)*cellw; y=(i//cols)*cellh
    contact.paste(im,(x+(cellw-im.width)//2,y+45),im)
    d.ellipse([x+10,y+8,x+46,y+44],fill=(200,40,40)); d.text((x+18,y+12),str(p['index']),fill=(255,255,255),font=small)
    d.text((x+54,y+12),p['name'],fill=(255,255,160),font=small)
    d.text((x+54,y+34),p['source_pack34'],fill=(180,180,200),font=small)
contact.save(out/"contact_numbered_parts.png")
# rotation extremes
poses=[("1 arms out / legs stride",{"upper_arm_left":-38,"glove_left":-38,"upper_arm_right":38,"glove_right":38,"leg_left":-16,"leg_right":16,"cape_left":-10,"cape_right":10}),
("2 neutral",{}),
("3 arms in / legs cross",{"upper_arm_left":22,"glove_left":30,"upper_arm_right":-22,"glove_right":-30,"leg_left":12,"leg_right":-12,"cape_left":6,"cape_right":-6})]
rot_im=Image.new("RGB",(512*3,820),(24,24,32)); d=ImageDraw.Draw(rot_im)
for i,(label,r) in enumerate(poses):
    a=assemble(r); rot_im.paste(a,(i*512,50)); d.text((i*512+20,12),label,fill=(255,255,160),font=font)
rot_im.save(out/"rotation_extremes_numbered.png")
# game size
gs=Image.new("RGB",(1280,720),(92,140,84)); d=ImageDraw.Draw(gs)
# simple field stripes
for y in range(0,720,90): d.rectangle([0,y,1280,y+45],fill=(104,152,92))
for i,h in enumerate([140,150,170]):
    # crop reassembled to content approx then scale height h
    crop=assemble(bg=(0,0,0,0)).crop((70,35,442,760)); w=round(crop.width*h/crop.height); spr=crop.resize((w,h),Image.LANCZOS)
    x=260+i*360-w//2; y=560-h
    gs.paste(spr,(x,y),spr); d.text((x+w//2-30,580),f"{h}px",fill=(255,255,255),font=font)
gs.save(out/"game_size_140_150_170.png")
print("done",out)
for p in parts: print(p['index'],p['name'],p['source_pack34'],p['size'],p['rect_master'])
