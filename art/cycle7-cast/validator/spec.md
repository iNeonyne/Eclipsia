# Eclipsia Cycle 6 — Unified Shard-Weapon Art Spec (CAST/AUDIO/UI, Q4/Q6)

**Status: CANDIDATE SPEC ONLY — not final, not production-approved, not
integrated live. No final claim.** Form art remains placeholder-only until
production form art passes independent QC (consistency side-by-side,
measured rubric, in-engine playtest, device proof where applicable).
Maker does not self-QC. Screenshots OFF; no screenshot proof is claimed.
Gate 1A scope unchanged: Dual Blades + Dawnbrand only; Sword (Ch.2) and
Scythe (Ch.4) are spec-ahead.

**Skills/canon:** `eclipsia_game_dev` (256 PPU pure-2D, Elyra C hood-off,
white shards); gdd-canon §32 shard-weapon identity law (wins on what the
weapon physically is), §27 (kits/numbers/unlocks), §26 (white separate
layer); Art Bible doc 04 §3–§6; Pixel Art Production Bible (256 PPU).
**Inputs unified:** Cycle 5 `cycle5-shard-weapons/cast.md` + `combat.md`,
Cycle 5 independent QC FAIL (blockers B1–B7), `cycle5-cast` pack.
Machine-readable twin: `allocations.json` (validator counts from it, not
from prose).

## 1. Resolution of 6 vs 12 — the pool is 12 total (B1)

**Decision applied (coordinator direction, Cycle 6): exactly 12 shards
exist in total, at all times: 4 Large / 5 Medium / 3 Small**
(ids L1–L4, M1–M5, S1–S3; length ratio ≈1.0 : 0.7 : 0.45; longest
≈0.28 × Elyra body height H, smallest ≈0.10 H).

- Cycle 5 combat's "exactly 6 primary shards total" is **superseded and
  deleted as a rule**. Its conservation, gap-honesty, telegraph and
  commitment rules are kept and re-based at 12.
- Cycle 5 cast's 12-pool allocations are kept and frozen exact (§3).
- Conservation is absolute: weapon + orbit + enhancement = 12 in every
  frame of idle, morph, attack, skill and ultimate. Nothing spawns,
  despawns, fades in, or is sheathed/drawn. A shard never changes size
  class between forms; forms differ by arrangement/spacing only.
- Why 12 fits canon: §32.4 already requires leftover orbiting shards
  (Umbral Lance regrows from orbiting shards; phantom blades /
  greatblade / wings are larger shard arrangements). A 6-total pool has
  nothing left to regrow from. 12 must still prove the orbit ring does
  not cover face/core or read as clutter at phone size (§7) — that is a
  QC test, not an assumption.
- Open verification (not silently assumed): confirm the 12 count against
  the integrated Elyra C hood-off orbit layer before batch authoring.
  If that layer's count differs, identity/sheet wins or is explicitly
  re-authored in its own ticket — never quietly mismatched.

## 2. Identity invariants (unchanged, restated once)

- Elyra = **C Battlefield Wanderer, hood off/down**: short white bob, red
  eyes/gems, thin gold halo + round gold ear units, hood-down tattered
  black cloak, purple scarf/lining only, black armour dress, mechanical
  gloves/boots. Weapon art must not restyle, recolour or occlude her;
  shards never cover face, core, halo, or the scarf's readable mass.
- **Pure 2D, 256 PPU**, point filtering, no compression, no mipmaps,
  binary alpha on the shard layer. No 3D model/render/bake. Shard angles
  are pre-authored variants at 22.5° steps (16 angles × 3 size classes);
  no arbitrary bitmap/bilinear rotation. Elyra authored in **16
  directions, never mirrored** (combat's 8-facing test scope is raised
  to 16; cardinals S/E/N/W approved before diagonals; back view no face).
- Shards are a **separate rig/VFX layer**, never baked into body frames.
  Sockets: `hand_near`, `hand_far`, `shard_orbit_center`, `core`,
  `foot_center` (foot-centre pivot).
