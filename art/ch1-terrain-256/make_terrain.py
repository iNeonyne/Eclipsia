#!/usr/bin/env python3
"""Eclipsia Ch1 terrain tiles 256PPU, 512x256 iso diamond. Candidate, not final.
Method: author in tile UV (u,v) where screen x=256+256(u-v), y=128(u+v).
All base fields are periodic period-1 in u and v => adjacent tiles sample one
continuous field => no seam gap/overlap/discontinuity by construction.
Variants/transitions are pixel-identical to their base in border bands.
RGB is filled under transparent corners (wrapped field) to avoid filter fringe.
"""
import numpy as np, json, hashlib, os
from PIL import Image, ImageDraw

OUT=os.path.dirname(os.path.abspath(__file__)); W,H=512,256
yy,xx=np.mgrid[0:H,0:W]; X=xx+0.5; Y=yy+0.5
U=((X-256)/256 + Y/128)/2; V=(Y/128 - (X-256)/256)/2
MASK=(U>=0)&(U<1)&(V>=0)&(V<1)
U1,V1=U%1.0,V%1.0

def hash2(ix,iy,seed):
    h=(ix*374761393 + iy*668265263 + seed*1442695041) & 0xffffffff
    h=((h ^ (h>>13))*1274126177) & 0xffffffff
    return ((h ^ (h>>16)) & 0xffff)/65535.0

def vnoise(u,v,pu,pv,seed):
    gx,gy=u*pu,v*pv; ix,iy=np.floor(gx).astype(np.int64),np.floor(gy).astype(np.int64)
    fx,fy=gx-ix,gy-iy; sx=fx*fx*(3-2*fx); sy=fy*fy*(3-2*fy)
    a=hash2(ix%pu,iy%pv,seed); b=hash2((ix+1)%pu,iy%pv,seed)
    c=hash2(ix%pu,(iy+1)%pv,seed); d=hash2((ix+1)%pu,(iy+1)%pv,seed)
    return a+(b-a)*sx+(c-a)*sy+(a-b-c+d)*sx*sy

def fbm(u,v,seed,base=4,octs=4,aniso=1):
    s=np.zeros_like(u); amp=0.55; tot=0
    for o in range(octs):
        p=base*(2**o); s+=amp*vnoise(u,v,p,max(1,int(p*aniso)),seed+o*17); tot+=amp; amp*=0.55
    return s/tot

def bands(t,palette,edges):
    idx=np.digitize(t,edges); pal=np.array(palette,dtype=np.float64)
    return pal[idx]

def speckle(u,v,cells,seed,prob):
    ix=np.floor(u*cells).astype(np.int64)%cells; iy=np.floor(v*cells).astype(np.int64)%cells
    return hash2(ix,iy,seed)<prob

def blend(a,b,t): return a+(b-a)*t[...,None]
def sstep(a,b,x):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)

# ---------- palettes (grass anchored to art-256-pilot candidate) ----------
GRASS=[(52,70,42),(78,96,57),(101,120,74),(126,143,92),(154,170,112)]
DIRT=[(72,52,36),(92,68,46),(112,84,56),(134,104,70),(156,126,88)]
SAND=[(176,148,102),(194,168,120),(214,190,142),(230,210,168)]
COBBLE=[(86,80,72),(108,100,90),(130,122,108),(154,146,130),(172,164,146)]
MORTAR=(62,56,50)
WATER=[(44,92,108),(60,118,132),(82,146,154),(112,178,182),(168,216,210)]
CORRUPT=[(34,22,50),(52,34,74),(72,46,100),(98,62,130),(132,84,164)]
MARBLE=[(196,184,158),(216,205,178),(232,224,204),(244,239,226)]

