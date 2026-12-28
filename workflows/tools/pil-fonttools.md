# PIL (Pillow) + fontTools — Playbook (Eclipsia)

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> Context: **3D isometric, pixel-texture, mobile-only Android,
> Blazium 0.9.149 (Godot 4.8 line) / GDScript, agents headless.**
> Local record: `tools/APPS.md (machine-local record, wiped/not in repo)` (both KEEP).
> Texture contract: playbook `41-asset-pipeline-import-validation.md`
> §4.3–4.4. Two independent tools, two sections.

---

## Section 1 — PIL / Pillow (validator/packer)

### Version / path / licence
- **Pillow 10.2.0** (`PIL`), system python3 — no venv needed.
  **HPND licence** (permissive). Verified locally:
  `python3 -c "import PIL; print(PIL.__version__)"` → `10.2.0`.
- Note: sprite-gen's venv carries Pillow 13 — do not confuse
  interpreters; Eclipsia pipeline scripts use system python3 + 10.2.0
  unless a ticket says otherwise. API used here is stable across both.

### Eclipsia use
- **Validator** (primary): size/POT, mode, alpha values (binary vs
  blended), palette colour count, fringe/interior key-colour counts
  after pixfix cuts, tiling edge-wrap diff, diffuse/`_n`/`_e`
  size+alpha match, atlas rect overlap/padding checks, pixel-diff
  proof for oxipng/astcenc QA.
- **Packer**: production atlas packing with explicit rects consumed
  by Blazium `AtlasTexture`/`SpriteFrames`/material setup; contact
  sheets and integer-upscale previews for review; channel
  split/merge (emissive masks, ORM-style packing if adopted).
- Deterministic batch transforms: trim (with rect recorded),
  pad/dilate atlas islands, nearest-only integer scaling.
- Evidence generation: before/after diffs, colour counts, occupancy
  numbers for tickets/manifests. Numbers, not vibes.

### When NOT to use
- **Not an art authoring tool**: no painting, no "fix it in PIL"
  colour work that bypasses LibreSprite/Krita masters. PIL transforms
  must be scripted, recorded and reproducible from the master.
- **Never default-resize pixel art**: `resize()` default resample is
  BICUBIC (blurs/invents colours). Pixel work = `Image.NEAREST` /
  `Image.Resampling.NEAREST`, integer factors where possible.
  One Linear/Bicubic step anywhere breaks the pixel chain.
- Not a quantizer for production: `quantize()` (median-cut etc.) is
  pngquant-class lossy palette reduction — banned on sprites/
  textures for the same reasons (see oxipng-pngquant.md). Palette
  *counting* yes, palette *imposing* no (hard lock only on approval).
- Not a normal-map generator (spritefusion-normals is the default)
  and not a background cutter (pixfix chroma route is default).
- Not a substitute for in-engine capture: PIL proves pixels on disk,
  Blazium capture proves look; device proves perf.

### Step workflow
1. Script states inputs, outputs, expected size/mode/alpha/palette;
   fail loudly (nonzero exit) on mismatch — validators that never
   fail are unproven (keep known-bad fixtures, playbook 41 §8.2).
2. Open → assert size/mode → transform (NEAREST only for pixel) →
   save PNG with explicit mode; never overwrite the master in place.
3. Validate output: dimensions, alpha set, colour count, fringe = 0,
   rects identical across diffuse/`_n`/`_e` where applicable.
4. Emit a small JSON/text report for the ticket/manifest (counts,
   hashes, rects). Independent rerun for production claims.

### Exact agent commands
```bash
cd <repo-root>  # historical command; tool NOT INSTALLED
python3 -c "import PIL; print(PIL.__version__)"
# Validate one texture (size/mode/alpha/colours):
python3 - <<'PY'
from PIL import Image; import sys, hashlib
p=sys.argv[1]; im=Image.open(p); rgba=im.convert('RGBA')
alpha=sorted(set(a for *_,a in rgba.getdata()))
print(p, im.size, im.mode, 'alpha=',alpha[:8], '...' if len(alpha)>8 else '',
      'colours=',len(set(rgba.getdata())),
      'sha256=',hashlib.sha256(open(p,'rb').read()).hexdigest()[:12])
PY
tex_briar_stone_wall_256.png
# Tiling edge-wrap diff (left vs right, top vs bottom must match):
python3 - <<'PY'
from PIL import Image; import sys
im=Image.open(sys.argv[1]).convert('RGBA'); w,h=im.size; px=im.load()
lr=sum(1 for y in range(h) if px[0,y]!=px[w-1,y])
tb=sum(1 for x in range(w) if px[x,0]!=px[x,h-1])
print(f"wrap diff left/right={lr} top/bottom={tb} (0 = seamless)")
PY
tex_briar_ground_256.png
# Integer upscale preview, nearest only:
python3 -c "from PIL import Image;import sys;im=Image.open(sys.argv[1]);im.resize((im.width*4,im.height*4),Image.NEAREST).save(sys.argv[2])" in.png preview-x4.png
# Atlas pack sketch (explicit rects -> JSON the engine setup consumes):
python3 - <<'PY'
from PIL import Image; import json,sys
# inputs: list of (name,path); shelf-pack with padding, no rotation, no trim
pad=4; x=y=shelf_h=0; W=2048; rects={}; items=[]
for name,path in [s.split('=',1) for s in sys.argv[2:]]:
    im=Image.open(path).convert('RGBA'); items.append((name,im))
atlas=Image.new('RGBA',(W,W),(0,0,0,0))
for name,im in items:
    if x+im.width+pad>W: x=0; y+=shelf_h+pad; shelf_h=0
    assert y+im.height<=W, f"atlas overflow at {name}: split sheets"
    atlas.paste(im,(x,y)); rects[name]=[x,y,im.width,im.height]
    x+=im.width+pad; shelf_h=max(shelf_h,im.height)
atlas.save(sys.argv[1]); print(json.dumps(rects,indent=1))
PY
atlas.png well=prop_briar_well.png lamp=prop_briar_lamp.png
```

