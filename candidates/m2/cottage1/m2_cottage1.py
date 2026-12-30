#!/usr/bin/env python3
"""M2 cottage interior — Robert-K 3D pixel, muted Cainos, vertex colours, dense furnished.
New inn meshes + labelled verbatim reuse of m2interior1 GLBs (hearth/table/chair/bed/
counter/barrels/rug/lamp/bookshelf). Python low-poly, metres +Y base y=0 facing -Z.
Candidate only; Robert-K/in-engine NOT RUN, proof local software raster 480x270."""
import json, math, os, random, shutil, zipfile
WS=os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT=os.path.join(WS,"m2cottage1"); os.makedirs(OUT,exist_ok=True)
src=open(os.path.join(WS,"m2_interior1.py")).read()
exec(src.split("PROPS={}")[0].split('OUT = os.path.join')[0]+'OUT=os.path.join(WS,"m2cottage1")\n'+src.split("random.seed(11)")[1].split("PROPS={}")[0].join(["random.seed(23)\n",""]) if False else src.split("PROPS={}")[0])
# above exec sets OUT to m2interior1; restore
OUT=os.path.join(WS,"m2cottage1"); random.seed(23)
PROPS={}
def prop(name):
    def deco(fn): PROPS[name]=fn; return fn
    return deco
exec(src.split("PROPS={}")[1].split("def room():")[0].split("def prop(name):")[1].split("return deco\n",1)[1])
INT=dict(PROPS); PROPS.clear()

# ---- new cottage props ----
def herb_bundle(m,x,y,z,col):
    m.cyl(x,y,z,0.02,0.28,C['rope'],5)
    m.cone(x,y-0.42,z,0.13,0.42,col,7)
    m.cyl(x,y-0.08,z,0.05,0.07,C['fabric'],6)
@prop('cot_herb_rack')
def herb_rack(m,lod=False):
    for sx in (-1.05,1.05): m.box(sx,0,0,0.1,2.25,0.1,C['wood_d'])
    for yy in (2.12,1.45,0.78): m.box(0,yy,0,2.25,0.08,0.09,C['wood'])
    cols=[C['leaf'],C['moss'],C['fabric_g'],C['hay'],C['fabric']]
    if not lod:
        for row,yy in enumerate((2.08,1.41,0.74)):
            for i in range(6): herb_bundle(m,-0.9+i*0.36,yy,-0.05,cols[(i+row)%5])
        for i in range(4):
            m.cyl(-0.75+i*0.5,0,-0.15,0.16,0.26,C['copper'],8,r2=0.12)
            m.rock(-0.75+i*0.5,0.24,-0.15,0.18,C['leaf'])
    return dict(anchors={'anchor_herbs':[0,1.5,-0.1]},dims=[2.3,2.3,0.6])
@prop('cot_pantry_shelf')
def pantry(m,lod=False):
    m.box(0,0,0.2,2.0,2.2,0.08,C['wood_d'])
    for sx in (-0.95,0.95): m.box(sx,0,0,0.1,2.2,0.45,C['wood_d'])
    for yy in (0.15,0.85,1.55,2.12): m.box(0,yy,0,2.0,0.08,0.45,C['wood'])
    if not lod:
        for row,yy in enumerate((0.23,0.93,1.63)):
            jars(m,-0.82,yy,-0.05,4)
            for i in range(3): m.cyl(0.25+i*0.3,yy,-0.05,0.1,0.3,[C['fabric_g'],C['copper'],C['gold']][(i+row)%3],7,r2=0.06)
            m.box(0.78,yy,0.02,0.34,0.3,0.3,C['sack'])
    return dict(anchors={},dims=[2.05,2.25,0.55])
@prop('cot_log_basket')
def logbasket(m,lod=False):
    m.cyl(0,0,0,0.42,0.55,C['rope'],10,r2=0.34)
    m.cyl(0,0.5,0,0.44,0.08,C['wood_d'],10)
    if not lod:
        for i,(x,z,rz) in enumerate([(-0.18,0,0.35),(0.15,0.1,-0.3),(0,-0.18,0.15),(0.2,-0.15,-0.45)]):
            m.cyl(x,0.35,z,0.09,0.75,C['wood'] if i%2 else C['wood_d'],7,rz=rz)
            m.cyl(x+0.28*rz,1.05,z,0.075,0.04,C['cream'],7)
        m.box(0.62,0,0.25,0.08,0.9,0.08,C['iron'],rz=-0.25)  # poker
        m.box(-0.62,0,0.2,0.3,0.45,0.12,C['fabric'])  # mitt/cloth
    return dict(anchors={'anchor_logs':[0,0.7,0]},dims=[1.5,1.2,1.0])
