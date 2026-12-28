# Eclipsia Cycle 5 — Shard-Assembled Weapons — Independent QC

**Verdict: FAIL (candidate pack, as a unified buildable spec). Do not build
art/code from combat.md + cast.md together, and do not promote anything.**
The direction and canon §32 pass; the two maker specs are each strong alone
but mutually exclusive on the central mechanism (how many shards exist and
where they are), so a maker following both cannot produce one asset.
Status remains **candidate**; form art remains placeholder-only (§27.4).

Checker did not make any part of this pack. Checked: `combat.md`, `cast.md`,
`canon.md` in this folder against gdd-canon §3.4, §26, §27, §32 (heading
verified at `gdd-canon.md:3150`), `crystal-forms/DESIGN.md`, Art Bible doc 04
crystal-forms block, and the six §32 pointers canon.md claims (all present at
the stated lines: README:115, AGENT:150, 00:141, 03:39, 04:134, DESIGN:8).

## Sub-verdicts

| Part | Verdict | Why |
|---|---|---|
| canon.md / §32 identity law | **PASS** | Faithful to Neonyne direction, no §27 kit/number/unlock change, precedence rule (§32 physical identity, §27 kits) is clear, freeze-frame acceptance test is checkable. Pointers verified. |
| combat.md | **FAIL as-is (fixable)** | Best telegraph/gap-honesty treatment in the pack, but its 6-shard conservation contradicts cast, §32.4 Umbral regrowth, and its own skill-allocation contract is incomplete (below). |
| cast.md | **FAIL as-is (fixable)** | Best gap/palette/validator treatment, but its 12-shard pool contradicts combat, its trail rule contradicts combat's smear-truth rule, and it specs no skill choreography. |

## Blockers — exact fixes required

### B1. Shard pool: 6 vs 12 (the headline conflict)
- combat §1: **exactly 6 primary shards total**, all in the weapon
  (Dual 3+3, Sword 4+2, Scythe 4+2), none left orbiting; "existing
  idle-orbit count".
- cast §2/§4: **fixed pool of 12 (4L/5M/3S)**; Dual 8 in weapon + 4 orbiting,
  Sword 9 + 3, Scythe 10 + 2.
- Canon settles neither: §32 sets no pool count; §27/§32.4 fix only Dual at
  3–4 segments per blade (both specs satisfy that bound, at opposite ends).
  Combat's "existing" anchor traces to research (`level-vfx.md` idle orbit:
  6 shards — same line also says "small purple glow", since superseded by
  §26 palette law), not to canon or a verified integrated C-hood-off layer
  count. Cast at least labels 12 a candidate to confirm; combat presents 6
  as settled fact. Neither is verified against the approved sheet.
