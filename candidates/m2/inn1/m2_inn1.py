#!/usr/bin/env python3
"""M2 inn interior — Robert-K 3D pixel, muted Cainos, vertex colours, dense furnished.
New inn meshes + labelled verbatim reuse of m2interior1 GLBs (hearth/table/chair/bed/
counter/barrels/rug/lamp/bookshelf). Python low-poly, metres +Y base y=0 facing -Z.
Candidate only; Robert-K/in-engine NOT RUN, proof local software raster 480x270."""
import json, math, os, random, shutil, zipfile
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT=os.path.join(WS,"m2inn1"); os.makedirs(OUT,exist_ok=True)
src=open(os.path.join(WS,"m2_interior1.py")).read()
exec(src.split("PROPS={}")[0].split('OUT = os.path.join')[0]+'OUT=os.path.join(WS,"m2inn1")\n'+src.split("random.seed(11)")[1].split("PROPS={}")[0].join(["random.seed(23)\n",""]) if False else src.split("PROPS={}")[0])
# above exec sets OUT to m2interior1; restore
OUT=os.path.join(WS,"m2inn1"); random.seed(23)
PROPS={}
def prop(name):
    def deco(fn): PROPS[name]=fn; return fn
    return deco
exec(src.split("PROPS={}")[1].split("def room():")[0].split("def prop(name):")[1].split("return deco\n",1)[1])
INT=dict(PROPS); PROPS.clear()
# ---- new inn props ----
@prop('inn_bar_counter')
def bar(m,lod=False):
    m.box(0,1.02,0,3.4,0.1,0.85,C['wood_l'])
    m.box(0,0,0.1,3.25,1.02,0.62,C['wood'])
    for i in range(7): m.box(-1.38+i*0.46,0.14,-0.23,0.38,0.74,0.05,C['wood_d'] if i%2 else C['wood_l'])
    m.box(0,0.16,-0.42,3.2,0.07,0.07,C['copper'])  # foot rail
    if not lod:
        for i in range(6):
            x=-1.35+i*0.54; m.cyl(x,1.12,-0.18,0.06,0.13,C['ceramic'] if i%2 else C['copper'],7)
            m.cyl(x,1.25,-0.18,0.055,0.03,C['cream'],7)
        jars(m,-0.5,1.12,0.18,4); candle(m,1.45,1.12,0.1)
        m.box(0.85,1.12,0.15,0.55,0.16,0.4,C['hay'])  # bread board pile
        for sx in (-1.25,-0.45,0.35,1.15):  # stools
            m.cyl(sx,0.62,-0.85,0.26,0.08,C['wood'],9); m.cyl(sx,0,-0.85,0.08,0.62,C['wood_d'],7)
            m.cyl(sx,0.16,-0.85,0.2,0.05,C['wood_d'],8)
    return dict(anchors={'anchor_bar_top':[0,1.12,0],'anchor_candle':[1.45,1.35,0.1]},dims=[3.45,1.4,1.7])
@prop('inn_tap_kegs')
def kegs(m,lod=False):
    m.box(0,0,0.25,2.6,0.18,0.7,C['wood_d']); m.box(0,1.55,0.35,2.6,0.14,0.5,C['wood'])
    for sx in (-1.2,1.2): m.box(sx,0,0.3,0.14,1.65,0.55,C['wood_d'])
    for i in range(3):
        x=-0.82+i*0.82; barrel(m,x,0.1,1.05)
        m.cyl(x,0.42,-0.28,0.045,0.22,C['copper'],6,rx=math.pi/2)  # tap
        m.box(x,0.62,-0.36,0.05,0.18,0.05,C['wood_d'])
    if not lod:
        jars(m,-1.05,1.69,0.3,5); books_row(m,0.35,1.69,0.35,5,0.07)
        for i in range(4): m.cyl(-0.9+i*0.6,0.18,-0.35,0.09,0.16,C['copper'],7)
    return dict(anchors={'anchor_tap_mid':[0,0.45,-0.35]},dims=[2.65,2.05,1.1])
