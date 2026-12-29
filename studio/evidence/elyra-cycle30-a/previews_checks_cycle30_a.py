#!/usr/bin/env python3
"""Cycle30-A previews (all 8 dirs, incl. pure-black rim sheets +
variable-timing GIFs) + maker conformance checks."""
import hashlib, json, math, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC29 = os.path.join(ROOT, "..", "elyra-cycle29-a")  # only base
SRC21 = SRC29  # shared palette via cycle29-A only
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
STATES = {"idle": 4, "walk": 8, "hurt": 4, "death": 6}
MC = ("body", "core", "scarf", "halo", "weapon", "effects")
H, W = 768, 512
YY, XX = np.mgrid[0:H, 0:W]
POSE = json.load(open(os.path.join(ROOT, "pose_metrics.json")))

def load(p): return np.array(Image.open(p).convert("RGBA"))
def comp(state, d, f, size="512x768"):
    return os.path.join(ROOT, state, d, f"elyra_{state}_{d}_f{f}_{size}.png")
def layer(state, d, f, k, size="512x768"):
    return os.path.join(ROOT, state, d, "layers",
                        f"elyra_{state}_{d}_f{f}_{k}_{size}.png")

checks = {}
h = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
checks["palette_byte_identical_to_cycle29a_shared"] = \
    h(os.path.join(ROOT, "palette_cycle21.json")) == \
    h(os.path.join(SRC21, "palette_cycle21.json"))
checks["palette_sha256"] = h(os.path.join(ROOT, "palette_cycle21.json"))

rec_m = rec_c = total = 0
purple_max = 0.0; blue_front = 0; speckle = {}
scarf_ghost_max = 0; scarf_max_y = {}
for state, nf in STATES.items():
    for d in DIRS:
        for f in range(nf):
            total += 1
            for size, is_m in (("512x768", True), ("256x384", False)):
                shape = (768, 512, 4) if is_m else (384, 256, 4)
                rec = np.zeros(shape, np.uint8)
                for k in MC:
                    lay = load(layer(state, d, f, k, size))
                    m = lay[..., 3] > 0; rec[m] = lay[m]
                if np.array_equal(rec, load(comp(state, d, f, size))):
                    if is_m: rec_m += 1
                    else: rec_c += 1
            c = load(comp(state, d, f)).astype(int); op = c[..., 3] > 0
            r, g, b = c[..., 0], c[..., 1], c[..., 2]
            purple = (op & (r > 50) & (b > r + 10) & (b > g + 30) & (r > g)).sum()
            purple_max = max(purple_max, purple / max(1, op.sum()))
            if d not in ("n", "ne", "nw"):
                blue_front = max(blue_front, int(
                    (op & (b > 100) & (b > r + 40) & (b > g + 25) & (r <= g + 10)).sum()))
            for k in MC:
                lay = load(layer(state, d, f, k)); lop = lay[..., 3] > 0
                if lop.any():
                    lab, n = ndimage.label(lop)
                    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
                    speckle[k] = max(speckle.get(k, 0), int((sizes < 60).sum()))
            # scarf layer only scarf: non-purple-dominant px = body ghost
            sc = load(layer(state, d, f, "scarf")).astype(int); sop = sc[..., 3] > 0
            ghost = sop & ~((sc[...,2] > sc[...,0]+12) & (sc[...,2] >= sc[...,1]+10))
            scarf_ghost_max = max(scarf_ghost_max, int(ghost.sum()))
            if state == "idle" and sop.any():
                scarf_max_y[d] = max(scarf_max_y.get(d, 0),
                                     int(np.where(sop)[0].max()))
checks["frames"] = total
checks["recomposite_exact_master_MC_order"] = f"{rec_m}/{total}"
checks["recomposite_exact_cell_MC_order"] = f"{rec_c}/{total}"
checks["purple_frac_max"] = round(float(purple_max), 4)
checks["blue_px_front_side_max"] = blue_front
checks["speckle_components_lt60px_max_per_layer"] = speckle
checks["scarf_layer_nonpurple_ghost_px_max"] = scarf_ghost_max
checks["idle_scarf_max_y"] = scarf_max_y

