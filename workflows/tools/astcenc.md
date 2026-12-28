# astcenc — Playbook (Eclipsia)

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> Context: **3D isometric, pixel-texture, mobile-only Android,
> Blazium 0.9.149 (Godot 4.8 line) / GDScript, agents headless.**
> Local record: `tools/APPS.md (machine-local record, wiped/not in repo)` (demote verdict).
> Texture import contract: playbook `41-asset-pipeline-import-validation.md` §7.3.

## Version / path / licence
- **astcenc 5.7.1** (Arm ASTC Encoder, AVX2 build),
  `tools/bin/astcenc (machine-local, wiped)` (3.9 MB, SHA-256 verified at
  install per APPS.md). **Apache-2.0.**
  Verified locally: `tools/bin/astcenc -help` →
  `astcenc v5.7.1, 64-bit avx2+popcnt+f16c`.
  Note: `--help` is **not** accepted; use `-help` / `-version`.
- Reference encoder for ASTC: all LDR linear/sRGB + HDR profiles,
  all 2D block sizes 4x4–12x12 (8.00–0.89 bpp), quality presets
  `-fastest`…`-exhaustive`, test mode with quality statistics.

## Eclipsia use
- **QA / budget checks only** (APPS.md demote): predict what ASTC
  block compression does to a pixel texture *before* committing an
  import mode — encode → decode → diff colours/error, per block size.
- Answer ticket questions with numbers: "256² atlas at ASTC 4x4 =
  8 bpp ≈ 64 KB (+mips ~85 KB) vs lossless RGBA8 256 KB (~341 KB
  mips); how many palette colours move, by how much?"
- Compare block sizes (4x4 vs 6x6 vs 8x8) and profiles (sRGB albedo
  vs linear data) on representative textures: palette atlas, tiling
  ground/wall, character atlas, alpha-cutout foliage.
- Sanity reference if engine VRAM import output ever looks wrong:
  independent encode/decode of the same source.

## When NOT to use
- **Not the production texture pipeline.** In-game textures go
  through Blazium VRAM import: project
  `rendering/textures/vram_compression/import_etc2_astc=true`,
  `import_s3tc_bptc=false` (mobile-only), per-texture compress mode,
  **reimport after enabling** (the classic false "we enabled ASTC"
  claim, playbook 41 §7.3). Hand-encoded `.astc` files are not
  imported as game textures; don't invent a side route.
- Not to decide by file size alone: ASTC is lossy block compression;
  on few-colour pixel art it invents colours and shifts palette
  values (Godot docs recommend Lossless for pixel art; playbook 41:
  lossless first for small palette/atlas, VRAM only for large
  tiling/character atlases with side-by-side proof).
- Not with HDR profiles (`-ch/-cH`): not all Android GPUs support
  ASTC HDR; Eclipsia textures are LDR. LDR profiles are mandatory
  on ASTC hardware, HDR is optional — stay LDR.
- Not `-normal` mode as a production normal pipeline: it repacks
  normals to two channels (RGB=X, A=Y) needing shader reconstruction
  the engine import doesn't do for you. QA curiosity only.
