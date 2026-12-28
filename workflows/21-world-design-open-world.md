# 21 — World Design: Open World, Regions, Routes, Gating, Density

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 1. Decision questions (44: decision-first); 2. Core verdict: continent size; 3. World structure principles (kept from thin version, tightened); 4. Reference evidence: adopt / adapt / reject; 5. Region sheets ×5; 6. Route graph; 7. Gating catalogue; 8. POI density, spacing, discovery, rewards; 9. Sanctuary spacing, shrines, death runs; 10. Density/performance budgets and streaming implications. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Status:** candidate — expanded in place 2026-12-27 from the 124-line
> thin version flagged by the audit thin-file rule. Nothing here is
> device- or playtest-proven: Chapter 1 is not ready, Gate 1A is 0/2,
> device proof is NOT RUN. Every size/spacing number below is a
> proposal to validate in greybox + on device, never a fact.
> **Scope:** Eclipsia — **mobile-only Android, landscape**, 3D isometric
> dark-fantasy action RPG, Blazium 0.9.149 (Godot 4.8-line fork) +
> GDScript, pixel-texture art on 3D models, 60 FPS design target.
> Chapter 1 first and fully; later chapters are not built until
> Chapter 1 proof exists (Chapter 2 prep only while waiting on art).
> Canon (`gdd-canon.md`) + master directive + Neonyne's latest
> direction win over this file on any conflict. BOUNDARIES.md is the
> tie-breaker between Playbooks.

**Labels** (per [44 research method](44-how-to-research-game-dev.md)): `[Canon]`
Neonyne/studio-adopted truth · `[Sourced]` stated by a cited source · `[Observed]` our own
measurement/playtest (none yet for world scale — say so) · `[Inference]` reasoning from
evidence, chain shown · `[Proposal]`/`[P]` Eclipsia rule/budget derived from sources, adopt
then validate · `[Unknown]` explicitly not known. Never blur these; a proposal quoted later
as fact is the failure 44 warns about.

**Boundary — this file OWNS** macro world design: continent scale, the five regions and
their identity at macro level, the route graph, gating between regions/routes, POI density
and spacing, sanctuary spacing, macro density budgets, and how Briarford/the West connects
outward to the continent.

**This file does NOT own** (summarise + link only, never re-specify): town/level layout
([06](06-level-town-design.md)), terrain/ground/ roads/water production
([53](53-terrain-ground-roads-water.md)), vegetation
([45](45-vegetation-nature-foliage-performance.md)), map/navigation/fast-travel UX
([46](46-map-navigation-fast-travel-quest-tracking.md)), save/streaming implementation
([20](20-save-streaming.md)), lore truth and continuity governance
([59](59-lore-worldbuilding-canon-continuity.md)), environmental-storytelling placement
craft ([32](32-environment-storytelling.md)), ambient NPC/town life
([47](47-ambient-npc-town-life-companion.md)), procedural generation
([26](26-procedural-generation.md)), interiors
([43](43-interiors-roof-occlusion-transitions.md)). Also cited, not owned: iso
contract/camera pitch ([50](50-isometric-game-design.md)), mobile performance proof
([08](08-mobile-performance-godot.md)), renderer cost ([52](52-rendering-godot-mobile.md)),
economy/rewards ([19](19-economy-progression.md)), balance coherence
([48](48-game-balance.md)), writing/quests
([13](13-game-writing-story-dialogue-lore-quests.md)), art/colour law
([30](30-art-direction-bible.md)), QA method ([27](27-qa-playtest.md)), QC verdicts
([58](58-qc-quality-control.md)). Locomotion/move-speed is owned by [60](60-character-controller-physics-collision.md)
(run 4.5 m/s seed `[Proposal]`; this file's 5.0 m/s assumption must reconcile at
D-W1) and enemy roster by [61](61-enemy-creature-roster-design.md) — both landed
2026-12-27 in the same batch as this expansion.

**What changed vs the thin version**

- Corrected stale scope: the thin file said "mobile+desktop". Dead scope per BOUNDARIES
  precedence rule 1 — this is mobile-only Android, 3D isometric, pixel-texture art. No other
  platform, no pure-2D production route is assumed anywhere below.
- Kept, because still
  valid: small-dense principle, design in travel minutes, beat-cadence tiers, sightline
  chain, BotW triangle rule adapted to iso, Lynch legibility, gradual biome transitions,
  roads worth following, soft gating, anti-pattern list, and the original sources (retained
  in §17).
- Added: continent size proposal with maths (§2), five region sheets grounded in
  canon settlements (§5), route graph with travel times and backtracking budget (§6), gating
  catalogue tied to form/skill unlock chapters (§7), POI type/spacing/reward rules (§8),
  sanctuary spacing maths reconciled against 46 (§9), per-screen density and streaming-cell
  implications (§10), Briarford/West worked example (§11), world-state change across
  chapters (§12), reference adopt/adapt/reject incl. failure cases (§4), metrics and WLD QC
  gates (§13–14), open decisions (§16).
- Moved out (was re-specified here, owners exist):
  town layout detail → 06, streaming implementation detail → 20. This file keeps only the
  macro implications (cell size vs route spacing, §10).

Excluded topics per studio brief are not researched or proposed here.

---

## 1. Decision questions (44: decision-first)

This Playbook exists to answer, in order:

1. How big is the continent, in travel minutes first and metres second, so a small agent
  studio can author it densely on a phone?
2. How are the five canon regions arranged and connected so the ordered main-quest chain
  (West → South → East → North → Center, with a Ch.9–10 return leg `[Canon]`) reads as one
  continent, not five levels with loading screens?
3. What gates each route, diegetically, so exploration is free inside the unlocked danger
  band and never stopped by an invisible wall `[Canon]`?
4. How dense is dense enough — POI spacing, sanctuary spacing, death-run distance — for
  10–25 minute mobile sessions without checklist fatigue?
5. What must Chapter 1's West slice lock now (scale, directions, distances) so Chapters 2–12
  never force a rebuild of Briarford?

Kill thresholds `[Proposal]`: if greybox timing shows a region crossing over ~4 min of pure
locomotion with no decision, shrink or add a loop — do not add filler POIs. If markers-off
testers cannot find the next main objective in the West, fix landmarks/roads/text
(06/46/13), do not shrink the continent. If worst-view device proof fails at proposed
density, cut per-screen dressing (45/53/52 budgets), do not cut route structure.

## 2. Core verdict: continent size

### 2.1 The speed assumption everything hangs on

`[Unknown]` Elyra's locked move speed does not exist yet. No Playbook owns locomotion
metrics (no 60), 06 lists "run speed (m/s)" as a metrics-block input still to lock, and no
greybox timing has been measured `[Observed: grep of 06/07/25/50, 2026-12-27]`. Per
`[Sourced]` density practice, locomotion must lock before map size because nothing
downstream survives a speed change (§17, source 1). Until then this file designs against an
explicit assumption and states sensitivity, so a later speed lock rescales metres, not
minutes:

| Assumption `[Proposal]` | Value | Why |
|---|---|---|
| Sustained travel run | **5.0 m/s** | Mid-band of sourced walk 3.5 / sprint 6 m/s examples; fast enough for phone sessions, slow enough that a 50 m screen takes ~10 s to cross and telegraphs stay readable (07/50 own combat speeds) |
| Combat strafe / reposition | slower, not a travel verb | Owned by combat feel (25); never size routes by it |
| Dash | burst only, not sustained travel | Gap/arena sizing input for 06; if dash becomes a travel verb, re-derive §8 spacing |
| Mount / vehicle / glide | **none** `[Canon: no such system]` | No speed ladder; density maths never halves mid-game (contrast §4 Genshin/BotW) |

Sensitivity `[Inference]`: at 4.5 m/s every pure-travel time below grows ~11%; at 6.0 m/s it
shrinks ~17%. Minutes targets in §8–9 are the contract; metres are derived. **Open decision
D-W1 (§16): lock Elyra travel speed in greybox before locking continent metres.**

### 2.2 Size proposal

`[Proposal]` **Continent bounding box ≈ 1.8 km × 1.8 km; authored traversable land ≈ 1.2–1.5
km²** after ocean, unclimbable mountain mass, crater/rift voids and other non-traversable
geography are subtracted. The fiction says "one enormous continent" `[Canon]` — enormous is
a story word, not a production unit. The playable continent is a compact, dense, ring-shaped
landmass: Threnos/Center in the middle, four regions around it `[Canon: ring map]`, ocean at
the rim, inland sea/lakes and mountain ranges as region dividers `[Canon]`.

Maths at 5.0 m/s `[Inference from §2.1]`:

| Measure | Metres (route, not straight line) | Pure travel | Experienced (beats/combat/dialogue) |
|---|---|---|---|
| West rim → East rim through Center edge | ~2,100–2,400 m | 7–8 min | 15–25 min — a session, not a commute; fast travel exists for returns |
| Adjacent region capital → capital (e.g. Aldenmere → Kharum) | ~900–1,200 m | 3–4 min | 8–15 min first time; shortcut/loop cuts return to ~2 min pure |
| One region crossing (entry gate → capital) | ~600–850 m | 2–2.8 min | 6–12 min first time |
| Village → village inside a region | ~300–500 m | 60–100 s | 2–5 min |
| Sanctuary → next sanctuary on main route | ~400–650 m | 80–130 s | 3–5 min (see §9 reconciliation with 46) |
| Main objective → nearest discovered sanctuary | ≤450 m | ≤90 s | death-run budget, §9 |

