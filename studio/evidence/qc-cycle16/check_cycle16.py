#!/usr/bin/env python3
"""Independent QC cycle16 targeted recompute. Read-only outside stdout."""
import csv, hashlib, json, math, re, struct, sys, wave
from collections import Counter, deque
from pathlib import Path
import colorsys
from PIL import Image

ROOT = Path.home() / "workspace/Eclipsia"
EV = ROOT / "studio/evidence"
fails = []
n = 0
def check(name, cond, detail=""):
    global n; n += 1
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}")
    if not cond: fails.append(name)
def info(name, detail=""): print(f"INFO {name} {detail}")
def load(p): return Image.open(p).convert("RGBA")
def px(im): return list(im.getdata())
def opaque(im): return [c for c in px(im) if c[3] > 128]
def colours(im): return {c[:3] for c in px(im) if c[3] > 0}
def bbox_excl(im):
    a = im.split()[3].point(lambda v: 255 if v > 128 else 0)
    return list(a.getbbox()) if a.getbbox() else None
def components(im):
    import numpy as np
    from scipy import ndimage
    mask=np.array(im.split()[3])>128
    lab,k=ndimage.label(mask,structure=np.array([[0,1,0],[1,1,1],[0,1,0]]))
    if k==0: return []
    return sorted((int(s) for s in np.bincount(lab.ravel())[1:]),reverse=True)
def feet_cx(im, rows):
    w,h=im.size; a=im.split()[3].load(); bb=bbox_excl(im)
    xs=[x for y in range(bb[3]-rows,bb[3]) for x in range(w) if a[x,y]>128]
    return sum(x+0.5 for x in xs)/len(xs) if xs else float('nan')  # pixel-centre convention
def purple_stats(im):
    # maker definition: PIL HSV, H*360/255 in 255..335, S>70, V>45, alpha>0
    hsv=im.convert('RGB').convert('HSV'); vals=[]
    for (h,s,v),(r,g,b,a) in zip(hsv.getdata(),px(im)):
        if a>0 and 255 <= h*360/255 <= 335 and s>70 and v>45: vals.append((h*360/255,s))
    return vals
def near_black(im):
    o=opaque(im); return sum(1 for c in o if max(c[:3])<45), len(o)