- Consequences that make this blocking, not cosmetic: morph choreography
  (6 vs 12 shards in the orbit ring — face/core coverage and clutter differ),
  weapon lengths (cast Dual 0.55H / Sword 0.95H / Scythe 1.15H are built
  from 8/9/10 segments; combat's 6 uniform, never-rescaled shards cannot
  reach those lengths at cast's shard sizes, and combat gives no lengths),
  size grammar (combat: no shard ever changes size; cast: L/M/S classes,
  forms differ partly by which sizes they take), and every skill allocation.
- **Fix:** coordinator picks ONE pool (recommendation below), then the losing
  spec is rewritten to it — allocations, lengths, morph, validator counts.
  Verify the pick against the integrated C-hood-off orbit layer first; if
  the sheet's count differs from both, the sheet/identity wins or is
  re-authored explicitly, not silently.
- QC recommendation: **12-pool (cast) is the safer base**, because §32.4
  already canonises leftover orbit shards ("Umbral Lance … regrows from
  orbiting shards", DESIGN.md same) and phantom blades / greatblade / wings
  as "larger shard arrangements" — a 6-total pool has nothing left to regrow
  from and forces combat's echo-shard exception (B3). But 12 must then prove
  the orbit ring doesn't cover face/core or read as clutter at phone size,
  and combat's conservation/countability tests must be re-run at 12. If
  coordinator instead picks 6 for countability/perf, §32.4's regrowth
  wording and cast lengths/allocations must be revised in the same ticket —
  not left contradicting.

### B2. Swing truth: opaque smear vs shard ghosts (direct contradiction)
- combat §3: during active frames an **opaque ~50 ms arc smear fills the
  swept area between shards** so drawn shape = true (continuous) hit shape;
  if smear is cut, gaps must close instead. This is the correct fairness
  instinct and matches the recorded VFX telegraph FAIL lesson.
- cast §3: trails are **shard ghosts, never a solid arc/ribbon blade-smear**;
  gaps *stretch* to ~1.6× at swing apex. Followed literally, enemies are hit
  in visibly empty gaps — exactly the drawn≠true failure combat forbids.
- But combat's opaque fill also collides with §32.6: freeze *any* frame,
  discrete shards with gaps must be countable. An opaque smear frame is a
  solid arc in a still.
- **Fix:** one joint rule, e.g. a translucent, segmented smear (one band per
  shard path, shards rendered countable on top, smear under telegraph edges)
  whose outer boundary equals the hit arc, with an explicit §32.6 reading
  for active frames (smear = motion truth-teller, not weapon mass) recorded
  in both specs; or gap-closing on active frames with cast's stretch rule
  deleted. Either way delete the losing sentence, and keep combat's
  gap-honesty sim test (§7.3) as the arbiter. Cast's ghost trails may remain
  only inside that budget, with combat's suppression order (trails shed
  first, telegraphs/shard silhouettes never).

### B3. Ultimate shard source: echo shards vs same shards
- combat §6: wings/phantom blades/greatblade/enlarged crescent are extra
  **echo shards** (smaller, translucent), over-manifestation = self-damage
  fiction. cast §3: ultimate is **same shards**, wider gaps, "no extra
  weapon appearing". §32.4: phantom blades/greatblade/wings are "larger
  shard arrangements" — larger than what, from where, is exactly what's
  undecided. Translucent smaller echoes also strain §32.6 countability and
  cast's binary-alpha rule (translucent = semi-transparent pixels, which
  cast's validator bans outright).
- **Fix:** decide with B1. Under 12-pool, spec ult allocations from pool +
  orbit leftovers per form (Dual has 4 spare, Sword 3, Scythe 2 — phantom
  blades + wings simultaneously must be shown to fit, or wings shrink).
  Under 6-pool, echo shards need a canon-visible exception: count/size cap,
  alpha treatment reconciled with binary-alpha, and §32.6 test wording.
  Also combat §6 narrows §3.4 cost to HP-spread-only; canon says "modest
  share of health **and/or repair-energy debt**" — restore the and/or or
  get the narrowing decided explicitly. (Combat's never-below-1HP, capped,
  reducible, no-hoarding-by-punishment reading is otherwise faithful.)

### B4. Skill allocations incomplete / one canon conflict
Combat's own contract (§1.2: every skill declares which shards, where the
rest wait, how they return) is not met by the pack:
- **Dawnbrand Arc** — the only Gate 1A skill (Dual S1) — is specced by
  neither file (cast §8 defers it; combat omits it). Twinfall Cross,
  Emberfall Cleave, Reaper's Toll also have no allocation. Gate 1A cannot
  be built from this pack.
- **Umbral Lance:** combat says the 4 crescent shards fly and *return*,
  "never by new shards fading in"; §32.4/DESIGN say the blade *regrows from
  orbiting shards*. Direct conflict; resolve with B1 and align §32.4 or
  combat, not both standing.
- **Forgeheart Aegis:** combat puts all 6 into the dome but doesn't say
  whether basics are available during the 5 s shield, drops canon's
  allies-in-2.2u coverage, and doesn't apply gap-honesty to the dome
  (continuous shield area vs gapped plates — same drawn=true question as B2).
- Cinder Halo / Grave Orbit / Radiant Waltz allocations exist only in
  combat's 6-count; cast must restate them at the chosen pool (e.g. Halo
  leaves guard + orbit shards visible as the "empty grip" read).
