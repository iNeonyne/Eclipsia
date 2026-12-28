#!/usr/bin/env python3
"""Cycle7 Q10/Q11 planner. Read-only vs live tree; writes manifest.json beside itself.
Parses: PNG dims+alpha (numpy), .meta Android block, ProductionArt.cs CharSpec
(cols/Split/FxSheet), doc06 budgets, GroundAtlas settings. No hardcoded counts:
sheet list, cols, budgets all derived. Cell = 512x768 (parsed from ProductionArt
comment constants cw/ch ratio check: cell_w = sheet_w/cols, cell_h = sheet_h/8).
Models:
 A split: existing Nia geometry, 6x4 cells/part, <=3072x3072, ASTC4 (fmt48).
 B trim-repack: per-cell alpha bbox (+4px gutter, dims aligned x4), shelf-pack
   into 3072-wide pages (NPOT height trimmed to used; POT variant also costed).
"""
import json, pathlib, re, struct, collections
import numpy as np
from PIL import Image
H = pathlib.Path.home(); PACK = pathlib.Path(__file__).parent
ROOT = H/"workspace/Eclipsia/Assets/Resources/Production256"
DOC06 = H/"workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/06_ROADMAP_AND_ACCEPTANCE.md"
PA = H/"workspace/Eclipsia/Assets/Gameplay/ProductionArt.cs"
MIB = 1048576
BPP = {48: 1.0, 50: 16/36, 4: 4.0}  # ASTC4, ASTC6, RGBA32 Unity ids

def dims(p):
    with open(p,'rb') as f: head = f.read(24)
    return struct.unpack('>II', head[16:24])
def android_meta(png):
    t = pathlib.Path(str(png)+'.meta').read_text(errors='ignore')
    m = re.search(r'buildTarget: Android\n(.*?)(?=\n  - buildTarget:|\Z)', t, re.S)
    blk = m.group(1) if m else ''
    out = {}
    for k in ('maxTextureSize','textureFormat','overridden'):
        mm = re.search(rf'{k}: (-?\d+)', blk); out[k] = int(mm.group(1)) if mm else None
    return out

# --- parse CharSpec registry (cols / Split / FxSheet) ---
pa = PA.read_text(errors='ignore')
specs = {}
for m in re.finditer(r'\{\s*"([^"]+)",\s*new CharSpec\s*\{(.*?)\}\s*\}', pa):
    key, body = m.group(1), m.group(2)
    g = lambda k: (re.search(rf'{k}\s*=\s*"([^"]+)"', body) or [None,None])[1]
    cols = re.search(r'Cols\s*=\s*(\d+)', body)
    specs[key] = {'sheet': g('Sheet'), 'fx': g('FxSheet'),
                  'cols': int(cols.group(1)) if cols else None,
                  'split': bool(re.search(r'Split\s*=\s*true', body))}
sheet_cols = {}; sheet_split = {}
for s in specs.values():
    if s['sheet']: sheet_cols[s['sheet']] = s['cols']; sheet_split[s['sheet']] = s['split']
    if s['fx']: sheet_cols[s['fx']] = s['cols']