@prop('inn_round_table')
def rtable(m,lod=False):
    m.cyl(0,0.72,0,0.72,0.09,C['wood_l'],11); m.cyl(0,0.12,0,0.14,0.62,C['wood_d'],8)
    m.cyl(0,0,0,0.42,0.12,C['wood_d'],9)
    if not lod:
        for a in (0.4,2.4,4.4):
            x,z=0.42*math.cos(a),0.42*math.sin(a)
            m.cyl(x,0.81,z,0.13,0.03,C['ceramic'],8); m.cyl(x*1.25,0.81,z*1.25,0.05,0.12,C['copper'],6)
        candle(m,0,0.81,0); m.cyl(0.22,0.81,-0.3,0.13,0.08,C['hay'],7)
        for a in (1.2,3.6,5.6):  # stools around
            x,z=1.0*math.cos(a),1.0*math.sin(a)
            m.cyl(x,0.46,z,0.23,0.07,C['wood'],8); m.cyl(x,0,z,0.07,0.46,C['wood_d'],7)
    return dict(anchors={'anchor_tabletop':[0,0.82,0],'anchor_candle':[0,1.05,0]},dims=[2.5,1.1,2.5])
@prop('inn_bench')
def bench(m,lod=False):
    m.box(0,0.46,0,1.9,0.09,0.45,C['wood'])
    for sx in (-0.8,0.8): m.box(sx,0,0,0.12,0.46,0.42,C['wood_d'])
    m.box(0,0.92,0.24,1.9,0.14,0.07,C['wood_l']); m.box(0,0.68,0.24,1.9,0.11,0.06,C['wood'])
    for sx in (-0.85,0.85): m.box(sx,0.5,0.24,0.1,0.55,0.08,C['wood_d'])
    if not lod:
        for i in range(3): m.box(-0.6+i*0.6,0.55,0,0.5,0.07,0.38,[C['fabric'],C['fabric_b'],C['fabric_g']][i])
        m.box(0.75,0.55,-0.05,0.4,0.12,0.3,C['cream'],ry=0.3)
    return dict(anchors={'anchor_seat':[0,0.58,0]},dims=[1.95,1.05,0.6])
@prop('inn_bunk_bed')
def bunk(m,lod=False):
    for sx,sz in [(-0.55,-1.05),(0.55,-1.05),(-0.55,1.05),(0.55,1.05)]:
        m.box(sx,0,sz,0.12,2.05,0.12,C['wood_d'])
    for lvl,blank in [(0.32,C['fabric_g']),(1.32,C['fabric'])]:
        m.box(0,lvl,0,1.2,0.14,2.2,C['wood']); m.box(0,lvl+0.14,0,1.08,0.16,2.05,C['cream'])
        m.box(0,lvl+0.26,0.4,1.1,0.12,1.3,blank); m.box(0,lvl+0.3,-0.8,0.7,0.15,0.4,C['white'])
    m.box(0.58,1.62,0,0.06,0.12,2.1,C['wood_l'])  # guard rail
    for i in range(4): m.box(0.68,0.25+i*0.42,1.05,0.42,0.06,0.08,C['wood_l'])  # ladder rungs
    if not lod:
        crate(m,-0.95,0,-0.7,0.45,0.3); candle(m,-0.95,0.45,-0.7)
        m.box(0,2.05,-1.05,1.25,0.1,0.14,C['wood_d'])
    return dict(anchors={'anchor_sleep_low':[0,0.65,-0.6],'anchor_sleep_high':[0,1.65,-0.6]},dims=[1.9,2.15,2.3])
