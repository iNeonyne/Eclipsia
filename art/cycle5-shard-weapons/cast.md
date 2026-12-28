# Eclipsia Cycle 5 Add-on — Elyra Shard Weapons (CAST/ART Spec)

> **Historical candidate/spec description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Elyra appearance wording below (incl. mechanical gloves/armour dress) is not the current lock.

**Status: CANDIDATE SPEC ONLY — not final, not production-approved, not integrated.**
No final claim is made or implied. Per Art Bible §3, crystal-form art is
placeholder-only until production form art passes the §5 consistency gate like
Elyra herself; this pack is the spec a maker builds *to*, and an independent
checker (never the maker) grades *against*. Screenshots off per instruction —
all proof below is contact-sheet / validator / in-engine playtest evidence to
be produced later, none claimed here.

**Skill used:** `eclipsia_game_dev` (art invariants, 256 PPU pure 2D).
**Canon sources:** Art Bible `04_ART_ASSET_BIBLE.md` §3 (Elyra C hood-off,
crystal forms), §4 (palette semantics), §5 (consistency), §6 (256 PPU);
`pixel-rig-spec.md` (sockets, layers, readability gates); gdd §26–§27 via skill.

## 1. The one idea (non-negotiable)

Elyra has no conventional weapon. Her **flying white crystal shards** — the
same separate-layer shards that orbit her at rest — visibly leave orbit,
converge, and **assemble in mid-air into a weapon shape**, held together by
nothing. The weapon must read, at phone size, in 0.7 s, as *separate floating
shards arranged as a blade*, never as a solid metal sword/blade/scythe with
decorative cracks.

Failure mode this spec exists to prevent: a continuous blade silhouette with
lines drawn on it. If the gaps don't show background through them, it is a
solid weapon and it FAILS, however pretty.

### Hard rules

1. **Shards are white.** Crystal mass is white with pale lavender/grey shade
   steps only (§4). Never red, coral, purple, or gold masses. Element colour
   lives only in a thin edge/glow (see §4 per form) and must never recolour
   the shard body.
2. **Purple = scarf/lining only; red = eyes/gems only** on Elyra. No purple
   or red shard, trail, or idle glow. (Ember skill/ult edge is orange-red
   VFX per §4 fixed VFX language — skills only, never the idle blade, and
   never coral/telegraph-shaped.)
3. **Separate layer, always.** Shards/weapon are a rig/VFX layer
   (`shards[]` + per-form weapon part), never baked into body frames, never
   covering face or core. Sockets: `hand_near`, `hand_far`,
   `shard_orbit_center`, `core`, `foot_center` (pivot).
4. **No physical furniture.** No hilt, grip wrap, pommel, metal crossguard,
   wooden/metal shaft, rivets, or scabbard. Where a conventional weapon has
   furniture, Elyra has *more shards, floating* (shard crossguard, segmented
   shard shaft, telekinetic grip gap at the hand).
5. **Pure 2D, 256 PPU**, point filtering, no compression, no mipmaps, binary
   alpha. No 3D model/render/bake anywhere in the pipeline. No arbitrary
   bitmap rotation: shard angles are pre-authored variants (see §3).
6. **Elyra identity untouched:** C Battlefield Wanderer, hood off/down,
   short white bob, red eyes/gems, thin gold halo + round gold ear units,
   purple scarf/lining only, black armour dress, mechanical gloves/boots.
   Weapon art must not restyle, recolour, or occlude her.

## 2. Shard silhouette language

One shard family for orbit, all three forms, and crystal VFX — the player
must recognise *the same matter* rearranged.

- **Shape:** elongated kite/leaf — one blunt "root" end, one pointed tip,
  widest at ~35% from the root, two main facets (lit facet above/front-left,
  shade facet below) split by a single centre ridge line. Slightly irregular
  hand-cut edges; no perfect geometric diamond, no leaf/organic curve, no
  icicle roundness.
- **Size classes (conserved pool):** Large / Medium / Small in roughly
  1.0 : 0.7 : 0.45 length. A fixed pool of **12 shards (4L / 5M / 3S)**
  exists at all times: form shards + remaining orbit shards always sum to
  the pool, so morphing visibly *reuses* her shards instead of spawning a
  weapon. (Pool count is a candidate number for QC to confirm against the
  integrated C-hood-off orbit layer; conservation itself is the rule.)
