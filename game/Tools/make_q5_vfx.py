#!/usr/bin/env python3
"""Q-5 VFX candidate sheets (maker pass, 2026-12-27).

Fixes the Q5 audit identity failures by construction:
- Dawnbrand: ONE directional sweeping arc + rays from an Elyra-side
  origin (pivot x=0.18), never a symmetric oval/star.
- Dual-blade rows are silhouette-distinct: diag-down, diag-up mirror,
  rising cross, twin open crossing arcs (no closed finisher oval).
- Hit = directional spike burst; crit = cross-star + BROKEN arcs
  (no full ring); block = shield fan; hurt = inward red shards
  (no ring). Heal = broken rune ring (row 0, ground) + mint motes /
  white shard (row 1, above actors) so sorting can split.
  Cleanse = irregular purple pool cracking to dull fragments
  (row 0) + thin gold edge / normality motes (row 1), no starburst.
- Boss impact = irregular asymmetric corruption mass + tendril
  residue lingering after peak (Void language is geometric; this is
  not). Telegraphs are NOT in these sheets: the mesh TelegraphView
  owns drawn==true fairness, driven by gameplay ticks.
- Dash = white shard stamps only (no ring/diamond loot read).
- V-04: ambient dust/leaves/ash, shadow blob, dissolve, shrine
  unlock rays, level-up shard orbit, dotted safe boundary, status
  aura arcs.
Colour law: white crystal, gold Radiance, mint heal only,
red = danger/hurt only, purple = corruption only, plum outline.
Hard alpha {0,255}, 256 PPU, point filter. Peak frame = damage
tick; dissipation shrinks (measured by validate_q5_vfx.py).
Candidate only: independent QC + playtest + device proof owed.
"""
import math, os, random
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(__file__), "..", "Assets",
                   "Resources", "Production", "VFX")
rng = random.Random(20261227)

WHITE=(255,255,255,255); CRYSTAL=(238,240,248,255)
GOLD_L=(255,224,138,255); GOLD=(232,178,62,255); GOLD_D=(176,116,28,255)
PLUM=(58,38,66,255)
RED_L=(255,84,72,255); RED=(205,32,40,255); RED_D=(122,14,26,255)
PUR_L=(214,92,255,255); PUR=(128,44,196,255); PUR_D=(62,20,104,255)
PUR_X=(24,10,40,255)
MINT=(216,232,168,255); MINT_D=(120,160,90,255)
DULL=(150,148,160,255); DULL_D=(92,90,104,255)
LEAF=(140,170,90,255); LEAF_D=(90,120,60,255)

def sheet(name, cw, ch, rows, cols, draw):
    im = Image.new("RGBA", (cw*cols, ch*rows), (0,0,0,0))
    for r in range(rows):
        for c in range(cols):
            cell = Image.new("RGBA", (cw, ch), (0,0,0,0))
            draw(ImageDraw.Draw(cell), cw, ch, r, c, cols)
            im.paste(cell, (c*cw, r*ch))
    path = os.path.join(OUT, name)
    im.save(path)
    print("wrote", name, im.size)

def shard(d, cx, cy, w, h, fill=CRYSTAL, edge=PLUM):
    d.polygon([(cx,cy-h),(cx+w,cy),(cx,cy+h),(cx-w,cy)], fill=fill, outline=edge)

def arc_band(d, cx, cy, r, w, a0, a1, fill, edge=PLUM, squash=1.0):
    # thick arc as polygon strip (screen space, y down)
    pts_o, pts_i = [], []
    n = max(8, int(abs(a1-a0)/6))
    for i in range(n+1):
        a = math.radians(a0 + (a1-a0)*i/n)
        pts_o.append((cx+math.cos(a)*(r+w/2), cy+math.sin(a)*(r+w/2)*squash))
        pts_i.append((cx+math.cos(a)*(r-w/2), cy+math.sin(a)*(r-w/2)*squash))
    d.polygon(pts_o + pts_i[::-1], fill=fill, outline=edge)

# ---- V-01 Dawnbrand: directional sweep, origin left, peak f3/8 ----
def dawn(d, w, h, r, c, cols):
    ox, oy = w*0.18, h*0.5
    scale = [0.35,0.55,0.8,1.0,0.82,0.6,0.4,0.22][c]
    sweep = [28,48,70,92,84,62,40,24][c]  # degrees, centred on +x
    R = w*0.50*scale
    arc_band(d, ox, oy, R, 26*scale+5, -sweep/2, sweep/2, GOLD)
    arc_band(d, ox, oy, R, 16*scale+3, -sweep/2, sweep/2, GOLD_L, edge=GOLD_D)
    # white crystal shards riding the leading edge + rays at peak
    for k in range(5):
        a = math.radians(-sweep/2 + sweep*k/4)
        x, y = ox+math.cos(a)*R, oy+math.sin(a)*R
        shard(d, x, y, 7*scale+2, 14*scale+3)
    if c in (2,3,4):
        for k in range(7):
            a = math.radians(-60 + 20*k)
            x0,y0 = ox+math.cos(a)*(R*0.45), oy+math.sin(a)*(R*0.45)
            x1,y1 = ox+math.cos(a)*(R*0.92), oy+math.sin(a)*(R*0.92)
            d.line([x0,y0,x1,y1], fill=WHITE if k%2 else GOLD_L, width=5)
    shard(d, ox, oy, 10, 20)  # Elyra-side origin crystal, always
