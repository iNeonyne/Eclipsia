# 121 — HD-2D Sprite Cast Contract

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: sprite cast production contract — anchoring, directions, state sets, damage variants, dual-dagger layering (no floating crystals), sorting, atlas/overdraw, NPC/enemy spec, validator. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 121 maker; unblock = body evidence.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D26 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

**Latest locks (2026-12-28, LEDGER D24–D28; BOUNDARIES PB-D1–PB-D15):** blue/navy allowed; Elyra — **no ear units, no chest/side core, blue segmented spine core back upper-back→waist (8 orbs as drawn), purple scarf + inside lining (<15%), gloves kept, 0 floating idle crystals, Dual short pure-crystal daggers separate combat layer, Sword/Scythe paused**; **512×768 master → 256×384 cell, masters never resident**; **D27 no hard RAM cap (~512 MiB sprite / ~1.5–2 GB game guides, 12 GB class first)**; **residency adoption EXECUTED cycle 18, audit FAIL/G6 NOT PASS** (CURRENT); **D28 no borders/open soft gating**; Elyra merged candidate validator PASS, look NOT RUN/not final. Gates below stay NOT RUN until evidence runs.

**Elyra user approval (DECIDED 2026-12-28):** "Elyra approve" — **Elyra direction approved**, user
look verdict **PASS** for the Elyra candidate/identity direction as presented
(PB-D14); **fix cast art** is authorized. This does **not** claim transparent/dagger/floating-crystal defects are fixed,
does not make any candidate final/integrated (merged candidate
look NOT RUN, CURRENT), and does not by itself pass gate SC1 (§10) — validator +
anchors/sorting capture evidence is still owed.

## 0. Verdict
One contract every cast sprite is produced and validated against,
so Elyra, NPCs, enemies and bosses share scale, anchoring,
direction language and sorting — and a batch can be machine-checked
before anyone argues about taste. Cleanup route = 120; this file
defines the target the cleanup must hit.

## 1. Cell, anchoring, feet origin
- Elyra **512×768 master → 256×384 cell**; named/background NPC cell **256×384** exactly. **No borders** baked into master or cell (transparent padding is not a border/frame). **Normal palette**, blue/navy allowed. Visible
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
  baseline and head height (±2 px, 120 M2–M5). Cloak/halo
  overhang stays inside cell padding; short dual crystal daggers that exceed
  the cell are separate combat-layer sprites (§5), never a bigger body cell; **no floating crystals** in idle.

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
  the character (hair/cloak/posture/spine core).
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
  (lining side, parting, weapon hand, DMG side) as **unmirrored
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
not a direction failure. Elyra damage stages DMG0–DMG4 are not
states in this table (§4): DMG0 is this base set, DMG1–DMG3 are
overlay parts over it, DMG4 is pulse-only. Any other short set
= missing content, not a fallback to `s` from all angles. Validator grouping
implements the §3 subset exception; the DMG overlay grouping in
§9 check 5 is **not yet implemented** (see §9 check 5 status).

## 4. Damage-state variants (LOCKED)
Authority split (one model, reconciled 2026-12-28): **31 §6A is
identity/design authority** for Elyra damage stage definitions,
names, HP thresholds and read; **121 is production authority** for
what is drawn and counted. Stage text below summarises 31
§6A.3–§6A.4 — on any conflict 31 wins on what a stage *is*, 121
wins on what is *produced*. Namespace: `DMG<n>` = Elyra damage
stage, never `PB-D<n>` (BOUNDARIES locks) and never bare `D<n>`
(studio LEDGER queue); DMG avoids both namespaces.

| Stage (31 §6A.3) | Enter | Production form (121) | Drawings |
|---|---|---|---|
| DMG0 Intact (gloves intact) | >70% HP | **Drawn base set** — black cloth gloves with gold trim intact, light-armour fighting outfit (less arm armour); the only full body set (§3/§8) | 293 body frames |
| DMG1 Scuffed | ≤70% | **Overlay parts only** over DMG0 frames: character-left glove tear/crack at knuckles/wrist + one gold finger joint showing through (glove still dominant), torso/armour crack line. Face, neck, legs, halo unchanged; no ear units, no chest core | 10 part drawings |
| DMG2 Exposed | ≤40% | **Overlay parts only**: left glove/forearm covering tears open (pale steel + gold joints + thin blue core-glow seam, gold-trim scraps remain), right glove tears as DMG1-left, character-right cheek plate, right neck/shoulder seam, armour panel separated, cloak hem notch. Legs unchanged; halo unchanged; no ear units, no chest core | 28 part drawings |
| DMG3 Critical | ≤15% | **Overlay parts only**: both gloves/forearm coverings torn away, forearms exposed (left fingers fully jointed, right hand half-exposed with glove remnants), larger cheek plate, both shoulder seams, second armour panel, cloak tear, one shin plate. Halo tilts/drops slightly — rig transform/palette, **no redraw, no halo flicker**; halo never breaks; no ear units at any stage | 33 part drawings |
| DMG4 Brink | exactly 1 HP | **Pulse-only**: DMG3 overlays + faint blue core-glow seam pulse synced to HUD low-HP pulse (`16`), slow, no strobe. Not a fifth body | **0 drawings** |

