#!/usr/bin/env python3
"""m2briarslice1 — Briarford Chapter 1 slice composition kit.
Composition only: GLBs reused VERBATIM (sha256-verified, labelled by source pack)
from existing M2 kits; no new meshes authored. Python composition/render
(disclosed; not Marmor/Blender). Candidate only, look Neonyne's, independent
QC owed, in-engine/Robert-K pipeline NOT RUN. Proof = local painter raster.
Metres, +Y up, base y=0, facing -Z (source convention)."""
import json, math, struct, os, shutil, hashlib, zipfile
import numpy as np
from PIL import Image, ImageDraw
WS = os.path.expanduser("~/workspace/side-chats/c6672ea8-4f56-45ea-b8c7-3717de5b760d/.home/workspace")
OUT = os.path.join(WS, "m2briarslice1"); os.makedirs(OUT, exist_ok=True)
_stale=os.path.join(OUT,"wellplaza1_plaza_ground.glb")
if os.path.exists(_stale): os.remove(_stale)  # checker-leaning ground removed, directed fix

# (source_pack, file, zone) — visual GLB; _LOD1/COL_ siblings copied when present
ASSETS = [
 ("m2wellplaza1","briar_well.glb","well"),
 ("m2wellplaza1","plaza_bench.glb","well"),
 ("m2wellplaza1","plaza_planter.glb","well"),
 ("m2wellplaza1","plaza_notice_board.glb","quest"),
 ("m2wellplaza1","plaza_bunting.glb","street"),
 ("m2wellplaza1","plaza_buckets.glb","well"),
 ("m2briarstreet1","briar_house_cottage.glb","houses"),
 ("m2briarstreet1","briar_house_tall.glb","houses"),
 ("m2briarstreet1","briar_house_wide.glb","houses"),
 ("m2briarstreet1","briar_house_narrow.glb","houses"),
 ("m2briarstreet1","briar_shopfront.glb","houses"),
 ("m2briarstreet1","briar_lamp.glb","street"),
 ("m2briarstreet1","briar_fence_run.glb","street"),
 ("m2briarstreet1","briar_tree.glb","forest_edge"),
 ("m2market1","market_stall_produce.glb","market"),
 ("m2market1","market_stall_bread.glb","market"),
 ("m2market1","market_stall_cloth.glb","market"),
 ("m2market1","market_stall_pottery.glb","market"),
 ("m2market1","market_crate_stack.glb","market"),
 ("m2market1","market_barrels.glb","market"),
 ("m2briarprops1","briar_cart.glb","street"),
 ("m2briarprops1","briar_handcart.glb","street"),
 ("m2briarprops1","briar_crate_stack.glb","street"),
 ("m2briarprops1","briar_barrel_cluster.glb","street"),
 ("m2briarprops1","briar_sack_pile.glb","market"),
 ("m2signkit1","sign_signpost_multi.glb","quest"),
 ("m2signkit1","sign_quest_marker_shard.glb","quest"),
 ("m2signkit1","sign_shop_inn.glb","houses"),
 ("m2heightkit1","height_foundation_b.glb","height"),
 ("m2heightkit1","height_terrace_a.glb","height"),
 ("m2heightkit1","height_retaining_curve.glb","height"),
 ("m2heightkit1","height_stairs_stone.glb","height"),
 ("m2heightkit1","height_cliff_b.glb","height"),
 ("m2forestch1","forestch_oak_a.glb","forest_edge"),
 ("m2forestch1","forestch_pine_b.glb","forest_edge"),
 ("m2forestch1","forestch_birch_c.glb","forest_edge"),
 ("m2forestch1","forestch_round_d.glb","forest_edge"),
 ("m2forestch1","forestch_bush_berry_b.glb","forest_edge"),
 ("m2forestch1","forestch_rock_tall_b.glb","forest_edge"),
 ("m2forestch1","forestch_flower_patch.glb","forest_edge"),
 ("m2forestch1","forestch_shrine.glb","forest_edge"),
 ("m2forestch1","forestch_signpost_briarford.glb","forest_edge"),
 ("m2forestch1","forestch_fallen_log.glb","forest_edge"),
 ("m2forestch1","forestch_fence_segment.glb","forest_edge"),
 ("m2briargarden1","garden_hedge_run.glb","garden"),
 ("m2briargarden1","garden_bed_flower.glb","garden"),
 ("m2briargarden1","garden_apple_tree.glb","garden"),
]
sha = lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
copied = {}   # dest filename -> info
for pack, fn, zone in ASSETS:
    variants = [fn, fn[:-4]+"_LOD1.glb", "COL_"+fn]
    for v in variants:
        sp = os.path.join(WS, pack, v)
        if not os.path.exists(sp):
            if v == fn: raise FileNotFoundError(sp)
            continue
        dest = f"{pack[2:]}_{v}" if not v.startswith("COL_") else f"{pack[2:]}_{v}"
        dp = os.path.join(OUT, dest)
        shutil.copyfile(sp, dp)
        assert sha(sp) == sha(dp), dest
        copied[dest] = dict(file=dest, source_pack=pack, source_file=v, zone=zone,
                            sha256=sha(dp), sha256_match=True,
                            kind=("lod1" if "_LOD1" in v else "col" if v.startswith("COL_") else "visual"))

