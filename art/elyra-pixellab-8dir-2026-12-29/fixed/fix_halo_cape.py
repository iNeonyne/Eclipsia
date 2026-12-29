from PIL import Image, ImageDraw
import os, math, json, hashlib
ROOT=os.path.expanduser('~/workspace/Eclipsia/art/elyra-pixellab-8dir-2026-12-29')
SRC=os.path.join(ROOT,'download/Idle/rotations')
OUT=os.path.join(ROOT,'fixed/rotations'); os.makedirs(OUT,exist_ok=True)
ORDER=['south','south-east','east','north-east','north','north-west','west','south-west']
LABELS=['1 S','2 SE','3 E','4 NE','5 N','6 NW','7 W','8 SW']
# palette: antique gold halo, vivid purple flame lining, near-black cape
GOLD_D=(122,84,22,255); GOLD=(216,164,52,255); GOLD_L=(255,222,120,255)
PUR_D=(44,12,92,255); PUR=(86,28,150,255); PUR_L=(124,48,196,255); PUR_X=(190,130,255,255)
CAPE=(18,16,34,255); CAPE_L=(42,36,66,255); OUTLINE=(10,8,20,255)
# per-direction geometry: halo cx, cape split centre x, panel spread, view kind
CFG={
 'south':     dict(cx=64, split=64, kind='front'),
 'south-east':dict(cx=62, split=63, kind='frontdiag'),
 'east':      dict(cx=63, split=58, kind='sideE'),
 'north-east':dict(cx=64, split=64, kind='backdiag'),
 'north':     dict(cx=64, split=64, kind='back'),
 'north-west':dict(cx=64, split=64, kind='backdiag'),
 'west':      dict(cx=64, split=70, kind='sideW'),
 'south-west':dict(cx=65, split=65, kind='frontdiag'),
}

def erase_halo(im):
    px=im.load()
    for y in range(0,22):
        for x in range(128):
            r,g,b,a=px[x,y]
            if a and y<18: px[x,y]=(0,0,0,0)
            elif a and y<22 and not (r>150 and g>140 and b>160): # keep pale hair only
                # gold/purple halo remnants in hair-top band
                if r<190 or b<170: px[x,y]=(0,0,0,0)
    return im

def draw_halo(im,cx,half=15):
    d=ImageDraw.Draw(im)
    # complete thin elliptical gold ring, 2px with dark under-edge for readability at game size
    d.ellipse([cx-half,8,cx+half,18],outline=GOLD_D,width=2)
    d.ellipse([cx-half,7,cx+half,17],outline=GOLD,width=1)
    d.arc([cx-half,7,cx+half,17],start=190,end=340,fill=GOLD_L,width=1)
    # diamond at top centre (gold frame, purple core matches ref diamond)
    cy=4
    d.polygon([(cx,cy-2),(cx+3,cy+1),(cx,cy+5),(cx-3,cy+1)],fill=PUR,outline=GOLD_L)
    d.point((cx,cy+1),fill=PUR_X)
    return im

def flame_panel(d, pts_outer, pts_inner):
    """Draw one cape panel: black outer, purple flame lining inside inner edge."""
    d.polygon(pts_outer,fill=CAPE,outline=OUTLINE)
    d.polygon(pts_inner,fill=PUR_D)
    # flame tongues along inner polygon lower edge: bright purple spikes
    return d

def cape_front(im,cfg,diag=0):
    # Front / front-diagonal: two split panels flanking legs, purple lining on inner faces.
    # Only paint over existing cape silhouette zone (y>=72, sides), preserving legs/boots centre.
    d=ImageDraw.Draw(im); s=cfg['split']
    # left panel
    d.polygon([(s-16,70),(s-7,78),(s-9,96),(s-14,116),(s-19,104),(s-21,86)],fill=CAPE,outline=OUTLINE)
    d.polygon([(s-8,80),(s-10,96),(s-13,112),(s-16,100),(s-15,84)],fill=PUR)
    d.polygon([(s-10,96),(s-12,108),(s-15,98)],fill=PUR_L)
    # right panel
    d.polygon([(s+16,70),(s+7,78),(s+9,96),(s+14,116),(s+19,104),(s+21,86)],fill=CAPE,outline=OUTLINE)
    d.polygon([(s+8,80),(s+10,96),(s+13,112),(s+16,100),(s+15,84)],fill=PUR)
    d.polygon([(s+10,96),(s+12,108),(s+15,98)],fill=PUR_L)
    # fold shading on lining
    d.line([(s-12,84),(s-13,106)],fill=PUR_D,width=2); d.line([(s+12,84),(s+13,106)],fill=PUR_D,width=2)
    d.line([(s-10,86),(s-11,100)],fill=PUR_L,width=1); d.line([(s+10,86),(s+11,100)],fill=PUR_L,width=1)
    return im