- Hysteresis exits, part-by-part progression, identity invariants
  (white bob, both red eyes, ≥80% face, complete halo, **no ear units,
  no chest core, blue segmented spine core on the back only (upper-back→waist, 8 orbs as drawn), purple scarf + inside lining (<15%), no floating crystals, short dual crystal daggers in
  combat only; gloves kept**, intact at DMG0,
  torn progressively DMG1–DMG3, restored whole on heal to DMG0) and
  heal/ultimate/death behaviour:
  31 §6A.2–§6A.6. Posture/limp/arm-clutch additives = `05`;
  dagger-layer visibility = 123 parameters. None of those are drawings
  counted here.
- **No stage redraws a clip.** DMG1–DMG3 are unmirrored overlay
  part drawings composited over the DMG0 base frames in every
  state (idle/walk/run/attack/cast/hurt/interact) where the part
  is visible; there is no idle/walk/hurt set per stage and no
  baked stage frames (31 §6A.7; §4 above). A pose
  where an overlay cannot register is a rig/anchor defect to fix
  (`05`), not a licence for a full stage set. Damage side is
  logged asymmetry; never mixed by accident, never mirrored away
  (§2 mirror mechanism composites overlays unmirrored).
- Overlay arithmetic (31 §6A.7, 5 authored directions S/SE/E/NE/N
  + mirrors): forearm/hand (left DMG1–DMG3 + right DMG2–DMG3 =
  5 designs) ×5 = 25; torso/armour DMG1–DMG3 ×5 = 15;
  neck/shoulder DMG2–DMG3 ×5 = 10; cloak hem DMG2–DMG3 ×5 = 10;
  face/cheek DMG2–DMG3 ×3 front-ish = 6; shin DMG3 ×5 = 5.
  Per stage: DMG1 5+5 = **10**, DMG2 10+5+5+5+3 = **28**,
  DMG3 10+5+5+5+3+5 = **33**; total 10+28+33 = **71 small part
  drawings** (≤10% of Elyra atlas area, same atlas page as base
  parts — 31 §6A.7). Portrait damage overlays (4: DMG1–DMG3 +
  DMG3 hair-muss, over `67` expressions) are counted in 31/67,
  not in the body-frame total below. Counts are for the 8-dir
  guaranteed set; the 16-dir stretch recounts authored overlay
  directions before adoption — do not extrapolate ×2.
- Elyra total (§8): base (4+6+6+5+6+6+2)×8 + death 4 +
  interact 3×3 = **293 body frames**, + 71 overlay part drawings
  = **364 production drawings**, of which only 293 are 256×384
  frames. Idle floating-crystal count stays **0** in every stage; combat weapon stays the short dual crystal daggers (§5).
- Enemies/bosses are **not** on Elyra's DMG0–DMG4 stages: damage
  variant = cracked/corruption-spread
  overlay set at ≤50% and ≤25% HP (boss phases 66/33, 18), same
  cell/pivot/directions as base; purple corruption only where
  authored (73); blue/navy allowed (PB-D4). Boss overlay states =
  idle/move/hurt at both stages ((6+6+2)×8×2 = 224 overlay
  frames, §8); attack/phase/death reuse base + overlay where
  the silhouette allows, else authored and counted separately.
- Hurt flash (white/red tint ≤0.1 s) is a shader/material state,
  not sprite variants. RED is reserved for telegraphs/danger —
  damage variants must not read as telegraphs.

## 5. Weapon layering & anchors (latest lock: no floating crystals; short dual crystal daggers)
- **No floating crystals** in idle (0 shown). Weapon = **short dual
  crystal daggers, separate combat-layer 2D sprites, never baked**
  into body/cloak. Each dagger: own pivot, white-family crystal,
  never purple (blue belongs to Elyra's segmented spine core (upper-back→waist, 8 orbs as drawn) on the back
  only, not dagger tint), clean points; **gloves kept** on the hands.