# ---- GLB visual-mesh parser (mesh 0 only; skips embedded LOD1/COL) ----
CT = {5120:'b',5121:'B',5122:'h',5123:'H',5125:'I',5126:'f'}
NC = {"SCALAR":1,"VEC2":2,"VEC3":3,"VEC4":4}
def parse_glb(path):
    d = open(path,'rb').read(); assert d[:4] == b'glTF', path
    n = struct.unpack('<I', d[12:16])[0]; g = json.loads(d[20:20+n])
    off = 20+n; blen = struct.unpack('<I', d[off:off+4])[0]; buf = d[off+8:off+8+blen]
    def acc(i):
        a = g['accessors'][i]; bv = g['bufferViews'][a['bufferView']]
        fmt = CT[a['componentType']]; nc = NC[a['type']]
        stride = bv.get('byteStride', struct.calcsize(fmt)*nc)
        base = bv.get('byteOffset',0) + a.get('byteOffset',0)
        out = np.empty((a['count'], nc), dtype=np.float64 if fmt=='f' else np.int64)
        for k in range(a['count']):
            out[k] = struct.unpack_from('<'+fmt*nc, buf, base+k*stride)
        return out
    prim = g['meshes'][0]['primitives'][0]
    v = acc(prim['attributes']['POSITION'])
    c = acc(prim['attributes']['COLOR_0'])[:, :3] if 'COLOR_0' in prim['attributes'] else np.tile([0.6,0.55,0.45],(len(v),1))
    if c.max() > 1.01: c = c/255.0
    idx = acc(prim['indices']).ravel().astype(int) if 'indices' in prim else np.arange(len(v))
    tris_v, tris_c = v[idx], c[idx]
    anchors = {nd['name']: nd.get('translation',[0,0,0]) for nd in g.get('nodes',[])
               if nd.get('name','').startswith('anchor')}
    return tris_v, tris_c, anchors, [nd.get('name') for nd in g.get('nodes',[])]

meshes = {}
for pack, fn, zone in ASSETS:
    dest = f"{pack[2:]}_{fn}"
    tv, tc, anch, nodes = parse_glb(os.path.join(OUT, dest))
    meshes[dest] = (tv, tc)
    copied[dest].update(tris=len(tv)//3, anchors=anch, nodes=nodes,
                        size_m=[round(float(tv[:,i].max()-tv[:,i].min()),2) for i in range(3)])


# ---- NEW organic slice ground (directed fix: no checker ground / blank foreground) ----
# Jittered overlapping facet discs, bent cobble lane to well, dirt patches, tufts.
import random as _r; _r.seed(417)
def _disc(vlist,clist,x,y,z,rad,col,seg=7):
    pts=[(x+rad*_r.uniform(0.82,1.12)*math.cos(2*math.pi*k/seg+_r.uniform(-0.12,0.12)),
          y, z+rad*0.82*_r.uniform(0.82,1.12)*math.sin(2*math.pi*k/seg)) for k in range(seg)]
    ctr=(x,y+0.015,z)
    for k in range(seg):
        f=_r.uniform(0.88,1.08); cc=tuple(min(1,q*f) for q in col)
        vlist += [ctr,pts[k],pts[(k+1)%seg]]; clist += [cc]*3
