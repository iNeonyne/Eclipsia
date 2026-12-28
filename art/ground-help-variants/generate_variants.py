#!/usr/bin/env python3
"""Eclipsia ground b/c variant pack generator (candidate only).

512x256 isometric diamonds at 256 PPU. Pattern space is (p,q), the
diamond un-rotated to a unit square; all noise is toroidal in p/q so
tile edges match neighbours, and a family-common edge band lets b/c
variants mix adjacently without a visible seam step.
Pure 2D, palette law: no purple (corruption), no bright red, no navy
in ground; white only as foam/snow/marble highlights.
"""
import hashlib, json, math, os, random
from PIL import Image, ImageDraw

W, H = 512, 256
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tiles")

# material -> (ramp dark->light, speckle colours, speckle density, noise scale)
MATERIALS = {
 # grass
 "grass_lush_b":  (["#2e4a26","#3a5c2e","#47703a","#568548","#6a9a58","#82b06a"], ["#8fbf74","#2a4222"], 2600, 9),
 "grass_lush_c":  (["#2c4824","#385a2c","#45703a","#54844a","#67965a","#7cab68"], ["#a8c46a","#28401f"], 2000, 7),
 "grass_dry_b":   (["#4a5228","#5c6432","#6e783e","#828c4c","#98a25c","#aeb46e"], ["#c2bc7e","#3e4620"], 2200, 8),
 "grass_dry_c":   (["#524e2a","#646034","#767242","#8a8452","#9e9864","#b2ac76"], ["#c8c08a","#44401f"], 1700, 6),
 "grass_worn_b":  (["#3d4c2a","#4e5e34","#5f7040","#72824e","#86955e","#9aa870"], ["#6b5a3a","#33401f"], 2400, 8),
 "grass_flower_b":(["#2e4a26","#3a5c2e","#47703a","#568548","#6a9a58","#82b06a"], ["#e8e2c8","#d8c86a"], 1500, 9),
 "grass_flower_c":(["#304c28","#3c5e30","#4a723c","#58884c","#6c9c5c","#84b26e"], ["#e6d8e0","#e8e2c8"], 1200, 7),
 "grass_shade_b": (["#22381e","#2b4726","#35562f","#406639","#4d7845","#5c8a52"], ["#6a9a58","#1c2f19"], 1800, 8),
 # dirt / mud / gravel / silt
 "dirt_packed_b": (["#4a3826","#5a4630","#6a543a","#7a6446","#8a7452","#9a8460"], ["#a8946e","#3c2d1e"], 2000, 8),
 "dirt_packed_c": (["#463422","#56422c","#665036","#766040","#86704c","#968058"], ["#8a7a5a","#382a1a"], 1600, 6),
 "dirt_loose_b":  (["#503c28","#624c34","#745c40","#866c4c","#987c58","#aa8c64"], ["#bca276","#42301e"], 2800, 7),
 "mud_b":         (["#33281c","#403324","#4e402c","#5c4d36","#6a5a40","#78684a"], ["#2a2016","#8a7a5c"], 900, 10),
 "mud_c":         (["#362a1e","#443626","#52422e","#605038","#6e5e44","#7c6c50"], ["#241a10","#948264"], 700, 8),
 "gravel_b":      (["#4c4a44","#5c5a52","#6c6a60","#7c7a6e","#8c8a7c","#9c9a8a"], ["#b0ac9c","#3a3833"], 3400, 5),
 "gravel_c":      (["#504c42","#605c50","#706c5e","#807c6c","#908c7a","#a09c88"], ["#b8b4a2","#3e3a30"], 3000, 4),
 "silt_b":        (["#5c5240","#6c6250","#7c7260","#8c8270","#9c9280","#aca290"], ["#bcb2a0","#4c4434"], 1400, 9),
 # cobble / paving (voronoi stones)
 "cobble_b":      (["#3f3d38","#55534c","#68665e","#7b796f","#8e8c80","#a19f92"], ["#b3b1a4","#2e2c28"], 500, 0),
 "cobble_c":      (["#423f36","#58554a","#6b685a","#7e7b6a","#918e7c","#a4a18e"], ["#b6b3a0","#302e26"], 500, 0),
 "cobble_worn_b": (["#45423a","#5b584e","#6e6b5e","#81806e","#94927f","#a7a590"], ["#5c6e42","#33302a"], 900, 0),
 "cobble_cracked_b":(["#3c3a34","#52504a","#65635a","#78766c","#8b897d","#9e9c8f"], ["#24221e","#b0aea2"], 700, 0),
 "stone_paving_b":(["#4a4842","#5e5c54","#727068","#86847a","#9a988c","#aeac9e"], ["#c0beae","#38362f"], 600, 0),
 "stone_paving_c":(["#4d4a40","#615e52","#757264","#898676","#9d9a88","#b1ae9a"], ["#c4c1ac","#3b382e"], 600, 0),
 "stone_broken_b":(["#44423c","#585650","#6c6a62","#807e74","#949286","#a8a698"], ["#2c2a24","#bab8aa"], 1100, 0),
 "marble_worn_b": (["#6a6a66","#82827c","#9a9a92","#b2b2a8","#c6c6bc","#d8d8ce"], ["#8a8a82","#e6e6da"], 500, 0),
 # moss / rock / sand / snow
 "moss_b":        (["#26402a","#305234","#3c643f","#48764a","#548855","#649a62"], ["#7cb06e","#1e3322"], 2400, 7),
 "moss_c":        (["#2a4430","#34563c","#406848","#4c7a54","#589060","#68a26c"], ["#84b878","#223826"], 2000, 6),
 "rock_b":        (["#3a3a3c","#4c4c4e","#5e5e60","#707072","#828284","#949496"], ["#a8a8aa","#2a2a2c"], 1600, 6),
 "rock_c":        (["#3e3c38","#504e48","#625f58","#747168","#86837a","#98958a"], ["#aeab9e","#2e2c28"], 1400, 5),
 "sand_b":        (["#8a764e","#9c885c","#ae9a6a","#c0ac78","#d0bc88","#e0cc98"], ["#eedcae","#76643e"], 1800, 8),
 "sand_c":        (["#8e7a52","#a08c62","#b29e72","#c4b082","#d4c092","#e4d0a2"], ["#f0e2b6","#7a6844"], 1500, 7),
 "snow_b":        (["#aebac2","#c2ccd2","#d4dde2","#e4eaee","#f0f4f6","#fafcfc"], ["#ffffff","#9aa8b2"], 600, 10),
 "snow_c":        (["#b2bcc4","#c6d0d6","#d8e1e6","#e8eef2","#f2f6f8","#fcfdfd"], ["#ffffff","#a2b0ba"], 500, 9),
 # water edge / foam / bank / marsh / ford
 "water_shallow_b":(["#2c4c4a","#38605c","#46746e","#548880","#649c92","#76b0a4"], ["#a8d0c2","#223e3c"], 800, 9),
 "water_shallow_c":(["#2e504c","#3a6460","#487872","#568c84","#66a096","#78b4a8"], ["#b2d8ca","#244240"], 700, 8),
 "water_deep_b":  (["#1e3638","#28484a","#345a5c","#406c6e","#4c7e80","#5a9092"], ["#84b4b2","#16282a"], 500, 10),
 "foam_edge_b":   (["#38605c","#46746e","#548880","#649c92","#8abcae","#e8f2ec"], ["#ffffff","#2c4c4a"], 900, 8),
 "foam_edge_c":   (["#3a6460","#487872","#568c84","#66a096","#8ec0b2","#ecf4ee"], ["#ffffff","#2e504c"], 800, 7),
 "bank_wet_b":    (["#3c3a2a","#4c4a36","#5c5a42","#6c6a4e","#7c7a5a","#8c8a68"], ["#4a6a52","#2e2c1e"], 1500, 8),
 "marsh_b":       (["#2c442e","#38543a","#446446","#507452","#5c845e","#6a946a"], ["#3a5c56","#223626"], 2200, 7),
 "ford_gravel_b": (["#4e4c40","#605e4e","#72705c","#84826a","#969478","#a8a686"], ["#6a8a82","#3c3a2e"], 2600, 5),
}
FAMILY = {}
for name in MATERIALS:
    FAMILY[name] = ("grass" if name.startswith("grass") else
                    "dirt" if name.split("_")[0] in ("dirt","mud","gravel","silt") else
                    "paving" if name.split("_")[0] in ("cobble","stone","marble") else
                    "water" if name.split("_")[0] in ("water","foam","bank","marsh","ford") else
                    "natural")

