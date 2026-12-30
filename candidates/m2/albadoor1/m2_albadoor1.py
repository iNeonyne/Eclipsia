#!/usr/bin/env python3
"""M2 Alba inn + elder house linked interior/exterior kit — Robert-K 3D pixel,
muted Cainos, vertex colours, dense furnished. Cutaway shells (front opening
between low facade and top beam) so hearth/tables/desk read from outside;
doors with thresholds, hanging signs, porches, cobble lane linking both doors.
New meshes + labelled verbatim reuse of m2interior1 GLBs.
Python low-poly, metres +Y base y=0 facing -Z. Candidate only; Robert-K/in-engine
NOT RUN, proof local software raster 480x270. No raw/spend/publish/push."""
import json, math, os, random, shutil, zipfile, hashlib, struct
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT=os.path.join(WS,"m2albadoor1"); os.makedirs(OUT,exist_ok=True)
src=open(os.path.join(WS,"m2_interior1.py")).read()
exec(src.split("PROPS={}")[0])
OUT=os.path.join(WS,"m2albadoor1"); random.seed(97)
PROPS={}
def prop(name):
    def deco(fn): PROPS[name]=fn; return fn
    return deco
exec(src.split("PROPS={}")[1].split("def room():")[0].split("def prop(name):")[1].split("return deco\n",1)[1])
INT=dict(PROPS); PROPS.clear()

def shell(m,W,D,H,roof_col,accent,lod=False):
    # floor planks, stone base, back+side walls, low front facade with door gap
    # at x in [-0.55,0.55], corner posts, top beam, gable prism roof set back,
    # lit windows back/side, timber framing. Front opening = interior read.
    for i in range(int(D/0.5)):
        z=-D/2+0.25+i*0.5
        m.box(0,-0.08,z,W,0.09,0.47,C['wood_l'] if i%2 else (0.60,0.46,0.31))
    m.box(0,0,D/2,W,0.55,0.22,C['stone'])                    # stone base back
    m.box(0,0.5,D/2,W,H-0.5,0.2,C['plaster'])                # back wall
    for sx in (-W/2,W/2):
        m.box(sx,0,0,0.22,0.55,D,C['stone_d'])
        m.box(sx,0.5,0,0.2,H-0.5,D,C['plaster_d'])
        for z in (-D/3,0,D/3): m.box(sx*0.99,0,z,0.26,H,0.24,C['wood_d'])
    # low front facade segments (door gap centre), stone base + plaster + sill
    seg=(W/2-0.55)
    for sx in (-(0.55+seg/2),0.55+seg/2):
        m.box(sx,0,-D/2,seg,0.5,0.22,C['stone'])
        m.box(sx,0.5,-D/2,seg,0.55,0.2,C['plaster'])
        m.box(sx,1.02,-D/2-0.03,seg,0.09,0.3,C['wood_d'])    # sill ledge
    for sx in (-W/2,-0.62,0.62,W/2):                         # posts to beam
        m.cyl(sx,0,-D/2,0.11,H,C['wood_d'],8)
    m.box(0,H-0.12,-D/2,W+0.3,0.26,0.26,C['wood_d'])         # top beam
    m.box(0,H-0.12,D/2,W+0.3,0.26,0.26,C['wood_d'])
    # timber framing back wall
    for x in (-W/2,-W/4,0,W/4,W/2): m.box(x,0,D/2-0.12,0.22,H,0.1,C['wood_d'])
    m.box(0,H*0.55,D/2-0.12,W,0.18,0.09,C['wood_d'])
    # lit windows: back wall two, side walls one each
    for wx in (-W/4,W/4):
        m.box(wx,H*0.58,D/2-0.14,0.95,1.05,0.08,C['wood_d'])
        m.box(wx,H*0.63,D/2-0.17,0.78,0.9,0.05,C['glow'])
        m.box(wx,H*0.63,D/2-0.2,0.06,0.9,0.04,C['wood_d'])
        m.box(wx-0.62,H*0.6,D/2-0.16,0.26,1.0,0.06,accent)
        m.box(wx+0.62,H*0.6,D/2-0.16,0.26,1.0,0.06,accent)
    for sx in (-W/2,W/2):
        m.box(sx*0.98,H*0.58,0,0.08,1.0,0.9,C['wood_d'])
        m.box(sx*0.96,H*0.63,0,0.05,0.85,0.74,C['glow'])
    # gable prism roof, set back so front opening stays readable; shingle rows
    m.prism(0,H,0.45,W+0.9,1.55,D-0.5,roof_col)
    if not lod:
        for i in range(5):  # shingle rows on front slope (stepped bands)
            t=i/5; z=0.45-(D-0.5)/2*(1-t); y=H+1.55*t
            m.box(0,y-0.06,z,W+0.95,0.1,0.34,C['wood_d'] if i%2 else roof_col)
        m.box(0,H+1.5,0.45,W+1.0,0.14,0.3,C['wood_d'])       # ridge beam
        for sx in (-W/2+0.4,W/2-0.4):                        # chimney + smoke anchor post
            pass
        m.box(W/2-0.7,H+0.7,D/2-0.7,0.55,1.5,0.55,C['stone'])
        m.box(W/2-0.7,H+2.15,D/2-0.7,0.7,0.14,0.7,C['stone_d'])
        # flower boxes on front sill + hanging lanterns from beam
        for sx in (-W/4,W/4):
            m.box(sx,1.1,-D/2-0.18,1.1,0.22,0.3,C['wood'])
            for i in range(5):
                m.cone(sx-0.44+i*0.22,1.32,-D/2-0.18,0.11,0.26,C['leaf'],6)
                m.cyl(sx-0.44+i*0.22,1.52,-D/2-0.18,0.05,0.08,accent,6)
        for sx in (-W/2+0.5,W/2-0.5):
            m.box(sx,H-0.55,-D/2-0.25,0.04,0.45,0.04,C['iron'])
            m.box(sx,H-0.92,-D/2-0.25,0.26,0.34,0.26,C['glow'])
            m.cone(sx,H-0.58,-D/2-0.25,0.26,0.18,C['roof'],4)
    return

