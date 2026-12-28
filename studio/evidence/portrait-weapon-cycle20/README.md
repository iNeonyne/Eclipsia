# Elyra portraits + dual crystal daggers — cycle20 CANDIDATE

**Status: CANDIDATE only. Neonyne look/identity verdict NOT RUN. Nothing
integrated/final.** No git/commit/push, `workflows/` untouched, no `game/` writes.
Rebuild: `python3 build_cycle20.py` (writes only this folder).

Sources (read-only): cycle18 colour-graded portraits
(`elyra-merge-cycle18/candidates/portraits`, D25 identity, D17 halo arc) and
cycle15 dual-dagger weapon layers (`elyra-final-cycle15/weapon-dual`, D26).
This cycle does not redraw identity; it production-structures both lanes and
fixes the structural limits recorded in cycle16/cycle15.

## Portraits — android-flat → human, decoupled layers

`contact_sheet_portraits_cycle20.png` — **look at this.**
`portraits/expression_arc_android-to-human.gif` — arc preview.

- 8 expressions in humanity order: 01 cold-android (flat stare, ring irises,
  H0 full halo) → 02 curious (H1) → 03 gentle (H2) → 04 hurt (H2/H3) →
  05 determined (H3) → 06 wonder (H3) → 07 grief (H3/H4) → 08 human-smile
  (H4 broken/gone, blush, no ring irises). Halo damage monotonic (D17).
- **Transparent base + separate halo layer** per expression
  (`portraits/base/`, `portraits/halo-layer/`), 512×720 dialogue canvas.
  Fixes cycle16 limits: baked dark background removed (edge flood + enclosed
  halo-ring interior cleared), hair no longer clips frame edges (0.86 scale,
  margin restored), oversized scarf mass cropped to a bust band, neck/chin
  inside frame. Composites in `portraits/composite/`, runtime 256×360 in
  `portraits/runtime256/`.
- **Canonical halo layers H0–H4** (`portraits/halo-canonical/`) extracted from
  the neutral strip, so any expression can be composited at any humanity
  stage — expression and story stage are now independent axes. Swap proof on
  the contact sheet (cold face + H4, human smile + H0, gentle + H0/H4,
  wonder + H1 on checkerboard).
- Recomposite check: base+halo vs reframed source differs only at halo/hair
  hole-fill pixels (max 102 px/expression, `manifest.json`). Purple share of
  opaque pixels measured per expression in `manifest.json`.
- GIF crossfades are preview-only transitions, not production frames.

Known limits (look-verdict flags, inherited + new):
- Halo still thicker/more golden than thin D25 sprite halo; gold choker not
  in locked ref remains (cycle16 flags, unchanged — needs repaint decision).
- Gentle reads slightly smug; determined angry-adjacent (inherited).
- Canonical halo alignment on swapped faces is bbox-aligned, not hand-fitted;
  head-tilt expressions (curious/hurt) will need per-expression halo offsets
  in production. Assigned-stage halo layers are exact extractions.
- Alpha is flood-extracted from baked-bg art: 1px fringe stripped, but edge
  quality on light backgrounds is candidate-grade, not hand-matted.
- Pseudo-pixel generated source; no blink/talk micro-frames yet.

## Weapon — dual crystal daggers, per-dagger layer animation

`contact_sheet_weapon_cycle20.png` — **look at this.**
`weapon/attack_layer_loop.gif`, `weapon/ready_pulse_loop.gif`.

- **Per-dagger layers**: cycle15 combined weapon layer split into
  `weapon/dagger-a/` + `weapon/dagger-b/` for every frame (grip-assigned from
  cycle15 manifest anchors; f07 merged blades split by grip-distance
  partition, union exact). Enables rear-dagger-behind-body /
  front-dagger-in-front draw order and independent re-timing/glow per hand.
  Proposed order: trail → dagger-a → body → dagger-b → glow (verify a/b
  depth per pose in engine; not asserted here).
- **23-frame timeline**: 11 cycle15 keys + **12 new grip-pivot in-betweens**
  (2 between each same-pose key pair; dagger rotated about its hand grip and
  grip translated — no interpolation across pose cuts, where sliding would
  detach blades from hands). Trail layer fades through in-betweens
  (`weapon/trail/`); white crack-glow is its own layer (`weapon/glow/`,
  strength by hit frame). Combined layer also exported (`weapon/combined/`).
- **Timing**: existing 4-hit / 0.92 s chain preserved — key durations
  90/60/80/90/60/80/110/60/90/200 ms = 920 ms (`manifest.json`); ready is a
  hold. In-betweens subdivide key durations in engine.
- **Ready combat sway + crack-glow pulse**: 8-frame loop
  (`weapon/ready-pulse/`, ±2° grip-pivot sway, glow 0.45→1.0), daggers only.
- **Idle = empty layer** (`weapon/elyra_idle_weapon-layer_EMPTY_512x768.png`,
  0 opaque px; D24 no floating crystals). Sword/Scythe remain paused.
- Checks (`manifest.json`): 0 purple px, 0 gold/metal px across all 23 weapon
  frames; bright crack px counted per frame; 2 dagger components per key
  except f07 merged (1, partitioned). Crystal stays white/pale-ice.

Known limits:
- Single 3/4-front direction (inherited); no 8-dir weapon set yet.
- Body poses are cycle15 keys (placeholder-remnant artefacts at waist/chest
  in hit1/hit3 inherited); GIFs use body silhouette backdrop so layer motion
  is judged without claiming a clean body. In-engine assembly NOT RUN.
- In-betweens rotate the whole dagger rigidly about the grip; wrist/forearm
  follow-through is body-animation work, not weapon layer.
- Sprite validator not run on portraits (not sprite tier) or weapon-only
  layers (identity tier N/A, as cycle15); own layer metrics in manifest.
  Independent code QC of builder NOT RUN (maker checks only).

## Next (after look verdict)
Pick portrait framing/halo thickness; hand-fit canonical halo offsets per
expression; blink/talk frames; 8-dir dagger derivation from idle/walk hand
anchors; in-engine layer-order + timing assembly capture.

Framing flag: the 512×720 crop reduces the purple scarf to a bottom band
(measured purple 1.2–2.2% of opaque px, strict purple mask in builder) —
face readability is maximal, scarf identity is minimal. If Neonyne wants
shoulders/scarf in dialogue, re-crop taller from the same layered sources;
no repaint needed.