# idle breathing: top-of-head y + chest width + f0->f2 diff
breath = {}
for d in DIRS:
    tops, widths = [], []
    for f in range(4):
        c = load(comp("idle", d, f)); op = c[..., 3] > 0
        body = load(layer("idle", d, f, "body")); bop = body[..., 3] > 0
        tops.append(int(np.where(bop)[0].min()))
        row = np.where(bop[262])[0]
        widths.append(int(row.max()-row.min()+1) if len(row) else 0)
    a0 = load(comp("idle", d, 0)).astype(int); a2 = load(comp("idle", d, 2)).astype(int)
    breath[d] = {"head_top_y": tops, "head_rise_f0_to_f2": tops[0]-tops[2],
                 "chest_width_y262": widths,
                 "diff_px_f0_f2": int((np.abs(a0-a2).sum(2) > 0).sum())}
checks["idle_breathing"] = breath

# spine core: segment count + bbox (3 seg upper back only)
core = {}
for d in ("n", "ne", "nw"):
    c = load(layer("idle", d, 0, "core")); op = c[..., 3] > 0
    lab, n = ndimage.label(op)
    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n+1)) if n else []
    ys, xs = np.where(op)
    core[d] = {"components_ge60px": int((np.array(sizes) >= 60).sum()) if n else 0,
               "bbox_y": [int(ys.min()), int(ys.max())],
               "height": int(ys.max()-ys.min()+1)}
checks["spine_core_idle"] = core

# ne/nw feet: grey/blue fragment px below y580
feet = {}
for d in ("ne", "nw"):
    c = load(comp("idle", d, 0)).astype(int); op = c[..., 3] > 0
    frag = op & (YY > 580) & (c[...,2] >= c[...,0]+15) & \
           ((c[...,:3].max(2)-c[...,:3].min(2)) < 60) & (c[...,2] > 70)
    feet[d] = int(frag.sum())
checks["idle_ne_nw_foot_fragment_px"] = feet

# walk separation ALL frames (low-band components) + anchor + arm swing
walk = {}
for d in DIRS:
    seps, anchors = [], []
    for f in range(8):
        c = load(comp("walk", d, f)); op = c[..., 3] > 0
        anchors.append(int(np.where(op)[0].max()))
        low = op & (YY > 660)
        lab, n = ndimage.label(low); cents = []
        for i in range(1, n+1):
            ys, xs = np.where(lab == i)
            if len(xs) > 150: cents.append(xs.mean())
        seps.append(round(float(max(cents)-min(cents)), 1) if len(cents) > 1 else 0.0)
    walk[d] = {"foot_sep_lowband_per_frame": seps,
               "foot_sep_min_all_frames": min(seps),
               "pose_foot_sep_min": min(POSE[f"walk_{d}_f{f}"]["foot_sep"] for f in range(8)),
               "anchor_max_y": anchors,
               "hand_x_range": POSE[f"walk_{d}_hand_x_range"],
               "hand_swing_span": round(POSE[f"walk_{d}_hand_x_range"][1]
                                        - POSE[f"walk_{d}_hand_x_range"][0], 1)}
checks["walk"] = walk
checks["walk_anchor_exact_735_all_frames"] = all(
    v == 735 for d in DIRS for v in walk[d]["anchor_max_y"])
checks["walk_diagonal_sep_min_all_frames"] = {
    d: walk[d]["foot_sep_min_all_frames"] for d in ("se", "sw", "ne", "nw")}

# hurt clutch chest not waist + recoil
hurt = {}
for d in DIRS:
    ys = [POSE[f"hurt_{d}_f{f}"]["clutch_hand"][1] for f in range(4)]
    hurt[d] = {"stages": [POSE[f"hurt_{d}_f{f}"]["stage"] for f in range(4)],
               "clutch_hand_y": ys, "waist_y_ref": 340,
               "recoil_dx_head": [POSE[f"hurt_{d}_f{f}"]["recoil_dx_head"]
                                  for f in range(4)],
               "effects_px": sum(int((load(layer("hurt", d, f, "effects"))[...,3] > 0).sum())
                                 for f in range(4))}
checks["hurt"] = hurt
checks["hurt_clutch_max_y_all"] = max(v for d in DIRS for v in hurt[d]["clutch_hand_y"])

