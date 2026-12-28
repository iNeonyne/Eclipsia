# Cycle 6 Combat — unified 12-shard pool + Q-3/Q-9/Q-5 advance

**Status: candidate-prep only. Q-3, Q-9, Q-5 FAIL-final. Gate 1A 0/2,
Q-1 RED, strictly-final = 10, unchanged.** Maker pack only — no
self-QC verdict, no live integration, no publish/APK/spend. Canon
anchors: §26 white shards, §27 forms/kits/numbers, §32 shard-assembled
identity law. This pack resolves Cycle-5 shard-weapons QC blockers
B1–B7 in one spec; where it proposes (not canon), it says so.

## 1. ONE 12-shard pool (B1 resolved: cast pool wins, combat rewritten)

Elyra has exactly **12 white shards: 4 Large / 5 Medium / 3 Small**
(candidate sizes L 0.26u / M 0.18u / S 0.12u long; no shard ever
rescales). Every form, skill, morph, idle state and ultimate is an
arrangement of those same 12 — **no echo shards, no conjured extras,
ever** (combat.md §6 echo exception deleted; cast "same shards" wins,
per QC B1/B3 and §32.4 regrowth/phantom/wings wording). Machine truth:
`spec/shard-pool.json`, mirrored in copy `ShardPool.cs`; validator
cross-checks JSON == C# and every state sums to 4L/5M/3S = 12.
**Sheet evidence (Cycle-6 delta, `SHARD-SPEC-DELTA.md`):** the
integrated C-hood-off shard layer
(`CRY_ElyraWhiteShards_Sheet_256.png`) measures **exactly 3 shards
per cell** — neither 6 nor 12, and §27 Dual (3–4 per blade) cannot
be built from 3 total. Adopting 12 is therefore **conditional on an
explicit orbit-layer re-author ticket** (12-shard layer, same family/
palette/sockets, face/core never covered, phone clutter test, cast
side-by-side); identity sheet is not silently overwritten, form art
stays placeholder-only (§27.4) until re-author passes QC.

### 1.1 Allocation table (L/M/S per role; every row = 12)

| State | Roles (L/M/S) | Orbit left | Basics |
|---|---|---|---|
| Idle / exploration | orbit 4/5/3 | 12 | assemble-on-input (§3) |
| Morph (orbit phase) | orbit 4/5/3 | 12 | denied |
| **Dual Blades rest** | blade near 1/2/1 + blade far 1/2/1 | 2/1/1 (4) | yes |
| Dawnbrand Arc (S1, Gate 1A) | blades 1/2/1 + 1/2/1 | 4 | no (skill lock) |
| Twinfall Cross (S2) | blades 1/2/1 + 1/2/1 | 4 | no (skill lock) |
| Radiant Waltz (S3) | arc near 1/2/1 + arc far 1/2/1 | 4 | no |
| **Sword rest** | blade 3/3/1 + guard 0/0/2 | 1/2/0 (3) | yes |
| Cinder Halo (S1) | halo ring 3/3/1 + guard empty-grip 0/0/2 | 3 | no until restack |
| Emberfall Cleave (S2) | blade 3/3/1 + guard 0/0/2 | 3 | no (skill lock) |
| Forgeheart Aegis (S3) | dome plates 3/3/3 | 3 | no — blade is the dome |
| **Scythe rest** | crescent 3/2/1 + shaft 1/2/1 | 0/1/1 (2) | yes |
| Umbral Lance flight (S1) | lance 2/1/1 + interim crescent 1/2/1 + shaft 1/2/1 | 0 | no until regrow lock, then yes |
| Reaper's Toll (S2) | crescent 3/2/1 + shaft 1/2/1 | 2 | no (skill lock) |
| Grave Orbit (S3) | orbiting crescent 3/2/1 + shaft 1/2/1 | 2 | no |
| **Ult Dual: Twin Seraphim** | blades 1/1/1 + 1/1/1, phantom 0/2/0 + 0/1/1, wings 1/0/0 + 1/0/0 | 0 | yes, phantom mirrors |
| **Ult Sword: Cinder Sovereign** | greatblade 3/3/1 + guard 0/0/2, wings 0/1/0 + 0/1/0, crown 1/0/0 | 0 | yes |
| Ult Sword + Aegis | dome 3/3/3, wings 0/1/0 + 0/1/0, crown 1/0/0 | 0 | no |
| **Ult Scythe: Pale Harvest** | crescent 3/2/1 + shaft 1/2/1, wings 0/1/0 + 0/0/1 | 0 | yes |