- Not as a PNG shrinker for repo/web (that's oxipng) and never as a
  substitute for fixing dimensions/atlas packing first.

## Step workflow
1. Ticket question stated as a decision: which texture class, which
   import mode is being considered, what error is acceptable.
2. Pick representative source PNGs (final size, final palette):
   small atlas, tiling texture, character atlas, cutout alpha.
3. Encode/decode round-trip per candidate block size with the
   **correct profile**: `-cs` sRGB for albedo/colour, `-cl` linear
   for data (normal/emissive-mask/roughness). Wrong profile =
   wrong error numbers.
4. Diff with PIL: colours before/after, pixels changed, max/mean
   channel error, alpha error on cutout edges. Record bpp + KB
   with/without mips (×~1.33).
5. Decide per texture **class** (not per whim): lossless vs VRAM
   ASTC (engine High Quality) vs ETC2, recorded in playbook 41 §7.3
   terms; then set engine import + reimport + capture in-scene.
6. Device proof still required for any VRAM/perf claim: astcenc
   numbers are predictions, status `NOT RUN` for device until measured.

Block-size quick table (128 bits/block): 4x4 = 8.00 bpp,
5x5 = 5.12, 6x6 = 3.56, 8x8 = 2.00, 10x10 = 1.28, 12x12 = 0.89.
Engine High Quality ASTC block choice must match the QA'd size —
QA at 4x4 proves nothing about shipping 8x8.

## Exact agent commands
```bash
cd <repo-root>  # historical command; tool NOT INSTALLED
tools/bin/astcenc -version
tools/bin/astcenc -help | head -n 40
# QA round-trip, sRGB albedo, 4x4, thorough (offline QA: quality > speed):
tools/bin/astcenc -cs tex_atlas_256.png /tmp/tex_4x4.astc 4x4 -thorough
tools/bin/astcenc -ds /tmp/tex_4x4.astc /tmp/tex_4x4_decoded.png
# Test mode: compress + decompress + quality stats in one step:
tools/bin/astcenc -ts tex_atlas_256.png /tmp/tex_6x6_decoded.png 6x6 -thorough
# Linear data texture (normal/mask): -cl / -tl, never -cs:
tools/bin/astcenc -tl tex_normal_256.png /tmp/n_4x4_decoded.png 4x4 -thorough
# Error diff (colours, changed px, max channel error):
python3 - <<'PY'
from PIL import Image; import sys
a=Image.open(sys.argv[1]).convert('RGBA'); b=Image.open(sys.argv[2]).convert('RGBA')
pa,pb=list(a.getdata()),list(b.getdata())
chg=sum(1 for x,y in zip(pa,pb) if x!=y)
err=max((max(abs(x[i]-y[i]) for i in range(4)) for x,y in zip(pa,pb)),default=0)
print(f"size={a.size} colours {len(set(pa))}->{len(set(pb))} changed={chg}/{len(pa)} maxerr={err}")
PY
tex_atlas_256.png /tmp/tex_4x4_decoded.png
```
Presets: `-fastest/-fast/-medium/-thorough/-exhaustive`
(or quality 0–100). QA decisions use `-thorough`; `-fast` numbers
understate achievable quality and must not lock a class decision.

## Gotchas / failure modes
- **Profile mismatch**: encoding sRGB albedo as `-cl` (or data as
  `-cs`) gives misleading error stats and wrong-looking decodes.
  Albedo = sRGB, data = linear, every time, recorded in the ticket.
- Alpha-cutout edges: block compression bleeds colour/alpha across
  the cutout boundary; check fringe at gameplay zoom, not just
  global error. Foliage/banner cards are the usual casualty.
- Palette shift is the pixel-art failure: mean error can look tiny
  while reserved colours (navy banner, crystal white, corruption
  purple) move. Diff must report worst-case + reserved-colour check.
- Mips: astcenc QA on base level only; mip levels blend 2^k blocks
  and bleed atlas neighbours. Padding/dilation (playbook 41 §4.3)
  still required; in-engine capture at distance is the real test.
- ETC2 vs ASTC: engine VRAM without High Quality = ETC2 on mobile,
  with High Quality = ASTC. QA'ing ASTC while shipping ETC2 (or the
  reverse) invalidates the decision. Name the exact engine mode.
- Detect-3D auto-switching import to VRAM Compressed must not
  silently override a lossless pixel-atlas decision (playbook 41).
- `.astc` outputs are QA artefacts: keep in scratch/ticket evidence,
  never commit as game textures, never hand-place in the project.

## QC checklist (PASS / FAIL / NOT RUN)
| Check | PASS | FAIL | NOT RUN |
|---|---|---|---|
| Decision + texture class stated | ticket names class/mode | generic "ASTC smaller" | no decision framed |
| Correct profile (`-cs` albedo / `-cl` data) | command recorded | profile swapped | command unknown |
| Block size = engine mode being decided | sizes match | QA 4x4, ship 8x8/ETC2 | engine mode unnamed |
| Diff: colours, changed px, max error, alpha edge | numbers in ticket | bytes-only claim | not diffed |
| Reserved palette colours checked | worst-case reported | mean-only, shift hidden | not checked |
| Engine import set + reimport + capture | `.import` + capture pass | enabled-not-reimported | **default: NOT RUN** |
| Device VRAM/FPS claim | measured on device | regression | **default: NOT RUN** |

## Verdict
~~**DEMOTE — QA/budget only.** Keep for encode/decode error evidence~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
behind per-class import decisions. Production compression is
Blazium VRAM import (ETC2/ASTC) or lossless, proven in-engine and
on device; astcenc output never ships.

## Sources
- https://developer.arm.com/documentation/102162/0430/About-Arm-ASTC-Encoder
- https://developer.arm.com/Tools and Software/ASTC Encoder
- https://docs.godotengine.org/en/4.0/tutorials/assets_pipeline/importing_images.html
- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (5.7.1 pin, demote verdict),
  `tools/bin/astcenc -help` (profiles/block sizes/presets verified
  2026-12-27), `workflows/41-asset-pipeline-import-validation.md` §7.3.
