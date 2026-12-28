#!/usr/bin/env python3
"""Eclipsia Ch1 HD iso ground tiles (maker C).
Seamless method: base texture painted in toroidal (p,q) iso-UV space
(p = x/256 + y/128, q = y/128 - x/256; period 1 = one tile step),
so opposite diamond edges match exactly. Screen-space decals
(blades/flowers/pebbles) are redrawn at all neighbour offsets and
clipped to the diamond, so they wrap across seams too.
Diamond 256x128 (2:1), transparent outside. Light: above/front-left.
"""
import json, math, os, random
from PIL import Image, ImageDraw

OUT = os.path.dirname(os.path.abspath(__file__))
TILES = os.path.join(OUT, "tiles"); os.makedirs(TILES, exist_ok=True)
W, H, T = 256, 128, 128          # diamond px, texture px per tile period
NEIGH = [(dx, dy) for dx in (-256, 0, 256) for dy in (-128, 0, 128)] + \
        [(128, 64), (-128, 64), (128, -64), (-128, -64)]

def hx(c): return tuple(int(c[i:i+2], 16) for i in (0, 2, 4))
def mix(a, b, t): return tuple(round(a[i] + (b[i]-a[i])*t) for i in range(3))

# ---- toroidal value noise -------------------------------------------------
def noise_field(rng, cells_list):
    """Sum of wrap-around value-noise octaves -> T x T floats 0..1."""
    field = [[0.0]*T for _ in range(T)]; amp_tot = 0.0
    for cells, amp in cells_list:
        grid = [[rng.random() for _ in range(cells)] for _ in range(cells)]
        amp_tot += amp
        for y in range(T):
            gy = y / T * cells; y0 = int(gy) % cells; y1 = (y0+1) % cells
            fy = gy - int(gy); fy = fy*fy*(3-2*fy)
            for x in range(T):
                gx = x / T * cells; x0 = int(gx) % cells; x1 = (x0+1) % cells
                fx = gx - int(gx); fx = fx*fx*(3-2*fx)
                v = (grid[y0][x0]*(1-fx) + grid[y0][x1]*fx)*(1-fy) + \
                    (grid[y1][x0]*(1-fx) + grid[y1][x1]*fx)*fy
                field[y][x] += v * amp
    return [[v/amp_tot for v in row] for row in field]

def ramp_tex(rng, ramp, octaves=((4,1.0),(8,0.55),(16,0.3),(32,0.16)), bias=0.0):
    n = noise_field(rng, list(octaves)); img = Image.new("RGB", (T, T)); px = img.load()
    for y in range(T):
        for x in range(T):
            t = max(0.0, min(0.999, n[y][x] + bias))
            i = t * (len(ramp)-1); i0 = int(i)
            px[x, y] = mix(ramp[i0], ramp[min(i0+1, len(ramp)-1)], (i-i0)*0.55)  # posterised blend
    return img, n

def wrap_draw(img, fn):
    """Run fn(draw, ox, oy) at 9 toroidal offsets (texture space)."""
    d = ImageDraw.Draw(img)
    for oy in (-T, 0, T):
        for ox in (-T, 0, T):
            fn(d, ox, oy)

def tex_line(img, pts, fill, width=1):
    wrap_draw(img, lambda d, ox, oy: d.line([(x+ox, y+oy) for x, y in pts], fill=fill, width=width))
def tex_ellipse(img, box, fill):
    wrap_draw(img, lambda d, ox, oy: d.ellipse([box[0]+ox, box[1]+oy, box[2]+ox, box[3]+oy], fill=fill))
def tex_poly(img, pts, fill):
    wrap_draw(img, lambda d, ox, oy: d.polygon([(x+ox, y+oy) for x, y in pts], fill=fill))