@prop('cot_rocking_chair')
def rocker(m,lod=False):
    m.box(0,0.48,0,0.62,0.08,0.58,C['wood'])
    m.box(0,0.56,0,0.55,0.07,0.5,C['fabric_g'])
    for sx in (-0.27,0.27):
        m.box(sx,0.05,-0.05,0.07,0.5,0.07,C['wood_d']); m.box(sx,0.05,0.28,0.07,0.95,0.07,C['wood_d'],rz=0)
        m.box(sx,0,0,0.08,0.07,1.05,C['wood_d'])  # runner
        m.box(sx,0.78,0,0.07,0.06,0.62,C['wood_l'])  # arm
    for yy in (0.85,1.08,1.3): m.box(0,yy,0.32,0.6,0.14,0.05,C['wood_l'])
    if not lod:
        m.box(0.12,0.63,0.18,0.42,0.35,0.09,C['fabric'],ry=0.2)
        m.box(-0.5,0,-0.45,0.38,0.38,0.38,C['wood_l']); candle(m,-0.5,0.38,-0.45)
    return dict(anchors={'anchor_seat':[0,0.62,0]},dims=[1.35,1.45,1.15])
@prop('cot_washstand')
def wash(m,lod=False):
    m.box(0,0.78,0,1.15,0.09,0.6,C['wood_l'])
    for sx,sz in [(-0.5,-0.22),(0.5,-0.22),(-0.5,0.22),(0.5,0.22)]: m.box(sx,0,sz,0.09,0.78,0.09,C['wood_d'])
    m.box(0,0.18,0,1.0,0.07,0.5,C['wood'])
    m.cyl(-0.25,0.87,0,0.28,0.14,C['ceramic'],10,r2=0.2)  # basin
    m.cyl(-0.25,0.98,0,0.22,0.03,C['water'],10)
    m.cyl(0.35,0.87,0.05,0.13,0.34,C['ceramic'],8,r2=0.08)  # pitcher
    if not lod:
        m.box(0.58,0.45,-0.1,0.06,0.55,0.34,C['cream'])  # towel
        jars(m,-0.45,0.25,0,3); m.box(0.25,0.25,0,0.45,0.28,0.4,C['fabric_b'])
        m.cyl(0.05,0.87,-0.18,0.06,0.08,C['fabric_g'],6)
    return dict(anchors={'anchor_basin':[-0.25,1.0,0]},dims=[1.3,1.25,0.75])
@prop('cot_window_seat')
def winseat(m,lod=False):
    m.box(0,0,0,2.2,0.48,0.72,C['wood']); m.box(0,0.48,0,2.25,0.14,0.78,C['fabric_g'])
    for i in range(3): m.box(-0.7+i*0.7,0.06,-0.38,0.58,0.34,0.04,C['wood_d'])
    if not lod:
        for i,col in enumerate([C['fabric'],C['cream'],C['fabric_b']]): m.box(-0.75+i*0.75,0.62,0.18,0.5,0.42,0.14,col,ry=0.12*(i-1))
        m.box(0.45,0.63,-0.12,0.45,0.08,0.32,C['book3'],ry=-0.3); candle(m,-0.9,0.62,-0.15)
        m.cyl(0.95,0.62,-0.1,0.11,0.18,C['copper'],7); m.rock(0.95,0.78,-0.1,0.15,C['leaf'])
    return dict(anchors={'anchor_seat':[0,0.65,0]},dims=[2.3,1.1,0.9])
@prop('cot_loom')
def loom(m,lod=False):
    for sx in (-0.85,0.85): m.box(sx,0,0.25,0.11,1.7,0.11,C['wood_d']); m.box(sx,0,-0.35,0.11,0.95,0.11,C['wood_d'])
    m.box(0,1.58,0.25,1.85,0.11,0.11,C['wood']); m.box(0,0.85,-0.35,1.85,0.1,0.1,C['wood'])
    m.box(0,0.92,0.05,1.55,0.62,0.05,C['fabric_b'])  # woven cloth
    if not lod:
        for i in range(7): m.box(-0.66+i*0.22,0.94,-0.02,0.13,0.58,0.03,[C['fabric'],C['cream'],C['fabric_g']][i%3])
        for i,col in enumerate([C['fabric'],C['gold'],C['fabric_g']]): m.cyl(-0.6+i*0.55,0,-0.65,0.16,0.3,col,8)
        m.box(0,0.45,-0.55,1.5,0.08,0.35,C['wood_l'])  # bench
    return dict(anchors={'anchor_cloth':[0,1.2,0]},dims=[1.95,1.75,1.35])
