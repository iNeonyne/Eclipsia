#!/usr/bin/env python3
"""Cleanup/proof only: chroma-key, mute/quantize, slice separated sprites, compose proofs.
Art source = image-gen sheets in raw/. No procedural art drawn (overlays = proof markers/grades)."""
import json, os
from collections import deque
import numpy as np
from PIL import Image, ImageEnhance, ImageDraw, ImageFilter

BASE=os.path.dirname(os.path.abspath(__file__)); RAW=os.path.join(BASE,'raw')
def find(pat):
    for f in sorted(os.listdir(RAW)):
        if pat in f and f.endswith('.webp'): return os.path.join(RAW,f)
    raise FileNotFoundError(pat)
ROOMS=find('asset-sheet'); TILES=find('game-tiles'); FURN=find('furniture'); FEAT=find('feature')

def mute(im, sat=0.68, bright=0.92, colors=96):
    a=im.convert('RGBA'); alpha=a.split()[3]
    rgb=a.convert('RGB')
    rgb=ImageEnhance.Color(rgb).enhance(sat); rgb=ImageEnhance.Brightness(rgb).enhance(bright)
    rgb=rgb.quantize(colors=colors, method=Image.MEDIANCUT).convert('RGB')
    rgb.putalpha(alpha); return rgb

def chroma(path):
    im=Image.open(path).convert('RGB'); arr=np.array(im).astype(int)
    r,g,b=arr[:,:,0],arr[:,:,1],arr[:,:,2]
    mask=(r>150)&(b>120)&(g<110)&(r-g>90)  # magenta bg
    alpha=np.where(mask,0,255).astype(np.uint8)
    # despill edge: kill remaining pink fringe
    fringe=(r>120)&(b>90)&(g<90)&(r-g>60)
    alpha[fringe]=0
    out=np.dstack([arr.astype(np.uint8),alpha])
    pink=(r-g>25)&(b-g>12)&(r>70)&(alpha>0)  # magenta-tinted contact shadow -> warm brown
    out[pink]=[40,28,20,70]
    return mute(Image.fromarray(out,'RGBA'))