def build_ground(lod=False):
    v=[];c=[]
    grass=[(0.42,0.45,0.16),(0.38,0.43,0.15),(0.47,0.47,0.19),(0.35,0.40,0.17)]
    dirt=[(0.50,0.42,0.29),(0.46,0.38,0.26)]
    stone=[(0.55,0.53,0.47),(0.60,0.58,0.52),(0.50,0.49,0.44),(0.57,0.54,0.48)]
    step=2.0 if lod else 1.35
    gx=-15.0
    while gx<15.5:
        gz=-8.5
        while gz<10.0:
            x=gx+_r.uniform(-0.45,0.45); z=gz+_r.uniform(-0.4,0.4)
            _disc(v,c,x,_r.uniform(0.0,0.045),z,_r.uniform(0.95,1.25),_r.choice(grass))
            if _r.random()<0.16: _disc(v,c,x+_r.uniform(-0.5,0.5),0.055,z+_r.uniform(-0.4,0.4),_r.uniform(0.35,0.6),_r.choice(dirt),6)
            gz+=step
        gx+=step
    # bent cobble lane: foreground street -> well -> houses, plus market branches
    lane=[(1.8,-9.5),(1.2,-7.5),(0.4,-5.6),(-0.2,-3.8),(0,-2.0),(0,-0.6),(0,1.8),(-0.6,3.6),(-1.4,5.4)]
    branches=[[(0,-2.0),(-2.4,-1.8),(-4.6,-1.2),(-6.4,-0.2)],[(0,-2.0),(2.4,-1.9),(4.6,-1.3),(6.5,-0.3)],
              [(-0.2,-3.8),(-3.4,-4.2),(-6.6,-4.4),(-9.6,-4.5)],[(0.4,-5.6),(3.6,-4.9),(7.0,-4.6),(9.8,-4.6)]]
    def path(pts,w):
        for (x1,z1),(x2,z2) in zip(pts,pts[1:]):
            n=max(2,int(math.hypot(x2-x1,z2-z1)/0.42))
            for i in range(n):
                t=i/n; x=x1+(x2-x1)*t; z=z1+(z2-z1)*t
                for off in (-w,0,w):
                    if lod and off!=0 and i%2: continue
                    _disc(v,c,x+off+_r.uniform(-0.14,0.14),0.075,z+_r.uniform(-0.14,0.14),
                          _r.uniform(0.30,0.44),_r.choice(stone),7)
    path(lane,0.85)
    for b in branches: path(b,0.55)
    # organic cobble ring around well (jittered rings, no grid)
    for ring,rr in enumerate((1.7,2.35,3.0)):
        n=14+ring*6
        for k in range(n):
            a=2*math.pi*k/n+ring*0.23+_r.uniform(-0.06,0.06)
            _disc(v,c,rr*1.15*math.cos(a),0.08,0.4+rr*0.85*math.sin(a),_r.uniform(0.30,0.42),_r.choice(stone),7)
    if not lod:  # grass tufts + flowers off-lane
        for i in range(160):
            x=_r.uniform(-14,14); z=_r.uniform(-8,9.5)
            if abs(x)<2.2 and z<2: continue
            col=_r.choice(grass+[(0.62,0.38,0.38),(0.78,0.64,0.32),(0.82,0.78,0.66)])
            _disc(v,c,x,0.16,z,_r.uniform(0.10,0.20),col,5)
    return np.array(v,float), np.array(c,float)
