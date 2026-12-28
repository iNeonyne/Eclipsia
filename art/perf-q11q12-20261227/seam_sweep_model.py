#!/usr/bin/env python3
"""Deterministic West streaming seam-sweep MODEL (not engine, not device).
Mirrors StreamingConfig/StreamingManager rules read 2026-12-27:
 cell 32u, LoadRadius 1 (Chebyshev 3x3), UnloadRadius 2, PredictSeconds 2.0,
 MaxPredictSpeed = RunSpeed 5.2*1.6 = 8.32 u/s, MinResidency 5 s,
 ActivationBudget 2/tick @60Hz, loader MaxConcurrentLoads 2,
 MaxResidentAddressableCells 13. Camera half-width 6.0*2.17=13.02u,
 half-height 6.0u, lookahead 1.2u. Dash 3.6u/0.32s, cooldown 0.55s.
Grid modelled as 4x4 cells x,y in -2..1 (offset-invariant; proof subset
(-1,-1)..(0,0) sits centre). Desired set clipped to grid for residency;
unclipped desired also reported (manager does not clip; loader treats
outside-region cells as empty readiness).
Load latency scenarios: 0.5 s (p95 target) and 1.5 s (assumed worst).
Pop-in proxy: a camera-rect cell not yet Active (load+activate incomplete).
"""
import json, math
CELL=32.0; LOAD_R=1; UNLOAD_R=2; PRED_S=2.0; MAX_PRED=8.32; MIN_RES=5.0
RUN=5.2; CAM_HW=13.02; CAM_HH=6.0; CONC=2; CAP=13; DT=1/60
GRID={(x,y) for x in range(-2,2) for y in range(-2,2)}

def cell_of(p): return (math.floor(p[0]/CELL), math.floor(p[1]/CELL))
def cheb(a,b): return max(abs(a[0]-b[0]),abs(a[1]-b[1]))
def desired(pos,vel):
    cur=cell_of(pos); s={(cur[0]+dx,cur[1]+dy) for dx in(-1,0,1) for dy in(-1,0,1)}
    sp=math.hypot(*vel)
    v=vel if sp<=MAX_PRED or sp==0 else (vel[0]*MAX_PRED/sp, vel[1]*MAX_PRED/sp)
    end=(pos[0]+v[0]*PRED_S, pos[1]+v[1]*PRED_S)
    reach=math.hypot(end[0]-pos[0],end[1]-pos[1])
    steps=max(1,math.ceil(reach/(CELL*0.5)))
    for i in range(1,steps+1):
        s.add(cell_of((pos[0]+(end[0]-pos[0])*i/steps, pos[1]+(end[1]-pos[1])*i/steps)))
    return s
def cam_cells(pos):
    lo=cell_of((pos[0]-CAM_HW,pos[1]-CAM_HH)); hi=cell_of((pos[0]+CAM_HW,pos[1]+CAM_HH))
    return {(x,y) for x in range(lo[0],hi[0]+1) for y in range(lo[1],hi[1]+1)} & GRID

def simulate(path, latency):
    """path: list of (t,pos,vel) sampled at DT. Returns metrics."""
    resident={}   # cell -> requested_at
    active=set(); loading={}  # cell -> done_t
    queue=[]; loads=0; reloads=0; seen=set(); evictions=0
    max_res=0; max_des=0; max_des_unclipped=0; popin_ticks=0; first_popin=None; popin_after_warmup=0; max_queue=0
    view_ready_t=None
    for t,pos,vel in path:
        des_u=desired(pos,vel); des=des_u & GRID; cur=cell_of(pos)
        max_des=max(max_des,len(des)); max_des_unclipped=max(max_des_unclipped,len(des_u))
        # completions -> active (activation budget 2/tick is not binding at
        # <=2 concurrent loads; recorded as assumption)
        for c in [c for c,d in loading.items() if d<=t]:
            del loading[c]; active.add(c)
        # request newly desired, nearest first, respecting resident cap 13
        for c in sorted(des-resident.keys(), key=lambda c:(cheb(c,cur),c)):
            if len(resident)>=CAP: break
            resident[c]=t; queue.append(c); loads+=1
            if c in seen: reloads+=1
            seen.add(c)
        max_queue=max(max_queue,len(queue))
        while queue and len(loading)<CONC:
            c=queue.pop(0); loading[c]=t+latency
        # evict beyond unload ring after min residency (manager rule)
        for c in list(resident):
            if c not in des and cheb(c,cur)>UNLOAD_R and t-resident[c]>=MIN_RES and c not in loading and c not in queue:
                del resident[c]; active.discard(c); evictions+=1
        max_res=max(max_res,len(resident))
        vis=cam_cells(pos)
        if not vis<=active:
            popin_ticks+=1
            if first_popin is None: first_popin=round(t,2)
            if t>=3.0: popin_after_warmup+=1
        elif view_ready_t is None and t>0:
            view_ready_t=round(t,2)
    return {"max_resident_cells":max_res,"max_desired_clipped":max_des,
            "max_desired_unclipped":max_des_unclipped,"loads":loads,
            "reloads":reloads,"evictions":evictions,
            "popin_ticks":popin_ticks,"popin_seconds":round(popin_ticks*DT,2),
            "first_popin_t":first_popin,"popin_seconds_after_3s_warmup":round(popin_after_warmup*DT,2),"max_load_queue":max_queue,"view_ready_t":view_ready_t,
            "end_resident":len(resident)}