- **No solid furniture, ever:** no continuous blade, forged hilt, grip
  wrap, pommel, metal crossguard, solid shaft/pole, rivets, scabbard.
  Where a conventional weapon has furniture, Elyra has more floating
  shards (shard crossguard, segmented shard shaft, telekinetic grip gap).
  Her hands guide the arrangement; they do not grip a handle.
- One shard family everywhere (orbit, forms, skills, ult, crystal VFX):
  elongated kite/leaf, blunt root, pointed tip, widest ≈35% from root,
  two facets split by a centre ridge, slightly irregular hand-cut edges,
  one locked light above/front-left that never flips. No perfect diamond,
  no icicle roundness, no glossy gem render, no anime energy blade.
  Enemy corruption cores stay cracked/organic/black-violet and
  non-crystal; no enemy carries white kite shards.

## 3. Freeze-frame countable shards — exact counts per form

Canon §32.6 acceptance test, made countable: **freeze any frame; the
shards below must be individually countable as discrete white shards
with visible through-gaps** (Scythe crescent: authored overlap, §3.3).
Total visible countable shards in frame = **12 in every state**.

### 3.1 Dual Blades — Radiance, Ch.1 (Gate 1A form)
- Idle/combat stance: **4 + 4 = 8 weapon** (L2/M4/S2; per blade
  L1/M2/S1 root→tip), **4 orbiting** (L2/M1/S1). Total 12.
  Canon bound 3–4 segments per blade: frozen at 4.
- Blade length ≈0.55 H each, one per hand socket, grip gap at each glove.
- Attack active: same 4+4 + 4 orbit; gaps stretch/compress (§5), count
  unchanged.
- Ultimate: **8 primary (4+4) + 4 enhancement (2+2 phantom/wing shards
  behind shoulders) + 0 orbit = 12.** No extra shards appear (§6).
- Silhouette: *two short broken lines*. Edge: warm white-gold Radiance
  rim on lit facet only (idle edge decision, B7: thin white-gold rim at
  idle is allowed per Art Bible §3/§4; shard bodies stay white; no gold
  mass/trail). If QC finds the idle rim reads gold-mass on light
  backgrounds, rim drops to skills/ult only — recorded as a QC call,
  not maker preference.

### 3.2 Sword — Ember, Ch.2
- Idle/combat stance: **9 weapon + 3 orbiting = 12.** Weapon =
  **7 blade shards** (L3/M3/S1, staggered line) + **2 shard-crossguard
  shards** (M1/S1, floating perpendicular, gaps on all sides).
  Orbit = L1/M1/S1. Telekinetic grip: glove hovers in the grip gap;
  there is no handle shard.
- Blade length ≈0.95 H. **Idle blade is white**; Ember-orange edge glow
  on skills/ultimate only, then dies back to white. Orange idle = FAIL.
- Attack active: same 9 + 3.
- Ultimate (Cinder Sovereign reading): **9 weapon + 3 enhancement
  (1 greatblade extension shard extending the blade line + 2 wing
  shards) + 0 orbit = 12.** "Greatblade" = wider spacing + extension +
  edge, not a solid bigger sword.
- Silhouette: *one long broken line + cross tick*.

### 3.3 Scythe — Void, Ch.4
- Idle/combat stance: **10 weapon + 2 orbiting = 12.** Weapon =
  **6 crescent shards** (L3/M2/S1) + **4 segmented-shaft shards**
  (M2/S2). Orbit = L1/M1. Total length ≈1.15 H.
- Crescent is the **only authored-overlap zone**: shards may overlap in
  projection, never fuse — each keeps its own outline/facet and a
  visible step over its neighbour, and each shard layer must pass the
  gap/count validator solo. Shaft shards never touch; shaft gaps are
  wider than crescent steps. The shaft is gapped shards, never a pole.