- **Fix:** one allocation table covering all 9 skills + 3 ults + idle +
  morph at the chosen pool: shards used / shards waiting / return path /
  basics allowed? / hit-or-shield area vs drawn shape. No skill ships
  without a row (combat's rule, applied to combat).

### B5. Idle state vs §32.2 "never permanent in hand"
§32.2: shards scatter back to orbit after use; weapon must never "sit
permanently in her hand between fights". Both specs define rest as the
assembled form (combat idle breathing in-form; cast phase 0 assembled +
leftover orbit) and neither specs when assembly dissolves (exploration,
sanctuary, post-combat timeout), nor what the first basic from orbit costs
(instant assemble? morph time? startup?). A maker will ship a permanently
held weapon by default.
- **Fix:** state machine in one place: orbit (exploration) → assemble
  trigger/timing → combat stance → scatter trigger/timing; first-attack
  latency from orbit priced so it never eats the 200 ms buffer feel;
  sanctuary/dialogue pose = orbit.

### B6. Metrics that cannot be checked against each other
- Gap width: combat ≥3 px *at phone resolution*; cast 8–14 px *source at
  256 PPU* (≥2 px after 25% shrink), hit-frame ≥6 px source, grip gap
  12–20 px source. No camera zoom / on-device Elyra height is declared, so
  nobody can verify these are the same gap. Breathing likewise (±few px
  phone vs ±2 px source).
- Reach: combat outermost tip = hit-arc radius (2.35u/120°, finisher
  2.75u/155°, Scythe 200° — numbers trace to design-specs, fine) but cast
  lengths are in body-height H with H undeclared in world units, so
  tip-vs-arc honesty is unverifiable. Dual finisher cross and Scythe
  pull-in reach also unmapped.
- Directions: combat tests 8 facings; cast/canon (§26 deferred target)
  require 16 authored, never mirrored. Combat's silhouette/conservation
  tests must run at 16 or explicitly scope to a greybox subset.
- Morph phase timing differs (combat break 0–5t/orbit 6–14t/assemble
  15–19t/settle 20–21t vs cast 0–70/70–200/200–300/300–350 ms) — both sum
  to 0.35 s but key poses won't match. Cast also internally contradicts:
  lock phase is 50 ms but §3/§7 require held lock poses ≥80 ms.
- Buffer priority: combat slots form-switch "below dash" but never orders
  it vs ultimate/skill/basic; switch-cooldown start (morph start vs end)
  is asserted, not canon. State the total order and cooldown start.
- **Fix:** single metrics block: declared H in u, camera/on-device scale,
  gap/grip/breathing in source px *and* world units *and* on-device px,
  tip radius per form/finisher vs hit arc, 16-direction test scope, one
  morph phase table in ticks, total buffer order. Fix cast lock-hold
  contradiction (≥80 ms hold cannot fit a 50 ms lock inside 0.35 s —
  drop the hold rule for lock or re-phase).

### B7. Palette validator vs its own selout/shade
Cast requires a **dark-plum selout** and **pale lavender** shade step, then
validates **purple pixels in weapon layer = 0**. Plum/lavender are purple
hues; the validator as written fails the spec's own outline (or invites
threshold gaming). §26: purple = scarf/lining only, never crystals.
- **Fix:** name the exact selout/shade ramp values (from Art Bible §4),
  classify them in the validator as the allowed crystal shade ramp with a
  measured budget, and keep saturated scarf-purple at 0. Same for combat's
  unspecified "dark selout". Also settle Dual idle edge: canon/cast have
  warm white-gold edge light at idle; Ch.1 asset spec says idle blades
  white — pick one and note it (Sword idle-white is already unambiguous).

## What passes (keep)

- §32 identity law + pointers; precedence §32 vs §27; no kit/number/unlock
  drift anywhere in the pack (chains, morph 0.35 s/21t, 1.0 s cooldown, no
  i-frames, cooldown persistence, shared gauge, 12 s ult lock, weakness
  ×1.35/×0.65, DPS parity ±10%, Gate 1A = Dual + Dawnbrand only).
- Palette law otherwise: white shard bodies, element edge only (Radiance
  white-gold, Ember orange skills/ult only, Void indigo-black + white rim,
  never corruption purple, red = eyes/gems/telegraph), separate layer,
  never cover face/core, no hilt/furniture/scabbard, telekinetic grip gap.
- Telegraph protection: ≤6 enemies / ≤3 telegraphs, windup floors
  0.45/0.60/0.85/1.05, drawn=true radius, telegraph edges above player VFX
  incl. ultimate, morph must not mask telegraph start, white-on-light
  mitigation (selout + shade step + contact shadow, 4-background test).
- Readability method: silhouette-before-colour, greyscale form-naming,
  phone-size + shrink + 0.7 s glance tests, uncoached "made of her shards"
  probe, conservation frame-step test, device proof for VFX/telegraph/perf,
  maker-never-self-QCs, candidate labelling throughout. Benchmark principles
  (combat §8, ≥3 games) satisfy the studio rule at spec level; cast §8's
  "no benchmark run" should point at combat §8 once unified, and production
  art still wants a pixel-art shard reference added.

## Re-QC criteria

Resubmit as ONE unified spec (or two specs with zero contradictory numbers):
B1 pool decision recorded + losing spec rewritten; B2 single swing-truth
rule; B3 ult allocation at chosen pool; B4 full 9-skill + 3-ult allocation
table incl. Dawnbrand; B5 orbit/assemble/scatter state machine; B6 single
metrics block; B7 palette ramp values + validator classification. Then
independent re-QC of consistency, followed by the pack's own prototype tests
(silhouette, conservation, gap-honesty, telegraph-protection on device)
before any production/final language. Until then: **candidate, FAIL to
build from, PASS as direction.**
