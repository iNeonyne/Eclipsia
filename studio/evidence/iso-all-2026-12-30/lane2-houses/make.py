#!/usr/bin/env python3
"""Lane2 houses/landmarks: cleanup only. Art = image-gen (new) + kept QC76/78 sprites.
Scripts: magenta key, sheet split, crop, downscale, mute/quantize, binary alpha,
warm edge outline, slab integration cut, night palette grade, anchors, proof assembly."""
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
import json, os, shutil

BASE = os.path.expanduser('~/workspace/your_files/iso-all-2026-12-30/lane2-houses')
YF = os.path.expanduser('~/workspace/your_files')
RAW_HOUSES = f'{BASE}/raw/media-generation-pixel-art-sprite-sheet-2x2-gri-0-dd62ac3f-ea69-4947-8ddb-0f48e51dd56f.webp'
RAW_LAND = f'{BASE}/raw/media-generation-pixel-art-sprite-sheet-two-sep-0-8dd58e58-4a05-4c32-9054-e46a117d1a0d.webp'
RAW_INN_B = f'{BASE}/raw/media-generation-one-single-isometric-pixel-art-0-20c4c611-9a4e-40d2-ad91-fcb6faaf0d2a.webp'
RAW_BANNER = f'{BASE}/raw/media-generation-one-single-isometric-pixel-art-0-e12b0652-3499-4858-b194-2a280195d3e1.webp'

