# Eclipsia roadmap benchmark — dense compact open-world continent: scope & phasing

**Date:** 2026-12-27 · **Status:** research only (Watch — nothing adopted, no roadmap edit; planner owns sequencing)
**Skills used:** eclipsia-autonomous-studio, eclipsia_game_dev (`reference-game-benchmarking.md`, `scope-budget.md`, `performance-and-packages.md`), level_design (POI/streaming), game_making_workflow
**Eclipsia constraints assumed (canon §30):** open world, ordered main-quest chain, diegetic/soft gating (Center/god seats story-locked), dense compact continent, sanctuary fast travel, everything scales in regional bands; pure 2D isometric pixel art, 256 PPU new world art; Unity Android, 120 FPS render / 60 Hz sim, most mobiles (POCO X6 Pro = test target only); Gate 1A not passed, building paused — this doc authorises no build.
**Evidence labels:** **Observed** = developer/official source or directly countable shipped content · **Interpretation** = researcher's why · **Hypothesis** = Eclipsia adaptation needing a prototype/gate · **Uncertain** = secondary/conflicting numbers, do not plan on them.

## Executive answer (for the planner)

1. **Density, not area, is the budget.** Every reference that works sized content count from *travel time between meaningful decisions*, then let area fall out (BotW shrine math; Elden Ring legacy-dungeon:field ratio; Genshin curiosity cadence). Eclipsia already owns the right numbers — meaningful pull ~every 30 s travel, p90 dead time ≤45 s — so **cap continent area by what those numbers cost at production quality, never the reverse** (Hypothesis, consistent with brief).
2. **One region is a template, five regions is replication.** Genshin ships a nation roughly yearly on a ~6-week version cadence only with a very large parallel pipeline (Observed cadence; team-size figures Uncertain, see §1). An agent studio cannot copy cadence; it can copy *phasing*: prove one complete region (West) end-to-end — greybox→art→streaming→device→QC — freeze its budgets/tools, then replicate with new palette/landform/enemy families. Regions 2–5 should be cheaper per POI than West or the template failed.
3. **Anchor : field ratio beats POI count.** Elden Ring = sparse field + a few very dense authored anchors (legacy dungeons); BotW = many small uniform nodes (shrines); Genshin = dense micro-rewards everywhere. Eclipsia's caps (below) only afford the Elden Ring shape at settlement/god-seat scale plus BotW-style small nodes — **not** Genshin micro-density across the whole map. Budget anchors first, minors second, micros last and cut micros first.
4. **Pixel art is the real content ceiling, not map size.** Children of Morta: planned 6 months, shipped after 5 years, team 5→18 (Observed, developer postmortem). Hades: deliberately playable-sooner/Early-Access-shaped scope (Observed, developer interviews). At 256 PPU, every new region's tile/prop/enemy families — not its hectares — consume the ≤80–100 manifest entries/chapter cap. Reuse/variant discipline is a roadmap gate, not polish.
5. **120 FPS is a content gate, not an optimisation phase.** 8.33 ms frame, aim 6–7 ms cold, judged after 15–20 min thermal soak (Eclipsia perf skill). Each region milestone must pass seam-crossing + worst-case combat + settlement density on device *before* the next region starts; a region that only passes cold/editor is not done (NOT RUN ≠ PASS).

---

## 1. Genshin Impact — region cadence & mobile open world (adjacent/contrast)

**Sources (developer-first where available; HoYoverse publishes little production detail — most pipeline numbers are secondary):**
- Version cadence ~6 weeks, nation-scale region roughly yearly, X.0 opens a region cycle — Observed as shipped cadence, summarised secondary: https://ntgame.com/en/genshin/updates/ and https://www.raikathea.com/en/genshin
- Team size / per-version lead time (e.g. "1,500+ developers", "17–20 months per version, 12–13 versions in parallel") — **Uncertain**: social/secondary claims, no developer source found; do not cite as fact. Directionally only: cadence is bought with massive parallelism.
- Unity heavily customised, streaming/LOD/dynamic resolution on mobile — **Interpretation/Uncertain** in detail (no primary HoYoverse tech talk retrieved); generic secondary summaries: https://learn.oreateai.com/learn/how-genshin-impact-pushed-the-unity-engine-beyond-its-limits

