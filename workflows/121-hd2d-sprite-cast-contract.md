# 121 — HD-2D Sprite Cast Contract

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: sprite cast production contract — anchoring, directions, state sets, damage variants, shard layering, sorting, atlas/overdraw, NPC/enemy spec, validator. Precedence: `studio/OPERATING-CONTRACT.md` §1 (7-step order); tool status: BOUNDARIES.
> Gates: NOT RUN (2026-12-28) until run; owner = 121 maker; unblock = named evidence in body.

## 0. Verdict
One contract every cast sprite is produced and validated against,
so Elyra, NPCs, enemies and bosses share scale, anchoring,
direction language and sorting — and a batch can be machine-checked
before anyone argues about taste. Cleanup route = 120; this file
defines the target the cleanup must hit.

## 1. Cell, anchoring, feet origin
- Elyra + named/background NPC cell **256×384** exactly. Visible
  Elyra body 300–364 px tall inside the cell (sole at y=368 and
  ≥4 px top padding cap height at 364; a 368 px body would touch
  the top edge). Padding left/right/top: ≥4 px design,
  validator WARN at 2–3 px, FAIL <2 px / edge contact (§9).
  NPC/enemy bodies may be shorter in the same cell (§8); the
  300–364 band is Elyra standing states (death/down excepted).
- **Feet origin (pivot) = (128, 368)** in cell pixels (x centre,
  y 16 px above cell bottom): sole contact line y=368 ±4 px,
  horizontal centre of feet x=128 ±16 px (design target;
  validator WARN beyond ±16, FAIL beyond ±40, §9). In world, the pivot sits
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
- Mirroring pairs: `e↔w`, `ne↔nw`, `se↔sw`; 16-dir adds
  `sse↔ssw`, `ese↔wsw`, `ene↔wnw`, `nne↔nnw`; `n`/`s` are never
  mirrored into existence. Mechanism (not a bare file copy):
  flip the **body layer only** about the cell centre-x (pivot
  x=128 stays fixed), then composite the logged asymmetries
  (scarf side, parting, weapon hand, DMG side) as **unmirrored
  authored overlays** on top, or record Neonyne's acceptance of
  the flip in the manifest (120 §6.2). A mirrored frame whose
  bytes equal its source is a copy, not a mirror — validator
  FAILs identical hashes across direction tokens (§9).
  Manifest records `mirror_of` + overlay list per mirrored file;
  mirrored directions count for completeness only with that record.
- Light direction identical in every direction (top, slightly
  camera-side); mirroring must not move a highlight — soft
  top/camera-side light or repaint the highlight after the flip.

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

**Direction rule + explicit subset exception.** Every state
ships the full direction set of its tier row (8, or 16 in the
stretch) **except** these named subsets, which are complete as
listed and are not missing directions: Elyra death/down = `s`
only; Elyra interact and named-NPC talk = `s/se/sw` (front arc;
stays `s/se/sw` even in the 16 stretch); named-NPC work/routine
= authored directions recorded in the manifest (≥1, subset of
the tier set). Enemy/boss death is **not** a subset — full set.
Conditional states (named hurt/flee if combat-adjacent) are
declared in the manifest; absence of a declared-absent state is
not a direction failure. Any other short set = missing content,
not a fallback to `s` from all angles. Validator grouping
implements exactly this exception (§9 check 5).

## 4. Damage-state variants (LOCKED)
- Full health: human, **skin hands** visible. Damaged: **robotic
  parts showing** — **DMG1** (scuffed, one robotic hand/forearm,
  cracked ear unit) and **DMG2** (both arms robotic, chest/leg
  plating, halo flicker layer separate). Damage stages are
  `DMG1`/`DMG2`, never `PB-D1`/`PB-D2` (PB-D<n> = BOUNDARIES locks,
  bare D<n> = studio LEDGER queue; DMG avoids both namespaces).
  Damage side is logged asymmetry; never mixed by accident,
  never mirrored away.
- Elyra damage set = idle/walk/hurt at DMG1 and DMG2 (8-dir); attack
  states reuse full-health art + D-layer overlays where the
  silhouette allows, else authored. Shard count stays exactly 12
  in every damage state (§5).