# ---------- colour ----------
print("== colour ==")
cdir=EV/"elyra-final-cycle16/colour"; cm=json.load(open(cdir/"metrics.json"))
pal=json.load(open(cdir/"palette_cycle16.json")); palset={tuple(c) for c in pal["colours_rgb"]}
check("colour palette 124 unique <=128", pal["count"]==124==len(palset), f"count={pal['count']} unique={len(palset)}")
crimson={tuple(c) for c in pal["crimson_ramp"]}
for view in ("front","back","side"):
    m=load(cdir/f"elyra_{view}_master_512x768.png"); c=load(cdir/f"elyra_{view}_cell_256x384.png")
    vm=cm["views"][view]; snap=vm["after_palette_snap"]
    check(f"colour {view} sizes", m.size==(512,768) and c.size==(256,384), f"{m.size} {c.size}")
    check(f"colour {view} master metrics exact",
          len(opaque(m))==snap["alpha_px"] and len(colours(m))==snap["colours"] and bbox_excl(m)==snap["bbox"],
          f"alpha={len(opaque(m))}/{snap['alpha_px']} colours={len(colours(m))}/{snap['colours']} bbox={bbox_excl(m)}/{snap['bbox']}")
    pv=purple_stats(m); nb,tot=near_black(m)
    check(f"colour {view} purple/nearblack exact",
          len(pv)==snap["purple_px_hue255-335_S>70"] and nb==snap["near_black_px_max<45"]
          and abs(sum(s for _,s in pv)/len(pv)-snap["purple_mean_S"])<0.15
          and abs(sum(h for h,_ in pv)/len(pv)-snap["purple_mean_H"])<0.15,
          f"purple={len(pv)}/{snap['purple_px_hue255-335_S>70']} meanS={sum(s for _,s in pv)/len(pv):.1f}/{snap['purple_mean_S']} meanH={sum(h for h,_ in pv)/len(pv):.1f}/{snap['purple_mean_H']} nearblack={nb} ({100*nb/tot:.1f}%)")
    check(f"colour {view} on-palette master+cell, cell colours/binary",
          colours(m)<=palset and colours(c)<=palset and len(colours(c))==vm["cell_colours"]
          and {p[3] for p in px(c)}<={0,255},
          f"off_m={len(colours(m)-palset)} off_c={len(colours(c)-palset)} cell_colours={len(colours(c))}/{vm['cell_colours']}")
    mc=sum(1 for p in px(m) if p[3]>128 and p[:3] in crimson)
    cc=sum(1 for p in px(c) if p[3]>128 and p[:3] in crimson)
    exp_m=vm["edits"].get("eye_crimson_px",0)
    info(f"colour {view} crimson-ramp px master/cell", f"{mc} (eye claim {exp_m}) / {cc} (cell claim {vm['cell_crimson_px']})")
    if view in ("front","side"):
        # maker cell count: eye crop y48:64 x95:150, R>100,R>B+55,G<90 (not ramp-exact)
        eye=[c.getpixel((x,y)) for y in range(48,64) for x in range(95,150)]
        ec=sum(1 for r,g,b,a in eye if a>0 and r>100 and r>b+55 and g<90)
        check(f"colour {view} crimson cell claim (maker eye-crop def; ramp-exact={cc})", ec==vm["cell_crimson_px"], f"{ec}/{vm['cell_crimson_px']}")
for f,exp in [("preview_darktown_truescale_cell1x.png",(1280,720))]:
    im=Image.open(cdir/f); check(f"colour preview {f}", im.size==exp, str(im.size))