**Observed patterns worth stealing (principles, not scale):**
- **Region = identity package:** one element/god, one traversal verb set, one architecture/material language, one capital hub, released as a coherent whole, then expanded in sub-areas over following versions rather than shipped complete day one. Eclipsia's five god-regions already match this shape.
- **Curiosity micro-rewards** (chests, puzzles, oculi-like collectibles) keep dead time near zero — but they are checklist content with icon/map support, respawn/economy hooks and huge authoring+QA surface.
- **Waypoint density + scaling bands** (world level) make a big map traversable and revisitable; sanctuary network + regional scaling bands are the Eclipsia equivalent already decided.

**Content-budget lesson:** Genshin's cadence is a *live-service staffing* fact, not a design target. The transferable lesson is phasing: **ship/complete one region, expand it in slices, never build five regions in parallel to the same depth.** Parallel agent work should parallelise *disciplines within one region* (greybox, art families, encounters, streaming), not five half-regions.

**Reject for Eclipsia:** gacha/resin/daily systems; checklist icon density and marker-chase questing; voiced-everything cast scale; 100 GB-class storage; per-version character treadmill; micro-reward density as the default everywhere (afford it only on main routes/settlement hinterlands); custom-engine fork (Eclipsia stays stock Unity + Addressables discipline).

## 2. Breath of the Wild — density math & guidance (macro-world reference)

**Sources (developer):** GDC 2017, Fujibayashi/Dohta/Takizawa, *Change and Constant: Breaking Conventions…* — multiplicative gameplay vs additive handcrafted content, 2D prototype first: https://www.gamedeveloper.com/design/forging-i-zelda-i-s-future-by-revisiting-its-past (contemporary report) and talk summary https://gdad.wiki/wiki/sources/source-botw-breaking-conventions-gdc-2017
**Shrine-density math:** ~60 km² field, shrine count derived from how often a player should find something while wandering, each shrine ~10 min so it doesn't break open-world flow; 120 shrines + 4 Divine Beasts (Observed counts; the 60 km² / ratio quote is paraphrased interview coverage — **Interpretation-grade**, treat as order-of-magnitude): https://saschb2b.github.io/game-mechanics/games/zelda-botw/shrine-network