- Attack active: same 10 + 2.
- Ultimate (Pale Harvest reading): **10 weapon + 2 enhancement
  (1 crescent-extension + 1 wing-accent shard) + 0 orbit = 12.**
- Edge: Void indigo-black edge with white rim — never corruption
  purple, never black-violet crack/pool language.
- Silhouette: *crescent on a broken pole* — the only curved silhouette.

### 3.4 Orbit / morph freeze frames
- Exploration idle: **12 orbiting, 0 weapon.** Morph mid-orbit: all 12
  in one loose ring around `shard_orbit_center`, tips tangential,
  outside face/core silhouette in all 16 directions. Elyra is briefly
  visibly unarmed — that beat sells "same shards".

## 4. Gaps — the signature, one metrics block (B6)

All gap numbers are **source px at 256 PPU** (world units = px / 256).
Combat's "≥3 px at phone resolution" is not a second standard: phone
readability is proven by the shrink/glance tests in §7 at actual
gameplay size, because camera zoom / on-device Elyra height are not yet
declared. Declared H in world units remains an **open input** (take from
candidate sheet metadata; lengths here are H-ratios so they survive it).
Tip-vs-hit-arc honesty (outermost tip = hit-arc radius; combat arcs
2.35 u/120°, finisher 2.75 u/155°, Scythe 200°) must be re-checked in
world units once H is declared — flagged, not faked.

- Through-gaps are real alpha: background/Elyra/enemy visible through
  every inter-shard gap. No bridging pixels, no edge line crossing a
  gap, no resting glow filling a gap.
- Resting gap width **8–14 px source** (≈0.031–0.055 u), widening
  slightly toward the tip. **Grip gap 12–20 px** clear of the glove.
- Hit-frame minimum gap **≥6 px source** (compression floor, §5).
- Stagger: adjacent shards offset laterally 10–20% of shard width,
  misaligned 2–5° from weapon axis, alternating sign. Flush colinear
  shards fuse at phone size even with gaps drawn — FAIL.
- Breathing at combat idle: gaps ±2 px source on the orbit-bob cycle;
  shards lag hand socket 1–2 frames, settling 3→2→1→0 px. Rigidly
  locked = reads solid; never settling = reads debris. Both FAIL.
  Breathing stops during attack startup so anticipation reads.
- Shrink proof: at 25% shrink, resting gaps still show ≥2 px clear
  (8 px × 0.25 = 2 px — the floor is set by this test).

## 5. States: idle / assemble / attack / morph / scatter (B2, B5)

### 5.1 State machine (one place, binding)
`ORBIT (exploration/sanctuary/dialogue) → ASSEMBLE → COMBAT STANCE
(assembled idle) → ATTACK/SKILL/ULT → COMBAT STANCE → SCATTER → ORBIT`

- **Orbit idle:** 12 orbiting. Sanctuary/dialogue pose is always orbit.
  Weapon never sits permanently in hand between fights (§32.2).
- **Assemble trigger:** first basic/skill input, form-switch input, or
  entering combat aggro. Candidate timing: assembly overlaps attack
  anticipation (≈0.18 s candidate, shards stream largest-first, tip
  shard last); the buffered input (200 ms buffer) is never eaten and
  first-attack active timing is not delayed beyond normal startup.
  Exact assemble ticks are a combat-tuning candidate for prototype —
  the art rule is only that travel is visible, never pop-in whole.
- **Combat stance:** assembled form (§3 counts), gaps breathing,
  leftover shards orbiting. Candidate scatter timeout: 4 s after last
  combat action / leaving aggro (tuning candidate, not canon).
- **Scatter:** shards visibly separate and return to orbit (reverse of
  assemble, no fade/scale-to-zero). Death: shards fall out of formation
  to slow orbit. Hit-react: scatter 4–8 px, re-converge. Dash: lag trail
  as broken shard line, never a solid beam/safe lane.