# death heights monotonic, bottom anchor, halo-neck distance f3
death = {}
for d in DIRS:
    hs, bots = [], []
    for f in range(6):
        c = load(comp("death", d, f)); op = c[..., 3] > 0
        ys, xs = np.where(op)
        hs.append(int(ys.max()-ys.min()+1)); bots.append(int(ys.max()))
    death[d] = {"height_per_frame": hs,
                "height_monotonic_falling": all(hs[i] > hs[i+1] for i in range(5)),
                "bottom_max_y": bots,
                "stages": [POSE[f"death_{d}_f{f}"]["stage"] for f in range(6)],
                "fall_sx": POSE[f"death_{d}_f5"]["fall_sx"],
                "halo_head_dist_f5_pose": POSE[f"death_{d}_f5"]["halo_head_dist"],
                "ankle_sep_f5": POSE[f"death_{d}_f5"]["ankle_sep"],
                "hand_sep_f5": POSE[f"death_{d}_f5"]["hand_sep"]}
checks["death"] = death

# ---- cycle26 painting-pass checks ----
PANEL_CX = {"s":258,"se":285,"e":262,"ne":282,"n":258,"nw":244,"w":250,"sw":228}
def skin_mask(c):
    c = c.astype(int); op = c[...,3] > 0
    return op & (c[...,0]>205) & (c[...,1]>165) & (c[...,2]>130) & (c[...,0]>c[...,2]+35) & (c[...,0]<c[...,2]+85)
# gown panel length walk/hurt: max y of dark dress in lateral panel zones
gown = {}
for state, nf in (("walk",8),("hurt",4),("idle",4)):
    per = {}
    for d in DIRS:
        cx = PANEL_CX[d]; mins = []
        for f in range(nf):
            c = load(comp(state,d,f)).astype(int); op = c[...,3]>0
            dark = op & (c[...,:3].max(2) < 95) & (YY>=500) & (YY<=674)
            if d == "e": dark &= (XX<=214)|(XX>=282)
            elif d == "w": dark &= (XX>=298)|(XX<=230)
            else: dark &= np.abs(XX-cx) >= 56
            ys = np.where(dark)[0]
            mins.append(int(ys.max()) if len(ys) else 0)
        per[d] = {"panel_tip_y_min_over_frames": min(mins),
                  "panel_tip_y_per_frame": mins}
    gown[state] = per
checks["gown_panel_length"] = gown
# butt-window: skin px in back centre box y430-560 (all states, back dirs)
butt = {}
for state, nf in (("idle",4),("walk",8),("hurt",4)):
    for d in ("n","ne","nw"):
        cx = PANEL_CX[d]; mx = 0
        for f in range(nf):
            c = load(comp(state,d,f))
            box = skin_mask(c) & (YY>=398) & (YY<=468) & (np.abs(XX-cx)<=40)
            mx = max(mx, int(box.sum()))
        butt[f"{state}_{d}"] = mx
checks["butt_window_skin_px_max"] = butt
# arm segment lengths (idle ref upper ~108 forearm+palm ~112)
checks["walk_arm_len_near_sample"] = {
    d: POSE[f"walk_{d}_f2"]["arm_len_near"] for d in DIRS}
checks["hurt_arm_len"] = {d: {"clutch": POSE[f"hurt_{d}_f1"]["clutch_arm_len"],
    "trail": POSE[f"hurt_{d}_f1"]["trail_arm_len"],
    "recoil_head": POSE[f"hurt_{d}_f1"]["recoil_dx_head"],
    "recoil_shoulder": POSE[f"hurt_{d}_f1"]["recoil_dx_shoulder"]}
    for d in DIRS}
# death 6-frame directional fall metrics
checks["death_joints"] = {d: {
    "spine_angs_f5": POSE[f"death_{d}_f5"]["spine_angs"],
    "knee_ang_f1_B_fold": POSE[f"death_{d}_f1"]["knee_ang_B"],
    "knee_ang_f5_A_extended": POSE[f"death_{d}_f5"]["knee_ang_A"],
    "knee_ang_f5_B_bent": POSE[f"death_{d}_f5"]["knee_ang_B"],
    "elbow_f3_crumple": POSE[f"death_{d}_f3"]["elbow_ang"],
    "elbow_f5_extended": POSE[f"death_{d}_f5"]["elbow_ang"],
    "ankle_sep_f5": POSE[f"death_{d}_f5"]["ankle_sep"],
    "hand_sep_f5": POSE[f"death_{d}_f5"]["hand_sep"],
    "pool_rx_per_frame": [POSE[f"death_{d}_f{f}"]["pool_rx"] for f in range(6)],
    "halo_head_dist_per_frame": [POSE[f"death_{d}_f{f}"]["halo_head_dist"] for f in range(6)],
    } for d in DIRS}
