#!/usr/bin/env python3
"""Elyra VRoid texture set — 100% procedural (PIL+numpy), no external assets.
Licence: self-generated for Eclipsia; no CC0/third-party material used.
Palette from concept sheet 1000536271_2_pbko.png, corrected by colour law:
 white crystal = Elyra/sanctuary only; purple = scarf/lining/corruption only
 (sheet's purple crystals NOT used); red = eyes/gems; cloak black lifted
 blue/violet (no pure black); navy = church only (not applied to Elyra).
All maps tile seamlessly (wrapped noise / wrapped drawing) unless noted.
"""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = os.path.dirname(os.path.abspath(__file__))
S = 1024
rng = np.random.default_rng(20261228)

def hx(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
def ramp(t, stops):
    """t: float array 0..1 -> RGB array via colour stops [(pos,hex),...]"""
    t = np.clip(t, 0, 1); out = np.zeros(t.shape + (3,), float)
    for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
        m = (t >= p0) & (t <= p1); f = np.where(p1 > p0, (t - p0) / max(p1 - p0, 1e-9), 0)
        for ch in range(3):
            out[..., ch] = np.where(m, hx(c0)[ch] + (hx(c1)[ch] - hx(c0)[ch]) * f, out[..., ch])
    out[t < stops[0][0]] = hx(stops[0][1]); out[t > stops[-1][0]] = hx(stops[-1][1])
    return out

def tile_noise(cells, seed):
    """Seamlessly tiling value noise, S x S, 0..1."""
    r = np.random.default_rng(seed); g = r.random((cells, cells)).astype(np.float32)
    f = np.arange(S, dtype=np.float32) / S * cells
    i0 = np.floor(f).astype(int) % cells; i1 = (i0 + 1) % cells
    tt = f - np.floor(f); tt = tt * tt * (3 - 2 * tt)
    top = g[np.ix_(i0, i0)] * (1 - tt)[None, :] + g[np.ix_(i0, i1)] * tt[None, :]
    bot = g[np.ix_(i1, i0)] * (1 - tt)[None, :] + g[np.ix_(i1, i1)] * tt[None, :]
    return top * (1 - tt)[:, None] + bot * tt[:, None]

def fbm(seed, octaves=(4, 8, 16, 32, 64)):
    a, tot = np.zeros((S, S)), 0.0
    for i, c in enumerate(octaves):
        w = 0.55 ** i; a += w * tile_noise(c, seed + i * 17); tot += w
    a /= tot; return (a - a.min()) / (a.ptp() + 1e-9)

def save(arr, name):
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(os.path.join(OUT, name), compress_level=6)
    print(name)

def bump_from(height, name, strength=1.0):
    h = np.clip(0.5 + (height - 0.5) * strength, 0.08, 0.95)
    save(np.repeat((h * 255)[..., None], 3, 2), name)

def wrapped(draw_fn, base):
    """Draw with 3x3 wrap offsets so motifs tile."""
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im, 'RGBA')
    for dy in (-S, 0, S):
        for dx in (-S, 0, S): draw_fn(d, dx, dy)
    return np.asarray(im).astype(float)

Y, X = [a.astype(np.float32) for a in np.mgrid[0:S, 0:S]]
meta = {}