### 5.2 Morph (form switch) — one phase table, in ticks
Canon fixed: **0.35 s morph = 21 ticks @60 Hz, 1.0 s switch cooldown
(starts at morph start — candidate reading, flagged for combat QC),
no i-frames, cancels basic recovery only, never cancels skill startup,
cooldowns persist, shared ult gauge, ult locks form.**
Cast's ms table is deleted; combat's tick table is the single table.
Cast's "held lock pose ≥80 ms" rule is deleted for morph lock (cannot
fit a 2-tick settle); ≥80 ms holds apply only to rest/combat-stance
poses. 7 key poses across the 21 ticks, pixel-snapped positions between.

| Ticks | Phase | Player must see |
|---|---|---|
| 0–5 | Break | Weapon un-stacks along its axis, gaps widen first; no fade/scale-out |
| 6–14 | Orbit | All 12 sweep one shared ring outside face/core; edge-glow crossfades old → white → new; no ring flash/radial burst (morph never masks a telegraph start) |
| 15–19 | Assemble | Shards slot into new allocation, outermost first, gaps close to rest width, never to zero |
| 20–21 | Settle | Overshoot-and-settle + soft tick pitched per form (Dual highest, Scythe lowest); form live |

Buffer total order (candidate, B6): **dash > ultimate > skill >
form-switch > basic.** A basic buffered during ticks 15–21 fires from
the new form on tick 22; sim never attacks half-assembled. Denied
switch (skill startup / ult lock / cooldown) shows grey flash + reason,
never silent. Switching is commitment, never a dodge/cancel exploit.