@prop('cot_kitchen_table')
def ktable(m,lod=False):
    m.box(0,0.74,0,1.7,0.09,0.95,C['wood_l'])
    for sx,sz in [(-0.75,-0.38),(0.75,-0.38),(-0.75,0.38),(0.75,0.38)]: m.box(sx,0,sz,0.1,0.74,0.1,C['wood_d'])
    m.box(0,0.22,0,1.45,0.07,0.75,C['wood'])
    if not lod:
        m.cyl(-0.5,0.83,-0.15,0.24,0.1,C['copper'],9,r2=0.18); m.cyl(-0.5,0.93,-0.15,0.2,0.04,C['ember'],9)
        for i in range(5): m.rock(0.15+i*0.16,0.83,0.22,0.09,[C['ember'],C['fabric_g'],C['gold']][i%3])  # veg
        m.box(0.45,0.83,-0.25,0.55,0.05,0.35,C['cream']); m.cyl(0.45,0.88,-0.25,0.16,0.09,C['hay'],8)
        jars(m,-0.65,0.29,0.1,3); m.box(0.35,0.29,0,0.6,0.32,0.5,C['sack'])
        candle(m,0.78,0.83,0.3)
    return dict(anchors={'anchor_tabletop':[0,0.85,0]},dims=[1.8,1.15,1.05])
@prop('cot_bedside')
def bedside(m,lod=False):
    m.box(0,0,0,0.62,0.62,0.5,C['wood']); m.box(0,0.62,0,0.68,0.07,0.55,C['wood_l'])
    m.box(0,0.32,-0.27,0.45,0.38,0.04,C['wood_d']); m.cyl(0,0.5,-0.32,0.04,0.05,C['gold'],6,rx=math.pi/2)
    if not lod:
        candle(m,-0.18,0.69,-0.08); books_row(m,0.02,0.69,0.05,3,0.06)
        m.cyl(0.2,0.69,-0.15,0.06,0.1,C['ceramic'],7)
        m.box(-0.55,0,0.25,0.42,0.3,0.42,C['fabric']); m.rock(-0.55,0.28,0.25,0.2,C['cream'])  # cat bed lump
    return dict(anchors={'anchor_candle':[-0.18,0.95,-0.08]},dims=[1.4,1.0,0.7])
@prop('cot_door_mat')
def doormat(m,lod=False):
    m.box(0,0,0.15,1.45,2.45,0.13,C['plaster_d'])
    for sx in (-0.6,0.6): m.box(sx,0,0,0.15,2.3,0.17,C['wood_d'])
    m.box(0,2.25,0,1.4,0.17,0.17,C['wood_d']); m.box(-0.27,0,-0.04,0.52,2.2,0.08,C['wood'])
    m.box(0.3,0,-0.16,0.52,2.2,0.08,C['wood_l'],ry=-0.45)
    m.cyl(0.32,1.55,-0.14,0.22,0.06,C['glow'],9,rx=math.pi/2)  # round window
    if not lod:
        m.box(0,0,-0.62,1.5,0.05,0.85,C['rug_r']); m.box(0,0.05,-0.62,1.2,0.02,0.55,C['cream'])
        for i in range(3): m.box(-0.95,0.15+i*0.02,-0.35+i*0.3,0.34,0.16,0.18,[C['fabric'],C['wood_d'],C['fabric_b']][i])  # boots/shoes
        herb_bundle(m,0.85,2.15,-0.15,C['leaf']); candle(m,0.9,0,-0.45)
    return dict(anchors={'anchor_door':[0,1.1,-0.1]},dims=[2.1,2.55,1.3])

# GLB writer + renderer from interior script
exec(src.split("# ---- GLB writer ----")[1].split("results={}")[0])