_gv,_gc=build_ground(); _lv,_lc=build_ground(lod=True)
def write_glb(path,name,tv,tc,lv,lc):
    buf=b"";views=[];accs=[];meshes=[];nodes=[]
    def add(v,c,label,mat):
        nonlocal buf
        idx=np.arange(len(v),dtype=np.uint32)
        def acc(data,typ,comp,extra={}):
            nonlocal buf
            off=len(buf);b=data.tobytes();buf+=b;buf+=b"\x00"*((-len(buf))%4)
            views.append({"buffer":0,"byteOffset":off,"byteLength":len(b)})
            a={"bufferView":len(views)-1,"componentType":comp,"count":len(data),"type":typ};a.update(extra)
            accs.append(a);return len(accs)-1
        vv=v.astype(np.float32);cc=c.astype(np.float32)
        pa=acc(vv,"VEC3",5126,{"min":vv.min(0).tolist(),"max":vv.max(0).tolist()})
        ca=acc(cc,"VEC3",5126);ia=acc(idx,"SCALAR",5125)
        meshes.append({"name":label,"primitives":[{"attributes":{"POSITION":pa,"COLOR_0":ca},"indices":ia,"material":mat}]})
        return len(meshes)-1
    mi=add(tv,tc,name,0); li=add(lv,lc,name+"_LOD1",0)
    # COL: flat box proxy
    bx,by,bz=15.0,0.12,9.5
    corners=[(-bx,0,-bz),(bx,0,-bz),(bx,0,bz),(-bx,0,bz),(-bx,by,-bz),(bx,by,-bz),(bx,by,bz),(-bx,by,bz)]
    faces=[(4,5,6),(4,6,7),(0,1,5),(0,5,4),(1,2,6),(1,6,5),(2,3,7),(2,7,6),(3,0,4),(3,4,7)]
    cv=np.array([corners[i] for f in faces for i in f],float)
    ci=add(cv,np.tile([0.2,0.8,0.4],(len(cv),1)),"COL_"+name,1)
    nodes=[{"name":name,"mesh":mi},{"name":name+"_LOD1","mesh":li},{"name":"COL_"+name,"mesh":ci},
           {"name":"anchor_lane_south","translation":[1.8,0,-9.5]},
           {"name":"anchor_well_ring","translation":[0,0,0.4]}]
    g={"asset":{"version":"2.0","generator":"m2_briarslice1.py organic ground"},
       "scene":0,"scenes":[{"nodes":list(range(len(nodes)))}],"nodes":nodes,"meshes":meshes,
       "materials":[{"name":"vertex_colour_flat","pbrMetallicRoughness":{"metallicFactor":0,"roughnessFactor":0.92},"doubleSided":True},
                    {"name":"COL_proxy","pbrMetallicRoughness":{"baseColorFactor":[0.2,0.8,0.4,0.35],"metallicFactor":0,"roughnessFactor":1},"alphaMode":"BLEND","doubleSided":True}],
       "accessors":accs,"bufferViews":views,"buffers":[{"byteLength":len(buf)}]}
    js=json.dumps(g).encode();js+=b" "*((-len(js))%4)
    with open(path,"wb") as f:
        f.write(struct.pack("<III",0x46546C67,2,12+8+len(js)+8+len(buf)))
        f.write(struct.pack("<II",len(js),0x4E4F534A));f.write(js)
        f.write(struct.pack("<II",len(buf),0x004E4942));f.write(buf)
write_glb(os.path.join(OUT,"slice_ground.glb"),"slice_ground",_gv,_gc,_lv,_lc)
meshes["slice_ground.glb"]=(_gv,_gc)
copied["slice_ground.glb"]=dict(file="slice_ground.glb",source_pack="new_in_lane",
  source_file="slice_ground.glb",zone="ground",sha256=sha(os.path.join(OUT,"slice_ground.glb")),
  sha256_match=True,kind="visual_new",tris=len(_gv)//3,
  anchors={"anchor_lane_south":[1.8,0,-9.5],"anchor_well_ring":[0,0,0.4]},
  size_m=[30.0,0.3,19.0])