@prop('inn_booth')
def booth(m,lod=False):
    for sx in (-1.05,1.05): m.box(sx,0,0,0.12,1.55,1.5,C['wood'])
    m.box(0,1.5,0,2.25,0.12,1.55,C['wood_d'])
    m.box(0,0,0.68,2.1,1.5,0.1,C['wood_d'])
    m.box(0,0.72,0,1.35,0.08,0.85,C['wood_l'])
    for sx in (-0.55,0.55): m.box(sx,0,0,0.1,0.72,0.7,C['wood_d'])
    for sz in (-0.55,0.55):
        m.box(0,0.45,sz,1.9,0.09,0.4,C['wood']); m.box(0,0,sz,1.8,0.45,0.34,C['wood_d'])
    if not lod:
        for px,pz in [(-0.4,-0.2),(0.4,0.2)]:
            m.cyl(px,0.8,pz,0.12,0.03,C['ceramic'],8); m.cyl(px+0.22,0.8,pz,0.05,0.11,C['copper'],6)
        candle(m,0,0.8,0); m.box(0,1.15,0.6,0.7,0.45,0.05,C['fabric'])
    return dict(anchors={'anchor_tabletop':[0,0.82,0]},dims=[2.3,1.65,1.6])
@prop('inn_bottle_shelf')
def bshelf(m,lod=False):
    m.box(0,0,0.18,2.2,2.3,0.08,C['wood_d'])
    for sx in (-1.05,1.05): m.box(sx,0,0,0.1,2.3,0.42,C['wood_d'])
    for yy in (0.25,0.95,1.65,2.25): m.box(0,yy,0,2.2,0.08,0.42,C['wood'])
    cols=[C['fabric_g'],C['copper'],C['fabric'],C['ceramic'],C['gold'],C['fabric_b']]
    for row,yy in enumerate((0.33,1.03,1.73)):
        n=8 if not lod else 5
        for i in range(n):
            x=-0.92+i*(1.84/max(n-1,1)); h=0.42+0.1*((i+row)%3)/2
            m.cyl(x,yy,-0.02,0.085,h,cols[(i+row)%6],7,r2=0.05)
            m.cyl(x,yy+h,-0.02,0.03,0.12,cols[(i+row)%6],6)
    return dict(anchors={},dims=[2.25,2.35,0.5])
@prop('inn_menu_board')
def menu(m,lod=False):
    for sx in (-0.55,0.55): m.box(sx,0,0,0.09,1.9,0.09,C['wood_d'])
    m.box(0,0.65,0,1.3,1.25,0.07,C['wood_d']); m.box(0,0.72,-0.05,1.12,1.08,0.04,C['cream'])
    m.box(0,1.62,-0.09,0.8,0.14,0.03,C['fabric'])
    if not lod:
        for i in range(5): m.box(-0.12,1.38-i*0.17,-0.09,0.72-0.1*(i%3),0.05,0.02,C['wood_d'])
        candle(m,0.75,0,-0.25); m.cyl(-0.8,0,-0.2,0.16,0.3,C['copper'],7)
    return dict(anchors={'anchor_board':[0,1.25,-0.08]},dims=[1.7,1.95,0.55])
@prop('inn_coat_rack')
def rack(m,lod=False):
    m.cyl(0,0,0,0.34,0.09,C['wood_d'],9); m.box(0,0.09,0,0.1,1.85,0.1,C['wood_d'])
    for i in range(4):
        a=i*math.pi/2+0.4; x,z=0.32*math.cos(a),0.32*math.sin(a)
        m.box(x/2,1.72,z/2,0.55,0.06,0.06,C['wood'],ry=-a)
        if not lod and i<3:
            m.box(x,0.95,z,0.42,0.85,0.16,[C['fabric'],C['fabric_b'],C['fabric_g']][i],ry=-a)
            m.cone(x,1.82,z,0.2,0.16,C['hay'] if i==1 else C['wood_d'],8)
    return dict(anchors={},dims=[1.1,2.0,1.1])