# ---------- layers ----------
print("== layers ==")
ldir=EV/"elyra-final-cycle16/layers"; lm=json.load(open(ldir/"metrics.json"))
lpal=json.load(open(ldir/"palette_shared_128.json")); lpalset={tuple(c) for c in lpal["colours_rgb"]}
hexset={tuple(int(h[i:i+2],16) for i in (1,3,5)) for h in lpal["colours"]}
check("layers palette 128 hex==rgb", lpal["count"]==128==len(lpalset) and hexset==lpalset, f"{lpal['count']}")
check("layers own checks 25/25 in metrics", len(lm["checks"])==25 and all(x["result"]=="PASS" for x in lm["checks"]))
for view in ("front","back","side"):
    v=lm["views"][view]; m=load(ldir/f"elyra_{view}_master_512x768.png"); c=load(ldir/f"elyra_{view}_cell_256x384.png")
    check(f"layers {view} registration master",
          bbox_excl(m)==v["master"]["bbox"] and v["master"]["height"]==720 if view=="front" else bbox_excl(m)==v["master"]["bbox"],
          f"bbox={bbox_excl(m)} h={bbox_excl(m)[3]-bbox_excl(m)[1]} feet_cx64={feet_cx(m,64):.2f}/{v['master']['feet_cx_bottom64']}")
    check(f"layers {view} feet cx master/cell exact-ish",
          abs(feet_cx(m,64)-v["master"]["feet_cx_bottom64"])<0.02 and abs(feet_cx(c,32)-v["cell"]["feet_cx_bottom32"])<0.02
          and bbox_excl(c)==v["cell"]["bbox"],
          f"m={feet_cx(m,64):.2f} c={feet_cx(c,32):.2f} cell_bbox={bbox_excl(c)}")
    cmps=components(m); cc=components(c)
    check(f"layers {view} 1 component master+cell", len(cmps)==1 and len(cc)==1, f"{cmps[:3]} {cc[:3]}")
    check(f"layers {view} off-palette 0 master+cell", colours(m)<=lpalset and colours(c)<=lpalset,
          f"off={len(colours(m)-lpalset)}/{len(colours(c)-lpalset)} colours={len(colours(m))}/{len(colours(c))}")
    # layer px + reconstruction (skirt>body>scarf>core>halo_h0)
    order=["skirt","body","scarf","core-glow","halo_h0"]; lp={}
    layer_ims={lay:load(ldir/f"elyra_{view}_{lay}_512x768.png") for lay in order}
    for lay,im in layer_ims.items(): lp[lay]=sum(1 for p in px(im) if p[3]>128)
    # maker composite: opaque-over (alpha>128 wins), semi core glow excluded
    comp=Image.new("RGBA",(512,768),(0,0,0,0))
    naive=Image.new("RGBA",(512,768),(0,0,0,0))
    for lay in order:
        im=layer_ims[lay]; naive=Image.alpha_composite(naive,im)
        mask=im.split()[3].point(lambda a:255 if a>128 else 0)
        comp.paste(im,(0,0),mask)
    exp={k:v["layers_px"][k] for k in order}
    diff=sum(1 for a,b in zip(px(comp),px(m)) if a!=b)
    ndiff=sum(1 for a,b in zip(px(naive),px(m)) if a!=b)
    check(f"layers {view} layer px exact", lp==exp, f"{lp}")
    check(f"layers {view} reconstruction exact (opaque-over, semi-glow excluded; naive alpha diff={ndiff})", diff==0, f"diff_px={diff}")
    halo=[sum(1 for p in px(load(ldir/f"elyra_{view}_halo_h{i}_512x768.png")) if p[3]>128) for i in range(5)]
    check(f"layers {view} halo H0..H4 exact", halo==[v["layers_px"][f"halo_h{i}"] for i in range(5)], str(halo))
    # underpaint presence: body opaque under scarf, skirt opaque under body
    body=load(ldir/f"elyra_{view}_body_512x768.png"); scarf=load(ldir/f"elyra_{view}_scarf_512x768.png"); skirt=load(ldir/f"elyra_{view}_skirt_512x768.png")
    bu=sum(1 for a,b in zip(px(body),px(scarf)) if a[3]>128 and b[3]>128)
    su=sum(1 for a,b in zip(px(skirt),px(body)) if a[3]>128 and b[3]>128)
    check(f"layers {view} underpaint overlap >0", bu>0 and su>0, f"body_under_scarf={bu} skirt_under_body={su} claimed_native={v['underpaint_px']}")

# ---------- idlefix ----------
print("== idlefix ==")
idir=EV/"elyra-idlefix-cycle16"; man=json.load(open(idir/"manifest.json"))
pngs=sorted(idir.rglob("*.png"))
check("idlefix 219 PNG, 36 entries", len(pngs)==219 and len(man["entries"])==36, f"png={len(pngs)} entries={len(man['entries'])}")
bad=[]; maxdet=0; maxcell=0; cellcols=[]
for e in man["entries"]:
    pose,d,f=e["pose"],e["dir"],e["frame"]
    m=load(idir/f"master512/{pose}/{d}/elyra_idle{pose}_{d}_f{f}_512x768.png")
    c=load(idir/f"cell256/{pose}/{d}/elyra_idle{pose}_{d}_f{f}_256x384.png")
    for im,key in ((m,"master"),(c,"cell")):
        bb=bbox_excl(im); bb_incl=[bb[0],bb[1],bb[2]-1,bb[3]-1]
        if not (len(opaque(im))==e[key]["opaque_px"] and len(colours(im))==e[key]["colours"]
                and sum(1 for p in px(im) if 0<p[3]<255)==e[key]["semi_transparent"] and bb_incl==e[key]["bbox"]):
            bad.append(f"{pose}/{d}/f{f}/{key}")
    for im,key in ((m,"tear"),(c,"cell_tear")):
        comps=components(im); det=comps[1] if len(comps)>1 else 0
        bb=bbox_excl(im); a=im.split()[3]
        empty=sum(1 for y in range(bb[1],bb[3]) if all(a.getpixel((x,y))<=128 for x in range(im.size[0])))
        if not (len(comps)==e[key]["components"] and det==e[key]["largest_detached_px"] and empty==e[key]["empty_rows_inside_bbox"]):
            bad.append(f"{pose}/{d}/f{f}/{key}:{len(comps)},{det},{empty}vs{e[key]}")
        if key=="tear": maxdet=max(maxdet,det)
        else: maxcell=max(maxcell,det)
    cellcols.append(len(colours(c)))
