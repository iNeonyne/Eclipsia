#!/usr/bin/env python3
"""M2 elyrashard1: Elyra crystal shard attack meshes (Ch1-serving).
Shard variants + ONE crystal blade form (Ch1 ruling: shard attacks only,
forms later), trail/impact/telegraph meshes, anchors + timing spec proposal.
Python-authored, vertex colours, flat, metres +Y base y=0 facing -Z.
Scaffold helpers adapted from m2_elyrakey1.py (own studio pack).
Candidate only, no rig/animation/gameplay claim."""
import json, math, os, random, struct, zipfile
from PIL import Image, ImageDraw
WS=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(WS,"m2elyrashard1"); os.makedirs(OUT,exist_ok=True)
def C(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def quad(a,b,c,d,col): return [([a,b,c],col),([a,c,d],col)]
def lathe(profile,col,n=16,cx=0.0,cz=0.0,arc=None):
    a0,a1=arc if arc else (0,2*math.pi); seg=n; rings=[]
    for e in profile:
        y,rx,rz=e[0],e[1],e[2]; ox=e[3] if len(e)>3 else cx; oz=e[4] if len(e)>4 else cz
        rings.append([(ox+rx*math.cos(a0+(a1-a0)*i/seg),y,oz+rz*math.sin(a0+(a1-a0)*i/seg)) for i in range(seg+1 if arc else seg)])
    tr=[]
    for k in range(len(rings)-1):
        m=len(rings[k])
        for i in range(m-1 if arc else m):
            j=(i+1)%m; tr+=quad(rings[k][i],rings[k][j],rings[k+1][j],rings[k+1][i],col)
    if not arc:
        for i in range(1,n-1):
            tr.append(([rings[-1][0],rings[-1][i+1],rings[-1][i]],col))
            tr.append(([rings[0][0],rings[0][i],rings[0][i+1]],col))
    return tr
def ball(cx,cy,cz,r,col,sy=1.0,sz=1.0,n=14):
    prof=[]
    for k in range(8):
        ph=math.pi*k/7; prof.append((cy+r*sy*math.cos(ph),max(r*math.sin(ph),0.001),max(r*sz*math.sin(ph),0.001)))
    prof.reverse(); return lathe(prof,col,n,cx,cz)
def tube(p0,p1,r0,r1,col,n=10,flat=1.0):
    dx,dy,dz=p1[0]-p0[0],p1[1]-p0[1],p1[2]-p0[2]; L=math.sqrt(dx*dx+dy*dy+dz*dz) or 1
    d=(dx/L,dy/L,dz/L); ref=(0,0,1) if abs(d[2])<0.9 else (1,0,0)
    u=(d[1]*ref[2]-d[2]*ref[1],d[2]*ref[0]-d[0]*ref[2],d[0]*ref[1]-d[1]*ref[0])
    ul=math.sqrt(sum(v*v for v in u)) or 1; u=tuple(v/ul for v in u)
    v=(d[1]*u[2]-d[2]*u[1],d[2]*u[0]-d[0]*u[2],d[0]*u[1]-d[1]*u[0]); rings=[]
    for p,r in ((p0,r0),(p1,r1)):
        rings.append([tuple(p[i]+r*(math.cos(2*math.pi*k/n)*u[i]+flat*math.sin(2*math.pi*k/n)*v[i]) for i in range(3)) for k in range(n)])
    tr=[]
    for i in range(n):
        j=(i+1)%n; tr+=quad(rings[0][i],rings[0][j],rings[1][j],rings[1][i],col)
    for i in range(1,n-1):
        tr.append(([rings[1][0],rings[1][i+1],rings[1][i]],col)); tr.append(([rings[0][0],rings[0][i],rings[0][i+1]],col))
    return tr
def prism(x0,x1,y0,y1,z0,z1,col,inset=0.06):
    b=[(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)]
    t=[(x0+inset,y1,z0+inset),(x1-inset,y1,z0+inset),(x1-inset,y1,z1-inset),(x0+inset,y1,z1-inset)]; tr=[]
    for i in range(4):
        j=(i+1)%4; tr+=quad(b[i],b[j],t[j],t[i],col)
    tr+=quad(t[0],t[1],t[2],t[3],col); tr+=quad(b[3],b[2],b[1],b[0],col); return tr

TEAL=["#8FD8C8","#6FC4B2","#A8E4D4","#5AA894"]; VIO=["#9B7FD0","#7A5BA8","#B49AC9","#6B4E9E"]
GOLD="#D9A83C"; GOLD2="#F0BE3E"

def crystal(cx,cy,cz,length,rad,palette,n=6,tilt=(0,0)):
    """Faceted elongated crystal along +Y, per-facet colours, slight tilt."""
    prof=[(0.0,0.001),(0.18,0.72),(0.42,1.0),(0.72,0.62),(1.0,0.001)]
    rings=[]
    for t,rf in prof:
        y=cy+(t-0.42)*length; ox=cx+tilt[0]*(t-0.42)*length; oz=cz+tilt[1]*(t-0.42)*length
        rings.append([(ox+rad*rf*math.cos(2*math.pi*i/n+0.3),y,oz+rad*rf*0.62*math.sin(2*math.pi*i/n+0.3)) for i in range(n)])
    tr=[]
    for k in range(len(rings)-1):
        for i in range(n):
            j=(i+1)%n; tr+=quad(rings[k][i],rings[k][j],rings[k+1][j],rings[k+1][i],C(palette[(i+k)%len(palette)]))
    return tr

def shard(length,rad,palette,lod=0):
    n=6 if lod==0 else 5; cy=length*0.42
    p={"shard_body":crystal(0,cy,0,length,rad,palette,n),
       "shard_core":crystal(0,cy,0,length*0.62,rad*0.45,["#E8F6F0","#D4EFE4"],n)}
    if lod==0:
        p["shard_satellite_a"]=crystal(rad*1.5,cy*0.55,0.02,length*0.38,rad*0.42,palette,n,tilt=(0.35,0))
        p["shard_satellite_b"]=crystal(-rad*1.4,cy*0.8,-0.02,length*0.30,rad*0.36,palette,n,tilt=(-0.3,0.1))
        p["shard_gold_band"]=tube((0,cy-length*0.06,0),(0,cy+length*0.02,0),rad*1.02,rad*1.02,C(GOLD),n,flat=0.62)
    return p,{"anchor_tip":[0,length*0.58+cy,0],"anchor_base":[0,0,0],"anchor_centre":[0,cy,0]}

def blade(lod=0):
    n=7 if lod==0 else 5; p={}
    # blade along -Z from grip at origin height .55, tip -Z (facing), flat facets
    p["blade_crystal"]=crystal(0,0,0,0.95,0.075,TEAL,n)  # placeholder rotated below via transform
    def rot(tris):  # +Y -> -Z, lift to y=0.55, base at z=0.05
        return [([(x,0.55+z*0.0+ (0 if False else 0),0) for x,y,z in vs],c) for vs,c in tris]
    # build directly: crystal axis -Z
    def crystal_z(z0,length,rad,palette):
        prof=[(0.0,0.55),(0.15,0.95),(0.45,1.0),(0.8,0.55),(1.0,0.001)]; rings=[]
        for t,rf in prof:
            z=z0-length*t
            rings.append([(rad*rf*math.cos(2*math.pi*i/n+0.2),0.55+rad*rf*1.5*math.sin(2*math.pi*i/n+0.2),z) for i in range(n)])
        tr=[]
        for k in range(len(rings)-1):
            for i in range(n):
                j=(i+1)%n; tr+=quad(rings[k][i],rings[k][j],rings[k+1][j],rings[k+1][i],C(palette[(i+k)%len(palette)]))
        return tr
    p["blade_crystal"]=crystal_z(-0.10,0.92,0.055,TEAL)
    p["blade_fuller"]=crystal_z(-0.14,0.70,0.026,["#E8F6F0","#BFE8DA"])
    p["guard"]=tube((-0.16,0.55,-0.06),(0.16,0.55,-0.06),0.035,0.035,C(GOLD),9)
    p["guard_gems"]=ball(-0.17,0.55,-0.06,0.045,C("#7FD4C4"),n=9)+ball(0.17,0.55,-0.06,0.045,C("#7FD4C4"),n=9)
    p["grip"]=tube((0,0.55,0.20),(0,0.55,-0.04),0.032,0.036,C("#2A2430"),10)
    p["grip_wrap"]=tube((0,0.55,0.14),(0,0.55,0.10),0.038,0.038,C(GOLD),10)+tube((0,0.55,0.04),(0,0.55,0.0),0.038,0.038,C(GOLD),10)
    p["pommel"]=ball(0,0.55,0.26,0.055,C("#9B7FD0"),sy=1.2,n=10)
    if lod==0:
        p["blade_orbit_shards"]=crystal(0.16,0.78,-0.35,0.30,0.035,VIO,6,tilt=(0.2,0))+crystal(-0.15,0.34,-0.62,0.24,0.030,TEAL,6,tilt=(-0.2,0))
    return p,{"anchor_grip":[0,0.55,0.08],"anchor_tip":[0,0.55,-1.02],"anchor_guard":[0,0.55,-0.06],"anchor_pommel":[0,0.55,0.26]}

def trail_arc(lod=0):
    seg=14 if lod==0 else 8; p={"trail_ribbon":[],"trail_core":[],"trail_motes":[]}
    for i in range(seg):
        t0,t1=i/seg,(i+1)/seg
        def pt(t):
            a=math.radians(-125+215*t); return (1.05*math.cos(a),0.55+1.05*math.sin(a),-0.35*t)
        w0,w1=0.20*(1-t0*0.75),0.20*(1-t1*0.75); a,b=pt(t0),pt(t1)
        col=C(TEAL[i%4] if i%3 else VIO[i%4])
        p["trail_ribbon"]+=quad((a[0],a[1]-w0,a[2]),(b[0],b[1]-w1,b[2]),(b[0],b[1]+w1,b[2]),(a[0],a[1]+w0,a[2]),col)
        p["trail_core"]+=quad((a[0],a[1]-w0*0.4,a[2]-0.012),(b[0],b[1]-w1*0.4,b[2]-0.012),(b[0],b[1]+w1*0.4,b[2]-0.012),(a[0],a[1]+w0*0.4,a[2]-0.012),C("#E8F6F0"))
        if lod==0 and i%2==0: p["trail_motes"]+=crystal(a[0]+0.12,a[1]+0.15,a[2],0.16,0.028,TEAL,5)
    return p,{"anchor_start":[-0.60,0.55+0.86,0],"anchor_end":[0.72,0.55+0.77,-0.35],"anchor_centre":[0,0.55,-0.17]}
def trail_straight(lod=0):
    seg=10 if lod==0 else 6; p={"trail_ribbon":[],"trail_core":[]}
    for i in range(seg):
        t0,t1=i/seg,(i+1)/seg; w0,w1=0.16*(1-t0*0.8),0.16*(1-t1*0.8)
        z0,z1=-1.6*t0,-1.6*t1; y0,y1=0.85-0.25*t0,0.85-0.25*t1
        p["trail_ribbon"]+=quad((-w0,y0,z0),(w0,y0,z0),(w1,y1,z1),(-w1,y1,z1),C(TEAL[i%4]))
        p["trail_ribbon"]+=quad((0,y0-w0,z0),(0,y0+w0,z0),(0,y1+w1,z1),(0,y1-w1,z1),C(VIO[i%4]))
    return p,{"anchor_start":[0,0.85,0],"anchor_end":[0,0.60,-1.6]}
def impact_burst(lod=0):
    spikes=12 if lod==0 else 8; p={"impact_core":ball(0,0.45,0,0.17,C("#E8F6F0"),sy=1.2,n=11),"impact_spikes":[],"impact_shards":[]}
    for i in range(spikes):
        a=2*math.pi*i/spikes; tilt=0.55 if i%2 else 0.25; L=0.85 if i%2 else 0.62
        base=(0.10*math.cos(a),0.45,0.10*math.sin(a)); tip=(L*math.cos(a),0.45+L*tilt,L*math.sin(a))
        p["impact_spikes"]+=tube(base,tip,0.055,0.003,C(TEAL[i%4] if i%3 else VIO[i%4]),6,flat=0.55)
        if lod==0: p["impact_shards"]+=crystal(0.55*math.cos(a+0.26),0.28,0.55*math.sin(a+0.26),0.34,0.045,TEAL if i%2 else VIO,6,tilt=(0.4*math.cos(a),0.4*math.sin(a)))
    ring=[]
    for i in range(20):
        a0,a1=2*math.pi*i/20+0.04,2*math.pi*(i+1)/20-0.04
        ring+=quad((0.72*math.cos(a0),0.04,0.72*math.sin(a0)),(0.72*math.cos(a1),0.04,0.72*math.sin(a1)),
                    (0.84*math.cos(a1),0.04,0.84*math.sin(a1)),(0.84*math.cos(a0),0.04,0.84*math.sin(a0)),C(GOLD if i%2 else GOLD2))
    p["impact_ground_ring"]=ring
    return p,{"anchor_centre":[0,0.45,0],"anchor_ground":[0,0,0]}
def telegraph_ring(lod=0):
    seg=24 if lod==0 else 14; p={"telegraph_ring":[],"telegraph_fill":[],"telegraph_ticks":[]}
    for i in range(seg):
        if i%6==5: continue  # broken ring gaps read as warning
        a0,a1=2*math.pi*i/seg+0.03,2*math.pi*(i+1)/seg-0.03
        def pt(r,a,y=0.03): return (r*math.cos(a),y,r*math.sin(a))
        p["telegraph_ring"]+=quad(pt(0.92,a0),pt(0.92,a1),pt(1.08,a1),pt(1.08,a0),C("#B45A6E" if i%2 else "#9B7FD0"))
        p["telegraph_fill"]+= [([(0,0.015,0),pt(0.92,a0,0.015),pt(0.92,a1,0.015)],C("#6B4E9E" if i%2 else "#5B4390"))]
        if lod==0 and i%3==0:
            am=(a0+a1)/2; p["telegraph_ticks"]+=tube(pt(1.12,am,0.04),pt(1.30,am,0.04),0.035,0.012,C(GOLD2),6)
    return p,{"anchor_centre":[0,0,0],"anchor_radius":[1.08,0,0]}
def telegraph_lane(lod=0):
    p={"lane_fill":[],"lane_edges":[],"lane_chevrons":[]}
    for i in range(8):
        z0,z1=-i*0.4,-(i+1)*0.4
        p["lane_fill"]+=quad((-0.45,0.015,z0),(0.45,0.015,z0),(0.45,0.015,z1),(-0.45,0.015,z1),C("#6B4E9E" if i%2 else "#5B4390"))
        if lod==0 and i%2==0:
            p["lane_chevrons"]+=quad((-0.30,0.035,z0-0.08),(0,0.035,z0-0.30),(0.30,0.035,z0-0.08),(0,0.035,z0-0.18),C(GOLD2))
    p["lane_edges"]+=tube((-0.50,0.04,0),(-0.50,0.04,-3.2),0.04,0.04,C("#B45A6E"),7)+tube((0.50,0.04,0),(0.50,0.04,-3.2),0.04,0.04,C("#B45A6E"),7)
    return p,{"anchor_start":[0,0,0],"anchor_end":[0,0,-3.2]}
def telegraph_cone(lod=0):
    seg=12 if lod==0 else 8; p={"cone_fill":[],"cone_edge":[]}
    for i in range(seg):
        a0,a1=math.radians(-38+76*i/seg),math.radians(-38+76*(i+1)/seg)
        def pt(a): return (2.2*math.sin(a),0.015,-2.2*math.cos(a))
        p["cone_fill"]+=[([(0,0.015,0),pt(a0),pt(a1)],C("#6B4E9E" if i%2 else "#7A5BA8"))]
    for a in (math.radians(-38),math.radians(38)):
        p["cone_edge"]+=tube((0,0.04,0),(2.2*math.sin(a),0.04,-2.2*math.cos(a)),0.04,0.03,C("#B45A6E"),7)
    return p,{"anchor_apex":[0,0,0],"anchor_far":[0,0,-2.2]}
def charge_orb(lod=0):
    p={"orb_core":ball(0,0.55,0,0.19,C("#A8E4D4"),sy=1.15,n=12 if lod==0 else 9),"orb_shards":[],"orb_halo":[]}
    cnt=8 if lod==0 else 5
    for i in range(cnt):
        a=2*math.pi*i/cnt; p["orb_shards"]+=crystal(0.38*math.cos(a),0.55+0.14*math.sin(a*2),0.38*math.sin(a),0.34,0.05,TEAL if i%2 else VIO,6,tilt=(0.3*math.cos(a),0.3*math.sin(a)))
    for s in range(9):
        if s==0: continue
        a0,a1=2*math.pi*s/9+0.12,2*math.pi*(s+1)/9-0.12
        p["orb_halo"]+=tube((0.52*math.cos(a0),0.55+0.30*math.sin(a0),0.30*math.sin(a0)),(0.52*math.cos(a1),0.55+0.30*math.sin(a1),0.30*math.sin(a1)),0.028,0.028,C(GOLD if s%2 else GOLD2),7)
    return p,{"anchor_centre":[0,0.55,0]}

ASSETS={
 "shard_small":lambda lod=0:shard(0.42,0.075,TEAL,lod),
 "shard_medium":lambda lod=0:shard(0.72,0.11,TEAL,lod),
 "shard_large":lambda lod=0:shard(1.15,0.16,VIO,lod),
 "shard_violet":lambda lod=0:shard(0.66,0.10,VIO,lod),
 "crystal_blade":blade,"trail_arc":trail_arc,"trail_straight":trail_straight,
 "impact_burst":impact_burst,"telegraph_ring":telegraph_ring,
 "telegraph_lane":telegraph_lane,"telegraph_cone":telegraph_cone,"charge_orb":charge_orb,
}
built={k:f(0) for k,f in ASSETS.items()}; built_lod={k:f(1) for k,f in ASSETS.items()}

def write_glb(path,name,parts,anchors,col_r=0.5,col_h=1.0):
    nodes=[];meshes=[];accessors=[];bviews=[];buf=bytearray()
    def add_view(data,target=34962):
        while len(buf)%4: buf.append(0)
        off=len(buf);buf.extend(data);bviews.append({"buffer":0,"byteOffset":off,"byteLength":len(data),"target":target});return len(bviews)-1
    def add_mesh(pname,tris,extras=None):
        pos=[];col=[];idx=[]
        for vs,c in tris:
            bi=len(pos)//3
            for v in vs: pos+=list(v);col+=list(c)
            idx+=[bi,bi+1,bi+2]
        pv=add_view(struct.pack("<%df"%len(pos),*pos));cv=add_view(struct.pack("<%df"%len(col),*col));iv=add_view(struct.pack("<%dI"%len(idx),*idx),34963)
        accessors.append({"bufferView":pv,"componentType":5126,"count":len(pos)//3,"type":"VEC3","min":[min(pos[0::3]),min(pos[1::3]),min(pos[2::3])],"max":[max(pos[0::3]),max(pos[1::3]),max(pos[2::3])]})
        accessors.append({"bufferView":cv,"componentType":5126,"count":len(col)//3,"type":"VEC3"})
        accessors.append({"bufferView":iv,"componentType":5125,"count":len(idx),"type":"SCALAR"})
        meshes.append({"name":pname,"primitives":[{"attributes":{"POSITION":len(accessors)-3,"COLOR_0":len(accessors)-2},"indices":len(accessors)-1,"material":0}]})
        node={"name":pname,"mesh":len(meshes)-1}
        if extras: node["extras"]=extras
        nodes.append(node);return len(nodes)-1
    root=[add_mesh(pn,tr) for pn,tr in parts.items() if tr]
    for an,xyz in anchors.items(): nodes.append({"name":an,"translation":xyz});root.append(len(nodes)-1)
    root.append(add_mesh("COL_proxy",lathe([(0,col_r,col_r),(col_h,col_r*0.9,col_r*0.9)],C("#FF00FF"),12),{"collision_proxy":True,"hide_in_game":True,"note":"VFX/telegraph: trigger volume proposal, not solid"}))
    nodes.append({"name":name,"children":root})
    gltf={"asset":{"version":"2.0","generator":"m2_elyrashard1.py python"},"scene":0,"scenes":[{"nodes":[len(nodes)-1]}],
      "nodes":nodes,"meshes":meshes,"accessors":accessors,"bufferViews":bviews,"buffers":[{"byteLength":len(buf)}],
      "materials":[{"name":"vertex_flat","pbrMetallicRoughness":{"metallicFactor":0.0,"roughnessFactor":0.9},"doubleSided":True}],
      "extras":{"units":"metres","up":"+Y","facing":"-Z","candidate_only":True,"vfx_mesh_only_no_animation":True}}
    js=json.dumps(gltf).encode()
    while len(js)%4: js+=b" "
    while len(buf)%4: buf.append(0)
    with open(path,"wb") as f:
        f.write(struct.pack("<III",0x46546C67,2,12+8+len(js)+8+len(buf)));f.write(struct.pack("<II",len(js),0x4E4F534A));f.write(js)
        f.write(struct.pack("<II",len(buf),0x004E4942));f.write(buf)

stats={};all_anchors={}
for name,(parts,anchors) in built.items():
    allv=[v for tr in parts.values() for vs,c in tr for v in vs]
    col_r=max(0.18,max(abs(v[0]) for v in allv)*0.7); col_h=max(v[1] for v in allv)
    write_glb(os.path.join(OUT,name+".glb"),name,parts,anchors,col_r,col_h)
    lp,la=built_lod[name]; write_glb(os.path.join(OUT,name+"_LOD1.glb"),name+"_LOD1",lp,la,col_r,col_h)
    stats[name]={"parts":len(parts),"tris":sum(len(t) for t in parts.values()),
      "lod1_tris":sum(len(t) for t in lp.values()),"ymin":round(min(v[1] for v in allv),3),
      "ymax":round(col_h,3),"part_names":list(parts)}
    all_anchors[name]=anchors; print(name,stats[name]["tris"],stats[name]["lod1_tris"])

# ---- Briarford combat context ----
def roof(x0,x1,y,z0,z1,h,col):
    zm=(z0+z1)/2;tr=[]
    tr+=quad((x0,y,z0),(x1,y,z0),(x1,y+h,zm),(x0,y+h,zm),col);tr+=quad((x1,y,z1),(x0,y,z1),(x0,y+h,zm),(x1,y+h,zm),col)
    tr.append(([(x0,y,z0),(x0,y+h,zm),(x0,y,z1)],col));tr.append(([(x1,y,z1),(x1,y+h,zm),(x1,y,z0)],col));return tr
def house(cx,cz,w,d,h,wall,roofc,night):
    tr=[];x0,x1,z0,z1=cx-w/2,cx+w/2,cz-d/2,cz+d/2
    tr+=prism(x0,x1,0,0.45,z0,z1,C("#8A8578"),0.03);tr+=prism(x0+0.05,x1-0.05,0.45,h,z0+0.05,z1-0.05,C(wall),0.05)
    tr+=roof(x0-0.18,x1+0.18,h,z0-0.18,z1+0.18,0.85,C(roofc))
    for i in range(4):
        t=i/4;tr+=tube((x0-0.15,h+0.85*t,z0-0.18+(d/2+0.18)*t),(x1+0.15,h+0.85*t,z0-0.18+(d/2+0.18)*t),0.035,0.035,C("#5E4C3E"),7)
    for tx in (x0+0.12,cx,x1-0.12): tr+=tube((tx,0.45,z0+0.02),(tx,h-0.05,z0+0.06),0.045,0.045,C("#5C4030"),7)
    tr+=prism(cx-0.22,cx+0.22,0,1.25,z0-0.03,z0+0.06,C("#4F2913"),0.02)
    wc=C("#F0BE62") if night else C("#E8DDBE")
    for wx in (cx-w*0.30,cx+w*0.30):
        tr+=ball(wx,1.25,z0+0.01,0.20,wc,sy=1.15,sz=0.22,n=10)
        tr+=tube((wx,1.02,z0-0.02),(wx,1.48,z0-0.02),0.018,0.018,C("#5C4030"),6)
    return tr
def tree(cx,cz,s,night):
    tr=tube((cx,0,cz),(cx+0.08*s,1.15*s,cz),0.11*s,0.07*s,C("#5C4030"),9)
    cols=["#31402A","#36482E","#2A3824"] if night else ["#4E6136","#5A6E3E","#43562F"]
    for i,(dx,dy,dz,r) in enumerate([(0,1.75,0,0.72),(-0.5,1.35,0.1,0.5),(0.5,1.4,-0.05,0.52)]):
        tr+=ball(cx+dx*s,dy*s,cz+dz*s,r*s,C(cols[i%3]),sy=0.88,n=11)
    return tr
def street(night):
    random.seed(11);tr=ball(0,-0.16,1.3,7.5,C("#2E3A28" if night else "#6E7020"),sy=0.02,sz=0.55,n=18)
    for i in range(130):
        x,z,r=random.uniform(-7,7),random.uniform(-1.8,4.4),random.uniform(0.28,0.55)
        gc=random.choice(["#35422E","#3C4A34","#2E3A28"]) if night else random.choice(["#72751B","#7C7E24","#686C1C","#7A7A30"])
        tr+=ball(x,-0.035,z,r,C(gc),sy=0.10,sz=0.8,n=9)
    for i in range(90):
        t=i/89;z=-2.2+t*5.6;x=0.55*math.sin(t*2.6)+random.uniform(-0.75,0.75)
        tr+=ball(x,0.005,z,random.uniform(0.16,0.30),C("#4A4C44" if night else random.choice(["#939189","#878579","#9A968A"])),sy=0.22,sz=0.85,n=9)
    tr+=house(-3.2,3.5,2.3,1.9,2.0,"#E3D3B4","#6E5A4A",night);tr+=house(3.3,3.7,2.5,2.0,2.15,"#DCC7A4","#63503F",night)
    tr+=house(-0.2,5.0,2.0,1.7,1.8,"#E8DCC0","#75604C",night)
    tr+=tree(-4.3,0.8,1.15,night);tr+=tree(4.4,0.6,1.0,night);tr+=tree(1.9,2.9,0.85,night)
    for bx,bz in [(-1.7,1.1),(2.0,0.9),(-3.6,-0.4),(3.8,-0.3)]:
        tr+=ball(bx,0.28,bz,0.42,C("#36452E" if night else "#55663A"),sy=0.75,n=11)
    for lx_ in (-1.55,1.75):
        tr+=tube((lx_,0,0.75),(lx_,1.85,0.75),0.045,0.035,C("#3A3230"),8)
        tr+=ball(lx_,1.98,0.75,0.14,C("#F0BE62" if night else "#E8DDBE"),sy=1.15,n=10)
        tr+=tube((lx_,2.10,0.75),(lx_,2.24,0.75),0.16,0.02,C("#3A3230"),9)
    tr+=prism(-2.85,-2.4,0,0.45,0.7,1.15,C("#9A7A4E"),0.04)
    tr+=lathe([(0,0.24,0.24),(0.32,0.28,0.28),(0.64,0.24,0.24)],C("#8A653E"),12,cx=2.75,cz=0.85)
    return tr
def load_glb_tris(path):
    data=open(path,"rb").read(); jl=struct.unpack("<I",data[12:16])[0]
    gltf=json.loads(data[20:20+jl]); off=20+jl; bl=struct.unpack("<I",data[off:off+4])[0]; binb=data[off+8:off+8+bl]
    def acc(i):
        a=gltf["accessors"][i]; bv=gltf["bufferViews"][a["bufferView"]]; o=bv.get("byteOffset",0)
        ncomp={"SCALAR":1,"VEC3":3}[a["type"]]; fmt="I" if a["componentType"]==5125 else "f"
        vals=struct.unpack("<%d%s"%(a["count"]*ncomp,fmt),binb[o:o+a["count"]*ncomp*4])
        return [vals[i:i+ncomp] for i in range(0,len(vals),ncomp)] if ncomp>1 else list(vals)
    tris=[]
    for node in gltf["nodes"]:
        if "mesh" not in node or node["name"].startswith("COL"): continue
        prim=gltf["meshes"][node["mesh"]]["primitives"][0]
        pos=acc(prim["attributes"]["POSITION"]); col=acc(prim["attributes"]["COLOR_0"]); idx=acc(prim["indices"])
        for i in range(0,len(idx),3):
            tris.append(([tuple(pos[idx[i+k]]) for k in range(3)],tuple(col[idx[i]])))
    return tris
elyra_path=os.path.join(WS,"m2elyrakey1","elyra_attack_strike.glb")
elyra=load_glb_tris(elyra_path) if os.path.exists(elyra_path) else []
print("elyra context tris",len(elyra))

def render(items,path,W=480,H=270,night=False,gy=238,labels=None):
    img=Image.new("RGB",(W,H),tuple(int(v*255) for v in C("#263650" if night else "#C3CFB8")))
    d=ImageDraw.Draw(img);yaw=math.radians(-20);polys=[]
    for tris,ox,oy,oz,sc in items:
        for vs,c in tris:
            pts=[];depth=0
            for (x,y,z) in vs:
                X,Z=x+ox,z+oz;rx=X*math.cos(yaw)-Z*math.sin(yaw);rz=X*math.sin(yaw)+Z*math.cos(yaw)
                pts.append((W/2+rx*sc,gy-(y+oy)*sc-rz*sc*0.30));depth+=rz
            (x1,y1,z1),(x2,y2,z2),(x3,y3,z3)=vs
            ux,uy,uz=x2-x1,y2-y1,z2-z1;vx,vy,vz=x3-x1,y3-y1,z3-z1
            nx,ny,nz=uy*vz-uz*vy,uz*vx-ux*vz,ux*vy-uy*vx;nl=math.sqrt(nx*nx+ny*ny+nz*nz) or 1
            li=0.72+0.30*max(0,(nx*0.4+ny*0.75-nz*0.5)/nl)
            if night: li*=0.62
            polys.append((depth,pts,tuple(min(255,int(v*255*li)) for v in c)))
    polys.sort(key=lambda p:-p[0])
    for _,pts,col in polys: d.polygon(pts,fill=col)
    if night:
        glow=Image.new("RGBA",(W,H),(0,0,0,0));gd=ImageDraw.Draw(glow)
        for gx in (W/2-150,W/2+165): gd.ellipse([gx-70,gy-150,gx+70,gy+10],fill=(240,190,98,42))
        gd.ellipse([W/2-60,gy-170,W/2+80,gy-20],fill=(127,212,196,36))
        img=Image.alpha_composite(img.convert("RGBA"),glow).convert("RGB");d=ImageDraw.Draw(img)
    if labels:
        for txt,x in labels: d.text((x,H-16),txt,fill=(240,235,220) if night else (50,40,30))
    img.save(path);return img
def flat(parts): return [t for tr in parts.values() for t in tr]
placements=[]
for night,tag in ((False,"day"),(True,"night")):
    items=[(street(night),0,0,0,80),
      (flat(built["telegraph_ring"][0]),1.15,0,-0.55,80),
      (flat(built["telegraph_lane"][0]),-1.95,0,0.7,80),
      (elyra,-0.55,0,-0.15,80),
      (flat(built["trail_arc"][0]),-0.55,0.35,-0.55,80),
      (flat(built["shard_medium"][0]),0.55,0.75,-0.75,80),
      (flat(built["shard_small"][0]),-1.45,1.15,-0.5,80),
      (flat(built["shard_violet"][0]),0.05,1.35,-0.9,80),
      (flat(built["impact_burst"][0]),1.15,0,-0.55,80),
      (flat(built["charge_orb"][0]),-1.95,0.85,0.35,80)]
    render(items,os.path.join(OUT,f"proof_scene_480x270_{tag}.png"),night=night)
placements=[{"asset":"elyra_attack_strike (m2elyrakey1 reuse, proof only)","x":-0.55,"z":-0.15},
 {"asset":"trail_arc","x":-0.55,"y":0.35,"z":-0.55},{"asset":"telegraph_ring+impact_burst","x":1.15,"z":-0.55},
 {"asset":"telegraph_lane","x":-2.3,"z":0.9},{"asset":"shard_medium","x":0.55,"y":0.75,"z":-0.75},
 {"asset":"shard_small","x":-1.45,"y":1.15,"z":-0.5},{"asset":"shard_violet","x":0.05,"y":1.35,"z":-0.9},
 {"asset":"charge_orb","x":-2.15,"y":0.9,"z":0.35}]
names=list(ASSETS);items=[];labels=[]
for i,n in enumerate(names):
    ox=-5.5+(i%6)*2.2; oy=0 if i<6 else -1.75
    items.append((flat(built[n][0]),ox,oy,0,62));labels.append((n,int(560+ox*72*0.94)-38))
# two-row preview: render manually offset via oy in items, labels bottom only approx
render(items,os.path.join(OUT,"preview_sheet.png"),W=1120,H=420,gy=185)
json.dump(stats,open(os.path.join(OUT,"stats.json"),"w"),indent=1)
json.dump(all_anchors,open(os.path.join(OUT,"anchors.json"),"w"),indent=1)
json.dump({"placements":placements,"context":"Briarford street backdrop in-script; Elyra strike reused from m2elyrakey1 GLB for proof scale only, not in pack"},
 open(os.path.join(OUT,"scene_placements.json"),"w"),indent=1)
spec={"status":"PROPOSAL candidate only, not gameplay-approved, timings untested in engine",
 "ch1_ruling":"one crystal blade in Ch1, shard attacks only, forms later (A-114 partial)",
 "sequence":[{"phase":"telegraph","mesh":"telegraph_ring/lane/cone","t_s":[0.0,0.45],"note":"fill alpha/scale-in engine-side; mesh is static"},
  {"phase":"charge","mesh":"charge_orb + shard_small orbit","t_s":[0.0,0.35]},
  {"phase":"strike","mesh":"crystal_blade + trail_arc","t_s":[0.45,0.62],"note":"trail fade/scale engine-side"},
  {"phase":"projectile","mesh":"shard_medium (trail_straight behind)","t_s":[0.5,0.9],"speed_mps_proposal":14},
  {"phase":"impact","mesh":"impact_burst","t_s":[0.9,1.15],"note":"spike scale-out + fade engine-side"}],
 "anchors":"see anchors.json per asset; COL_proxy = trigger volume proposal, hide_in_game",
 "lod":"_LOD1 = fewer facets/spikes/segments, same anchors"}
json.dump(spec,open(os.path.join(OUT,"attack_spec.json"),"w"),indent=1)
print("proofs+spec done")