# walk front/back lift + weight shift (cycle27)
checks["walk_front_back_lift"] = {d: {
    "foot_lift_px_per_frame": [POSE[f"walk_{d}_f{f}"]["foot_lift_px"] for f in range(8)],
    "max_lift_px": max(max(POSE[f"walk_{d}_f{f}"]["foot_lift_px"]) for f in range(8)),
    "weight_shift_px_per_frame": [POSE[f"walk_{d}_f{f}"]["weight_shift_px"] for f in range(8)],
    "weight_shift_span_px": max(POSE[f"walk_{d}_f{f}"]["weight_shift_px"] for f in range(8))
                            - min(POSE[f"walk_{d}_f{f}"]["weight_shift_px"] for f in range(8)),
    } for d in ("s","n")}
# full scarf in scarf layer: single component, tail tip, px (idle+death f5)
scarf_full = {}
for state, f in (("idle",0),("walk",2),("hurt",1),("death",5)):
    per = {}
    for d in DIRS:
        sc = load(layer(state,d,f,"scarf")); sop = sc[...,3]>0
        lab,n = ndimage.label(sop)
        sizes = sorted([int((lab==i).sum()) for i in range(1,n+1)],reverse=True)
        ys,xs = np.where(sop)
        per[d] = {"px": int(sop.sum()), "components_ge200px": int(sum(1 for v in sizes if v>=200)),
                  "largest_component_frac": round(sizes[0]/max(1,sop.sum()),3) if sizes else 0,
                  "bbox_y": [int(ys.min()),int(ys.max())]}
    scarf_full[f"{state}_f{f}"] = per
checks["scarf_full_in_scarf_layer"] = scarf_full
# back: no centre slab - dark runs at y560 separated by gaps (idle n/ne/nw)
back_runs = {}
for d in ("n","ne","nw"):
    c = load(comp("idle",d,0)); op = c[...,3]>0
    row = op[560]; runs=[]; inrun=False
    for x,v in enumerate(row):
        if v and not inrun: start=x; inrun=True
        if inrun and (not v or x==511): runs.append([start,x-1]); inrun=False
    back_runs[d] = {"dark_runs_y560": [r for r in runs if r[1]-r[0]>=8],
                    "core_px": int((load(layer("idle",d,0,"core"))[...,3]>0).sum())}
checks["back_no_centre_slab"] = back_runs
# idle e/w far leg: dark boot components in low band y620-735
farleg = {}
for d in ("e","w"):
    c = load(comp("idle",d,0)); op = c[...,3]>0
    low = op & (YY>=620)
    lab,n = ndimage.label(low)
    sizes = sorted([int((lab==i).sum()) for i in range(1,n+1)], reverse=True)
    farleg[d] = {"lowband_components_ge300px": int(sum(1 for v in sizes if v>=300)),
                 "component_sizes_top4": sizes[:4]}
checks["idle_ew_far_leg"] = farleg
# ---- cycle29 specific checks ----
def edge_metrics(path):
    c = load(path).astype(int); op = c[...,3] > 0
    edge = op & ~ndimage.binary_erosion(op)
    lum = c[...,:3].mean(2)
    return {"edge_lum_mean": round(float(lum[edge].mean()),1),
            "dark_edge_frac_lt40": round(float((lum[edge] < 40).mean()),3),
            "edge_px": int(edge.sum())}
rim = {}
for state, f in (("idle",0),("idle",2),("hurt",0),("hurt",1)):
    rim[f"{state}_f{f}"] = {d: {"cycle30": edge_metrics(comp(state,d,f)),
        "cycle29": edge_metrics(os.path.join(SRC29,state,d,
            f"elyra_{state}_{d}_f{f}_512x768.png"))} for d in DIRS}
# walk back skin window: centre box y400-620, all frames, vs cycle29
back_skin = {}
for d in ("n","ne","nw"):
    cx = PANEL_CX[d]; vals, vals28 = [], []
    for f in range(8):
        for src, acc in ((None,vals),(SRC29,vals28)):
            path = comp("walk",d,f) if src is None else os.path.join(
                src,"walk",d,f"elyra_walk_{d}_f{f}_512x768.png")
            c = load(path)
            acc.append(int((skin_mask(c) & (YY>=400) & (YY<=620)
                            & (np.abs(XX-cx)<=70)).sum()))
    back_skin[d] = {"cycle30_per_frame": vals, "cycle30_max": max(vals),
                    "cycle29_per_frame": vals28, "cycle29_max": max(vals28)}