def components(im, min_area=800):
    a=np.array(im)[:,:,3]>0
    h,w=a.shape; seen=np.zeros_like(a); boxes=[]
    # scan on 4px grid seeds, BFS full res via stack on mask rows is slow; use row-run union-find
    parent={}
    def findp(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    runs=[]  # (y,x0,x1,id)
    prev=[]
    nid=0
    for y in range(h):
        row=a[y]; cur=[]; x=0
        while x<w:
            if row[x]:
                x0=x
                while x<w and row[x]: x+=1
                cur.append([y,x0,x-1,nid]); parent[nid]=nid; nid+=1
            else: x+=1
        for c in cur:
            for p in prev:
                if c[1]<=p[2]+1 and p[1]<=c[2]+1:
                    ra,rb=findp(c[3]),findp(p[3])
                    if ra!=rb: parent[ra]=rb
        runs+=cur; prev=cur
    agg={}
    for y,x0,x1,i in runs:
        r=findp(i); d=agg.setdefault(r,[10**9,10**9,0,0,0])
        d[0]=min(d[0],x0); d[1]=min(d[1],y); d[2]=max(d[2],x1); d[3]=max(d[3],y); d[4]+=x1-x0+1
    boxes=[tuple(d) for d in agg.values() if d[4]>=min_area]
    # sort by row band then x
    boxes.sort(key=lambda d:(d[1]+d[3])/2)
    rows=[]
    for b in boxes:
        cy=(b[1]+b[3])/2
        if rows and abs(cy-rows[-1][0])<130: rows[-1][1].append(b)
        else: rows.append([cy,[b]])
    out=[]
    for _,row in rows: out+=sorted(row,key=lambda d:d[0])
    print('boxes',out)
    return out

def slice_sheet(path, names, subdir):
    im=chroma(path); boxes=components(im)
    # split vertically-merged pair (shelves+notice) at emptiest row
    split=[]
    for x0,y0,x1,y1,a in boxes:
        if y1-y0>520:
            alpha=np.array(im)[y0:y1+1,x0:x1+1,3]>0
            counts=alpha.sum(axis=1); lo,hi=int(len(counts)*.35),int(len(counts)*.65)
            cut=lo+int(np.argmin(counts[lo:hi]))
            split += [(x0,y0,x1,y0+cut,a//2),(x0,y0+cut,x1,y1,a//2)]
        else: split.append((x0,y0,x1,y1,a))
    boxes=split
    print(subdir, len(boxes), 'components,', len(names),'names')
    os.makedirs(os.path.join(BASE,subdir),exist_ok=True)
    sprites={}
    for i,box in enumerate(boxes[:len(names)]):
        x0,y0,x1,y1,_=box; pad=6
        sp=im.crop((max(0,x0-pad),max(0,y0-pad),min(im.width,x1+pad+1),min(im.height,y1+pad+1)))
        # downscale to ~1/3 native-ish then keep (proof scales back nearest)
        sp.save(os.path.join(BASE,subdir,names[i]+'.png')); sprites[names[i]]=sp
    # sheet preview on dark
    prev=Image.new('RGB',im.size,(38,30,26)); prev.paste(im,(0,0),im)
    prev.thumbnail((1280,854)); prev.save(os.path.join(BASE,f'proof_{subdir}_sheet.png'))
    return sprites

tiles=slice_sheet(TILES,['floor_wood','floor_stone','floor_earth','rug_red','rug_brown',
 'wall_nw','wall_ne','wall_window_nw','wall_window_ne','wall_door_nw','wall_door_ne',
 'wall_corner_low','skirting_a','skirting_a2','stairs','platform_wood_a','platform_wood_b','platform_wood_c',
 'platform_earth_a','platform_earth_b','platform_earth_c','platform_wood_d','wall_corner_plain','skirting_b'],'sprites_floor_wall')
furn=slice_sheet(FURN,['long_table','bench','stool','chair','bed','round_table','wardrobe','chest','barrel','crate',
 'spinning_wheel','anvil','quench_barrel','grindstone','workbench','pew','offering_table','plant_pot','rug_diamond'],'sprites_furniture')
feat=slice_sheet(FEAT,['fireplace_inn','hearth_cottage','forge','counter_inn','counter_shop','weapon_rack','shelves_jars',
 'notice_board','kitchen_shelf','altar'],'sprites_features')

# room shells: quadrants, trim dark bg
rooms_im=mute(Image.open(ROOMS).convert('RGBA'),sat=0.75,bright=0.95)
W,H=rooms_im.size
quads={'hearth_room':(0,0,W//2,H//2),'cottage_room':(W//2,0,W,H//2),
       'smithy_room':(0,H//2,W//2,H),'sanctuary_room':(W//2,H//2,W,H)}
os.makedirs(os.path.join(BASE,'sprites_rooms'),exist_ok=True)
shells={}
for name,(x0,y0,x1,y1) in quads.items():
    q=rooms_im.crop((x0,y0,x1,y1)); arr=np.array(q.convert('RGB')).astype(int)
    mask=arr.sum(axis=2)>110  # not dark bg
    ys,xs=np.where(mask); box=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    sp=q.crop(box); a=np.array(sp).copy(); m=np.array(sp.convert('RGB')).astype(int).sum(axis=2)>90
    a[:,:,3]=np.where(m,255,0); sp=Image.fromarray(a,'RGBA')
    sp.save(os.path.join(BASE,'sprites_rooms',name+'_shell.png')); shells[name]=sp

elyra=Image.open(os.path.expanduser('~/workspace/your_files/elyra-iso-family/elyra_iso_SE_key.png')).convert('RGBA')
elyra=elyra.crop(elyra.getbbox())

def place(canvas, sp, cx, bottom_y, width):
    h=int(sp.height*width/sp.width)
    s=sp.resize((width,h),Image.LANCZOS)
    canvas.alpha_composite(s,(int(cx-width/2),int(bottom_y-h)))
    return (cx,bottom_y)

# placements: (sprite dict, name, cx, bottom, width) in 1280x720 proof, shell centred ~640, bottom 660
LAYOUT={
 'hearth_room':[(feat,'counter_inn',930,470,330),(furn,'long_table',500,560,300),(furn,'bench',500,600,260),
   (feat,'notice_board',745,345,160),(furn,'barrel',1015,525,75),(furn,'plant_pot',345,585,65)],
 'cottage_room':[(feat,'hearth_cottage',880,430,260),(furn,'bed',380,480,280),(furn,'round_table',600,570,150),
   (furn,'chair',720,580,90),(feat,'kitchen_shelf',1020,480,200),(furn,'spinning_wheel',950,610,130)],
 'smithy_room':[(feat,'forge',430,450,320),(furn,'anvil',620,540,150),(furn,'quench_barrel',780,560,110),
   (feat,'weapon_rack',980,460,240),(furn,'grindstone',875,590,160),(furn,'crate',345,575,105)],
 'sanctuary_room':[(feat,'altar',640,430,260),(furn,'pew',430,580,280),(furn,'pew',860,580,280),
   (furn,'offering_table',640,640,150),(furn,'plant_pot',350,500,70),(furn,'plant_pot',940,500,70)],
}
ANCHOR_NAMES={
 'hearth_room':['fireplace_fixed','counter_inn','long_table','stairs_guest_door','notice_board','entrance','elyra_aisle','npc_station_counter'],
 'cottage_room':['hearth','bed','table','kitchen_shelf','spinning_wheel','entrance','elyra_aisle','npc_station_hearth'],
 'smithy_room':['forge','anvil','quench_barrel','weapon_rack','grindstone','entrance','elyra_aisle','npc_station_anvil'],
 'sanctuary_room':['altar','pew_left','pew_right','offering_table','arched_windows','entrance','elyra_aisle','npc_station_altar'],
}
# collision grids 8x6 (x east, y south), # wall/fixed, X furniture, . free, E entrance, A aisle, N npc, P player-talk tile
COLLISION={
 'hearth_room':["########","#XX..XX#","#XX.AAN#","#.XXAA.#","#..AAP.#","###EE###"],
 'cottage_room':["########","#XX..XX#","#XX.AAN#","#..AAX.#","#.XAAP.#","###EE###"],
 'smithy_room':["########","#XX..XX#","#XX.AAN#","#.XAAX.#","#..AAP.#","###EE###"],
 'sanctuary_room':["########","#..XX..#","#XXAANX#","#XXAAXX#","#..AAP.#","###EE###"],
}
def proof(room, night=False, numbered=False):
    c=Image.new('RGBA',(1280,720),(34,27,23,255))
    sh=shells[room]; w=980; h=int(sh.height*w/sh.width)
    c.alpha_composite(sh.resize((w,h),Image.LANCZOS),((1280-w)//2,660-h))
    items=sorted(LAYOUT[room],key=lambda t:t[3])
    for d,name,cx,by,wid in items: place(c,d[name],cx,by,wid)
    # Elyra 48px native x2 proof scale = 96px tall, in aisle
    e=elyra.resize((int(elyra.width*96/elyra.height),96),Image.NEAREST)
    c.alpha_composite(e,(640-e.width//2,620-96))
    if night:
        dark=Image.new('RGBA',(1280,720),(18,22,44,150)); c=Image.alpha_composite(c,dark)
        glow=Image.new('RGBA',(1280,720),(0,0,0,0)); gd=ImageDraw.Draw(glow)
        spots={'hearth_room':[(360,360),(930,420)],'cottage_room':[(880,380)],'smithy_room':[(430,380)],'sanctuary_room':[(640,380)]}[room]
        for gx,gy in spots: gd.ellipse([gx-190,gy-120,gx+190,gy+140],fill=(255,150,50,110))
        glow=glow.filter(ImageFilter.GaussianBlur(60)); c=Image.alpha_composite(c,glow)
    if numbered:
        d=ImageDraw.Draw(c)
        pts=[(360,360),(930,470),(500,560),(640,300),(880,330),(640,660),(640,620),(860,470)]
        for i,(x,y) in enumerate(pts,1):
            d.ellipse([x-14,y-14,x+14,y+14],fill=(240,220,180),outline=(79,41,19),width=2)
            d.text((x-4,y-6),str(i),fill=(40,25,15))
    return c.convert('RGB')

for room in LAYOUT:
    proof(room).save(os.path.join(BASE,f'proof_{room}_day_1280x720.png'))
    proof(room,night=True).save(os.path.join(BASE,f'proof_{room}_night_1280x720.png'))
    proof(room,numbered=True).save(os.path.join(BASE,f'proof_{room}_numbered_1280x720.png'))

# day/night contact sheet 1280
sheet=Image.new('RGB',(1280,720),(30,24,20))
for i,room in enumerate(LAYOUT):
    for j,night in enumerate([False,True]):
        t=proof(room,night=night); t.thumbnail((316,178)); sheet.paste(t,(4+i*320,180+j*190))
sheet.save(os.path.join(BASE,'proof_all_daynight_1280x720.png'))

data={'meta':{'tile_px':[64,32],'iso':'2:1','elyra_native_px':48,'proof_scale':2,'outline':'#4F2913',
  'status':'candidate only, final 0, Gate 1A 0/18, no self-QC, user verdict owed',
  'layers':'shell (sprites_rooms) / features / furniture / floor-wall tiles = separate sprites; NPCs NOT baked'},
 'rooms':{}}
for room in LAYOUT:
    pts=[(360,360),(930,470),(500,560),(640,300),(880,330),(640,660),(640,620),(860,470)]
    data['rooms'][room]={
      'anchors_8':{n:{'proof_xy':list(p),'sort':'unlifted_anchor_y','native_xy':[p[0]//2,p[1]//2]}
                   for n,p in zip(ANCHOR_NAMES[room],pts)},
      'collision_grid_8x6':COLLISION[room],
      'collision_legend':'# wall/fixed X furniture footprint . free E entrance A aisle>=2 tiles N npc station P player talk tile',
      'entrance':'south cutaway gap, mat tile E, landing free','aisle':'E->A->P clear, no furniture in A/P/E',
      'day_night':'day proof + night grade with warm hearth/forge/altar pools (proof grade, not engine lights)'}
json.dump(data,open(os.path.join(BASE,'anchors_collision.json'),'w'),indent=2)
print('done', {k:len(v) for k,v in [('tiles',tiles),('furn',furn),('feat',feat),('shells',shells)]})
