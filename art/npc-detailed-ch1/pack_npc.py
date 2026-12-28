from PIL import Image, ImageDraw, ImageFont
import os, json
BASE=os.path.expanduser('~/workspace/your_files/npc-detailed-ch1')
SHEETS={'s':'media-generation-create-a-clean-3-columns-x-2-r-0-cab6e7fb-9026-49b9-bac1-58187c34bb5e.webp',
'e':'media-generation-redraw-the-exact-same-six-npcs-0-66cec4b6-4c1d-4ef6-b30a-87494852c7fa.webp',
'n':'media-generation-redraw-the-exact-same-six-npcs-0-e25f3ac8-0acf-4ed0-bdb9-17f482df07f7.webp',
'portrait':'media-generation-create-a-3-columns-x-2-rows-di-0-3ecfa10d-b808-4f85-a5ad-64a8b00800ea.webp'}
NPCS=[('shrine_keeper',338),('guard_captain',352),('innkeeper',330),('scout_cartographer',322),('smith',326),('messenger_boy',258)]
def key_white(im):
    import numpy as np
    a=np.array(im.convert('RGBA')).astype(np.int32)
    m=a[:,:,:3].min(axis=2)
    alpha=np.clip((250-m)*255//22,0,255).astype(np.uint8)
    a[:,:,3]=alpha
    return Image.fromarray(a.astype(np.uint8),'RGBA')
def cells(sheet):
    im=Image.open(os.path.join(BASE,'src',sheet)); W,H=im.size; out=[]
    for row in range(2):
        for col in range(3):
            c=key_white(im.crop((col*W//3,row*H//2,(col+1)*W//3,(row+1)*H//2)))
            import numpy as np
            from scipy import ndimage
            arr=np.array(c); lab,n=ndimage.label(arr[:,:,3]>40)
            if n>1:
                sizes=ndimage.sum(np.ones_like(lab),lab,range(1,n+1))
                arr[lab!=1+int(np.argmax(sizes)),3]=0; c=Image.fromarray(arr,'RGBA')
            bb=c.getbbox(); out.append(c.crop(bb) if bb else c)
    return out
def fit(cell,target_h,W=256,H=384,bottom=378):
    scale=min(target_h/cell.height,(W-8)/cell.width)
    nw,nh=max(1,int(cell.width*scale)),max(1,int(cell.height*scale))
    r=cell.resize((nw,nh),Image.LANCZOS)
    canvas=Image.new('RGBA',(W,H),(0,0,0,0)); canvas.alpha_composite(r,((W-nw)//2,bottom-nh)); return canvas
def shear(im,k):
    return im.transform(im.size,Image.AFFINE,(1,k,-k*im.height/2,0,1,0),resample=Image.BICUBIC)
data={d:cells(f) for d,f in SHEETS.items()}
manifest={'status':'candidate - QC/Neonyne verdict pending','frame':'256x384','npcs':{}}
for i,(name,th) in enumerate(NPCS):
    dirs={}
    dirs['s']=fit(data['s'][i],th); dirs['e']=fit(data['e'][i],th); dirs['n']=fit(data['n'][i],th)
    dirs['se']=shear(dirs['s'],-0.06); dirs['ne']=shear(dirs['n'],-0.06)
    dirs['w']=dirs['e'].transpose(Image.FLIP_LEFT_RIGHT)
    dirs['sw']=dirs['se'].transpose(Image.FLIP_LEFT_RIGHT)
    dirs['nw']=dirs['ne'].transpose(Image.FLIP_LEFT_RIGHT)
    files=[]
    for d,im in dirs.items():
        p=f'sprites/npc_{name}_{d}.png'; im.save(os.path.join(BASE,p)); files.append(p)
    # idle/talk (S): bob frames
    for kind,dy,ang in [('idle_0',0,0),('idle_1',-3,0),('talk_0',0,0.7),('talk_1',-2,-0.7)]:
        im=dirs['s'].rotate(ang,resample=Image.BICUBIC,center=(128,378))
        c=Image.new('RGBA',(256,384),(0,0,0,0)); c.alpha_composite(im,(0,dy))
        p=f'sprites/npc_{name}_{kind}.png'; c.save(os.path.join(BASE,p)); files.append(p)
    # atlas 8dir
    atlas=Image.new('RGBA',(256*4,384*2),(0,0,0,0))
    for j,d in enumerate(['s','se','e','ne','n','nw','w','sw']):
        atlas.alpha_composite(dirs[d],((j%4)*256,(j//4)*384))
    p=f'sprites/npc_{name}_8dir_atlas_256x384.png'; atlas.save(os.path.join(BASE,p)); files.append(p)
    # portrait 384
    cell=data['portrait'][i]; scale=min(368/cell.width,368/cell.height)
    r=cell.resize((int(cell.width*scale),int(cell.height*scale)),Image.LANCZOS)
    port=Image.new('RGBA',(384,384),(0,0,0,0)); port.alpha_composite(r,((384-r.width)//2,384-r.height))
    p=f'portraits/npc_{name}_portrait_384.png'; port.save(os.path.join(BASE,p)); files.append(p)
    talk=Image.new('RGBA',(384,384),(0,0,0,0)); talk.alpha_composite(port.rotate(0.8,resample=Image.BICUBIC,center=(192,384)),(0,-3))
    p=f'portraits/npc_{name}_portrait_talk_384.png'; talk.save(os.path.join(BASE,p)); files.append(p)
    manifest['npcs'][name]={'target_height_px':th,'files':files}
json.dump(manifest,open(os.path.join(BASE,'manifest.json'),'w'),indent=1)
# contact sheet: Elyra + 6 S sprites light/dark + portraits row
elyra=Image.open(os.path.expanduser('~/workspace/your_files/elyra-2d-mc-v3/char_elyra_mc_2d_v3_256x384.png')).convert('RGBA')
sheet=Image.new('RGB',(1792,1400),(238,238,242)); d=ImageDraw.Draw(sheet)
d.rectangle([0,0,1792,576],fill=(18,16,28))
try: font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26); small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
except: font=small=ImageFont.load_default()
labels=['ELYRA (ref)','Shrine Keeper','Guard Captain','Innkeeper','Scout','Smith','Messenger']
imgs=[elyra]+[Image.open(os.path.join(BASE,f'sprites/npc_{n}_s.png')) for n,_ in NPCS]
for row,bg in enumerate([(18,16,28),(238,238,242)]):
    for j,im in enumerate(imgs):
        x=j*256; sheet.paste(im,(x,row*576+40),im)
        d.text((x+128,row*576+428),labels[j],fill=(255,255,255) if row==0 else (20,20,30),font=small,anchor='mm')
# direction strip for guard + portraits
for j,dn in enumerate(['s','se','e','ne','n']):
    im=Image.open(os.path.join(BASE,f'sprites/npc_guard_captain_{dn}.png')).resize((128,192),Image.LANCZOS)
    sheet.paste(im,(40+j*140,1080),im); d.text((104+j*140,1290),dn.upper(),fill=(20,20,30),font=small,anchor='mm')
for j,(n,_) in enumerate(NPCS):
    im=Image.open(os.path.join(BASE,f'portraits/npc_{n}_portrait_384.png')).resize((150,150),Image.LANCZOS)
    sheet.paste(im,(790+j*165,1080),im)
d.text((896,24),'Eclipsia Ch1 detailed NPCs - candidate, Neonyne verdict pending',fill=(255,255,255),font=font,anchor='mm')
d.text((380,1055),'Guard Captain directions S/SE/E/NE/N',fill=(20,20,30),font=small,anchor='mm')
d.text((1280,1055),'Dialogue portraits',fill=(20,20,30),font=small,anchor='mm')
sheet.save(os.path.join(BASE,'npc_detailed_ch1_preview.png'))
print('done', sum(len(v['files']) for v in manifest['npcs'].values()),'files')
