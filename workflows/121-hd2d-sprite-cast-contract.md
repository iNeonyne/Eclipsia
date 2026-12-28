# 121 — HD-2D Sprite Cast Contract

> Locks: BOUNDARIES D1–D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: sprite cast production contract — anchoring, directions, state sets, damage variants, shard layering, sorting, atlas/overdraw, NPC/enemy spec, validator. Precedence/tool status: BOUNDARIES.
> Gates: NOT RUN until run; owner = this file; unblock = named evidence in body.

## 0. Verdict
One contract every cast sprite is produced and validated against,
so Elyra, NPCs, enemies and bosses share scale, anchoring,
direction language and sorting — and a batch can be machine-checked
before anyone argues about taste. Cleanup route = 120; this file
defines the target the cleanup must hit.

## 1. Cell, anchoring, feet origin
- Elyra + named/background NPC cell **256×384** exactly. Visible
  body ≈300–368 px tall inside the cell; ≥4 px transparent padding
  on left/right/top (validator FAIL on edge contact).
- **Feet origin (pivot) = (128, 368)** in cell pixels (x centre,
  y 16 px above cell bottom): sole contact line y=368 ±4 px,
  horizontal centre of feet x=128 ±16 px. In world, the pivot sits
  on the ground point; sprite height in world = 384/128 = 3.0 m
  cell, body ≈2.3–2.9 m at 128 px/m — scale is set by the cell,
  never by per-frame bounding-box normalisation (foot-slide/bob).
- Billboard: Y-billboard (upright, faces camera azimuth) at locked
  ortho yaw 45° pitch −35.264°; no pitch billboard (cast must not
  lean back). Grounding = contact shadow blob at pivot (01/24),
  not baked into the sprite.
- Every direction/frame of a character shares cell, pivot,
  baseline and head height (±2 px, 120 M2–M5). Cloak/scarf/halo
  overhang stays inside cell padding; weapons/shards that exceed
  the cell are separate sprites (§5), never a bigger body cell.

## 2. Direction mapping — 8 guaranteed, 16 stretch
Guaranteed set, fixed order: `s se e ne n nw w sw` (screen-facing
compass at yaw 45°: `s` = toward camera/down-screen). Facing angle
θ (world, from +X axis) maps to the nearest of 8 sectors of 45°;
sector boundaries at ±22.5°. Movement 4.5 m/s is continuous —
direction art quantises, movement does not. Turn hysteresis:
keep current direction until facing crosses boundary +5°, so
diagonal running does not flicker between two sprites.
- Cardinals approved before diagonals; diagonals carry most iso
  screen time and get hero attention; back (`n`) must still name
  the character (hair/cloak/scarf/posture).
- **16 stretch:** insert `sse ese ene nne nnw wnw wsw ssw`
  (22.5° sectors, hysteresis +3°). Stretch only if the 8-dir set
  is complete and validated first; a partial 16 set (some states
  16, others 8) is forbidden — state set × direction count is
  uniform per character. Validator `--directions 16` enforces it.
- Mirroring: `e↔w`, `ne↔nw`, `se↔sw` (and 16-dir equivalents)
  only if the asymmetry log (scarf side, parting, weapon hand,
  damage side) is preserved on separate layers or Neonyne accepts
  the flip (120 §6.2). Mirrored files record `mirror_of` in the
  manifest; they still count as that direction for completeness.
- Light direction identical in every direction (top, slightly
  camera-side); mirroring must not move a highlight.

## 3. State sets per tier [Proposal frame counts]
Frames are per direction unless noted. Idle/walk loops must
register foot contact + head height (no jitter).

| Tier | States (frames/dir) | Directions |
|---|---|---|
| Elyra | idle 4, walk 6, run 6, attack-light 5, attack-heavy 6, cast/form-swap 6, hurt 2, death/down 4 (s only + fade), interact 3 (s/se/sw), talk/portrait = 67 separate | 8 guaranteed, 16 stretch |
| Named NPC | idle 4, walk 6, talk 3 (s/se/sw), work/routine 4 (authored dirs), hurt/flee 2 if combat-adjacent | 8 |
| Background NPC | idle 2, walk 4 | 8 (mirrored pairs allowed) |
| Standard enemy | idle 4, walk/chase 6, attack 5 (telegraph pose held ≥0.45 s is timing, not frames), hurt 2, death 4 | 8 |
| Small enemy | idle 2, move 4, attack 4, hurt 1, death 3 | 8 |
| Elite (110) | standard set + 1 modifier tell state (armour/shield/summon pose 3) | 8 |
| Boss (18) | idle 6, move 6, attack A/B/C 6 each, phase-transition 6, hurt 2, death 8; phase 66/33 variants = damage set (§4), not a second full set | 8 (16 only if arena camera demands) |