### 5.3 Attack — swing truth, one joint rule (B2)
The contradiction is resolved as follows; both losing sentences are
deleted (cast's "never a smear / gaps stretch to 1.6× with ghosts only"
and combat's "opaque smear fills the area / gaps close instead"):

- Hit volume is continuous across the swept arc; an enemy in a visual
  gap during active frames **is hit**, deterministically.
- During active frames (~50 ms) a **translucent, segmented smear** —
  one band per shard path — shows the true swept area. Its **outer
  boundary equals the hit arc**; shards render **countable on top** of
  it; telegraph edges render above it. §32.6 reading recorded: smear is
  a motion truth-teller, not weapon mass; the freeze-frame count test
  applies to the shard layer, which stays discrete in the same frame.
- Binary-alpha rule applies to the shard layer; the smear is a separate
  VFX layer with capped alpha (candidate cap for VFX QC) and must not
  fill inter-shard gaps opaquely or white-out the floor.
- Gap behaviour: anticipation = re-spacing (Dual triads counter-rotate;
  Sword blade fans; Scythe crescent opens; finisher spacing widens
  before active frames so reach is honest). Apex gap stretch ≤1.6×
  resting; hit-frame compression ≥6 px source. Recovery = drift back
  to rest gaps; reaching rest gaps = next buffered input can fire.
- Trails are shard ghosts (fading copies of individual shards) **inside**
  the smear budget only. Suppression order under load: decorative
  trails → smear opacity → never telegraphs, never shard silhouettes.
  Basics never outshine the ultimate; no full-screen flash on basics.

## 6. Ultimate — same 12 shards, no echo exception (B3)

- **No echo shards, no over-manifestation spawns.** Ultimate enhancement
  is the orbit leftovers reallocating (§3: Dual +4, Sword +3, Scythe +2)
  plus wider gaps, brighter white edge + element edge, white crystal
  flare over dark dress tones. Orbit count goes to 0 in ultimate —
  that absence is itself the visual tell. Wings/phantom blades/
  greatblade/enlarged crescent are those reallocated shards in wing /
  extension positions; there is no separate simultaneous wing set on
  top of a phantom set (the pool cannot pay for both, and now says so).
- Canon unchanged: Eclipse Requiem enhances current form 12 s (+35%,
  2× cooldown speed, form locked, 400% burst), shared gauge, fill
  45–75 s skilled. Self-damage: modest capped share of health **and/or
  repair-energy debt** (canon and/or restored — combat's HP-only
  narrowing is deleted), spread over the 12 s not front-loaded, floored
  at 1 HP, reduced by upgrades, never lethal/punishing, never a wound
  state, never counted as enemy damage. Exact % is balance tuning.
- Ultimate end: enhancement shards visibly scatter back to orbit
  positions (shatter-to-motes only for VFX motes, never shard fade);
  form unlocks; repair beat unchanged.
- Readability: enhancement shards never cover face/core; wing shards
  stay behind body silhouette; telegraph edges above ultimate glow.

## 7. Skill allocations at 12 (B4 — every skill declares its shards)

Used + waiting = 12 in every row. "Return" is always visible travel
back to the §3 allocation; restack is the recovery visual, not dead
time. Basics column is candidate combat reading for prototype QC.

| Skill | Used | Waiting (visible) | Basics |
|---|---|---|---|
| Dawnbrand Arc (Dual S1, Gate 1A) | 8 (4+4 arc) | 4 orbit | after return |
| Twinfall Cross (Dual) | 8 (4+4 crossing) | 4 orbit | after return |
| Radiant Waltz (Dual S3) | 8 (two broken 4-arcs, never one solid ring) | 4 inner orbit | unavailable during |
| Emberfall Cleave (Sword) | 9 | 3 orbit | after return |
| Cinder Halo (Sword S1) | 7 blade → ring | 2 guard at hand ("empty grip") + 3 orbit | unavailable until restack |
| Forgeheart Aegis (Sword S3) | 12 dome plates | 0 | unavailable during; shield volume continuous incl. allies-in-2.2u coverage, plates gapped, true-radius edge ring shows real area (drawn = true, B2 rule applied to shield) |
| Umbral Lance (Scythe S1) | 6 crescent → lance line, thrown | 4 shaft + 2 orbit | provisional candidate: regrowth per §32.4 from 2 orbit + 2 lent shaft shards = provisional 4-shard crescent until lance shards return and resume orbit/shaft roles; reduced basics during provisional state — combat QC to price, art count stays 12 |
| Grave Orbit (Scythe S3) | 6 crescent orbits as broken crescent | 4 shaft + 2 orbit | unavailable during |
| Reaper's Toll (Scythe) | 10 | 2 orbit | after return |

Player areas (Emberfall line, Grave Orbit path, Halo ring, Aegis dome):
drawn shape = true area, element-edged, distinct from enemy coral
telegraph fill in shape and pattern.

## 8. Palette — exact ramp, validator classification (B7)

Crystal ramp (candidate hexes for Art Bible §4 confirmation; the
classification rule is binding even if hexes are adjusted by QC):
`#FFFFFF` core white · `#F4F2FA` lit facet · `#D8D3E6` shade step ·
`#A9A3C0` deep shade · `#2A2135` dark-plum selout (shade-side edge
only; lit edge open against dark backgrounds).

- The selout/shade ramp above is the **allowed crystal shade ramp**,
  measured as its own budget. **Saturated scarf-purple in the weapon
  layer = 0%** and **red in the idle weapon layer = 0%** — plum/lavender
  ramp pixels are not counted as scarf-purple, and scarf-purple pixels
  are not excused as ramp. Validator classifies by exact ramp membership
  + saturation, not by hue family alone.
- Element edge budgets (candidate thresholds for QC rubric, measured
  and reported either way): Radiance white-gold edge ≤8% of weapon
  opaque pixels; Ember orange-red edge ≤8%, skill/ult frames only;
  Void indigo-black edge ≤12% with white rim present. Edge never
  recolours shard body; no purple/red/gold shard mass; corruption
  purple never Elyra's crystals; red = eyes/gems/telegraph only;
  purple = scarf/lining only.
- White-on-light mitigation is spec, not polish: shade step + selout +
  element rim + soft contact shadow under the assembly. Must survive
  white and light-marble backgrounds (§9).

## 9. Readability — phone + grayscale (candidate tests, NOT RUN here)

Test target POCO X6 Pro 5G is the optimisation/test device, not the
platform. All checks at actual gameplay size with HUD + thumbs, plus
50%/25% shrink, grayscale, busy battlefield, bright/low light,
colour-vision simulation, 0.7 s glance:

1. Freeze-frame: exact §3 counts countable; gaps show background at
   25% shrink (≥2 px clear).
2. Form named from silhouette alone in 0.7 s, **grayscale** (two-short /
   one-long+cross / crescent-on-broken-pole). Needing edge colour = FAIL,
   re-author silhouette, don't recolour.
3. Weapon never merges with white marble, corruption pools, or
   telegraphs (coral/red fill + pulsing edge + shape; ≤6 enemies,
   ≤3 telegraphs, windup floors 0.45/0.60/0.85/1.05 s unchanged).
4. Elyra's face/red eyes/purple scarf/gold halo are first read, weapon
   second. Weapon winning the glance = shrink/dim it.
5. Morph reads break→orbit→assemble at full speed; "she pulled out a
   different sword" = FAIL. Orbit ring (12) does not cover face/core
   or read as clutter in any of 16 directions.
6. Cast side-by-side (Elyra + weapon vs Nia, Maren — a man, reads male —
   enemies, boss, props) at same scale on **white, light marble, dark,
   battlefield**, actual + enlarged, before any production/final words.
   Weapon lengths in §3 are ceilings; oversized forms breaking cast
   proportion read = FAIL.
7. In-engine: sorting walk-test (far-hand blade behind torso, near-hand
   in front, foot-Y sorting, no clipping), camera follow, dash/hit/
   morph in combat, telegraphs unobscured incl. morph/ult overlap.
8. Device proof where applicable before any final claim: VFX/combat
   perf + animation feel, 120 FPS render / 60 Hz sim / 200 ms buffer,
   thermal soak. Editor-only proof does not count for telegraphs.
9. Uncoached probe (Ch.1 Dual only): player says "made of her floating
   crystals/shards" unprompted; "she has two swords" = assembly FAIL.

Benchmark principles (≥3 reference games, principles only, from Cycle 5
combat §8): NieR:Automata floating-weapon silhouette clarity; DMC5
switching as priced commitment; Hades same-weapon aspect grammar;
Genshin mobile shape+element redundancy. Production art batch should
add a pixel-art shard reference before authoring.

## 10. Validator criteria (maker runs; independent QC re-runs)

This pack ships `validate_cycle6_cast.py` + `allocations.json`. It
checks the spec's countable claims (pool, per-state exact counts and
size-class conservation, gap floors, morph ticks, palette budgets,
skill rows, no-solid-furniture flags, spec/JSON agreement, forbidden
superseded claims). It does **not** prove art exists or reads well:
pixel-level checks (binary alpha, flood-fill gap integrity, connected
components == authored count per frame, palette % on real PNGs, pivot/
socket drift, angle-variant template match, oxipng lossless before/after
bytes) apply when frames are authored, and are listed here so the
future validator inherits them. Manual/in-engine/device gates are §9.

## 11. Open / unresolved (labelled, not canon)

- Declared Elyra H (world units) + camera/on-device scale: needed to
  close tip-vs-hit-arc and phone-px conversions (§4).
- 12-count vs integrated C hood-off orbit layer (§1); crystal ramp
  hexes + edge % thresholds (§8); assemble/scatter timings (§5.1);
  switch-cooldown start + buffer order (§5.2); smear alpha cap (§5.3);
  Umbral provisional-crescent basics (§7); ult self-damage exact split
  (§6). All candidate tuning/QC calls, none silently canon.
- Broken-shard states (visibly missing shard shortening forms) and
  Hold-Form radial: deferred design passes, out of scope here.
- Audio: morph/assemble settle ticks pitched per form (Dual highest,
  Scythe lowest), break = 3–4 tiny unstack ticks not one clang; form
  identity audible with eyes on telegraphs. Listening/phone-speaker
  verdict NOT RUN (Neonyne-gated where applicable).