Dual blades are 4 separated segments each (canon §27.3/§32.4 bound
3–4). Sword blade 7 + 2 guard shards, telekinetic grip gap, no hilt.
Scythe crescent 6 overlapping segments + 4-shard gapped shaft.
Ultimate wings are **one real shard per side** (+ crown shard for
Sword) fanned by segmented ghost trails — ghosts are motion trails,
not shards, and are shed first under VFX suppression (§5). Wings have
**no hitbox** and never cover face/core/telegraph edges. Dual phantom
blades are real shards (2+2) taken from orbit + one M from each real
blade (real blades drop 4→3 segments during ult — visible cost of
the phantom pair, and why the ult strains her body). Phantom mirror
hits use the same drawn=strike smear rule (§4).

### 1.2 Per-skill choreography (B4 closed; return path stated)

- **Dawnbrand Arc (Dual S1, 2×110%, CD 5s — the Gate 1A skill):**
  allocation unchanged (8 in blades, 4 orbiting). Two crossing sweeps,
  near blade then far blade; orbit shards flare edge-light only and
  stay in orbit (they are not a third hit). Segmented smear per sweep
  = that sweep's hit arc. Basics locked through recovery; shards
  return to rest gaps, rest-gap arrival = next-input legibility.
- **Twinfall Cross (S2):** blades unchanged, orbit 4 trail as broken
  line (never a solid beam/safe lane); dash-through 3.2u, no i-frames.