- **Scale anchor:** longest shard ≈ 0.28 × Elyra body height H; smallest
  orbit shard ≈ 0.10 H. Shards must stay clearly larger than her red gems
  and halo thickness so crystal ≠ jewellery at phone size.
- **Outline/value:** selective dark-plum outline on the shade-side edge only
  (selout), lit edge left open against dark backgrounds; white body carries
  a pale lavender/grey shade step so it survives white/light-marble
  backgrounds. Gameplay-critical silhouette ≥ 3:1 local value contrast.
- **Facet light:** one locked light, above/front-left, identical in every
  direction and form; never flips. No pillow shading, blur, or AA fringe
  inside the sprite.

### Gaps — the signature

- **Through-gaps:** every inter-shard gap is real alpha; background (or
  Elyra, or an enemy) is visible through it. No bridging pixels, no
  continuous edge line crossing a gap, no glow filling the gap at rest.
- **Resting gap width:** 8–14 px at 256 PPU source (≈0.03–0.055 world
  units), i.e. ≥2 px after a 25% shrink test. Gaps narrower than 8 px
  source are decoration, not structure — FAIL.
- **Stagger, don't tile:** adjacent shards offset laterally by 10–20% of
  shard width and misalign by 2–5° from the weapon axis, alternating sign.
  Perfectly colinear, flush-edged shards fuse into a solid blade at phone
  size even with gaps drawn.
- **Gap rhythm:** gaps widen slightly toward the tip (weapon feels held
  together more loosely at the far end) and are widest at the hand — the
  **grip gap**: blade shards float 12–20 px (source) clear of her glove.
  She never closes her hand around crystal.
- **Breathing:** at idle, gaps breathe ±2 px (source) on the orbit bob
  cycle and shards lag the hand socket by 1–2 frames, settling
  3→2→1→0 px (rig follow-through rule). A rigidly locked weapon reads as
  solid; a weapon that never settles reads as debris. Both FAIL.

## 3. Assembly / morph animation

Canon morph: **0.35 s**, shards break apart → orbit Elyra → reassemble;
1.0 s switch cooldown, no i-frames (gameplay numbers from skill §27, not
re-decided here). At 60 Hz sim that is 21 ticks; author **7 key poses**
(≈50 ms each, held poses ≥80 ms only at rest/lock, never mid-morph) with
procedural pixel-snapped shard positions between keys.

| Phase | Time | What the player must see |
|---|---|---|
| 0 Rest | — | Form assembled, gaps breathing, leftover shards orbiting |
| 1 Break | 0–70 ms | Weapon shards separate along the weapon axis, gaps doubling; no fade-out, no scale-to-zero |
| 2 Orbit | 70–200 ms | All 12 pool shards in a loose ring around `shard_orbit_center`, tips tangential; Elyra briefly unarmed — this beat sells "same shards" |
| 3 Converge | 200–300 ms | Shards stream to new-form slots, largest first (tip shard last, it is the punctuation); slight overshoot past slot |
| 4 Lock | 300–350 ms | Overshoot settles back; gaps close toward resting width but **never to zero**; one soft white glint runs root→tip (edge only, no flash fill) |

- **Angle variants:** shard sprites pre-authored at 22.5° steps (16 angles)
  per size class, matching the 16-direction facing quantization; runtime
  picks nearest variant + integer-pixel offset. No bilinear rotation, ever.
- **Directions:** Elyra is drawn in all 16 directions and **never mirrored**
  (asymmetry: scarf, cloak, shard orbit, handedness). Weapon slots are
  authored per direction from the cardinal S/E/N/W set first, approved,
  then diagonals. Back view: no face, weapon still fully readable.
- **Attacks:** during a swing, gaps stretch along the arc (widest at apex,
  ~1.6× resting) and compress on the hit frame (~0.7×, still ≥6 px source)
  — the weapon flexes like a held-together constellation. Trails are
  **shard ghosts** (fading copies of individual shards along their paths),
  never a solid arc/ribbon blade-smear. Basic attacks never outshine the
  ultimate (§4).
- **Dash/hit/death:** shards trail with lag on dash; on hit-react they
  scatter 4–8 px and re-converge; on death they fall out of formation to a
  slow orbit (gameplay respawn at sanctuary is not depicted in-story).
