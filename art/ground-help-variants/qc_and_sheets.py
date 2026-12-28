#!/usr/bin/env python3
"""Maker QC + contact/repeat sheets for ground-help-variants (candidate)."""
import colorsys, json, os
from PIL import Image, ImageDraw

BASE = os.path.dirname(os.path.abspath(__file__))
TILES = os.path.join(BASE, "tiles")
names = sorted(f for f in os.listdir(TILES) if f.endswith(".png"))

def load(n): return Image.open(os.path.join(TILES, n)).convert("RGBA")

qc = {"tiles": {}, "totals": {}}
tot = {"magenta":0,"vivid_purple":0,"bright_red":0,"vivid_navy":0,"semi_alpha":0,"opaque":0}
for n in names:
    im = load(n); px = list(im.getdata())
    c = {"size": list(im.size), "magenta":0,"vivid_purple":0,"bright_red":0,
         "vivid_navy":0,"semi_alpha":0,"opaque":0}
    for r,g,b,a in px:
        if 0 < a < 255: c["semi_alpha"] += 1
        if a == 0: continue
        c["opaque"] += 1
        if r>200 and g<80 and b>200: c["magenta"] += 1
        h,s,v = colorsys.rgb_to_hsv(r/255,g/255,b/255)
        if 0.72<h<0.88 and s>0.45 and v>0.35: c["vivid_purple"] += 1
        if (h<0.03 or h>0.97) and s>0.6 and v>0.55: c["bright_red"] += 1
        if 0.58<h<0.72 and s>0.5 and v>0.3: c["vivid_navy"] += 1
    for k in tot: tot[k] += c[k]
    qc["tiles"][n] = c
qc["totals"] = tot
qc["totals"]["palette_pct_of_opaque"] = {
    k: round(100*tot[k]/max(1,tot["opaque"]),4)
    for k in ("magenta","vivid_purple","bright_red","vivid_navy")}

# Lattice proof: 3x3 iso placement, count overlaps and interior holes.
def lattice(tile_names):
    """tile_names: 3x3 list-of-lists. Returns (overlaps, holes, image)."""
    cw, ch = 512+4*256, 256+4*128
    cover = [[0]*cw for _ in range(ch)]
    img = Image.new("RGBA",(cw,ch),(0,0,0,0))
    for j,row in enumerate(tile_names):
        for i,n in enumerate(row):
            ox, oy = 256*(i+j), 128*(i-j)+256
            im = load(n)
            img.alpha_composite(im,(ox,oy))
            a = im.getchannel("A").load()
            for y in range(256):
                for x in range(512):
                    if a[x,y]: cover[oy+y][ox+x] += 1
    overlaps = sum(1 for row in cover for v in row if v>1)
    # interior hole: empty pixel with covered neighbours on all 4 sides within bbox
    holes = 0
    for y in range(1,ch-1):
        for x in range(1,cw-1):
            if cover[y][x]==0 and cover[y][x-1] and cover[y][x+1] and cover[y-1][x] and cover[y+1][x]:
                holes += 1
    return overlaps, holes, img

rep = [
 ["ground_grass_lush_b_512x256.png","ground_grass_lush_c_512x256.png","ground_grass_lush_b_512x256.png"],
 ["ground_cobble_b_512x256.png","ground_cobble_c_512x256.png","ground_cobble_b_512x256.png"],
 ["ground_dirt_packed_b_512x256.png","ground_dirt_packed_c_512x256.png","ground_dirt_packed_b_512x256.png"],
 ["ground_water_shallow_b_512x256.png","ground_water_shallow_c_512x256.png","ground_water_shallow_b_512x256.png"],
 ["ground_snow_b_512x256.png","ground_snow_c_512x256.png","ground_snow_b_512x256.png"],
 ["ground_moss_b_512x256.png","ground_moss_c_512x256.png","ground_moss_b_512x256.png"],
]
qc["lattice_3x3"] = {}
sheet = Image.new("RGBA",(1024, 6*300),(24,26,24,255))
for k,row in enumerate(rep):
    ov,ho,img = lattice([row,row[::-1],row])
    qc["lattice_3x3"][row[0]] = {"overlaps":ov,"interior_holes":ho}
    thumb = img.resize((1000, int(1000*img.height/img.width)), Image.NEAREST)
    sheet.alpha_composite(thumb,(12,k*300+8))
sheet.save(os.path.join(BASE,"repeat-proof-3x3.png"))

# Contact sheets white + dark, labelled
for bg,label in [((245,245,240,255),"white"),((22,24,28,255),"dark")]:
    cols, tw, th = 5, 268, 168
    rows = (len(names)+cols-1)//cols
    s = Image.new("RGBA",(cols*tw, rows*th),bg); d = ImageDraw.Draw(s)
    fg = (30,30,30) if label=="white" else (230,230,220)
    for i,n in enumerate(names):
        x,y = (i%cols)*tw, (i//cols)*th
        s.alpha_composite(load(n).resize((256,128),Image.NEAREST),(x+6,y+4))
        d.text((x+8,y+138), n.replace("ground_","").replace("_512x256.png",""), fill=fg)
    s.save(os.path.join(BASE,f"contact-sheet-{label}.png"))

with open(os.path.join(BASE,"qc.json"),"w") as f: json.dump(qc,f,indent=1)
print(json.dumps({"totals":qc["totals"],"lattice":qc["lattice_3x3"]},indent=1))