**Lessons:**
- **Work backwards from encounter interval.** Nintendo did not pick "120 shrines" as ambition; interval × area produced the count, and node duration was capped (~10 min) to protect flow. Eclipsia translation (Hypothesis): fix interval (30 s pull / p90 ≤45 s dead), fix node durations by tier (micro <1 min, minor 2–5 min, major 10–20 min, anchor = settlement/god-seat session), then *derive* POI counts per region and let region area be whatever those counts honestly fill. If derived count exceeds caps, shrink area — never stretch spacing.
- **Multiplicative > additive:** a few consistent rules (materials/verbs) generate many situations; handcrafted-everything does not scale. Eclipsia translation: corruption pools, sanctuary resonance, crystal-form verbs and enemy-role composition should recombine across regions; each region adds *one* twist rule, not a new system stack. Reject BotW's full chemistry/physics simulation (cost, balance, mobile CPU) — steal the recombination principle at authored scale.
- **Guidance by occlusion/landmark ("triangle rule", towers/vistas)** — in isometric 2D this becomes terrace/ridge occlusion, capital/sanctuary silhouettes, banner roads and vista shelves (already in brief/level_design). No climb/glide: traversal verbs are walk/dash, so verticality is authored terraces/stairs/bridges with foot-Y sorting proof, not free climbing.
- **Prototype the world rule in 2D/greybox first** (Nintendo's NES-style prototype) — validates Eclipsia greybox-first: prove West route/POI cadence uncoached before production art.

**Reject:** 60 km²-class area; 120 uniform dungeon nodes; 900-collectible layer; weapon durability; tower-climb map ritual; systemic physics scope.

## 3. Elden Ring — anchor:field ratio & soft gating (macro-world reference)

**Sources (developer interviews):** Miyazaki — open field between legacy dungeons, freedom/strategy, mandatory proportion deliberately low, towns cut because adding them on top of open world "would become a bit too much" (focus on strengths): https://www.gematsu.com/2019/06/elden-ring-is-an-evolution-of-dark-souls-says-director-hidetaka-miyazaki · mandatory-vs-optional volume: https://gameranx.com/updates/id/286209/article/interview-with-miyazaki-shares-details-on-elden-ring/ · Shadow of the Erdtree granularity/density ratio legacy:field as explicit design variable: https://www.pcgamer.com/games/rpg/hidetaka-miyazaki-erdtree-size-sense-of-discovery/?utm_term=4C71AB80-744B-4E20-800A-0D4F5665DF61&lrh=8d859656f4423cd5fa73d80796879023ffb6a574b42139035da908e3a812d583&utm_campaign=CCC2A7EB-F79A-4233-BCBA-0FEF11AC8F5E&utm_medium=email&utm_content=279C0DC2-36AE-4A7C-B812-C078D2BBEDE4&utm_source=SmartBrief
**Map size — Uncertain, do not plan on km²:** commonly repeated 79 km² includes water; playable-area re-measurement ≈13.5 km² + ~1.5 km² interiors (secondary, method-dependent): https://www.pcgamer.com/games/rpg/elden-ring-geographer-tests-rigorous-calculation-against-weed-fueled-horse-math-to-determine-the-exact-size-of-the-lands-between/ Counts of graces/bosses/dungeons vary by counting method across secondary sources — use ratios, not totals.

**Lessons:**
- **Two content gears:** low-density field (travel, vistas, camps, danger) + high-density authored anchors (legacy dungeons ≈ Eclipsia capitals/god seats/corrupted sanctuaries). Production money concentrates in anchors; field reuses enemy families, ruins kits, terrain language. This is the only shape Eclipsia's asset caps afford at continent scale.
- **Cut what you're not best at, explicitly:** FromSoftware cut vibrant towns to protect the open world. Eclipsia inverse: settlements *are* canon (≤4/region) — so the cut must land elsewhere (micro-POI density, optional dungeons, enemy-family count), named in the roadmap, not discovered mid-production.
- **Soft gating by danger + geography, low mandatory proportion, guidance trails instead of markers** (grace light ≈ sanctuary light/banner roads; map fragments ≈ decided Eclipsia guidance). Supports canon §30 soft gating; keep journal+landmarks default with optional marker toggle (decided).
- **Density is a dial per expansion:** Erdtree = similar footprint, higher granularity. Roadmap use: later regions/revisits may raise anchor:field ratio instead of area.

**Reject:** Souls punishment economy (rune loss, stamina/poise import — already rejected in brief); wiki-dependent opacity; horse-scale distances/dead field; boss-count inflation (Eclipsia cap ≤11 main + 5 optional); underground second continent as scope multiplier.

## 4. Children of Morta + Hades — isometric/2D production scope (direct comparators)

**Children of Morta (developer postmortem, Dead Mage):** https://www.gamedeveloper.com/design/postmortem-children-of-morta
- Observed: started as a 6-month small game (pixel art + roguelike chosen *to manage scope*); Kickstarter at 9 months and publisher at 2 years raised expectations; shipped after **5 years**, core team **5→18**; high-detail pixel art + lighting/post + detailed animation; bespoke Unity tools (HFSM, resource management, custom rendering); UX ignored first half → UI recreated ≥3 times; no clear pre-production/production line → thrown-away assets, story finalised late.
- Companion developer interview: hand-drawn frame-by-frame animation, >1 h cutscenes, two artists, Unity asset-management pain at scale: https://www.gamedeveloper.com/design/making-family-matter-in-i-children-of-morta-i-

**Hades (developer interviews, Supergiant):** https://www.gamespot.com/articles/hades-changes-what-it-means-to-be-a-roguelike/1100-6483420/
- Observed: prior games suffered from poor planning/developing-in-stride; Hades deliberately designed for Early Access to force a playable game sooner, written pitch first, reuse instead of building from scratch; feedback loop core to production. (Hades II scale/word-count figures in secondary coverage are Uncertain for planning; not needed.)

**Lessons:**
- **Pixel art ≠ cheap; animation frames are the currency.** At 256 PPU (512×256 ground diamond), a new enemy family with 8-direction sets, a boss, or a settlement kit each rival a Morta character's cost. Roadmap must budget *animation sets and tile/prop families per region* (scope-budget sub-caps: 12 env families, 4 VFX sets/chapter) and protect reuse: palette/material variants = 1 entry, shared rigs/parts, variant enemies before new families.
- **Pre-production/production line is a gate:** Morta's biggest process failure is exactly Eclipsia's current risk (open-world pivot mid-Gate-1A, ground fix-2 unfrozen). Freeze region brief → greybox proof → art families → integration, in that order, per region; no art batch before greybox cadence passes.
- **UX/onboarding early:** map/journal/guidance, touch HUD and sanctuary travel UI must be playtested in West greybox, not after five regions exist.
- **Playable-sooner phasing (Hades):** each milestone = a playable region slice with feedback (Neonyne playtest + uncoached probe), not a content pile. Early-Access itself is not proposed (publish gate), the *internal* cadence is.
- **Tools only where repetition proves cost:** Morta's HFSM/resource tools paid off; Eclipsia equivalents = POI/master-list validators, dead-time heatmap, streaming seam sweep, atlas/manifest tooling — build when West replication pain is measured, not speculatively for five regions.

**Reject:** roguelite procedural-room structure (Morta/Hades) as world structure — Eclipsia world is authored; procedural only for masked micro-scatter/dressing regeneration; >1 h bespoke cutscene animation; online multiplayer late-add (Morta's underestimated addition — any late system add needs a scope swap).

---

## 5. Region size / POI density — translated budget (Hypothesis, planner to ratify)

Eclipsia hard caps already in force (`scope-budget.md`): 5 regions, ≤4 named settlements/region, 15 sanctuaries (3/region), 24 enemy families, ≤11 main + 5 optional bosses, 10 side quests, ≤80 new manifest entries/chapter (100 region-debut/finale), ≤2 new enemy families/chapter. The benchmark adds *density arithmetic* on top:

| Tier (level_design) | Eclipsia example | Node duration | Per-region budget (hypothesis) | Authoring |
|---|---|---|---|---|
| Anchor | capital/god seat, settlement, sanctuary, boss arena | session / 20+ min | 3–5 (incl. ≤4 settlements, 3 sanctuaries shared with routes) | fully authored, story-first |
| Major | corrupted site, optional-boss arena, dungeon/ruin, side-quest site | 10–20 min | 4–8 | authored, kit-reuse |
| Minor | camp, shrine, grave field, corruption pool cluster, shortcut | 2–5 min | 12–25 | authored placement, family reuse |
| Micro | vista, lore prop, resource/glint, environmental beat | <1 min | 25–60, main routes first | seeded/masked scatter, cut first |

- **Spacing in travel time, not metres/km:** anchor–anchor = a journey with minors between; meaningful pull ~30 s, p90 dead ≤45 s *inside declared density* (settlement hinterlands + main routes); explicitly justified quiet/danger stretches (corruption fronts, Center approach) may exceed it if named in region brief — Elden Ring field lesson, bounded.
- **Area falls out:** at walk/dash speed (measure from real controller in West greybox; do not assume), a region honouring the table is a *compact* region by construction. If greybox area needs >table counts to avoid dead time, area shrinks. Continent = 5 such regions + border crossings (≥2 per border), not one continuous density field.
- **Sanctuary spacing:** death re-travel ≤~2 min (brief) ⇒ route sanctuaries are density infrastructure, budgeted inside the 15 cap; if a region needs a 4th, merge/cut elsewhere per scope-budget cut rules.
- **Enemy/asset coupling:** ≤2 new families/chapter means most minors/majors must be *compositions* of existing families (role mixes, corruption variants) — BotW recombination, Morta reuse. A region brief that needs 4 new families is over budget before art starts.

## 6. Milestone sequencing (recommendation to planner; not a roadmap edit)

1. **M0 — West template proof (Gate 1A, open-world form):** one region complete: greybox cadence (uncoached: POI ≤45 s p90, main quest locatable without marker), streaming seam sweep, sanctuary travel, ordered main quests tolerant of out-of-order arrival, production art for West families only, device thermal gate. *Exit:* template budgets measured (entries/POI, entries/anchor, ms/seam, MiB resident).
2. **M1 — Replication test (first slice of region 2, e.g. South debut chapter):** prove region 2 costs ≤ West per anchor/minor with new palette/landform + ≤2 enemy families. *Exit:* if replication isn't cheaper, fix template/tools before regions 3–5 — do not parallel-build them.
3. **M2–M4 — Regions 3–5 in story order** (East/North/Center per chapter gates), each: brief → greybox → art families → integration → independent QC → device gate. Center/god seats last (story-locked, highest anchor density, reuse of all families).
4. **Throughout:** chapter gates C1–C12 remain delivery spine; region debuts align to chapters (≤1 region debut/chapter cap); revisits use variant/reskin budget (40-entry cap), Erdtree-style granularity increase instead of new area.
5. **Cut triggers pre-agreed (game_making_workflow):** >90% cap = warn, >100% = stop new starts; cut order micro → minor → optional major → settlement merge; never cut telegraphs, save/sanctuary loop, accessibility, art consistency, 120/60 targets.

## 7. Device / performance gates (per region milestone)

From Eclipsia perf skill (binding numbers) + reference lessons:
- **Frame:** 120 FPS render (8.33 ms), aim 6–7 ms cold; 60 Hz sim never degrades; judged after **15–20 min thermal soak** in representative combat + settlement + seam-crossing route, on POCO test target; "most mobiles" claim needs a lower-tier device check before any release claim (Uncertain until tested — name device in evidence).
- **Draw/overdraw:** ≤100 draw calls preferred / ≤120 hard in combat; overdraw is #1 GPU killer for 256 PPU alpha sprites — opaque/alpha-clipped, tight margins, no fullscreen transparency; ground atlas/merger world-wide.
- **Memory/streaming:** resident = player cell + neighbours + landmark proxies; per-region/encounter atlases ≤2048², ASTC at atlas; cast/VFX residency-by-need; seam sweep returns memory to baseline, no hitch/pop-in crossing borders at dash speed; delta persistence by stable ID survives unload/reload + fast travel.
- **Thermal ladder:** dynamic resolution → VFX/overdraw → FPS panel-divisor ladder 120→60→40 (never 90 on 120 Hz panel); menus/dialogue may cap 60; log every ladder step. Genshin lesson (Interpretation): dynamic resolution/LOD protect frame rate — Eclipsia equivalent is resolution + sprite/VFX density, not 3D LOD.
- **Gate honesty:** PASS/FAIL/BLOCKED/NOT RUN per check; editor FPS, cold-phone FPS and agent claims are not device proof; maker ≠ checker (independent QC incl. device where applicable).

## 8. Reject list (explicit, for roadmap guardrails)

Gacha/live-service cadence & checklist density (Genshin) · km²-scale area, 120 uniform nodes, collectible layer, full chemistry physics, durability (BotW) · punishment economy, wiki opacity, horse-scale dead field, boss inflation, second underground continent (Elden Ring) · roguelite procedural world structure, bespoke cutscene-hour animation, late multiplayer/system adds without swap (Morta/Hades) · 3D/Blender-render production, blind upscale of 48/128 PPU legacy, new placeholders · five regions built in parallel to equal depth · art before greybox cadence proof · silent FPS retarget instead of content cut.

## 9. Prototype / falsifiable tests (Watch → adopt only on evidence)

1. West greybox dead-time heatmap: p50/p90/max travel to minor+ POI; fail = shrink area/add minor, not markers.
2. Uncoached probe: choose direction → meaningful POI ≤45 s p90 → state where main quest waits without marker → return via sanctuary (brief's test).
3. Seam-crossing device run: dash across cell/border seams, frame-time + memory baseline return, thermal soak.
4. Replication cost audit at region-2 slice: manifest entries + agent-hours per anchor/minor vs West.
5. Anchor-density A/B (optional): one subregion Elden-Ring-sparse vs one Genshin-dense micro layer; measure dead time, entries spent, playtest preference — decide micro budget from data.

**Uncertainty summary:** Genshin team/cadence economics and Elden Ring km²/counts are secondary/conflicting (labelled above); BotW density quote is paraphrased interview coverage; Morta/Hades production facts are developer-stated (highest confidence); all Eclipsia counts in §5–6 are Hypotheses for planner ratification against measured West greybox/controller metrics, not canon.