@prop('inn_stage')
def stage(m,lod=False):
    m.box(0,0,0,2.6,0.32,1.7,C['wood'])
    for i in range(4): m.box(0,0.32,-0.62+i*0.42,2.55,0.025,0.05,C['wood_d'])
    m.box(-1.05,0.32,-0.55,0.5,0.16,0.5,C['wood_d'])  # step block
    if not lod:
        m.cyl(0.55,0.35,0.25,0.3,0.55,C['copper'],9,r2=0.24)  # drum
        m.cyl(0.55,0.9,0.25,0.29,0.04,C['cream'],9)
        m.box(-0.45,0.35,0.3,0.16,0.85,0.3,C['wood_l'],rz=0.35)  # lute body lean
        m.cyl(-0.45,0.5,0.3,0.17,0.1,C['wood'],8,rx=1.1)
        m.box(0.05,0.35,-0.45,0.45,0.5,0.45,C['fabric'])  # stool cushion block
        candle(m,1.1,0.35,-0.6); candle(m,-1.1,0.35,0.6)
    return dict(anchors={'anchor_stage':[0,0.35,0]},dims=[2.65,1.0,1.75])
@prop('inn_door')
def door(m,lod=False):
    m.box(0,0,0.1,1.5,2.5,0.14,C['plaster_d'])
    for sx in (-0.62,0.62): m.box(sx,0,-0.02,0.16,2.35,0.18,C['wood_d'])
    m.box(0,2.3,-0.02,1.45,0.18,0.18,C['wood_d'])
    m.box(-0.28,0,-0.06,0.55,2.25,0.08,C['wood']); m.box(0.3,0,-0.14,0.55,2.25,0.08,C['wood_l'],ry=-0.5)
    for yy in (0.4,1.15,1.9): m.box(-0.28,yy,-0.12,0.55,0.1,0.04,C['iron'])
    m.cyl(-0.08,1.1,-0.16,0.05,0.06,C['gold'],6,rx=math.pi/2)
    m.box(0,2.52,-0.05,0.9,0.34,0.06,C['fabric']); m.box(0,2.6,-0.1,0.55,0.18,0.03,C['gold'])
    if not lod:
        m.box(0,0,-0.55,1.5,0.06,0.8,C['rug_b']); candle(m,0.85,0,-0.3)
    return dict(anchors={'anchor_door':[0,1.1,-0.1],'anchor_sign':[0,2.65,-0.08]},dims=[1.9,2.9,1.0])
# GLB writer + renderer from interior script
exec(src.split("# ---- GLB writer ----")[1].split("results={}")[0])
def room():
    m=Mesh()
    for i in range(16):
        z=-3.75+i*0.5
        m.box(0,-0.1,z,10.4,0.1,0.48,C['wood_l'] if i%2 else (0.60,0.46,0.31))
        for j in range(5): m.box(-4+j*2.0+(i%2)*0.8,0.002,z,0.04,0.012,0.46,C['wood_d'])
    m.box(0,0,4.05,10.4,3.7,0.22,C['plaster']); m.box(0,0,3.92,10.4,0.6,0.06,C['stone'])
    for x in (-5,-2.5,0,2.5,5): m.box(x,0,3.9,0.22,3.7,0.1,C['wood_d'])
    m.box(0,3.45,3.9,10.4,0.24,0.1,C['wood_d']); m.box(0,1.7,3.9,10.4,0.16,0.08,C['wood_d'])
    for wx in (-3.75,3.75):
        m.box(wx,1.95,3.88,1.2,1.3,0.08,C['wood_d']); m.box(wx,2.02,3.84,1.0,1.12,0.05,C['glow'])
        m.box(wx,2.02,3.8,0.07,1.12,0.04,C['wood_d']); m.box(wx,2.55,3.8,1.0,0.07,0.04,C['wood_d'])
        m.box(wx-0.76,1.98,3.82,0.3,1.25,0.06,C['fabric']); m.box(wx+0.76,1.98,3.82,0.3,1.25,0.06,C['fabric'])
    m.box(-5.25,0,0,0.22,3.7,8.2,C['plaster_d'])
    for z in (-3,-1,1,3): m.box(-5.1,0,z,0.1,3.7,0.22,C['wood_d'])
    m.box(-5.1,3.45,0,0.1,0.24,8.2,C['wood_d'])
    for x in (-3.2,0,3.2): m.box(x,3.62,1.8,0.2,0.18,4.4,C['wood_d'])
    for x,z in [(-3.2,0.2),(0,1.4),(3.2,0.4)]:
        m.box(x,2.95,z,0.04,0.62,0.04,C['iron']); m.box(x,2.6,z,0.32,0.38,0.32,C['glow'])
        m.cone(x,2.98,z,0.32,0.22,C['roof'],4)
    return m