- **Radiant Waltz (S3):** both blade sets orbit as two broken arcs
  (4+4) at 1.6u, never merging into one ring (that is Halo's read);
  orbit 4 counter-orbit inside. No basics.
- **Cinder Halo (Sword S1):** 7 blade shards leave to the ring, 2
  guard shards remain as visible empty grip, 3 orbit. Hit area =
  drawn annulus (continuous band incl. gaps, §4); restack is the
  recovery visual; basics unavailable until restack completes.
- **Emberfall Cleave (S2):** sword unchanged; cone 2.4u smear =
  hit cone; burning line 3s drawn shape = true area, Ember-edged,
  pattern distinct from enemy coral fill.
- **Forgeheart Aegis (S3):** blade+guard 9 become dome plates
  (2.2u, 14% max-HP shield 5s, covers allies inside — canon restored,
  QC B4), 3 orbit remain. **Basics unavailable** (she lent the blade),
  form switch denied while dome is up (HUD reason; switching must not
  be a free shield-cancel), dash allowed. Dome protection area is the
  continuous 2.2u disc; plates are gapped but the shield boundary
  ring is drawn continuous so drawn=true (same rule as §4). Burst on
  break/expiry = plates scatter back to sword assembly.
- **Umbral Lance (Scythe S1):** 4 crescent shards (2/1/1) straighten
  and fly; the 2 orbit shards move into the crescent slots, forming a
  4-shard interim crescent (1/2/1) with wider spacing so its tips
  still reach the true arc radius — **regrowth from orbiting shards**
  (§32.4 satisfied, combat "return only" deleted). Basics locked
  until regrow lock, then available on the interim crescent. On lance
  return, flying shards rejoin orbit and interim shards settle back
  to crescent+orbit. No fade-in anywhere.
- **Reaper's Toll (S2):** scythe unchanged, 360° sweep 2.6u smear =
  hit disc band; mark rules per §27.3.
- **Grave Orbit (S3):** crescent 6 orbits twice at 2.4u, shaft 4
  stays with her, 2 orbit; no basics (canon) — visually justified.

### 1.3 Ultimate + self-damage (B3 closed)

Ultimate enhances the current form for 12s (+35%, 2× cooldown speed,
form locked, 400% burst, Ch.8) using **the same 12 shards** (table
above; orbit reaches 0 in every ult — the whole body is committed,
which is the fiction of the cost). Self-damage per canon §3.4:
balanced, never punishing, capped, **never below 1 HP**, no permanent
loss, upgrades reduce it, **health and/or repair-energy debt** (the
and/or restored per QC B3; combat HP-only narrowing deleted).
Working-canon tuning carried from Cycle-5 proposal (not canon):
8%→6.5%→5% max HP, 25% at activation / 75% at end, each instalment
floor-capped at 1 HP, unpayable remainder = repair debt (cap 12),
no hitstun/interrupt, bypasses shield, gauge gain 0 during enhance.
Low-HP ult stays allowed and worth pressing; hoarding degeneracy is
fixed by value, never punishment. Echo-shard shatter beat deleted:
at ult end shards scatter back to form+orbit allocation visibly.

## 2. Morph, buffer, state machine (B5/B6 closed)

- **Morph 0.35s = 21 ticks**, one phase table (combat ticks win,
  cast ms table deleted): break 0–5 (gaps widen first), orbit 6–14
  (all 12 in loose ring outside face/core, edge-glow crossfades via
  white), assemble 15–19 (largest first, tip shard last), settle
  20–21 (overshoot + per-form tick sound). No ≥80ms held lock pose
  inside morph (cast contradiction deleted); lock pose holds at rest.
- **1.0s switch cooldown starts at morph start** (tick 0; earliest
  next morph tick 60). No i-frames, cancels basic recovery only,
  never skill startup, cooldowns persist, ult locks form.
- **Buffer total order (200ms): dash > ultimate > skill > form >
  basic.** Form never eats a dodge/ult/skill; basic buffered during
  assemble/settle fires from the new form on tick 22.
- **Orbit/assemble/scatter state machine:** exploration, sanctuary,
  dialogue, cutscene = **orbit (12 orbiting, no weapon in hand)** —
  §32.2 "never permanent in hand" enforced. Combat stance (enemy
  aggro or attack/skill input) = assembled form + leftover orbit.
  First basic from orbit: assembly overlaps basic startup, shards
  lock by the active frame; if startup < 12 ticks, startup extends
  to 12 ticks as visible anticipation (buffer preserved, no extra
  input latency beyond that floor — candidate tuning). Scatter:
  4s with no aggro → 21-tick scatter to orbit; sanctuary/dialogue
  entry scatters immediately (authored). Hit-react scatters shards
  4–8px source and re-converges; death = slow orbit (respawn itself
  is gameplay-only, never depicted).

## 3. Metrics block (B6 closed; candidate values, one scale system)

Declared reference scales: **42 px/u** (720p-class phone, min
orientation) and **63 px/u** (1080p-class); source art 256 PPU;
candidate Elyra height H = 1.8u (confirm from sheet metadata).
Lengths: Dual blade ≈0.89u (0.49H), Sword ≈1.71u (0.95H), Scythe
extent ≈2.07u (1.15H) — cast ratios kept, combat reach kept, joined
by active extension below.

- **Gaps:** rest through-gap 0.045–0.055u = 11.5–14px source =
  1.9–2.3px @42px/u, 2.8–3.5px @63px/u (combat "≥3px phone" revised
  to ≥2px @720p-ref / ≥3px @1080p-ref — the two specs now agree).
  Hit-frame gap ≥0.035u (9px source). Grip gap 0.05–0.08u
  (13–20px source). Breathing ±0.008u (2px source). Stagger lateral
  10–20% shard width, misalign 2–5°, gaps widen toward tip.
- **Reach honesty:** rest length ≠ hit radius. During active frames
  the flying shards **extend telekinetically** so the outermost tip
  sits exactly on the hit-arc radius (2.35u/120°, finisher
  2.75u/155°, Scythe 200° arcs; Scythe radius candidate 2.6u,
  tuning). Anticipation re-spacing shows the coming radius before
  active frames. Nothing (shard/trail/glow) extends past the arc.
- **Directions:** 16 authored, never mirrored; all silhouette/
  conservation/gap tests run at 16 (combat 8-facing scope deleted).
- **Palette ramp (B7 closed):** crystal body white `#FFFFFF`, shade
  step `#D8D4E8` (pale lavender-grey), selout `#2A1E33` (dark plum,
  shade-side edge only). Validator: exact-ramp pixels allowed with
  measured budget; **saturated scarf-purple = 0, red = 0** in weapon
  layer at idle. Dual idle edge = warm white-gold rim ≤8% (canon
  §27.3 wins over Ch.1 spec idle-white; Sword idle-white unchanged,
  Ember orange skills/ult only, Void indigo-black + white rim).
  Purple = scarf/lining only; red = eyes/gems/telegraph only;
  corruption purple never Elyra's crystals.

## 4. Swing truth (B2 closed: one joint rule)

Hit volume is continuous; the visual has holes; the smear tells the
truth. **Segmented translucent smear:** one band per shard path
(alpha ≤0.35, candidate), visible gaps between bands, opaque shards
rendered countable on top, smear outer boundary exactly = hit arc,
smear under telegraph edges. Cast "never a solid arc" and combat
"opaque fill" both deleted. §32.6 reading (proposal for writers/
coordinator to record): the smear is motion truth-telling, not
weapon mass — freeze any frame and discrete shards with gaps remain
countable above it. Shard ghosts may exist only inside this budget.
Gap-honesty sim test is the arbiter: dummy in a visual gap at active
frames is hit 100%, drawn smear area = hit area (overlay capture).

## 5. Q-3 / Q-9 / Q-5 advance

Invariants: **≤6 live enemies, ≤3 simultaneous telegraphs** (enemy +
boss combined, `TelegraphConcurrency`), windup bands light 0.45 /
standard 0.60 / heavy 0.85 / signature 1.05s, **absolute floor
0.45s** — no attack, difficulty or phase below it; drawn = strike
(single-source `TelegraphVolume` outline + `Contains`); telegraph
edges above floor, player VFX, ultimate glow and weather; player
skills never obscure enemy telegraphs.

- **Q-3 (telegraph truth):** Cycle-5 checker-parity fix carried and
  re-pinned (dark share Light 16/48, Standard 48/80, Heavy 80/160,
  Signature 96/192; every 4×4 window both tones, minor ≥1/3).
  Drawn=strike re-sampled this cycle (circle/ring/cone/line × 16
  rotations; mismatch only in chord band ≤0.0019u, sagitta bound
  0.00241u). Fill area metric ≥1.4 every tier incl. CVD simulation
  (validator). Wall-clip remains a communicated exception (strike
  wall-stops, drawn clips), ring/pool exempt.
- **Q-9 (Signature): DEFECT FOUND + FIXED ON COPY.** The magenta
  Signature hue (then 0.85/0.08/0.35) existed only in the Python contrast
  model; `TelegraphView.SetProgress` always drew the standard coral,
  so Signature's measured 1.724:1 described a colour nothing
  rendered. Fix: hue moved to Core `TelegraphPalette.SignatureFill*`
  (single source), view aliases it and selects by stored tier,
  C# self-test pins separation from coral. Hue retuned on copy to
  0.80/0.22/0.45 (candidate): old hue CVD fill-area measured 1.231
  (protan/near-black, under 1.4); new hue 1.46 CVD / 1.80 area /
  1.74 grayscale vs coral, green-channel Δ0.22. Signature keeps
  double edge + 12 ticks + densest checker (0.78) + 1.05s windup +
  ring 1.8/4.2 (drawn annulus 1.5..4.5, safe centre = step in).
  Dark-magenta vs corruption-purple confusion remains a human-read
  risk — NOT RUN.
- **Q-5 (VFX):** suppression order fixed: ambient/weather → shard
  ghosts/trails → smear opacity → **never** telegraph edges, shard
  silhouettes, boss active edges. Budgets (vfx-deep-merge, verify on
  device): basic ≤0.05 FSE, skill ≤0.25, ultimate ≤0.8 brief, boss
  signature ≤0.6, whole-frame ≤1.5 sustained. Shard ghosts capped
  12 shards × 3 ghosts = 36 quads. Cycle-5 Q-5 wiring validator
  result carried (PASS pack-consistency, FAIL-final); no new wiring
  claimed this cycle.

### Readability evidence (headless proxy, on copy)

`evidence/` renders (internal only, not screenshots to Neonyne):
tiers × grounds, grayscale, CVD deutan/protan/tritan, 25% phone
shrink — generated from the Core pattern/palette values by
`tests/make_evidence.py`. Validator numbers: fill area worst-case
and CVD worst-case per tier, Signature-vs-Standard grayscale/CVD
ratios, edge widths 2.31–4.41px @42px/u. Human phone/grayscale/CVD/
muted read, checker moiré, dark-cell-as-hole misread: **NOT RUN**.

## 6. Benchmark (≥3 reference games, developer sources first)

Principles only; no proprietary expression copied.

- **NieR:Automata (PlatinumGames)** — producer/director interviews:
  2B's weapons float behind her, held by magnetic fields, usable as
  swords and thrown; pod floats as a separate system. Principle:
  floating ≠ vague when silhouette + swing arc are exaggerated and
  consistent; a thrown weapon that returns is legible body language.
  Eclipsia: allocation silhouette + segmented-smear truth + Umbral
  regrow/return. Falsifiable test: uncoached player describes the
  weapon as "made of her floating crystals", not "she has swords".
- **Hades (Supergiant)** — creative director Greg Kasavin interview:
  Weapon Aspects "dramatically affect playstyle and look really
  distinct"; developer thread: each aspect should "feel like an
  entirely new weapon". Principle: same object, distinct grammar,
  identified by silhouette/motion before colour. Eclipsia: one pool,
  three arrangements (two-short / one-long / crescent). Test:
  grayscale 0.7s form-naming at phone size, 16 directions.
- **Final Fantasy XVI (Square Enix)** — producer/director/combat
  director interviews: Eikon ability wheels cycle in real time,
  abilities speak to the narrative, seamless switching chains
  actions. Principle: form-switch as expressive commitment with
  story meaning, priced by rules not free safety. Eclipsia: morph
  cancels basic recovery only, no i-frames, 1.0s cooldown, ult lock.
  Test: switch into a telegraphed hit — Elyra takes it mid-morph;
  buffered basic fires from the new form after settle.
- **Final Fantasy XIV (Square Enix, telegraph caution)** — producer
  accessibility interview coverage: ground AoE markers hard to read
  against matching palettes / for colour-blind players; pattern
  overlays added where colour alone failed. Principle: never
  hue-only danger; pattern + edge + shape redundancy. Eclipsia:
  two-tone edge, checker fill, ticks, double-edge Signature. Test:
  CVD-simulated + grayscale validator ratios ≥1.4 area metric and
  human read on device (NOT RUN).

Sources (developer interviews via press): Game Informer NieR/
Platinum and FFXVI team interviews; Game Rant Hades/Kasavin
interview; PCGamesN FFXIV/Yoshida accessibility interview. URLs in
README.

## 7. Gate 1A scope + NOT RUN

Gate 1A = **Dual Blades + Dawnbrand only** (Ch.1): allocation
8 + 4 orbit, idle-orbit → assemble, morph not yet available (one
form, Form button hidden until Ch.2), placeholder form art only.
Sword/Scythe/ult rows are spec-ahead; do not build into Gate 1A.

NOT RUN (never PASS): Unity compile, C# self-tests in-engine,
in-engine captures/readability/occlusion/wall-clip, device
FPS/thermal/touch, human phone/grayscale/CVD/muted read, uncoached
playtest, cue listening, orbit-ring face/core clutter at 12 shards,
sheet-count verification of the pool. FAIL-final stands until
independent QC + those pass. Maker only; independent QC owed.
