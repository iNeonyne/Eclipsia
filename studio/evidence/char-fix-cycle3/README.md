# CHAR fix cycle3 — cast x6 + mobs x3 — CANDIDATES ONLY

Fix pass on cycle3 characters (independent QC 82: palette 74 FAIL,
proportion 76 FAIL, 48px 78 FAIL). Method: image-gen (3 sheets,
Elyra variant3 open-gap 150px as proportion/style reference only) +
hand cleanup (chroma key magenta cast / green mobs, slice, scale,
Cainos palette-lock, binary alpha, quantize 52–54 colours).
Scripts cleanup/QC/sheet only, no script-drawn art.
Raw sheets `raw/`, scripts+census `work/`.

## What changed vs cycle3
- Palette: saturated red dress → muted rust; teal merchant coat →
  olive/brown; blue-grey guard armour → warm grey-brown; skin/cream
  highlights capped L≤185 (was p95 L192–221); all neutrals warm.
  Census all 9: saturated-red px 0, blue-grey 0, teal 0, pure
  black 0, pure white 0, binary alpha PASS, outline `#311512`
  present 258–1,182 px/sprite.
- Proportion: adults 150px native, heads ~3.1–3.6 incl. hair/hat/
  helm (visual landmark measure, head ≈42–48px of 150), child
  105px ~2.9 heads, guard 168 incl. spear, elder 160 incl. staff.
  Was ~4 heads mixed chibi/tall-anime. FLAG: Elyra ref at true
  150px reads slimmer/smaller-headed than cast now — family match
  is closer in height, head-size gap reversed; user/QC to judge.
- Mob shape language (silhouette-first, all front 3/4, crawler no
  longer side profile): 7 Remnant = tall inverted triangle
  (wide horned mantle → point, pale mask, violet chest crystal),
  190px, Lmean 69.8 (was 52); 8 husk = hunched teardrop, long
  pale-claw arms to ground, back crystals, 140px, Lmean 76.6;
  9 crawler = low wide diamond, front-facing jaw/eyes, crystal
  spine, 112x96, Lmean 79.6. Pale face/claw/jaw + violet crystal
  accents keep 48px read (see numbered sheet).

## 9-element numbers (maker measured, independent QC owed)
1 Perspective: high top-down 3/4 front all 9, feet baseline,
  no side profile (crawler fixed). Front-face ratio n/a sprites.
2 Resolution: adults 150px @720p, child 105, Remnant 190, husk
  140, crawler 96 tall; proof native 2x + 150/96/64/48 nearest.
3 Colour: Cainos-family lock — grass `#72751B`/stone `#878579`
  proof grounds, outline `#311512`, wood/brown `#5A3B27` family,
  olive/rust/warm-grey cloth, Lmean 69.8–109.4, Lp95 ≤185,
  sat-red/blue-grey/teal/black/white px = 0 all 9. Extension
  hues (skin, rust, violet crystal) value/sat-capped, not exact
  Cainos hex per pixel — honest limit.
4 Proportions: ~3.1–3.6 heads adults (target Elyra ~3.5),
  child 2.9, Remnant 1.27x adult height, crawler wider than tall.
5 Light/shadow: one warm top light batch-wide; no baked shadow
  in sprite (contact shadow = engine layer, owed); shadow hex
  lock `#311512` in outline/darks, no grey/black shadow.
6 Texture: painterly micro-variation kept, 52–54 colours/sprite
  (cycle3 47–56), detail clusters read at 96px, faces at 64px.
7 Line: 1px-class dark warm-brown outline at game size,
  `#311512` snapped darks, no pure black.
8 Post: nearest/no-filter proof, no grade/bloom; device look
  NOT RUN.
9 Review: numbered sheet native 2x + 150/96/64/48 on grass/stone,
  Elyra true 150px, greyscale sheet, PRIVATE beside-Cainos proof
  (scene/props/trees) in this folder only — raw store pixels,
  DO NOT COMMIT. Repo evidence copy has no raw Cainos pixels.
  Independent QC + user look verdict NOT RUN/owed.

## Files
1_innkeeper 59x150 · 2_merchant 70x150 · 3_guard 74x168 ·
4_elder 89x160 · 5_child 46x105 · 6_smith 88x150 ·
7_remnant_boss 92x190 · 8_corruption_husk 96x140 ·
9_shard_crawler 112x96 · numbered_char_fix_cycle3.png ·
numbered_greyscale.png · PRIVATE_beside_cainos_DO_NOT_COMMIT.png

NOT integrated, NOT final, no 8-dir/animation. Chapter 1 NOT
READY, Gate 1A 0/18, strictly-final art 0.