No state ships with fewer directions than its tier row. Missing
state = missing content, not a fallback to `s` from all angles.

## 4. Damage-state variants (LOCKED)
- Full health: human, **skin hands** visible. Damaged: **robotic
  parts showing** — D1 (scuffed, one robotic hand/forearm,
  cracked ear unit) and D2 (both arms robotic, chest/leg plating,
  halo flicker layer separate). Damage side is logged asymmetry;
  never mixed by accident, never mirrored away.
- Elyra damage set = idle/walk/hurt at D1 and D2 (8-dir); attack
  states reuse full-health art + D-layer overlays where the
  silhouette allows, else authored. Shard count stays exactly 12
  in every damage state (§5).
- Enemies/bosses: damage variant = cracked/corruption-spread
  overlay set at ≤50% and ≤25% HP (boss phases 66/33, 18), same
  cell/pivot/directions as base; purple corruption only where
  authored (73), never navy/blue.
- Hurt flash (white/red tint ≤0.1 s) is a shader/material state,
  not sprite variants. RED is reserved for telegraphs/danger —
  damage variants must not read as telegraphs.

## 5. Shard layering & anchors (LOCKED: 12, separate layer)
- **12 white crystal shards, separate 2D sprites, never baked**
  into body/cloak/weapon. Each shard: own pivot at shard centre,
  white family only (no purple/blue tint drift), clean points.
- Anchor table per direction: 12 anchor offsets (x,y in cell px,
  relative to feet origin) + depth class (behind body / beside /
  front) + scale per shard, authored for `s`, derived by mirror
  for `se/sw`, `e/w`, `ne/nw`, authored for `n` (shards mostly
  behind silhouette). 16-dir stretch interpolates anchors between
  neighbouring 8-dir tables; depth class flips only at `e/w`.
- Layer order within character: behind-shards → body → front-shards
  → glow/aura (separate blended layer). Form assembly/choreography
  = 70; this file owns anchors/depth/count only.
- Countability: where 70 requires it, all 12 countable in capture;
  validator checks shard file set = 12 (`--expect-shards 12`).

## 6. Sorting vs town, roofs, telegraphs
- Cast sorting key = feet-origin world position projected on the
  camera ground axis (depth increases away from camera at yaw
  45°). Sort cast against props/NPCs/enemies by that key only —
  never by sprite centre or head height. Alpha-scissor body
  material preferred (52) so depth test, not transparency sort,
  resolves most overlaps; blended layers (glow, veil) sort after
  all scissor cast in the same depth band.
- Town geometry occludes cast by real depth (buildings in front
  hide feet). Roofs: interior/roof-fade = 43; when a roof fades,
  cast inside renders above floor, below remaining roof edge —
  no cast sprite may pop through an unfaded roof.
- RED telegraphs render on the ground plane **under** cast feet
  (decal/ground layer) but must never be hidden by cast shadow
  blobs or fog (102/108): telegraph layer draws after ground +
  shadow, before cast bodies, depth-test against terrain only.
  Floating combat text (106) draws above cast, never covering a
  telegraph's edge.
- Sanctuary white glow / shard glow = blended, additive-capped,
  behind front-shards; glow never whites-out a RED telegraph.

## 7. Overdraw & atlas packing
- One 256×384 RGBA frame = 393,216 B uncompressed; a full Elyra
  8-dir idle+walk set (80 frames) ≈31 MB raw — atlases and import
  compression are mandatory (41 owns import settings/budgets).
- Pack per character × state group into ≤2048×2048 atlases
  (spritepacker installed), 4 px padding + 2 px alpha dilation
  (120 §5) between frames, no rotation for cast frames (pivot
  maths), trim only with recorded pivot offset. Honest packing:
  at 264×392 pitch (256×384 cell + 4 px padding each side) a
  2048² atlas holds ⌊2048/264⌋×⌊2048/392⌋ = 7×5 = **35 frames**
  (1848×1960 used; the remainder does not fit another row/column).
  An 80-frame set therefore needs ⌈80/35⌉ = **3 atlases** at
  2048² — or a larger atlas only if 41/device proof allows
  (4096×2048 at the same pitch holds 15×5 = 75, still not 80);
  record actuals in manifest.
- Overdraw budget [Proposal]: ≤12 full cast sprites on screen in
  worst view (≤6 enemies Canon + Elyra + NPCs), each ≤1.3× its
  opaque area in blended pixels (glow capped); scissor bodies do
  not count as blended overdraw. Measure in profiler (52/08).
