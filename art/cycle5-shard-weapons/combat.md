# Eclipsia Cycle 5 — Shard-Assembled Weapons (COMBAT maker pack)

**Status: CANDIDATE design/spec only.** No live code integration, no art
promotion, no canon change. Neonyne identity direction (Cycle 5 add-on):
weapons are **made of Elyra's flying shards** — visibly shard-assembled,
never solid conventional weapons. This pack specifies how that identity
survives combat readability, telegraph fairness and the ultimate's
self-damage. It does not replace canon §27 / `crystal-forms/DESIGN.md`
(form kits, numbers, unlocks stay); it is the assembly layer on top.

Skills used: `eclipsia_game_dev` (combat/forms routing →
`design-specs.md`, `encounters-balance-merge.md`, `vfx-deep-merge.md`).
Canon anchors: gdd §26 white crystals, §27 crystal forms, §3.4 ultimate
self-damage (balanced, never punishing, never below 1 HP).

---

## 1. The one rule everything hangs on: shard conservation

Elyra has **exactly 6 primary shards** (the existing idle-orbit count).
Every weapon is those same 6 shards, rearranged. Nothing spawns, nothing
despawns, nothing is sheathed or drawn from nowhere.

Why this is the identity, not a detail:

- The player must be able to *count* the same body parts becoming a
  different weapon. That is what "made of her flying shards" means in
  play; a solid blade with crystal texture fails the direction even if
  it looks pretty in a still.
- Conservation gives free storytelling: a broken/missing shard (crystal
  damage) visibly shortens every form; repair visibly completes them.
- Conservation caps VFX/perf honestly: 6 hero shards + capped trails,
  pooled, one atlas family. No form may quietly add decorative shards
  to look bigger — size comes from spacing and pose, not extra parts.
  (Sole exception: ultimate echo shards, §6, which is exactly why the
  ultimate costs her body.)

### 1.1 Allocation per form (same 6, different grammar)

| Form | Allocation of the 6 | Silhouette grammar |
|---|---|---|
| **Dual Blades** (Radiance) | 3 + 3, one triad floating at each hand | Two short separated-segment blades; gaps *inside* each blade are the read |
| **Sword** (Ember) | 4 stacked as segmented blade + 2 as crossguard pair; telekinetic grip, **no hilt, no handle shard** | One long straight segmented line; the floating gap between hand and guard sells "assembled, not held" |
| **Scythe** (Void) | 4 curved as overlapping crescent blade + 2 as segmented shaft | One crescent arc on a broken line; blade shards overlap like scales, shaft shards never touch |

Rules for all three:

- **Gaps are mandatory and sized, not implied.** Adjacent shards in a
  form keep a visible air gap at gameplay camera distance (target ≥3 px
  at phone resolution in the assembled rest pose; see §4 test). If a
  pose closes the gaps, it reads as a solid weapon and fails review.