### Gotchas / failure modes
- `convert('RGBA')` on palette (`P`) images with transparency needs
  the `transparency` info honoured — check alpha set after convert,
  don't assume. Mode surprises (`P`, `LA`, `RGB`) are validator FAILs.
- Paste with a mask vs without: pasting RGBA without mask replaces
  alpha; with mask blends. Atlas packing = no mask (exact pixels);
  compositing previews = mask, stated in the script.
- Premultiplied thinking: fringe validation counts key-tinted edge
  pixels in straight RGBA; don't premultiply before counting.
- Large images + `getdata()` lists: fine at Eclipsia texture sizes
  (≤2048); stream/`tobytes()` for anything bigger, watch VM memory.
- PNG save defaults can embed no metadata — good; but mode `P` saves
  palette PNGs that Blazium imports differently. Save RGBA/RGB
  explicitly for engine textures unless palette mode is ticketed.
- Scripts must be deterministic: sort file lists, no dict-order or
  filesystem-order dependence in packing.

### QC checklist (PASS / FAIL / NOT RUN)
| Check | PASS | FAIL | NOT RUN |
|---|---|---|---|
| Validator asserts size/mode/alpha/palette | nonzero exit on bad fixture | prints-only, never fails | no validator run |
| NEAREST-only pixel transforms | resample explicit in script | default BICUBIC resize | transform unrecorded |
| No quantize/palette-impose on production | count-only | quantize() on sprite/texture | unknown |
| Atlas rects recorded + consumed | JSON + engine setup uses it | sheet without rect consumer | rects not recorded |
| Diffuse/`_n`/`_e` size/alpha/rect match | programmatic match | mismatch shipped | not checked |
| Master untouched, output new file | hash of master unchanged | in-place overwrite | not hashed |

### Verdict (PIL)
~~**KEEP — validator/packer.** The agent pipeline's measuring~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
instrument and production atlas packer. Demote only authoring/
quantizing misuse; validation use is mandatory, not optional.

---

## Section 2 — fontTools (inspect/subset)

### Version / path / licence
- **fontTools 4.46.0**, system python3 (`python3 -m fontTools.subset`
  = pyftsubset; `ttx` for table dumps). **MIT.**
  Verified locally: version print + subset `--help`.
- No FontForge needed (APPS.md): inspect + subset is the whole job.

### Eclipsia use
- **Inspect** candidate UI/dialogue fonts before adoption: family/
  style names, glyph coverage (Latin + punctuation + symbols the
  dialogue/UI actually uses), units-per-em, tables present,
  licence-relevant name records. Coverage gaps found here are cheap;
  found in dialogue QA they are not.
- **Subset** an adopted font to the shipped character set to cut
  APK size — only after the character set is frozen by UI/dialogue
  scope, keeping layout features the text system needs.
- Verify a subset: coverage diff vs required set, glyph count,
  file size, then Blazium import + rendered-text capture.

### When NOT to use
- Not a font editor/designer: no glyph drawing, kerning fixes or
  hinting authoring. Bad font = choose another font (free/licence-
  checked), don't patch outlines with fontTools.
- Not before licence check: subsetting is derivative-work territory;
  font licence (OFL etc.) + provenance recorded in the manifest
  before any subset ships. Reserved Font Name rules apply to OFL.
- Not aggressive subsetting while dialogue/UI text is still growing:
  missing-glyph boxes in Chapter 1 are worse than a larger font.
  Subset late, from a generated character inventory, with headroom
  (digits, punctuation, ellipsis, quotes, dashes, common symbols).
- No WOFF/WOFF2 flavour for the game (web format); ship TTF/OTF
  Blazium imports. WOFF2 only for Docs/web use of the same font.
- Don't strip layout features blindly: default preserved set
  (kern, liga, calt, mark/mkmk, locl…) exists for a reason; Arabic/
  complex-script shaping features are required if such text ships.