# ---------- base material fields (periodic) ----------
def grass_field(u,v,shift=0.0,palette=GRASS):
    n=fbm(u,v,11,4,4)*0.75+fbm(u,v,23,16,3)*0.25
    img=bands(n+shift,palette,[0.34,0.47,0.60,0.73])
    blade=speckle(u,v,96,31,0.16)&(n>0.45)
    img[blade]=palette[4] if len(palette)>4 else palette[-1]
    dark=speckle(u,v,96,37,0.10)&(n<0.5)
    img[dark]=palette[0]
    return img

def dirt_field(u,v):
    n=fbm(u,v,41,4,4)*0.7+fbm(u,v,43,16,3)*0.3
    img=bands(n,DIRT,[0.32,0.46,0.60,0.74])
    peb=speckle(u,v,80,47,0.07); img[peb]=(168,150,124)
    clod=speckle(u,v,64,53,0.08)&(n<0.55); img[clod]=DIRT[0]
    return img

def sand_field(u,v):
    n=fbm(u,v,59,8,3)
    img=bands(n,SAND,[0.38,0.55,0.72])
    img[speckle(u,v,96,61,0.08)]=SAND[0]
    return img

def cobble_field(u,v):
    cells=9; gx,gy=u*cells,v*cells
    ix,iy=np.floor(gx).astype(np.int64),np.floor(gy).astype(np.int64)
    best=np.full(u.shape,1e9); second=np.full(u.shape,1e9); bid=np.zeros(u.shape)
    for dx in(-1,0,1):
        for dy in(-1,0,1):
            cx,cy=(ix+dx)%cells,(iy+dy)%cells
            jx=0.22+0.56*hash2(cx,cy,67); jy=0.22+0.56*hash2(cx,cy,71)
            # screen-space delta (px): dx_s=256(du-dv), dy_s=128(du+dv)
            du=(ix+dx+jx-gx)/cells; dv=(iy+dy+jy-gy)/cells
            d=np.hypot(256*(du-dv),128*(du+dv))
            m=d<best; second=np.where(m,best,np.minimum(second,d)); bid=np.where(m,hash2(cx,cy,73),bid); best=np.where(m,d,best)
    shade=bid*0.65+fbm(u,v,79,16,2)*0.35
    img=bands(shade,COBBLE,[0.28,0.45,0.62,0.78])
    img[(second-best)<5.0]=MORTAR
    img[speckle(u,v,96,83,0.05)&((second-best)>=5)]=COBBLE[0]
    return img

def water_field(u,v,seed=89):
    n=fbm(u,v,seed,3,3,aniso=4)*0.8+fbm(u,v,seed+2,8,2,aniso=2)*0.2  # flow-stretched
    img=bands(n,WATER,[0.34,0.50,0.66,0.82])
    spark=speckle(u,v,128,seed+4,0.035)&(n>0.55); img[spark]=(224,244,238)
    return img

def corrupt_field(u,v):
    n=fbm(u,v,97,4,4)
    img=bands(n,CORRUPT,[0.30,0.45,0.60,0.75])
    vein=np.abs(fbm(u,v,101,6,3)-0.5)<0.018; img[vein]=(168,96,196)
    pool=fbm(u,v,103,3,3)<0.36; img[pool]=(24,16,38)
    img[speckle(u,v,80,107,0.06)&~pool]=CORRUPT[4]
    return img

def marble_field(u,v):
    n=fbm(u,v,109,4,3)*0.6+fbm(u,v,113,16,2)*0.4
    img=bands(n,MARBLE,[0.40,0.58,0.76])
    # slab grout: 3x3 slabs in UV, screen-px distance to grid lines
    gu=np.abs((u*3)%1-0.5); gv=np.abs((v*3)%1-0.5)
    grout=(gu>0.485)|(gv>0.485); img[grout]=(150,138,114)
    vein=np.abs(fbm(u,v,127,5,3)-0.52)<0.012; img[vein&~grout]=(176,164,138)
    crack=np.abs(fbm(u,v,131,7,4)-0.5)<0.010; img[crack]=(104,94,76)
    crack2=np.abs(fbm(u,v,137,11,3)-0.47)<0.007; img[crack2]=(120,110,90)
    img[speckle(u,v,96,139,0.04)]=MARBLE[0]
    return img