- **No shard changes size between forms.** A shard is a body part; it
  may rotate and translate, never scale to fit a form. Forms differ by
  arrangement and spacing only. (Ultimate echo shards are smaller and
  translucent precisely so they don't read as body parts — §6.)
- **Shard orientation carries the edge.** Each shard's long axis aligns
  to the weapon's cutting direction; the element edge-glow lives on the
  cutting rim only (Radiance warm white-gold, Ember orange on
  skills/ult only with idle blade white, Void indigo-black edge with
  white rim — never corruption purple, never red: red is eyes/gems/
  enemy telegraph only, purple is scarf/lining only, crystals are white).
- **Idle ≠ assembled-flat.** At rest in a form, shards hold the weapon
  shape with a slow ±few-px breathing offset along the weapon axis, so
  the assembly looks *held together by her*, not welded. No idle trails
  (existing rule); breathing stops during startup so anticipation reads.
- **Never cover face or core** (existing invariant) in any form, morph
  pose, or skill pose. Morph orbit radius keeps shards outside the
  face/core silhouette in all 8 facings.

### 1.2 Skills lend shards — and must give them back visibly

Existing kit already does this; the assembly spec makes it a contract:

- **Cinder Halo (Sword S1):** the 4 blade shards leave to form the ring;
  the 2 guard shards stay at her hand as a visible "empty grip" so the
  player sees the sword is *lent out*, then shards return and restack.
  Basics are unavailable until restack completes (already implied by
  recovery; make the restack the recovery visual, not dead time).
- **Umbral Lance (Scythe S1):** the 4 crescent shards straighten into
  the lance line and fly; the 2 shaft shards remain. Blade regrows by
  the lance shards returning — never by new shards fading in.
- **Grave Orbit (Scythe S3):** the 4 blade shards orbit as a broken
  crescent (gaps visible at orbit radius); shaft pair stays with her.
  No basics during it (existing) — now visually justified: she has no
  blade, she *lent* it.
- **Radiant Waltz (Dual S3):** both triads orbit as two broken arcs,
  never merging into a solid ring (a solid ring would read as Cinder
  Halo and blur form identity).
- **Forgeheart Aegis (Sword S3):** all 6 form the dome as separated
  plates with gaps; dome is a shard shell, not a bubble. Burst on
  break/expiry = shards scatter back to sword assembly.
- Any future skill that uses shards must declare its allocation
  (which of the 6, where the rest wait, how they return) in its spec.
  A skill with no allocation answer does not ship.

---

## 2. Morph timing (form switch)

Canon fixed points, not reopened: **0.35 s morph (21 ticks @60 Hz),
1.0 s switch cooldown, no i-frames, cancels basic recovery only, never
cancels skill startup, cooldowns persist across forms, shared ult
gauge, ultimate locks form for 12 s.**

Assembly choreography inside the 21 ticks (candidate tuning):

| Ticks | Phase | What the player sees |
|---|---|---|
| 0–5 | **Break** | Weapon un-stacks: shards separate along the weapon axis, gaps widen first — the weapon *comes apart* before it moves |
| 6–14 | **Orbit** | 6 shards sweep one shared orbit around Elyra (outside face/core), element edge-glow crossfades old → white → new |
| 15–19 | **Assemble** | Shards slot into the new form's allocation, outermost shard first, gaps closing to rest size but never to zero |
| 20–21 | **Settle** | 2-tick overshoot-and-settle along the axis + soft tick sound; form is live |

- **Input:** morph is buffered under the normal 200 ms buffer;
  buffer priority stays dash > ultimate > skill > basic, with form
  switch slotted below dash (switching must never eat a dodge).
  A basic pressed during ticks 15–21 is buffered and fires from the
  new form on tick 22 — the player feels "switch into attack", the sim
  never attacks with a half-assembled weapon.
- **Vulnerability is the price, stated plainly:** no i-frames, Elyra can
  be hit mid-morph, and the morph does not move her. The 1.0 s switch
  cooldown starts at morph start, so earliest next morph is tick 60.
  Switching is for weakness/utility (×1.35 / ×0.65, nothing immune),
  priced as a commitment — never a dodge, never a cancel exploit.
- **Denied states show why** (existing HUD rule): during skill startup,
  during ultimate lock, during switch cooldown — grey flash + reason,
  never silent. During ultimate the Form button shows the lock, because
  the enhanced assembly *is* the ultimate (§6).
- **Audio:** break = soft crystal unstack (3–4 tiny ticks, not one
  clang), orbit = faint whoosh, settle = single clear tick pitched per
  form (Dual highest/fastest, Scythe lowest). Form identity must be
  audible with eyes on the telegraphs.

---

## 3. Attack readability: gaps must not lie

The central fairness problem of shard weapons: **the visual has holes,
the hit volume must not** — and the player must be able to tell.

- **Hit volume is continuous** across the assembled weapon's arc
  (existing swept-arc rule: 2.35 u / 120°, finisher 2.75 u / 155°,
  Scythe 200° arcs; one hit per target per swing, queried each tick).
  An enemy standing in a visual gap between two shards during the
  active frames **is hit**, every time, deterministically.
- **The smear tells the truth the shards can't.** During active frames
  the existing ~50 ms opaque arc smear fills the swept area between
  shard positions, so the *drawn* strike shape equals the *true*
  strike shape (telegraph-truth rule applied to the player). Shards
  snap to arc end the same frame the smear ends. If the smear is ever
  cut for perf, the gaps must close during active frames instead —
  one of the two truth-tellers is always present. This is the exact
  failure already recorded for VFX telegraphs ("drawn shape ≠ strike
  shape" FAIL); shard weapons do not get to repeat it.
- **Reach honesty:** the outermost shard tip defines max reach; no
  shard, trail or glow extends beyond the hit arc's radius, and the
  finisher's larger arc is shown by shards visibly spacing wider
  (allocation stretches) *before* active frames, in anticipation.
- **Anticipation = re-spacing.** Startup poses pull shards slightly
  apart/back along the swing axis (Dual: triads counter-rotate; Sword:
  blade shards fan a few degrees; Scythe: crescent opens). The player
  reads "about to swing, this wide" from shard spacing before colour
  or motion. Recovery = shards drift back to rest gaps; the moment
  rest gaps are reached is the moment the next buffered input can fire
  — recovery length is legible without a UI bar.
- **Silhouette before colour** (existing rule): Dual = two short broken
  lines, Sword = one long broken line, Scythe = crescent-on-broken-line.
  A player (and a reviewer screenshot) must name the form from a
  greyscale silhouette at phone size. Element colour confirms, never
  carries, the identification — this also protects colourblind play.

---

## 4. Telegraph fairness (enemy side, unchanged and protected)

Shard spectacle is subordinate to enemy telegraphs. Existing invariants
stand: ≤6 live enemies, ≤3 simultaneous telegraphs, windup floor
0.45 s (light 0.45 / standard 0.60 / heavy 0.85 / signature 1.05),
coral/red fill + bright edge pulse + shape/pattern, drawn radius =
true hit radius, telegraphs above floor decals and never hidden under
player VFX.

Shard-specific protections:

- **Player VFX budget per form** (existing §27.4 rule, now concrete):
  basic swing smear ≤ the arc area only, no full-screen flash on
  basics; skill VFX may not cover a telegraph edge for more than the
  impact frames; ultimate is the one big effect and still may not
  white-out the floor — telegraph edges render above ultimate glow.
  Suppression order under load: decorative trails → smear opacity →
  never telegraphs, never shard silhouettes.
- **White-on-light problem:** white shards over white marble/light
  floors (first-area palette) can vanish — and a vanished weapon reads
  as "no attack happening". Mitigation is part of the spec, not polish:
  dark selout edge on shards (palette-checked), element rim on the
  cutting edge, and a soft contact shadow under the weapon assembly.
  Must pass on white, light marble, dark and battlefield backgrounds
  (existing cast side-by-side backgrounds) at actual phone size.
- **Morph never masks a telegraph start.** The orbit phase keeps shards
  at body radius; no ring flash, no radial burst on switch. A telegraph
  that begins during a morph is exactly as readable as one that begins
  during idle — tested explicitly (§7).
- **Twinfall Cross / dash-through honesty:** no i-frames (existing);
  passing through a telegraph hurts. The shard trail during the dash
  is a broken line (two triads), never a solid beam that could read as
  a safe lane.
- **Burning ground / orbit rings** (Emberfall line, Grave Orbit path)
  are player areas: drawn shape = true area, element-edged, and
  visually distinct from enemy coral fill in shape *and* pattern, so a
  player standing in their own fire never mistakes it for danger or
  vice versa.

---

## 5. Form identity summary (assembly view)

| | Dual Blades — Radiance | Sword — Ember | Scythe — Void |
|---|---|---|---|
| Allocation | 3+3 at hands | 4 blade + 2 guard, floating grip | 4 crescent + 2 shaft |
| Chain (canon) | 4 hits / 0.92 s, step-in each hit | 3 hits / 1.16 s, wide safe arcs | 3 hits / 1.45 s, 200° arcs, finisher pull-in |
| Assembly tell | Triads counter-rotate in anticipation | Blade shards fan, guard pair counter-tilts | Crescent opens/closes like a claw |
| Lends shards in | Waltz (both triads orbit, stay two arcs) | Halo (blade leaves, empty grip remains), Aegis (all 6 = dome plates) | Lance (crescent straightens & flies), Grave Orbit (crescent orbits, shaft stays) |
| Weakness the assembly shows | Short reach — tips visibly near her hands | Committed — long line, slow re-spacing | Long recovery — crescent re-opens slowly |
| Sound pitch | Highest, fastest ticks | Middle, single clear ring on settle | Lowest, hollow tick |

DPS parity ±10% over 60 s incl. skills (canon §27.4); identity from
shape/range/utility and now assembly grammar, never raw output. No form
mandatory for any boss; weakness rewards switching, resistance never
walls.

---

## 6. Ultimate and self-damage interaction

Canon: Eclipse Requiem enhances the current form for 12 s (+35%,
2× cooldown speed, form locked, shard wings, 400% burst), gauge shared,
fill 45–75 s skilled, **self-damage balanced/never punishing, capped,
never below 1 HP, no permanent loss, upgrades reduce it** (§3.4).

Assembly reading of that cost — the fiction and the mechanic agree:

- **The ultimate over-manifests shards.** The 6 primary shards stay in
  the weapon; the wings and form enhancements (Twin Seraphim phantom
  blades, Cinder Sovereign greatblade stack, Pale Harvest enlarged
  crescent) are **echo shards**: smaller, translucent, white with
  element rim. She is holding together more crystal than her body
  normally carries — that strain *is* the self-damage. When the
  ultimate ends, echo shards shatter into motes (never fade), visible
  body damage remains, repair energy fixes it (existing beat).
- **Cost shape (candidate tuning, for balance ticket to price):**
  a modest capped share of max HP paid as integrity strain over the
  12 s (not a front-loaded spike that punishes pressing the button),
  floored at 1 HP, reduced by ultimate-track upgrades, never lethal,
  never opens a wound/bleed state, never counted as enemy damage for
  any "damage taken" trigger. Exact % is tuning data; the *shape*
  (spread, capped, floored, reducible) is the spec.
- **Low-HP honesty:** because of the 1 HP floor, ulting at near-death
  is allowed and must feel worth it (canon: cost is flavour + repair
  beat, not a reason to hoard). Guard against the degenerate read
  "always save ult for 1 HP" by value, not by punishment: the burst +
  12 s enhancement is worth more at healthy HP because she can stay in
  and spend it; telemetry checks ult-at-low-HP share (§7). Do **not**
  add a minimum-effective-cost or low-HP benefit cut without a Neonyne
  decision — canon says never punishing.
- **Form lock is assembly lock:** switching is denied because the echo
  shards are keyed to the current allocation; HUD shows the lock reason.
  Cooldowns keep ticking at 2× for the locked form's skills; other
  forms' cooldowns tick normally (no rotation exploit, existing rule).
- **Readability under ultimate:** echo shards never cover face/core,
  wings stay behind the body silhouette, telegraph edges render above
  ultimate glow (§4). Biggest effect in the game, still not allowed to
  hide the floor.

---

## 7. Prototype & test criteria (candidate → proven)

No live integration in this pack. When a prototype ticket is approved,
it proves the assembly layer in this order; each step has a fail state.

1. **Silhouette test (still):** greyscale captures of the 3 assembled
   forms, 8 facings, phone size, on white / light marble / dark /
   battlefield. Pass: form named correctly from silhouette alone;
   gaps ≥3 px visible in rest pose; face/core uncovered. Fail = gaps
   close or forms blur → re-space allocations before any animation work.
2. **Conservation test (video):** morph Dual→Sword→Scythe→Dual at
   60 Hz capture, frame-stepped. Pass: exactly 6 primary shards in
   every frame, no pop-in/out, no scale change, break→orbit→assemble→
   settle inside 21 ticks, settle tick audible per form.
3. **Gap-honesty test (sim):** training dummy placed in a visual gap
   between shards at active frames, all 3 forms + finishers. Pass:
   hit registers 100% deterministically; smear drawn area = hit area
   (overlay capture). Any whiff-through-gap = FAIL, fix smear/gaps.
4. **Telegraph-protection test:** worst case — 6 enemies, 3 telegraphs,
   morph + skill + ultimate overlapping telegraph starts, on the test
   device after thermal soak. Pass: every telegraph edge readable in
   every frame; 120 FPS render / 60 Hz sim held; suppression sheds
   trails before anything else. Editor-only proof does not count for
   this step (device proof rule for VFX/telegraphs).
5. **Commitment test:** switch into an incoming telegraphed hit.
   Pass: Elyra takes the hit mid-morph (no i-frames), buffered basic
   fires from new form after settle, switch denied with reason during
   skill startup / ult lock / cooldown, dash buffer beats form buffer.
6. **Ultimate cost test:** ult at 100% / 50% / 5% / 1 HP. Pass: never
   below 1 HP from self-damage, cost spread not spiked, echo shards
   shatter (not fade) at end, form lock + HUD reason throughout,
   repair beat restores. Telemetry: ult usage share at very low HP
   watched for hoarding degeneracy; fix by value, never by punishment.
7. **Uncoached playtest probe:** new player, no explanation, Ch.1 Dual
   Blades only (Gate 1A scope). Pass: player describes the weapon as
   "made of her floating crystals/shards" unprompted, and can say when
   she is vulnerable during a switch once Sword unlocks. If they say
   "she has two swords", the assembly read has failed regardless of
   how good the numbers are.
8. **Balance guardrails re-checked:** DPS parity ±10% / 60 s incl.
   skills, every boss beatable in any unlocked form, dominance audit
   across forms in single-target / pack / boss-punish / low-HP contexts
   (existing method). Assembly changes must not move these numbers —
   if they do, it's a balance change and gets priced as one.

Promotion follows the standing rule: candidate until independent QC
(consistency side-by-side, measured rubric, in-engine playtest, device
proof for VFX/telegraph/perf) — maker never self-QCs. Placeholder art
status for forms (Neonyne, §27.4) is unchanged by this spec.

---

## 8. Benchmark principles (≥3 reference games, principles only)

Principles extracted, no proprietary expression copied; Eclipsia's
implementation above is its own.

- **NieR:Automata — floating weapon readability.** A weapon that floats
  beside the character still reads instantly because its silhouette and
  swing arc are exaggerated and consistent. Principle taken: floating
  ≠ vague; allocation silhouette + smear truth (§3) is how Eclipsia
  earns the same clarity with broken, gapped shapes.
- **Devil May Cry 5 — switching as commitment and expression.** Weapon/
  style switching is fast but rule-bound (cancel windows, no free
  safety), so switching is a skill verb, not an escape. Principle
  taken: morph cancels basic recovery only, no i-frames, cooldown —
  switch for advantage, priced in vulnerability (§2).
- **Hades — same weapon, different aspect grammar.** Forms of one
  weapon stay recognisably the same object while changing range, tempo
  and utility, identified by silhouette/motion before colour.
  Principle taken: shard conservation + per-form allocation grammar —
  same 6 shards, three weapons, identity from arrangement (§1, §5).
- **Genshin Impact (mobile reference) — element + shape redundancy on a
  phone screen.** Element colour always paired with a distinct shape/
  motion so readability survives small screens and colour-vision
  differences. Principle taken: silhouette-before-colour and fixed
  colour language (§3, §4), tested at phone size on light backgrounds.

---

## 9. Open questions for coordinator / Neonyne (not decided here)

1. Echo-shard count/size for ultimate wings — perf budget vs spectacle;
   needs the VFX budget pass, not a combat decision.
2. Exact ultimate self-damage % and repair-energy debt split — balance
   ticket prices it inside the §6 shape; canon caps already set.
3. Broken-shard states: how many shards can be visibly missing before a
   form's allocation must re-space (e.g. Sword with 5 shards) — needs a
   crystal-integrity design pass; conservation rule above assumes 6.
4. Hold-Form radial (canon: "later if needed") — only if playtest shows
   cycling past a form is a real cost with 3 forms unlocked.