def route(points, speed, dash=False, dwell_end=8.0):
    """Polyline at constant speed; dash=True alternates dash burst + run
    (avg speed computed, velocity reported as instantaneous for prediction)."""
    path=[]; t=0.0
    # warm-up dwell at start so initial ring loads (cold start measured separately)
    for i in range(int(3.0/DT)):
        path.append((t,points[0],(0.0,0.0))); t+=DT
    for a,b in zip(points,points[1:]):
        dist=math.hypot(b[0]-a[0],b[1]-a[1]); ux,uy=(b[0]-a[0])/dist,(b[1]-a[1])/dist
        travelled=0.0
        while travelled<dist:
            if dash:
                cyc=(t % 0.87); sp=3.6/0.32 if cyc<0.32 else RUN
            else: sp=speed
            step=min(sp*DT,dist-travelled); travelled+=step
            path.append((t,(a[0]+ux*travelled,a[1]+uy*travelled),(ux*sp,uy*sp))); t+=DT
    for i in range(int(dwell_end/DT)):
        path.append((t,points[-1],(0.0,0.0))); t+=DT
    return path

C=lambda x,y:((x+0.5)*CELL,(y+0.5)*CELL)  # cell centre
routes={
 "S1_cardinal_EW_row0": route([C(-2,0),C(1,0)],RUN),
 "S1_cardinal_NS_col0": route([C(0,-2),C(0,1)],RUN),
 "S2_diagonal_SW_NE": route([C(-2,-2),C(1,1)],RUN),
 "S2_diagonal_NW_SE": route([C(-2,1),C(1,-2)],RUN),
 "S3_dash_chain_EW": route([C(-2,0),C(1,0)],RUN,dash=True),
 "S4_border_pacing_60s": None,
 "S6_fast_travel_cold": None,
}
# S4: oscillate +-2u across seam x=0 at y=16 for 60 s at run speed
p=[]; t=0.0
for i in range(int(3.0/DT)): p.append((t,(-2.0,16.0),(0,0))); t+=DT
x=-2.0; direction=1
for i in range(int(60/DT)):
    x+=direction*RUN*DT
    if x>2: direction=-1
    if x<-2: direction=1
    p.append((t,(x,16.0),(direction*RUN,0))); t+=DT
routes["S4_border_pacing_60s"]=p
# S6: cold teleport to sanctuary cell (0,0) centre, no warm-up
p=[]; t=0.0
for i in range(int(12/DT)): p.append((t,C(0,0),(0,0))); t+=DT
routes["S6_fast_travel_cold"]=p

results={}
for name,path in routes.items():
    results[name]={f"latency_{lat}s":simulate(path,lat) for lat in (0.5,1.5)}

# Analytic seam lead times: new far column desired at seam crossing,
# visible when within CAM_HW; lead distance = CELL-CAM_HW = 18.98u.
lead_dist=CELL-CAM_HW
dash_avg=(3.6+RUN*0.55)/0.87
results["_analytic"]={
 "lead_distance_u":round(lead_dist,2),
 "lead_time_run_s":round(lead_dist/RUN,2),
 "dash_cycle_avg_speed_u_s":round(dash_avg,2),
 "lead_time_dash_chain_s":round(lead_dist/dash_avg,2),
 "predict_reach_run_u":round(PRED_S*RUN,2),
 "predict_reach_capped_u":round(PRED_S*MAX_PRED,2),
 "cell_crossing_run_s":round(CELL/RUN,2),
 "note":"model only; activation toggle, scene deserialization, bundle IO and GPU upload NOT modelled — device NOT RUN"}
print(json.dumps(results,indent=2,sort_keys=True))