Why not bigger `[Inference, triangulated §4]`: area grows with the square of side length
while authored content grows linearly with team time; doubling side length quadruples the
ground to dress, stream, navmesh and QC at the same density `[Sourced: §17 source 3]`. AAA
open worlds run to tens of km² with hundreds of staff; the reference games at our team scale
(Death's Door, CrossCode) are interconnected authored spaces measured in hours, not km²
(§4). Why not smaller: five regions each need a capital, 2–3 settlements, a distinct
biome/architecture kit, a danger band and room for the ordered chain plus optional spurs
`[Canon]`; below ~1.2 km bounding box the regions collapse into districts of one town and
the Exodus geography (flight outward, wars over land) stops reading `[Inference]`.

Authored-density honesty `[Proposal]`: not all 1.2–1.5 km² is authored at Briarford density.
Three density bands, budgeted in §10: **core** (settlements, capitals, main-route corridor
±40 m — full authored), **wild** (spur routes, POI surroundings — authored anchors +
deterministic dressing per 26), **backdrop** (far slopes, ocean rim, crater fields seen but
not walked — proxy/impostor per 20). If a band cannot be dressed to its standard, shrink the
continent; never spread the same content thinner. That is the whole small-dense argument in
one rule.

### 2.3 Session shape (mobile constraint)

`[Inference]` Mobile-only means interrupted play: the world must pay out in 10–25 minute
sessions and survive being put down mid-route. Consequences owned here: a meaningful beat
every 30–90 s of travel (§8), a sanctuary or settlement reachable within ~2 min pure travel
from anywhere on a main route (§9), main-quest legs sized so one leg + one detour fits a
short session, and no route whose only payoff is at the far end. Thermal/streaming limits
are owned by 08/52/20; this file's duty is not to design a world that needs sustained peak
load to cross (§10).

## 3. World structure principles (kept from thin version, tightened)

- **Design in minutes, not km²** `[Sourced]`. Every distance in a region spec is stated as
  pure-travel seconds at locked speed, then metres.
- **Sightline chain** `[Sourced]`: before the player finishes the current thing, the next
  thing is already visible — or audible, or rumoured by an NPC (47/13 own delivery). In iso
  the chain is short-range: the visible ground footprint is roughly 45–60 m wide `[Inference
  from 50: Elyra 10–14% of screen height proposal, pitch A/B −30° vs −35.264° undecided]`,
  so "visible" means landmark silhouettes over roofs/ridges, light, smoke, banner lines and
  road bends, not BotW-style horizon towers. Every view contains a goal or a question; an
  open plain spends curiosity at once.
- **Triangle rule, iso-adapted** `[Sourced: BotW CEDEC/GDC, §4]`: triangular masses (ridge,
  ruin block, tree cluster, building group) hide, beckon, and give a vantage revealing the
  next attractor. Iso translation: occlusion by cliffs/buildings/trees, reveal on street
  bend or stair crest, landmark peeking over roofs. Every destination is a viewpoint for ≥2
  others. No climbing/gliding exists to resolve triangles from above, so
  stairs/terraces/bridges (53/06) do that job — a triangle with no route over or around it
  is a wall, and walls must be readable geography (§7).
- **Lynch legibility** `[Sourced]`: paths, edges, districts, nodes, landmarks. A district is
  a nameable place, not a texture biome. Playtest: the player describes the region in their
  own words and it matches the design name (§13).
- **Landmark hierarchy** `[Proposal]`: 3–5 global landmarks with unique silhouettes visible
  from multiple regions (Threnos spire/ crater glow, sanctuary crystal light columns,
  Aldenmere ruin tower, Karadun high gate, Lirathen frozen-lake glare — final list is
  art/writing-gated, 30/59); one regional landmark per region; one local landmark per
  settlement (06 owns placement inside towns). Landmark clones are banned (§15): three
  identical towers navigate worse than one tower + one crane.
- **Colour law is navigation** `[Canon]`: white = sanctuary/crystal (Elyra/sanctuary only),
  purple = corruption (+ Elyra's scarf), navy = route/church, red = danger. Macro design
  never spends these colours decoratively; a white light on a ridge must mean sanctuary, a
  purple pool must mean corruption. 30 owns the law; this file owns not breaking it at
  continent scale.
- **Settlements are justified** `[Inference]`: water, road, resource, defence or history —
  stated in the region sheet (§5). A village with no reason to exist reads as a POI with
  houses.
- **Biome ≠ district** (kept): biome = climate/vegetation/ground (45/53 own production);
  district = culture/architecture (59 owns truth, 06 owns layout). Both layers, never the
  same layer twice. Transitions are gradual corridors — soil, rock silhouette, vegetation
  frequency, water, fog/wind, slope, road quality, settlement pattern changing over a
  valley/elevation band — never a hard texture line. Corruption transition: ash buffer,
  lobed pools, purple overwrite increasing; **corruption never in Briarford plaza**
  `[Canon]`.

## 4. Reference evidence: adopt / adapt / reject

Method per 44: triangulation across density research, shipped small-team worlds, and failure
cases. Certainty is moderate at best throughout — every reference is indirect (different
platform, camera, or team) until our greybox/device data exists.

### 4.1 Density and scale research

- `[Sourced]` Minutes-per-landmark arithmetic: convert map to travel minutes from locked
  locomotion; tier beats by spacing and build cost (landmark 3–5 min, major POI 2–3 min,
  minor POI 60–90 s, micro-beat 30–45 s); sightline chain as the felt-density rule (§17
  source 1). **Adopt** tiers and cadence as §8 starting values — they were already in the
  thin version and survive. - `[Sourced]` POI sweet spot 60–120 s between points of interest
  at default speed; too dense becomes checklist, too sparse becomes fast-travel-everywhere;
  fast-travel points every 3–5 min of foot travel or walking dies (§17 source 2). **Adapt**:
  our sanctuary spacing (§9) sits at the tight end because sanctuaries are also
  respawn/story nodes `[Canon]`, not pure teleports. - `[Sourced]` Area-cost square law and
  on-foot RPG starting range ~1–4 km²; density counted per route actually travelled, not per
  km² on paper (§17 sources 3–4). **Adopt** as the §2.2 ceiling argument; our 1.2–1.5 km²
  traversable sits at the small end because iso authored detail per metre is higher than
  third-person open ground `[Inference]`. - `[Sourced]` Space is cheap, filling it is
  expensive; uniform spacing flattens rhythm — cluster around meaningful places, keep quiet
  travel as contrast; verb variety matters as much as count (§17 source 5). **Adopt**: §8
  clusters POIs at nodes and protects deliberate quiet stretches (one per region leg, with
  geography/ weather/sound doing the work, not decoration spam).

### 4.2 Shipped worlds at comparable scale

- **Death's Door** (Acid Nerve, ~2-person core) `[Sourced §17]`: isometric, hub doors +
  interconnected regions, shortcuts opened from the far side (ladders/gates), ability-gated
  revisits, no in-game map, concise 8–12 h structure chosen over padding. **Adopt**:
  shortcut-loop discipline (§6.3), far-side unlocks, region identity by palette/terrain,
  scope honesty. **Adapt**: we keep a map + optional markers `[Canon]` — Death's Door's
  maplessness is a known return-after-break friction and mobile sessions punish it (46 owns
  the UX). **Reject**: hub-door teleport as world structure; Eclipsia is one connected
  continent `[Canon]`, sanctuaries are nodes in it, not doors out of it.
- **CrossCode / Alabaster Dawn** (Radical Fish) `[Sourced §17]`: interconnected
  towns/dungeons/areas, height layers as exploration (ledges, ascending routes, chests
  placed high), landmarks as fast-travel points, dense authored screens. **Adopt**: height
  as a route verb in iso (terraces/stairs/bridges revealing spurs), landmark-anchored
  travel, settlement-as-hub rhythm. **Adapt**: screen-by-screen areas become streamed cells
  (20) with no visible seams; height readability must survive 3D iso occlusion (50), which
  CrossCode's 2D presentation never had to solve. **Reject**: gear/loot-chest reward economy
  — Eclipsia has no conventional gear `[Canon]` (§8.3).
- **Hades** (Supergiant) `[Sourced §17]`: hub where death returns you to
  story/relationships/upgrades; short legible runs. **Adapt only**: the lesson that
  returning home should pay out story, applied to sanctuary rest + Briarford revisits (47/13
  own content; §12 owns revisit reasons). **Reject**: run-based structure, chamber
  randomness, hub-and-spoke as continent shape.
- **Children of Morta**: hub-family structure. Same verdict as Hades — **adapt** "home base
  that changes as story advances" for Briarford/Asha's Sanctuary; **reject** mission-select
  geography.
- **Tunic / Hyper Light Drifter**: **adopt** world lessons only — dense interconnected
  space, landmarks teaching geography, secrets visible before reachable. **Reject**
  obscurity as a system: no untranslated-language gating, no deliberately unreadable
  navigation. Eclipsia is story-led with an ordered chain and a journal `[Canon]`; mystery
  lives in lore (59), not in "where do I walk".
- **Genshin Impact**: **adopt** systems/scale lessons — region identity so strong it is
  recognisable from a screenshot, vertical layering suggesting routes, waypoint discovery
  changing a region's shape, short-session payoff drip (§17). **Reject** everything
  live-service: gacha, dailies, hundreds of waypoints, map-reveal towers,
  exploration-percentage. Its budget/team scale is not evidence our continent can be that
  size `[Inference]`.
- **Breath of the Wild**: **adapt** triangle rule + attractor loop +
  towers-reveal-geography-not-icons (§3, 46 owns map rules) to iso/mobile sightlines.
  **Reject**: climb-anything/glide traversal (no such verbs `[Canon]`), horizon-scale
  landmark distances, stamina-gated geography.
- **Elden Ring**: **adapt** legacy-dungeon structure — each region has one marquee authored
  complex (capital/ruin/forge/archive) anchoring an ordered chain, with optional side
  content around it and danger as soft gating; architecture as destination/weenie; guidance
  that points at areas, not exact pins (46 §2.5 already adapts Guidance of Grace).
  **Reject**: no-quest-log opacity, scale (tens of km²), punishment-grade death runs —
  mobile sessions and story clarity win (§9).

### 4.3 Failure cases (the dissenting leg, per 44)

- **Empty big worlds** `[Sourced §17]`: size marketed, density absent; players fast-travel
  everywhere and the world becomes wallpaper between markers. Cause is arithmetic (§2.2),
  not art.
- **Checklist POI spam / "?" map** `[Sourced §17]`: towers reveal icons, every
  camp/collectible identical, discovery replaced by processing tasks; fatigue is saturation
  + repetition, not size alone. Eclipsia countermeasures: no pre-marked undiscovered POIs
  (46), no exploration percentage, verb-varied POI types (§8), rewards that are not gear
  (§8.3).
- **Marker-chasing**: when the marker is the only readable signal, players navigate by UI
  and learn no geography; markers-off then feels broken. Countermeasure is structural: each
  guidance layer sufficient alone for the main quest (46 §2.6), proven by WLD gates (§14),
  not by forcing markers back on.
- **Backtracking tedium**: return trips through cleared, unchanged space at full length.
  Countermeasures: far-side shortcuts, loops instead of dead-end spurs, world-state change
  on revisit (§12), sanctuary fast travel for returns `[Canon]`, and a backtracking budget
  with numbers (§6.4).
- **Hub-and-spoke sprawl**: spokes that never connect force hub-return commuting and kill
  the "one continent" read. Countermeasure: ring + spoke route graph (§6) — every region
  connects to two neighbours plus a Center approach, so the map is a graph with cycles,
  never a tree.

## 5. Region sheets ×5

Canon facts below are from `gdd-canon.md` §7/§7.3.1 (delegated small-detail canon,
2026-12-26) and the chapter outline; anything geographic beyond canon (distances, gate
placement, route order inside a region) is `[Proposal]`. Species concentrations are real but
never exclusive — minorities and mixed communities everywhere, dragons' Eastern
concentration the sole exception `[Canon]`. Each region: distinct culture-reflecting
architecture `[Canon]` (59 owns culture truth, 30 palette law, 06 layout). Enemy/corruption
presence is stated at macro level only; roster/bands belong to a future 61 + 17/48 — **gap
flagged, not invented here**.

Macro order of the ordered chain `[Canon]`: West (Ch.1–3) → South (Ch.4–5) → East (Ch.6) →
North (Ch.7–8) → return leg West/church lands (Ch.9) → East return (Ch.10) → Center
(Ch.11–12). Region order beyond West is therefore canon, not an open decision; exact
sites/routes/borders/distances remain open in canon and are proposed here.

### 5.1 West — grief and ordinary life (opening region)

- **Identity** `[Canon]`: warm cracked stone, white marble ruins, navy banners, green nature
  reclaiming plains/coast/ancient settlements. Battlefield Wanderer opening; first meal;
  ordinary kindness among remains.
- **Capital/hub** `[Canon]`: **Aldenmere** — ruined post-exodus majority-human capital,
  white marble/navy/broken plazas, no king; scavengers/church villages/relic traders in
  safer outer districts, remnant soldiers + corruption pools inner. Destination and warning,
  **not a functioning hub in Chapter 1**.
- **Settlements** `[Canon]`: **Briarford** (Sister Alba's village, first meal), **Millow**
  (farming village feeding Briarford, Tomas Reed trades relic maps for food), **Veywatch
  Post** (church scout waystation, Captain Vey's later hunt). Banner Road sanctuary demoted
  to shrine `[Canon/studio]` — see §9.2.
- **Biome/terrain** `[Canon]`: coastlines, open plains, ancient settlements; readable open
  plains with ruin pockets. Ford/river geography at Briarford (06 owns town layout; 53 owns
  ford build).
- **Architecture culture** `[Canon/Inference]`: post-exodus human rebuilding in Threnos
  marble vocabulary — navy banner + small red cross civic identity at Briarford (06), white
  marble ruin grammar at Aldenmere; villages timber/stone, clustered, varied.
- **Enemies/corruption** `[Canon macro]`: remnant soldiers replaying the war, corruption
  pools (purple, never Briarford plaza), corrupted battlefield remnant boss Ch.1. Danger
  band lowest in game; inner Aldenmere banded above outer West `[Proposal]`.
- **Chapters served** `[Canon]`: Ch.1 Ashes of the West (awakening, first sanctuary,
  Dawnbrand), Ch.2 The Marble Ruin (Aldenmere/ villages, Cinder Halo), Ch.3 What the Dead
  Leave (Vey's scouts, Nia's death end of chapter). Ch.9 grave prologue returns here.
- **Entry gate**: game start — Western Awakening Battlefield `[Canon]`. No gate in; the
  tutorial geography is 33/06's.
- **Exit routes** `[Proposal]`: south road Briarford/Millow → South entry (opens Ch.4,
  story-gated §7); east Banner Road → Center approach (danger-gated, visible early,
  survivable late); coast spur north-west optional loop. Aldenmere is a spur that becomes a
  through-route in Ch.2–3 `[Proposal]`.

### 5.2 South — grief is not weakness

- **Identity** `[Canon]`: dry badlands + warm forests, amber earth, muted river-teal
  water/shade accents (region palette only). Tracking, hunts, heat/shade routes.
- **Capital/hub** `[Canon]`: **Kharum Gathering** — post-exodus majority-beastfolk gathering
  capital; no permanent city, clans gather seasonally around communal pots/story
  fires/hunt-law; when clans leave: tents, bones, banners, memory. Macro consequence
  `[Inference]`: Kharum's density is state-dependent (§12) — authored as a node whose
  population layer changes, not two maps.
- **Settlements** `[Canon]`: **Thornpaw Camp** (Runa's wolf clan), **Slowriver Hollow** (Old
  Fen, shrinking river), **Dustmarket** (caravan market, Pip).
- **Biome/terrain** `[Canon]`: badlands, warm forest, river corridors; shade/water spacing
  is a route-design input `[Proposal]`: no main-route leg without a shade/water beat inside
  micro-beat cadence.
- **Architecture culture** `[Inference from canon]`: clan-built, portable, communal — tents,
  bone/banner markers, fire circles; Dustmarket caravan grammar. Must not read as "West
  houses, recolored" (§15).
- **Enemies/corruption** `[Canon macro]`: drought-cracks, thorn beasts from corrupted
  wildlife. Band above West `[Proposal]`.
- **Chapters** `[Canon]`: Ch.4 Kingdom of Dust (Umbral Lance), Ch.5 The Ember Remnant (Aegis
  Bloom, Ashkar hunt-sign).
- **Entry gate** `[Proposal]`: West south road, story gate after Ch.3 (grief carried south)
  + danger band telegraphing.
- **Exit routes** `[Proposal]`: east caravan road → East foothills (Ch.6); north river route
  → Center south approach (danger); Slowriver spur loop back to Kharum.

### 5.3 East — endurance and pride

- **Identity** `[Canon]`: vast mountains, deep valleys, ancient fortresses; slate stone,
  ember orange, dragon gold. Vertical terraces, forge lifts, negotiated dragon passage.
- **Capital/hub** `[Canon]`: **Karadun Forge-City** — post-exodus majority-dwarf terraced
  forge-city, lifts/guild halls/fortress law; dragons negotiated at its high gate, never
  commanded. Legacy-dungeon analogue (§4.2): the region's marquee complex.
- **Settlements** `[Canon]`: **Emberstep** (Branka's smithing terrace), **Liftgate** (Master
  Odo's lifts/bridges), **Goldspine Roost** (Kaizhar's dragon roost above Karadun).
- **Biome/terrain** `[Canon]`: mountain ranges, deep valleys; height is the route verb —
  terraces/stairs/lifts (53/06 build, this file owns which heights connect to what).
- **Architecture culture** `[Inference]`: terraced stone, guild marks, lift machinery as
  civic identity; fortress law readable in gates/walls — gating you can see (§7).
- **Enemies/corruption** `[Canon macro]`: crystal veins through stone, corrupted dragon-like
  beings in high places; dragons concentrated here `[Canon exception]`. Band high
  `[Proposal]`.
- **Chapters** `[Canon]`: Ch.6 Fortresses of Stone; Ch.10 return (Kaizhar's terms reopen
  high pass, Ashkar killed, forges colder).
- **Entry gate** `[Proposal]`: South east road to foothills + Liftgate vertical gate
  (story/machinery, §7). High pass to North/church lands closed after Morvain until Ch.10
  dragon terms `[Canon]` — the catalogue's clearest diegetic gate.
- **Exit routes** `[Proposal]`: north high pass (gated, above); west valley road → Center
  east approach (danger); roost spur (terms-gated optional until Ch.10 makes it main).

### 5.4 North — memory and letting go

- **Identity** `[Canon]`: dense ancient forest, snow valleys, frozen lakes; pale mint,
  white, deep pine. Ice paths, memory fragments. White here is snow/ice — must never borrow
  sanctuary crystal grammar (colour law, §3) `[Inference]`.
- **Capital/hub** `[Canon]`: **Lirathen Archive-City** — post-exodus majority-elf
  archive-city on a frozen lake, memory-keepers and healers of the dead. Marquee complex:
  archive + lake crossing.
- **Settlements** `[Canon]`: **Palewood** (Letha's scholar/healer village), **Exile's Rest**
  (Soren's archer exiles), **Tidewatch Shore** (Mother Yara's human tide-guide village,
  inland-sea routes — minority presence made structural).
- **Biome/terrain** `[Canon]`: forest, snow, frozen lake, inland sea shore (Ch.8). Ice
  footing is a route hazard `[Proposal]`: telegraphed, never a slide-into-death tax on
  backtracking (§6.4).
- **Architecture culture** `[Inference]`: archive verticality, preserved/pale materials,
  careful repair — a culture that keeps things, readable against East's fortress law and
  West's reclaim.
- **Enemies/corruption** `[Canon macro]`: frozen black ice, memory echoes replaying instead
  of resting. Band high `[Proposal]`.
- **Chapters** `[Canon]`: Ch.7 The Frozen Archive (corrupted Morvain killed, thaw), Ch.8
  Inland Sea/Eclipse Memory (Eclipse Requiem climax).
- **Entry gate** `[Proposal]`: East→North is **not** the first entry (high pass closed
  `[Canon]`); first entry via church-lands road between North and East / inland-sea shore
  route, story- gated Ch.7. Exact geography is a writers/coordinator decision (§16 D-W4) —
  canon fixes the closure, not the alternative road.
- **Exit routes** `[Proposal]`: south church-lands road → West return (Ch.9); shore route →
  Center north approach (danger); Exile's Rest spur loop.

### 5.5 Center — personhood and choice

- **Identity** `[Canon]`: ruined divine capital, dead forest, enormous craters, dimensional
  rifts; ash white, gold, purple. Most dangerous region `[Canon]`.
- **Capital/hub** `[Canon]`: **Threnos** — original mixed capital, destroyed in the Divine
  War; Aevon's corpse anchors the entity in its depths (exact place finale-gated, never
  mapped early). Ending: memorial/garden, not restored empire `[Canon]`.
- **Settlements** `[Canon]`: **Garden Rows** (Jun/Sol artificial- being family farming),
  **Asha's Sanctuary** (Warden Asha's refuge — a sanctuary that is also a settlement, §9),
  **Crater Market** (mixed scavenger/pilgrim market, dangerous pockets).
- **Biome/terrain** `[Canon]`: craters, rifts, corrupted wilderness, ruined settlements,
  ancient battlefields, reality distortion. Rift routes + sanctuary defence gameplay
  `[Canon]`.
- **Architecture culture** `[Inference]`: Threnos mixed grammar — every region's kit has an
  ancestor here; the player should read "this is where the styles came from" (59 owns truth
  of that read).
- **Enemies/corruption** `[Canon macro]`: distortion at worst, entity mimicry (Nia
  voice/shape wrongly — predator, never resurrection). Band highest; approaches banded so
  early trespass is a readable warning, not a wall (§7).
- **Chapters** `[Canon]`: glimpsed/teased from Ch.1 sightlines `[Proposal]`, entered Ch.11
  Capital of Ruin, Ch.12 Corpse of God/Eclipsia + epilogue garden.
- **Entry gates** `[Proposal]`: four approaches (one per region), all danger/story-gated;
  Ch.11 entry is authored, earlier approaches are optional danger spurs with hard
  telegraphing.
- **Exit routes**: epilogue only. Center is the graph's sink by story design; its approaches
  still loop to neighbours so Ch.11 never becomes a one-way corridor until the finale locks
  it diegetically `[Proposal]`.

## 6. Route graph

### 6.1 Shape: ring + spokes + loops `[Proposal on Canon ring map]`

```text
                    NORTH
              Lirathen · Palewood
             /    Tidewatch Shore   \
   church-lands                    high pass
   road (Ch.7 in,                  (CLOSED Ch.7-9,
   Ch.9 return)                     dragon terms Ch.10)
           /                            \
   WEST                                  EAST
   Aldenmere — Briarford — Millow        Karadun · Emberstep
   Veywatch Post    |    \               Liftgate · Goldspine
           \        |     \             /
            \   CENTER approaches      /
             \  (danger spurs)        /
              THRENOS · Garden Rows
              Asha's Sanctuary · Crater Market
                         |
   SOUTH                 |
   Kharum · Thornpaw — Slowriver — Dustmarket
        \________ east caravan road ________/
                     (South → East, Ch.6)
   West south road: Briarford/Millow → South entry (Ch.4)
   Ocean rim outside the ring; inland sea at North shore (Ch.8)
```

Graph rules `[Proposal]`:

- Every region has ≥2 neighbour connections + 1 Center approach. No region is a dead-end
  branch; the ordered chain is an overlay on a cyclic graph, not the graph itself. -
  Main-quest overlay `[Canon order]`: West internal (Ch.1–3) → south road → South (Ch.4–5) →
  caravan road → East (Ch.6) → church-lands/shore entry → North (Ch.7–8) → church-lands
  return → West grave (Ch.9) → high pass reopened → East (Ch.10) → Center approach → Threnos
  (Ch.11–12).
- Optional spurs: coast (West), Slowriver loop (South), Goldspine Roost
  pre-Ch.10 (East), Exile's Rest (North), Crater Market early trespass (Center). Every spur
  either loops back or ends in a major POI with a far-side shortcut (§6.3) — no 3-minute
  dead-end corridors.

### 6.2 Node/edge table (pure travel at 5.0 m/s, `[Proposal]`)

| Edge | Route m | Pure | Role |
|---|---|---|---|
| Awakening Battlefield → Briarford | 250–350 | 50–70 s | Ch.1 teach leg (33/06 own content) |
| Briarford → Millow | 300–400 | 60–80 s | village pair, herb/food road |
| Briarford → Veywatch Post | 350–450 | 70–90 s | church spur, Ch.3 pressure |
| Briarford → Aldenmere outer | 450–600 | 90–120 s | Ch.2 main leg |
| Aldenmere outer → inner (legacy complex) | 250–400 | 50–80 s | danger step inside one node |
| Millow → South entry gate | 500–700 | 100–140 s | Ch.4 region transition corridor |
| South entry → Kharum | 400–550 | 80–110 s | gathering reveal leg |
| Kharum → Dustmarket | 350–500 | 70–100 s | caravan road |
| Dustmarket → East foothills/Liftgate | 600–800 | 2–2.7 min | Ch.6 transition, longest early leg — needs mid sanctuary/shrine (§9) |
| Liftgate → Karadun | 350–500 | 70–100 s | vertical leg (lifts/stairs) |
| Karadun → Goldspine Roost | 300–450 | 60–90 s | terms-gated spur → Ch.10 main |
| Church-lands road → Lirathen | 550–750 | 110–150 s | Ch.7 entry (geography D-W4) |
| Lirathen → Tidewatch Shore | 400–550 | 80–110 s | Ch.8 shore leg |
| Any region capital → Center approach gate | 450–700 | 90–140 s | danger spur, telegraphed |
| Asha's Sanctuary → Threnos gate | 350–500 | 70–100 s | Ch.11 main leg |

Edges are route metres including bends/terraces, not straight-line map distance; winding
factor ~1.2–1.4 over crow-flies is assumed in §2.2 `[Inference]`. Roads are worth following
(kept from thin version): events, camps, shrines, traders sit **on** lines between
landmarks, not scattered off them; the safe road is longer, the shortcut is dangerous —
risk/reward route pairs on at least one leg per region `[Proposal]`.

### 6.3 Shortcuts and loops

`[Sourced: Death's Door/CrossCode §4]` `[Proposal]`:

- One far-side shortcut per major POI/legacy complex: gate, ladder, lift, bridge or cleared
  corruption that opens from inside and cuts the return to ≤40% of the inbound pure time. -
  One loop per region leg over 90 s pure: alternate path (ford vs bridge, terrace vs valley,
  shade route vs open heat) so return travel is new ground, not reversed ground.
- Shortcut
  discovery is a reward type (§8.3) — often better than loot in a no-gear game.
- Shortcuts
  are physical and permanent (save delta, 20); never reset by death. Death resets position
  to sanctuary `[Canon]`, not world knowledge.

### 6.4 Backtracking budget `[Proposal]`

- No mandatory backtrack leg over **90 s pure** without a shortcut, loop, fast-travel
  option, or world-state change on the way (§12).
- No main-quest objective requires
  crossing a cleared region at full length more than once per chapter; Ch.9–10 return leg is
  authored as changed-world travel, not commute `[Canon intent]`.
- Optional-content
  backtrack (ability-gated secrets, §7) is budgeted separately: each revisit target within
  60 s pure of a sanctuary or shortcut exit, so "come back later" never means "walk 4
  minutes for one chest-equivalent".
- Fast travel is for **returns**, walking is for
  discovery (46 outcome 4): if playtesters fast-travel to unexplored-adjacent sanctuaries to
  skip first-time legs, spacing is too tight or legs are too empty — fix legs first (§13).

## 7. Gating catalogue

Canon: ordered main-quest chain, diegetic/soft gating, free exploration inside the unlocked
danger band, optional quest-marker toggle, regional-band scaling `[Canon]`. Never hard
invisible walls. Edges are readable geography: river, ridge, cliff, wall, corruption scar,
closed gate with a keeper, dragon terms.

| Gate type | How it reads in world | Where `[Proposal on Canon]` | Opens by |
|---|---|---|---|
| Story | NPCs, closed road, hunt orders, grief/errand direction in journal words (13) | West→South (post-Ch.3), South→East caravan (Ch.6), North entry (Ch.7), Center entry (Ch.11) | Chapter progression; journal always says why in words |
| Ability/form | Resonance points, corruption pools, sealed shrines that visibly answer a form | Dawnbrand resonance West Ch.1 `[Canon]`; Cinder Halo protection beats Ch.2 `[Canon]`; Umbral Lance long-range seals South Ch.4 `[Canon unlock]`; Eclipse Requiem Ch.8 `[Canon]` — gates use the *verb*, never a stat check | Form/skill unlock chapters: Dawnbrand Ch.1, Cinder Ch.2, Umbral Ch.4, Eclipse Ch.8 `[Canon]`; Aegis/Stoneheart/Frostveil/Tidebound beats Ch.5–8 likewise if writers assign them gate verbs (writers gate, §16) |
| Danger band | Enemy level display, corruption density, red danger colour, NPC warnings, remnant/dragon presence | Center approaches (all game), inner Aldenmere, high East, black-ice North | Player growth within regional band `[Canon scaling]`; trespass allowed, death teaches, sanctuary respawn is the cost |
| Terrain | River without ford/bridge, cliff without stairs/lift, frozen lake, rift field | Region dividers `[Canon]`; Liftgate vertical; Tidewatch shore; Center rifts | Authored route opening (bridge repaired, lift powered, thaw Ch.7, dragon terms Ch.10 `[Canon]`) — state change, §12 |
| Terms/social | Gatekeeper, hunt-law, fortress law, dragon terms, church orders | Karadun high gate, Goldspine Roost, Kharum gathering, Veywatch Post | Story/quest state; refusal is spoken, never a silent collider |

Rules `[Proposal]`:

- Every gate is **legible before it is binding**: the player can see the closed pass, the
  purple scar, the keeper — and the journal (13) names the blocker in words. A gate
  discovered by walking into nothing is a defect (§15).
- Every gate has a **visible far
  side** or a rumour of it: gating should advertise future content (sightline chain §3), the
  way ability-gated secrets in Death's Door/CrossCode pull revisits.
- Soft means soft:
  danger gates can be trespassed at cost; story gates block the *quest*, and geography
  agrees diegetically (road washed out, scouts posted) rather than the world freezing. -
  Markers-off playability is a world requirement, not a UX extra: gates, routes and
  objectives must be findable by landmark/road/ journal alone (46 guidance stack; WLD gates
  §14). If a gate only reads via marker, the gate is under-built.
- No gate may require a
  form/skill before its canon unlock chapter, and no main-route gate may require optional
  content. Optional spurs may ask for later verbs — that is their revisit value.

## 8. POI density, spacing, discovery, rewards

### 8.1 Tiers and spacing `[Proposal, tiers Sourced §4.1]`

Spacing is along travelled routes at 5.0 m/s, not per km². Counts are per region (West sized
first, §11; later regions inherit the budget, not a quota to fill with clones).

| Tier | Gap on route | Metres | Per region | Content time | Examples (macro only) |
|---|---|---|---|---|---|
| Landmark | 3–5 min | 900–1,500 | 1 regional + global sightlines | — (orientation) | Aldenmere tower, Karadun high gate, Lirathen lake glare |
| Major POI | 2–3 min | 600–900 | 3–4 | 5–15 min | capital complex, legacy ruin, gathering, archive, roost |
| Minor POI | 60–90 s | 300–450 | 6–9 | 1–3 min | camp, shrine, ruin pocket, ford event, trader, resonance point |
| Micro-beat | 30–45 s | 150–225 | 14–20 | 5–20 s | ambush pocket, vista, lore object (32), herb/resource cluster, shortcut mouth |
| Quiet stretch | 1 per leg | 200–350 | 2–3 | travel | geography/weather/sound only — deliberate contrast (§4.1) |

Continent totals implied: ~17 major, ~35 minor, ~85 micro `[Inference]`. That is the
authoring bill §2.2 must pay; if the bill is too high, shrink metres — never stretch gaps
past tier maxima and call it the same design. Density per screen `[Proposal]`: any single
iso screen (~45–60 m wide footprint, §3) holds at most 1 major/minor attractor + 2 micro
cues; screens with zero cues are allowed only inside a declared quiet stretch. Cluster at
nodes, thin on legs: uniform spacing is banned (§15) because it reads as a spreadsheet and
saturates one verb (§4.1).

### 8.2 POI type vocabulary (verb variety)

`[Proposal]` Each region draws from ≥5 types; no type exceeds ~1/3 of a region's minor+micro
count; each type has 3–5 regional variations or it is a clone (§15).

- **Fight pocket** — authored encounter anchor (17 owns AI, 48 budget; ≤6 enemies / ≤3
  telegraphs `[Canon]`).
- **Resonance/shrine beat** — form/crystal story verb (Dawnbrand points West `[Canon]`),
  sanctuary-adjacent rest beats.
- **Traversal puzzle** — height/ford/lift/ice route problem (CrossCode lesson, §4.2), solved
  by reading geography.
- **Story vignette** — environmental storytelling site (32 owns placement craft; 59 owns
  truth). Main story never depends on optional detail (32 rule).
- **Social node** — trader, rumour, one-scene local figure (47/13 own people; macro design
  only reserves the node).
- **Vista/rest** — viewpoint revealing ≥2 attractors (§3), quiet stretch payoff, screenshot
  the player chooses to take.
- **Secret/shortcut mouth** — visible-before-reachable (§7), far-side unlock (§6.3).

### 8.3 Rewards without gear

Canon: no conventional gear; power from levels + crystal progression + form mastery (19 owns
curves, 48 owns coherence). POI rewards therefore pay in: crystal essence (finite, not
missable-forever per 19), coin/consumables, recipes/food beats (the soup want is a
progression thread `[Canon]`), lore/codex (13/59), map annotation/rumour (46),
shortcut/route opening, sanctuary attunement, and world-state change (§12). A POI whose only
reward is a number going up is a minor POI at best; major POIs must change what the player
can do, know, or reach `[Proposal]`. Reward-per-minute dominance checks belong to 48 — macro
design's duty is not to place a repeatable best-reward loop on a short circuit.

### 8.4 Discovery without "?" spam

`[Proposal, aligned with 46]` Undiscovered POIs are never pre-marked; no exploration
percentage; fog reveals by walking, sanctuary attunement annotates names/rumours (46 owns
mechanics). Discovery channels owned here: silhouette, light (white = sanctuary only),
smoke/motion, road deviation, NPC rumour pointing at a *place* ("past the ford, where the
banners stop"), and the sightline chain. If a POI needs an icon to be found, it is either a
main objective (journal + optional marker `[Canon]`) or under-signalled — fix signal, not
icon count.

## 9. Sanctuary spacing, shrines, death runs

Canon: death returns to last sanctuary; fast travel sanctuary-to-sanctuary, free, discovered
only; strict sanctuary-to-sanctuary wording stands **until Neonyne changes it** — 46 §14-D1
flags anywhere-safe→sanctuary as an open Neonyne decision, and this file does not pre-decide
it. 46 owns fast-travel UX; this file owns where sanctuaries sit in the graph.

### 9.1 Spacing maths and reconciliation with 46

46 §8.4 proposes adjacent sanctuaries 3–6 min walk apart, West 3–4 sanctuaries, objectives
  within ~90 s of a discovered sanctuary. At 5.0 m/s pure, 3–6 min is 900–1,800 m — longer
  than a whole region crossing in §2.2. `[Inference]` 46's number only coheres as
  **experienced time** (beats, combat, dialogue, detours), not pure locomotion. This file
  proposes the reconciled contract, flagged for coordinator sync (46 is not edited here):

- Adjacent sanctuaries on a main route: **400–650 m route, 80–130 s pure, ~3–5 min
  experienced** `[Proposal]`.
- Any main-quest objective: **≤450 m / ≤90 s pure** from some
  discovered sanctuary once its region is opened (keeps 46's objective rule, which was
  already in pure terms).
- Boss/legacy-complex runback: **≤225 m / ≤45 s pure** from
  sanctuary or far-side shortcut exit to boss door; no mandatory fight on the runback path
  `[Proposal]` (Elden Ring punishment rejected §4.2; death already costs position + session
  time).
- West: **3 sanctuaries** `[Proposal within 46's 3–4]` — Briarford (first, Ch.1),
  Aldenmere outer (Ch.2), Millow/South- road edge (Ch.3–4 hinge). Continent total follows
  the graph, ~14–18 `[Inference]`: every capital/gathering, every region entry, Asha's
  Sanctuary, plus hinge nodes on legs over ~700 m. Count is an output; QC checks times
  (§14), not count.
- Arrival safety is 46 §8.5's (no auto-dialogue/ambush at spawn); macro
  design guarantees the geography for it: sanctuary nodes sit off encounter anchors, with a
  readable exit sightline.

### 9.2 Shrine vs sanctuary

`[Proposal on Canon demotion]` Banner Road's demotion sets the vocabulary: a **sanctuary**
is a full node — white crystal, respawn, rest/heal, fast-travel endpoint, save/autosave
anchor (20), story weight. A **shrine** is a minor POI — resonance, lore, small heal/rest
beat, map annotation — with **no respawn, no fast travel**. Shrines fill micro/minor cadence
between sanctuaries without diluting sanctuary meaning; if every white light teleports, none
of them feel like arrival (46 §2.1 adapt). Colour law holds: both may use white crystal
grammar, sanctuary at landmark scale, shrine at human scale `[Inference — art gate 30]`.

### 9.3 Death-run budget

Death cost = respawn + runback + re-clear. Budget `[Proposal]`: median
death-to-re-engagement ≤60 s pure travel; worst main-route case ≤90 s; re-clear fights on
runback are optional (shortcut or bypass exists). If a boss needs a longer approach for
dread, the approach is a one-time authored leg with its own shortcut — dread once, commute
never.

## 10. Density/performance budgets and streaming implications

This file sets macro density; owners set numbers. Cite, don't re-derive (BOUNDARIES rule 3):

- Per-screen worst view: draw calls ≤120 design / ≤150 target / >300 ship-block (BOUNDARIES single source), visible
  tris ≤250k pre-shadow, skinned ≤12 — BOUNDARIES provisional table (owners 29/41/52). Macro
  duty: no route node may require exceeding these to read correctly; if a capital vista
  needs more, it is a backdrop/proxy composition (20), not more near geometry.
- Device
  proof, thermal, frame budget: 08 owns the gate, 52 the renderer cost, 29 the tiers. World
  design inputs they need from here: worst-view locations list (capital approach, gathering
  full state, crater market, frozen-lake crossing) declared in each region spec before art
  production.
- Vegetation density: 45. Terrain/road construction: 53. Dressing scatter: 26
  (authored spine, generated flesh; fixed continent, same geography every player).
  Interiors: 43. Ambient NPC counts: 47. None are re-specified here.

Streaming implications `[Proposal, implementation owned by 20]`:

- Cell size **64 m × 64 m** stands (20's proposal; thin version agreed): ~28×28 bounding
  grid over 1.8 km, ~250–350 land cells after ocean/void subtraction `[Inference]`. Route
  spacing (§6.2) crosses a cell every ~13 s pure — load ring must stay ahead at dash-burst
  speed, which is 20's hysteresis/ring design (near 3×3, keep larger), not re-derived here.
  - Macro rules for cell authoring: content belongs to one cell by origin;
  landmarks/sanctuaries sit near cell centres, never on four-cell corners; gate chokepoints
  (pass, ford, lift) are cell boundaries by design so state change (§12) swaps few cells;
  far proxies carry global landmarks so sightline chain survives streaming (20
  persistent/region layers).
- Coordinates stay within ±2 km of origin (20) — §2.2 bounding
  box satisfies this with margin; no origin-shifting ticket needed.
- Fast
  travel/death/chapter transitions land only in fully-ready cells (20 transaction rule);
  macro design never places a sanctuary where its 3×3 ring includes another region's capital
  density — sanctuary rings are cheap by placement.

## 11. Worked example: Briarford and the West

Chapter 1 is a **small Western slice** of the continent `[Canon]`: awakening battlefield,
one sanctuary, bounded exploration/combat, one boss — demo scope does not shrink the GDD,
GDD scope does not inflate the demo `[Canon]`. Macro design's job is that the slice sits
inside the continent at final scale, so nothing built for Ch.1 moves when Ch.2 opens
Aldenmere.

### 11.1 West subregion spec `[Proposal distances, Canon places]`

```text
                 Veywatch Post (church spur, NE)
                        |
   coast spur — Briarford ——— Aldenmere outer — Aldenmere inner
   (optional)   |  sanctuary   sanctuary (Ch.2)   (legacy, danger)
           Awakening      |
           Battlefield   Millow — Banner Road shrine — South gate
           (start, S)    sanctuary (Ch.3-4 hinge)      (Ch.4)
                        Center approach spur (east, danger, teased)
```

- Briarford at West centre-south; Millow south-east on the food/ herb road; Veywatch
  north-east (church pressure arrives from the direction of the Center/church lands
  `[Inference]`); Aldenmere east — the marble ruin on the road toward the Center, so Ch.2's
  destination is visible from Ch.1 ground as a landmark, gated by story/danger, not by
  absence. Awakening Battlefield south of Briarford: Elyra walks *into* ordinary life. South
  gate beyond Millow: Ch.4 exit visible, story-closed in Ch.1–3.
- Distances per §6.2 table.
  West playable extent ≈ 900 × 700 m bounding, ~0.35 km² traversable `[Inference]` — roughly
  a quarter of the continent's authored land for three chapters. That ratio is the point:
  Ch.1–3 revisit and deepen one region before the map widens, exactly as the ordered chain
  intends.

### 11.2 Vertical-slice boundary (Chapter 1)

`[Proposal]` Ch.1 playable: Awakening Battlefield → Briarford → Millow road stub → ford/ruin
pockets → remnant boss arena, with Aldenmere/Veywatch/South-gate/Center sightlines present
but gated (§7). Greybox scale decisions that must not need rebuild:

1. Elyra speed lock (D-W1) before Briarford street lengths freeze (06 metrics block consumes
  it).
2. Briarford footprint and sanctuary position final relative to Millow/Aldenmere bearings —
  town may redress, node may not move.
3. Ford/river course final (53): it is a region edge, a Ch.3 pressure route, and a streaming
  boundary at once.
4. Landmark heights final: shrine/sanctuary crystal, banner tower, Aldenmere silhouette on
  the horizon (06/30 own look, this file owns that they must be mutually visible per §3).
5. Cell grid alignment final (20): Briarford sanctuary near a cell centre; Ch.1 boundary
  follows cell edges + readable geography, never an invisible slice wall — gates are
  diegetic even in demo scope (scouts posted, road flooded, corruption scar).
6. Danger band values for West set as the continent's floor band (48 owns numbers) so later
  regions band upward without re-tuning West encounters.

### 11.3 How West connects outward (the template every region follows)

Entry reveal (landmark + settlement + sanctuary within first leg), capital as legacy
complex, two village nodes, one church/ social spur, one danger spur toward Center, two
neighbour exits, one loop, one far-side shortcut per major POI. South/East/North specs reuse
this template with regional verbs (§5) — template is structure, never content clone (§15).

## 12. World-state change across chapters

Canon: regions visibly change after corruption cleansing and god deaths; they are not static
`[Canon §7.3.1]`. Macro design owns *which* places change and *what route consequence*
follows; 47 owns town-life/NPC state, 32 dressing state, 13 words, 20 save deltas, 59
truth/reveal timing.

| Change `[Canon]` | Macro consequence `[Proposal]` |
|---|---|
| West cleansing | Grass/flowers through cracked stone; ruin pockets become safe spurs; Aldenmere outer becomes social node |
| Nia's death, grave at Briarford (Ch.3) | Briarford gains a permanent quiet node; Ch.9 return leg routes through it — revisit reason is story, not loot |
| South springs return | Dry channels run; Slowriver route opens as loop; shade/water beats re-space |
| Kharum gathering gathers/disperses | Capital density state flips (§5.2); services/rumours move with clans (47) |
| Morvain killed, thaw (Ch.7) | Black-ice routes melt to water routes; Lirathen lake crossing changes verb |
| High pass closed → dragon terms (Ch.7–10) | East↔North edge removed then restored as authored event (§7) |
| Ashkar killed, forges colder (Ch.10) | Karadun light/heat grammar changes; Emberstep state; fear in social nodes (47/13) |
| Church hunt hardens (Ch.7+), Selene takes power (Ch.9) | Veywatch/church-lands gates change keeper behaviour; safe/unsafe nodes shift |
| Center cleansing, memorial/garden ending (Ch.12) | Rift routes close, Garden Rows expand; epilogue geography is quiet-life space, no combat band |

Pipeline `[Proposal]`: each chapter ticket lists (a) nodes whose state changes, (b) edges
opened/closed/re-banded, (c) cells affected (20 delta keys), (d) revisit reason for cleared
regions, (e) markers-off re-check of changed routes (§14). A chapter that changes story but
no geography is allowed; a chapter that changes geography with no story cause is not — the
world is the record of what Elyra did (Hades hub lesson, §4.2, at continent scale).

Revisit reasons, ranked `[Proposal]`: story state change > new verb opening old secret (§7)
> shortcut/loop completion > social node change > reward refill. Pure reward refill alone
never justifies a mandatory revisit.

## 13. Metrics and playtest (world level)

Method owned by 27, verdicts by 58; this file defines what world design must measure. All
targets `[Proposal]`, all currently **NOT RUN** — no greybox timing, no device, no tester
has walked this continent.

| Metric | How measured | Target |
|---|---|---|
| Time-to-next-interesting-thing | Greybox route walk, timestamp each beat tier (§8.1); report median + worst gap per leg | Median ≤45 s; no main-route gap >120 s outside declared quiet stretch |
| Pure leg times | Timed runs at locked speed, no combat | Within §6.2 bands ±20% or graph re-proposed |
| Lost-player rate | Markers-off testers, main objective per leg; count >2 min without progress or wrong-region entries | ≥80% reach objective unaided; 0 soft-locks |
| Markers-off completion | Full Ch.1 main chain, markers off, journal allowed (46 stack) | Completable; failures logged as world/text defects, not tester error |
| Region identity | Post-session: describe each visited region in own words; match to §5 identity sentence | Majority match without prompting (Lynch test §3) |
| Death-run time | Death at boss/farthest objective → re-engagement | §9.3 budgets |
| Backtrack share | Session telemetry/manual log: minutes re-crossing cleared ground at full length | <15% of session; every instance has §6.4 justification |
| Fast-travel misuse | FT used to skip first-time legs vs returns | Returns dominate; first-time skipping triggers leg review (§6.4) |
| Session fit | 10/15/25 min sessions: beats completed, sanctuary reached | A satisfying stopping point inside every band (§2.3) |
| Worst-view performance | Declared worst views (§10) on device, 08 gate | PASS per 08/52 budgets or density cut — never waived by design |

## 14. QC gates WLD1–WLD10 (all NOT RUN)

Independent QC decides (58); makers never self-QC. Each gate: PASS / FAIL / BLOCKED / NOT
RUN, honestly, per master directive.

- **WLD1 Scale lock** — Elyra travel speed measured in greybox; §2.2 metres re-derived from
  minutes; continent bounding box signed by coordinator. NOT RUN (speed `[Unknown]`).
- **WLD2 Route timing** — every §6.2 edge walked/timed in greybox; bands met or graph
  amended. NOT RUN.
- **WLD3 Beat cadence** — time-to-next-interesting-thing per §13 on West main routes. NOT
  RUN.
- **WLD4 Markers-off navigation** — Ch.1 chain completable markers off (with 46 Gate N1);
  gate legibility §7 checked per gate. NOT RUN.
- **WLD5 Sanctuary spacing** — §9.1 pure/experienced times and death-run budgets verified in
  build. NOT RUN.
- **WLD6 Region identity** — five region sheets each pass Lynch/ identity test in greybox
  screenshots (internal real-renderer capture per master directive; sent to Neonyne only on
  ask). NOT RUN (only West greybox is even in scope first).
- **WLD7 Gating audit** — every gate diegetic, legible, far side visible/rumoured; zero
  invisible walls in collision audit. NOT RUN.
- **WLD8 Streaming/density proof** — worst views (§10) on real Android device at 60 FPS
  design target, no pop-in/hitch at cell boundaries, deterministic return identical
  (20/08/52 gates). NOT RUN — device proof NOT RUN project-wide.
- **WLD9 Backtracking audit** — §6.4 budget checked against chapter quest routes Ch.1–3. NOT
  RUN.
- **WLD10 World-state pipeline** — one chapter state change (§12) applied via save deltas
  and re-walked markers-off. NOT RUN (no chapter transition exists yet).

Chapter 1 readiness is never claimed from these gates alone: Gate 1A, playtest and device
proof govern (master directive).

## 15. Anti-pattern ban list

Reject in review; each ban names its failure case (§4.3):

- Huge empty: continent enlarged without authored-density budget.
- Checklist POI spam:
  identical camps/collectibles, "?" icons, exploration percentage, tower-reveals-icons. -
  Marker-chasing by design: objective findable only via marker.
- Uniform POI spacing /
  one-verb regions / POI clones with new paint.
- Biome = recolour only; architecture kits
  swapped by palette.
- Grid towns, repetitive buildings, landmark clones (06 owns town
  craft; macro review still rejects clone capitals).
- Invisible walls, silent colliders,
  gates discovered by impact.
- Dead-end spurs over 90 s pure with no shortcut/loop/major
  payoff.
- Sanctuary inflation: teleport points so dense walking dies, or shrines quietly
  becoming sanctuaries (§9.2).
- Decoration as ground/density fix: scatter over flat,
  unreadable geography (53/26 own production; macro rejects the result).
- Colour-law
  spending: white/purple/navy/red used decoratively at macro scale (§3).
- Corruption in
  Briarford plaza `[Canon]` — instant FAIL.
- Hub-and-spoke tree graph; region reachable
  only through another region's capital; Center approach as the only inter-region route. -
  Backtracking as content: mandatory full-length re-crossings, runback fights, ice/heat
  taxes on return legs.
- Designing later regions before Chapter 1 proof, beyond paper
  graph/sheets like this file `[Canon chapter rule]`.

## 16. Open decisions

| # | Decision | Proposal here | Owner |
|---|---|---|---|
| D-W1 | Elyra travel speed lock (60 seeds run 4.5 m/s `[Proposal]`) | This file assumes 5.0 m/s; lock in greybox, re-derive metres | Lead B (60) + Lead A; coordinator arbitrates |
| D-W2 | Continent size lock | 1.8×1.8 km bounding, 1.2–1.5 km² traversable (§2.2) | Coordinator; Neonyne informed (scope) |
| D-W3 | Fast-travel origin: strict sanctuary→sanctuary vs anywhere-safe | Strict stands `[Canon]`; 46 D1 already flags it | **Neonyne** (canon wording) |
| D-W4 | North first-entry geography (high pass closed `[Canon]`) | Church-lands/shore road (§5.4) | Writers + coordinator |
| D-W5 | Sanctuary spacing reconciliation with 46 §8.4 | Pure 80–130 s / experienced 3–5 min (§9.1); 46 §8.4 synced 2026-12-27 | 21 owns spacing metres/minutes; 46 owns fast-travel UX |
| D-W6 | Global landmark final list/heights | §3 candidates | Art lead (30) + writers (59); identity-level sample to Neonyne if look changes |
| D-W7 | Gate verbs for Ch.5–8 unlocks (Aegis/Stoneheart/Frostveil/Tidebound) | Verb-gates like §7 if writers assign | Writers + combat |
| D-W8 | Enemy roster/danger bands per region (61 owns roster) | Macro presence only (§5); 61 Ch1 roster + regional families | Lead B (61) + Lead A |
| D-W9 | Region order beyond West | **Closed**: canon order West→South→East→North→return→Center; listed so nobody re-opens it as a design choice | Canon |
| D-W10 | Camera pitch −30° vs −35.264° (sightline/footprint maths) | Design holds under both; footprint re-measured after A/B | 50/01, phone A/B owed |

## 17. Sources

Retained from thin version (still valid): sources 1, 5 and the BotW/Lynch/CrossCode
references below. URLs verbatim from search/fetch 2026-12-27 or the thin file; never
guessed. Search snippets are leads per 44 — load-bearing numbers above are labelled
`[Proposal]` until greybox/device data replaces them.

1. Minutes-per-landmark density arithmetic, beat tiers, sightline chain:
  https://gamedesignerx.com/blog/minutes-per-landmark-designing-open-world-density-and-travel-time
2. POI spacing sweet spot, fast-travel spacing, checklist failure:
  https://www.strayspark.studio/blog/open-world-design-pacing-player-freedom
3. Open-world size, area-cost square law, on-foot RPG range:
  https://www.embeddedtechno.com/articles/open-world-size-unreal-engine
4. Density measured on travelled routes, spacing worked examples:
  https://crafting-play.vercel.app/game-design/world-design-and-environmental-systems/world-density-and-content-distribution/
5. Open-world principles, triangle rule, verb budget, clustering:
  https://gamedesign.gg/articles/open-world-design-principles/
6. BotW triangle rule (CEDEC 2017 report):
  https://www.gamedeveloper.com/design/5-design-lessons-learned-from-i-the-legend-of-zelda-breath-of-the-wild-i-
7. Open-world design survey (landmarks, gating, hub-and-spoke, small-team warning):
  https://www.zachsimms.com/game-dev/design/open-world/
8. Death's Door interconnected shortcuts, small team, no map:
  https://www.bayjinger.com/2021/07/28/deaths-door-2021/ and
  https://www.xboxtavern.com/deaths-door-review/
9. CrossCode height layers, landmarks/fast travel, interconnected world:
  https://www.chalgyr.com/2020/07/review-switch-crosscode.html and
  https://crosscode.fandom.com/wiki/CrossCode
10. Elden Ring legacy dungeons, architecture as destination:
  https://www.polygon.com/elden-ring-video-game-architecture-book-chapter-5-excerpt/ and
  https://usecaddie.app/s/the-world-design-of-elden-ring 11. Checklist fatigue / empty-scale
  failure cases: https://editorialge.com/open-world-fatigue/ and
  https://medium.com/@choost-games/why-the-best-open-world-games-ignore-their-own-maps-f7b12e7b10c4
  12. Genshin region identity, waypoint shape, short-session payoff (systems lessons only):
  https://mobxio.com/blog/genshin-impact-makes-getting-sidetracked-the-best-part 13. Hades
  hub/death-returns-to-story structure: https://hayao.dev/docs/codex/anchor-hades 14.
  Hub-and-spoke / gating taxonomy:
  https://datafield.dev/video-game-design/part-04/chapter-19/index.html 15. Thin-version
  sources retained: https://www.efeanidi.com/articles/3d-world-exploration/ ·
  https://codex.sweatthis.com/library/murderlands/environment/biome-transitions-and-world-density/
  · https://humzatariq.ca/notes/godot-deterministic-chunk-streaming/ ·
  https://www.spritecook.ai/blog/game-optimization-culling-pooling-chunk-streaming
  (streaming detail now owned by 20; kept as provenance)

Internal authorities: `gdd-canon.md` §7–7.3.1, chapter outline, §32 shard/form unlocks;
BOUNDARIES.md ownership + provisional numbers; Playbooks 06, 20, 26, 32, 44, 46, 50, 53, 59
as linked.

## 18. Checklist (macro world review)

- [ ] Distances stated in pure-travel seconds at locked/assumed speed, metres derived (§2.1)
- [ ] Continent within §2.2 size; density bands declared per area
- [ ] Region sheet complete: identity, capital, settlements, biome, architecture,
  corruption, chapters, entry, exits (§5)
- [ ] Route graph cyclic; ordered chain overlay explicit; spurs loop or shortcut (§6)
- [ ] Backtracking budget checked per chapter route (§6.4)
- [ ] Every gate diegetic, legible, far side advertised; zero invisible walls (§7)
- [ ] POI tiers/spacing/verb variety within §8; no pre-marked undiscovered POIs; rewards
  no-gear legal
- [ ] Sanctuary/shrine vocabulary and spacing per §9; death-run budget met
- [ ] Worst views declared; per-screen budgets cited from owners, not re-derived (§10)
- [ ] West/Ch.1 slice at final scale/bearings; slice gates diegetic (§11)
- [ ] Chapter state changes list nodes/edges/cells/revisit reason (§12)
- [ ] Metrics + WLD gates reported PASS/FAIL/BLOCKED/NOT RUN honestly (§13–14); makers did
  not self-QC
- [ ] Colour law intact at macro scale; corruption never in Briarford plaza
- [ ] Open decisions (§16) routed to owners; canon questions to writers/Neonyne, never
  settled here

## 19. Variety + natural-looking worlds + verticality (2026-12-27)

Ownership: 21 owns macro variety/naturalness/verticality contracts; 06 town
layout, 53 ground production, 45 vegetation, 26 scatter, 69 kit, 61 enemies,
43 occlusion execute them. Neonyne direction: worlds must not look cramped,
grid-like, repetitive, or flat.

### 19.1 Variety is decisions, not asset count
- `[Proposal]` A variant counts only if it changes ≥2 of: silhouette,
  material/palette, behaviour, context, player decision. Colour/HP alone = 0.
  Palette-only enemies/biomes rejected (Diablo-style recolour without new
  abilities reads dated).
- `[Sourced]` Reuse disguise: controlled rotation/scale/offset/density/
  grouping; one base mesh × materials × damage can read as many props;
  decals often beat extra models for perceived variety. Pure random scatter
  rejected (mess, blocked paths, floaters).
- `[Proposal]` Pixel-texture limit: 0.92–1.08 scale only rocks/crates/
  barrels/foliage — never buildings/doors/NPCs/enemies (texel density +
  readability break). Prefer mirror, material swap, attachments, damage
  decals, dressing clusters.
- `[Proposal]` Briarford houses: 3 footprints × 3 roofs × 3 wall
  materials × 3 dressing clusters; no identical combo in one camera view
  or 25 m; neighbours differ in roof silhouette + dressing. Inn/shrine/
  forge/quest houses are unique heroes.
- `[Proposal]` Region identity: differ in ≥4 of 6 — architecture silhouette,
  ground/traversal, palette/materials, enemy-role mix, activity/reward,
  weather/audio — plus one unique gameplay verb per region. Replace ≥30%
  visible props + all hero props per region; shared kit underneath.
- `[Proposal]` Enemies: roles (charger/ranged/area/splitter/support) over
  reskins; ≤3 roles per mobile encounter; variant changes ≥2 of behaviour/
  telegraph/silhouette/weakness/context (61 owns roster).
- `[Proposal]` Activity template repeats ≤3×/region unless 4th changes verb,
  stakes, terrain, composition, or reward type.

### 19.2 Natural-looking: causes before decoration
- `[Sourced]` Terrain first: layered noise + erosion, derive altitude/
  slope/curvature/flow/sediment masks for materials + vegetation. Raw noise
  = puffy; erosion makes valleys/ridges/drainage. (53/26 execute.)
- `[Sourced]` Ecotones fade: noise-perturbed boundaries, blended
  texture/density over a band. `[Proposal]` 4–10 m bands
  (meadow→scrub→woodland; dry→damp→reeds→water); no material edge straight
  >6 m.
- `[Sourced]` Poisson-disk spacing alone looks park-like; add seed-dispersal
  clustering, light competition, canopy gaps, species radii. `[Proposal]`
  wild canopy 5–9 m, shrubs 1.2–2.5 m, grass clumps 0.5–1.1 m; density ×
  moisture/slope/flow masks, zero on paths/plaza, sparse under canopy.
  Orchard is the deliberate exception: contour rows jittered ±0.4 m,
  yaw/scale ±15%, 5–10% missing/dead/young.
- `[Sourced]` Settlements grow from desire paths between home/work/water/
  market. `[Proposal]` Nodes first (ford, plaza/well, workshop, orchard
  gate, shrine), then curved artery 3–3.8 m, lanes 1.8–2.4 m, yard paths
  0.9–1.4 m; paths follow contours, cut corners, feather edges, wear at
  nodes. Houses face their path: neighbour yaw differs 5–25°, setbacks
  0–2.5 m, foundations follow terrace ±0.3–0.9 m, dense old core near
  plaza, larger yards outward. Clutter clusters by job, never sprinkled.
- `[Proposal]` Ford: diagonal gravel riffle, inner point bar, outer cut
  bank, worn ramps, reeds set back, deeper pool downstream. Waterfall (if
  used) 2–3.5 m upstream of crossing, wet rock/foam/mist, dry bypass.
- `[Sourced]` Break tiling: macro variation + sibling textures + decals.
  `[Proposal]` ground tile 2–4 m, macro variation 16–32 m, dirt decals
  under eaves/gates/drip-lines/junctions; no striking feature in base tile.

### 19.3 Verticality (iso-readable, not flat, not occluding)
- `[Sourced]` 3–5 clear floor planes read better than many micro-steps.
  `[Proposal]` Briarford planes: ford/floodplain 0–0.6 m, town terrace
  1.2–2.5 m, orchard bench 2.5–4.5 m, backdrop hill/cliff 6–10 m. Every
  screen should show ≥2 planes or a height landmark; flat plaza-only
  screens fail review.
- `[Proposal]` Slopes: combat/plaza <6°, paths 6–14° (switchbacks above),
  grassy banks 15–30°, rock/cliff >45°. No long straight 90° wall: vary
  cliff plan ±1–3 m, ledges/buttresses, talus apron at base.
- `[Proposal]` Height layers: groundcover 0.2–0.5 m, fences/hedges
  0.8–1.2 m, orchard canopy 3.5–5.5 m, houses 4–6.5 m, wild canopy
  7–11 m, one landmark 9–12 m per town/area. Terraces: retaining edges
  0.6–1.2 m, varied widths, ramps/steps only on desire lines. Roofs,
  balconies, shrine terrace, orchard bench, ford banks give layered routes
  and vistas; vertical shortcuts reward exploration (85 traversal owns
  allowed verbs — no free climbing in Ch.1).
- `[Sourced]` Iso roofs/trees hide characters/navigation. `[Proposal]`
  Tall masses toward back of frame, low props foreground, 3 m sight
  corridors to doors/ford/plaza, fade only the occluder covering
  Elyra/enemies (43 owns mechanism), never whole buildings by default.
  Foreground roofs occluding plaza = known greybox defect, fix by spacing/
  height, not only fading. Cramped feel = widen streets/plaza + vary
  setbacks before adding decoration.

### 19.4 Gates (all NOT RUN)
- **WLD11 Variety audit** — screenshot repeat check per view/25 m, greyscale
  silhouette test, hide-the-art enemy-decision test. NOT RUN.
- **WLD12 Naturalness audit** — no straight material edge >6 m, ecotone
  bands present, desire-path logic readable, clutter by job. NOT RUN.
- **WLD13 Verticality audit** — ≥2 planes/screen, slope bands, occlusion
  walk (Elyra/enemies never hidden >1 s), landmark visible. NOT RUN.

Sources: https://medium.com/@brunolorenz98/how-to-make-repeated-props-look-natural-in-unity-3f1b5559cf53 ·
https://gessura.com/asset-library-on-a-budget/ · https://game.bobthief.com/en/monster-roles ·
https://www.bsm3d.com/articles/houdini-heightfield-terrains.html ·
https://abratabia.com/procedural-generation/procedural-terrain.php ·
https://game-designers.net/verticality-in-level-design ·
https://game.bobthief.com/en/procedural-forest ·
https://www.pcgamesn.com/foundation/roads-desire-paths-city-builders ·
https://cgaxis.com/texture-repetition-anti-tiling/ ·
https://nyrvexstudios.com/isometric-viewpoint/

## 20. Map size — minutes, not km² (2026-12-28)

Ownership: 21 owns size/spacing numbers; 06 town morphology, 53 terrain,
20 streaming implementation, 46 travel UX. Proposals, gates NOT RUN.
Size is felt as travel time × density; gross rectangle is marketing.
Always state gross / traversable / interior separately.

- Keep full-game continent 1.8×1.8 km gross (3.24 km²), 1.2–1.5 km²
  traversable (37–46%). At 5 m/s: 6.0 min edge-to-edge, 8.5 min
  diagonal, sanctuaries 400–650 m = 80–130 s. Credible ONLY with a
  meaningful beat every 40–60 s (200–300 m); sanctuary spacing alone
  does not prevent empty travel. Per region ≈0.24–0.30 km² traversable
  (≈500×550 m equivalent) — density must be exceptional, reuse across
  chapters mandatory.
- Chapter 1 slice: 600–800 m across, 0.25–0.40 km² traversable.
  FAIL if Ch1 needs >0.5 km² authored. Prove town/fields/shrine/one
  ruin/boss route before authoring continent.
- Briarford village: 120–180 m across, 18–28 meaningful buildings,
  gate→plaza ≤45 s, any service ≤60 s from plaza; >200 m = FAIL.
  Regional capital 300–450 m across (below Novigrad ≈0.26 km² anchor;
  White Orchard prologue ≈1.1 km² ≈ our whole traversable continent).
- Density budget at 1.35 km² traversable: 5–8 landmarks, 12–18 major
  POI, 30–45 minor, 80–120 micro-beats. Shrines/camps/shortcuts every
  200–300 m on main routes; no main leg >3 min without combat/discovery/
  dialogue/vista, no optional leg >5 min without shortcut back, no
  >60 s empty travel on tested routes. Density = distinct beats, never
  repeated camps/chests.
- Comparisons are scope warnings, not targets: Elden Ring ≈13.5 km²
  playable, Diablo IV ≈60 km², Genshin land ≈24 km², BotW ≈73 km² —
  all 10–50× Eclipsia with mounts/climbing/vehicles/AAA teams.
- Streaming proposal: 128 m chunks (15×15 continent, crossed ≈26 s),
  load 5×5 around Elyra, simulate inner 3×3, one-chunk unload
  hysteresis, distant landmarks as impostors/HLOD (52 trick stack).
  Gates SZ1–SZ3 NOT RUN: zero pop-in in camera view, no frame >33 ms
  crossing chunks on POCO target, fast-travel load ≤5 s; session loop
  satisfying at 10–15 min, sanctuary→objective 2–4 min, never require
  the 8.5-min diagonal.

Sources: https://gamedesignerx.com/blog/minutes-per-landmark-designing-open-world-density-and-travel-time ·
https://www.pcgamer.com/games/rpg/elden-ring-geographer-tests-rigorous-calculation-against-weed-fueled-horse-math-to-determine-the-exact-size-of-the-lands-between/ ·
https://gamesizematters.com/compare/witcher-3-white-orchard-vs-witcher-3-novigrad ·
https://www.gameanalytics.com/reports/2025-mobile-gaming-benchmarks