- Anchor table per direction for the dagger pair (x,y in cell px,
  relative to feet origin) + depth class (behind body / beside /
  front), authored for `s`/`se`/`e`/`ne`, mirrored partner derived by
  negating x about the feet origin with left/right dagger order
  reversed, authored for `n` (back view also carries the blue segmented
  spine core (upper-back→waist, 8 orbs as drawn); front views carry no chest core). 16-dir stretch
  interpolates anchors; depth class flips only at `e/w`.
- Layer order within character: behind-body dagger → body →
  front dagger → glow/aura (separate blended layer). Production
  detail = 123; this file owns anchors/depth/count only.
- Countability: idle capture shows 0 floating crystals; combat
  capture shows exactly the short dual daggers. Validator target
  spec (§9 check 6) must enforce that; any legacy `--expect-shards 12`
  requirement is stale/PB-side and must not gate production.
  PB-D2 12-shard assembly remains the paused/spec-ready side (D24/D26),
  paused by D24/D26, not production.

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
- Sanctuary white glow / dagger glow = blended, additive-capped,
  behind front dagger; glow never whites-out a RED telegraph.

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
  | 256×384 (Elyra/NPC/enemy/elite) | 264×392 | 7×5 = **35** | Elyra idle+walk 80 → **3**; Elyra body frames 293 → **9** (293÷35 = 8.4); DMG1–DMG3 overlay parts (71 small drawings, §4) pack with base parts, not as 71 full cells |
  | 192×288 (small enemy) | 200×296 | 10×6 = **60** | 112 → **2** |
  | 384×512 (boss) | 392×520 | 5×3 = **15** | boss base 368 → **25** |
  | 512×640 (huge boss, exception) | 520×648 | 3×3 = **9** | per authored count |
  | 64×96 (dagger, proposal cell) | 72×104 | 28×19 = **532** | dual daggers → **1** |

  A larger atlas only if 41/device proof allows (4096×2048 at
  264×392 pitch holds 15×5 = 75, still not Elyra idle+walk 80).
  Atlas count is **not** residency: **residency adoption EXECUTED
  cycle 18** (cast+Elyra-body, flag on; audit FAIL duplicate
  12.54 MiB, static 731.23 WARN vs D27 ~512 MiB guide, S2 163.47
  in guide, G6 NOT PASS — CURRENT) — state groups load/evict per
  41/113 (resident sprites ~512 MiB guide D27, no hard RAM cap;
  streamed-texture target ≤350 MB BOUNDARIES, separate number).
  Full Elyra/boss sets cannot all be resident uncompressed;
  frozen/device per-state proof owed. Record actuals in manifest.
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
| Elyra | 256×384 | 8 (16 stretch) | **293** body frames (DMG0 base, reused at every stage): (4+6+6+5+6+6+2)×8 = 280 + death 4 + interact 3×3 = 9 → 293; **+ 71 DMG1–DMG3 overlay part drawings** (10+28+33, §4; small parts, not frames) = **364 production drawings**; DMG4 pulse-only +0; portrait overlays +4 counted in 31/67 | Track A, XL — identity-critical, validator + Neonyne verdict |
| Named NPC | 256×384 | 8 | **93–137**: (4+6)×8 + talk 3×3 = 89, + work 4×authored dirs (4–32), + hurt/flee 16 if combat-adjacent | Track A, L |
| Background NPC | 256×384 (body may be shorter in cell) | 8 | **48** = (2+4)×8 | Track A, M; mirror pairs halve authored cost |
| Standard enemy | 256×384 | 8 | **168** = (4+6+5+2+4)×8 | Track A, L; Track B only if medium chosen pixel (04/30) |
| Small enemy | 192×288 | 8 | **112** = (2+4+4+1+3)×8 | Track A/B by medium, M |
| Elite | 256×384 | 8 | **192** = standard 168 + tell 3×8 | M incremental over base enemy |
| Boss | 384×512 (large) / 512×640 (huge, authored exception) | 8 | **368** base = (6+6+18+6+2+8)×8, + **224** damage-overlay frames (§4; boss phases, not Elyra DMG stages) | Track A, XL |
| Dual dagger set | 64×96 per dagger `[Proposal]` | n/a (anchors §5) | short dual crystal daggers + combat poses (123); idle 0 floating | Track A, S |

Same scale family: NPC/enemy bodies register to Elyra's landmark
grid/baseline beside her in line-up capture (120 C2); a smaller
cell (small enemy/boss) scales by cell ratio, pivot rule identical
(feet origin = centre-x, 16 px × cell-height/384 above bottom).
Anti-clone: NPCs differ in ≥3 of body mass/head silhouette/costume
outline/value pattern/posture-prop (31); recolour is not a variant
(110). Blue/navy allowed on any tier, normal palette (Elyra: no ear units, no chest core, blue segmented spine core (back, 8 orbs as drawn) back only, purple scarf + inside lining (<15%) — §9 check 4). Android-flat portraits with softening and no borders are 122's family, same identity locks.