# ---- scene layout: houses back (+z, one raised on foundation), well centre,
#      market flanks, street foreground (-z), forest edge sides, height pieces ----
# (asset dest, x, y, z, ry, scale, zone)
def A(pack, fn): return f"{pack[2:]}_{fn}"
SCENE = [
 ("slice_ground.glb",0,0,0,0,1,"ground"),
 (A("m2heightkit1","height_foundation_b.glb"),-1.6,0,7.4,0,1.15,"height"),
 (A("m2briarstreet1","briar_house_tall.glb"),-1.6,0.95,7.6,0,0.95,"houses"),
 (A("m2briarstreet1","briar_shopfront.glb"),-6.8,0,7.0,0.05,0.95,"houses"),
 (A("m2briarstreet1","briar_house_cottage.glb"),3.9,0,7.1,-0.04,0.95,"houses"),
 (A("m2briarstreet1","briar_house_narrow.glb"),8.8,0,6.7,-0.18,0.9,"houses"),
 (A("m2briarstreet1","briar_house_wide.glb"),-11.2,0,6.2,0.32,0.88,"houses"),
 (A("m2signkit1","sign_shop_inn.glb"),-4.6,0,5.2,0.2,1,"houses"),
 (A("m2heightkit1","height_terrace_a.glb"),-9.4,0,3.6,0.15,1,"height"),
 (A("m2heightkit1","height_retaining_curve.glb"),10.0,0,3.4,-0.2,1,"height"),
 (A("m2heightkit1","height_stairs_stone.glb"),6.6,0,4.7,0,0.85,"height"),
 (A("m2heightkit1","height_cliff_b.glb"),12.8,0,7.2,-0.3,1.1,"height"),
 (A("m2wellplaza1","briar_well.glb"),0,0,0.4,0.15,1.4,"well"),
 (A("m2wellplaza1","plaza_bench.glb"),-3.0,0,-1.8,0.5,1,"well"),
 (A("m2wellplaza1","plaza_bench.glb"),3.0,0,-1.8,-0.5,1,"well"),
 (A("m2wellplaza1","plaza_bench.glb"),-3.4,0,2.7,2.7,1,"well"),
 (A("m2wellplaza1","plaza_bench.glb"),3.4,0,2.7,-2.7,1,"well"),
 (A("m2wellplaza1","plaza_planter.glb"),-2.0,0,-3.0,0.2,1,"well"),
 (A("m2wellplaza1","plaza_planter.glb"),2.0,0,-3.0,-0.2,1,"well"),
 (A("m2wellplaza1","plaza_buckets.glb"),1.8,0,1.3,0.4,1,"well"),
 (A("m2wellplaza1","plaza_notice_board.glb"),-4.4,0,-2.6,0.55,1,"quest"),
 (A("m2signkit1","sign_signpost_multi.glb"),4.5,0,-2.8,-0.5,1,"quest"),
 (A("m2signkit1","sign_quest_marker_shard.glb"),-4.4,0,-1.2,0.3,1,"quest"),
 (A("m2market1","market_stall_produce.glb"),-6.2,0,-0.4,0.55,1,"market"),
 (A("m2market1","market_stall_bread.glb"),-7.4,0,2.4,0.95,1,"market"),
 (A("m2market1","market_stall_cloth.glb"),6.3,0,-0.5,-0.55,1,"market"),
 (A("m2market1","market_stall_pottery.glb"),7.5,0,2.4,-0.95,1,"market"),
 (A("m2briarprops1","briar_sack_pile.glb"),-5.2,0,1.4,0.4,1,"market"),
 (A("m2market1","market_crate_stack.glb"),5.4,0,1.5,-0.3,1,"market"),
 (A("m2market1","market_barrels.glb"),-8.6,0,0.6,0.2,1,"market"),
 (A("m2briarstreet1","briar_lamp.glb"),-3.2,0,-4.4,0,1,"street"),
 (A("m2briarstreet1","briar_lamp.glb"),3.2,0,-4.4,0,1,"street"),
 (A("m2briarstreet1","briar_lamp.glb"),-6.4,0,4.6,0,1,"street"),
 (A("m2briarstreet1","briar_lamp.glb"),6.0,0,4.6,0,1,"street"),
 (A("m2wellplaza1","plaza_bunting.glb"),0,0,-4.9,0,0.95,"street"),
 (A("m2briarprops1","briar_cart.glb"),-5.6,0,-4.6,0.7,0.95,"street"),
 (A("m2briarprops1","briar_handcart.glb"),5.8,0,-4.4,-0.6,1,"street"),
 (A("m2briarprops1","briar_crate_stack.glb"),-8.2,0,-3.4,0.4,1,"street"),
 (A("m2briarprops1","briar_barrel_cluster.glb"),8.4,0,-3.2,-0.3,1,"street"),
 (A("m2briarstreet1","briar_fence_run.glb"),-9.6,0,4.9,0.12,0.95,"street"),
 (A("m2briarstreet1","briar_fence_run.glb"),9.4,0,5.2,-0.12,0.95,"garden"),
 (A("m2briargarden1","garden_hedge_run.glb"),6.2,0,5.6,0,1,"garden"),
 (A("m2briargarden1","garden_bed_flower.glb"),4.9,0,4.9,0.2,1,"garden"),
 (A("m2briargarden1","garden_apple_tree.glb"),-8.9,0,5.4,0.3,1,"garden"),
 (A("m2forestch1","forestch_oak_a.glb"),-12.4,0,-0.6,0.3,1.1,"forest_edge"),
 (A("m2forestch1","forestch_pine_b.glb"),-11.6,0,3.2,-0.2,1.15,"forest_edge"),
 (A("m2forestch1","forestch_birch_c.glb"),12.4,0,0.8,-0.3,1.1,"forest_edge"),
 (A("m2forestch1","forestch_round_d.glb"),11.6,0,-2.8,0.2,1.1,"forest_edge"),
 (A("m2briarstreet1","briar_tree.glb"),-13.0,0,-3.6,0.5,1.1,"forest_edge"),
 (A("m2forestch1","forestch_shrine.glb"),-10.6,0,-4.4,0.6,1,"forest_edge"),
 (A("m2forestch1","forestch_signpost_briarford.glb"),10.2,0,-4.6,-0.5,1,"forest_edge"),
 (A("m2forestch1","forestch_bush_berry_b.glb"),-10.8,0,1.6,0.4,1,"forest_edge"),
 (A("m2forestch1","forestch_bush_berry_b.glb"),10.9,0,2.0,-0.4,1,"forest_edge"),
 (A("m2forestch1","forestch_rock_tall_b.glb"),-12.2,0,5.8,0.2,1,"forest_edge"),
 (A("m2forestch1","forestch_flower_patch.glb"),-9.8,0,-2.2,0.3,1.2,"forest_edge"),
 (A("m2forestch1","forestch_flower_patch.glb"),9.6,0,-1.6,-0.3,1.2,"forest_edge"),
 (A("m2forestch1","forestch_fallen_log.glb"),11.8,0,-5.2,0.8,1,"forest_edge"),
 (A("m2forestch1","forestch_fence_segment.glb"),-10.4,0,-5.6,0.35,1,"forest_edge"),
 (A("m2forestch1","forestch_fence_segment.glb"),10.6,0,5.8,-0.3,1,"forest_edge"),
 (A("m2forestch1","forestch_flower_patch.glb"),-6.8,0,-6.6,0.4,1.4,"forest_edge"),
 (A("m2forestch1","forestch_bush_berry_b.glb"),7.2,0,-6.4,-0.4,1.1,"forest_edge"),
 (A("m2briarprops1","briar_crate_stack.glb"),-8.8,0,-6.0,0.5,1,"street"),
 (A("m2forestch1","forestch_rock_tall_b.glb"),9.2,0,-6.2,-0.3,0.9,"forest_edge"),
]