_raw={'grass':lambda u,v:grass_field(u,v),'dirt':dirt_field,'sand':sand_field,
        'cobble':cobble_field,'water':water_field,'corrupt':corrupt_field,'marble':marble_field}
_cache={}
def _cached(k):
    def f(u,v):
        if k not in _cache: _cache[k]=_raw[k](U1,V1)
        return _cache[k]
    return f
FIELDS={k:_cached(k) for k in _raw}

# ---------- grass variants: border band identical to A ----------
def window(u,v):
    d=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v))
    return sstep(0.06,0.30,d)

def grass_variant(kind):
    u,v=U1,V1; base=grass_field(u,v); w=window(u,v)
    if kind=='A': return base
    if kind=='B':  # deeper/cooler interior patches
        alt=grass_field(u,v,shift=-0.07,palette=[(44,62,40),(66,86,52),(88,108,66),(112,132,84),(138,156,102)])
        return blend(base,alt,w)
    if kind=='worn':  # straw + dirt showing through interior
        n=fbm(u,v,149,5,3); alt=base.copy()
        alt[n>0.58]=(168,152,96); alt[n>0.68]=(140,118,78); alt[n>0.76]=DIRT[2]
        alt[speckle(u,v,80,151,0.10)&(n>0.55)]=(184,168,112)
        return blend(base,alt,w)
    if kind=='lush':  # brighter, dense light blades, tiny pale flowers interior
        alt=grass_field(u,v,shift=0.08,palette=[(58,82,46),(84,110,60),(110,138,78),(140,166,100),(172,196,124)])
        alt[speckle(u,v,128,157,0.05)]=(238,232,196)
        alt[speckle(u,v,128,163,0.03)]=(226,214,150)
        return blend(base,alt,w)
    raise ValueError(kind)

# ---------- transitions: pure base at both edges, wavy periodic boundary ----------
def transition(mat_a,mat_b,axis='u',seed=167,jagged=0.10,width=0.13,scatter=True):
    u,v=U1,V1
    s,t=(u,v) if axis=='u' else (v,u)
    wob=(vnoise(t,np.zeros_like(t),1,6,seed)-0.5)*2*jagged
    wob=wob+(fbm(u,v,seed+1,8,2)-0.5)*0.08
    c=np.clip(0.5+wob,0.34,0.66)
    k=sstep(c-width,c+width,s)
    img=blend(FIELDS[mat_a](u,v),FIELDS[mat_b](u,v),k)
    if scatter:  # islands of each side near boundary, never in pure edge bands
        env=sstep(0.10,0.25,s)*sstep(0.90,0.75,s)
        isl=speckle(u,v,64,seed+3,0.20)&(np.abs(s-c)<0.20)&(env>0.5)
        a=FIELDS[mat_a](u,v); b=FIELDS[mat_b](u,v)
        img[isl&(s>c)]=a[isl&(s>c)]; img[isl&(s<=c)]=b[isl&(s<=c)]
    return img

def stream_bank(axis='u'):
    u,v=U1,V1; s,t=(u,v) if axis=='u' else (v,u)
    wob=(vnoise(t,np.zeros_like(t),1,5,173)-0.5)*0.16+(fbm(u,v,179,8,2)-0.5)*0.06
    c1=np.clip(0.36+wob,0.24,0.48); c2=np.clip(0.60+wob,0.50,0.72)
    img=FIELDS['grass'](u,v)
    img=blend(img,sand_field(u,v),sstep(c1-0.07,c1+0.07,s))
    img=blend(img,water_field(u,v),sstep(c2-0.05,c2+0.05,s))
    foam=(np.abs(s-c2)<0.022)&speckle(u,v,96,181,0.55); img[foam]=(232,246,240)
    wet=(s>c2-0.09)&(s<c2-0.02); img[wet]=blend(img,sand_field(u,v)*0.82,np.where(wet,0.6,0.0))[wet]
    reeds=speckle(u,v,96,191,0.16)&(np.abs(s-c1)<0.05); img[reeds]=GRASS[1]
    return img