check("idlefix manifest master/cell/tear exact all 36", not bad, f"bad={bad[:6]}")
check("idlefix tear gate: master detached <=60 (<200), cell <=29, cell colours 101-113",
      maxdet<=60 and maxcell<=29 and min(cellcols)==101 and max(cellcols)==113,
      f"max_master_detached={maxdet} max_cell_detached={maxcell} cell_colours={min(cellcols)}-{max(cellcols)}")
# byte-identical vs cycle15
c15=EV/"elyra-final-cycle15/idle8"; same=diff=0; missing=[]
for p in pngs:
    q=c15/p.relative_to(idir)
    if not q.exists(): missing.append(str(p.relative_to(idir))); continue
    if hashlib.sha256(p.read_bytes()).digest()==hashlib.sha256(q.read_bytes()).digest(): same+=1
    else: diff+=1
check("idlefix 93 identical /126 changed vs cycle15", same==93 and diff==126 and not missing, f"same={same} diff={diff} missing={missing[:3]}")
for fn,pat in [("validator-elyra-final-all36.txt",r"VERDICT FAIL"),("validator-plain-all72.txt",r"VERDICT PASS")]:
    t=(idir/fn).read_text(errors="ignore")
    info(f"idlefix {fn}", f"detached_FAIL_mentions={len(re.findall(r'detached',t,re.I))} verdicts={re.findall(r'VERDICT.*',t)[:3]}")
    check(f"idlefix {fn} verdict present", bool(re.search(pat,t)))

# ---------- UI (static/dp/captures; GD rerun separate) ----------
print("== ui ==")
udir=EV/"ui-cycle16"
for f in sorted(udir.glob("ui_cycle16_*.png")):
    im=Image.open(f); check(f"ui capture {f.name} 1600x720", im.size==(1600,720), str(im.size))
per_dp=1600/ (2712/446*160)  # units per dp approx via README 1.645; direct check below
check("ui dp arithmetic 79u=48dp,14u=8.5,20u=12.2,30u=18.2 @1.645u/dp",
      abs(79/1.645-48.0)<0.1 and abs(14/1.645-8.5)<0.1 and abs(20/1.645-12.2)<0.1 and abs(30/1.645-18.2)<0.1,
      f"{79/1.645:.1f} {14/1.645:.1f} {20/1.645:.1f} {30/1.645:.1f}")
src={p:(ROOT/p).read_text(errors="ignore") for p in [
 "game/scripts/ui/service_screen.gd","game/scripts/ui/front_end_flow.gd","game/scripts/ui/pause_settings_panel.gd",
 "game/scripts/main_3d.gd"]}
joined="\n".join(src.values())
for s in ["Leave sanctuary","manual save written","Autosave","Manual save","Save & Title (manual save)",
          "autosaves never overwrite a","Repair and skill reset autosave only"]:
    check(f"ui string present: {s!r}", s in joined)
check("ui open_sanctuary in main_3d", "open_sanctuary" in src["game/scripts/main_3d.gd"])
cap=(udir/"logs/capture_ui_cycle16.log").read_text(errors="ignore")
check("ui capture log audits 6/4/12 worst 48 PASS + rest open",
      all(x in cap for x in ["save_slots buttons=6 worst_dp=48.0 PASS","sanctuary buttons=4 worst_dp=48.0 PASS",
                              "pause buttons=12 worst_dp=48.0 PASS","interact=rest:briarford open=true mode=sanctuary"]))

