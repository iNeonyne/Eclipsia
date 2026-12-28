#!/usr/bin/env python3
"""Measured maker QC for Q-5 fix pack. Fails loudly; maker != final QC."""
import json, os, sys
from PIL import Image

OUT=os.path.dirname(os.path.abspath(__file__))
# file -> (rows, cols, cell_w, cell_h, expected_peak_frame or None, alpha_rule)
SHEETS={
 "vfx_dawnbrand_directional_sheet.png":(1,8,512,384,3,"hard"),
 "vfx_dual_blade_distinct_sheet.png":(4,8,384,320,3,"hard"),
 "vfx_hit_feedback_distinct_sheet.png":(4,6,256,256,1,"hard"),
 "vfx_heal_ring_ground_sheet.png":(1,8,512,320,None,"hard"),
 "vfx_heal_motes_above_sheet.png":(1,8,512,320,None,"hard"),
 "vfx_cleanse_pool_ground_sheet.png":(1,8,640,384,0,"hard"),
 "vfx_cleanse_edge_sheet.png":(1,8,640,384,4,"hard"),
 "vfx_boss_telegraph_fill_sheet.png":(2,4,640,384,None,"capped"),
 "vfx_boss_telegraph_edge_sheet.png":(2,4,640,384,None,"hard"),
 "vfx_boss_impact_corruption_sheet.png":(2,8,640,384,2,"hard"),
 "vfx_dash_streaks_sheet.png":(1,5,512,256,0,"hard"),
 "vfx_ambient_sheet.png":(4,6,256,256,None,"hard"),
 "vfx_dissolve_sheet.png":(1,6,256,320,None,"hard"),
 "element_identity_board.png":(1,4,384,320,None,"hard"),
 "vfx_reduced_effects_sheet.png":(6,4,384,256,None,"hard"),  # rows 3-4 static by design
}
def frames(name):
    rows,cols,cw,ch,peak,rule=SHEETS[name]
    img=Image.open(os.path.join(OUT,name)).convert("RGBA")
    assert img.size==(cols*cw,rows*ch), (name,img.size)
    out=[]
    for r in range(rows):
        row=[]
        for c in range(cols):
            fr=img.crop((c*cw,r*ch,(c+1)*cw,(r+1)*ch))
            a=fr.getchannel("A"); hist=a.histogram()
            opaque=sum(hist[1:]); alphas=[i for i,v in enumerate(hist) if v]
            # colour census on opaque px
            red=purp=mint=gold=white=0
            for cnt,(R,G,B,A) in (fr.getcolors(maxcolors=1000000) or []):
                    if A==0: continue
                    if R>180 and G<110 and B<110: red+=cnt
                    if B>120 and R>60 and G<110 and B>R: purp+=cnt
                    if G>150 and R<190 and B<200 and G>R+20: mint+=cnt
                    if R>200 and 130<G<235 and B<160: gold+=cnt
                    if R>240 and G>240 and B>240: white+=cnt
            bbox=a.getbbox()
            margin=min(bbox[0],bbox[1],cw-bbox[2],ch-bbox[3]) if bbox else -1
            row.append(dict(opaque=opaque,alphas=alphas,margin=margin,
                            red=red,purple=purp,mint=mint,gold=gold,white=white))
        out.append(row)
    return out

qc={}; failures=[]
for name,(rows,cols,cw,ch,peak,rule) in SHEETS.items():
    data=frames(name); qc[name]=data
    for r,row in enumerate(data):
        for c,fr in enumerate(row):
            if fr["opaque"]==0: failures.append(f"{name} r{r}c{c} empty")
            if fr["margin"]<2: failures.append(f"{name} r{r}c{c} margin {fr['margin']}")
            if rule=="hard" and set(fr["alphas"])-{0,255}:
                failures.append(f"{name} r{r}c{c} non-hard alpha {fr['alphas'][:8]}")
            if rule=="capped" and max(fr["alphas"])>158:
                failures.append(f"{name} r{r}c{c} fill alpha {max(fr['alphas'])}>158 (0.62 cap)")
        if peak is not None:
            areas=[fr["opaque"] for fr in row]
            if areas.index(max(areas))!=peak:
                failures.append(f"{name} row{r} measured peak f{areas.index(max(areas))} != claimed f{peak} areas={areas}")

# colour-language gates
def tot(name,key): return sum(fr[key] for row in qc[name] for fr in row)
for name in ["vfx_dawnbrand_directional_sheet.png","vfx_dual_blade_distinct_sheet.png",
             "vfx_heal_ring_ground_sheet.png","vfx_heal_motes_above_sheet.png","vfx_dash_streaks_sheet.png"]:
    if tot(name,"red") or tot(name,"purple"):
        failures.append(f"{name} red={tot(name,'red')} purple={tot(name,'purple')} (must be 0)")