# death scarf px ratio vs idle + arc-length ratio (pose)
scarf_death = {}
for d in DIRS:
    idle_px = int((load(layer("idle",d,0,"scarf"))[...,3]>0).sum())
    per = []
    for f in range(6):
        px = int((load(layer("death",d,f,"scarf"))[...,3]>0).sum())
        per.append({"px": px, "px_ratio_vs_idle": round(px/idle_px,3),
                    "arc_len_ratio": POSE[f"death_{d}_f{f}"]["scarf_tail_len_ratio"]})
    scarf_death[d] = {"idle_scarf_px": idle_px, "death": per}
checks["cycle30"]={
 "base": "cycle29-A idle f0 layers only",
 "death_spine_angs_per_frame_s": [POSE[f"death_s_f{f}"]["spine_angs"] for f in range(6)],
 "death_spine_spread_deg_per_frame": [POSE[f"death_s_f{f}"]["spine_spread_deg"] for f in range(6)],
 "death_rigid_rotation": False,
 "death_stages_s": [POSE[f"death_s_f{f}"]["stage"] for f in range(6)],
 "death_knee_ang_f1_kneel": {d:[POSE[f"death_{d}_f1"]["knee_ang_A"],POSE[f"death_{d}_f1"]["knee_ang_B"]] for d in DIRS},
 "death_knee_ang_f5_prone": {d:[POSE[f"death_{d}_f5"]["knee_ang_A"],POSE[f"death_{d}_f5"]["knee_ang_B"]] for d in DIRS},
 "death_elbow_ang_per_frame_s": [POSE[f"death_s_f{f}"]["elbow_ang"] for f in range(6)],
 "death_scarf_length_match": scarf_death,
 "walk_back_skin_window": back_skin,
 "walk_hip_knee_cloth": {d:{
    "weight_shift_span_px": max(POSE[f"walk_{d}_f{f}"]["weight_shift_px"] for f in range(8))-min(POSE[f"walk_{d}_f{f}"]["weight_shift_px"] for f in range(8)),
    "pelvis_roll_px_per_frame": [POSE[f"walk_{d}_f{f}"]["pelvis_roll_px"] for f in range(8)],
    "knee_ang_min_swing": min(min(POSE[f"walk_{d}_f{f}"]["knee_ang"]) for f in range(8)),
    "knee_ang_max_stance": max(max(POSE[f"walk_{d}_f{f}"]["knee_ang"]) for f in range(8)),
    "panel_lag_span_px": round(max(POSE[f"walk_{d}_f{f}"]["panel_lag_px"] for f in range(8))-min(POSE[f"walk_{d}_f{f}"]["panel_lag_px"] for f in range(8)),1),
    "scarf_lag_span_px": round(max(POSE[f"walk_{d}_f{f}"]["scarf_lag_px"] for f in range(8))-min(POSE[f"walk_{d}_f{f}"]["scarf_lag_px"] for f in range(8)),1),
    "bob_px_per_frame": [POSE[f"walk_{d}_f{f}"]["bob_px"] for f in range(8)],
 } for d in DIRS},
 "idle_hurt_rim_on_black": rim,
 "idle_scarf_tip_y_max": max(scarf_max_y.values()),
 "hurt_clutch_y_f1": {d: POSE[f"hurt_{d}_f1"]["clutch_hand"][1] for d in DIRS},
}

# ---- cycle30 task checks ----
def scarf_metrics(state,d,f):
    sc=load(layer(state,d,f,"scarf")); op=sc[...,3]>0
    lab,n=ndimage.label(op); sizes=sorted([int((lab==i).sum()) for i in range(1,n+1)],reverse=True)
    ys,xs=np.where(op)
    def band(y0,y1):
        m=op&(YY>=y0)&(YY<=y1)
        if not m.any(): return {"px":0,"width":0,"cx":None}
        yy,xx=np.where(m); return {"px":int(m.sum()),"width":int(xx.max()-xx.min()+1),
                                   "cx":round(float(xx.mean()),1)}
    bands={f"y{y}":band(y,y+39) for y in (160,240,320,400,460)}
    cxs=[v["cx"] for v in bands.values() if v["cx"] is not None]
    return {"px":int(op.sum()),"components_ge200px":int(sum(1 for v in sizes if v>=200)),
            "largest_frac":round(sizes[0]/max(1,op.sum()),3) if sizes else 0,
            "bbox":[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())],
            "wrap_band_y160_199":bands["y160"],"tail_bands":bands,
            "tail_centreline_x_span_px":round(max(cxs)-min(cxs),1) if cxs else 0,
            "taper_width_y240_vs_y460":[bands["y240"]["width"],bands["y460"]["width"]]}