def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
def seed_of(s): return int(hashlib.sha256(s.encode()).hexdigest()[:8],16)

def toroidal_noise(rng, cells):
    g = [[rng.random() for _ in range(cells)] for _ in range(cells)]
    def f(p,q):
        x,y = (p+0.5)*cells, (q+0.5)*cells
        x0,y0 = int(math.floor(x)), int(math.floor(y))
        fx,fy = x-x0, y-y0
        sx,sy = fx*fx*(3-2*fx), fy*fy*(3-2*fy)
        a=g[y0%cells][x0%cells]; b=g[y0%cells][(x0+1)%cells]
        c=g[(y0+1)%cells][x0%cells]; d=g[(y0+1)%cells][(x0+1)%cells]
        return a+(b-a)*sx+(c-a)*sy+(a-b-c+d)*sx*sy
    return f

def octaves_of(name, scale):
    rng = random.Random(seed_of(name))
    return [toroidal_noise(rng, max(2,scale//2)),
            toroidal_noise(rng, scale),
            toroidal_noise(rng, scale*2)]

def cobble_field(name, big):
    rng = random.Random(seed_of(name))
    n = 5 if big else 7
    pts=[]
    for j in range(n):
        for i in range(n):
            pts.append((-0.5+(i+0.5+rng.uniform(-0.28,0.28))/n,
                        -0.5+(j+0.5+rng.uniform(-0.28,0.28))/n, rng.random()))
    def f(p,q):
        best=second=9; shade=0
        for px,py,s in pts:
            dx=abs(p-px); dx=min(dx,1-dx); dy=abs(q-py); dy=min(dy,1-dy)
            d=dx*dx+dy*dy
            if d<best: second,best,shade=best,d,s
            elif d<second: second=d
        edge = math.sqrt(second)-math.sqrt(best)   # ~0 at mortar line
        return shade, edge
    return f

def render(name):
    ramp, speck, density, scale = MATERIALS[name]
    ramp=[hx(c) for c in ramp]; speck=[hx(c) for c in speck]
    fam = FAMILY[name]
    is_cobble = scale == 0
    cob = cobble_field(name, big=name.startswith(("stone","marble"))) if is_cobble else None
    cob_edge = cobble_field("edge_paving", big=False) if is_cobble else None
    # Shared family low-frequency + own detail: variants differ inside,
    # agree at edges, no visible ring where they meet.
    shared = None if is_cobble else octaves_of("fam_"+fam, 8)
    own = None if is_cobble else octaves_of(name, scale)
    rng = random.Random(seed_of(name+"speck"))
    speckles={}
    for _ in range(density):
        speckles[(rng.randrange(W), rng.randrange(H))] = speck[rng.randrange(len(speck))]
    img = Image.new("RGBA",(W,H),(0,0,0,0)); px=img.load()
    for y in range(H):
        for x in range(W):
            dx,dy = x-(W-1)/2, y-(H-1)/2
            if abs(dx)/(W/2)+abs(dy)/(H/2) > 1.0: continue
            p=(dx/(W/2)+dy/(H/2))/2; q=(dx/(W/2)-dy/(H/2))/2
            edge_d = 0.5-max(abs(p),abs(q))      # 0 at tile edge
            blend = min(1.0, edge_d/0.04)        # 0 at edge -> family-common
            if is_cobble:
                s,e = cob(p,q); se,ee = cob_edge(p,q)
                v = s*blend+se*(1-blend); e = e*blend+ee*(1-blend)
                idx = 0 if e<0.012 else 1+min(4,int(v*5))
                if e>=0.012 and e<0.03: idx=max(1,idx-1)   # stone bevel shade
                col = ramp[idx]
            else:
                v = (0.55*shared[0](p,q)
                     + blend*(0.30*own[1](p,q)+0.15*own[2](p,q))
                     + (1-blend)*(0.30*shared[1](p,q)+0.15*shared[2](p,q)))
                if name.startswith("foam_edge"):
                    band = math.exp(-((p+0.30)**2)/0.0012)  # broken foam line inside one edge
                    if own[2](p,q) > 0.52:
                        v = min(1.0, v + band*0.6*blend)
                if name.startswith("water"):
                    v = min(1.0, v + 0.08*math.sin((p+q)*40))  # flow streaks, periodic
                idx = min(5, max(0,int(v*6)))
                col = ramp[idx]
            if (x,y) in speckles and blend>0.25:
                col = speckles[(x,y)]
            px[x,y] = col+(255,)
    return img

def main():
    os.makedirs(OUT, exist_ok=True)
    entries=[]
    for name in MATERIALS:
        img = render(name)
        fn = f"ground_{name}_512x256.png"
        img.save(os.path.join(OUT,fn))
        entries.append({"file":f"tiles/{fn}","material":name,"family":FAMILY[name],
            "variant":name.rsplit("_",1)[-1],"size_px":[W,H],"ppu":256,
            "world_units":[2,1],"pivot":[0.5,0.5],"status":"candidate",
            "directional": name.startswith("foam_edge")})
        print(fn)
    with open(os.path.join(os.path.dirname(OUT),"manifest_entries.json"),"w") as f:
        json.dump(entries,f,indent=1)

if __name__=="__main__":
    main()