hit=qc["vfx_hit_feedback_distinct_sheet.png"]
for r in range(3):
    if sum(fr["red"] for fr in hit[r]) or sum(fr["purple"] for fr in hit[r]):
        failures.append(f"hit row{r} has red/purple")
if sum(fr["red"] for fr in hit[3])==0: failures.append("hurt row has no red")
if tot("vfx_heal_ring_ground_sheet.png","mint")<=tot("vfx_heal_ring_ground_sheet.png","gold"):
    failures.append("heal ring not mint-dominant")
if tot("vfx_boss_impact_corruption_sheet.png","purple")==0: failures.append("boss impact no purple")

# distinctness: peak-frame silhouettes of combo rows + friendly effects pairwise IoU
def mask(name,r,c):
    rows,cols,cw,ch,_,_=SHEETS[name]
    img=Image.open(os.path.join(OUT,name)).convert("RGBA").crop((c*cw,r*ch,(c+1)*cw,(r+1)*ch))
    a=img.getchannel("A"); px=a.load()
    return {(x//4,y//4) for y in range(ch) for x in range(cw) if px[x,y]>0}
def iou(a,b): return len(a&b)/max(1,len(a|b))
combo=[mask("vfx_dual_blade_distinct_sheet.png",r,3) for r in range(4)]
qc["combo_peak_iou"]={f"{i}-{j}":round(iou(combo[i],combo[j]),3) for i in range(4) for j in range(i+1,4)}
for k,v in qc["combo_peak_iou"].items():
    if v>0.55: failures.append(f"combo rows {k} IoU {v} too similar")
# heal vs cleanse-edge vs crit vs hurt (resized to common 64x64 grid by /4 already diff sizes -> normalise bbox)
def norm_mask(name,r,c):
    m=mask(name,r,c); xs=[p[0] for p in m]; ys=[p[1] for p in m]
    x0,y0,x1,y1=min(xs),min(ys),max(xs),max(ys)
    return {(int((x-x0)/max(1,x1-x0)*63),int((y-y0)/max(1,y1-y0)*63)) for x,y in m}
named={"heal":norm_mask("vfx_heal_ring_ground_sheet.png",0,0),
       "cleanse_edge":norm_mask("vfx_cleanse_edge_sheet.png",0,4),
       "crit":norm_mask("vfx_hit_feedback_distinct_sheet.png",1,1),
       "hurt":norm_mask("vfx_hit_feedback_distinct_sheet.png",3,1),
       "finisher":norm_mask("vfx_dual_blade_distinct_sheet.png",3,3),
       "dawnbrand":norm_mask("vfx_dawnbrand_directional_sheet.png",0,3)}
qc["friendly_peak_iou"]={f"{a}-{b}":round(iou(named[a],named[b]),3)
                         for i,a in enumerate(named) for b in list(named)[i+1:]}
for k,v in qc["friendly_peak_iou"].items():
    if v>0.60: failures.append(f"friendly silhouettes {k} IoU {v} too similar")

# registry gates
reg=json.load(open(os.path.join(OUT,"vfx-registry.json")))
qc["registry_rows"]=len(reg["effects"])
for e in reg["effects"]:
    for field in ["id","owner","role","element","shape_signature","motion","edge_signature",
                  "anticipation_ms","impact_frame","dissipation_ms","colour_key","worst_copies",
                  "fse_cap","pool","particles_normal","particles_reduced","reduced_flash",
                  "reduced_motion","sorting_band","pivot","split_renderers","cleanup"]:
        if field not in e or e[field] in ("",None):
            failures.append(f"registry {e.get('id')} missing {field}")
    if e["role"]=="telegraph" and e["anticipation_ms"]<700 and e["owner"]=="boss":
        failures.append(f"registry {e['id']} boss telegraph {e['anticipation_ms']}ms <700")
    if e["particles_normal"]>100: failures.append(f"registry {e['id']} particles>100/emitter")
worst=sum(e["particles_normal"]*min(e["worst_copies"],3) for e in reg["effects"] if e["id"] in reg["worst_case_scene"])
qc["worst_case_particles"]=worst
if worst>500: failures.append(f"worst-case particles {worst}>500")

qc["failures"]=failures
json.dump(qc,open(os.path.join(OUT,"qc.json"),"w"),indent=1)
print("combo IoU",qc["combo_peak_iou"]); print("friendly IoU",qc["friendly_peak_iou"])
print("registry rows",qc["registry_rows"],"worst-case particles",worst)
if failures:
    print("FAIL"); [print(" -",f) for f in failures]; sys.exit(1)
print("PASS all measured maker gates")