def save(name,rgb):
    rgba=np.zeros((H,W,4),dtype=np.uint8)
    rgba[...,:3]=np.clip(np.round(rgb),0,255).astype(np.uint8)
    rgba[...,3]=np.where(MASK,255,0).astype(np.uint8)
    Image.fromarray(rgba).save(os.path.join(OUT,name))
    return rgba

tiles={}
def add(name,rgb,role): tiles[name]={'rgba':save(name,rgb),'role':role}

add('TIL_Grass256_A.png',grass_variant('A'),'grass base / variant A')
add('TIL_Grass256_B.png',grass_variant('B'),'grass variant B (darker interior)')
add('TIL_Grass256_worn.png',grass_variant('worn'),'grass variant worn (straw/dirt interior)')
add('TIL_Grass256_lush.png',grass_variant('lush'),'grass variant lush (bright, pale flowers)')
add('TIL_Dirt256_A.png',dirt_field(U1,V1),'dirt base')
add('TIL_Cobble256_A.png',cobble_field(U1,V1),'cobble base')
add('TIL_WaterClean256_A.png',water_field(U1,V1),'clean stream water base (not corruption)')
add('TIL_WaterClean256_B.png',blend(water_field(U1,V1),water_field(U1,V1,seed=193),window(U1,V1)),'clean water variant B, border= A')
add('TIL_Corrupted256_A.png',corrupt_field(U1,V1),'corrupted ground base')
add('TIL_MarbleCracked256_A.png',marble_field(U1,V1),'cracked marble slab base')
for axis,suf in [('u','NE'),('v','SE')]:
    add(f'TIL_Trans_GrassDirt256_{suf}.png',transition('grass','dirt',axis,167),f'grass->dirt transition, split along {axis}')
    add(f'TIL_Trans_DirtCobble256_{suf}.png',transition('dirt','cobble',axis,197),f'dirt->cobble transition, split along {axis}')
    add(f'TIL_Trans_GrassStreamBank256_{suf}.png',stream_bank(axis),f'grass->sand bank->clean water, split along {axis}')
    add(f'TIL_Trans_CleanCorrupted256_{suf}.png',transition('grass','corrupt',axis,211,jagged=0.14,width=0.10),f'clean grass->corrupted, split along {axis}')
    add(f'TIL_Trans_GrassMarbleCracked256_{suf}.png',transition('grass','marble',axis,223),f'grass->cracked marble, split along {axis}')

# ---------- lattice compositing + QC ----------
def lattice(names3x3):
    """names[i][j]; offset x=256(i-j), y=128(i+j). Returns rgba, coverage."""
    cw,ch=512+1024,256+512
    canvas=np.zeros((ch,cw,4),dtype=np.uint8); cover=np.zeros((ch,cw),dtype=np.int32)
    for i in range(3):
        for j in range(3):
            ox,oy=256*(i-j)+512,128*(i+j)
            t=tiles[names3x3[i][j]]['rgba']; m=t[...,3]>0
            sub=canvas[oy:oy+H,ox:ox+W]; sub[m]=t[m]; cover[oy:oy+H,ox:ox+W]+=m
    return canvas,cover

def seam_ratio(canvas):
    """mean |diff| across known seam lines vs interior, horizontal neighbours."""
    rgb=canvas[...,:3].astype(np.int32); a=canvas[...,3]>0
    d=np.abs(rgb[:,1:]-rgb[:,:-1]).mean(axis=2); ok=a[:,1:]&a[:,:-1]
    # seam columns: where coverage source changes approx x%256==0 boundaries of diamonds
    seam=np.zeros(d.shape,bool); seam[:,255::256]=True
    return float(d[ok&seam].mean()),float(d[ok&~seam].mean())