checks["cycle30_task"]={
 "base_only":"cycle29-A",
 "scarf_wrap_tail_idle":{d:scarf_metrics("idle",d,0) for d in DIRS},
 "scarf_death_f5":{d:scarf_metrics("death",d,5) for d in DIRS},
 "idle_timing_ms":[460,300,560,300],"idle_loop_ms":1620,
 "idle_living":{d:POSE[f"idle_{d}"] for d in DIRS},
 "walk_back_diagonal_arms":{d:{
    "forearm_diag_deg_per_frame_arm0":[POSE[f"walk_{d}_f{f}"]["arms"]["0"]["forearm_diag_deg"] for f in range(8)],
    "forearm_diag_deg_per_frame_arm1":[POSE[f"walk_{d}_f{f}"]["arms"]["1"]["forearm_diag_deg"] for f in range(8)],
    "hand_y_span_arm0":round(max(POSE[f"walk_{d}_f{f}"]["arms"]["0"]["hand"][1] for f in range(8))-min(POSE[f"walk_{d}_f{f}"]["arms"]["0"]["hand"][1] for f in range(8)),1),
    "hand_x_span_arm0":round(max(POSE[f"walk_{d}_f{f}"]["arms"]["0"]["hand"][0] for f in range(8))-min(POSE[f"walk_{d}_f{f}"]["arms"]["0"]["hand"][0] for f in range(8)),1),
 } for d in ("n","ne","nw")},
 "hurt_back_clutch":{d:{
    "hand":[POSE[f"hurt_{d}_f{f}"]["clutch_hand"] for f in range(4)],
    "elbow":[POSE[f"hurt_{d}_f{f}"]["clutch_elbow"] for f in range(4)],
    "forearm_diag_deg":[POSE[f"hurt_{d}_f{f}"]["clutch_forearm_diag_deg"] for f in range(4)],
    "crosses_centre":[POSE[f"hurt_{d}_f{f}"]["clutch_crosses_centre"] for f in range(4)],
 } for d in ("n","ne","nw")},
 "death_prone_distinct":{d:{
    "head_eff_f5":POSE[f"death_{d}_f5"]["head_eff"],"hip_f5":POSE[f"death_{d}_f5"]["hip"],
    "legA_f5":POSE[f"death_{d}_f5"]["legA"],"legB_f5":POSE[f"death_{d}_f5"]["legB"],
    "ankle_sep_f5":POSE[f"death_{d}_f5"]["ankle_sep"],
    "knee_sep_f5":POSE[f"death_{d}_f5"]["knee_sep"],
    "hand_f5":POSE[f"death_{d}_f5"]["hand"],"hand2_f5":POSE[f"death_{d}_f5"]["hand2"],
    "hand_sep_f5":POSE[f"death_{d}_f5"]["hand_sep"],
    "height_f5":death[d]["height_per_frame"][5],
 } for d in DIRS},
}
# interior black separation: interior (non-silhouette) dark-edge luminance
def interior_metrics(state,d,f):
    c=load(comp(state,d,f)).astype(int); op=c[...,3]>0
    interior=op&ndimage.binary_erosion(op,iterations=2)
    lum=c[...,:3].mean(2)
    edge_in=interior&(lum<130)&(np.abs(np.gradient(lum,axis=1))>18)
    return {"interior_edge_px":int(edge_in.sum()),
            "interior_edge_lum_mean":round(float(lum[edge_in].mean()),1) if edge_in.any() else None,
            "dark_px_frac_lt35":round(float((lum[op]<35).mean()),3)}
checks["cycle30_task"]["interior_black_separation"]={
  f"{st}_{d}_f{f}":interior_metrics(st,d,f)
  for st,d,f in (("idle","s",0),("idle","n",0),("walk","n",4),("hurt","n",1),("death","s",5),("death","n",5))}
checks["cycle30_task"]["interior_black_separation_cycle29"]={
  f"{st}_{d}_f{f}": (lambda c: {"dark_px_frac_lt35":round(float((c[...,:3].astype(int).mean(2)[c[...,3]>0]<35).mean()),3)})(
    load(os.path.join(SRC29,st,d,f"elyra_{st}_{d}_f{f}_512x768.png")))
  for st,d,f in (("idle","s",0),("idle","n",0),("walk","n",4),("hurt","n",1),("death","s",5),("death","n",5))}

