#!/usr/bin/env python3
"""QC74 FAIL fixes. Cleanup/rescale/recolour of existing image-gen art ONLY.
Native footprints vs Elyra 48px, pink shadow strip removed, binary alpha,
palette lock, placements inside floor + entrance/aisle clear, hearth lit overlay.
Originals kept in variant_qc74_prefx/."""
import os, shutil, json, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
BASE=os.path.dirname(os.path.abspath(__file__))
VAR=os.path.join(BASE,'variant_qc74_prefx')

NATIVE_W={
 # furniture (native px wide; Elyra=48 tall, tile=64x32)
 'stool':24,'chair':28,'barrel':28,'plant_pot':24,'round_table':48,'chest':40,'crate':36,
 'bench':64,'long_table':96,'bed':80,'wardrobe':48,'spinning_wheel':40,'anvil':36,
 'quench_barrel':32,'grindstone':44,'workbench':72,'pew':80,'offering_table':56,'rug_diamond':128,
 # features
 'counter_inn':112,'counter_shop':96,'fireplace_inn':80,'hearth_cottage':72,'forge':88,
 'weapon_rack':64,'shelves_jars':80,'notice_board':64,'kitchen_shelf':72,'altar':72,
}
def clean(im):
    """Remove pink/maroon contact-shadow strip (alpha70 layer) -> binary alpha."""
    a=np.array(im.convert('RGBA')).copy()
    a[:,:,3]=np.where(a[:,:,3]>=200,255,0)
    # opaque pink/maroon residue -> warm brown shadow family
    r,g,b=a[:,:,0].astype(int),a[:,:,1].astype(int),a[:,:,2].astype(int)
    pink=(r-g>34)&(b-g>8)&(r>60)&(a[:,:,3]>0)
    pink[:int(a.shape[0]*0.55),:]=False  # contact-shadow zone only; keep red fabric above
    a[pink]=[92,58,38,255]
    return Image.fromarray(a,'RGBA')
def palette_lock(im,colors=48):
    alpha=im.split()[3]
    rgb=im.convert('RGB').quantize(colors=colors,method=Image.MEDIANCUT).convert('RGB')
    arr=np.array(rgb).astype(int); arr[arr.max(axis=2)<26]=[51,32,20]  # never black
    out=Image.fromarray(arr.astype(np.uint8)); out.putalpha(alpha); return out
def native(im,width):
    h=max(1,int(im.height*width/im.width))
    return palette_lock(clean(im.resize((width,h),Image.LANCZOS)))