proofs={}
def proof(name,grid):
    c,cov=lattice(grid)
    # interior = central tile diamond area dilated check: pixels covered in 3x3 core bbox
    core=cov[128:128+512,512:512+512]
    Image.fromarray(c).save(os.path.join(OUT,'proof',name))
    s,i=seam_ratio(c)
    proofs[name]={'grid':grid,'gap_px_in_core_bbox_excl_corners':None,
        'overlap_px':int((cov>1).sum()),'seam_mean_absdiff':round(s,2),
        'interior_mean_absdiff':round(i,2),'seam_ratio':round(s/max(i,1e-9),3)}
    return c

A='TIL_Grass256_A.png';B='TIL_Grass256_B.png';Wo='TIL_Grass256_worn.png';Lu='TIL_Grass256_lush.png'
proof('proof_grassA_3x3.png',[[A]*3 for _ in range(3)])
proof('proof_grass_mixed_3x3.png',[[A,B,Wo],[Lu,A,B],[Wo,Lu,A]])
proof('proof_waterClean_3x3.png',[['TIL_WaterClean256_A.png','TIL_WaterClean256_B.png','TIL_WaterClean256_A.png']]*3)
proof('proof_cobble_3x3.png',[['TIL_Cobble256_A.png']*3 for _ in range(3)])
proof('proof_marbleCracked_3x3.png',[['TIL_MarbleCracked256_A.png']*3 for _ in range(3)])
proof('proof_corrupted_3x3.png',[['TIL_Corrupted256_A.png']*3 for _ in range(3)])
# transition strips: rows along v (j), columns grass|trans|dirt (i) for NE; SE transposed
proof('proof_strip_grassDirt_NE.png',[[A]*3,['TIL_Trans_GrassDirt256_NE.png']*3,['TIL_Dirt256_A.png']*3])
proof('proof_strip_dirtCobble_NE.png',[['TIL_Dirt256_A.png']*3,['TIL_Trans_DirtCobble256_NE.png']*3,['TIL_Cobble256_A.png']*3])
proof('proof_strip_streamBank_NE.png',[[A]*3,['TIL_Trans_GrassStreamBank256_NE.png']*3,['TIL_WaterClean256_A.png']*3])
proof('proof_strip_cleanCorrupted_NE.png',[[A]*3,['TIL_Trans_CleanCorrupted256_NE.png']*3,['TIL_Corrupted256_A.png']*3])
proof('proof_strip_grassMarble_NE.png',[[A]*3,['TIL_Trans_GrassMarbleCracked256_NE.png']*3,['TIL_MarbleCracked256_A.png']*3])
proof('proof_strip_grassDirt_SE.png',[[A,'TIL_Trans_GrassDirt256_SE.png','TIL_Dirt256_A.png']]*3)
proof('proof_strip_streamBank_SE.png',[[A,'TIL_Trans_GrassStreamBank256_SE.png','TIL_WaterClean256_A.png']]*3)

# exact gap test: 5x5 lattice, central 3x3 diamond union must be covered exactly once
def gap_test():
    cw,ch=512+1024,256+1024; cover=np.zeros((ch,cw),dtype=np.int32)
    t=tiles[A]['rgba']; m=t[...,3]>0
    for i in range(5):
        for j in range(5):
            ox,oy=256*(i-j)+512,128*(i+j); cover[oy:oy+H,ox:ox+W]+=m
    # central region: u_total,v_total in [1,4) -> screen bbox centre; test inscribed rect
    core=cover[384:384+256,512:512+512]
    return int((core==0).sum()),int((core>1).sum()),int(core.size)
gaps,overlaps,core_n=gap_test()

# border-identity checks
def border_equal(n1,n2,band=0.05):
    d=np.minimum(np.minimum(U1,1-U1),np.minimum(V1,1-V1))
    m=MASK&(d<band)
    eq=(tiles[n1]['rgba'][...,:3]==tiles[n2]['rgba'][...,:3]).all(axis=2)
    return round(float(eq[m].mean())*100,2)
