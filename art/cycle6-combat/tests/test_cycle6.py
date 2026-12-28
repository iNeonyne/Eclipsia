#!/usr/bin/env python3
"""Cycle-6 combat acceptance (headless proxy, NOT in-engine/device).
Carries cycle-5 parity + drawn=strike, adds: Signature hue actually
drawn (Core palette + view tier select), shard-pool conservation
(JSON == C# mirror == 12 in every state incl. ultimates), grayscale/
CVD/phone-scale readability numbers, telegraph caps/floor pins."""
import json, math, os, re, sys
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.environ.get("ECLIPSIA_ROOT",os.path.join(HERE,"..","copy"))
SPEC=os.environ.get("ECLIPSIA_SPEC",os.path.join(HERE,"..","spec"))
def read(p):
    fp=os.path.join(ROOT,p)
    return open(fp).read() if os.path.exists(fp) else ""
vol=read("Assets/Core/Combat/TelegraphVolume.cs")
view=read("Assets/Presentation/TelegraphView.cs")
selft=read("Assets/Core/Combat/TelegraphVolumeSelfTests.cs")
pool_cs=read("Assets/Core/Combat/ShardPool.cs")
fails=[]
def check(name,ok,detail):
    print(("PASS " if ok else "FAIL ")+name+" "+detail)
    if not ok: fails.append(name)

# --- carried cycle-5 parity pins
check("parity_decorrelated_formula","((x + (y >> 1)) & 1) == 1" in vol,"(x+(y>>1))&1")
check("view_consumes_core_pattern","TelegraphFillPattern.ToneScale" in view
      and "((x + y) & 1)" not in view and "int[,] bayer" not in view,"single-source pattern")