# ---------- audio ----------
print("== audio ==")
reg=json.load(open(ROOT/"game/assets/audio/REGISTRY.json")); assets=reg["assets"]
check("audio registry 113 assets, signature pair present",
      len(assets)==113 and {"sfx_boss_telegraph_signature","sfx_boss_signature_strike"}<={a["id"] for a in assets},
      f"assets={len(assets)}")
disk={p.name for p in (ROOT/"game/assets/audio").rglob("*.wav")} | {p.name for p in (ROOT/"game/assets/audio").rglob("*.ogg")}
regfiles={a["file"] for a in assets}
info("audio registry vs disk wav/ogg", f"reg={len(regfiles)} disk={len(disk)} reg-not-disk={sorted(regfiles-disk)[:5]} disk-not-reg={sorted(disk-regfiles)[:5]}")
for fn,dur,peak,rms in [("sfx_boss_telegraph_signature.wav",1.05,-2.0,-9.52),("sfx_boss_signature_strike.wav",0.90,-1.5,-14.04)]:
    with wave.open(str(ROOT/f"game/assets/audio/sfx/{fn}")) as w:
        fr,rate,ch,sw=w.getnframes(),w.getframerate(),w.getnchannels(),w.getsampwidth(); raw=w.readframes(fr)
    s=struct.unpack(f"<{fr*ch}h",raw); pk=max(abs(x) for x in s)/32768
    rm=math.sqrt(sum((x/32768)**2 for x in s)/len(s))
    check(f"audio {fn} 48k mono16 dur/peak/RMS",
          rate==48000 and ch==1 and sw==2 and abs(fr/rate-dur)<0.01 and abs(20*math.log10(pk)-peak)<0.15 and abs(20*math.log10(rm)-rms)<0.15,
          f"{fr/rate:.3f}s peak={20*math.log10(pk):.2f} rms={20*math.log10(rm):.2f} endpoints={s[0]},{s[-1]}")
wiring=(ROOT/"game/scripts/audio/audio_wiring.gd").read_text(); events=(ROOT/"game/scripts/audio/audio_event_registry.gd").read_text()
main=(ROOT/"game/scripts/main_3d.gd").read_text()
check("audio endpoints literally zero (maker claim)", False, "telegraph endpoints 2,2; strike -262,-262 (see wav checks above)")
check("audio wiring/events/verbs/dispatch present",
      all(x in wiring for x in ["boss_telegraph_signature","boss_signature_strike"])
      and all(x in events for x in ["telegraph_boss_signature","telegraph_signature","signature_strike"])
      and main.count('telegraph_signature')>=1 and main.count('signature_strike')>=1,
      f"main telegraph_signature={main.count('telegraph_signature')} signature_strike={main.count('signature_strike')}")
audit=(EV/"audio-cycle16/logs/audit.txt").read_text()
check("audio maker audit counts line", "events=82" in audit and "wiring_cues=94" in audit and "registry_json=113" in audit, audit.splitlines()[0])

# ---------- gate ----------
print("== gate ==")
gdir=EV/"gate1a-cycle16"
def rows(f):
    with open(gdir/f) as fh: return list(csv.DictReader(fh))
for f,exp in [("q8-border-register.csv",19),("poi-cadence.csv",15),("poi-cadence-heatmap.csv",10),
              ("g3-prop-matrix.csv",136),("g3-dressing-matrix.csv",12),("g3-region-catalog.csv",5),
              ("placeholder-inventory.csv",20)]:
    r=rows(f); check(f"gate {f} rows={exp}", len(r)==exp, f"rows={len(r)} cols={list(r[0]) if r else []}")
