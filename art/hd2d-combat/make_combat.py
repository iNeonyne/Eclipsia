#!/usr/bin/env python3
"""Eclipsia HD-2D lane B: Elyra 2D combat candidate.
Rig/frame hybrid: single existing 2D body cutout transformed by a pose rig
(lean/crouch/lunge/flip/tint) + 12 separately drawn countable white shards
keyframed between allocations. NOT hand-drawn limb poses - see README limits.
Owners: Playbooks 05 (rig/clips), 07 (combat), 25 (feel/frame data), 70 (shards).
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.expanduser("~/workspace/your_files/elyra-2d-mc/char_elyra_mc_2d.png")
W = H = 512
PIVOT = (256, 462)          # feet / ground origin
BODY_H = 392                # bigger HD-2D MC read
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# ---------- body cutout: strip baked pale shards so the 12-count is honest ----------
def load_body():
    im = Image.open(SRC).convert("RGBA")
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            # baked shards: pale blue (b>>r), hair/dress are neutral white, cloak purple (r~g+b mix, darker)
            if a and b > 165 and b - r > 38 and g - r > 18:
                px[x, y] = (r, g, b, 0)
    im = im.crop(im.getbbox())
    scale = BODY_H / im.height
    return im.resize((round(im.width * scale), BODY_H), Image.LANCZOS)

BODY = load_body()

_BV={}
def body_variant(lean=0, crouch=1.0, flip=False, tint=None, alpha=255, desat=0.0, bright=1.0):
    key=(round(lean,1),round(crouch,3),flip,tint,alpha,round(desat,2),round(bright,2))
    if key in _BV: return _BV[key]
    im = BODY
    if flip:
        im = ImageOps.mirror(im)
    if desat:
        grey = ImageOps.grayscale(im.convert("RGB")).convert("RGBA")
        grey.putalpha(im.getchannel("A"))
        im = Image.blend(im, grey, desat)
    if bright != 1.0:
        rgb = ImageEnhance.Brightness(im.convert("RGB")).enhance(bright).convert("RGBA")
        rgb.putalpha(im.getchannel("A")); im = rgb
    if tint:  # multiply-ish flash, keep alpha
        overlay = Image.new("RGBA", im.size, tint + (0,))
        a = im.getchannel("A")
        im = Image.blend(im, Image.composite(overlay, im, a.point(lambda v: 110)), 0.55)
        im.putalpha(a)
    if crouch != 1.0:
        im = im.resize((round(im.width * (2 - crouch) ** 0.4), round(im.height * crouch)), Image.LANCZOS)
    if lean:
        im = im.rotate(lean, resample=Image.BICUBIC, expand=True)
    if alpha < 255:
        a = im.getchannel("A").point(lambda v: v * alpha // 255); im.putalpha(a)
    _BV[key]=im
    return im

# ---------- shards: A1 A2 / M1-M4 / S1-S6, white crystal, gold edge ----------
SIZES = {"A": (44, 15), "M": (36, 12), "S": (27, 10)}
IDS = ["A1", "A2", "M1", "M2", "M3", "M4", "S1", "S2", "S3", "S4", "S5", "S6"]
CLS = {i: i[0] for i in IDS}

def shard_sprite(cls, gold=False):
    L, T = SIZES[cls]; pad = 6
    im = Image.new("RGBA", (L + pad * 2, T + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); cy = im.height / 2
    pts = [(pad, cy), (pad + L * .32, cy - T / 2), (pad + L, cy), (pad + L * .32, cy + T / 2)]
    edge = (201, 164, 77, 255) if gold else (150, 138, 105, 255)
    d.polygon(pts, fill=(242, 242, 230, 255), outline=edge, width=2)
    d.polygon([(pad, cy), (pad + L * .32, cy - T / 2), (pad + L, cy)],
              fill=(255, 255, 250, 255))                      # lit facet
    d.polygon([(pad + L * .32, cy), (pad + L, cy), (pad + L * .32, cy + T / 2)],
              fill=(196, 205, 218, 255))                      # shade facet (pale, not blue outfit)
    d.line([(pad + 3, cy), (pad + L - 3, cy)], fill=edge, width=1)
    return im

SHARD = {(c, g): shard_sprite(c, g) for c in "AMS" for g in (False, True)}

def draw_shard(canvas, sid, x, y, ang_deg, gold=False, alpha=255, scale=1.0):
    sp = SHARD[(CLS[sid], gold)]
    if scale != 1.0:
        sp = sp.resize((round(sp.width * scale), round(sp.height * scale)), Image.LANCZOS)
    if alpha < 255:
        sp = sp.copy(); sp.putalpha(sp.getchannel("A").point(lambda v: v * alpha // 255))
    sp = sp.rotate(-ang_deg, resample=Image.BICUBIC, expand=True)
    canvas.alpha_composite(sp, (round(x - sp.width / 2), round(y - sp.height / 2)))

# ---------- shard allocations (x, y, angle) in frame space, 12 each ----------
def orbit(cx=256, cy=205, rx=150, ry=118, phase=0, lift=0):
    out = {}
    for i, sid in enumerate(IDS):
        a = phase + i * 2 * math.pi / 12
        out[sid] = (cx + rx * math.cos(a), cy - lift + ry * math.sin(a), math.degrees(a) + 90)
    return out

def line_alloc(sids, x0, y0, ang, step=34):
    dx, dy = step * math.cos(math.radians(ang)), step * math.sin(math.radians(ang))
    return {s: (x0 + dx * i, y0 + dy * i, ang) for i, s in enumerate(sids)}

def dual(la=-38, ra=-142, spread=0, reach=0):
    """6+6: left cluster tips down-left, right cluster tips down-right (angles point outward)."""
    left = ["A1", "M1", "M2", "S1", "S2", "S3"]; right = ["A2", "M3", "M4", "S4", "S5", "S6"]
    out = {}
    out.update(line_alloc(left, 198 - spread, 282, la + 180, 27 + reach))   # anchor near hand, tips out
    out.update(line_alloc(right, 314 + spread, 282, ra + 180, 27 + reach))
    # re-angle shards along their cluster axis
    for s in left: out[s] = (out[s][0], out[s][1], la)
    for s in right: out[s] = (out[s][0], out[s][1], ra)
    return out

def sword(ang=-42, reach=0):
    blade = ["A1", "A2", "M1", "M2", "M3", "M4", "S1", "S2", "S3", "S4"]
    out = line_alloc(blade, 178, 368, ang, 29 + reach)
    out["S5"] = (150, 185, -70); out["S6"] = (128, 235, -95)   # 2 counterweight orbit, off blade line
    return out

def scythe(rot=0, reach=0):
    cres = ["A1", "M1", "M2", "M3", "M4", "S1", "S2", "S3", "S4"]
    out = {}; cx, cy, R = 300, 235, 138 + reach
    for i, s in enumerate(cres):
        a = math.radians(-115 + rot + i * 24)
        out[s] = (cx + R * math.cos(a), cy + R * math.sin(a), math.degrees(a) + 90)
    inner = ["A2", "S5", "S6"]
    for i, s in enumerate(inner):
        a = math.radians(-60 + rot + i * 42)
        out[s] = (cx + 52 * math.cos(a), cy + 52 * math.sin(a), math.degrees(a) + 90)
    return out

def fan(cx=256, cy=270, R=165, a0=-160, a1=-20):
    out = {}
    for i, sid in enumerate(IDS):
        a = math.radians(a0 + (a1 - a0) * i / 11)
        out[sid] = (cx + R * math.cos(a), cy + R * math.sin(a), math.degrees(a))
    return out

def ring(cx=256, cy=265, R=175, phase=0):
    return orbit(cx, cy, R, R * 0.82, phase)

def scatter(seed=3, dim=False):
    out = {}
    for i, sid in enumerate(IDS):
        a = i * 2.399 + seed; r = 90 + (i * 37) % 130
        out[sid] = (256 + r * math.cos(a), 300 + r * 0.55 * math.sin(a) + (i % 4) * 22, math.degrees(a))
    return out

def lerp_alloc(a, b, t):
    t = t * t * (3 - 2 * t)  # smoothstep: slow gather, snap lock
    out = {}
    for s in IDS:
        x = a[s][0] + (b[s][0] - a[s][0]) * t; y = a[s][1] + (b[s][1] - a[s][1]) * t
        da = (b[s][2] - a[s][2] + 180) % 360 - 180
        out[s] = (x, y, a[s][2] + da * t)
    return out

# ---------- frame renderer ----------
def render(alloc, pose=None, arc=None, gold=False, shard_alpha=255, shard_scale=1.0,
           ghost=None, ring_fx=None, pulse=None, bg=None):
    pose = pose or {}
    im = Image.new("RGBA", (W, H), bg or (0, 0, 0, 0))
    d = ImageDraw.Draw(im, "RGBA")
    d.ellipse([PIVOT[0] - 105, PIVOT[1] - 16, PIVOT[0] + 105, PIVOT[1] + 16], fill=(30, 22, 48, 110))
    if ring_fx:  # (radius, alpha, colour)
        r, al, col = ring_fx
        d.ellipse([256 - r, 300 - r * .42, 256 + r, 300 + r * .42], outline=col + (al,), width=5)
    if ghost:  # dash afterimage: (dx, alpha)
        g = body_variant(lean=pose.get("lean", 0), flip=pose.get("flip", False), alpha=ghost[1], tint=(90, 60, 160))
        im.alpha_composite(g, (round(PIVOT[0] - g.width / 2 + ghost[0] + pose.get("x", 0)),
                               round(PIVOT[1] - g.height + pose.get("y", 0))))
    if arc:  # slash smear (cx, cy, r, start, end, alpha) white-gold, never solid weapon
        cx, cy, r, s0, s1, al = arc
        for k, (rr, aa) in enumerate([(r, al), (r - 26, al // 2), (r + 20, al // 3)]):
            d.pieslice([cx - rr, cy - rr, cx + rr, cy + rr], s0, s1, fill=(255, 240, 200, min(aa,58)))
    body = body_variant(**{k: pose[k] for k in ("lean", "crouch", "flip", "tint", "alpha", "desat", "bright") if k in pose})
    bx = round(PIVOT[0] - body.width / 2 + pose.get("x", 0))
    by = round(PIVOT[1] - body.height + pose.get("y", 0))
    im.alpha_composite(body, (bx, by))
    if pulse:  # ultimate self-damage beat: dark-red (70 D1 proposal, not purple)
        d.ellipse([256 - 95, 130, 256 + 95, 470], outline=(150, 20, 30, pulse), width=7)
    for sid in IDS:  # exactly 12, always
        x, y, a = alloc[sid]
        draw_shard(im, sid, x + pose.get("x", 0) * 0.55, y + pose.get("y", 0) * 0.4, a,
                   gold=gold, alpha=shard_alpha, scale=shard_scale)
    return im

def seq(keys, n):
    """keys: list of (alloc, pose, kwargs) keyframes -> n interpolated frames."""
    frames = []
    for i in range(n):
        t = i / max(1, n - 1) * (len(keys) - 1)
        k = min(int(t), len(keys) - 2); f = t - k
        alloc = lerp_alloc(keys[k][0], keys[k + 1][0], f)
        pose = {}
        for pk in set(keys[k][1]) | set(keys[k + 1][1]):
            va, vb = keys[k][1].get(pk), keys[k + 1][1].get(pk)
            if isinstance(va, (int, float)) and isinstance(vb, (int, float)):
                pose[pk] = va + (vb - va) * f
            elif f < 0.5 and va is not None: pose[pk] = va
            elif vb is not None: pose[pk] = vb
        kw = keys[k + 1][2] if f > 0.45 else keys[k][2]
        frames.append(render(alloc, pose, **kw))
    return frames

K = lambda a, p=None, **kw: (a, p or {}, kw)

CLIPS = {}
# ready / idle loops
for name, alloc in [("ready_dual", dual()), ("ready_sword", sword()), ("ready_scythe", scythe())]:
    CLIPS[name] = seq([K(alloc, {"y": 0}), K(alloc, {"y": -5}), K(alloc, {"y": 0})], 4)
CLIPS["orbit_idle"] = seq([K(orbit(phase=0)), K(orbit(phase=0.5), {"y": -4}), K(orbit(phase=1.0))], 4)
# assembly / form switch (180-280ms, 25 s3; readable early, settle late per 70 s6.3)
CLIPS["assemble_orbit_to_dual"] = seq([K(orbit()), K(fan(R=120), {"crouch": .97}), K(dual(), {"lean": -3})], 8)
CLIPS["switch_dual_to_sword"] = seq([K(dual()), K(fan(R=135), {"lean": 3}), K(sword(), {"lean": -4})], 8)
CLIPS["switch_sword_to_scythe"] = seq([K(sword()), K(ring(R=150), {"crouch": .96}), K(scythe(), {"lean": -5})], 8)
# basic combos (hit counts 25 s3: Dual 4 / Sword 3 / Scythe 3)
CLIPS["dual_combo"] = seq([
    K(dual(), {"lean": 2}), K(dual(la=-95, ra=-150), {"lean": -7, "x": 16}, arc=(300, 285, 165, -95, -15, 90)),
    K(dual(la=-30, ra=-85), {"lean": 7, "x": 26}, arc=(285, 285, 165, 160, 235, 90)),
    K(dual(la=-120, ra=-60, spread=18), {"lean": -6, "x": 38, "crouch": .95}, arc=(300, 270, 180, -120, -20, 110)),
    K(dual(la=-55, ra=-125, spread=30, reach=6), {"lean": 0, "x": 52, "y": -14}, arc=(300, 260, 195, -150, 30, 130)),
    K(dual(), {"x": 30})], 12)
CLIPS["sword_combo"] = seq([
    K(sword(-95), {"lean": 5}), K(sword(-18, 5), {"lean": -8, "x": 20}, arc=(300, 300, 205, -80, 15, 105)),
    K(sword(-115), {"lean": 6, "x": 28}), K(sword(-30, 5), {"lean": -7, "x": 44}, arc=(300, 300, 205, 150, 235, 105)),
    K(sword(-80, 8), {"lean": -3, "x": 58, "y": -10, "crouch": .96}, arc=(290, 280, 225, -95, 55, 130)),
    K(sword(), {"x": 34})], 10)
CLIPS["scythe_combo"] = seq([
    K(scythe(-28), {"lean": 6, "crouch": .97}), K(scythe(38, 8), {"lean": -9, "x": 22}, arc=(300, 255, 215, -105, 35, 115)),
    K(scythe(-42), {"lean": 7, "x": 30}), K(scythe(52, 10), {"lean": -8, "x": 48}, arc=(300, 255, 225, 140, 255, 115)),
    K(scythe(75, 14), {"lean": -5, "x": 62, "crouch": .94}, arc=(300, 255, 240, -140, 60, 145)),
    K(scythe(), {"x": 36})], 11)
# skills: slot jobs 70/49 (S1 expression, S2 utility/AoE, S3 big shape) - staging proposals
skill_defs = {
 "dual_skill1_crosscut": [K(dual(spread=26), {"lean": 4}), K(dual(la=-100, ra=-80, spread=-6), {"x": 42, "lean": -6}, arc=(300, 275, 185, -110, -10, 125)), K(dual(), {"x": 24})],
 "dual_skill2_shard_dash": [K(dual(), {"lean": 6}), K(fan(cx=330, R=120, a0=-170, a1=10), {"x": 95, "lean": -12}, ghost=(-70, 90)), K(dual(), {"x": 130, "lean": -4})],
 "dual_skill3_fan_volley": [K(dual()), K(fan(R=105), {"crouch": .95}), K(fan(cx=360, R=150, a0=-95, a1=35), {"lean": -6, "x": 18}, arc=(360, 270, 175, -80, 45, 80)), K(dual(), {})],
 "sword_skill1_pierce_line": [K(sword(-70)), K(sword(-6, 14), {"x": 66, "lean": -10}, arc=(350, 300, 150, -35, 12, 110)), K(sword(), {"x": 36})],
 "sword_skill2_counter_arc": [K(sword(-130), {"lean": 7}), K(sword(-25, 6), {"lean": -9, "x": 14}, arc=(300, 290, 215, -125, 25, 130)), K(sword(), {})],
 "sword_skill3_planted_ring": [K(sword(-90), {"crouch": .95}), K(ring(R=185), {"y": -8}, ring_fx=(185, 150, (255, 225, 160))), K(sword(), {})],
 "scythe_skill1_wide_reap": [K(scythe(-50), {"lean": 7}), K(scythe(65, 12), {"lean": -10, "x": 26}, arc=(300, 255, 245, -130, 55, 140)), K(scythe(), {})],
 "scythe_skill2_pull_crescent": [K(scythe(30, 16), {"lean": -4}), K(scythe(-18, -6), {"lean": 8, "x": -14}, arc=(320, 255, 200, -60, 70, 90)), K(scythe(), {})],
 "scythe_skill3_eclipse_wheel": [K(scythe()), K(ring(R=195, phase=.4), {"y": -16}, ring_fx=(195, 140, (255, 225, 160))), K(scythe(40, 10), {"lean": -7, "x": 30}, arc=(300, 255, 240, -120, 50, 140)), K(scythe(), {})],
}
for n, keys in skill_defs.items():
    CLIPS[n] = seq(keys, 7)
# dash / hurt / death / ultimate
CLIPS["dash"] = seq([K(orbit(rx=125, ry=95), {"lean": 4}),
                     K(fan(cx=210, R=115, a0=120, a1=245), {"x": 85, "lean": -14, "crouch": .96}, ghost=(-75, 110)),
                     K(orbit(cx=340, rx=125, ry=95), {"x": 140, "lean": -5}, ghost=(-60, 60))], 7)
CLIPS["hurt"] = seq([K(dual(), {}),
                     K(scatter(1), {"lean": 11, "x": -26, "tint": (200, 40, 45), "bright": 1.25}),
                     K(dual(spread=14), {"lean": 6, "x": -18}),
                     K(dual(), {"x": -8})], 7)
CLIPS["death"] = seq([K(dual(), {"tint": (180, 40, 45)}),
                      K(scatter(2), {"lean": 16, "crouch": .92, "desat": .45, "y": 6}, ),
                      K(scatter(5), {"lean": 34, "crouch": .78, "desat": .8, "alpha": 170, "y": 26}),
                      K(scatter(8), {"lean": 52, "crouch": .6, "desat": 1.0, "alpha": 70, "y": 48})], 10)
# death frames: dim shards progressively
CLIPS["death"] = [f for f in CLIPS["death"]]
CLIPS["ultimate_activate"] = seq([
    K(orbit(rx=135, ry=105), {"crouch": .97}),
    K(ring(R=110), {"y": -6}, pulse=200),                      # self-damage beat (dark-red proposal)
    K(ring(R=205, phase=.5), {"y": -20, "bright": 1.18}, ring_fx=(205, 190, (255, 215, 130)), gold=True),
    K(dual(spread=34, reach=8), {"y": -12, "lean": -4}, gold=True, shard_scale=1.18),
    K(dual(spread=26, reach=6), {"y": -6}, gold=True, shard_scale=1.15)], 11)
for form, alloc in [("dual", dual(spread=26, reach=6)), ("sword", sword(-42, 8)), ("scythe", scythe(0, 12))]:
    CLIPS[f"ultimate_ready_{form}"] = seq([K(alloc, {"y": -6}), K(alloc, {"y": -12})], 3)
    CLIPS[f"ultimate_ready_{form}"] = [render(alloc, {"y": -6 - 3 * i}, gold=True, shard_scale=1.15) for i in range(3)]

# ---------- timing data (ms; 25 s3 seeds, midpoints picked; skills = proposal) ----------
TIMING = {  # clip: startup, active, recovery, hitstop, cancel, note
 "dual_combo":        [(75, 90, 115, 32, "dash/switch early-recovery", "per hit x4; ender recovery 260")],
 "sword_combo":       [(130, 120, 190, 55, "dash/switch mid-recovery", "per hit x3; ender recovery 370")],
 "scythe_combo":      [(220, 160, 320, 85, "dash/switch late-recovery", "per hit x3; ender recovery 610; startup filled with assembly motion")],
 "assemble_orbit_to_dual": [(0, 0, 230, 0, "actionable before settle", "form switch 180-280ms band")],
 "switch_dual_to_sword":   [(0, 0, 230, 0, "actionable before settle", "form switch 180-280ms band")],
 "switch_sword_to_scythe": [(0, 0, 230, 0, "actionable before settle", "form switch 180-280ms band")],
 "dash":   [(0, 180, 120, 0, "cancels per form table", "i-frames inside active: proposal, tune; press->motion next frame")],
 "hurt":   [(0, 0, 320, 75, "none until recovery end", "mercy i-frames after: 0.5-1.5s sourced range, tune (07)")],
 "death":  [(0, 0, 1400, 120, "none", "then sanctuary respawn (gameplay only, canon)")],
 "ultimate_activate": [(420, 260, 520, 160, "none during activation", "self-damage at activation beat, floor 1 HP (canon); enhanced window after")],
}
for n in skill_defs:
    tier = 1 if "skill1" in n else 2 if "skill2" in n else 3
    base = {"dual": (110, 120, 240), "sword": (170, 150, 320), "scythe": (260, 190, 460)}[n.split("_")[0]]
    TIMING[n] = [(base[0] + 60 * (tier - 1), base[1] + 40 * (tier - 1), base[2] + 110 * (tier - 1),
                  [40, 60, 90][tier - 1], "dash late-recovery" if tier == 3 else "dash mid-recovery",
                  f"Skill {tier} staging proposal; cooldown/cost owned by 48/49, not set here")]

# ---------- export frames + sheets ----------
os.makedirs(f"{ROOT}/frames", exist_ok=True); os.makedirs(f"{ROOT}/spritesheets", exist_ok=True)
os.makedirs(f"{ROOT}/shards", exist_ok=True)
for c in "AMS":
    SHARD[(c, False)].save(f"{ROOT}/shards/shard_{c}_white.png")
    SHARD[(c, True)].save(f"{ROOT}/shards/shard_{c}_ultimate_gold.png")
manifest = {"pivot_px": PIVOT, "frame_px": [W, H], "body_height_px": BODY_H,
            "shards": {"count": 12, "ids": IDS, "allocations": {
                "dual": "6+6 (each 1A+2M+3S)", "sword": "10 blade + 2S counterweight orbit",
                "scythe": "9 crescent + 3 inner counter-arc (1A+2S)"}},
            "input_buffer_ms": 200, "clips": {}}
for name, frames in CLIPS.items():
    d = f"{ROOT}/frames/{name}"; os.makedirs(d, exist_ok=True)
    for i, f in enumerate(frames):
        f.save(f"{d}/frame_{i:02d}.png")
    sheet = Image.new("RGBA", (W * len(frames), H), (0, 0, 0, 0))
    for i, f in enumerate(frames):
        sheet.alpha_composite(f, (i * W, 0))
    sheet.save(f"{ROOT}/spritesheets/{name}.png")
    t = TIMING.get(name, [(0, 0, 0, 0, "loop", "ready/idle loop")])[0]
    manifest["clips"][name] = {"frames": len(frames), "fps_preview": 12,
        "startup_ms": t[0], "active_ms": t[1], "recovery_ms": t[2], "hitstop_ms": t[3],
        "cancel": t[4], "note": t[5], "sheet": f"spritesheets/{name}.png"}

# 8-direction mapping: shard arc rotates now; body poses are 1 direction (front 3/4) + flip
manifest["directions_8"] = {d: {"arc_angle_deg": a, "body": "flip" if d in ("W", "NW", "SW") else "front-3/4 base",
                               "status": "shard-arc only; true body pose NOT RUN"}
    for d, a in [("E", 0), ("SE", 45), ("S", 90), ("SW", 135), ("W", 180), ("NW", 225), ("N", 270), ("NE", 315)]}
with open(f"{ROOT}/combat_clips.json", "w") as f:
    json.dump(manifest, f, indent=2)

# ---------- contact sheet ----------
def font(sz, bold=True): return ImageFont.truetype(FONT if bold else FONT_R, sz)
ROWS = [("READY / ASSEMBLY", ["orbit_idle", "ready_dual", "ready_sword", "ready_scythe", "assemble_orbit_to_dual", "switch_sword_to_scythe"]),
        ("BASIC COMBOS  (Dual x4 · Sword x3 · Scythe x3)", ["dual_combo", "sword_combo", "scythe_combo"]),
        ("SKILLS  (3 per form — staging proposals)", ["dual_skill1_crosscut", "dual_skill3_fan_volley", "sword_skill1_pierce_line",
                                                       "sword_skill3_planted_ring", "scythe_skill1_wide_reap", "scythe_skill3_eclipse_wheel"]),
        ("DASH · HURT · DEATH · ULTIMATE (self-damage, floor 1 HP)", ["dash", "hurt", "death", "ultimate_activate",
                                                                      "ultimate_ready_sword", "ultimate_ready_scythe"])]
CELL, LAB = 330, 34
sheet = Image.new("RGB", (CELL * 6 + 40, 150 + len(ROWS) * (CELL + LAB + 88) + 150), (18, 14, 28))
d = ImageDraw.Draw(sheet)
d.text((28, 22), "ECLIPSIA HD-2D — ELYRA 2D COMBAT CANDIDATE  (lane B)", font=font(38), fill=(255, 225, 160))
d.text((28, 72), "12 white shards, countable in every frame · Dual 6+6 · Sword 10+2 · Scythe 9+3 · no solid weapon / no hilt",
       font=font(24, False), fill=(220, 214, 235))
d.text((28, 104), "One active beat per clip below; full frame strips in spritesheets/ + preview.gif/mp4. Rig/frame hybrid staging — not final hand-drawn poses.",
       font=font(24, False), fill=(170, 160, 200))
y = 150
for title, names in ROWS:
    d.text((28, y), title, font=font(27), fill=(201, 164, 77)); y += 42
    cw = (CELL * 6) // len(names)
    for i, name in enumerate(names):
        frames = CLIPS[name]; fr = frames[round(0.62 * (len(frames) - 1))]
        x = 20 + i * cw
        d.rounded_rectangle([x, y, x + cw - 12, y + CELL], 14, fill=(30, 24, 48), outline=(90, 74, 130), width=2)
        th = min(cw - 24, CELL - 44)
        thumb = fr.resize((th, th), Image.LANCZOS)
        sheet.paste(thumb, (x + (cw - 12 - th)//2, y + CELL - th - 6), thumb)
        d.text((x + 12, y + 10), name, font=font(19), fill=(255, 255, 255))
        t = TIMING.get(name, [(0, 0, 0, 0, "", "loop")])[0]
        d.text((x + 12, y + CELL + 4), f"S{t[0]} · A{t[1]} · R{t[2]} ms" if (t[0] or t[1] or t[2]) else "ready / idle loop",
               font=font(18, False), fill=(190, 180, 220))
    y += CELL + LAB + 46
d.text((28, y + 6), "8-dir start: shard arcs rotate to 8 facings (combat_clips.json); body is front-3/4 + flip only — N/E body poses NOT RUN.",
       font=font(23, False), fill=(220, 214, 235))
d.text((28, y + 42), "Ultimate cost beat = dark-red pulse (Playbook 70 D1 proposal). Concept purple crystals vs canon white shards: white used, conflict flagged in README.",
       font=font(23, False), fill=(170, 160, 200))
sheet.save(f"{ROOT}/contact_sheet.png")

# ---------- preview gif (labelled montage, dark bg) ----------
order = ["assemble_orbit_to_dual", "dual_combo", "switch_dual_to_sword", "sword_combo",
         "switch_sword_to_scythe", "scythe_combo", "dual_skill3_fan_volley", "sword_skill3_planted_ring",
         "scythe_skill3_eclipse_wheel", "dash", "hurt", "ultimate_activate", "death"]
gif = []
for name in order:
    for fr in CLIPS[name]:
        canvas = Image.new("RGB", (512, 560), (22, 17, 36))
        canvas.paste(fr, (0, 40), fr)
        dd = ImageDraw.Draw(canvas); dd.text((16, 10), name, font=font(24), fill=(255, 225, 160))
        gif.append(canvas)
gif[0].save(f"{ROOT}/preview.gif", save_all=True, append_images=gif[1:], duration=110, loop=0)
os.makedirs(f"{ROOT}/_mp4frames", exist_ok=True)
for i, g in enumerate(gif):
    g.save(f"{ROOT}/_mp4frames/{i:04d}.png")
print(f"clips={len(CLIPS)} frames={sum(len(v) for v in CLIPS.values())} gif={len(gif)} contact={sheet.size}")