def key(im):
    im = im.convert('RGBA'); px = im.load(); w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if r > 90 and b > 90 and g < min(r, b) * 0.55 and abs(r - b) < 110:
                px[x, y] = (0, 0, 0, 0)
            elif r > 140 and b > 140 and g < 130:
                px[x, y] = (r // 2, g, b // 2, 0)
    return im

def finish(im, target_h):
    bbox = im.getchannel('A').getbbox(); im = im.crop(bbox)
    tw = round(im.width * target_h / im.height)
    im = im.resize((tw, target_h), Image.LANCZOS)
    rgb = ImageEnhance.Color(im.convert('RGB')).enhance(0.84)
    rgb = ImageEnhance.Brightness(rgb).enhance(0.97)
    rgb = rgb.quantize(colors=96, method=Image.MEDIANCUT).convert('RGB')
    a = im.getchannel('A').point(lambda v: 255 if v > 110 else 0)
    out = Image.merge('RGBA', (*rgb.split(), a))
    px = out.load()
    for y in range(out.height):
        for x in range(out.width):
            r, g, b, al = px[x, y]
            if al and r > 120 and b > 120 and g < 90:
                px[x, y] = (79, 41, 19, 255)  # #4F2913 fringe kill
    edge = a.filter(ImageFilter.FIND_EDGES); ep = edge.load(); px = out.load()
    for y in range(out.height):
        for x in range(out.width):
            r, g, b, al = px[x, y]
            if al and ep[x, y] > 60:
                px[x, y] = (int(r*.45+79*.55), int(g*.45+41*.55), int(b*.45+19*.55), 255)
    return out

def quadrant(path, col, row, cols=2, rows=2):
    im = Image.open(path).convert('RGBA'); w, h = im.size
    return im.crop((col*w//cols, row*h//rows, (col+1)*w//cols, (row+1)*h//rows))

sprites = {}
# --- new image-gen ---
sprites['two_storey_a'] = finish(key(quadrant(RAW_HOUSES, 0, 0)), 300)
sprites['two_storey_b'] = finish(key(quadrant(RAW_HOUSES, 1, 0)), 300)
sprites['smithy_b']     = finish(key(quadrant(RAW_HOUSES, 1, 1)), 300)
# houses sheet bottom-left was inn in orientation A again -> rejected, inn_b regenerated single
sprites['inn_b']        = finish(key(Image.open(RAW_INN_B)), 330)
sprites['banner_shrine'] = finish(key(Image.open(RAW_BANNER)), 270)
sprites['ford_gate']    = finish(key(quadrant(RAW_LAND, 1, 0, cols=2, rows=1)), 250)
# landmarks sheet left banner had a paved slab -> rejected, banner regenerated single

# --- keepers (QC76 derived / old74 / QC78 boss landmarks), copied unaltered ---
keep = {
 'cottage_a': f'{YF}/iso-house-style-first/iso_house_stylefirst_1x_noshadow.png',
 'cottage_b': f'{YF}/iso-houses-derived/sprites/cottage_b.png',
 'inn_a':     f'{YF}/iso-houses-derived/sprites/inn.png',
 'smithy_a':  f'{YF}/iso-houses-derived/sprites/smithy.png',
}
for n, p in keep.items():
    sprites[n] = Image.open(p).convert('RGBA')

# --- sanctuary / resonance gate: integration cut, slab side walls erased flush
#     with the top-surface diamond lower edges (steps/rubble below edge removed;
#     terrain terrace + stairs in proof/map provide the height transition) ---
def slab_cut(path, cx, cy, half_w):
    im = Image.open(path).convert('RGBA'); px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            # below lower diamond edges (2:1 slope) -> slab side / diorama base
            if y > cy + (half_w - abs(x - cx)) / 2 + 2:
                px[x, y] = (0, 0, 0, 0)
    bbox = im.getchannel('A').getbbox()
    return im.crop(bbox), bbox

san, san_box = slab_cut(f'{YF}/ch1-landmarks-boss/sprites/sanctuary_dawnbrand.png', 168, 210, 160)
gat, gat_box = slab_cut(f'{YF}/ch1-landmarks-boss/sprites/resonance_gate.png', 168, 200, 160)
sprites['sanctuary'] = san
sprites['resonance_gate'] = gat
print('slab cut bboxes', san_box, gat_box)

# --- night variants: cool grade + warm windows/lanterns/forge/candles re-lit ---
def night(im):
    rgb = im.convert('RGB'); px = rgb.load(); a = im.getchannel('A')
    for y in range(rgb.height):
        for x in range(rgb.width):
            r, g, b = px[x, y]
            warm = r > 135 and r > g + 25 and g > b + 10  # lit window / flame / ember
            if warm:
                px[x, y] = (min(255, int(r*1.25)), min(255, int(g*1.15)), int(b*0.8))
            else:
                px[x, y] = (int(r*0.42), int(g*0.48), int(b*0.68 + 18))
    return Image.merge('RGBA', (*rgb.split(), a))

os.makedirs(f'{BASE}/sprites', exist_ok=True)
for n, im in sprites.items():
    im.save(f'{BASE}/sprites/{n}.png')
    night(im).save(f'{BASE}/sprites/{n}_night.png')
    print(n, im.size)

# ---------------- anchors ----------------
# normalized [x,y] in sprite canvas; door/sign/lantern/chimney/windows reserved,
# moving parts parked (no baked smoke/laundry/banner-wave/flame animation)
A = {
 'cottage_a': dict(role='cottage', ridge='A door-SE', src='keep old QC74 base', footprint_tiles=[4,3],
   door=[.70,.78], sign_bracket=[.84,.62], lantern=[.60,.66], chimney_smoke=[.66,.04],
   windows=[[.24,.58],[.48,.70]], elevation=0, plot='Market Green lane plot, door to bent cobble lane SE, garden east'),
 'cottage_b': dict(role='cottage', ridge='B door-SW', src='keep QC76 derived', footprint_tiles=[3,4],
   door=[.38,.80], sign_bracket=[.46,.70], lantern=[.30,.66], chimney_smoke=[.33,.05],
   windows=[[.21,.63],[.72,.70]], elevation=0, plot='Market Green lane plot mirrored, door to lane SW'),
 'two_storey_a': dict(role='two-storey house', ridge='A gable-SW door-SE', src='NEW image-gen', footprint_tiles=[4,3],
   door=[.78,.72], sign_bracket=None, lantern=[.68,.64], chimney_smoke=[.66,.04],
   windows=[[.26,.42],[.26,.66],[.56,.68]], elevation=0, plot='Market Green north row, door SE to lane, laundry line SW wall reserved'),
 'two_storey_b': dict(role='two-storey house', ridge='B gable-SE door-SW', src='NEW image-gen', footprint_tiles=[3,4],
   door=[.40,.74], sign_bracket=None, lantern=[.30,.64], chimney_smoke=[.34,.04],
   windows=[[.24,.62],[.74,.46],[.74,.70]], elevation=0, plot='Market Green north row mirrored, door SW to lane'),
 'inn_a': dict(role="inn Alba's Hearth", ridge='A door-SE', src='keep QC76 derived', footprint_tiles=[5,4],
   door=[.76,.82], sign_bracket=[.88,.58], lantern=[.68,.68], chimney_smoke=[.68,.05],
   windows=[[.58,.72],[.20,.45],[.34,.56],[.56,.48],[.69,.44],[.83,.39]], elevation=1,
   plot="Alba's Hearth, raised E1 terrace NE of Market Green, awning/sign/lantern to square SE, steps at door"),
 'inn_b': dict(role="inn Alba's Hearth", ridge='B gable-SE door-SW', src='NEW image-gen', footprint_tiles=[4,5],
   door=[.34,.80], sign_bracket=[.58,.72], lantern=[.22,.70], chimney_smoke=[.36,.05],
   windows=[[.18,.50],[.34,.56],[.52,.62],[.74,.52],[.74,.76],[.46,.80]], elevation=1,
   plot="Alba's Hearth mirrored plot, E1 terrace, awning/sign/lantern to square SW, steps at door"),
 'smithy_a': dict(role='smithy', ridge='A forge-SE', src='keep QC76 derived', footprint_tiles=[4,4],
   door_forge=[.72,.76], sign_bracket=[.88,.60], lantern=[.60,.68], chimney_smoke=[.68,.05],
   windows=[[.28,.70],[.53,.76]], forge_glow=[.76,.72], elevation=0,
   plot='ford lane west plot, forge arch + anvil/barrels to lane SE'),
 'smithy_b': dict(role='smithy', ridge='B gable-SE forge-SE door-side-SW', src='NEW image-gen', footprint_tiles=[4,4],
   door_forge=[.80,.78], sign_bracket=[.94,.62], lantern=[.68,.72], chimney_smoke=[.36,.05],
   windows=[[.26,.70]], forge_glow=[.82,.76], elevation=0,
   plot='ford lane west plot mirrored, forge arch on SE gable to lane, tools/barrels SW wall'),
 'sanctuary': dict(role='sanctuary (Dawnbrand)', ridge=None, src='keep QC78 boss landmarks, slab-cut integration',
   footprint_tiles=[5,5], door_threshold=[.50,.90], lanterns=[[.30,.52],[.68,.46]],
   windows=[], elevation=1, plot='raised E1 terrace, terrain stairs to threshold S, paving flush with terrace top, no slab'),
 'resonance_gate': dict(role='resonance gate', ridge=None, src='keep QC78 boss landmarks, slab-cut integration',
   footprint_tiles=[5,5], door_threshold=[.50,.88], lanterns=[], crystal=[.50,.48],
   windows=[], elevation=1, plot='E1 threshold east, path passes through gate S-N, paving flush with terrace, no slab'),
 'banner_shrine': dict(role='banner shrine', ridge=None, src='NEW image-gen (slab version rejected)',
   footprint_tiles=[3,3], door_threshold=[.48,.86], lanterns=[[.40,.82],[.72,.76]],
   banner=[.86,.30], candles=[.48,.62], windows=[], elevation=0,
   plot='Market Green edge E0, threshold stones to green S, banner pole east, stands on ground no slab'),
 'ford_gate': dict(role='ford gate', ridge=None, src='NEW image-gen', footprint_tiles=[4,3],
   door_threshold=[.50,.84], lanterns=[[.34,.40],[.52,.46],[.70,.52]], gate_doors=[.42,.62],
   windows=[], elevation=0, plot='west ford entry, lane crosses ford through gate W-E, wing walls step to water, threshold stones in path'),
}
for n, d in A.items():
    w, h = sprites[n].size
    d['file'] = f'sprites/{n}.png'; d['night_file'] = f'sprites/{n}_night.png'; d['size'] = [w, h]
    d['anchor_bottom_vertex'] = [0.50, 0.985]
    d['y_sort_origin'] = 'bottom vertex; sort by footprint south corner tile'
    d['collision'] = 'footprint diamond inset 0.5 tile; door/threshold tile walkable trigger, walls blocked'
    d['occlusion_fade'] = 'compatible: fade roof/upper sprite when player behind footprint (separate roof layer owed at integration)'
    d['static_lights'] = ['lantern'] + (['lit windows'] if d.get('windows') else []) + \
        (['forge glow'] if 'forge_glow' in d else []) + (['candles'] if 'candles' in d else []) + \
        (['crystal'] if 'crystal' in d else [])
    d['moving_anchors_reserved'] = ['chimney smoke','sign swing','lantern flame','laundry'] if d.get('chimney_smoke') else \
        ['banner wave','lantern/candle flame','gate doors'] if n in ('banner_shrine','ford_gate') else ['lantern flame','crystal pulse']
json.dump(A, open(f'{BASE}/anchors.json','w'), indent=1)

# ---------------- proofs day/night 1280x720 ----------------
W, H = 1280, 720
elyra = Image.open(f'{YF}/iso-people-mobs-qcfix/elyra_v3/idle/elyra_idle_SE.png').convert('RGBA')

def diamond(d, cx, cy, hw, fill):
    d.polygon([(cx,cy-hw//2),(cx+hw,cy),(cx,cy+hw//2),(cx-hw,cy)], fill=fill)

def ground(d, night_):
    d.rectangle([0,0,W,H], fill=(30,40,58) if night_ else (104,114,58))
    for row in range(-2, 26):
        for col in range(-2, 26):
            cx = 640 + (col-row)*64; cy = 40 + (col+row)*32
            if not (-80 < cx < W+80 and -40 < cy < H+40): continue
            c = (44,56,50) if night_ else ((116,124,64) if (col+row)%2 else (106,114,58))
            if cx < 190: c = (34,58,84) if night_ else (74,116,128)          # river west
            if 250 < cy < 620 and 190 < cx < 1150 and abs(cy-430) < 90: c = (62,60,72) if night_ else (132,124,106)  # lane/green
            diamond(d, cx, cy, 64, c)
    # E1 terraces (inn/sanctuary/gate) retaining edge SE/SW, 32px step
    for (cx, cy, hw) in [(640,300,300),(1010,250,230)]:
        d.polygon([(cx-hw,cy),(cx,cy+hw//2),(cx,cy+hw//2+32),(cx-hw,cy+32)], fill=(58,52,66) if night_ else (110,98,80))
        d.polygon([(cx+hw,cy),(cx,cy+hw//2),(cx,cy+hw//2+32),(cx+hw,cy+32)], fill=(46,42,56) if night_ else (92,82,66))
        diamond(d, cx, cy, hw, (56,64,58) if night_ else (122,126,70))

def paste(c, name, cx, base_y, h, night_):
    im = Image.open(f'{BASE}/sprites/{name}{"_night" if night_ else ""}.png').convert('RGBA')
    im = im.resize((round(im.width*h/im.height), h), Image.LANCZOS)
    sh = Image.new('RGBA', (im.width, int(im.width*0.26)), (0,0,0,0)); sd = ImageDraw.Draw(sh)
    sd.polygon([(im.width//2,0),(im.width,int(im.width*0.13)),(im.width//2,int(im.width*0.26)),(0,int(im.width*0.13))], fill=(57,22,10,80))
    c.alpha_composite(sh, (cx-im.width//2-14, base_y-int(im.width*0.13)))
    c.alpha_composite(im, (cx-im.width//2, base_y-h))

def label(d, x, y, t):
    d.rounded_rectangle([x,y,x+len(t)*6+14,y+24], 7, fill=(30,20,14,225)); d.text((x+8,y+6), t, fill=(255,240,210))

# scene: ford gate W on river lane, cottage/two-storey row, inn+sanctuary terrace, gate E, banner green
scene = [  # name, cx, base_y, h, label
 ('ford_gate', 235, 470, 190, '8 ford gate'),
 ('cottage_a', 420, 430, 210, '1 cottage A'),
 ('two_storey_b', 585, 400, 225, '2 two-storey B'),
 ('inn_a', 760, 395, 255, "3 inn Alba's Hearth A E1"),
 ('sanctuary', 985, 360, 225, '5 sanctuary E1 cut'),
 ('resonance_gate', 1155, 430, 215, '6 resonance gate cut'),
 ('cottage_b', 360, 640, 200, '1 cottage B'),
 ('two_storey_a', 545, 655, 215, '2 two-storey A'),
 ('smithy_b', 720, 645, 215, '4 smithy B'),
 ('banner_shrine', 905, 650, 200, '7 banner shrine'),
 ('smithy_a', 1065, 640, 210, '4 smithy A'),
 ('inn_b', 150, 665, 225, '3 inn B'),
]
for night_ in (False, True):
    c = Image.new('RGBA', (W,H), (0,0,0,255)); d = ImageDraw.Draw(c); ground(d, night_)
    for name, cx, by, h, lab in sorted(scene, key=lambda s: s[2]):
        paste(c, name, cx, by, h, night_)
    e = elyra.resize((round(elyra.width*84/elyra.height), 84), Image.LANCZOS)
    c.alpha_composite(e, (292, 478))
    if night_:
        glow = Image.new('RGBA', (W,H), (0,0,0,0)); gd = ImageDraw.Draw(glow)
        for name, cx, by, h, lab in scene:
            r = 95; gd.ellipse([cx-r, by-70-r//2, cx+r, by-70+r//2], fill=(255,190,90,70))
        c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(22)))
    d = ImageDraw.Draw(c)
    for name, cx, by, h, lab in scene:
        label(d, max(6, cx-len(lab)*3-7), min(H-32, by+8), lab)
    label(d, 24, 24, 'LANE2 HOUSES/LANDMARKS NIGHT lit windows/static lights candidate' if night_
          else 'LANE2 HOUSES/LANDMARKS DAY candidate - Elyra scale')
    c.convert('RGB').save(f'{BASE}/proof_{"night" if night_ else "day"}_1280x720.png')
print('done')