sprites={}; anchors={}
for sub in ['sprites_furniture','sprites_features','sprites_floor_wall','sprites_rooms']:
    os.makedirs(os.path.join(BASE,'sprites_native',sub),exist_ok=True)
    for p in sorted(glob.glob(os.path.join(BASE,sub,'*.png'))):
        name=os.path.splitext(os.path.basename(p))[0]
        rel=os.path.join(sub,os.path.basename(p)); bak=os.path.join(VAR,rel)
        if not os.path.exists(bak):
            os.makedirs(os.path.dirname(bak),exist_ok=True); shutil.copy2(p,bak)
        src=Image.open(bak).convert('RGBA')   # always from pre-fix original
        clean(src).save(p)                    # source: pink strip gone, binary alpha
        if sub=='sprites_rooms': w=300        # door ~64 native vs Elyra 48 (shell art door was oversized at 400)
        elif sub=='sprites_floor_wall': w=96 if name.startswith('rug') else 64
        else: w=NATIVE_W[name]
        nat=native(src,w); nat.save(os.path.join(BASE,'sprites_native',rel))
        sprites[name]=nat
        anchors[name]={'file':f'sprites_native/{rel}','canvas':list(nat.size),
                       'anchor':[nat.width//2,nat.height-2],'content_bbox':list(nat.getbbox() or (0,0,nat.width,nat.height)),
                       'alpha':'binary','palette':'locked 48c, near-black->warm brown, pink shadow removed'}
print('native sprites',len(sprites))

elyra=Image.open(os.path.expanduser('~/workspace/your_files/elyra-iso-family/elyra_iso_SE_key.png')).convert('RGBA')
elyra=elyra.crop(elyra.getbbox())
# lit firebox crop from existing fireplace_inn art (overlay for unlit shell fireplace)
fp=Image.open(os.path.join(VAR,'sprites_features/fireplace_inn.png')).convert('RGBA')
_hf=Image.open(os.path.join(BASE,'..','lane5-mobs-vfx','08-smoke-forge-hearth','hearth_fire.png')).convert('RGBA')
flame=_hf.crop(_hf.getbbox()).resize((60,52),Image.LANCZOS)  # existing lit-fire art, transparent
_fa=np.array(flame); _fa[:,:,3]=np.where(_fa[:,:,3]>=60,255,0); flame=Image.fromarray(_fa,'RGBA')
flame.save(os.path.join(BASE,'sprites_native','hearth_lit_overlay.png'))

# placements: (sprite, cx, bottom) proof px; sprite drawn native x2. All inside floor,
# entrance (640,620) + centre aisle clear, Elyra stands in aisle not on furniture.
LAYOUT={
 'hearth_room':[('counter_inn',866,535),('long_table',492,596),('bench',475,626),
   ('notice_board',738,452),('barrel',918,565),('plant_pot',362,578)],
 'cottage_room':[('hearth_cottage',814,509),('bed',449,535),('round_table',570,596),
   ('chair',692,609),('kitchen_shelf',635,478),('spinning_wheel',858,618)],
 'smithy_room':[('forge',475,518),('quench_barrel',736,592),('weapon_rack',884,526),
   ('grindstone',814,613),('crate',431,596)],
 'sanctuary_room':[('altar',640,505),('pew',483,605),('pew',797,605),
   ('offering_table',640,548),('plant_pot',432,622),('plant_pot',848,622)],
}
COLLISION={  # distinct per room, matching placements; E entrance, A aisle, P talk tile
 'hearth_room':["########","#XX..XX#","#XX.AAN#","#XXXAA.#","#..AAP.#","###EE###"],
 'cottage_room':["########","#XX..XX#","#XX.AAN#","#..AAX.#","#.XAAPX#","###EE###"],
 'smithy_room':["########","#XX..XX#","#XX.AAX#","#..AAXX#","#X.AAP.#","###EE###"],
 'sanctuary_room':["########","#..XX..#","#.XAAX.#","#XXAAXX#","#XXAAPX#","###EE###"],
}
NIGHT_SRC={'hearth_room':[(445,405),(866,495)],'cottage_room':[(814,470)],
           'smithy_room':[(475,480)],'sanctuary_room':[(640,470)]}
def proof(room,night=False,numbered=False):
    c=Image.new('RGBA',(1280,720),(34,27,23,255))
    sh=sprites[room+'_shell']; SC=2.6; sh2=sh.resize((int(sh.width*SC),int(sh.height*SC)),Image.LANCZOS)
    c.alpha_composite(sh2,(640-sh2.width//2,685-sh2.height))
    if room=='hearth_room':  # lit overlay aligned to shell firebox (day+night source)
        glow=Image.new('RGBA',(1280,720),(0,0,0,0)); gd=ImageDraw.Draw(glow)
        gd.ellipse([380,345,515,455],fill=(255,150,50,90)); glow=glow.filter(ImageFilter.GaussianBlur(28))
        c.alpha_composite(glow); c.alpha_composite(flame,(408,358))
    for name,cx,by in sorted(LAYOUT[room],key=lambda t:t[2]):
        sp=sprites[name]; s2=sp.resize((int(sp.width*SC),int(sp.height*SC)),Image.NEAREST)
        c.alpha_composite(s2,(cx-s2.width//2,by-s2.height))
    e=elyra.resize((int(elyra.width*125/elyra.height),125),Image.NEAREST)  # 48 native x2.6 proof
    c.alpha_composite(e,(640-e.width//2,635-125))
    if night:
        c=Image.alpha_composite(c,Image.new('RGBA',(1280,720),(18,22,44,150)))
        glow=Image.new('RGBA',(1280,720),(0,0,0,0)); gd=ImageDraw.Draw(glow)
        for gx,gy in NIGHT_SRC[room]: gd.ellipse([gx-170,gy-105,gx+170,gy+125],fill=(255,150,50,105))
        c=Image.alpha_composite(c,glow.filter(ImageFilter.GaussianBlur(55)))
        if room=='hearth_room': c.alpha_composite(flame,(408,358))  # lit source visible at night
    if numbered:
        d=ImageDraw.Draw(c); pts=[(cx,by) for _,cx,by in LAYOUT[room]]+[(640,635),(640,675)]
        for i,(x,y) in enumerate(pts,1):
            d.ellipse([x-13,y-13,x+13,y+13],fill=(240,220,180),outline=(79,41,19),width=2)
            d.text((x-4,y-6),str(i),fill=(40,25,15))
    return c.convert('RGB')
for room in LAYOUT:
    proof(room).save(os.path.join(BASE,f'proof_{room}_day_1280x720.png'))
    proof(room,night=True).save(os.path.join(BASE,f'proof_{room}_night_1280x720.png'))
    proof(room,numbered=True).save(os.path.join(BASE,f'proof_{room}_numbered_1280x720.png'))
sheet=Image.new('RGB',(1280,720),(30,24,20))
for i,room in enumerate(LAYOUT):
    for j,night in enumerate([False,True]):
        t=proof(room,night=night); t.thumbnail((316,178)); sheet.paste(t,(4+i*320,180+j*190))
sheet.save(os.path.join(BASE,'proof_all_daynight_1280x720.png'))
# native sprite sheets (3x, binary alpha, no pink strips)
for sub in ['sprites_furniture','sprites_features','sprites_floor_wall']:
    names=sorted(n for n,a in anchors.items() if sub in a['file'])
    c=Image.new('RGB',(1280,853),(38,30,26)); d=ImageDraw.Draw(c); x,y,rowh=14,14,0
    for n in names:
        sp=sprites[n]; s=sp.resize((sp.width*3,sp.height*3),Image.NEAREST)
        if x+s.width>1266: x=14; y+=rowh+26; rowh=0
        if y+s.height>840: break
        c.paste(s,(x,y),s); d.text((x,y+s.height+3),n,fill=(240,220,180))
        x+=s.width+16; rowh=max(rowh,s.height)
    c.save(os.path.join(BASE,f'proof_{sub}_sheet.png'))

data={'meta':{'tile_px':[64,32],'iso':'2:1','elyra_native_px':48,'proof_scale':2.6,'outline':'#4F2913',
  'status':'candidate only, final 0, Gate 1A 0/18, no self-QC, user verdict owed',
  'native':'sprites_native/ rescaled to 48px-Elyra footprints, binary alpha, pink shadows removed, palette locked',
  'layers':'shell / features / furniture / floor-wall separate; NPCs NOT baked; forge bakes anvil (no duplicate placed); counter bakes stools'},
 'sprite_anchors_native':anchors,'rooms':{}}
for room in LAYOUT:
    data['rooms'][room]={
      'placements':[{'sprite':n,'proof_cx_bottom':[cx,by],'native_size':list(sprites[n].size),
                     'sort_y':by} for n,cx,by in LAYOUT[room]],
      'elyra_proof':{'cx_bottom':[640,635],'height_px':125,'native_px':48,'proof_scale':2.6},
      'entrance_proof':[640,675],'aisle':'centre column x~600-680 clear of furniture E->P',
      'collision_grid_8x6':COLLISION[room],
      'collision_legend':'# wall/fixed X furniture . free E entrance A aisle N npc P player talk',
      'night_sources_proof':NIGHT_SRC[room],
      'hearth_lit_overlay':'firebox crop from fireplace_inn aligned to shell fireplace' if room=='hearth_room' else 'n/a'}
json.dump(data,open(os.path.join(BASE,'anchors_collision.json'),'w'),indent=2)
print('proofs + anchors done')