# ---------- 1. Cloak weave + stars (lifted blue/violet, NO pure black) ----------
n = fbm(11); weave = ((np.sin(X * math.pi / 2) * np.sin(Y * math.pi / 2)) * .5 + .5)
thread = ((X // 2 + Y // 2) % 2) * .5 + ((X // 4) % 2) * .25
t = np.clip(.18 + n * .55 + weave * .14 + thread * .08, 0, 1)
cloak = ramp(t, [(0, '#1B1828'), (.45, '#262238'), (.78, '#35304C'), (1, '#4A4468')])
stars = []
sr = np.random.default_rng(7)
for _ in range(150): stars.append((sr.random() * S, sr.random() * S, sr.choice([2, 3, 3, 4, 6]), sr.random()))
def draw_stars(d, dx, dy):
    for x, y, r, b in stars:
        c = (201, 164, 77, 200) if b > .72 else (214, 220, 240, 170)  # gold / pale starlight texels
        d.ellipse([x+dx-r/2, y+dy-r/2, x+dx+r/2, y+dy+r/2], fill=c)
        if r >= 6:  # 4-point sparkle, as on sheet cloak hem
            d.line([x+dx-r*1.7, y+dy, x+dx+r*1.7, y+dy], fill=c, width=2)
            d.line([x+dx, y+dy-r*1.7, x+dx, y+dy+r*1.7], fill=c, width=2)
cloak = wrapped(draw_stars, cloak)
save(cloak, 'tex_elyra_cloak_weave_stars_1024.png')
bump_from(np.clip(.35 + weave * .45 + thread * .2, 0, 1), 'tex_elyra_cloak_weave_stars_1024_bump.png')
meta['cloak'] = dict(file='tex_elyra_cloak_weave_stars_1024.png', ramp=['#1B1828', '#262238', '#35304C', '#4A4468'],
                     note='Void Black #121016 lifted blue/violet; gold+pale 4pt stars; weave bump')

# ---------- 2. Purple scarf / lining (sheet #4A1F6E -> #6B2FA6) ----------
n = fbm(23); fold = .5 + .5 * np.sin((X * 1 + Y * 3) / S * math.pi * 2 * 2 + n * 5)
knit = ((X // 2) % 2) * .5 + ((Y // 2) % 2) * .5
t = np.clip(.02 + fold * .42 + n * .30 + knit * .08, 0, 1)
scarf = ramp(t, [(0, '#24103C'), (.45, '#4A1F6E'), (.8, '#5E2A92'), (1, '#7A3FB0')])
def scarf_trim(d, dx, dy):  # faint diamond lattice, lining side motif
    for i in range(-1, 9):
        for j in range(-1, 9):
            cx, cy = i * 128 + 64 + dx, j * 128 + 64 + dy
            d.polygon([(cx, cy-26), (cx+26, cy), (cx, cy+26), (cx-26, cy)], outline=(160, 110, 220, 70), width=3)
scarf = wrapped(scarf_trim, scarf)
save(scarf, 'tex_elyra_scarf_lining_purple_1024.png')
bump_from(np.clip(.3 + fold * .4 + knit * .3, 0, 1), 'tex_elyra_scarf_lining_purple_1024_bump.png')
meta['scarf_lining'] = dict(file='tex_elyra_scarf_lining_purple_1024.png', ramp=['#24103C', '#4A1F6E', '#5E2A92', '#7A3FB0'],
                            note='Purple ONLY here (+corruption elsewhere); loose weave, fold bands, diamond lattice')

# ---------- 3. Armour + gold filigree (dark lifted plate, sheet gold ornaments) ----------
n = fbm(37, (4, 8, 16, 32)); brush = fbm(41, (128, 256))
t = np.clip(.15 + n * .6 + (brush - .5) * .25, 0, 1)
arm = ramp(t, [(0, '#1E1C2A'), (.5, '#2C2A40'), (.85, '#403D5C'), (1, '#5A5680')])
# panel seams every 256 (tileable plate grid) + rivet dots
seam = (((X + 1) % 512) < 3) | (((Y + 1) % 512) < 3)
arm[seam] = hx('#141222')
def filigree(d, dx, dy):
    gold, pale = (201, 164, 77, 255), (232, 201, 122, 255)
    for i in range(2):
        for j in range(2):
            cx, cy = i * 512 + 256 + dx, j * 512 + 256 + dy
            for r, w in [(150, 7), (108, 4)]:  # concentric engraved rings (halo/eclipse motif)
                d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=gold, width=w)
            for k in range(8):  # radiating ticks
                a = k * math.pi / 4
                d.line([cx+math.cos(a)*122, cy+math.sin(a)*122, cx+math.cos(a)*146, cy+math.sin(a)*146], fill=pale, width=6)
            for sx, sy in [(1, 1), (-1, 1), (1, -1), (-1, -1)]:  # corner scrolls
                x0, y0 = cx + sx * 188, cy + sy * 188
                d.arc([x0-44, y0-44, x0+44, y0+44], 0, 300, fill=gold, width=5)
                d.ellipse([x0-5, y0-5, x0+5, y0+5], fill=pale)
            d.polygon([(cx, cy-52), (cx+30, cy), (cx, cy+52), (cx-30, cy)], outline=pale, width=6)  # empty gem socket (gem = separate red)
arm = wrapped(filigree, arm)
save(arm, 'tex_elyra_armour_gold_filigree_1024.png')
bump_h = np.clip(.45 + n * .2 - seam * .35, 0, 1)
bump_from(bump_h, 'tex_elyra_armour_gold_filigree_1024_bump.png')
meta['armour'] = dict(file='tex_elyra_armour_gold_filigree_1024.png', ramp=['#1E1C2A', '#2C2A40', '#403D5C', '#5A5680', '#C9A44D'],
                      note='Lifted dark plate, 512px panel seams, gold eclipse-ring filigree + scrolls; socket left empty for red gem')

# ---------- 4. Bone ceramic (sheet Bone White #F2F2E6, warm, below crystal value) ----------
n = fbm(53); crack = np.abs(fbm(59, (6, 12, 24)) - .5)
t = np.clip(.25 + n * .65 - (crack < .006) * .22, 0, 1)
bone = ramp(t, [(0, '#C9BFA6'), (.45, '#E4DCC6'), (.8, '#F2F2E6'), (1, '#FAF6E8')])
speck = np.random.default_rng(3).random((S, S)) > .9985
bone[speck] = hx('#B8A888')
save(bone, 'tex_elyra_bone_ceramic_1024.png')
bump_from(np.clip(.55 + (n - .5) * .3 - (crack < .006) * .35, 0, 1), 'tex_elyra_bone_ceramic_1024_bump.png')
meta['bone_ceramic'] = dict(file='tex_elyra_bone_ceramic_1024.png', ramp=['#C9BFA6', '#E4DCC6', '#F2F2E6', '#FAF6E8'],
                            note='Warm bone ceramic, hairline crackle; deliberately warmer/dimmer than white crystal')

# ---------- 5. Silver-white hair strands (vertical, painted highlight band) ----------
strand = fbm(67, (64, 128, 256))  # fine variation
col = tile_noise(96, 71)[0:1, :].repeat(S, 0)  # per-column strand identity (wraps in X)
flow = .5 + .5 * np.sin(X / S * math.pi * 2 * 72 + fbm(73, (4, 8)) * 9)
band = np.exp(-((Y / S - .30) ** 2) / .012)  # painted highlight band (02: 1-2 bands)
t = np.clip(.12 + col * .38 + flow * .28 + strand * .18 + band * .30, 0, 1)
hair = ramp(t, [(0, '#7E86A3'), (.35, '#A9AEC4'), (.68, '#D8DBE8'), (.9, '#EFF1F8'), (1, '#FFFFFF')])
save(hair, 'tex_elyra_hair_silverwhite_strands_1024.png')
bump_from(np.clip(.3 + flow * .55 + col * .15, 0, 1), 'tex_elyra_hair_silverwhite_strands_1024_bump.png')
meta['hair'] = dict(file='tex_elyra_hair_silverwhite_strands_1024.png', ramp=['#7E86A3', '#A9AEC4', '#D8DBE8', '#EFF1F8'],
                    note='Vertical strands (V = root->tip), cool shadow, one painted highlight band at V~0.30; silver-grey, not glowing crystal white')

# ---------- 6. Skin (subtle, featureless — face features are VRoid face texture, not this) ----------
n = fbm(83); pore = fbm(89, (128, 256))
t = np.clip(.3 + n * .5 + (pore - .5) * .18, 0, 1)
skin = ramp(t, [(0, '#D9A88F'), (.5, '#EDC4AC'), (.85, '#F6DAC8'), (1, '#FBE9DC')])
save(skin, 'tex_elyra_skin_1024.png')
bump_from(np.clip(.5 + (pore - .5) * .25, 0, 1), 'tex_elyra_skin_1024_bump.png', strength=.6)
meta['skin'] = dict(file='tex_elyra_skin_1024.png', ramp=['#D9A88F', '#EDC4AC', '#F6DAC8', '#FBE9DC'],
                    note='Human skin, soft pore detail only; no baked face/blush (paint on VRoid face UV)')

# ---------- 7. Brushed gold (halo #C9A44D, runic ticks) ----------
brush = fbm(97, (256, 512)); streak = tile_noise(160, 101)[0:1, :].repeat(S, 0)
t = np.clip(.15 + streak * .45 + brush * .4, 0, 1)
gold = ramp(t, [(0, '#7A5A1E'), (.4, '#A8823A'), (.72, '#C9A44D'), (.92, '#E8C97A'), (1, '#F7E3A1')])
def runes(d, dx, dy):  # faint engraved rune ticks in rows, as sheet halo
    for row in range(4):
        for i in range(16):
            x, y = i * 64 + 32 + dx, row * 256 + 128 + dy
            d.line([x, y-20, x, y+20], fill=(90, 64, 20, 160), width=4)
            d.line([x, y-20, x+14, y-4], fill=(90, 64, 20, 160), width=4)
            if i % 2: d.line([x, y+2, x+14, y+18], fill=(90, 64, 20, 160), width=4)
gold = wrapped(runes, gold)
save(gold, 'tex_elyra_brushed_gold_runes_1024.png')
bump_from(np.clip(.45 + (brush - .5) * .35, 0, 1), 'tex_elyra_brushed_gold_runes_1024_bump.png')
meta['brushed_gold'] = dict(file='tex_elyra_brushed_gold_runes_1024.png', ramp=['#7A5A1E', '#A8823A', '#C9A44D', '#E8C97A', '#F7E3A1'],
                            note='Halo/ear-unit/trim gold, vertical brushing, faint rune engraving rows')

# ---------- 8. White crystal (ONLY white-crystal material; facets) ----------
# Voronoi facets, wrapped seeds
sr = np.random.default_rng(13); seeds = sr.random((150, 2)) * S
d2 = np.full((S, S), 1e18); lab = np.zeros((S, S), int)
for i, (sx, sy) in enumerate(seeds):
    for oy in (-S, 0, S):
        for ox in (-S, 0, S):
            dd = (X - sx - ox) ** 2 + (Y - sy - oy) ** 2
            m = dd < d2; d2[m] = dd[m]; lab[m] = i
facet_v = np.random.default_rng(17).random(150)[lab]
edge = np.zeros((S, S), bool); edge[:-1] |= lab[:-1] != lab[1:]; edge[:, :-1] |= lab[:, :-1] != lab[:, 1:]
edge = np.asarray(Image.fromarray((edge * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) > 0
t = np.clip(.35 + facet_v * .6 - edge * .35, 0, 1)
crys = ramp(t, [(0, '#9FB2D9'), (.45, '#C9D6F2'), (.78, '#EAF0FF'), (1, '#FFFFFF')])
save(crys, 'tex_elyra_crystal_white_facets_1024.png')
bump_from(np.clip(.35 + facet_v * .5 - edge * .4, 0, 1), 'tex_elyra_crystal_white_facets_1024_bump.png')
save(ramp(np.clip(facet_v * .8 + .2, 0, 1), [(0, '#3A4A73'), (1, '#FFFFFF')]) * (~edge)[..., None],
     'tex_elyra_crystal_white_facets_1024_emissive.png')
meta['white_crystal'] = dict(file='tex_elyra_crystal_white_facets_1024.png', ramp=['#9FB2D9', '#C9D6F2', '#EAF0FF', '#FFFFFF'],
                             note='White crystal (sanctuary/Elyra only), cool facets, emissive mask separate; NOT sheet purple crystal')

# ---------- 9. Red gem (eyes/gems #CB1E2E; faceted, emissive core) ----------
sr = np.random.default_rng(19); seeds = sr.random((110, 2)) * S
d2 = np.full((S, S), 1e18); lab = np.zeros((S, S), int)
for i, (sx, sy) in enumerate(seeds):
    for oy in (-S, 0, S):
        for ox in (-S, 0, S):
            dd = (X - sx - ox) ** 2 + (Y - sy - oy) ** 2
            m = dd < d2; d2[m] = dd[m]; lab[m] = i
facet_v = np.random.default_rng(23).random(110)[lab]
edge = np.zeros((S, S), bool); edge[:-1] |= lab[:-1] != lab[1:]; edge[:, :-1] |= lab[:, :-1] != lab[:, 1:]
edge = np.asarray(Image.fromarray((edge * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) > 0
t = np.clip(.1 + facet_v * .85 - edge * .3, 0, 1)
gem = ramp(t, [(0, '#4A0812'), (.4, '#8E1220'), (.72, '#CB1E2E'), (.92, '#E84455'), (1, '#FF8A94')])
save(gem, 'tex_elyra_gem_red_facets_1024.png')
bump_from(np.clip(.35 + facet_v * .5 - edge * .4, 0, 1), 'tex_elyra_gem_red_facets_1024_bump.png')
save(ramp(np.clip(facet_v, 0, 1), [(0, '#2A040A'), (.6, '#8E1220'), (1, '#E84455')]) * (~edge)[..., None],
     'tex_elyra_gem_red_facets_1024_emissive.png')
meta['red_gem'] = dict(file='tex_elyra_gem_red_facets_1024.png', ramp=['#4A0812', '#8E1220', '#CB1E2E', '#E84455', '#FF8A94'],
                       note='Red gem = eyes/gems/danger only; faceted + low emissive core')

# ---------- Material spec: <=5 merged zones ----------
spec = {
  "asset": "Elyra VRoid texture set", "status": "candidate",
  "licence_provenance": "100% procedural self-generated (Python PIL/numpy, generate_textures.py, seed 20261228). No CC0, stock, AI-image or third-party material used; no licence obligation. Palette sampled from Neonyne-supplied concept sheet 1000536271_2_pbko.png hex labels, corrected by colour law (below).",
  "colour_law": {
    "white_crystal": "Elyra/sanctuary only — crystal map is the sole near-pure-white emissive; hair is silver-grey, bone ceramic warm/dimmer",
    "purple": "scarf/lining only in this set (corruption elsewhere); sheet purple crystals #9B6BFF deliberately NOT used",
    "red": "eyes/gems/danger only — red gem map only",
    "navy": "church only — not applied to Elyra (cloak blue-violet lift is desaturated, not church navy heraldry)",
    "black_cloak": "Void Black #121016 lifted to #1B1828-#4A4468 blue/violet; no pure black anywhere",
    "gold": "trim/halo/ear units #C9A44D"},
  "maps": meta,
  "map_conventions": {"size": "1024x1024 PNG albedo + grayscale bump (height) per map; emissive masks for crystal/gem",
                      "tiling": "seamless both axes (wrapped noise/motifs); hair tiles in U, V=root->tip with highlight band",
                      "colour_space": "albedo/emissive sRGB; bump Non-Color/linear. Convert bump->normal in Blender/Godot if needed (OpenGL Y+)",
                      "vroid_note": "VRoid Studio: import as custom texture per item (hair/outfit); these are material maps, not VRoid UV-layout paints — face features/eyes must be painted on VRoid face UV, tatters are geometry/alpha in the outfit item, not this cloth map"},
  "material_zones_merged_max5": [
    {"zone": 1, "name": "mat_elyra_cloth", "maps": ["cloak", "scarf_lining"], "parts": "cloak outer, scarf, cloak lining, skirt cloth",
     "principled": {"roughness": 0.82, "metallic": 0.0, "sheen_weight": 0.65, "sheen_roughness": 0.55, "sheen_colour": "#6B5A9E"},
     "mtoon_vroid": {"shading_shift": -0.08, "shading_toony": 0.82, "rim_lighting_mix": 0.35, "rim_colour": "#8A7FC4"},
     "gloss_note": "matte velvet; faint violet sheen rim so cloak never reads flat black triangle (02 ref study); double-sided only cloak/scarf"},
    {"zone": 2, "name": "mat_elyra_armour_ceramic", "maps": ["armour", "bone_ceramic"], "parts": "armour dress, pauldrons, gloves/boots plates, bone-ceramic panels",
     "principled": {"roughness": 0.38, "metallic": 0.25, "sheen_weight": 0.0, "clearcoat": 0.35, "clearcoat_roughness": 0.3},
     "mtoon_vroid": {"shading_shift": 0.02, "shading_toony": 0.9, "rim_lighting_mix": 0.5, "rim_colour": "#C9D6F2"},
     "gloss_note": "glossier than cloth; ceramic clearcoat sheen, gold filigree stays in albedo (metallic kept low so filigree doesn't go black in MToon)"},
    {"zone": 3, "name": "mat_elyra_body_hair", "maps": ["skin", "hair"], "parts": "skin (hands/face/body), silver-white bob",
     "principled": {"roughness": 0.55, "metallic": 0.0, "sheen_weight": 0.25, "sheen_roughness": 0.6, "sheen_colour": "#D8DBE8"},
     "mtoon_vroid": {"shading_shift": 0.05, "shading_toony": 0.88, "rim_lighting_mix": 0.3, "rim_colour": "#EAF0FF"},
     "gloss_note": "smooth skin + painted hair highlight band; split hair to own zone only if a 6th zone is ever approved"},
    {"zone": 4, "name": "mat_elyra_gold", "maps": ["brushed_gold"], "parts": "halo, ear units, trim, buckles",
     "principled": {"roughness": 0.32, "metallic": 0.9, "sheen_weight": 0.0},
     "mtoon_vroid": {"shading_shift": 0.0, "shading_toony": 0.85, "rim_lighting_mix": 0.65, "rim_colour": "#E8C97A", "matcap": "warm gold (optional)"},
     "gloss_note": "only true-metal zone; in MToon fake metal with rim+matcap, albedo carries the gold"},
    {"zone": 5, "name": "mat_elyra_crystal_gem", "maps": ["white_crystal", "red_gem"], "parts": "12 white shards, red gems (eyes use red, emissive low)",
     "principled": {"roughness": 0.15, "metallic": 0.0, "emission_strength_crystal": 1.6, "emission_strength_gem": 0.7},
     "mtoon_vroid": {"shading_shift": 0.1, "shading_toony": 0.95, "rim_lighting_mix": 0.8, "rim_colour": "#FFFFFF", "emissive": "crystal white / gem red masks"},
     "gloss_note": "highest gloss + only emissive zone; nothing out-glows white crystal; shards separate geometry, never painted on body"}],
  "qc": {"status": "candidate — maker checks only, independent QC NOT RUN, in-engine/VRoid proof NOT RUN",
         "checks_in_generator_report": "no pure-black pixels, seamless edges, file inventory (see README)"}}
with open(os.path.join(OUT, 'elyra_material_spec.json'), 'w') as f: json.dump(spec, f, indent=2)
print('elyra_material_spec.json')

# ---------- Contact sheet ----------
order = ['cloak', 'scarf_lining', 'armour', 'bone_ceramic', 'hair', 'skin', 'brushed_gold', 'white_crystal', 'red_gem']
labels = {'cloak': 'Cloak weave+stars', 'scarf_lining': 'Scarf/lining purple', 'armour': 'Armour+gold filigree',
          'bone_ceramic': 'Bone ceramic', 'hair': 'Hair silver-white', 'skin': 'Skin',
          'brushed_gold': 'Brushed gold+runes', 'white_crystal': 'White crystal', 'red_gem': 'Red gem'}
cell, lab_h, cols = 384, 44, 3
rows = math.ceil(len(order) / cols)
sheet = Image.new('RGB', (cols * cell, rows * (cell + lab_h) + 64), (24, 24, 34))
d = ImageDraw.Draw(sheet)
ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 24)
d.text((18, 14), 'ELYRA VRoid textures (candidate) — albedo 1024 + bump', font=ft, fill=(240, 238, 230))
for i, k in enumerate(order):
    x, y = (i % cols) * cell, 64 + (i // cols) * (cell + lab_h)
    im = Image.open(os.path.join(OUT, meta[k]['file'])).resize((cell, cell), Image.LANCZOS)
    sheet.paste(im, (x, y))
    # 2x2 tile proof inset bottom-right
    tile = Image.open(os.path.join(OUT, meta[k]['file'])).resize((128, 128), Image.LANCZOS)
    proof = Image.new('RGB', (128, 128))
    for ty in (0, 64):
        for tx in (0, 64): proof.paste(tile.resize((64, 64)), (tx, ty))
    sheet.paste(proof, (x + cell - 136, y + cell - 136))
    d.rectangle([x + cell - 136, y + cell - 136, x + cell - 8, y + cell - 8], outline=(255, 255, 255), width=2)
    d.text((x + 12, y + cell + 8), labels[k], font=fs, fill=(230, 228, 220))
sheet.save(os.path.join(OUT, 'elyra_textures_contact_sheet.png'), compress_level=6)
print('elyra_textures_contact_sheet.png', sheet.size)