BAYER=[[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]
def is_on(x,y,c): return (BAYER[y&3][x&3]+.5)/16<c
def is_dark(x,y): return ((x+(y>>1))&1)==1
TIERS=[("Light",.17),("Standard",.33),("Heavy",.61),("Signature",.78)]
for name,cov in TIERS:
    on=[(x,y) for y in range(16) for x in range(16) if is_on(x,y,cov)]
    dark=sum(is_dark(x,y) for x,y in on)
    check(f"parity_{name}",1/3<=dark/len(on)<=2/3,f"dark {dark}/{len(on)}")

# --- Q-9 Signature hue: exists in Core, view selects by tier, no literal
check("signature_hue_in_core","SignatureFillR = 0.80f" in vol
      and "SignatureFillG = 0.22f" in vol and "SignatureFillB = 0.45f" in vol,
      "magenta in TelegraphPalette")
check("signature_hue_drawn_by_tier","_tier == TelegraphTier.Signature" in view
      and "? SignatureFillColor : FillColor" in view
      and "_tier = tier;" in view,"view selects hue by tier")
check("signature_no_view_literal","new Color(0.85f" not in view
      and "TelegraphPalette.SignatureFillR" in view,"alias, never literal")
check("signature_selftest_pin","signature fill hue does not separate" in selft,
      "C# self-test pins separation")

# --- contrast / grayscale / CVD (progress-0 alpha, worst core ground)
def const(n):
    m=re.search(n+r"\s*=\s*([\d.]+)f",vol)
    return float(m.group(1)) if m else 0.0
fill=tuple(const("Fill"+c) for c in "RGB")
sig=tuple(const("SignatureFill"+c) for c in "RGB")
scale,cap=const("FillDarkCellScale"),const("FillAlphaCap")
def lin(c):
    c=np.asarray(c,float); return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def lum(c):
    l=lin(c); return float(.2126*l[0]+.7152*l[1]+.0722*l[2])
def con(a,b):
    x,y=lum(a),lum(b); return (max(x,y)+.05)/(min(x,y)+.05)
def hexc(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
G={"marble":hexc("#E8E0CC"),"dark":hexc("#38312A"),"grass":hexc("#5A7A3A"),
   "corruption":hexc("#6B2FA0"),"white":(1,1,1),"near_black":hexc("#17141A")}
CVD={"deutan":[[.367322,.860646,-.227968],[.280085,.672501,.047413],[-.011820,.042940,.968881]],
     "protan":[[.152286,1.052583,-.204868],[.114503,.786281,.099216],[-.003882,-.048116,1.051998]],
     "tritan":[[1.255528,-.076749,-.178779],[-.078411,.930809,.147602],[.004733,.691367,.303900]]}
def cvd(c,k): return tuple(np.clip(np.array(CVD[k])@np.array(c),0,1))
a=cap*0.80
def comp(c,al,g): return tuple(al*np.asarray(c)+(1-al)*np.asarray(g))
for name,cov in TIERS:
    hue=sig if name=="Signature" else fill
    worst=9; worst_cvd=9
    for g in G.values():
        cells=[comp(tuple((scale if d else 1)*v for v in hue),a,g) for d in (False,True)]
        worst=min(worst,max([con(c,g) for c in cells]+[con(cells[0],cells[1])]))
        for k in CVD:
            cc=[cvd(c,k) for c in cells]; gg=cvd(g,k)
            worst_cvd=min(worst_cvd,max([con(c,gg) for c in cc]+[con(cc[0],cc[1])]))
    check(f"fill_area_{name}>=1.4",worst>=1.4,f"worst={worst:.3f}")
    check(f"fill_area_{name}_cvd>=1.4",worst_cvd>=1.4,f"worst_cvd={worst_cvd:.3f}")
# grayscale: signature vs standard fill luminance separation
check("signature_vs_standard_grayscale",con(sig,fill)>=1.5,
      f"ratio={con(sig,fill):.3f}")
for k in CVD:
    check(f"signature_vs_standard_{k}",con(cvd(sig,k),cvd(fill,k))>=1.3,
          f"ratio={con(cvd(sig,k),cvd(fill,k)):.3f}")
# phone scale: edge widths at 42px/u (720p ref) and 63px/u
for name,w in [("Light",.055),("Standard",.060),("Heavy",.080),("Signature",.105)]:
    check(f"edge_phone_{name}",w*42>=2.0 and (f"{w:.3f}f" in vol or f"{w:.2f}f" in vol),
          f"{w*42:.2f}px@42px/u {w*63:.2f}px@63px/u")

# --- caps / floor pins in copy + spec
check("cap_3_telegraphs","MaxSimultaneous" in vol and "ClampSlot" in vol,"<=3 combined")
spec=open(os.path.join(SPEC,"SPEC.md")).read() if os.path.exists(os.path.join(SPEC,"SPEC.md")) else ""
for token in ["≤3 simultaneous telegraphs","≤6","0.45","1.05","never below 1 HP",
              "12-shard","Dawnbrand","Gate 1A"]:
    check(f"spec_token_{token[:18]}",token in spec,f"spec contains {token!r}")

# --- shard pool conservation: JSON == C# == 12 everywhere
data=json.load(open(os.path.join(SPEC,"shard-pool.json")))
check("pool_declared",data["pool"]["total"]==12 and data["pool"]["L"]==4
      and data["pool"]["M"]==5 and data["pool"]["S"]==3,"4L/5M/3S=12")
ids=[s["id"] for s in data["states"]]
check("pool_states_cover_kit",len(ids)==18 and len(set(ids))==18,f"{len(ids)} states")
for s in data["states"]:
    t=[sum(r[i] for r in s["roles"].values()) for i in range(3)]
    check(f"pool_{s['id']}",t==[4,5,3],f"L/M/S={t} total={sum(t)}")
    check(f"pool_cs_{s['id']}",f'"{s["id"]}"' in pool_cs,"in C# mirror")
# C# role counts match JSON (parse R(l,m,s) per state block)
blocks=re.split(r'new State\("',pool_cs)[1:]
cs_states={}
for b in blocks:
    sid=b.split('"')[0]
    cs_states[sid]=sorted(tuple(map(int,m)) for m in
        re.findall(r'R\((\d+), (\d+), (\d+)\)',b))
for s in data["states"]:
    want=sorted(tuple(r) for r in s["roles"].values())
    check(f"pool_match_{s['id']}",cs_states.get(s["id"])==want,
          f"cs={cs_states.get(s['id'])} json={want}")
check("pool_no_echo",all("echo" not in r for s in data["states"] for r in s["roles"])
      and "TotalShards = 12" in pool_cs,"no echo shards; ult from pool")
ult=[s for s in data["states"] if s["id"].startswith("ult_")]
check("ult_states_present",len(ult)==4
      and all(any("wing" in r for r in s["roles"]) for s in ult),
      "3 ults + sword-aegis, wings from pool")

# --- drawn=strike sampling (replica, carried)
PR,SEG,PB=.3,96,.25
def arc(cx,cy,r,start,sweep,seg,end):
    steps=seg if end else seg-1
    return [(cx+math.cos(start+sweep*i/seg)*r,cy+math.sin(start+sweep*i/seg)*r)
            for i in range(steps+1)]
def outline(shape,d,reach=0,arc_deg=0,hw=0,inner=0,length=0):
    if shape=="Circle": return arc(0,0,reach+PR,0,2*math.pi,SEG,False),None
    if shape=="Ring":
        return (arc(0,0,reach+PR,0,2*math.pi,SEG,False),
                arc(0,0,inner-PR,0,-2*math.pi,SEG,False) if inner-PR>.001 else None)
    if shape=="Line":
        px,py=-d[1],d[0]; h=hw+PR
        back=(-d[0]*PR,-d[1]*PR); front=(d[0]*(length+PR),d[1]*(length+PR))
        return [(back[0]-px*h,back[1]-py*h),(front[0]-px*h,front[1]-py*h),
                (front[0]+px*h,front[1]+py*h),(back[0]+px*h,back[1]+py*h)],None
    drawn,pblank=reach+PR,PR+PB; half=math.radians(arc_deg)/2
    if arc_deg>=360 or drawn<=pblank:
        return arc(0,0,max(drawn,pblank),0,2*math.pi,SEG,False),None
    f=math.atan2(d[1],d[0])
    return (arc(0,0,drawn,f-half,2*half,SEG,True)
            +arc(0,0,pblank,f+half,2*math.pi-2*half,max(8,SEG//2),True)),None
def contains(shape,d,p,reach=0,arc_deg=0,hw=0,inner=0,length=0):
    dist=math.hypot(*p)
    if shape=="Circle": return dist<=reach+PR
    if shape=="Ring": return inner-PR<=dist<=reach+PR
    if shape=="Line":
        along=p[0]*d[0]+p[1]*d[1]; lat=abs(p[0]*d[1]-p[1]*d[0])
        return -PR<=along<=length+PR and lat<=hw+PR
    if dist<=PR+PB: return True
    if dist-PR>reach: return False
    return (d[0]*p[0]+d[1]*p[1])/dist>=math.cos(math.radians(arc_deg)/2)-1e-6
def in_poly(pts,poly):
    poly=np.asarray(poly,float); x,y=pts[:,0],pts[:,1]
    inside=np.zeros(len(pts),bool)
    for i in range(len(poly)):
        x1,y1=poly[i]; x2,y2=poly[(i+1)%len(poly)]
        cr=(y1>y)!=(y2>y)
        xint=np.where(cr,(x2-x1)*(y-y1)/((y2-y1) or 1e-12)+x1,0)
        inside^=cr&(x<xint)
    return inside
CASES=[("Circle",dict(reach=3.4)),("Ring",dict(reach=4.2,inner=1.8)),
       ("Cone",dict(reach=3.6,arc_deg=130)),("Line",dict(length=3.2,hw=.7))]
rng=np.random.default_rng(20261227)
for shape,kw in CASES:
    far=0; total=0
    for rot in range(16):
        ang=rot*math.pi/8; d=(math.cos(ang),math.sin(ang))
        pts=rng.uniform(-5,5,(3000,2)); total+=len(pts)
        outer,hole=outline(shape,d,**kw)
        dr=in_poly(pts,outer)
        if hole: dr&=~in_poly(pts,hole)
        st=np.array([contains(shape,d,tuple(p),**kw) for p in pts])
        bad=pts[dr!=st]
        if len(bad):
            dv=np.full(len(bad),1e9)
            for loop in [outer]+([hole] if hole else []):
                aa=np.asarray(loop,float); bb=np.roll(aa,-1,axis=0); ab=bb-aa
                t=np.clip(((bad[:,None,:]-aa[None])*ab[None]).sum(-1)
                          /(ab*ab).sum(-1)[None],0,1)
                proj=aa[None]+t[:,:,None]*ab[None]
                dv=np.minimum(dv,np.sqrt(((bad[:,None,:]-proj)**2).sum(-1)).min(1))
            far+=int((dv>.02).sum())
    check(f"drawn_eq_strike_{shape}",far==0,f"samples={total} far={far}")
print(f"{'ALL PASS' if not fails else 'FAILURES: '+str(fails)}")
sys.exit(1 if fails else 0)