- Enemies/bosses: damage variant = cracked/corruption-spread
  overlay set at ≤50% and ≤25% HP (boss phases 66/33, 18), same
  cell/pivot/directions as base; purple corruption only where
  authored (73), never navy/blue. Boss overlay states =
  idle/move/hurt at both stages ((6+6+2)×8×2 = 224 overlay
  frames, §8); attack/phase/death reuse base + overlay where
  the silhouette allows, else authored and counted separately.
- Hurt flash (white/red tint ≤0.1 s) is a shader/material state,
  not sprite variants. RED is reserved for telegraphs/danger —
  damage variants must not read as telegraphs.

## 5. Shard layering & anchors (LOCKED: 12, separate layer)
- **12 white crystal shards, separate 2D sprites, never baked**
  into body/cloak/weapon. Each shard: own pivot at shard centre,
  white family only (no purple/blue tint drift), clean points.
- Anchor table per direction: 12 anchor offsets (x,y in cell px,
  relative to feet origin) + depth class (behind body / beside /
  front) + scale per shard, authored for `s`/`se`/`e`/`ne`,
  derived for the mirrored partner by negating the x offset
  (`x' = −x` about the feet origin, y unchanged, left–right shard
  order reversed, depth class unchanged), authored for `n`
  (shards mostly behind silhouette). 16-dir stretch interpolates anchors between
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
- Pack per character × state group into ≤2048×2048 atlases with
  the installed binary **`godot_universal_spritepacker`**
  (`~/workspace/tools/bin/godot_universal_spritepacker
  --sprite_padding 4 --disable_trimming`; tool file
  `workflows/tools/spritepacker.md`), 4 px padding each side +
  2 px alpha dilation (120 §5), no rotation for cast frames
  (pivot maths), trim only with recorded pivot offset. Pitch
  maths below assumes padding on each side; record the packer's
  actual pitch/occupancy in the manifest and recompute if it
  differs. Honest packing at 2048², pitch = cell + 8 px:

  | Cell | Pitch | Frames/atlas | Example set → atlases |
  |---|---|---|---|
  | 256×384 (Elyra/NPC/enemy/elite) | 264×392 | 7×5 = **35** | Elyra idle+walk 80 → **3**; Elyra full 485 → **14** |
  | 192×288 (small enemy) | 200×296 | 10×6 = **60** | 112 → **2** |
  | 384×512 (boss) | 392×520 | 5×3 = **15** | boss base 368 → **25** |
  | 512×640 (huge boss, exception) | 520×648 | 3×3 = **9** | per authored count |
  | 64×96 (shard) | 72×104 | 28×19 = **532** | 12 → **1** |

  A larger atlas only if 41/device proof allows (4096×2048 at
  264×392 pitch holds 15×5 = 75, still not Elyra idle+walk 80).
  Atlas count is **not** residency: state groups load/evict per
  41/113 ceilings (cast residency ≤80 MiB hard / 64 target,
  ledger evidence 2026-12-28; streamed texture VRAM ≤350 MB,
  BOUNDARIES) — the full Elyra/boss sets above cannot all be
  resident uncompressed, so per-state-group residency proof is
  owed before production counts lock. Record actuals in manifest.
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
| Elyra | 256×384 | 8 (16 stretch) | **485** body frames: base (4+6+6+5+6+6+2)×8 + death 4 + interact 3×3 = 293, + DMG1/DMG2 (4+6+2)×8×2 = 192; attack overlays counted separately | Track A, XL — identity-critical, validator + Neonyne verdict |
| Named NPC | 256×384 | 8 | **93–137**: (4+6)×8 + talk 3×3 = 89, + work 4×authored dirs (4–32), + hurt/flee 16 if combat-adjacent | Track A, L |
| Background NPC | 256×384 (body may be shorter in cell) | 8 | **48** = (2+4)×8 | Track A, M; mirror pairs halve authored cost |
| Standard enemy | 256×384 | 8 | **168** = (4+6+5+2+4)×8 | Track A, L; Track B only if medium chosen pixel (04/30) |
| Small enemy | 192×288 | 8 | **112** = (2+4+4+1+3)×8 | Track A/B by medium, M |
| Elite | 256×384 | 8 | **192** = standard 168 + tell 3×8 | M incremental over base enemy |
| Boss | 384×512 (large) / 512×640 (huge, authored exception) | 8 | **368** base = (6+6+18+6+2+8)×8, + **224** DMG overlay frames (§4) | Track A, XL |
| Shard set | 64×96 per shard | n/a (anchors §5) | 12 + form poses (70) | Track A, S |