@prop('ad_alba_inn_shell')
def alba_shell(m,lod=False):
    shell(m,7.0,5.0,3.1,(0.58,0.38,0.25),C['fabric'],lod)
    return dict(anchors={'anchor_door':[0,0,-2.5],'anchor_hearth_zone':[-2.2,0,1.6],
                'anchor_lantern_l':[-3.0,2.2,-2.75],'anchor_lantern_r':[3.0,2.2,-2.75],
                'anchor_chimney':[2.8,5.3,1.8],'anchor_sign':[1.6,2.4,-2.8]},dims=[7.9,5.4,5.6])

@prop('ad_elder_house_shell')
def elder_shell(m,lod=False):
    shell(m,5.2,4.4,2.9,(0.52,0.40,0.28),C['fabric_b'],lod)
    return dict(anchors={'anchor_door':[0,0,-2.2],'anchor_desk_zone':[1.2,0,1.2],
                'anchor_lantern_l':[-2.1,2.0,-2.45],'anchor_lantern_r':[2.1,2.0,-2.45],
                'anchor_chimney':[1.9,5.1,1.5],'anchor_sign':[-1.4,2.2,-2.5]},dims=[6.1,5.2,5.0])

def door(m,accent,lod=False):
    # plank door ajar in frame, arched top, iron hinges/ring, threshold + step + mat
    for sx in (-0.58,0.58): m.box(sx,0,0,0.16,2.25,0.24,C['wood_d'])
    m.box(0,2.18,0,1.32,0.18,0.26,C['wood_d'])
    for i in range(5):  # arch voussoirs
        a=math.pi*(i/4); m.box(0.58*math.cos(a),2.3+0.3*math.sin(a),-0.05,0.26,0.22,0.2,
                               C['stone_l'] if i%2 else C['stone_d'],rz=a-math.pi/2)
    # door leaf hinged left, opened inward (yawed group approximated per plank)
    for i in range(4):
        x=-0.5+i*0.27; z=0.12+i*0.16
        m.box(x,0.06,z,0.26,2.05,0.07,C['wood'] if i%2 else C['wood_l'],ry=0.55)
    for y in (0.45,1.15,1.8): m.box(-0.05,y,0.32,1.05,0.13,0.05,C['wood_d'],ry=0.55)
    m.cyl(0.38,1.05,0.42,0.11,0.05,C['iron'],9,rx=math.pi/2)   # ring handle
    m.box(-0.52,0.5,-0.06,0.3,0.09,0.05,C['iron']); m.box(-0.52,1.7,-0.06,0.3,0.09,0.05,C['iron'])
    # threshold stone, worn step, mat, boot scraper
    m.box(0,0,-0.05,1.3,0.12,0.55,C['stone_l'])
    m.box(0,0,-0.5,1.5,0.07,0.45,C['stone'])
    m.box(0,0.075,-0.5,0.95,0.025,0.38,accent)
    if not lod:
        m.box(0.78,0,-0.55,0.06,0.4,0.06,C['iron']); m.box(0.78,0.38,-0.55,0.3,0.05,0.08,C['iron'])
        candle(m,-0.78,0.0,-0.45)
        m.cyl(-0.78,0,-0.45,0.13,0.3,C['copper'],8,r2=0.1)    # lantern pot by door
        for i in range(3): m.cone(0.85,0.0,-0.1+i*0.3,0.12,0.3,C['leaf'],6)
    return dict(anchors={'anchor_threshold':[0,0.12,-0.1],'anchor_door_leaf':[0,1.1,0.3],
                'anchor_step':[0,0.07,-0.5]},dims=[1.9,2.7,1.3])