def crack(rng, img, colour, x=None, y=None, steps=14, step=5, width=1, glow=None):
    x = rng.uniform(0, T) if x is None else x; y = rng.uniform(0, T) if y is None else y
    ang = rng.uniform(0, 6.283); pts = [(x, y)]
    for _ in range(steps):
        ang += rng.uniform(-0.7, 0.7)
        x += math.cos(ang)*step*rng.uniform(0.6, 1.3); y += math.sin(ang)*step*rng.uniform(0.6, 1.3)
        pts.append((x, y))
        if rng.random() < 0.18:  # branch
            bx, by, ba = x, y, ang + rng.choice([-1, 1])*rng.uniform(0.6, 1.2); bp = [(bx, by)]
            for _ in range(rng.randint(3, 6)):
                ba += rng.uniform(-0.5, 0.5); bx += math.cos(ba)*4; by += math.sin(ba)*4; bp.append((bx, by))
            if glow: tex_line(img, bp, glow, width+2)
            tex_line(img, bp, colour, width)
    if glow: tex_line(img, pts, glow, width+2)
    tex_line(img, pts, colour, width)
    return pts

# ---- diamond mapping ------------------------------------------------------
def diamond_mask():
    m = Image.new("L", (W, H), 0); mp = m.load()
    for y in range(H):
        for x in range(W):
            if abs(x-127.5)/128 + abs(y-63.5)/64 <= 1.0: mp[x, y] = 255
    return m
MASK = diamond_mask()

def to_diamond(tex):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); px = img.load(); tp = tex.load()
    for y in range(H):
        for x in range(W):
            if abs(x-127.5)/128 + abs(y-63.5)/64 > 1.0: continue
            p = x/256 + y/128; q = y/128 - x/256
            px[x, y] = tp[int(p*T) % T, int(q*T) % T] + (255,)
    return img