def shelf_pack(rects, page_w=3072, page_h=3072, gutter=4):
    """rects: list of (w,h) trimmed cell sizes. Returns pages [(w,used_h)], waste."""
    items = sorted(((w+gutter, h+gutter) for w,h in rects), key=lambda r: -r[1])
    pages = []; x = y = shelf_h = 0
    for w,h in items:
        if w > page_w or h > page_h: raise ValueError(f'cell {w}x{h} exceeds page')
        if x + w > page_w: x = 0; y += shelf_h; shelf_h = 0
        if y + h > page_h:
            pages.append((page_w, y + shelf_h)); x = y = shelf_h = 0
        x += w; shelf_h = max(shelf_h, h)
    if items: pages.append((page_w, y + shelf_h))
    return [(w, -(-h//4)*4) for w,h in pages]
def pot(n):
    p = 1
    while p < n: p *= 2
    return p

sheets = []
for p in sorted(ROOT.glob('*_Sheet_256.png')):
    w,h = dims(p); meta = android_meta(p); stem = p.stem
    cols = sheet_cols.get(stem) or w//512
    rows = 8; cw, ch = w//cols, h//rows
    assert cw*cols == w and ch*rows == h, stem
    a = np.asarray(Image.open(p).getchannel('A'))
    occ = float((a > 0).mean())
    cell_rects = []; empty = 0
    for r in range(rows):
        for c in range(cols):
            cell = a[r*ch:(r+1)*ch, c*cw:(c+1)*cw]
            ys, xs = np.nonzero(cell)
            if len(xs) == 0: empty += 1; continue
            cell_rects.append((int(xs.max()-xs.min()+1), int(ys.max()-ys.min()+1)))
    fmt = meta['textureFormat']; bpp = BPP.get(fmt, 4.0)
    scale = min(1.0, meta['maxTextureSize']/max(w,h)) if meta['maxTextureSize'] else 1.0
    # A: split parts 6x4 cells
    cells = cols*rows; parts = []
    left = cells
    while left > 0:
        n = min(24, left); prows = -(-n//6)
        parts.append([6*cw, prows*ch]); left -= n
    # B: trim-repack pages
    pages = shelf_pack(cell_rects)
    b_px = sum(pw*ph for pw,ph in pages)
    b_pot_px = sum(pot(pw)*pot(ph) for pw,ph in pages)
    sheets.append({
        'stem': stem, 'w': w, 'h': h, 'cols': cols, 'rows': rows,
        'cell': [cw,ch], 'format': fmt, 'maxTextureSize': meta['maxTextureSize'],
        'downscale_risk': bool(meta['maxTextureSize'] and max(w,h) > meta['maxTextureSize']),
        'imported_scale': round(scale,4), 'effective_ppu': round(256*scale,1),
        'loader_split': sheet_split.get(stem, False),
        'alpha_occupancy': round(occ,4), 'empty_cells': empty, 'cells': cells,
        'source_mib': round(w*h*bpp/MIB,4),
        'imported_downscaled_mib': round(w*scale*h*scale*bpp/MIB,4),
        'A_split_parts': parts,
        'A_split_mib': round(sum(pw*ph for pw,ph in parts)*bpp/MIB,4),
        'B_pages_npot': [list(x) for x in pages],
        'B_trim_mib': round(b_px*bpp/MIB,4),
        'B_trim_pot_mib': round(b_pot_px*bpp/MIB,4),
        'B_trim_astc6_mib': round(b_px*BPP[50]/MIB,4),
    })

by = {s['stem']: s for s in sheets}
# ground + rest of Production256
ground = sorted((ROOT/'Ground').rglob('*.png'))
g_px = sum(dims(p)[0]*dims(p)[1] for p in ground)
g_meta = android_meta(ground[0]) if ground else {}
atlas_t = (ROOT/'GroundAtlas.spriteatlas').read_text(errors='ignore')
atlas_android = re.search(r'm_BuildTarget: Android\n(.*?)(?=\n    - |\Z)', atlas_t, re.S)
ab = atlas_android.group(1) if atlas_android else ''
atlas = {'maxTextureSize': int(re.search(r'm_MaxTextureSize: (\d+)', ab).group(1)),
         'textureFormat': int(re.search(r'm_TextureFormat: (\d+)', ab).group(1)),
         'packed_sprite_guids': len(re.findall(r'guid:', atlas_t.split('m_PackedSprites:')[-1]))}
atlas_bpp = BPP.get(atlas['textureFormat'], 4.0)
page_px = atlas['maxTextureSize']**2
ground_info = {'tiles': len(ground), 'tile_px': list(dims(ground[0])) if ground else None,
    'total_px': g_px, 'all_tiles_astc6_mib': round(g_px*BPP[50]/MIB,4),
    'tile_format': g_meta.get('textureFormat'), 'atlas': atlas,
    'atlas_min_pages_by_area': -(-g_px//page_px),
    'atlas_page_mib': round(page_px*atlas_bpp/MIB,4),
    'atlas_all_pages_min_mib': round(-(-g_px//page_px)*page_px*atlas_bpp/MIB,4)}
rest_px = 0; rest_n = 0
for p in ROOT.rglob('*.png'):
    if '_Sheet_256' in p.name or 'Ground' in p.parts: continue
    w,h = dims(p); rest_px += w*h; rest_n += 1
doc06 = DOC06.read_text(errors='ignore')
bud = re.search(r'textures\+RT\+transient ≤(\d+) MiB hard / (\d+) target \(textures alone ≤(\d+)/(\d+)\)', doc06)
budgets = {'total_hard': int(bud.group(1)), 'total_target': int(bud.group(2)),
           'tex_hard': int(bud.group(3)), 'tex_target': int(bud.group(4))}

def scen(name, stems, key):
    total = round(sum(by[s][key] for s in stems), 4)
    return {'name': name, 'sheets': stems, 'sheet_mib': total,
            'ground_headroom_to_tex_hard': round(budgets['tex_hard']-total,4),
            'ground_headroom_to_tex_target': round(budgets['tex_target']-total,4)}
hero = ['CHAR_ElyraCHoodOff_Sheet_256','CRY_ElyraWhiteShards_Sheet_256']
enemies = sorted(s for s in by if s.startswith('CHAR_Enemy'))
fx = sorted(s for s in by if s.startswith('VFX_'))
npcs = ['CHAR_Nia_Sheet_256','CHAR_Maren_Sheet_256','CHAR_Alba_Sheet_256']
# worst 2 enemy+fx pairs by B size
pairs = sorted(((by[e]['B_trim_mib']+by['VFX_'+e[5:-10]+'Fx_Sheet_256']['B_trim_mib'], e)
                for e in enemies), reverse=True)
worst2 = [e for _,e in pairs[:2]] + ['VFX_'+e[5:-10]+'Fx_Sheet_256' for _,e in pairs[:2]]
scenarios = {}
for label, key in (('A_split','A_split_mib'), ('B_trim','B_trim_mib'), ('B_trim_pot','B_trim_pot_mib')):
    scenarios[label] = [
        scen('settlement hero+3NPC', hero+npcs, key),
        scen('combat hero+worst2enemy+fx', hero+worst2, key),
        scen('boss hero+boss+fx', hero+['CHAR_BossRemnant_Sheet_256','VFX_BossRemnantFx_Sheet_256'], key),
        scen('hero only', hero, key),
    ]
tot = lambda k: round(sum(s[k] for s in sheets),4)
out = {'generated': 'cycle7 q10-q11 planner, live-tree parsed, candidate only',
  'budgets_doc06': budgets, 'specs_parsed': specs,
  'downscale_risk_count': sum(s['downscale_risk'] for s in sheets),
  'sheets': sheets,
  'totals': {'source_mib': tot('source_mib'),
             'imported_downscaled_mib': tot('imported_downscaled_mib'),
             'A_split_mib': tot('A_split_mib'), 'B_trim_mib': tot('B_trim_mib'),
             'B_trim_pot_mib': tot('B_trim_pot_mib')},
  'ground': ground_info,
  'rest_of_production256': {'pngs': rest_n, 'astc4_mib': round(rest_px/MIB,4)},
  'worst2_enemy_pairs': [e for _,e in pairs[:2]],
  'scenarios': scenarios,
  'device': 'NOT RUN', 'unity_encoder': 'NOT RUN (licence BLOCKED)',
  'verdicts': {'Q10': 'CONDITIONAL prep - split/trim plan measured, ASTC4 adoption + encoder + device NOT RUN',
               'Q11': 'FAIL all-resident stands; B working-set fits tex_hard only with capped ground residency (see PLAN)'}}
(PACK/'manifest.json').write_text(json.dumps(out, indent=1))
print(json.dumps({k: out[k] for k in ('budgets_doc06','downscale_risk_count','totals','ground','rest_of_production256','worst2_enemy_pairs')}, indent=1))
for s in sheets:
    print(f"{s['stem']:42s} {s['w']}x{s['h']} cols{s['cols']} occ{s['alpha_occupancy']:.3f} empty{s['empty_cells']} "
          f"src{s['source_mib']:.2f} down{s['imported_downscaled_mib']:.2f} A{s['A_split_mib']:.2f}({len(s['A_split_parts'])}p) "
          f"B{s['B_trim_mib']:.2f}({len(s['B_pages_npot'])}pg) Bpot{s['B_trim_pot_mib']:.2f}")
for label, sc in scenarios.items():
    for x in sc: print(label, x['name'], x['sheet_mib'], 'ground<=', x['ground_headroom_to_tex_hard'], '/', x['ground_headroom_to_tex_target'])
