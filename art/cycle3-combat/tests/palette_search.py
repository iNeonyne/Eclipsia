#!/usr/bin/env python3
"""Search standard-palette candidates vs visual-qa grounds/thresholds."""
import itertools, numpy as np
def lin(c):
    c=np.asarray(c,float); return np.where(c<=0.04045,c/12.92,((c+0.055)/1.055)**2.4)
def lum(c):
    l=lin(c); return float(.2126*l[0]+.7152*l[1]+.0722*l[2])
def con(a,b):
    x,y=lum(a),lum(b); return (max(x,y)+.05)/(min(x,y)+.05)
def hexc(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
G={"marble":hexc("#E8E0CC"),"dark":hexc("#38312A"),"grass":hexc("#5A7A3A"),
   "corruption":hexc("#6B2FA0"),"white":(1,1,1),"near_black":hexc("#17141A")}
CVD={"protan":[[.152286,1.052583,-.204868],[.114503,.786281,.099216],[-.003882,-.048116,1.051998]],
"deutan":[[.367322,.860646,-.227968],[.280085,.672501,.047413],[-.011820,.042940,.968881]],
"tritan":[[1.255528,-.076749,-.178779],[-.078411,.930809,.147602],[.004733,.691367,.303967]]}
def cvd(c,k): return tuple(np.clip(np.asarray(CVD[k])@np.asarray(c),0,1))
def comp(f,a,b): return tuple(a*np.asarray(f)+(1-a)*np.asarray(b))
def score(fill,dark,bright):
    # early progress bright x0.85 worst case; lock x1.35 clipped
    worst_edge=9; worst_cvd=9; worst_fill=9
    for g in G.values():
        for m in (0.85,1.35):
            br=tuple(min(1,x*m) for x in bright)
            worst_edge=min(worst_edge,max(con(dark,g),con(br,g)))
            for k in CVD: worst_cvd=min(worst_cvd,max(con(cvd(dark,k),cvd(g,k)),con(cvd(br,k),cvd(g,k))))
        on=comp(fill,0.62*0.80,g); off=comp(fill,0.62*0.80*0.22,g)
        worst_fill=min(worst_fill,max(con(on,g),con(on,off)))
    # sweep: no gray ground defeats both (early bright)
    br=tuple(min(1,x*0.85) for x in bright)
    # analytic sweep: dark fails for ground lum < 3*(Ld+.05)-.05 (above dark)
    # and bright fails for ground lum > (Lb+.05)/3-.05 (below bright);
    # a failing interval exists iff those bounds cross.
    lo=3*(lum(dark)+.05)-.05; hi=(lum(br)+.05)/3-.05
    fail=max(0.0,lo-hi)  # luminance-width of both-fail interval
    return worst_edge,worst_cvd,worst_fill,fail,con(dark,br)
old=((1,.32,.28),(.30,.04,.22),(1,.78,.55))
print("old",score(*old))
best=[]
for fr,fg,fb in itertools.product([1.0],[.10,.16,.22,.28],[.06,.12,.18]):
 for dr,dg,db in itertools.product([.14,.18,.22],[.01,.03],[.04,.08,.12]):
  for br_,bg,bb in itertools.product([1.0],[.82,.88,.94],[.62,.72,.82]):
    s=score((fr,fg,fb),(dr,dg,db),(br_,bg,bb))
    # constraints: sweep 0, cvd>=3.1, edge>=3.2; maximise min(fill,1.6)+margins, prefer fill hue distance from signature (b low)
    if s[3]==0 and s[1]>=3.05 and s[0]>=3.15:
        best.append((min(s[2],1.7)+0.3*min(s[0],4)+0.2*min(s[1],4)-fb,(fr,fg,fb),(dr,dg,db),(br_,bg,bb),s))
for b in sorted(best,reverse=True)[:12]: print(b)