- **Ultimate (form-enhancing, Ch.8):** same shards, wider gaps, brighter
  white edge + element edge; white crystal flare over dark dress tones.
  No new shard colour, no extra weapon appearing.

## 4. The three forms

Lengths relative to Elyra body height H (declared world height from the
candidate sheet metadata — do not assume a px height; source px = world
units × 256). Gate 1A scope is **Dual Blades + Dawnbrand only**; Sword and
Scythe are spec-ahead for Ch.2/Ch.4 and must not be built into Gate 1A.

### Dual Blades — Radiance, Ch.1 (Gate 1A form)
- Two short blades, each **3–4 separated shard segments** (canon), total
  length ≈0.55 H per blade, one per hand socket, grip gap at each glove.
- 8 pool shards in weapons (4+4), 4 remain orbiting.
- Edge: warm **white-gold** Radiance edge on the lit facet rim only; shard
  bodies stay white on light *and* dark. No gold trail, no gold mass.
- Silhouette read: *two short broken lines* — unmistakable vs Sword's one
  long line at a glance, in grayscale, with colour removed.

### Sword — Ember, Ch.2
- One long segmented blade ≈0.95 H: 6–7 shards in a staggered line +
  **shard crossguard** (2 small shards floating perpendicular, gaps on all
  sides) + **floating telekinetic grip** — no hilt, glove hovers in the
  grip gap. 9 pool shards in weapon, 3 orbiting.
- **Idle blade is white.** Ember-orange edge glow appears on skills/ult
  only, then dies back to white. An orange idle sword FAILS palette.
- Silhouette read: *one long broken line + cross tick*.

### Scythe — Void, Ch.4
- Crescent blade of **overlapping** white shard segments (the one form
  where shards may overlap in projection — overlap, never fuse: each shard
  keeps its own outline/facet and a visible step over its neighbour) on a
  **segmented shard shaft** ≈1.15 H total, shaft shards smaller (M/S) with
  wider gaps than the crescent.
- Edge: **Void indigo-black edge with white rim** — never corruption
  purple, never black-violet cracks/pool language. Corruption is not an
  element and must stay visually distinct from Void and from white crystal.
- 10 pool shards in weapon, 2 orbiting. Silhouette read: *crescent on a
  broken pole* — the only curved silhouette of the three.

### Form identity without colour
Shape alone must identify the form (colour-vision-safe, grayscale-safe):
two-short / one-long / crescent. If a tester needs the edge colour to name
the form, the silhouettes FAIL and get re-authored, not recoloured.

## 5. Cast consistency

- **Same family:** Elyra + weapon + orbit shards vs Nia, Maren (a man —
  reads male), enemies, boss, props: one sprite style family — same scale
  system, outline treatment, light direction, palette discipline, pixel
  density at 256 PPU. Weapon shards must not look imported from another
  game (no glossy gem render, no anime energy blade).
- **Side-by-side gate (§5):** whole cast at same scale on **white, light
  marble, dark, and battlefield** backgrounds, at actual phone size and
  enlarged, before any production/final language is used. White shards on
  white/light is the known hard case: shade step + selout must carry it.
- **Enemy contrast:** enemy "cores" are corruption — cracked, organic,
  black-violet, non-crystal silhouette. No enemy may carry white kite
  shards; no Elyra shard may carry corruption cracks/glow. Player vs enemy
  crystal language must never be confusable mid-combat.
- **Occlusion:** weapon layer sorts by foot-Y with Elyra; far-hand blade
  behind torso, near-hand blade in front; shards never cover face, core,
  halo, or the purple scarf's readable mass. Sorting walk-test required
  (no clipping through Elyra, props, or ground).
- **Proportions:** weapon lengths above are ceilings, not targets to
  exceed — an oversized scythe that dwarfs Nia/Maren or breaks the cast
  head-size/proportion read FAILS consistency even if it looks good alone.

## 6. Phone readability (POCO X6 Pro = test target, not the platform)

All checks at actual gameplay size with HUD + thumbs, plus 50% and 25%
shrink, grayscale, busy battlefield background, bright and low light,
colour-vision simulation, 0.7 s glance (rig-spec readability gates):

