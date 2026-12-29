# Elyra chibi — layers FIXED (2026-12-29)

Candidate only, not final, Gate 1A 0/18, user look verdict owed.
Source: `elyra-chibi-scarf-cape-layers-2026-12-29` (kept as variant).
Regenerate: `~/workspace/tools/cut-tools/venv/bin/python make_fixed_layers.py`

## Fixes applied (review list)
1. **NE shard**: detached 217px component removed from body, merged
   into cape (net cape +51px; 166px already overlapped painted-under).
   OpenCV connected components, all 8 dirs checked; only NE had one.
   Independent QC verified: all bodies single-component.
2. **Scarf tail continuity**: S/N tails added, NE/NW extended;
   every direction tail now reaches y98-101 (was S/N none, NE/NW y81).
   Drawn tapered purple tails — procedural, not hand-painted.
3. **Halo alpha/anchor**: binary alpha (thr80, semi 2211 -> 0),
   bbox centre aligned x=53.5-54.0 every dir (shifts S0 SE+4 E+2 NE+5 N+2
   NW-5 W-2 SW-4; was 6-9px mirror pop). Diamond still purple.
4. **Feet/anim blur**: animation regenerated integer translations only
   (no resampling/squash): semi-transparent px idle/walk/run = 0/0/0
   (was 22883/50768/66617), feet max y = 157 pivot, never below
   (was walk 159 / run 161). Body dy <= 0.
5. **Manifest**: pixel counts recounted post-fix per layer/dir
   (opaque/semi/bbox), anim offsets + feet/semi recorded.
6. **Cape construction**: NE shard fixed; front split panels vs back
   panel construction difference remains (source art), spring anchors
   unchanged — not faked. Painted-under still procedural.

## Files (cell 108x162, pivot (54,157), transparent, binary alpha)
- `elyra_chibi_{body,scarf,cape,halo,composite}_8dir_108x162.png` + `cells_*/`
- `layers/` S stack 0 shadow 1 dash 2 halo 3 cape 4 body 5 scarf
  (shadow/dash keep intended semi alpha; weapon/VFX excluded)
- Anim sheets are body-composite only; shadow is a separate engine layer
- `anim/` idle12/walk6/run8 all-8dir sheets + S sheets + S GIFs
- `manifest.json`, `numbered_proof_fixed_layers.png`
  (1 body 2 scarf 3 cape 4 halo 5 composite 6 S run; red = baseline)
- `sam_test.json` + `sam_smoke_proof.png` (MobileSAM smoke, see below)

## Tools installed (free)
- OpenCV 5.1.0 headless installed in venv; MobileSAM repo checkout
  (Apache-2.0, vit_t weights 39MB, imported via sys.path in sam_smoke.py,
  sha256 `6dbb9052...`) + torch CPU + timm, venv
  `~/workspace/tools/cut-tools/venv`, repo `~/workspace/tools/cut-tools/MobileSAM`.
- SAM smoke on S composite (box+point prompts): cape IoU 0.484,
  scarf IoU 0.472 vs fixed layers — SAM merges black cape/dress/gloves
  at game size, so masks were NOT used to overwrite layers; OpenCV
  deterministic fixes applied instead. SAM useful later on larger
  source art / whole-character cuts, not black-on-black parts at 108px.

## Honest flaws / NOT RUN
- Body anim still whole-sprite integer bob/sway, no limb stride/cloth
  redraw; cape/scarf/halo lag is baked integer offsets, engine spring
  NOT RUN. Scarf tails drawn, cape construction varies by direction,
  halo diamond purple, proportions ~3 heads, gold detail dissolves.
- NOT RUN: Unity import/arena, device/FPS/touch/playtest, user verdict.