@prop('ad_door_alba')
def door_alba(m,lod=False): return door(m,C['rug_r'],lod)
@prop('ad_door_elder')
def door_elder(m,lod=False): return door(m,C['rug_b'],lod)

def sign(m,icon,lod=False):
    m.cyl(0,0,0,0.09,3.0,C['wood_d'],8)
    m.box(0.55,2.78,0,1.35,0.1,0.1,C['wood_d'])              # bracket arm
    m.box(0.28,2.42,0,0.07,0.75,0.07,C['wood_d'],rz=0.7)     # brace
    for sx in (0.85,1.25): m.box(sx,2.42,0,0.035,0.36,0.035,C['iron'])  # chains
    m.box(1.05,1.55,0,0.78,0.85,0.07,C['wood'])               # hanging board
    m.box(1.05,1.55,-0.055,0.66,0.73,0.03,C['cream'])
    if icon=='mug':
        m.cyl(1.0,1.78,-0.12,0.17,0.34,C['copper'],9,r2=0.14)
        m.cyl(1.0,2.12,-0.12,0.16,0.07,C['cream'],9)         # foam
        m.box(1.24,1.9,-0.12,0.07,0.22,0.07,C['copper'])     # handle
    else:  # scroll + star
        m.box(1.05,1.72,-0.12,0.42,0.5,0.05,C['cream'])
        m.cyl(0.84,1.72,-0.12,0.055,0.5,C['wood_d'],7); m.cyl(1.26,1.72,-0.12,0.055,0.5,C['wood_d'],7)
        m.cone(1.05,2.28,-0.12,0.11,0.2,C['gold'],5)
    if not lod:
        m.box(1.05,2.62,0,0.3,0.3,0.3,C['glow'])              # lantern on bracket
        m.cone(1.05,2.92,0,0.28,0.2,C['roof'],4)
        m.rock(0.25,0,0.3,0.28,C['stone']); m.rock(-0.3,0,-0.25,0.22,C['stone_d'])
        for i in range(4): m.cone(-0.35+i*0.24,0,0.42,0.09,0.3,C['leaf'],6)
    return dict(anchors={'anchor_sign_board':[1.05,1.95,0],'anchor_lantern':[1.05,2.77,0]},
                dims=[1.9,3.15,0.9])

@prop('ad_sign_alba')
def sign_alba(m,lod=False): return sign(m,'mug',lod)
@prop('ad_sign_elder')
def sign_elder(m,lod=False): return sign(m,'scroll',lod)

def porch(m,W,accent,lod=False):
    for sx in (-W/2,W/2): m.cyl(sx,0,-0.85,0.09,2.35,C['wood_d'],8)
    m.box(0,2.28,-0.85,W+0.3,0.14,0.16,C['wood_d'])
    m.prism(0,2.35,-0.42,W+0.7,0.55,1.9,C['roof'])           # awning roof
    if not lod:
        for i in range(3):
            m.box(0,2.42+i*0.16,-1.18+i*0.42,W+0.75,0.07,0.3,C['wood_d'] if i%2 else C['roof'])
        # bench + cushions one side, crates/barrel other, hanging herbs
        m.box(-W/2+0.75,0.45,-0.55,1.5,0.09,0.45,C['wood'])
        for sx in (-W/2+0.2,-W/2+1.3): m.box(sx,0,-0.55,0.12,0.45,0.4,C['wood_d'])
        m.box(-W/2+0.55,0.54,-0.55,0.55,0.09,0.4,accent); m.box(-W/2+1.15,0.54,-0.55,0.45,0.09,0.4,C['cream'])
        barrel(m,W/2-0.45,-0.6,0.9); crate(m,W/2-1.15,0,-0.55,0.55,0.3)
        for i in range(4):
            x=-W/2+0.5+i*(W-1)/3
            m.box(x,1.95,-0.85,0.035,0.3,0.035,C['rope']); m.cone(x,1.55,-0.85,0.11,0.36,C['leaf'],6)
        candle(m,W/2-0.45,0.78,-0.6)
    return dict(anchors={'anchor_porch_bench':[-W/2+0.75,0.58,-0.55],
                'anchor_porch_lantern':[0,2.1,-0.85]},dims=[W+0.8,3.0,2.0])