sheet("VFX_Q5DawnbrandArc_Sheet.png", 384, 320, 1, 8, dawn)

# ---- V-01 Dual-blade ribbons: 4 distinct silhouettes, peak f2/6 ----
def ribbons(d, w, h, r, c, cols):
    cx, cy = w*0.5, h*0.5
    s = [0.4,0.75,1.0,0.8,0.5,0.28][c]
    L, Wd = w*0.42*s, 30*s+5
    def ribbon(angle, off, fill, edge=PLUM):
        a = math.radians(angle); px, py = -math.sin(a)*off, math.cos(a)*off
        dx, dy = math.cos(a)*L, math.sin(a)*L
        nx, ny = -math.sin(a)*Wd/2, math.cos(a)*Wd/2
        d.polygon([(cx+px-dx,cy+py-dy),(cx+px+dx,cy+py+dy),
                   (cx+px+dx*0.82+nx,cy+py+dy*0.82+ny),
                   (cx+px-dx*0.82-nx,cy+py-dy*0.82-ny)], fill=fill, outline=edge)
        ribbon_inner = [(cx+px-dx*0.8,cy+py-dy*0.8),(cx+px+dx*0.8,cy+py+dy*0.8)]
        d.line(ribbon_inner, fill=WHITE, width=max(2,int(6*s)))
    if r == 0:    # combo1 diag down-right + echo below
        ribbon(35, -26*s, GOLD); ribbon(35, 34*s, GOLD_D)
    elif r == 1:  # combo2 diag up-right (mirror read) + echo above
        ribbon(-35, 26*s, GOLD); ribbon(-35, -34*s, GOLD_D)
    elif r == 2:  # combo3 rising cross
        ribbon(-55, 0, GOLD); ribbon(55, 0, GOLD_L)
    else:         # finisher twin OPEN crossing arcs, no oval
        arc_band(d, cx, cy, w*0.34*s, 26*s+4, -140, 40, GOLD, squash=0.72)
        arc_band(d, cx, cy, w*0.34*s, 26*s+4, 40, 220, GOLD_L, squash=0.72)
    shard(d, cx, cy, 8*s+2, 15*s+3)
sheet("VFX_Q5DualBladeRibbons_Sheet.png", 384, 320, 4, 6, ribbons)

# ---- V-02 Hit/crit/block/hurt, peak f1/6 (damage tick) ----
def hit(d, w, h, r, c, cols):
    cx, cy = w*0.5, h*0.5
    s = [0.55,1.0,0.78,0.55,0.36,0.2][c]
    if r == 0:  # directional burst, spikes biased +x (contact)
        for k in range(9):
            a = math.radians(-80 + 20*k)
            ln = (70 if k%2==0 else 42)*s
            d.line([cx,cy,cx+math.cos(a)*ln,cy+math.sin(a)*ln],
                   fill=GOLD_L if k%2 else WHITE, width=max(2,int(7*s)))
        shard(d, cx, cy, 9*s+2, 16*s+2)
    elif r == 1:  # crit cross-star + broken arcs, never a full ring
        for ang in (0,90,180,270):
            a = math.radians(ang)
            d.polygon([(cx+math.cos(a)*86*s,cy+math.sin(a)*86*s),
                       (cx+math.cos(a+1.57)*13*s,cy+math.sin(a+1.57)*13*s),
                       (cx+math.cos(a-1.57)*13*s,cy+math.sin(a-1.57)*13*s)],
                      fill=WHITE, outline=PLUM)
        for a0 in (20,110,200,290):
            arc_band(d, cx, cy, 62*s, 10*s+2, a0, a0+45, GOLD)
        shard(d, cx, cy, 11*s+2, 19*s+2, fill=GOLD_L)
    elif r == 2:  # block shield fan facing -x, expands then settles
        arc_band(d, cx+30*s, cy, 74*s, 20*s+4, 115, 245, CRYSTAL)
        arc_band(d, cx+30*s, cy, 74*s, 8*s+2, 115, 245, GOLD_L, edge=GOLD_D)
        for k in range(5):
            a = math.radians(130+25*k)
            x,y = cx+30*s+math.cos(a)*96*s, cy+math.sin(a)*96*s
            shard(d, x, y, 5*s+1, 9*s+2)
    else:  # hurt: inward red shards only, no ring, peak f0 handled
        ss = [1.0,0.85,0.65,0.45,0.3,0.18][c]  # instant feedback
        for k in range(8):
            a = math.radians(22+45*k)
            x0,y0 = cx+math.cos(a)*88*ss, cy+math.sin(a)*88*ss
            x1,y1 = cx+math.cos(a)*34*ss, cy+math.sin(a)*34*ss
            d.polygon([(x1,y1),
                       (x0+math.cos(a+1.57)*11*ss,y0+math.sin(a+1.57)*11*ss),
                       (x0+math.cos(a-1.57)*11*ss,y0+math.sin(a-1.57)*11*ss)],
                      fill=RED if k%2 else RED_L, outline=RED_D)