def decal(img, fn):
    """Screen-space decal redrawn at neighbour offsets, clipped to diamond."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    for ox, oy in NEIGH: fn(d, ox, oy)
    layer.putalpha(Image.composite(layer.getchannel("A"), Image.new("L", (W, H), 0), MASK))
    img.alpha_composite(layer)

def tuft(rng, img, cx, cy, cols, blades=9, hmax=13):
    def fn(d, ox, oy):
        for _ in range(blades):
            bx = cx + rng.uniform(-5, 5) + ox; lean = rng.uniform(-2.5, 2.5); h = rng.uniform(hmax*0.5, hmax)
            c = rng.choice(cols)
            d.line([(bx, cy+oy), (bx+lean*0.5, cy-h*0.6+oy), (bx+lean, cy-h+oy)], fill=c+(255,), width=2)
    decal(img, fn)

def flower(rng, img, cx, cy, petal):
    def fn(d, ox, oy):
        for dx, dy in ((-2,0),(2,0),(0,-1),(0,1)):
            d.ellipse([cx+dx-1+ox, cy+dy-1+oy, cx+dx+1+ox, cy+dy+1+oy], fill=petal+(255,))
        d.ellipse([cx-1+ox, cy-1+oy, cx+1+ox, cy+1+oy], fill=(240, 196, 64, 255))
    decal(img, fn)

def pebble(rng, img, cx, cy, r, base, hi, sh):
    def fn(d, ox, oy):
        d.ellipse([cx-r+ox, cy-r*0.55+oy, cx+r+ox, cy+r*0.55+oy], fill=base+(255,))
        d.ellipse([cx-r*0.7+ox, cy-r*0.55+oy, cx+r*0.3+ox, cy+oy], fill=hi+(255,))
        d.arc([cx-r+ox, cy-r*0.55+oy, cx+r+ox, cy+r*0.55+oy], 20, 160, fill=sh+(255,), width=2)
    decal(img, fn)

# ---- materials ------------------------------------------------------------
GRASS = [hx(c) for c in ("1e4d1c","2c6624","3d852c","55a034","74b83c","9ccf4a")]
STONE = [hx(c) for c in ("7a5a38","96703f","b0874c","c49c5c","d3af6e","e2c384")]
MARBLE= [hx(c) for c in ("b9bcc4","cfd2d9","e3e5ea","f0f1f4","f8f8f6")]
DIRT  = [hx(c) for c in ("4a2f1c","5f3d24","75502f","8a6238","9c7443")]
CORR  = [hx(c) for c in ("12081f","1d0f30","2a1745","3a2058","4a2a6e")]
GOLD, GOLD_D = hx("c9a227"), hx("8a6d14")

def grass(seed, flowers):
    rng = random.Random(seed)
    tex, _ = ramp_tex(rng, GRASS, bias=0.02)
    for _ in range(16):  # dark clump patches
        x, y, r = rng.uniform(0,T), rng.uniform(0,T), rng.uniform(4,10)
        tex_ellipse(tex, [x-r,y-r*0.7,x+r,y+r*0.7], rng.choice(GRASS[1:3]))
    for _ in range(10):  # sunlit patches
        x, y, r = rng.uniform(0,T), rng.uniform(0,T), rng.uniform(3,7)
        tex_ellipse(tex, [x-r,y-r*0.7,x+r,y+r*0.7], GRASS[4])
    img = to_diamond(tex)
    for _ in range(46):
        tuft(rng, img, rng.uniform(10,246), rng.uniform(8,120),
             [GRASS[1],GRASS[2],GRASS[3],GRASS[4]], blades=rng.randint(6,11))
    for _ in range(flowers):
        flower(rng, img, rng.uniform(16,240), rng.uniform(12,116),
               rng.choice([hx("f6f2df"), hx("f2e3a1")]))
    for _ in range(5):
        pebble(rng, img, rng.uniform(16,240), rng.uniform(12,116), rng.uniform(3,5),
               hx("8d8578"), hx("b5ac9c"), hx("5c554b"))
    return img

def slab_base(rng, ramp, div, joint, bevel_hi, bevel_sh, tint=0.10):
    tex, n = ramp_tex(rng, ramp, octaves=((6,1.0),(14,0.5),(30,0.28)))
    s = T/div; px = tex.load()
    slab_tint = [[rng.uniform(-tint, tint) for _ in range(div)] for _ in range(div)]
    for y in range(T):
        for x in range(T):
            t = slab_tint[int(y//s)%div][int(x//s)%div]
            px[x, y] = tuple(max(0, min(255, round(v*(1+t)))) for v in px[x, y])
    d = ImageDraw.Draw(tex)
    for i in range(div+1):
        p = round(i*s) % T
        d.line([(p,0),(p,T-1)], fill=joint, width=2); d.line([(0,p),(T-1,p)], fill=joint, width=2)
        d.line([((p+2)%T,0),((p+2)%T,T-1)], fill=bevel_hi, width=1)
        d.line([(0,(p+2)%T),(T-1,(p+2)%T)], fill=bevel_hi, width=1)
        d.line([((p-1)%T,0),((p-1)%T,T-1)], fill=bevel_sh, width=1)
        d.line([(0,(p-1)%T),(T-1,(p-1)%T)], fill=bevel_sh, width=1)
    return tex

def road(seed, cracks):
    rng = random.Random(seed)
    tex = slab_base(rng, STONE, 4, hx("6b4c28"), hx("ecd096"), hx("6b4c28"))
    for _ in range(cracks):
        crack(rng, tex, hx("54401f"), steps=rng.randint(8,13), step=5, width=1)
        crack(rng, tex, hx("5d4226"), steps=8, step=4, width=1)
    for _ in range(20):  # moss in joints / worn spots
        x, y = rng.uniform(0,T), rng.uniform(0,T)
        if rng.random()<0.6: x = round(x/32)*32 + rng.uniform(-3,3)
        r = rng.uniform(2,5); tex_ellipse(tex, [x-r,y-r*0.6,x+r,y+r*0.6], rng.choice([hx("55702f"),hx("47652a")]))
    for _ in range(16):  # chips catching light
        x, y, r = rng.uniform(0,T), rng.uniform(0,T), rng.uniform(1.5,3.5)
        tex_ellipse(tex, [x-r,y-r*0.6,x+r,y+r*0.6], hx("e8cd92"))
    img = to_diamond(tex)
    for _ in range(9):
        tuft(rng, img, rng.uniform(12,244), rng.uniform(10,118), [hx('55702f'),hx('63923a')], blades=5, hmax=8)
    for _ in range(6):
        pebble(rng, img, rng.uniform(14,242), rng.uniform(10,118), rng.uniform(2.5,4.5),
               hx("a08b6d"), hx("c9b48d"), hx("6e5a40"))
    return img

def marble(seed, motif=True):
    rng = random.Random(seed)
    tex = slab_base(rng, MARBLE, 2, hx("9aa0ab"), hx("ffffff"), hx("c3c7cf"), tint=0.035)
    for _ in range(4):  # sparse broken veins
        crack(rng, tex, rng.choice([hx("c9cdd6"),hx("d4d8df")]), steps=rng.randint(8,14), step=6, width=1)
    img = to_diamond(tex)
    if motif:  # gold inlay iso-diamond, screen space, wraps at corners
        def motif_fn(d, ox, oy):
            for cx, cy in ((128,64),(0,64),(256,64),(128,0),(128,128)):
                pts=[(cx+ox,cy-14+oy),(cx+28+ox,cy+oy),(cx+ox,cy+14+oy),(cx-28+ox,cy+oy),(cx+ox,cy-14+oy)]
                d.line(pts, fill=GOLD_D+(255,), width=3)
                d.line(pts, fill=GOLD+(255,), width=1)
            d.ellipse([125+ox,61+oy,131+ox,67+oy], fill=GOLD+(255,))
        decal(img, motif_fn)
    return img

def dirt(seed):
    rng = random.Random(seed)
    tex, _ = ramp_tex(rng, DIRT, bias=0.0)
    for _ in range(30):
        x, y, r = rng.uniform(0,T), rng.uniform(0,T), rng.uniform(3,9)
        tex_ellipse(tex, [x-r,y-r*0.6,x+r,y+r*0.6], rng.choice(DIRT[:3]+DIRT[3:]))
    for _ in range(4):
        crack(rng, tex, hx("38220f"), steps=9, step=5, width=1)
    img = to_diamond(tex)
    for _ in range(20):
        pebble(rng, img, rng.uniform(12,244), rng.uniform(10,118), rng.uniform(2.5,6),
               hx("7d7264"), hx("a89a86"), hx("4f463c"))
    for _ in range(14):  # dry tufts
        tuft(rng, img, rng.uniform(12,244), rng.uniform(10,118),
             [hx("9a843f"),hx("ab9450"),hx("77652f")], blades=8, hmax=8)
    for _ in range(6):
        tuft(rng, img, rng.uniform(12,244), rng.uniform(10,118), [hx('5c7030'),hx('6d8438')], blades=5, hmax=8)
    return img

def corruption(seed, pool_r):
    rng = random.Random(seed)
    tex, _ = ramp_tex(rng, CORR, bias=-0.05)
    # glowing pool blob (toroidal -> flows across seams)
    cx, cy = rng.uniform(44,84), rng.uniform(44,84)
    for r, col in ((pool_r, hx("4a0d7a")),(pool_r*0.82, hx("6512a3")),(pool_r*0.6, hx("7f1cc4")),(pool_r*0.38, hx("9b30e8"))):
        pts = []
        for i in range(28):
            a = i/28*6.283; rr = r*(1+0.22*math.sin(a*3+seed)+rng.uniform(-0.08,0.08))
            pts.append((cx+math.cos(a)*rr, cy+math.sin(a)*rr*0.85))
        tex_poly(tex, pts, col)
    for _ in range(26):  # bubbles
        a, rr = rng.uniform(0,6.283), rng.uniform(0,pool_r*0.75)
        x, y, r = cx+math.cos(a)*rr, cy+math.sin(a)*rr*0.85, rng.uniform(1.5,4)
        tex_ellipse(tex, [x-r,y-r,x+r,y+r], rng.choice([hx("a64df0"),hx("c07aff"),hx("7d1fd1")]))
        tex_ellipse(tex, [x-r*0.4,y-r*0.6,x,y-r*0.1], hx("e3c2ff"))
    for _ in range(4):  # glowing veins out of pool
        crack(rng, tex, hx("9b30e8"), x=cx, y=cy, steps=rng.randint(6,10), step=6, width=1, glow=hx("380d5c"))
    for _ in range(3):
        crack(rng, tex, hx("0d0618"), steps=10, step=5, width=1)
    img = to_diamond(tex)
    def shard(cx_, cy_, h, wdt):
        def spike(d, ox, oy, bx, hh, ww, lean):
            d.polygon([(bx-ww+ox,cy_+oy),(bx+lean+ox,cy_-hh+oy),(bx+ww+ox,cy_+oy)], fill=hx("4a1178")+(255,))
            d.polygon([(bx+lean+ox,cy_-hh+oy),(bx+ww+ox,cy_+oy),(bx+ww*0.1+ox,cy_+oy)], fill=hx("8a24d6")+(255,))
            d.line([(bx+lean+ox,cy_-hh+oy),(bx-ww*0.2+ox,cy_-hh*0.35+oy)], fill=hx("b87ae8")+(255,), width=1)
        def fn(d, ox, oy):
            spike(d, ox, oy, cx_-wdt, h*0.55, wdt*0.6, -3)
            spike(d, ox, oy, cx_, h, wdt*0.75, 2)
            spike(d, ox, oy, cx_+wdt, h*0.7, wdt*0.55, 4)
            d.ellipse([cx_-wdt*1.6+ox,cy_-3+oy,cx_+wdt*1.6+ox,cy_+4+oy], fill=hx("1d0f30")+(255,))
        decal(img, fn)
    for _ in range(2):
        shard(rng.uniform(24,232), rng.uniform(20,112), rng.uniform(14,22), rng.uniform(5,8))
    return img

# ---- terrace cliff / stairs ----------------------------------------------
CLIFF_H = 112  # face drop px below diamond bottom edges
def cliff_faces(rng, stairs=False):
    img = Image.new("RGBA", (W, H+CLIFF_H), (0,0,0,0))
    face_layer = Image.new("RGBA", (W, H+CLIFF_H), (0,0,0,0))
    d = ImageDraw.Draw(face_layer)
    # SE face (right, lighter) & SW face (left, darker): strata block courses
    faces = [([(128,128),(256,64),(256,64+CLIFF_H),(128,128+CLIFF_H)], 1.0),
             ([(0,64),(128,128),(128,128+CLIFF_H),(0,64+CLIFF_H)], 0.72)]
    rock = [hx(c) for c in ("6e4f2e","86623a","9c7647","b28a52","c49c5e")]
    for poly, light in faces:
        d.polygon(poly, fill=tuple(round(v*light) for v in rock[2])+(255,))
        # block courses: horizontal bands clipped by re-drawing rows as quads
        rows, rh = 5, CLIFF_H/5
        for r in range(rows):
            y0 = r*rh; off = (r % 2) * 32
            for bx in range(-1, 5):
                # param along top edge
                t0 = (bx*64+off)/256; t1 = ((bx+1)*64+off)/256
                def pt(t, dy):
                    x = poly[0][0] + (poly[1][0]-poly[0][0])*t
                    y = poly[0][1] + (poly[1][1]-poly[0][1])*t + dy
                    return (x, y)
                quad = [pt(t0,y0), pt(t1,y0), pt(t1,y0+rh), pt(t0,y0+rh)]
                col = tuple(round(v*light*rng.uniform(0.88,1.1)) for v in rng.choice(rock))
                d.polygon(quad, fill=col+(255,))
                d.line([quad[3], quad[2]], fill=tuple(round(v*light*0.55) for v in rock[0])+(255,), width=3)
                d.line([quad[0], quad[1]], fill=tuple(min(255,round(v*light*1.18)) for v in rock[4])+(255,), width=2)
                d.line([quad[1], quad[2]], fill=tuple(round(v*light*0.6) for v in rock[0])+(255,), width=3)
        # speckle + cracks + hanging moss
        for _ in range(260):
            t, dy = rng.random(), rng.uniform(4, CLIFF_H-4)
            x = poly[0][0]+(poly[1][0]-poly[0][0])*t; y = poly[0][1]+(poly[1][1]-poly[0][1])*t+dy
            c = tuple(round(v*light) for v in rng.choice(rock))
            d.ellipse([x-2,y-1,x+2,y+1], fill=c+(255,))
        for _ in range(7):
            t = rng.random(); x = poly[0][0]+(poly[1][0]-poly[0][0])*t
            y = poly[0][1]+(poly[1][1]-poly[0][1])*t + rng.uniform(0,30)
            pts=[(x,y)]
            for _ in range(6): x+=rng.uniform(-4,4); y+=rng.uniform(6,13); pts.append((x,y))
            d.line(pts, fill=tuple(round(v*light*0.5) for v in rock[0])+(255,), width=2)
        for _ in range(10):  # moss/vine strands from lip
            t = rng.random(); x = poly[0][0]+(poly[1][0]-poly[0][0])*t
            y = poly[0][1]+(poly[1][1]-poly[0][1])*t
            ln = rng.uniform(8,20)
            for s in range(int(ln//5)):
                d.ellipse([x-3+math.sin(s)*2, y+s*5, x+3+math.sin(s)*2, y+s*5+6],
                          fill=rng.choice([GRASS[1],GRASS[2],GRASS[3]])+(255,))
    mask = Image.new("L", (W, H+CLIFF_H), 0); md = ImageDraw.Draw(mask)
    for poly, _ in faces: md.polygon(poly, fill=255)
    face_layer.putalpha(Image.composite(face_layer.getchannel("A"), Image.new("L",(W,H+CLIFF_H),0), mask))
    img.alpha_composite(face_layer)
    return img

def terrace(seed, stairs=False):
    rng = random.Random(seed)
    img = cliff_faces(rng, stairs)
    top = grass(seed+7, flowers=4)
    img.alpha_composite(top, (0,0))
    d = ImageDraw.Draw(img)
    # grass lip overhang on front edges
    for i in range(90):
        t = rng.random()
        for (x0,y0,x1,y1) in ((0,64,128,128),(128,128,256,64)):
            x, y = x0+(x1-x0)*t, y0+(y1-y0)*t
            ln = rng.uniform(2,5)
            d.line([(x,y-2),(x+rng.uniform(-2,2),y+ln)], fill=rng.choice([GRASS[1],GRASS[2],GRASS[3]])+(255,), width=3)
    if stairs:
        # marble landing on terrace corner + front-facing flight south
        steps, top_y, cx = 8, 92, 128
        d.polygon([(cx-44,top_y-18),(cx,top_y-40),(cx+44,top_y-18),(cx,top_y+4)], fill=hx("e8e9e4")+(255,))
        d.polygon([(cx-44,top_y-18),(cx,top_y-40),(cx+44,top_y-18),(cx,top_y+4)], outline=GOLD_D+(255,), width=2)
        d.line([(cx,top_y-34),(cx,top_y-2)], fill=GOLD+(255,), width=2)
        d.line([(cx-30,top_y-22),(cx-8,top_y-14)], fill=hx("c6cad2")+(255,), width=1)
        d.line([(cx+12,top_y-26),(cx+30,top_y-18)], fill=hx("c6cad2")+(255,), width=1)
        # shadow cast on cliff behind/below flight
        d.polygon([(cx-66,top_y),(cx+66,top_y),(cx+70,top_y+steps*14+2),(cx-70,top_y+steps*14+2)], fill=(24,14,8,110))
        for i in range(steps):
            y = top_y + i*14; wdt = 104 + i*3
            d.rectangle([cx-wdt//2, y, cx+wdt//2, y+6], fill=hx("f6f4ec")+(255,))
            d.rectangle([cx-wdt//2, y+6, cx+wdt//2, y+14], fill=hx("a9aeb9")+(255,))
            d.line([(cx-wdt//2,y),(cx+wdt//2,y)], fill=(255,255,255,255), width=2)
            d.line([(cx-wdt//2,y+13),(cx+wdt//2,y+13)], fill=hx("7e8592")+(255,), width=2)
            d.line([(cx,y),(cx,y+6)], fill=GOLD+(255,), width=2)
            d.rectangle([cx-wdt//2, y, cx-wdt//2+5, y+14], fill=hx("d8dbe1")+(255,))
            d.rectangle([cx+wdt//2-5, y, cx+wdt//2, y+14], fill=hx("9399a5")+(255,))
            for _ in range(5):
                vx = cx+rng.uniform(-wdt/2+10, wdt/2-20)
                d.line([(vx,y+9),(vx+rng.uniform(5,12),y+10)], fill=hx("c9cdd6")+(255,), width=1)
        # gold stringers along flight sides
        d.line([(cx-54,top_y-2),(cx-66,top_y+steps*14)], fill=GOLD_D+(255,), width=4)
        d.line([(cx+54,top_y-2),(cx+66,top_y+steps*14)], fill=GOLD_D+(255,), width=4)
        d.line([(cx-54,top_y-2),(cx-66,top_y+steps*14)], fill=GOLD+(255,), width=1)
        d.line([(cx+54,top_y-2),(cx+66,top_y+steps*14)], fill=GOLD+(255,), width=1)
    return img

# ---- build set -------------------------------------------------------------
SPECS = [
    ("tile_grass_a",        lambda: grass(101, 3),        "grass",      "common"),
    ("tile_grass_b",        lambda: grass(202, 2),        "grass",      "variant"),
    ("tile_stone_road_a",   lambda: road(303, 2),         "stone_road", "common"),
    ("tile_stone_road_b",   lambda: road(404, 3),         "stone_road", "variant"),
    ("tile_marble_plaza_a", lambda: marble(505, True),    "marble",     "common"),
    ("tile_marble_plaza_b", lambda: marble(606, False),   "marble",     "variant"),
    ("tile_dirt_a",         lambda: dirt(707),            "dirt",       "common"),
    ("tile_dirt_b",         lambda: dirt(808),            "dirt",       "variant"),
    ("tile_corruption_a",   lambda: corruption(909, 34),  "corruption", "common"),
    ("tile_corruption_b",   lambda: corruption(111, 24),  "corruption", "variant"),
    ("tile_terrace_cliff",  lambda: terrace(1212, False), "terrace",    "cliff_corner_south"),
    ("tile_terrace_stairs", lambda: terrace(1313, True),  "terrace",    "stairs_south"),
]
tiles = {}
for name, fn, mat, role in SPECS:
    im = fn(); im.save(os.path.join(TILES, name + ".png")); tiles[name] = im
    print(name, im.size)

# ---- previews --------------------------------------------------------------
def iso_grid(tile, cols=3, rows=3, bg=(24,24,30,255), scale=1):
    cw, ch = 128*scale, 64*scale
    Wd = (cols+rows)*cw + 32; Ht = (cols+rows)*ch + tile.height*scale + 32
    canvas = Image.new("RGBA", (Wd, Ht), bg)
    t = tile.resize((tile.width*scale, tile.height*scale), Image.NEAREST) if scale != 1 else tile
    for r in range(rows):
        for c in range(cols):
            x = 16 + (c-r+rows-1)*cw; y = 16 + (c+r)*ch
            canvas.alpha_composite(t, (x, y))
    return canvas

ground = [n for n,_,_,_ in SPECS[:10]]
# 3x3 repeat sheet (each ground material, common variant) dark
mats = ["tile_grass_a","tile_stone_road_a","tile_marble_plaza_a","tile_dirt_a","tile_corruption_a"]
panels = [iso_grid(tiles[m], bg=(24,24,30,255)) for m in mats]
sheet = Image.new("RGBA", (panels[0].width*len(panels), panels[0].height), (24,24,30,255))
for i,p in enumerate(panels): sheet.alpha_composite(p, (i*p.width, 0))
sheet.save(os.path.join(OUT, "preview_repeat_3x3_dark.png"))

# all tiles contact sheet dark + light
def contact(bg, fname):
    cell_w, cell_h, cols = 272, 272, 4
    rows = math.ceil(len(SPECS)/cols)
    c = Image.new("RGBA", (cell_w*cols, cell_h*rows), bg)
    for i,(name,_,_,_) in enumerate(SPECS):
        im = tiles[name]; x = (i%cols)*cell_w + (cell_w-im.width)//2
        y = (i//cols)*cell_h + (cell_h-im.height)//2
        c.alpha_composite(im, (x,y))
    c.save(os.path.join(OUT, fname))
contact((24,24,30,255), "preview_all_dark.png")
contact((246,244,238,255), "preview_all_light.png")

# mixed mini-map: grass field, road path, marble plaza, dirt, corruption, terrace
def mixed(bg, fname):
    layout = [
        ["tile_grass_a","tile_grass_b","tile_stone_road_a","tile_grass_a","tile_corruption_b"],
        ["tile_grass_b","tile_stone_road_b","tile_stone_road_a","tile_dirt_a","tile_corruption_a"],
        ["tile_dirt_a","tile_stone_road_a","tile_marble_plaza_a","tile_marble_plaza_b","tile_dirt_b"],
        ["tile_grass_a","tile_dirt_b","tile_marble_plaza_b","tile_marble_plaza_a","tile_grass_b"],
    ]
    rows, cols = len(layout), len(layout[0]); cw, ch = 128, 64
    canvas = Image.new("RGBA", ((cols+rows)*cw+32, (cols+rows)*ch+180), bg)
    # terrace backdrop top-right area first (behind ground)
    canvas.alpha_composite(tiles["tile_terrace_cliff"], (canvas.width-560, 8))
    canvas.alpha_composite(tiles["tile_terrace_stairs"], (canvas.width-290, 8))
    for r in range(rows):
        for cc in range(cols):
            x = 16 + (cc-r+rows-1)*cw; y = 150 + (cc+r)*ch
            canvas.alpha_composite(tiles[layout[r][cc]], (x,y))
    canvas.save(os.path.join(OUT, fname))
mixed((24,24,30,255), "preview_mixed_dark.png")
mixed((246,244,238,255), "preview_mixed_light.png")

meta = {
  "set": "Eclipsia Ch1 HD iso ground tiles — maker C",
  "style_refs": ["ch1-final-10-v2 tree/shrine", "concepts/ concept sheet (this folder)"],
  "diamond_px": [256,128], "ratio": "2:1 dimetric", "pivot": "diamond centre (128,64) ground; terrace pivot (128,64) top-diamond centre",
  "ppu_note": "authored HD 256 wide; import integer scale only, nearest; at PPU48 treat as 5.33u tile or downscale x0.5 nearest to 128x64",
  "seamless": "toroidal iso-UV base + neighbour-wrapped decals; verified in preview_repeat_3x3_dark.png",
  "light": "above/front-left", "canon": "warm cracked stone, white marble+gold, green grass, purple corruption only (no blue)",
  "tiles": [{"file": f"tiles/{n}.png", "material": m, "role": r,
             "size": list(tiles[n].size),
             "walkable": m != "corruption", "height_band": "raised" if m=="terrace" else "ground"}
            for n,_,m,r in SPECS],
  "variant_weights_suggestion": {"common": 0.7, "variant": 0.3, "selection": "deterministic cell hash"},
  "notes": ["Terrace tiles are south-corner pieces; mirror horizontally for symmetric placement, rotate by re-authoring for other corners.",
            "Corruption pool/shards are ground layer; damage/telegraph stays separate.",
            "No characters, no placeholder, no Unity edits."]
}
with open(os.path.join(OUT, "metadata.json"), "w") as f: json.dump(meta, f, indent=2)
print("done")
