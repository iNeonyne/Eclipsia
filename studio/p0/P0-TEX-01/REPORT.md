# P0-TEX-01 — Texel density + sampling lock (Lead: Texture/Material, role 07)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Playbooks: 04-pixel-textures-3d, 30-art-direction-bible (§3.2, §9.2),
41-asset-pipeline-import-validation (§7.3), 52-rendering-godot-mobile (§8.1).
Status context: Chapter 1 not ready, Gate 1A 0/2. Test cards only — **not final art**.
Internal captures only; nothing sent/published. Maker ≠ QC: independent QC
(Prop/Environment roles/06 + Test/QC roles/11) still required; Neonyne look
verdict if coordinator escalates. Soft dep on P0-CAM-01: tested both pitches,
density conclusion identical at both, so lock does not wait on camera.

## LOCK RECOMMENDATION

1. **Density: 64 px/m** for environment/props/kit (standard tier, Playbook 30 §9.2).
   256 px texture = 4 m tile; 128 px = 2 m; atlas cell sized by metres covered.
   Hero props get **no** density raise (Playbook 04) — silhouette/value instead.
   Character/Elyra tier is P0-ELY-01's call (face detail may justify a recorded
   exception; not decided here).
2. **Sampling: Nearest-with-mipmaps** (`TEXTURE_FILTER_NEAREST_WITH_MIPMAPS`) on
   every pixel material, **mipmaps generated on import**, repeat only for tiling
   textures, clamp for atlas/unique. One standard everywhere (Playbook 30 §3.2).
   Anisotropy off (nearest family; Playbook 52 §8.1).
3. **Compression, per class** (Playbook 52 pixel-art warning + 41 §7.3):
   - **Lossless** (`compress/mode=0`): atlases, hero/unique props, character,
     UI/icons, palette swatches, anything with alpha cutout — small anyway
     (256²+mips = 341 KB) and palette-exact.
   - **VRAM ASTC high-quality** (`compress/high_quality=true`): large tiling
     environment only (ground/wall/roof ≥256 px tiles). Offline astcenc on the
     test cards: 4×4 max error ≤5/255, 0% px err>12, 85 KB vs 341 KB lossless.
   - **ETC2 fallback / alpha cutouts: NOT RUN** — keep lossless until an ETC2
     alpha test exists; verify which ASTC block size Blazium import emits on
     Android before production (Playbook 52 [Verify] item).

## Method

Isolated minimal Blazium 0.9.149 project (`project/`, gl_compatibility),
no shared project/prototype dirs touched (well/stairs v3 + house read-only;
note: v3 textures are 256 px with 282–910 colours each — not palette-locked,
so they cannot be the density reference until repainted to ramps).
Programmatic test cards (`gen_textures.py`, labelled test): same world-space
pattern authored natively per density — stone course 0.25 m / block 0.5 m,
wood plank 0.25 m, paving slab 1 m, 5–7 colours per card, tile = 2 m
(64/128/256 px at 32/64/128 px/m). Three exact-density stations
(4×3×3 m block front/side/top panels + paving + 1 m crate + 1.7 m capsule),
iso yaw 45°, pitch −30° and −35.264°, ortho size 12, 2340×1080 (19.5:9),
day + night, Nearest vs Nearest-mipmap, plus 8-frame pan in 1-screen-px
steps per filter for shimmer. Real Blazium renderer under Xvfb
(OpenGL 4.5 Compatibility, Mesa llvmpipe — desktop software GL, not device).

## Numbers

Screen texel size at ortho 12 / 1080 vertical (90 screen px/m):
32 px/m → **2.81 px/texel**, 64 → **1.41**, 128 → **0.70 (sub-pixel)**.
Ortho 10: 3.38/1.69/0.84. Ortho 14: 2.41/1.21/0.60. 64 stays >1 px/texel
across the whole 10–14 zoom band; 128 is sub-pixel everywhere in it.