sheet("VFX_Q5HitSpark_Sheet.png", 256, 256, 4, 6, hit)

# ---- V-03 Heal: row0 broken rune ring (ground), row1 mint motes ----
def heal(d, w, h, r, c, cols):
    cx, cy = w*0.5, h*0.62
    if r == 0:
        for k in range(6):  # broken ring: gaps are the identity
            a0 = c*15 + k*60
            arc_band(d, cx, cy, w*0.36, 13, a0, a0+38, GOLD, squash=0.5)
            a = math.radians(a0+19)
            x,y = cx+math.cos(a)*w*0.36, cy+math.sin(a)*w*0.36*0.5
            d.polygon([(x,y-11),(x+8,y),(x,y+11),(x-8,y)],
                      fill=MINT, outline=PLUM)
    else:
        for k in range(10):  # mint motes rising (visible mint)
            x = cx + ((k*53 + c*17) % 260) - 130
            y = cy - ((k*37 + c*26) % 170)
            shard(d, x, y, 5, 9, fill=MINT, edge=MINT_D)
        shard(d, cx, cy-118+((c%2)*8), 13, 26)  # hovering white shard
sheet("VFX_Q5HealRing_Sheet.png", 384, 320, 2, 8, heal)

# ---- V-03 Cleanse: row0 pool->dull fragments, row1 thin edge ----
def cleanse(d, w, h, r, c, cols):
    cx, cy = w*0.5, h*0.58
    if r == 0:
        shrink = 1.0 - c*0.13
        if shrink > 0.25:  # irregular corruption pool, asymmetric
            pts=[]
            for k in range(14):
                a = 2*math.pi*k/14
                rad = (0.75+0.35*math.sin(k*2.7)) * w*0.34*shrink
                pts.append((cx+math.cos(a)*rad, cy+math.sin(a)*rad*0.45))
            d.polygon(pts, fill=PUR_D, outline=PUR_X)
            pts2=[(cx+(x-cx)*0.62, cy+(y-cy)*0.62) for x,y in pts]
            d.polygon(pts2, fill=PUR, outline=PUR_D)
        for k in range(c*2):  # dull falling fragments, no sparkle
            x = cx + ((k*67) % 260) - 130
            y = cy - 60 + ((k*29 + c*18) % 110)
            d.rectangle([x-6,y-4,x+6,y+4], fill=DULL, outline=DULL_D)
    else:
        rad = w*0.10 + c*w*0.045
        arc_band(d, cx, cy, rad, 7, 0, 360, GOLD_L, edge=GOLD_D, squash=0.45)
        if c >= 4:
            for k in range(8):
                x = cx + ((k*71) % 280) - 140
                y = cy - 30 - ((k*23 + c*9) % 90)
                shard(d, x, y, 4, 8, fill=MINT, edge=MINT_D)
sheet("VFX_Q5SanctuaryCleanse_Sheet.png", 384, 320, 2, 8, cleanse)

# ---- V-02 Boss impact: irregular corruption + tendril residue ----
def boss(d, w, h, r, c, cols):
    cx, cy = w*(0.34 if r==0 else 0.5), h*0.55
    s = [0.7,1.0,0.85,0.62,0.45,0.3][c]  # peak f1 = impact tick
    pts=[]
    for k in range(16):
        a = 2*math.pi*k/16
        rad = (0.62+0.45*abs(math.sin(k*1.9+r))) * w*0.30*s
        pts.append((cx+math.cos(a)*rad, cy+math.sin(a)*rad*0.5))
    d.polygon(pts, fill=PUR_D, outline=PUR_X)
    pts2=[(cx+(x-cx)*0.6, cy+(y-cy)*0.6) for x,y in pts]
    d.polygon(pts2, fill=PUR, outline=PUR_D)
    for k in range(7):  # tendrils, asymmetric lengths
        a = math.radians(k*51 + r*23)
        ln = (90+((k*37)%70))*s
        x1,y1 = cx+math.cos(a)*ln, cy+math.sin(a)*ln*0.5
        d.line([cx,cy,x1,y1], fill=PUR_L if k%3==0 else PUR,
               width=max(3,int(11*s)))
        d.ellipse([x1-8*s,y1-8*s,x1+8*s,y1+8*s], fill=PUR_D, outline=PUR_X)
    if c >= 2:  # residue blobs linger after peak
        for k in range(6):
            x = cx + ((k*83+r*31) % 300) - 150
            y = cy + ((k*41) % 70) - 20
            d.ellipse([x-16,y-7,x+16,y+7], fill=PUR_D, outline=PUR_X)