built={}; results={}
for name,fn in INT.items():
    m=Mesh(); fn(m); built[name]=m
REUSE=['int_hearth','int_dining_table','int_chair','int_bed','int_barrels_crates','int_rug','int_lamp_stand','int_bookshelf','int_chest']
for name in REUSE:
    shutil.copy(os.path.join(WS,"m2interior1",name+".glb"),os.path.join(OUT,name+".glb"))
for name,fn in PROPS.items():
    m=Mesh(); info=fn(m); lm=Mesh(); fn(lm,lod=True); built[name]=m
    tris,lod=glb(os.path.join(OUT,name+".glb"),name,m,lm,info['dims'],info['anchors'])
    results[name]=dict(tris=tris,lod_tris=lod,dims=info['dims'],anchors=info['anchors'],new=True)
    print(name,tris,lod)
for name in REUSE: results[name]=dict(reused_from="m2interior1 verbatim")
_orig_render=render
def render(items,W=480,H=270,night=False,path=None):
    # same painter, wider inn-hall framing: monkeypatch via scaled items is messy,
    # so re-implement projection with farther camera
    import numpy as np
    from PIL import Image, ImageDraw
    tris=[]; cam=np.array([8.8,8.2,-13.2]); tgt=np.array([-0.3,0.1,0.7])
    fwd=tgt-cam; fwd/=np.linalg.norm(fwd)
    right=np.cross([0,1,0],fwd); right/=np.linalg.norm(right); up=np.cross(fwd,right)
    for mesh,ox,oz,ry,sc in items:
        v=np.array(mesh.v)*sc; c=np.array(mesh.c); ca,sa=math.cos(ry),math.sin(ry)
        v=np.stack([v[:,0]*ca-v[:,2]*sa+ox, v[:,1], v[:,0]*sa+v[:,2]*ca+oz],1)
        for t in range(0,len(v),3):
            p=v[t:t+3]; rel=p.mean(0)-cam; depth=rel@fwd
            if depth<1: continue
            pts=[]
            for q in p:
                r=q-cam; d=r@fwd
                pts.append(((0.5+(r@right)/d*1.25)*W,(0.5-(r@up)/d*1.25*W/H)*H))
            n=np.cross(p[1]-p[0],p[2]-p[0]); ln=np.linalg.norm(n)
            if ln==0: continue
            n=n/ln; light=max(0.58,0.82+0.42*(n@np.array([-0.4,0.85,-0.35])))
            col=c[t]*light
            if night: col=col*np.array([0.58,0.62,0.85])+np.array([0.03,0.03,0.06])
            tris.append((depth,pts,tuple(int(min(1,x)*255) for x in col)))
    img=Image.new("RGB",(W,H),(26,24,38) if night else (150,158,150)); dr=ImageDraw.Draw(img)
    for depth,pts,col in sorted(tris,key=lambda t:-t[0]): dr.polygon(pts,fill=col)
    img=img.resize((W//2,H//2),Image.BILINEAR).resize((W,H),Image.NEAREST)
    if path: img.save(path)
    return img
scene=[(room(),0,0,0,1),
 (built['int_hearth'],-2.9,3.3,0,1.05),(built['inn_tap_kegs'],0.9,3.55,0,1),
 (built['inn_bottle_shelf'],3.35,3.7,0,1),(built['inn_bar_counter'],2.1,2.0,0,1.05),
 (built['int_rug'],-1.6,0.1,0.05,1.25),(built['int_dining_table'],-1.6,0.1,0.05,1.1),
 (built['inn_bench'],-1.6,1.05,3.14,1.05),(built['int_chair'],-2.5,-0.8,3.0,1.05),(built['int_chair'],-0.7,-0.85,3.3,1.05),
 (built['inn_round_table'],0.75,-1.2,0.4,1.1),(built['inn_round_table'],-3.6,-1.9,1.1,1.0),
 (built['inn_round_table'],2.6,-2.9,2.0,1.0),(built['inn_booth'],-4.3,1.1,1.57,1.0),
 (built['inn_stage'],-3.7,-3.5,0.25,1.0),(built['inn_bunk_bed'],4.35,-1.4,1.57,1.0),
 (built['int_bed'],4.5,1.0,1.57,0.95),(built['int_barrels_crates'],4.5,-3.5,0.5,1.0),
 (built['inn_door'],-0.55,3.85,0,0.95),(built['inn_menu_board'],-1.7,3.3,-0.2,0.95),
 (built['inn_coat_rack'],-4.6,3.2,0.4,1.0),(built['int_lamp_stand'],0.1,1.1,0,0.95),
 (built['int_bookshelf'],-4.85,2.6,1.57,0.95),(built['int_chest'],3.1,-3.7,0.15,1.0),
 (built['int_rug'],1.9,-2.4,0.3,0.9),(built['inn_bench'],0.6,-3.6,0,1.0),
 (built['int_barrels_crates'],-4.7,-3.6,1.0,0.85),(built['int_chair'],1.8,-0.4,2.6,1.05),
 (built['int_chair'],-0.2,-2.9,0.4,1.05),(built['inn_bench'],-2.9,-3.7,0.1,0.95),(built['int_rug'],-0.6,-2.2,0.15,1.1),(built['inn_round_table'],-1.9,-3.1,0.7,1.05),(built['int_dining_table'],1.4,0.7,-0.3,1.0),(built['int_chair'],0.7,0.1,2.9,1.05),(built['inn_bench'],1.5,1.55,3.0,1.0)]
render(scene,480,270,False,os.path.join(OUT,"proof_scene_480x270_day.png"))
render(scene,480,270,True,os.path.join(OUT,"proof_scene_480x270_night.png"))
sheet=Image.new("RGB",(1280,720),(146,152,146)); names=list(PROPS)+REUSE[:5]
for i,n in enumerate(names):
    fl=Mesh(); fl.box(0,-0.08,0,3.6,0.08,2.8,C['wood_l']); fl.box(0,0,1.32,3.6,2.8,0.15,C['plaster'])
    img=_orig_render([(fl,0,0,0,1),(built[n],0,0,0.45,1.15)],320,240)
    x,y=(i%4)*320,(i//4)*180; sheet.paste(img.crop((0,30,320,210)),(x,y))
    ImageDraw.Draw(sheet).text((x+6,y+4),n,fill=(30,20,12))
sheet.save(os.path.join(OUT,"preview_sheet.png"))
json.dump(results,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump({n:r.get("anchors",{}) for n,r in results.items()},open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump([dict(mesh=s[0].__class__.__name__,x=s[1],z=s[2],ry=s[3],scale=s[4]) for s in scene],open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
shutil.copy(__file__,os.path.join(OUT,"m2_inn1.py"))
print("new",len(PROPS),"reuse",len(REUSE),"placements",len(scene))