## 9. Validator spec — `tools/studio/sprite_validator.py`
PIL-only (NumPy not required and not a BOUNDARIES-listed
dependency), no network. Tests:
`tools/studio/tests/test_sprite_validator.py`. Usage:
`python3 tools/studio/sprite_validator.py [--tier elyra|npc|enemy|small|boss|dagger] [--directions 8|16 | --no-directions] [--size WxH] [--json] <png-or-dir>...`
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
4. Identity colours — **blue allowed, normal palette** (same text in 120 §9 M15):
   blue/navy is allowed on **every tier** and is never a FAIL/WARN
   by itself. Reserved-colour FAILs are purple outside inside-lining/
   corruption masks, red/white mass outside its masks (120 §7.5/M15).
   Elyra checks: no ear units, no chest core, blue segmented spine core (back, 8 orbs as drawn)
   **back views only**, purple scarf + inside lining (<15%), gloves kept.
   Presence reporting must be view-aware (front view legitimately
   has no spine core; back view legitimately hides eyes). **Status:**
   any script navy/blue FAIL is stale; until the studio-owned
   validator update lands it may false-FAIL blue — do not cite that
   FAIL as a colour-law verdict.
5. Direction completeness: filename direction tokens
   (`_s_`, `_se_`, … 16-dir tokens) grouped per character/state;
   missing direction = FAIL, with the §3 subset exception
   (death/down {s}, interact/talk {s,se,sw}, work/routine
   authored subset). No direction tokens at all = FAIL (except
   dagger tier). Identical bytes across two direction tokens =
   FAIL (copy, not mirror, §2); same-direction duplicate =
   WARN (held pose, record in manifest; 120 M18). Single-file /
   partial-set checks use `--no-directions`, which skips
   direction completeness only (all per-file checks still run);
   a batch handoff must run without it. Elyra DMG stages are not
   states for this check (§4): DMG0 = the base state sets above;
   DMG1/DMG2/DMG3 overlay part files group by stage/part in the
   manifest with expected counts 10/28/33 (total 71) and are
   exempt from the 256×384 cell check (small parts; manifest
   records part bounds/anchor) but not from alpha/colour-law checks;
   no idle/walk/hurt × stage completeness is demanded, and any
   DMG4 sprite file is a FAIL (DMG4 is pulse-only, zero
   drawings). **Status (verified 2026-12-28, Playbook cycle 4):
   NOT YET IMPLEMENTED** — `tools/studio/sprite_validator.py` has no
   DMG/overlay handling at all, so overlay parts currently FAIL the
   cell/direction checks, a DMG4 file is not FAILed, and the
   10/28/33 counts are unchecked. The text above is the target
   spec; implementation must match it before it gates an overlay
   batch (independent code QC, §10 SC3). Do not cite the validator
   as DMG-aware until then.
6. Weapon set: idle files/captures show **0 floating crystals**;
   combat dagger set = exactly **short dual crystal daggers**,
   white-family dominant, never purple (blue is Elyra's segmented spine
   core (upper-back→waist, 8 orbs as drawn), back only, not dagger tint). Legacy `--expect-shards 12`
   behaviour, if still in the script, is stale and must be updated/
   independently code-QC'd before it gates a batch — status NOT RUN.
Exit 0 = no FAIL, 1 = FAIL present, 2 = usage/IO error. JSON mode
emits per-file metrics for the batch manifest (41/120 §9).
Validator is code: independent code QC before it gates a batch;
it never overrides Neonyne's look verdict.

## 10. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
- SC1 Elyra 8-dir idle+walk validated (validator PASS, anchors/
  sorting capture in Briarford, idle 0 floating crystals, spine core back only, dual daggers in combat capture) + Neonyne
  look verdict. Owner: 121 maker. NOT RUN.
- SC2 NPC/enemy line-up at true scale vs Elyra/door/well, anti-clone
  ≥3 differences, Elyra DMG0 base + DMG1/DMG2/DMG3 overlay sets
  (10/28/33 parts, §4) + DMG4 pulse-only (zero DMG4 files) +
  boss phase set present.
  Owner: 121 maker + 31 checker. NOT RUN.
- SC3 Atlas/overdraw budgets (§7) measured in profiler worst view;
  validator itself independently code-QC'd. Owner: 121 maker,
  checker ≠ maker. NOT RUN.