Same scale family: NPC/enemy bodies register to Elyra's landmark
grid/baseline beside her in line-up capture (120 C2); a smaller
cell (small enemy/boss) scales by cell ratio, pivot rule identical
(feet origin = centre-x, 16 px × cell-height/384 above bottom).
Anti-clone: NPCs differ in ≥3 of body mass/head silhouette/costume
outline/value pattern/posture-prop (31); recolour is not a variant
(110). No navy/blue mass on any tier (single threshold §9 check 4).

## 9. Validator spec — `tools/studio/sprite_validator.py`
PIL-only (NumPy not required and not a BOUNDARIES-listed
dependency), no network. Tests:
`tools/studio/tests/test_sprite_validator.py`. Usage:
`python3 tools/studio/sprite_validator.py [--tier elyra|npc|enemy|small|boss|shard] [--directions 8|16 | --no-directions] [--expect-shards 12] [--size WxH] [--json] <png-or-dir>...`
Checks (FAIL blocks handoff, WARN = maker fixes or records waiver):
1. Cell size exact for tier (Elyra/NPC/enemy 256×384 default).
2. Alpha present; opaque fraction 5–85%; semi-transparent share
   (alpha 1–254 ÷ alpha >0 pixels) ≤3% PASS / >5% FAIL
   (Track A edge, 120 M8); padding left/right/top ≥4 px design,
   WARN 2–3 px, FAIL <2 px / edge contact (120 M6);
   transparent corners. Elyra standing body height 300–364 px
   WARN outside (§1; death/down excepted).
3. Feet origin: bbox bottom vs pivot line WARN >4 px, FAIL
   >12 px (§1 sole ±4); feet centre = alpha-weighted centroid x
   of the bottom band (bottom 32 px of the bbox, scaled by cell
   height — cloak/weapon overhang above the feet does not skew
   it), WARN beyond ±16 px of cell centre (§1 design target),
   FAIL beyond ±40 px.
4. Identity colours — **single navy/blue threshold** (same text
   in 120 §9 M15 and the script header): navy/blue is a
   violation on **every tier** (PB-D4, no percentage allowance).
   Scan counts alpha >16 px (semi-transparent fringe counts;
   alpha 1–16 = stray-alpha noise for the 120 sweep; alpha=0
   RGB is dilation carrier, not mass). FAIL when the largest
   4-connected navy-or-blue component is **>5 px**; 1–5 px =
   WARN speck to hand-fix. Violet/purple (R>G) is excluded from
   the navy/blue predicates so the scarf cannot false-FAIL.
   Elyra white/purple/red presence reported on opaque px
   (WARN if absent — back view legitimately hides eyes).
5. Direction completeness: filename direction tokens
   (`_s_`, `_se_`, … 16-dir tokens) grouped per character/state;
   missing direction = FAIL, with the §3 subset exception
   (death/down {s}, interact/talk {s,se,sw}, work/routine
   authored subset). No direction tokens at all = FAIL (except
   shard tier). Identical bytes across two direction tokens =
   FAIL (copy, not mirror, §2); same-direction duplicate =
   WARN (held pose, record in manifest; 120 M18). Single-file /
   partial-set checks use `--no-directions`, which skips
   direction completeness only (all per-file checks still run);
   a batch handoff must run without it.
6. Shard set: `--expect-shards 12` counts shard/crystal files,
   exactly 12, white-family dominant, no navy.
Exit 0 = no FAIL, 1 = FAIL present, 2 = usage/IO error. JSON mode
emits per-file metrics for the batch manifest (41/120 §9).
Validator is code: independent code QC before it gates a batch;
it never overrides Neonyne's look verdict.

## 10. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
- SC1 Elyra 8-dir idle+walk validated (validator PASS, anchors/
  sorting capture in Briarford, 12 shards countable) + Neonyne
  look verdict. Owner: 121 maker. NOT RUN.
- SC2 NPC/enemy line-up at true scale vs Elyra/door/well, anti-clone
  ≥3 differences, damage variants DMG1/DMG2 + boss phase set present.
  Owner: 121 maker + 31 checker. NOT RUN.
- SC3 Atlas/overdraw budgets (§7) measured in profiler worst view;
  validator itself independently code-QC'd. Owner: 121 maker,
  checker ≠ maker. NOT RUN.