sheet("VFX_Q5BossImpact_Sheet.png", 512, 320, 2, 6, boss)

# ---- V-01/V-04 Dash: white shard stamps, gone fast ----
def dash(d, w, h, r, c, cols):
    for k in range(4):
        x = w*0.82 - k*w*0.19 - c*w*0.03
        s = (1.0-k*0.22) * (1.0-c*0.14)
        if s <= 0.15: continue
        shard(d, x, h*0.5, 12*s, 30*s)
        d.line([x-46*s,h*0.5,x-12*s,h*0.5], fill=GOLD_L, width=max(2,int(6*s)))
sheet("VFX_Q5DashTrail_Sheet.png", 384, 192, 1, 6, dash)

# ---- V-04 Ambient dust / leaves / ash (loop, decorative) ----
def ambient(d, w, h, r, c, cols):
    for k in range(14):
        x = 14 + (k*61 + c*(9+r*4)) % (w-28)
        y = 14 + (k*47 + c*(5 if r!=2 else 14)) % (h-28)
        if r == 0:
            d.ellipse([x-3,y-3,x+3,y+3], fill=GOLD_L if k%3 else DULL)
        elif r == 1:
            d.polygon([(x,y-9),(x+6,y),(x,y+9),(x-6,y)],
                      fill=LEAF if k%2 else LEAF_D, outline=PLUM)
        else:
            d.rectangle([x-4,y-2,x+4,y+2], fill=DULL, outline=DULL_D)
sheet("VFX_Q5Ambient_Sheet.png", 256, 256, 3, 6, ambient)

# ---- V-04 Staging: shadow/dissolve/unlock/levelup/boundary/aura --
def staging(d, w, h, r, c, cols):
    cx, cy = w*0.5, h*0.55
    if r == 0:  # shadow blob: dithered dark ellipse, static
        for yy in range(-34, 35, 4):
            for xx in range(-92, 93, 4):
                if (xx/92)**2 + (yy/34)**2 < 1 and ((xx//4)+(yy//4)) % 2 == 0:
                    d.rectangle([cx+xx,cy+yy,cx+xx+3,cy+yy+3], fill=PLUM)
    elif r == 1:  # dissolve: white/gold shards fall + shrink
        s = 1.0 - c*0.15
        for k in range(12):
            x = cx + ((k*53) % 160) - 80
            y = cy - 90 + ((k*31 + c*22) % 170)
            shard(d, x, y, max(2,7*s), max(3,13*s),
                  fill=CRYSTAL if k%2 else GOLD_L)
    elif r == 2:  # shrine unlock: vertical rays + shards rising
        s = [0.4,0.75,1.0,0.85,0.6,0.4][c]
        for k in range(7):
            x = cx + (k-3)*30*s
            d.line([x,cy+70*s,x,cy-110*s], fill=GOLD_L if k%2 else WHITE,
                   width=max(2,int(6*s)))
        for k in range(6):
            shard(d, cx+((k*47)%170)-85, max(26, cy-40-((k*29+c*16)%80)), 7*s+2, 14*s+2)
    elif r == 3:  # level-up: shard orbit rising, broken arcs
        s = [0.45,0.8,1.0,0.85,0.62,0.42][c]
        for k in range(8):
            a = math.radians(c*24 + k*45)
            x,y = cx+math.cos(a)*82*s, cy-30+math.sin(a)*38*s
            shard(d, x, y, 8*s+2, 16*s+2)
        arc_band(d, cx, cy+58, 74*s, 8, 15, 165, GOLD, squash=0.42)
    elif r == 4:  # safe boundary: dotted white/mint, never red
        for k in range(24):
            a = 2*math.pi*k/24
            x,y = cx+math.cos(a)*104, cy+math.sin(a)*46
            d.ellipse([x-5,y-5,x+5,y+5],
                      fill=MINT if k%2 else WHITE, outline=PLUM)
    else:  # status aura: broken gold arcs around actor, loop
        for k in range(4):
            a0 = c*18 + k*90
            arc_band(d, cx, cy-16, 66, 9, a0, a0+52, GOLD_L, squash=0.78)
sheet("VFX_Q5Staging_Sheet.png", 256, 256, 6, 6, staging)
print("Q5 candidate sheets done (not final, QC owed)")