Visual (100% crops, `analysis/contact_nearest_top_mipmap_bottom_32_64_128.png`):
- **32**: deliberate chunky texels, but 1 texel = 3.1 cm — speckle/moss become
  blobs, wood grain sparse/thick, no budget for signs/small detail. Retro read.
- **64**: stone courses, mortar, speckle, plank grain + knots all read at
  gameplay zoom; texel grain still visibly pixel. Day and night both hold.
- **128**: cleaner/finer, but pixel identity mostly gone at ortho 12 — reads
  smooth low-poly/painted; thin grain aliases. 4× the memory of 64 for the
  same coverage, buying detail the screen cannot show.
- Pitch −30 vs −35.264: same ranking; −30 shows slightly less top face.

Sampling (still, p−35.264): Nearest vs Nearest-mipmap differ on only
**1.12% of px** (mean abs diff 0.49) — mipmaps cost nothing up close at
ortho 12 (texel ≈1.4 px, mip 0) and engage on grazing ground/top faces and
any zoom-out. Shimmer, translation-compensated residual after 7-screen-px pan
(`analysis/shimmer_compensated.json`): px changed >12 — Nearest
2.86/4.13/**5.33%** vs mipmap 2.86/4.37/**4.82%** at 32/64/128; mean diff at
128 drops 4.24→2.95 (−30%). Plain Nearest has no distance safety net;
mipmap is identical-or-better in every measured case.

ASTC offline (astcenc -thorough, 256 px cards, `analysis/metrics.json`):
4×4 mean err ≤0.02, max ≤5, colours 7→21 (stone) / 6→43 (wood) — off-palette
edge colours exist but are sub-visible; 6×6 max err 13–20, colours →113–177;
8×8 max err 39, 0.2–0.4% px err>12. Hence ASTC only where area is large and
palette purity is not the point; lossless where it is.

Memory with mips: 128² lossless 85 KB / ASTC4×4 21 KB; 256² 341/85 KB;
512² 1365/341 KB; 1024² 5460/1365 KB.

Import traps found in Blazium 0.9.149 defaults: `mipmaps/generate=false`,
`compress/mode=0`, `detect_3d/compress_to=1` (VRAM) — i.e. defaults ship
no-mipmap lossless and Detect-3D can silently flip compression. The import
preset (41 §7.3) must set mipmaps ON + per-class compression explicitly and
be validator-checked in `.import`. Also `BaseMaterial3D.TEXTURE_REPEAT_ENABLED`
named constant/type does not parse in this build's GDScript; integer `1` works.

## PASS / FAIL / NOT RUN

- Density comparison at both pitches, day+night, phone res: **PASS** (22 captures).
- Nearest vs Nearest-mipmap + pan shimmer metric: **PASS** (mipmap ≥ nearest).
- ASTC error/memory (offline astcenc): **PASS** for tiling-class decision.
- In-engine Android ASTC/ETC2 import + on-device (POCO) look/FPS: **NOT RUN**.
- Far zoom-out (ortho >14) / long street grazing shimmer: **NOT RUN**
  (mipmap recommendation extrapolates from grazing-face + 128 evidence).
- Well/stairs v3 textures at locked density beside reference: **NOT RUN**
  (read-only this ticket; they need palette repaint + UV density check in P0-KIT-01).
- Independent QC + Neonyne look verdict: **NOT RUN** (maker report only).

## Reproduce

```
python3 gen_textures.py
(historical, outside repo) tools/blazium (machine-local)/blazium --headless --path project --import
# set mipmaps/generate=true in project/textures/*.import, re-import
xvfb-run -a (historical, outside repo) tools/blazium (machine-local)/blazium --path project \
  --resolution 2340x1080 -- --outdir=$PWD/captures
python3 analyze.py
```

Files: `captures/` (22 PNG), `analysis/` (contact sheet, 2× crops,
metrics.json, shimmer_compensated.json, ASTC decoded samples),
`project/` (isolated test project), `gen_textures.py`, `analyze.py`.