- Mipmaps per 04/41 sampling decision; alpha coverage must not
  collapse at 50%/25% screen size (120 §8). pngquant never on
  cast sprites; oxipng lossless only for repo copies.

## 8. NPC/enemy sprite spec & cleanup cost tiers
Cleanup route/cost = 120 tracks; cost tier = frames × directions
× hand-fix expectation, recorded per batch in the manifest.

| Tier | Cell | Dirs | Frames total (base set) | Cleanup track / cost |
|---|---|---|---|---|
| Elyra | 256×384 | 8 (16 stretch) | ~360 (8-dir, §3+damage) | Track A, XL — identity-critical, validator + Neonyne verdict |
| Named NPC | 256×384 | 8 | ~120 | Track A, L |
| Background NPC | 256×384 (body may be shorter in cell) | 8 | ~48 | Track A, M; mirror pairs halve authored cost |
| Standard enemy | 256×384 | 8 | ~168 | Track A, L; Track B only if medium chosen pixel (04/30) |
| Small enemy | 192×288 | 8 | ~112 | Track A/B by medium, M |
| Elite | 256×384 | 8 | standard +24 | M incremental over base enemy |
| Boss | 384×512 (large) / 512×640 (huge, authored exception) | 8 | ~300 | Track A, XL |
| Shard set | 64×96 per shard | n/a (anchors §5) | 12 + form poses (70) | Track A, S |

Same scale family: NPC/enemy bodies register to Elyra's landmark
grid/baseline beside her in line-up capture (120 C2); a smaller
cell (small enemy/boss) scales by cell ratio, pivot rule identical
(feet origin = centre-x, 16 px × cell-height/384 above bottom).
Anti-clone: NPCs differ in ≥3 of body mass/head silhouette/costume
outline/value pattern/posture-prop (31); recolour is not a variant
(110). No navy/blue outfit mass on any tier.

## 9. Validator spec — `tools/studio/sprite_validator.py`
PIL-only, no network. Usage:
`python3 tools/studio/sprite_validator.py [--tier elyra|npc|enemy|small|boss|shard] [--directions 8|16 | --no-directions] [--expect-shards 12] [--size WxH] [--json] <png-or-dir>...`
Checks (FAIL blocks handoff, WARN = maker fixes or records waiver):
1. Cell size exact for tier (Elyra/NPC/enemy 256×384 default).
2. Alpha present; opaque fraction 5–85%; semi-transparent share
   ≤3% PASS / >5% FAIL (Track A edge, 120 M8); bbox padding ≥2 px
   (FAIL on edge contact); transparent corners.
3. Feet origin: bbox bottom within pivot band (§1); feet centre =
   alpha-weighted centroid x of the bottom band (bottom 32 px of
   the bbox, scaled by cell height — cloak/weapon overhang above
   the feet does not skew it), within ±40 px of cell centre
   (WARN beyond ±24; §1 design target remains ±16).
4. Identity colours: **navy pixels FAIL on every tier; saturated
   blue mass FAIL for Elyra, WARN other tiers** (thresholds in
   script header); Elyra white/purple/red presence reported
   (WARN if absent — back view legitimately hides eyes).
5. Direction completeness: filename direction tokens
   (`_s_`, `_se_`, … 16-dir tokens) grouped per character/state;
   missing direction = FAIL. Duplicate frame hashes = WARN.
   Single-file / partial-set checks use `--no-directions`, which
   skips direction completeness only (all per-file checks still
   run); a batch handoff must run without it.
6. Shard set: `--expect-shards 12` counts shard/crystal files,
   exactly 12, white-family dominant, no navy.
Exit 0 = no FAIL, 1 = FAIL present, 2 = usage/IO error. JSON mode
emits per-file metrics for the batch manifest (41/120 §9).
Validator is code: independent code QC before it gates a batch;
it never overrides Neonyne's look verdict.

## 10. Gates (NOT RUN)
- SC1 Elyra 8-dir idle+walk validated (validator PASS, anchors/
  sorting capture in Briarford, 12 shards countable) + Neonyne
  look verdict. Owner: 121 maker. NOT RUN.
- SC2 NPC/enemy line-up at true scale vs Elyra/door/well, anti-clone
  ≥3 differences, damage variants D1/D2 + boss phase set present.
  Owner: 121 maker + 31 checker. NOT RUN.
- SC3 Atlas/overdraw budgets (§7) measured in profiler worst view;
  validator itself independently code-QC'd. Owner: 121 maker,
  checker ≠ maker. NOT RUN.
