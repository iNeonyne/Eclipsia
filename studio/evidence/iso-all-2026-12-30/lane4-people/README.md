# Lane 4 PEOPLE — QC68 fix pass (CANDIDATE)

**Candidate only. Strictly-final art 0. Gate 1A 0/18. Chapter 1 NOT READY.
Keyframe NOT locked — user look verdict owed (final over QC). Independent
re-QC NOT RUN — no self-QC score. Device/FPS/touch/integration NOT RUN.
No commit/push/spend. No raw Cainos used. Edited ONLY lane4-people.**

Fixes `qc/QC-lane3-4.md` Lane 4 68/100, style-fit 71 FAIL. Pre-fix Elyra kept
as variant in `variant_pre_qc68/` (not deleted).

## Method
Image-gen only for art: 4 new sheets in `raw_fix/` (Elyra idle+walk SE/E;
Elyra walk S/NE/N; Elyra combat+breath/talk; Millow N + cast work A ×3),
identity/style-referenced from kept cast sheet. Kept good cast/townsfolk
idle/work art unchanged except palette-lock + stray-fragment cleanup.
Scripts (`fix.py`) cleanup/proof only: magenta chroma-key, downscale 48px
family (cell-centre placement, no bbox jitter), palette-lock, outline
#4F2913, mirror+re-shade SW/W/NW, anchors/collision/occlusion, proofs, MP4s.
No procedural/handmade pictorial art.

## What changed vs QC68
- **Elyra regen to locks** (keyframe candidate + idle 8-dir + walk 8-dir ×6 +
  combat 6 + breath/talk): broken segmented gold halo (separate arc segments,
  no solid ring/bead in idle/walk), NO cape, NO centre cloth panel front/back,
  exactly 3 short blue spine cores back-view only (N/NE/NW, none front),
  crimson eyes readable S/SE (2px at 1x, clear at 2x), black gloves with gold
  trim readable, adult tall proportion (56px incl. halo, long legs, head ~1/5),
  muted charcoal-plum dress — purple only as scarf + petal-skirt lining,
  layered petal skirt with legs visible, subtle robo elbow/knee joints,
  no idle floating crystals. Combat honours A-114: one crystal blade, shards
  only in `slash_strike`.
- **Walk**: SE f6 stays SE (no back-view/cape pop); E row is true side profile
  all 6 frames incl. f6; opposite stride + arm swing visible SE and E
  (black gloves swing clear of skirt, legs scissor). Frame diffs in
  `anchors.json` (SE 7.9–11.7, E 5.2–10.3; no identity-pop spike pattern).
- **Missing cells filled**: Millow N (back view, brass ear discs/teal scarf/
  tool belt — correct identity, 8-dir now complete) and work A for
  Maren (staff tending), Alba (dough + basket), Millow (clockwork repair).
  Cast routine now A+B for all 5. 4 old REJECTED wrong-identity cells kept
  flagged, not shipped.
- **Palette lock**: every usable sprite ≤19 colours (avg 15.2; was 18–57,
  avg ~25, 173/196 over 20). 16-colour median-cut + outline #4F2913 +
  strict accent restore (crimson/blue/gold/glove-black).
- **Anchors/collision/occlusion** (`anchors.json`): feet anchor (32,58) idle /
  (48,58) combat / (40,58) work, Y-sort at feet; per-person collision
  footprint diamond at feet for all 14 people (radius 7 child – 11 smith/Ford,
  narrower than sprite, props non-colliding); occlusion rule — tall occluder
  (house/stall/tree/well) fades to alpha 0.55 while person Y-sort is behind
  it, Elyra never fully hidden, flat ground never fades. Soft warm-brown
  shadow ellipse (was oversized solid diamond). Work-inset stray fragments
  (baker/smith) cleaned; inset anchor-aligned in walk proofs.
- **Coverage**: 196 usable sprites + 4 rejected flagged (`manifest.json`).

## Proofs
- `proof_insitu_day_1280x720.png` / `proof_insitu_night_1280x720.png` — all 14
  people beside house door/lane at 2x; night grades ground/house, actors
  tinted so faces stay readable, warm pools at door/keeper, never black.
- `proof_numbered_1280x720.png`, `sheet_elyra.png`, `sheet_cast.png`
  (incl. Millow N + work A row), `sheet_townsfolk.png`.
- `proof_occlusion_1280x720.png` — Elyra behind house: hidden vs occluder
  fade 0.55 readable.
- `walk_elyra_day.mp4` + `walk_elyra_night.mp4` (1280×720, 24f, 8fps,
  ffprobe-verified) + GIFs + `walk_frames_day/night/`: SE walk ×2 cycles
  then E profile ×2, routine work A/B inset. Legacy
  `walk_elyra_opposite_stride.mp4/.gif` = day proof.

## Honest remaining defects
- Elyra is slim (19–25px wide vs Alba 29 / Maren 40 incl. staff): taller than
  cast but reads slight beside them in-situ; scale/proportion verdict owed.
- SE walk is three-quarter/profile-leaning rather than strongly SE; SE f5
  face/eye is hair-covered for one frame (body direction/stride hold, no cape).
- Spine cores at 1x read as 2–3 short blue segments with small gaps — count
  is clearest at 2x; independent QC must confirm it does not read as a stripe.
- Combat + breath/talk sheet drift: bigger head, halo nearer a ring with a
  small top cross, dress shorter — idle/walk keyframe design is the reference,
  combat set needs regen from locked keyframe if user locks it.
- S/NE/N walk arm swing weaker than SE/E; SW/W/NW are mirror+re-shade
  (scarf/halo side flips). Townsfolk/cast still have no walk cycles.
- Known kept-art defects unchanged: Nia elf ear + small scale, smith work B
  baked anvil, keeper baked glow / N lantern hidden, baker work B floating
  dough, child toy sword reads metal, farmer work A apron gain.
- Downscale softness remains (LANCZOS + quantize); no beside-Cainos proof,
  no Laigter normals, occlusion/collision engine implementation NOT RUN.
- Nothing is 100% done: independent re-QC (≥75, style-fit blocker),
  integration, device proof and user look verdict all owed. Do not lock
  keyframe or expand sets before user verdict.
