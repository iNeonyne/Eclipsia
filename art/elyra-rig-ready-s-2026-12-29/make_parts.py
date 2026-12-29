import json, os
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont
from scipy import ndimage

ROOT=os.path.dirname(os.path.abspath(__file__))
SRC=os.path.join(ROOT,'source/media-generation-use-the-first-image-only-as-in-0-c4b16ab0-110e-4b7e-8d8a-daefa2267058.webp')
im=Image.open(SRC).convert('RGB')
a=np.asarray(im).astype(np.int16)
# green key
g=a[:,:,1]; r=a[:,:,0]; b=a[:,:,2]
green=(g>120)&(g>r+40)&(g>b+40)
alpha=np.where(green,0,255).astype(np.uint8)
# clean specks, fill holes
alpha=ndimage.binary_closing(alpha>0,structure=np.ones((3,3))).astype(np.uint8)*255
lab,n=ndimage.label(alpha>0)
sizes=ndimage.sum(alpha>0,lab,range(1,n+1))
keep=np.zeros_like(alpha)
for i,s in enumerate(sizes,1):
    if s>200: keep[lab==i]=255
alpha=keep
ys,xs=np.where(alpha>0)
x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
print('bbox',x0,x1,y0,y1)
rgba=np.dstack([np.asarray(im),alpha])
# despill green fringe
fringe=(alpha>0)&(g>r+20)&(g>b+20)
rgba[fringe,1]=np.minimum(rgba[fringe,1],(rgba[fringe,0]+rgba[fringe,2])//2)
crop=Image.fromarray(rgba).crop((x0,y0,x1+1,y1+1))
# master 512x768, figure height 720
scale=720/crop.height
w=int(round(crop.width*scale))
fig=crop.resize((w,720),Image.LANCZOS)
fig=ImageEnhance.Brightness(fig).enhance(1.07)
fig=ImageEnhance.Color(fig).enhance(1.05)
master=Image.new('RGBA',(512,768),(0,0,0,0))
ox=(512-w)//2; oy=24
master.alpha_composite(fig,(ox,oy))
master.save(os.path.join(ROOT,'elyra_s_master_512x768.png'))
M=np.asarray(master).astype(np.uint8)
solid=ndimage.binary_erosion(M[:,:,3]>40,iterations=1)
print('master fig',w,ox,oy,'solid',solid.sum())

def T(p): # source coords -> master
    return ((p[0]-x0)*scale+ox,(p[1]-y0)*scale+oy)
def poly_mask(pts):
    m=Image.new('L',(512,768),0)
    ImageDraw.Draw(m).polygon([T(p) for p in pts],fill=255)
    return np.asarray(m)>0

# polygons in source coords (1952x1088), viewer L/R
PARTS=[
 # name, polygon, pivot(source), draw_order
 ("halo",[(880,15),(1075,15),(1080,92),(875,92)],(976,95),90),
 ("head_hair_face",[(865,72),(1090,72),(1092,232),(862,232)],(976,225),80),
 ("scarf_tail",[(900,225),(855,255),(775,410),(800,425),(880,300),(930,260)],(905,245),55),
 ("scarf_wrap",[(862,228),(1092,228),(1098,288),(856,288)],(976,270),85),
 ("forearm_glove_L",[(845,405),(805,430),(750,545),(765,610),(805,600),(855,480)],(830,425),70),
 ("forearm_glove_R",[(1110,405),(1150,430),(1205,545),(1190,610),(1150,600),(1100,480)],(1125,425),70),
 ("upper_arm_L",[(895,255),(845,275),(820,430),(860,445),(895,340)],(880,270),60),
 ("upper_arm_R",[(1060,255),(1110,275),(1135,430),(1095,445),(1060,340)],(1075,270),60),
 ("torso_bodice",[(898,258),(1058,258),(1042,455),(914,455)],(976,445),65),
 ("center_panel",[(915,430),(1040,430),(1015,820),(976,855),(940,820)],(976,445),68),
 ("thigh_L",[(855,465),(945,465),(940,700),(850,700)],(900,480),62),
 ("thigh_R",[(1010,465),(1100,465),(1105,700),(1015,700)],(1055,480),62),
 ("shin_boot_L",[(845,680),(945,680),(935,945),(850,945)],(895,695),61),
 ("shin_boot_R",[(1010,680),(1110,680),(1105,945),(1020,945)],(1060,695),61),
 ("foot_L",[(835,925),(945,925),(945,1075),(810,1075)],(895,940),63),
 ("foot_R",[(1010,925),(1120,925),(1145,1075),(1010,1075)],(1060,940),63),
 ("pelvis_hips",[(868,442),(1088,442),(1098,540),(858,540)],(976,450),58),
 ("cloak_L",[(880,270),(850,430),(640,850),(680,980),(760,880),(820,980),(855,760),(890,520)],(880,290),20),
 ("cloak_R",[(1075,270),(1105,430),(1315,850),(1275,980),(1195,880),(1135,980),(1100,760),(1065,520)],(1075,290),20),
]
os.makedirs(os.path.join(ROOT,'parts'),exist_ok=True)
claimed=np.zeros((768,512),bool)
manifest={"direction":"S","canvas":[512,768],"ground_pivot_master":[256,744],"game_height_px":150,
 "source_inspiration":"workspace/user/files/1000536789_25_bmhf.png","anchor":"source/"+os.path.basename(SRC),
 "parts":[]}
saved={}
for name,pts,piv,order in PARTS:
    pm=poly_mask(pts)&solid
    # painted-under: dilate mask 7px, fill from own pixels
    dil=ndimage.binary_dilation(pm,iterations=4)
    own=pm&~claimed
    if own.sum()<50: own=pm
    # nearest own-pixel fill for dil area
    _,inds=ndimage.distance_transform_edt(~own,return_indices=True)
    filled=M[inds[0],inds[1]].copy()
    out=np.zeros((768,512,4),np.uint8)
    use=dil
    out[use]=filled[use]
    out[own]=M[own]  # real pixels where not claimed by front part
    out[:,:,3]=np.where(use,255,0)
    # trim
    ys2,xs2=np.where(use)
    bx0,bx1,by0,by1=xs2.min(),xs2.max(),ys2.min(),ys2.max()
    part=Image.fromarray(out).crop((bx0,by0,bx1+1,by1+1))
    fn=f"parts/{name}.png"; part.save(os.path.join(ROOT,fn))
    pv=T(piv)
    manifest["parts"].append({"name":name,"file":fn,"draw_order":order,
      "rect_master":[int(bx0),int(by0),int(bx1-bx0+1),int(by1-by0+1)],
      "pivot_master":[round(float(pv[0]),1),round(float(pv[1]),1)],
      "pivot_in_part":[round(float(pv[0]-bx0),1),round(float(pv[1]-by0),1)],
      "painted_under_px":int((use&~own).sum())})
    saved[name]=(out,order)
    claimed|=pm
    print(name,part.size,'under',int((use&~own).sum()))

# crystal VFX separate (drawn, not in idle)
cv=Image.new('RGBA',(128,192),(0,0,0,0)); d=ImageDraw.Draw(cv)
d.polygon([(64,4),(104,70),(64,188),(24,70)],fill=(150,70,255,255),outline=(230,200,255,255))
d.polygon([(64,4),(84,70),(64,150),(44,70)],fill=(190,130,255,255))
d.line([(64,4),(64,188)],fill=(240,220,255,255),width=3)
cv.save(os.path.join(ROOT,'parts/crystal_vfx_separate.png'))
manifest["vfx_separate"]=[{"name":"crystal_vfx","file":"parts/crystal_vfx_separate.png","note":"separate VFX only, never idle"}]

# reassemble by draw order
asm=Image.new('RGBA',(512,768),(0,0,0,0))
for name in sorted(saved,key=lambda n:saved[n][1]):
    asm.alpha_composite(Image.fromarray(saved[name][0]))
asm.save(os.path.join(ROOT,'elyra_s_reassembled.png'))

# numbered contact: parts on checker + assembled + game size
try: font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17)
except: font=ImageFont.load_default()
names=[p[0] for p in PARTS]
cols=5; cellw,cellh=220,300
rows=(len(names)+cols-1)//cols
contact=Image.new('RGB',(cols*cellw,rows*cellh+40),(38,38,48))
cd=ImageDraw.Draw(contact)
for i,name in enumerate(names):
    cx,cy=(i%cols)*cellw,(i//cols)*cellh
    # checker
    for yy in range(cy,cy+cellh-30,20):
        for xx in range(cx,cx+cellw,20):
            if ((xx//20)+(yy//20))%2: cd.rectangle([xx,yy,xx+19,yy+19],fill=(55,55,68))
    p=Image.open(os.path.join(ROOT,'parts',name+'.png'))
    p.thumbnail((cellw-16,cellh-46))
    contact.paste(p,(cx+(cellw-p.width)//2,cy+4),p)
    cd.rectangle([cx,cy+cellh-30,cx+cellw,cy+cellh],fill=(20,20,28))
    cd.text((cx+8,cy+cellh-26),f"{i+1} {name}",fill=(255,255,255),font=font)
contact.save(os.path.join(ROOT,'contact_numbered_parts.png'))

# game size 150 in 1280x720 scene-ish + 140/170
scene=Image.new('RGB',(1280,720),(92,140,84))
sd=ImageDraw.Draw(scene)
sd.rectangle([0,500,1280,720],fill=(150,124,84))
for i,h in enumerate([140,150,170]):
    s=asm.resize((int(512*h/768),h),Image.LANCZOS)
    x=250+i*330
    sd.ellipse([x-10,560,x+s.width+10,585],fill=(60,50,40))
    scene.paste(s,(x,575-h),s)
    sd.text((x,600),f"{i+1}  {h}px",fill=(255,255,255),font=font)
scene.save(os.path.join(ROOT,'game_size_140_150_170.png'))
with open(os.path.join(ROOT,'manifest.json'),'w') as f: json.dump(manifest,f,indent=2)
print('done')