def room():
    m=Mesh()
    for i in range(14):
        z=-3.25+i*0.5
        m.box(0,-0.1,z,8.6,0.1,0.48,C['wood_l'] if i%2 else (0.60,0.46,0.31))
        for j in range(4): m.box(-3.2+j*2.0+(i%2)*0.8,0.002,z,0.04,0.012,0.46,C['wood_d'])
    m.box(0,0,3.55,8.6,3.4,0.22,C['plaster']); m.box(0,0,3.42,8.6,0.55,0.06,C['stone'])
    for x in (-4.1,-2.05,0,2.05,4.1): m.box(x,0,3.4,0.22,3.4,0.1,C['wood_d'])
    m.box(0,3.15,3.4,8.6,0.24,0.1,C['wood_d']); m.box(0,1.55,3.4,8.6,0.15,0.08,C['wood_d'])
    for wx in (-3.0,2.9):
        m.box(wx,1.85,3.38,1.15,1.25,0.08,C['wood_d']); m.box(wx,1.92,3.34,0.95,1.08,0.05,C['glow'])
        m.box(wx,1.92,3.3,0.07,1.08,0.04,C['wood_d']); m.box(wx,2.42,3.3,0.95,0.07,0.04,C['wood_d'])
        m.box(wx-0.72,1.88,3.32,0.28,1.2,0.06,C['fabric_g']); m.box(wx+0.72,1.88,3.32,0.28,1.2,0.06,C['fabric_g'])
        m.box(wx,1.72,3.25,1.3,0.12,0.22,C['wood'])  # sill planter
        for i in range(4): m.rock(wx-0.45+i*0.3,1.82,3.22,0.13,C['leaf'])
    m.box(-4.35,0,0,0.22,3.4,7.2,C['plaster_d'])
    for z in (-2.6,-0.9,0.9,2.6): m.box(-4.2,0,z,0.1,3.4,0.22,C['wood_d'])
    m.box(-4.2,3.15,0,0.1,0.24,7.2,C['wood_d'])
    for x in (-2.6,0,2.6): m.box(x,3.32,1.4,0.2,0.18,4.2,C['wood_d'])
    # hanging herb beam
    m.box(-1.2,2.85,1.9,3.2,0.09,0.09,C['wood_d'])
    for i in range(7): herb_bundle(m,-2.55+i*0.45,2.82,1.82,[C['leaf'],C['moss'],C['hay']][i%3])
    for x,z in [(-1.8,0.1),(1.4,0.7)]:
        m.box(x,2.7,z,0.04,0.6,0.04,C['iron']); m.box(x,2.35,z,0.3,0.36,0.3,C['glow']); m.cone(x,2.71,z,0.3,0.2,C['roof'],4)
    return m
built={}; results={}

for name,fn in INT.items():
    m=Mesh(); fn(m); built[name]=m
REUSE=['int_hearth','int_dining_table','int_chair','int_bed','int_barrels_crates','int_rug','int_lamp_stand','int_bookshelf','int_chest','int_kitchen_stove','int_wardrobe','int_counter','int_wall_decor']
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
    tris=[]; cam=np.array([7.6,7.0,-11.4]); tgt=np.array([-0.3,0.1,0.4])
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
 (built['int_hearth'],-0.45,2.75,0,1.05),(built['cot_log_basket'],0.85,2.7,0.3,1),
 (built['cot_rocking_chair'],-0.5,1.35,0.5,1.05),(built['cot_herb_rack'],-2.6,3.15,0,0.95),
 (built['cot_pantry_shelf'],1.15,3.2,0,0.95),(built['int_kitchen_stove'],2.85,3.05,0,0.95),
 (built['cot_kitchen_table'],2.5,1.55,-0.15,1),(built['int_chair'],1.75,0.75,3.0,1),
 (built['int_chair'],3.25,0.8,3.3,1),(built['int_rug'],-0.7,-0.4,0.05,1.2),
 (built['int_dining_table'],-0.7,-0.4,0.05,1.05),(built['int_chair'],-1.55,-1.25,3.0,1),
 (built['int_chair'],0.15,-1.3,3.3,1),(built['int_chair'],-1.6,0.45,0.2,1),
 (built['cot_window_seat'],-3.85,-0.6,1.57,1),(built['cot_loom'],-3.55,-2.45,0.35,0.95),
 (built['int_bed'],3.45,-1.55,1.57,0.95),(built['cot_bedside'],3.65,-3.05,0,1),
 (built['cot_washstand'],1.95,-3.05,0,1),(built['int_wardrobe'],-3.95,-1.9,1.57,0.9),
 (built['cot_window_seat'],-1.15,-3.15,3.14,0.95),(built['int_bookshelf'],-4.0,2.2,1.57,0.9),
 (built['int_wall_decor'],0.25,3.3,0,0.9),(built['int_counter'],3.9,0.55,1.57,0.9),
 (built['int_barrels_crates'],-3.9,-3.35,0.6,0.85),(built['int_chest'],2.35,-2.15,0.2,0.9),
 (built['int_lamp_stand'],0.65,0.85,0,0.9),(built['int_rug'],2.7,-1.7,0.2,0.85),
 (built['cot_herb_rack'],-4.05,0.9,1.57,0.8),(built['int_rug'],-2.3,0.55,0.1,0.9),(built['int_chair'],0.35,-2.35,2.7,1)]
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
shutil.copy(__file__,os.path.join(OUT,"m2_cottage1.py"))
print("new",len(PROPS),"reuse",len(REUSE),"placements",len(scene))