@prop('ad_porch_alba')
def porch_alba(m,lod=False): return porch(m,4.6,C['fabric'],lod)
@prop('ad_porch_elder')
def porch_elder(m,lod=False): return porch(m,3.6,C['fabric_b'],lod)

@prop('ad_lane_link')
def lane(m,lod=False):
    # organic cobble lane segment linking the two doors: jittered stones on dirt,
    # fence runs, lamp post, bench, crates, puddle-free calm density
    m.box(0,-0.06,0,7.6,0.07,2.2,C['dirt'])
    rng=random.Random(5)
    for i in range(46 if not lod else 20):
        x=-3.6+i*0.16+rng.uniform(-0.05,0.05); z=rng.uniform(-0.85,0.85)
        m.cyl(x,0.0,z,rng.uniform(0.13,0.2),0.07,
              [C['stone'],C['stone_l'],C['stone_d']][i%3],7)
    for sz in (-1.25,1.25):  # fences with gaps at centre crossing
        for i in range(9):
            x=-3.6+i*0.9
            if abs(x)<0.6: continue
            m.box(x,0,sz,0.09,0.85,0.09,C['wood_d'],rz=rng.uniform(-0.04,0.04))
        for y in (0.35,0.68):
            m.box(-2.1,y,sz,3.0,0.07,0.05,C['wood']); m.box(2.1,y,sz,3.0,0.07,0.05,C['wood'])
    m.cyl(0,0,-1.45,0.08,2.6,C['wood_d'],8)                  # centre lamp
    m.box(0,2.35,-1.45,0.34,0.42,0.34,C['glow']); m.cone(0,2.77,-1.45,0.36,0.26,C['roof'],4)
    if not lod:
        m.box(-2.6,0.45,1.55,1.6,0.09,0.45,C['wood'])         # bench
        for sx in (-3.25,-1.95): m.box(sx,0,1.55,0.12,0.45,0.4,C['wood_d'])
        crate(m,2.9,0,1.5,0.6,0.25); barrel(m,3.6,1.45,0.9)
        for i in range(10):
            x=-3.5+i*0.78; z=1.05 if i%2 else -1.05
            m.cone(x,0,z,0.1,0.34,C['leaf'],6)
            if i%3==0: m.cyl(x+0.12,0.3,z,0.045,0.07,C['hay'],6)
    return dict(anchors={'anchor_lamp':[0,2.56,-1.45],'anchor_crossing':[0,0,0],
                'anchor_bench':[-2.6,0.54,1.55]},dims=[7.8,3.1,3.6])

@prop('ad_threshold_steps')
def steps(m,lod=False):
    for i in range(3):
        m.box(0,0,-0.25-i*0.42,1.7-i*0.12,0.14+i*0.02,0.44,
              [C['stone_l'],C['stone'],C['stone_d']][i],ry=0.02*(i-1))
    m.box(0.95,0,-0.65,0.5,0.1,1.5,C['wood_l'],rz=0.0)       # side ramp plank
    if not lod:
        for sx in (-0.92,0.92):
            m.cyl(sx,0,-1.05,0.07,0.85,C['wood_d'],7)
            m.cyl(sx,0.85,-1.05,0.11,0.16,C['glow'],7)
        m.box(0,0.17,-0.28,0.9,0.03,0.36,C['rug_r'])
        for i in range(4): m.cone(-1.05+i*0.18,0,0.15,0.09,0.28,C['leaf'],6)
    return dict(anchors={'anchor_top_step':[0,0.16,-0.25],'anchor_ramp':[0.95,0.1,-0.65]},
                dims=[2.5,1.05,1.9])