1. Gaps still show background at 25% shrink (≥2 px clear).
2. Form named correctly from silhouette alone in 0.7 s, grayscale.
3. Weapon never merges with white marble ruins, corruption pools, or
   telegraphs (coral/red fill + pulsing edge + shape) behind it.
4. Elyra's face, red eyes, purple scarf, and gold halo remain the first
   read; weapon is second. If the weapon wins the glance, shrink/dim it.
5. In max combat (6 enemies, 3 telegraphs), shard ghosts/trails do not
   hide a telegraph or an enemy wind-up.
6. Morph reads as break→orbit→reassemble at full speed, not as a weapon
   swap/fade. If a viewer says "she pulled out a different sword", FAIL.

## 7. Validator criteria (maker runs, independent QC re-runs)

Automated (PIL-class validator; script + output logged, never eyeballed):

- [ ] Metadata per frame: cell, 256 PPU, foot-centre pivot, direction,
      form, layer order, sockets, timings, identity version; naming
      `char_elyra_<form>_<dir>_<frame>_shards.png` style per rig spec.
- [ ] Binary alpha only (0 semi-transparent pixels); no fake checkerboard,
      no fringe halo; point/no-compression/no-mipmap import settings.
- [ ] **Gap integrity:** flood-fill from frame border reaches every
      inter-shard gap (alpha-connected); zero bridging pixels between
      shard components. Dual Blades/Sword: connected-component count ==
      authored shard count per frame. Scythe crescent exempt from count
      (authored overlap) but each shard layer must pass solo.
- [ ] **Gap width:** min through-gap ≥8 px source at rest, ≥6 px on hit
      frames, measured on the alpha mask; grip gap 12–20 px.
- [ ] **Palette budget:** shard-body pixels white/pale-lavender-grey ramp
      only; purple pixels in weapon layer = 0; red pixels = 0 at idle
      (Ember skill frames: orange-red confined to edge rim, ≤8% of weapon
      opaque pixels); gold edge (Radiance) ≤8%, indigo-black edge (Void)
      ≤12% with white rim present. Thresholds are candidate values for QC
      rubric confirmation, measured and reported either way.
- [ ] **Pool conservation:** shard count (weapon + orbit) constant across
      every morph frame; no shard spawns/despawns mid-morph.
- [ ] **Timing:** morph keys sum to 0.35 s; frame durations in metadata
      match authored values; no held pose <80 ms at rest/lock.
- [ ] Pivot/socket drift = 0 px across frames of a direction; shard angle
      variants only from the authored 22.5° set (no rotated resampling —
      check by template match against variant library).
- [ ] oxipng lossless pass on finished PNGs, before/after bytes recorded;
      revert any file that grows or changes alpha/palette checks.

Manual / in-engine (independent checker, not the maker):

- [ ] Cast side-by-side on 4 backgrounds, actual + enlarged (§5).
- [ ] Phone readability suite (§6) incl. 0.7 s form-naming, grayscale.
- [ ] In-engine playtest: sorting walk-test, camera follow, dash/hit/
      morph in combat, telegraphs unobscured, 16-direction turn.
- [ ] Device proof where applicable: VFX/combat perf + animation feel on
      the test phone (120 FPS render / 60 Hz sim, thermal soak) — owed
      before any final claim, per §1 promotion rule.

**Promotion rule restated:** final only when an independent checker passes
(1) consistency side-by-side, (2) measured QC rubric above, (3) in-engine
playtest, (4) device proof where applicable. Until then: **candidate**.
Neonyne may reject/reopen direction at any time; no verdict is awaited for
final status, and publish/APK/canon-identity gates are unchanged.

## 8. Open / unresolved (labelled, not canon)

- Pool size 12 (4L/5M/3S) and palette % thresholds: candidate numbers,
  confirm against integrated orbit layer + QC rubric before batch.
- Elyra declared world height H: take from candidate sheet metadata;
  lengths here are ratios so they survive that confirmation.
- Dawnbrand (Ch.1 skill) shard choreography: out of scope here; must obey
  §§1–3, 6–7 when specced. Gate 1A builds Dual Blades only.
- No reference-game benchmark was run for this add-on spec; substantial
  production work on forms should benchmark ≥3 reference games first
  (studio rule) and record lessons before authoring.