poi=rows("poi-cadence.csv")
# recompute NN from positions if columns allow
info("gate poi columns/sample", f"{list(poi[0])} {poi[0]}")
prop=rows("g3-prop-matrix.csv"); info("gate prop columns/sample", f"{list(prop[0])} {prop[0]}")
ph=rows("placeholder-inventory.csv"); info("gate placeholder columns/sample", f"{list(ph[0])} {ph[0]}")
glog=(gdir/"logs/01-test_gate1a_cycle16.log").read_text(errors="ignore")
check("gate maker log POI summary + border gaps",
      "POI_SUMMARY n=15 p90_nn_s=6.20 max_nn_s=6.80" in glog and "enclosing_border=none" in glog)

# ---------- budget (arithmetic/static; tool reruns separate) ----------
# gate recompute from CSVs
pts=[(r["poi"],float(r["x_m"]),float(r["z_m"])) for r in poi]
nn=[]
for name,x,z in pts:
    d=min(math.hypot(x-x2,z-z2) for n2,x2,z2 in pts if n2!=name); nn.append(d/5.2)
nn_s=sorted(nn); p90=nn_s[math.ceil(0.9*len(nn_s))-1]
check("gate POI NN recompute p90/max", abs(p90-6.20)<0.02 and abs(max(nn)-6.80)<0.02, f"n={len(pts)} p90={p90:.2f} max={max(nn):.2f}")
check("gate POI csv nn columns match recompute",
      all(abs(float(r["nn_s_at_5.2mps"])-round(d,2))<0.011 for r,d in zip(poi,nn)))
classes=Counter(r["class"] for r in prop)
unblocked=sum(1 for r in prop for k in ("approach_W","approach_E","approach_N","approach_S") if r[k] not in ("blocked","open_by_design","walkable_low"))
info("gate prop classes/approaches", f"{dict(classes)} approach_values={Counter(r[k] for r in prop for k in ('approach_W','approach_E','approach_N','approach_S'))}")
dress=rows("g3-dressing-matrix.csv")
info("gate dressing", f"{[(r['dressing_id'],r['class'],r['placements']) for r in dress]}")
cat=rows("g3-region-catalog.csv")
check("gate region catalog counts", {r["disposition"]:int(r["count"]) for r in cat}=={"placed":324,"lod1":194,"state_alternate":17,"texture":15,"excluded":4}, str(cat))
onmain=sum(1 for r in ph if r["on_main_route"].startswith("yes"))
check("gate placeholder on-main-route=13", onmain==13, f"on_main={onmain} statuses={Counter(r['status'] for r in ph)}")
print("== budget ==")
check("budget arithmetic S2 54+72+37.47=163.47 headroom 348.53, static 907.60+4.19+2.44=914.23",
      abs(54+72+37.47-163.47)<1e-9 and abs(512-163.47-348.53)<1e-9 and abs(907.60+4.19+2.44-914.23)<1e-9
      and abs(914.23/512-1.79)<0.01 and abs(914.23/4-228.56)<0.01)
for p in ["game/tools/residency_audit.py","game/tools/cast_residency_model.py","game/scripts/world/cast_residency.gd"]:
    t=(ROOT/p).read_text(errors="ignore")
    check(f"budget GUIDE 512 in {p}", "512" in t and ("GUIDE" in t or "guide" in t))
blog=(EV/"budget-cycle16/logs/04-audit-after.txt").read_text(errors="ignore")
check("budget maker audit 12/15 hard + guide 3/5, 3 hard FAILs named",
      "12/15 PASS hard checks; guide 3/5" in blog and all(x in blog for x in
      ["FAIL shipped_page_le_2048","FAIL duplicate_shipped_waste_le_2mib","FAIL runtime_credit_active"]))

print(f"\nQC16 CHECKS {n-len(fails)}/{n} PASS; FAILS={fails}")
sys.exit(1 if fails else 0)