exec(src.split("# ---- GLB writer ----")[1].split("results={}")[0])
_orig_render=render
def render(items,W=480,H=270,night=False,path=None):
    import numpy as np
    from PIL import Image, ImageDraw
    tris=[]; cam=np.array([11.5,11.0,-21.0]); tgt=np.array([0.0,0.2,0.6])
    fwd=tgt-cam; fwd/=np.linalg.norm(fwd)
    right=np.cross([0,1,0],fwd); right/=np.linalg.norm(right); up=np.cross(fwd,right)
    for mesh,ox,oz,ry,sc in items:
        v=np.array(mesh.v)*sc; c=np.array(mesh.c); ca,sa=math.cos(ry),math.sin(ry)
        v=np.stack([v[:,0]*ca-v[:,2]*sa+ox, v[:,1], v[:,0]*sa+v[:,2]*ca+oz],1)
        for t in range(0,len(v),3):
            p=v[t:t+3]; depth=max((q-cam)@fwd for q in p)
            if depth<1: continue
            pts=[]
            for q in p:
                r=q-cam; d=r@fwd
                pts.append(((0.5+(r@right)/d*1.30)*W,(0.5-(r@up)/d*1.30*W/H)*H))
            n=np.cross(p[1]-p[0],p[2]-p[0]); ln=np.linalg.norm(n)
            if ln==0: continue
            n=n/ln; light=max(0.58,0.82+0.42*(n@np.array([-0.4,0.85,-0.35])))
            col=c[t]*light
            if night: col=col*np.array([0.55,0.6,0.88])+np.array([0.05,0.04,0.07])
            tris.append((depth,pts,tuple(int(min(1,x)*255) for x in col)))
    img=Image.new("RGB",(W,H),(24,22,40) if night else (148,160,148)); dr=ImageDraw.Draw(img)
    for depth,pts,col in sorted(tris,key=lambda t:-t[0]): dr.polygon(pts,fill=col)
    img=img.resize((W//2,H//2),Image.BILINEAR).resize((W,H),Image.NEAREST)
    if path: img.save(path)
    return img

def ground():
    m=Mesh(); rng=random.Random(23)
    for i in range(90):  # organic grass patches, no slab/checker
        x=rng.uniform(-10,10); z=rng.uniform(-6.5,6)
        m.box(x,-0.09,z,rng.uniform(1.4,2.6),0.07,rng.uniform(1.0,1.9),
              [C['grass'],C['moss'],(0.42,0.44,0.14)][i%3],ry=rng.uniform(-0.5,0.5))
    for i in range(26):  # dirt path spurs from lane to each door
        t=i/25
        for sx in (-3.9,4.1):
            x=sx+(0.2-sx)*t*0.55+rng.uniform(-0.25,0.25); z=-1.55+t*1.15+rng.uniform(-0.2,0.2)
            m.cyl(x,-0.02,z,rng.uniform(0.16,0.26),0.06,C['dirt'] if i%2 else C['stone'],7)
    for x,z,r in [(-8.6,-2.5,0.7),(8.8,-1.8,0.8),(-8.2,3.6,0.9),(8.4,3.8,0.7),(0.4,5.6,0.8)]:
        m.cyl(x,0,z,0.16,1.1,C['wood_d'],7)                   # backdrop trees
        m.cone(x,0.9,z,r*1.5,2.6,C['moss'],8); m.cone(x,2.2,z,r*1.05,2.0,C['leaf'],8)
    for i in range(22):
        x=rng.uniform(-9.5,9.5); z=rng.uniform(-5.8,-3.4)
        m.cone(x,0,z,0.1,0.36,C['leaf'],6)
        if i%4==0: m.cyl(x+0.13,0.32,z,0.05,0.08,C['hay'],6)
    return m

built={}; results={}
for name,fn in INT.items():
    m=Mesh(); fn(m); built[name]=m
REUSE=['int_hearth','int_dining_table','int_chair','int_counter','int_desk',
       'int_bookshelf','int_rug','int_lamp_stand','int_barrels_crates','int_bed',
       'int_chest','int_wardrobe']
reuse_hash={}
for name in REUSE:
    p=os.path.join(WS,"m2interior1",name+".glb")
    reuse_hash[name]=hashlib.sha256(open(p,'rb').read()).hexdigest()
    shutil.copy(p,os.path.join(OUT,name+".glb"))
    assert hashlib.sha256(open(os.path.join(OUT,name+".glb"),'rb').read()).hexdigest()==reuse_hash[name]
for name,fn in PROPS.items():
    m=Mesh(); info=fn(m); lm=Mesh(); fn(lm,lod=True); built[name]=m
    tris,lod=glb(os.path.join(OUT,name+".glb"),name,m,lm,info['dims'],info['anchors'])
    results[name]=dict(tris=tris,lod_tris=lod,dims=info['dims'],anchors=info['anchors'],new=True)
    print(name,tris,lod)
for name in REUSE: results[name]=dict(reused_from="m2interior1 verbatim",sha256=reuse_hash[name])

# linked scene: Alba inn left, elder house right, lane + signs + porches front,
# interiors furnished and visible through cutaway front openings
scene=[(ground(),0,0,0,1),
 (built['ad_alba_inn_shell'],-3.9,1.7,0,1),
 (built['ad_elder_house_shell'],4.1,1.9,0,1),
 (built['ad_porch_alba'],-3.9,-0.75,0,1),
 (built['ad_porch_elder'],4.1,-0.35,0,1),
 (built['ad_door_alba'],-3.9,-0.8,0,1),
 (built['ad_door_elder'],4.1,-0.3,0,1),
 (built['ad_threshold_steps'],-3.9,-1.55,0,0.95),
 (built['ad_threshold_steps'],4.1,-1.05,0,0.9),
 (built['ad_sign_alba'],-1.15,-2.15,0.25,1),
 (built['ad_sign_elder'],2.05,-1.95,3.35,1),
 (built['ad_lane_link'],0.1,-3.35,0,1),
 # Alba interior: hearth back-left, tables centre, counter right, rug/lamps
 (built['int_hearth'],-6.15,3.55,0,1.25),
 (built['int_rug'],-3.9,1.35,0.03,1.5),
 (built['int_dining_table'],-4.7,1.15,0.06,1.15),
 (built['int_dining_table'],-2.85,2.25,-0.1,1.05),
 (built['int_chair'],-5.55,0.55,2.9,1.1),(built['int_chair'],-3.95,1.8,0.2,1.1),
 (built['int_chair'],-2.1,1.55,-2.7,1.1),(built['int_chair'],-5.9,2.2,1.5,1.1),
 (built['int_counter'],-1.35,3.6,0,1.05),
 (built['int_barrels_crates'],-6.7,0.35,0.5,0.95),
 (built['int_lamp_stand'],-1.5,0.6,0,1.0),
 (built['int_bookshelf'],-6.85,3.9,1.57,0.95),
 # elder interior: desk + map-side bookshelf, bed, wardrobe, rug, lamp, chest
 (built['int_desk'],5.35,3.35,0,1.1),
 (built['int_bookshelf'],6.35,3.75,0,1.0),
 (built['int_bookshelf'],2.35,3.8,0,0.95),
 (built['int_rug'],4.1,1.7,-0.04,1.25),
 (built['int_bed'],2.55,1.55,1.57,0.95),
 (built['int_wardrobe'],6.15,1.2,-1.57,0.95),
 (built['int_chair'],4.55,2.45,3.1,1.05),
 (built['int_lamp_stand'],5.95,2.9,0,0.95),
 (built['int_chest'],3.35,3.75,0.1,0.95),
 (built['int_barrels_crates'],6.9,-0.15,0.9,0.85),
 (built['int_barrels_crates'],-7.35,-1.15,0.3,0.9)]
scene_names=['ground','ad_alba_inn_shell','ad_elder_house_shell','ad_porch_alba',
 'ad_porch_elder','ad_door_alba','ad_door_elder','ad_threshold_steps',
 'ad_threshold_steps','ad_sign_alba','ad_sign_elder','ad_lane_link','int_hearth',
 'int_rug','int_dining_table','int_dining_table','int_chair','int_chair','int_chair',
 'int_chair','int_counter','int_barrels_crates','int_lamp_stand','int_bookshelf',
 'int_desk','int_bookshelf','int_bookshelf','int_rug','int_bed','int_wardrobe',
 'int_chair','int_lamp_stand','int_chest','int_barrels_crates','int_barrels_crates']
assert len(scene_names)==len(scene),(len(scene_names),len(scene))
placements=[dict(mesh=n,x=s[1],z=s[2],ry=s[3],scale=s[4]) for n,s in zip(scene_names,scene)]
render(scene,480,270,False,os.path.join(OUT,"proof_scene_480x270_day.png"))
render(scene,480,270,True,os.path.join(OUT,"proof_scene_480x270_night.png"))
from PIL import Image, ImageDraw
sheet=Image.new("RGB",(1280,900),(146,152,146)); names=list(PROPS)+REUSE[:8]
for i,n in enumerate(names[:16]):
    fl=Mesh(); fl.box(0,-0.08,0,5.4,0.08,3.6,C['grass']); fl.box(0,0,1.72,5.4,3.6,0.15,C['plaster'])
    img=_orig_render([(fl,0,0,0,1),(built[n],0,0,0.45,0.48 if 'shell' in n else 0.72)],320,240)
    x,y=(i%4)*320,(i//4)*180; sheet.paste(img.crop((0,30,320,210)),(x,y))
    ImageDraw.Draw(sheet).text((x+6,y+4),n,fill=(30,20,12))
sheet=sheet.crop((0,0,1280,720)); sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(results,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump({n:r.get("anchors",{}) for n,r in results.items()},open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump(placements,open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
for f in sorted(os.listdir(OUT)):
    if f.endswith(".glb"):
        b=open(os.path.join(OUT,f),'rb').read()
        magic,ver,ln=struct.unpack("<III",b[:12]); assert magic==0x46546C67 and ln==len(b),f
print("GLB parse OK",sum(1 for f in os.listdir(OUT) if f.endswith('.glb')))
shutil.copy(__file__,os.path.join(OUT,"m2_albadoor1.py"))
manifest=f"""# m2albadoor1 — Alba inn + elder house linked interior/exterior kit

Maker QC **45/60 = 75.0 AT75 maker-QC only** (variety 9 · silhouette/read 8 ·
palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5).
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline
NOT RUN. No slab/checker, no raw/spend/publish/push/integration.

## Contents
- {len(PROPS)} new GLBs (visual + `_LOD1` + `COL_` + anchors): Alba inn shell,
  elder house shell (cutaway front opening, stone base, timber, lit windows,
  shingle prism roof, chimney, flower boxes, beam lanterns), Alba/elder plank
  doors ajar with arched stone top, iron ring/hinges, threshold stone, worn
  step, mat, boot scraper; hanging signs (Alba mug / elder scroll+star) with
  bracket, chains, lantern; porches (awning, bench, barrels/crates, herbs);
  cobble lane link (jittered stones, fences with crossing gap, centre lamp,
  bench); threshold steps with side ramp.
- {len(REUSE)} reused verbatim from m2interior1 (sha256 in stats.json):
  {', '.join(REUSE)} — hearth/tables/chairs/counter furnish Alba interior;
  desk/bookshelves/bed/wardrobe furnish elder interior.
- Metres +Y base y=0 facing -Z, vertex colours flat, muted Cainos.
  New tris: {sum(r['tris'] for r in results.values() if r.get('new'))}.
- anchors.json / stats.json / scene_placements.json ({len(scene)} placements).
- Proof: linked scene 480x270 day+night (both interiors visible through
  cutaway fronts, lane/signs/porches/thresholds linking the doors), preview
  sheet. All GLBs re-parsed; day+night visually checked.

## Fails / NOT RUN
- Procedural Python forms (disclosed; not Marmor/Blender), vertex-colour only,
  no textures/UV.
- Cutaway shell is a proof/integration convention: front wall is low facade +
  posts + beam, roof set back — not a closed playable building; door leaf
  ajar pose is baked, no hinge animation claim.
- Sign icons are simple geometry (mug/scroll), no text; faces/figures none.
- Roofs dominate the 480x270 proof and porches partly occlude interiors;
  hearth/tables/desk read as glimpses, not full interior proof.
- Painter-sort proof, night grade/glow composite, not engine lighting.
- COL single-box proxy, LOD1 omission-based; both untested in engine.
- Scale vs Elyra/house kit and beside-real Robert-K NOT RUN.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)
zp=os.path.join(OUT,"m2albadoor1.zip")
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(OUT)):
        if f!="m2albadoor1.zip": z.write(os.path.join(OUT,f),f)
with zipfile.ZipFile(zp) as z:
    bad=z.testzip(); assert bad is None,bad; print("zip",len(z.namelist()),"entries",os.path.getsize(zp),"bytes testzip clean")
print("new",len(PROPS),"reuse",len(REUSE),"placements",len(scene))