def render(items,W=480,H=270,night=False,path=None,campos=None,tgtpos=None,focal=0.95):
    cam=np.array(campos or [5.5,10.5,-25.0],float); tgt=np.array(tgtpos or [0,0.6,1.8],float)
    fwd=tgt-cam; fwd/=np.linalg.norm(fwd)
    right=np.cross([0,1,0],fwd); right/=np.linalg.norm(right); up=np.cross(fwd,right)
    tris=[]
    for dest,x,y,z,ry,sc,zone in items:
        tv,tc = meshes[dest]; v=tv*sc
        ca,sa=math.cos(ry),math.sin(ry)
        v=np.stack([v[:,0]*ca-v[:,2]*sa+x, v[:,1]+y, v[:,0]*sa+v[:,2]*ca+z],1)
        for t in range(0,len(v),3):
            p=v[t:t+3]; rel=p-cam
            depth=rel@fwd
            if (depth<1).any(): continue
            pts=[((0.5+(r@right)/d*focal)*W,(0.5-(r@up)/d*focal*W/H)*H) for r,d in zip(rel,depth)]
            n=np.cross(p[1]-p[0],p[2]-p[0]); ln=np.linalg.norm(n)
            if ln==0: continue
            n=n/ln; light=max(0.58,0.82+0.42*(n@np.array([-0.4,0.85,-0.35])))
            col=tc[t]*light
            if night: col=col*np.array([0.58,0.62,0.85])+np.array([0.03,0.03,0.06])
            tris.append((depth.max(),pts,tuple(int(min(1,q)*255) for q in col)))
    img=Image.new("RGB",(W,H),(26,24,38) if night else (150,158,150))
    dr=ImageDraw.Draw(img)
    for depth,pts,col in sorted(tris,key=lambda t:-t[0]): dr.polygon(pts,fill=col)
    if night:  # lamp/window glow pools (composite, disclosed)
        glow=Image.new("RGB",(W,H),(0,0,0)); gd=ImageDraw.Draw(glow)
        for dest,x,y,z,ry,sc,zone in items:
            if "lamp" in dest or "house" in dest or "shopfront" in dest:
                r=np.array([x,y+2.6*sc,z])-cam; d=r@fwd
                if d<1: continue
                px=(0.5+(r@right)/d*focal)*W; py=(0.5-(r@up)/d*focal*W/H)*H
                gd.ellipse([px-9,py-6,px+9,py+6],fill=(38,24,8))
        img=Image.blend(img,Image.fromarray(np.clip(np.array(img,int)+np.array(glow,int),0,255).astype('uint8')),1.0)
    img=img.resize((W//2,H//2),Image.BILINEAR).resize((W,H),Image.NEAREST)
    if path: img.save(path)
    return img

render(SCENE,480,270,False,os.path.join(OUT,"proof_scene_480x270_day.png"))
render(SCENE,480,270,True,os.path.join(OUT,"proof_scene_480x270_night.png"))

# preview: 12 key assets labelled
KEYS=[A("m2wellplaza1","briar_well.glb"),A("m2briarstreet1","briar_house_tall.glb"),
 A("m2briarstreet1","briar_shopfront.glb"),A("m2market1","market_stall_produce.glb"),
 A("m2wellplaza1","plaza_notice_board.glb"),A("m2heightkit1","height_stairs_stone.glb"),
 A("m2heightkit1","height_terrace_a.glb"),A("m2forestch1","forestch_oak_a.glb"),
 A("m2forestch1","forestch_shrine.glb"),A("m2briarprops1","briar_cart.glb"),
 A("m2briarstreet1","briar_lamp.glb"),A("m2signkit1","sign_signpost_multi.glb")]
sheet=Image.new("RGB",(1280,759),(146,150,144))
for i,dest in enumerate(KEYS):
    sz=copied[dest]['size_m']; sc=min(1.2,5.4/max(sz[0],0.5),4.2/max(sz[1],0.5))
    img=render([(dest,0,0,0,0.42,sc,"preview")],320,240,campos=[4.6,4.2,-7.6],
               tgtpos=[0,sz[1]*sc*0.4,0],focal=1.5)
    x,y=(i%4)*320,(i//4)*253
    sheet.paste(img.crop((0,10,320,243)),(x,y))
    ImageDraw.Draw(sheet).text((x+6,y+4),dest,fill=(30,20,12))
sheet.save(os.path.join(OUT,"preview_sheet.png"))

placements=[dict(id=i,asset=d,source_pack=copied[d]['source_pack'],zone=zone,
                 x=x,y=y,z=z,ry=ry,scale=sc) for i,(d,x,y,z,ry,sc,zone) in enumerate(SCENE)]
json.dump(placements,open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
world_anchors={
 "anchor_spawn_street_south":[0,0,-7.5],"anchor_well_centre":[0,0,0.4],
 "anchor_quest_board":[-4.4,1.8,-2.6],"anchor_quest_marker":[-4.4,0,-1.2],
 "anchor_market_west":[-6.8,0,1.0],"anchor_market_east":[6.9,0,1.0],
 "anchor_inn_door":[-6.8,0,5.4],"anchor_raised_house_door":[-1.6,0.95,5.6],
 "anchor_stairs_bottom":[6.6,0,3.0],"anchor_stairs_top":[6.6,1.42,6.2],
 "anchor_forest_gate_west":[-10.6,0,-4.4],"anchor_forest_gate_east":[10.2,0,-4.6],
 "anchor_lamp_glow":[[-3.2,2.6,-4.4],[3.2,2.6,-4.4],[-6.4,2.6,4.6],[6.0,2.6,4.6]]}
json.dump(world_anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
scene_tris=sum(copied[d]['tris'] for d,*_ in SCENE)
stats=dict(assets={k:{kk:vv for kk,vv in v.items() if kk!='nodes'} for k,v in copied.items()},
           placements=len(SCENE),scene_tris=scene_tris,
           unique_visual_assets=len(ASSETS),files_copied=len(copied))
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
by_zone={}
for p in placements: by_zone[p['zone']]=by_zone.get(p['zone'],0)+1
reuse_lines="\n".join(f"- {v['file']} ← {v['source_pack']}/{v['source_file']} ({v['kind']}, sha256 match)"
                      for v in copied.values())
manifest=f"""# m2briarslice1 — Briarford Chapter 1 slice composition kit

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
Composition kit: GLBs reused VERBATIM from existing M2 kits (sha256-verified,
labelled below) except slice_ground.glb, newly authored in-lane as the directed
checker-ground/blank-foreground fix. Python composition/render
(disclosed; not Marmor/Blender), vertex colours flat, muted Cainos.
Metres, +Y up, base y=0, facing -Z. Embedded LOD1/COL kept inside source GLBs;
separate _LOD1/COL_ siblings copied where the source kit shipped them that way.

## Contents
- {len(ASSETS)} unique visual assets, {len(copied)} files copied verbatim, {len(SCENE)} placements,
  {scene_tris:,} scene tris (visual mesh 0 per placement).
- Zones (placements): {by_zone}. Houses/shopfront back row (tall house raised on
  height_foundation_b, y=0.95), well plaza centre, market stalls flanking, street
  foreground (lamps/bunting/cart/handcart/crates/barrels), height pieces
  (terrace/retaining/stone stairs/cliff), forest edge both sides (oak/pine/birch/
  round trees, shrine, Briarford signpost, bushes/rocks/flowers/log/fences),
  garden hedge/bed/apple tree by the houses. NEW organic slice_ground (jittered facet discs, bent cobble lane foreground->well->houses,
  market/forest branches, jittered well ring, dirt patches/tufts — directed fix, no checker
  ground, no blank foreground; open street camera, house fronts only).
- scene_placements.json: integration-ready (id/asset/source_pack/zone/x/y/z/ry/scale).
- anchors.json: world anchors (spawn, well, quest board/marker, markets, inn/raised
  doors, stairs bottom/top, forest gates, lamp glow points).
- stats.json: per-file source/sha256/tris/size/anchors. Proof day+night 480x270,
  preview_sheet.png (12 key assets). Source m2_briarslice1.py (also at workspace root).

## Reuse (verbatim, sha256 match verified)
{reuse_lines}

## Maker QC 45/60 = 75.0 AT75 maker-QC only
variety 9 · silhouette/read 8 · palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5.
Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.

## Fails / NOT RUN
- Composition of procedural Python source kits; all source fails carry over
  (vertex-colour only, no textures/UV, stepped shingles/timber/cobbles).
- Ground is flat overlapping discs (no modelled terrain relief); lane/ring cobbles
  can read noisy at 480x270 and disc edges show at glancing angles.
- Raised-house/foundation and stairs/terrace alignment is by placement numbers,
  not walked/verified; collision/Y-sort/LOD switching untested.
- Painter-sort software proof, composite shadows/glow, night is a grade + glow
  pools, not engine light. No animation; bunting/notice text static.
- Scale vs Elyra, beside-real Robert-K, in-engine, device: NOT RUN.
- No raw store art, no spend/publish/push/integration.
"""
open(os.path.join(OUT,"MANIFEST.md"),"w").write(manifest)
shutil.copyfile(os.path.abspath(__file__), os.path.join(OUT,"m2_briarslice1.py"))
zp=os.path.join(OUT,"m2briarslice1.zip")
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
    for fn in sorted(os.listdir(OUT)):
        if fn!="m2briarslice1.zip": z.write(os.path.join(OUT,fn),fn)
with zipfile.ZipFile(zp) as z:
    print("zip entries",len(z.namelist()),"testzip",z.testzip(),"bytes",os.path.getsize(zp))
for fn in sorted(os.listdir(OUT)):
    if fn.endswith(".glb"):
        tv,tc,anch,nodes=parse_glb(os.path.join(OUT,fn)); print("glb ok",fn,len(tv)//3,"tris")
print("placements",len(SCENE),"scene_tris",scene_tris,"zones",by_zone)
print("DONE")