json.dump(checks, open(os.path.join(ROOT, "checks.json"), "w"), indent=1)
print(json.dumps(checks, indent=1))

# ---------------- previews ----------------
def bg(w, h, kind):
    if kind == "dark": return Image.new("RGB", (w, h), (16, 17, 24))
    if kind == "black": return Image.new("RGB", (w, h), (0, 0, 0))
    if kind == "light": return Image.new("RGB", (w, h), (232, 230, 226))
    if kind == "town":
        im = Image.new("RGB", (w, h), (52, 58, 72)); dr = ImageDraw.Draw(im)
        for i in range(0, w, 64):
            dr.line([(i, h), (i + 120, int(h * 0.55))], fill=(66, 74, 90), width=2)
        for j in range(int(h * 0.55), h, 42):
            dr.line([(0, j), (w, j)], fill=(66, 74, 90), width=2)
        dr.rectangle([0, 0, w, int(h * 0.55)], fill=(38, 44, 60))
        return im
    im = Image.new("RGB", (w, h), (200, 200, 200)); dr = ImageDraw.Draw(im)
    for y in range(0, h, 24):
        for x in range(0, w, 24):
            if (x // 24 + y // 24) % 2:
                dr.rectangle([x, y, x + 23, y + 23], fill=(140, 140, 140))
    return im

def sheet(items, cols, kind, out, cell_w=256, cell_h=400, scale=0.5):
    rows = math.ceil(len(items) / cols)
    im = bg(cols * cell_w, rows * cell_h, kind); dr = ImageDraw.Draw(im)
    for i, (label, path) in enumerate(items):
        x, y = (i % cols) * cell_w, (i // cols) * cell_h
        if path and os.path.exists(path):
            sp = Image.open(path).convert("RGBA")
            sp = sp.resize((int(sp.width * scale), int(sp.height * scale)),
                           Image.NEAREST)
            im.paste(sp, (x + (cell_w - sp.width) // 2, y + 16), sp)
        dr.text((x + 6, y + 3), label,
                fill=(255, 255, 255) if kind in ("dark", "town", "black") else (20, 20, 20))
    im.save(os.path.join(ROOT, out)); print(out, im.size)

for state, nf in STATES.items():
    f = 2
    items = [(f"{state} {d} f{f}", comp(state, d, f)) for d in DIRS]
    for kind in ("dark", "light", "checker", "town", "black"):
        sheet(items, 8, kind, f"preview_{state}_8dir_{kind}.png")
    items = [(f"{state} {d} f{f}", comp(state, d, f))
             for d in DIRS for f in range(nf)]
    sheet(items, nf, "dark", f"preview_{state}_sequence_dark.png")
    sheet(items, nf, "town", f"preview_{state}_sequence_town.png")
    sheet(items, nf, "black", f"preview_{state}_sequence_black.png")

items = [(f"idle {d} f{f}", comp("idle", d, f)) for d in ("e", "w") for f in range(4)]
sheet(items, 4, "dark", "preview_turnaround_ew_dark.png")
items = []
for state, d, f26, f in (("hurt","s",1,0),("hurt","s",1,1),("death","s",1,2),
                    ("death","s",3,5),("walk","s",2,5),("walk","n",2,5),
                    ("idle","n",2,2),("idle","e",0,0)):
    items.append((f"c29 {state}{d}f{f26}", os.path.join(
        SRC29, state, d, f"elyra_{state}_{d}_f{f26}_512x768.png")))
    items.append((f"c30 {state}{d}f{f}", comp(state, d, f)))
sheet(items, 4, "dark", "preview_before_after_dark.png")

items = []
for state, d, f in (("idle", "n", 2), ("walk", "s", 5),
                    ("hurt", "s", 1), ("death", "se", 5)):
    for k in MC:
        items.append((f"{state}{d} {k}", layer(state, d, f, k)))
    items.append((f"{state}{d} COMP", comp(state, d, f)))
sheet(items, 7, "dark", "preview_layers_dark.png")
sheet(items, 7, "checker", "preview_layers_checker.png")

# closeups: arms/hands, gown, back panel, hurt face, death joints
def closeup(items, out):
    cw, ch = 340, 560; cols = 4
    rows = math.ceil(len(items)/cols)
    im = bg(cols*cw, rows*ch, "black"); dr = ImageDraw.Draw(im)
    for i,(label,path,box) in enumerate(items):
        x,y = (i%cols)*cw,(i//cols)*ch
        sp = Image.open(path).convert("RGBA").crop(box)
        sp = sp.resize((int(sp.width*1.35),int(sp.height*1.35)), Image.NEAREST)
        im.paste(sp,(x+(cw-sp.width)//2,y+18),sp)
        dr.text((x+6,y+3),label,fill=(255,255,255))
    im.save(os.path.join(ROOT,out)); print(out, im.size)
closeup([
 ("idle s arms+hands", comp("idle","s",0),(110,150,410,560)),
 ("walk s f5 lift", comp("walk","s",5),(110,380,410,768)),
 ("walk n f5 lift+back", comp("walk","n",5),(110,150,410,768)),
 ("hurt s f0 impact", comp("hurt","s",0),(110,40,410,560)),
 ("hurt s f1 clutch+face", comp("hurt","s",1),(110,40,410,560)),
 ("hurt s f3 return", comp("hurt","s",3),(110,40,410,560)),
 ("idle n back panels+core", comp("idle","n",0),(110,130,410,720)),
 ("death s f1 kneel", comp("death","s",1),(0,300,512,768)),
 ("death s f2 hipdrop", comp("death","s",2),(0,380,512,768)),
 ("death e f5 pooled", comp("death","e",5),(0,430,512,768)),
 ("death w f5 pooled", comp("death","w",5),(0,430,512,768)),
 ("walk n f5 back cover", comp("walk","n",5),(110,330,410,768)),
 ("walk ne f1 back cover", comp("walk","ne",1),(110,330,410,768)),
 ("idle s f2 rim black", comp("idle","s",2),(110,40,410,640)),
 ("hurt s f1 rim black", comp("hurt","s",1),(110,40,410,640)),
 ("scarf s wrap+tail", comp("idle","s",0),(150,110,430,560)),
 ("walk n f0 diag arms", comp("walk","n",0),(80,120,440,768)),
 ("walk n f4 diag arms", comp("walk","n",4),(80,120,440,768)),
 ("hurt n f1 back clutch", comp("hurt","n",1),(80,100,440,620)),
 ("death s f5 prone", comp("death","s",5),(0,430,512,768)),
 ("death n f5 prone", comp("death","n",5),(0,430,512,768)),
], "preview_closeups_dark.png")

TIMING = {"idle":[460,300,560,300], "walk":[180,105,85,135,180,105,85,135],
          "hurt":[85,340,210,280], "death":[240,420,360,270,460,1100]}
for state, nf in STATES.items():
    for d in DIRS:
        frames = []
        for f in range(nf):
            im = bg(256, 384, "black")
            sp = Image.open(comp(state, d, f)).convert("RGBA") \
                .resize((256, 384), Image.NEAREST)
            im.paste(sp, (0, 0), sp); frames.append(im)
        frames[0].save(os.path.join(ROOT, f"preview_{state}_{d}.gif"),
                       save_all=True, append_images=frames[1:],
                       duration=TIMING[state], loop=0)
# verify GIF frame durations read back (centisecond quantisation)
gif_timing = {}
for state in STATES:
    gif_timing[state] = {}
    for d in DIRS:
        im = Image.open(os.path.join(ROOT, f"preview_{state}_{d}.gif"))
        durs = []
        try:
            while True:
                durs.append(im.info.get("duration")); im.seek(im.tell()+1)
        except EOFError:
            pass
        gif_timing[state][d] = durs
checks["gif_timing_ms"] = {"authored": TIMING, "readback": gif_timing,
    "non_uniform_all_states": all(len(set(v)) > 1 for v in TIMING.values())}
json.dump(checks, open(os.path.join(ROOT, "checks.json"), "w"), indent=1)
json.dump({"timing_ms": TIMING, "note": "idle slower living 1620ms loop; walk contact holds; hurt impact snap; death final long hold"},
          open(os.path.join(ROOT, "timing.json"), "w"), indent=1)
print("previews done", gif_timing["walk"]["s"], gif_timing["death"]["s"])

files = []
for base, _, names in os.walk(ROOT):
    for n in sorted(names):
        if n.endswith((".png", ".gif")):
            files.append(os.path.relpath(os.path.join(base, n), ROOT))
json.dump({"frames": total, "png_gif_count": len(files), "timing_ms": TIMING, "files": files},
          open(os.path.join(ROOT, "manifest.json"), "w"), indent=1)
print("manifest", len(files))