checks={
 'grassB_border_eq_A_pct':border_equal(B,A),'grassWorn_border_eq_A_pct':border_equal(Wo,A),
 'grassLush_border_eq_A_pct':border_equal(Lu,A),
 'waterB_border_eq_A_pct':border_equal('TIL_WaterClean256_B.png','TIL_WaterClean256_A.png'),
 'transGrassDirtNE_grassEdge_eq_A_pct':round(float(((tiles['TIL_Trans_GrassDirt256_NE.png']['rgba'][...,:3]==tiles[A]['rgba'][...,:3]).all(axis=2)[MASK&(U1<0.10)]).mean())*100,2),
 'transGrassDirtNE_dirtEdge_eq_dirt_pct':round(float(((tiles['TIL_Trans_GrassDirt256_NE.png']['rgba'][...,:3]==tiles['TIL_Dirt256_A.png']['rgba'][...,:3]).all(axis=2)[MASK&(U1>0.90)]).mean())*100,2),
 'streamBank_waterEdge_eq_water_pct':round(float(((tiles['TIL_Trans_GrassStreamBank256_NE.png']['rgba'][...,:3]==tiles['TIL_WaterClean256_A.png']['rgba'][...,:3]).all(axis=2)[MASK&(U1>0.90)]).mean())*100,2),
 'cleanCorrupted_cleanEdge_eq_grassA_pct':round(float(((tiles['TIL_Trans_CleanCorrupted256_NE.png']['rgba'][...,:3]==tiles[A]['rgba'][...,:3]).all(axis=2)[MASK&(U1<0.10)]).mean())*100,2),
}

manifest={'status':'CANDIDATE - maker QC only; independent QC + in-engine playtest owed; NOT final',
 'ppu':256,'tile_px':[512,256],'world_units':[2,1],'pivot':'diamond centre (256,128) px',
 'lattice_offsets_px':{'plus_u':[256,128],'plus_v':[-256,128]},
 'method':'periodic UV fields; variants/transitions pixel-identical to base in border bands; RGB filled under alpha',
 'gap_test_5x5_central':{'gap_px':gaps,'overlap_px':overlaps,'core_px':core_n},
 'border_identity_checks':checks,'proofs':proofs,'tiles':{}}
for name,t in tiles.items():
    rgba=t['rgba']; op=rgba[...,3]>0
    cols,counts=np.unique(rgba[op].reshape(-1,3),axis=0,return_counts=True)
    order=np.argsort(-counts)
    manifest['tiles'][name]={'role':t['role'],'opaque_px':int(op.sum()),
      'alpha_values':sorted(np.unique(rgba[...,3]).tolist()),'palette_colours':int(len(cols)),
      'top_colours_hex':['#%02x%02x%02x'%tuple(cols[k]) for k in order[:6]],
      'sha256_16':hashlib.sha256(open(os.path.join(OUT,name),'rb').read()).hexdigest()[:16]}
json.dump(manifest,open(os.path.join(OUT,'manifest.json'),'w'),indent=1)

# contact sheet: all tiles on dark + light, labelled, half scale
names=list(tiles); cols_n=5; rows=(len(names)+cols_n-1)//cols_n
sheet=Image.new('RGB',(cols_n*272,rows*176),(38,40,44)); dr=ImageDraw.Draw(sheet)
for k,n in enumerate(names):
    im=Image.open(os.path.join(OUT,n)).resize((256,128),Image.NEAREST)
    x,y=(k%cols_n)*272+8,(k//cols_n)*176+8
    sheet.paste(im,(x,y),im); dr.text((x,y+132),n.replace('TIL_','').replace('.png',''),fill=(235,235,225))
sheet.save(os.path.join(OUT,'contact-sheet.png'))
print(json.dumps({'tiles':len(tiles),'gaps':gaps,'overlaps':overlaps,'checks':checks,
  'proof_ratios':{k:v['seam_ratio'] for k,v in proofs.items()}},indent=1))