### Step workflow
1. Licence + provenance recorded; font file + version hashed.
2. Inspect: names, coverage vs required inventory (generated from
   UI strings + dialogue files + planned symbols), tables.
3. Decide: ship full font (small already) vs subset (large CJK-class
   or many unused glyphs). Record the decision + size numbers.
4. Subset from a `--text-file`/`--unicodes` inventory file kept in
   the repo (regenerable), explicit `--output-file`, layout
   features stated.
5. Verify subset coverage = inventory (script diff), import into
   Blazium, capture UI/dialogue screens incl. punctuation/numbers,
   check fallback behaviour for missing glyphs.
6. Manifest: source font, licence, inventory file, command, sizes.

### Exact agent commands
```bash
cd <repo-root>  # historical command; tool NOT INSTALLED
python3 -c "import fontTools; print(fontTools.version)"
# Inspect: names + coverage summary
python3 - <<'PY'
from fontTools.ttLib import TTFont; import sys
f=TTFont(sys.argv[1])
name=f['name']
for nid in (1,2,4,6,13,14):
    rec=name.getDebugName(nid)
    if rec: print(nid,rec)
cmap=f.getBestCmap(); print('glyphs in cmap:',len(cmap),'upem:',f['head'].unitsPerEm)
print('tables:',sorted(f.keys()))
PY
font.ttf
# Coverage check vs required inventory file (one char per line or raw text):
python3 - <<'PY'
from fontTools.ttLib import TTFont; import sys
f=TTFont(sys.argv[1]); cmap=f.getBestCmap()
need=set(open(sys.argv[2],encoding='utf-8').read())-set('\n\r\t')
missing=sorted(c for c in need if ord(c) not in cmap)
print('required:',len(need),'missing:',len(missing),''.join(missing[:50]))
PY
font.ttf chars.txt
# Subset (inventory-driven; keep default layout features + tnum if UI numbers need it):
python3 -m fontTools.subset font.ttf \
  --text-file=chars.txt \
  --layout-features+=tnum \
  --output-file=font-subset.ttf
# Latin-range subset alternative:
python3 -m fontTools.subset font.ttf \
  --unicodes=U+0020-007E,U+00A0-00FF,U+2013-2014,U+2018-201D,U+2026 \
  --output-file=font-subset.ttf
ls -l font.ttf font-subset.ttf
```
`--no-hinting` only with a rendered-size argument (hinting matters
at small UI sizes; dropping it is a size/look trade, capture-proof).
`--flavor=woff2` = web/docs only, never the game build.

### Gotchas / failure modes
- `--text-file` newline handling: newlines are not added to the
  subset; inventory must explicitly include space and every symbol
  UI/dialogue uses (—, …, ‘’, “”, ×, →, ♥-class icons if in-font).
- Layout closure adds glyphs produced by preserved features —
  subset bigger than inventory is correct, not a bug. `--no-layout-closure`
  only if features are deliberately dropped and text still renders.
- Name table trimming can remove licence/copyright records —
  check name IDs 13/14 survive subsetting where the licence requires.
- Variable fonts: subsetting doesn't instance them; Blazium support
  for variation axes must be proven before adopting a variable font,
  else instance first (separate ticket) or pick static weights.
- Pixel-style fonts + hinting: engine hinting settings interact;
  capture at real UI sizes on device aspect, not desktop preview.
- Subset ≠ adopted: identity/look of UI type is a Neonyne verdict;
  fontTools numbers don't approve a font.

### QC checklist (PASS / FAIL / NOT RUN)
| Check | PASS | FAIL | NOT RUN |
|---|---|---|---|
| Licence/provenance recorded pre-subset | manifest entry | subset shipped, licence unknown | not recorded |
| Coverage vs inventory diff = 0 missing | script output saved | missing glyphs in shipped set | not checked |
| Layout features stated/preserved | command recorded | features stripped, shaping broken | command unknown |
| Size before/after recorded | bytes in ticket | "smaller" unmeasured | not measured |
| Blazium import + UI/dialogue capture | capture pass at real sizes | tofu/blur/misalign | **default: NOT RUN** |
| Inventory file versioned/regenerable | chars file in repo | one-off shell string | not kept |

### Verdict (fontTools)
~~**KEEP — inspect/subset only.** Narrow, essential, headless.~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
No FontForge, no font authoring; subset late from a versioned
inventory with licence + capture proof.

## Sources
- https://pillow.readthedocs.io/en/latest/reference/Image.html#PIL.Image.Image.load
- https://fonttools--3396.org.readthedocs.build/en/3396/subset/index.html
- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (PIL 10.2.0 / fontTools 4.46.0
  pins, KEEP verdicts, pixfix/normal defaults),
  `python3 -m fontTools.subset --help` (options verified 2026-12-27),
  `workflows/41-asset-pipeline-import-validation.md` §4.3–4.4/§8.