def cape_back(im,cfg,diag=0):
    # Back: erase bell below shoulders, redraw two separated panels with real transparent split.
    src=im.copy(); px=im.load(); s=cfg['split']
    for y in range(70,122):
        for x in range(34,96):
            px[x,y]=(0,0,0,0)
    d=ImageDraw.Draw(im)
    # left + right panels (gap widens downward), purple lining on inner edges, flame hems inside orig bbox
    d.polygon([(s-18,66),(s-3,72),(s-5,92),(s-8,114),(s-13,106),(s-17,116),(s-22,100),(s-21,78)],fill=CAPE,outline=OUTLINE)
    d.polygon([(s+18,66),(s+3,72),(s+5,92),(s+8,114),(s+13,106),(s+17,116),(s+22,100),(s+21,78)],fill=CAPE,outline=OUTLINE)
    d.polygon([(s-4,74),(s-6,92),(s-8,110),(s-10,102),(s-9,84)],fill=PUR)
    d.polygon([(s+4,74),(s+6,92),(s+8,110),(s+10,102),(s+9,84)],fill=PUR)
    d.line([(s-7,80),(s-8,104)],fill=PUR_D,width=2); d.line([(s+7,80),(s+8,104)],fill=PUR_D,width=2)
    d.line([(s-13,76),(s-15,102)],fill=CAPE_L,width=2); d.line([(s+13,76),(s+15,102)],fill=CAPE_L,width=2)
    for side in (-1,1):
        for fy in (96,104):
            d.polygon([(s+side*6,fy),(s+side*2,fy+6),(s+side*8,fy+7)],fill=PUR_L)
    # restore boots/legs centre from source
    boots=src.crop((s-8,98,s+9,122)); im.alpha_composite(boots,(s-8,98))
    # carve split through hem (boot restore must not rejoin panels), keep two boot tips
    px=im.load()
    for y in range(84,120):
        w=int(1+(y-84)*0.10)
        for x in range(s-w,s+w+1): px[x,y]=(0,0,0,0)
    d=ImageDraw.Draw(im)
    d.polygon([(s-7,110),(s-2,110),(s-2,120),(s-7,120)],fill=(16,14,28,255),outline=OUTLINE)
    d.polygon([(s+2,110),(s+7,110),(s+7,120),(s+2,120)],fill=(16,14,28,255),outline=OUTLINE)
    d.line([(s-4,112),(s-4,118)],fill=GOLD,width=1); d.line([(s+4,112),(s+4,118)],fill=GOLD,width=1)
    return im

def cape_side(im,cfg,east=True):
    # Side: single trailing panel behind legs, split into two flame-tipped tails.
    d=ImageDraw.Draw(im); s=cfg['split']
    if east: # cape trails left
        d.polygon([(s+6,68),(s-4,76),(s-10,98),(s-13,117),(s-7,108),(s-4,118),(s+1,102),(s+5,84)],fill=CAPE,outline=OUTLINE)
        d.polygon([(s-3,80),(s-8,98),(s-10,112),(s-5,104),(s-2,112),(s+2,96)],fill=PUR)
        d.polygon([(s-6,98),(s-8,110),(s-3,104)],fill=PUR_L)
        # split notch between tails
        px=im.load()
        for y in range(96,119):
            for x in range(s-7,s-2):
                px[x,y]=(0,0,0,0)
    else: # west: cape trails right (mirror)
        d.polygon([(s-6,68),(s+4,76),(s+10,98),(s+13,117),(s+7,108),(s+4,118),(s-1,102),(s-5,84)],fill=CAPE,outline=OUTLINE)
        d.polygon([(s+3,80),(s+8,98),(s+10,112),(s+5,104),(s+2,112),(s-2,96)],fill=PUR)
        d.polygon([(s+6,98),(s+8,110),(s+3,104)],fill=PUR_L)
        px=im.load()
        for y in range(96,119):
            for x in range(s+3,s+8):
                px[x,y]=(0,0,0,0)
    return im

manifest=[]
for name in ORDER:
    src=Image.open(os.path.join(SRC,name+'.png')).convert('RGBA')
    im=src.copy(); cfg=CFG[name]
    im=erase_halo(im)
    if cfg['kind'] in ('front','frontdiag'): im=cape_front(im,cfg)
    elif cfg['kind'] in ('back','backdiag'): im=cape_back(im,cfg)
    elif cfg['kind']=='sideE': im=cape_side(im,cfg,True)
    else: im=cape_side(im,cfg,False)
    im=draw_halo(im,cfg['cx'],11 if cfg['kind'] in ('sideE','sideW') else 15)
    out=os.path.join(OUT,name+'.png'); im.save(out)
    manifest.append(dict(direction=name,file='fixed/rotations/'+name+'.png',size=list(im.size),bbox=list(im.getbbox()),
        sha256=hashlib.sha256(open(out,'rb').read()).hexdigest()))
    print(name,im.size,im.getbbox())

# numbered before/after proof: rows before, after; each cell 128, labels
cell=128; lab=18
proof=Image.new('RGBA',(4*cell,2*(2*(cell+lab))),(24,24,36,255)); d=ImageDraw.Draw(proof)
for i,name in enumerate(ORDER):
    col=i%4; row=i//4
    for j,(tag,path) in enumerate([('before',os.path.join(SRC,name+'.png')),('after',os.path.join(OUT,name+'.png'))]):
        x=col*cell; y=row*2*(cell+lab)+j*(cell+lab)
        d.text((x+6,y+3),f'{LABELS[i]} {tag}',fill=(255,255,255,255))
        proof.alpha_composite(Image.open(path).convert('RGBA'),(x,y+lab))
proof.save(os.path.join(ROOT,'fixed/numbered_before_after.png'))
# after-only sheet 8 in row + game-size strip (~150px tall display = scale 128->150 nearest? keep 128 native row)
sheet=Image.new('RGBA',(8*128,128),(0,0,0,0))
for i,name in enumerate(ORDER): sheet.alpha_composite(Image.open(os.path.join(OUT,name+'.png')),(i*128,0))
sheet.save(os.path.join(ROOT,'fixed/elyra_pixellab_8dir_fixed_sheet.png'))
json.dump(manifest,open(os.path.join(ROOT,'fixed/manifest.json'),'w'),indent=2)
print('proof',proof.size)
