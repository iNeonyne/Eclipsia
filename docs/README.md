# Eclipsia — Agent Handoff

> **Master directive pointer (2026-12-27):** the canonical primary
> directive is `~/workspace/Eclipsia-Godot/docs/MASTER_AGENT_INSTRUCTIONS.md`
> (Neonyne adopted 2026-12-27; Blazium 0.9.149 / GDScript). Read it
> before Eclipsia work. Priorities (master §16): Foundation > Core
> gameplay > World construction > Chapter 1 > Polish. Validation is
> reported honestly as `PASS` / `FAIL` / `NOT RUN` / `BLOCKED`.
> Improvement system (master §10): `IMPROVEMENT_BACKLOG.md`,
> `IMPROVEMENT_LOG.md`, `RESEARCH_LIBRARY.md`, `TECHNICAL_DEBT.md`,
> `KNOWN_ISSUES.md` in `~/workspace/Eclipsia-Godot/docs/`.
> `~/workspace/ruinlight-design/gdd-canon.md` remains story/design
> truth and wins on story/design conflict (incl. canon §32
> shard-identity law over master §7 generalities).
>
> **Superseded where they conflict with the master directive**
> (labelled, not rewritten — lore/story content below is unchanged):
> Unity / stock-Godot as production engine or build route (history
> only; the `05_TECHNICAL_DESIGN_UNITY.md` filename is legacy);
> hourly/routine GitHub upload and any standing pre-approval to push
> (now: local source of truth, GitHub `iNeonyne/Eclipsia` milestone
> mirror only, explicit Neonyne approval for **every**
> push/PR/merge/release/APK upload/distribution, never force-push);
> screenshot cadence to Neonyne (now: internal capture/inspection in
> the real Blazium renderer is mandatory for visual work, screenshots
> sent to Neonyne **only when Neonyne asks**, never mock/PIL/concept
> substitutes); archive-instead-of-delete for non-needed material
> (now: delete non-needed, hash/reference-verified and reported;
> licence-provenance/canon-history records kept labelled historical;
> canon/unique source never deleted unless Neonyne names it);
> 256 PPU as a literal Unity setting (now: visual-density intent
> translated into Blazium texture resolution/sprite scale/camera
> zoom/pixel density); linear-with-branches structure (open world,
> canon §30). Standing gates unchanged: publish/send/spend,
> canon/identity, listening/device verdicts and resume-after-stop
> need Neonyne's explicit go; asset-final = independent QC, makers
> never self-QC; Chapter 1 fully made before later chapters.
> Master §4 lore-doc names are mapped to existing canon/handoff docs
> in the pointer table in the handoff `README.md` — do not create
> duplicate LORE/WORLD_HISTORY/etc. files.

## Master §4 lore-doc pointer table (2026-12-27)

Master §4 names are **pointers to existing docs**, not new files —
creating duplicate lore files would split the source of truth.
`~/workspace/ruinlight-design/gdd-canon.md` wins on any conflict.

| Master §4 name | Existing canonical home(s) |
|---|---|
| `LORE.md` | `gdd-canon.md` + handoff `docs/01_LORE_WORLD_BIBLE.md` (concept/themes, Elyra, world, gods, entity/corruption) |
| `WORLD_HISTORY.md` | `gdd-canon.md` + `docs/01_LORE_WORLD_BIBLE.md` (Exodus from Threnos, divine civilization/scattering, region identities) + `docs/00_MASTER_GDD.md` §§7–9 |
| `CHARACTERS.md` | `gdd-canon.md` + `docs/02_STORY_BIBLE.md` (Supporting cast: Nia, Maren Holt, religious organization, gods) + `docs/01_LORE_WORLD_BIBLE.md` (Elyra) |
| `FACTIONS_AND_KINGDOMS.md` | `gdd-canon.md` + `docs/01_LORE_WORLD_BIBLE.md` (species/civilizations, Western Region, religious organization) + `docs/00_MASTER_GDD.md` §§7–8, 11 |
| `CREATURES.md` | `gdd-canon.md` + `docs/03_GAMEPLAY_SPEC.md` (Enemy analysis and bestiary, Rare variants) + `docs/01_LORE_WORLD_BIBLE.md` (entity/corruption, sanctuaries/bosses/dungeons world rules) |
| `CHAPTERS.md` | `gdd-canon.md` + `docs/02_STORY_BIBLE.md` (Three-arc structure and chapter outline, final boss/ending) + `docs/06_ROADMAP_AND_ACCEPTANCE.md` (chapter queue/acceptance) |
| `QUESTS.md` | `gdd-canon.md` + `docs/02_STORY_BIBLE.md` (chapter beats, narrative production pipeline) + `docs/06_ROADMAP_AND_ACCEPTANCE.md` (main-quest chain queue) |
| `DIALOGUE.md` | `gdd-canon.md` + `docs/02_STORY_BIBLE.md` (Chapter 1 dialogue v1; text only, Chapter 1 dialogue authorised, later chapters not yet) |



Implementation handoff for **Eclipsia** (formerly Ruinlight), a dark-fantasy
pixel-art action RPG. This README, `AGENT.md`, and `docs/00`–`07` were
rewritten on 2026-12-26 to current reality and override older material where
they conflict. Everything under `docs/source/` (handoff package only; not copied into
the GitHub repo `docs/`) is unchanged source material: useful for canon
detail, but it may still contain superseded engine, camera, and process
assumptions. Do not follow those parts.

## Current reality

- **Title:** Eclipsia (formerly Ruinlight; use the old name only historically).
- **Production engine:** Blazium Engine 0.9.149 + GDScript (canon
  §34, Neonyne 2026-12-27) — MIT Godot fork on the Godot 4.8 line,
  latest stable 2026-12-26, no account/licence/royalty, headless.
  Supersedes the same-day stock-Godot decision (§33, history) and
  Unity + C# (Unity headless licence BLOCKED, batchmode exit 198,
  0 entitlements). Android export needs matching **Blazium**
  templates for the pinned version — never Godot templates.
- **Production project:** `~/workspace/Eclipsia-Godot` (legacy folder
  name; `project.godot` opens unchanged in Blazium, conversion to
  `project.blazium` is a toolchain step — detect `project.blazium`
  first, else `blazium/` keys in `project.godot`, else
  `.autoworkconfig.json`). The Unity project `~/workspace/Eclipsia`
  (Framework V2, Unity 6000.3.31f1) and stock-Godot state are
  reference/reusable-assets only — no new production work there,
  and Unity/Godot proof is historical, never Blazium gate evidence:
  proof is re-earned rung by rung (STATIC→AUTOTEST/Autowork→
  IMPORTED→RUNTIME→BUILT→DEVICE), device proof NOT RUN.
- **Repository:** `iNeonyne/Eclipsia` (public). Hourly auto-upload is OFF (Neonyne, 2026-12-26): manual big upload only when Neonyne asks, secret-audit first; publish/APK needs explicit go each time.
- **Structure:** open world (gdd §30, superseding §29
  linear-with-branches): one connected dense compact continent,
  fixed authored story as an ordered main-quest chain, diegetic
  soft gating, everything scales in regional bands,
  sanctuary-to-sanctuary fast travel (free), optional main-quest
  marker toggle; streaming is a core design system.
- **Art:** pure 2D isometric pixel art, 256 PPU for new world-space art; Sculta/Blender are not the production pipeline; 48/128 PPU assets are legacy migration inputs. Strictly-final = 10 HD props; the rest is candidate until independent QC. Gate 1A not passed, Chapter 1 not done. Progress screenshots off unless Neonyne asks. Game Icon B (crystal eclipse) integrated (Unity-era; Blazium launcher icons still owed).
- **Unity / stock Godot:** reference/reusable-assets/history only
  (canon §34). Never queue Unity builds, licence/Hub fixes, Asset
  Store downloads, or stock-Godot production/templates.
- **Camera:** isometric dimetric, for now and for the demo/first area. A side
  camera is a parked, later authored option outside demo scope: no side
  segments, transitions, or profile art in current work, and no tickets for it
  until Neonyne explicitly reopens it.
- **Target device:** Android, POCO X6 Pro 5G. Controls: touch joystick +
  buttons, plus keyboard support.
- **Performance target:** 120 FPS render + 60 Hz combat simulation, with
  presentation interpolation between sim states and timestamped input
  buffering (200 ms, locked). This is a target to prove on the POCO, not a proven
  result yet.
- **Full-game scope:** five regions, all planned systems. **Chapter count is not a hard limit (Neonyne, 2026-12-26): Muse is free to change the chapter count/structure as the story needs; the 12-chapter/3-arc plan (Arcs I 1–4 / II 5–8 / III 9–12, delegated fix-all 2026-12-26) is the working outline, not locked canon; the superseded 15-chapter outline must not be authored from.**
  **Current gate:** Gate 1A (formerly Phase 1A) — a playable Chapter 1
  slice in the Western Awakening Battlefield (awakening, Nia and Maren,
  one sanctuary, bounded exploration/combat, Dawnbrand Arc, corrupted
  battlefield remnant boss), split into two sequential sub-gates:
  **1A-Greybox** (playable proof, placeholder allowed if labelled) then
  **1A-Production** (production art/audio, POCO verdict). C1 passes only
  when 1A-Production passes; acceptance in doc 06.
- **Assets/code state (2026-12-26):** earlier production/final assets were
  deleted (recoverable trash); current tree is a 1A-Greybox candidate (greybox + Elyra
  white-crystal placeholder sprites (placeholder, not production) + touch
  HUD + enemy pack, plus labelled placeholder cast/enemy/environment
  sprites (environment: 20 sprites). Attack, save, sanctuary and
  streaming modules are implemented in code — **[integrator proof 2026-12-26: compile 6/6 (55 sources, 0 errors / 0 warnings), self-tests 954/954, EditMode 16/16 headless, mutations 5/5, streaming seam stall 0]**;
  integrator wiring then landed (combat/enemy/boss/HUD wired, dash
  3.6 u / 0.32 s, buffer 200 ms, self-tests 9/9 suites, validators
  65/65; Unity licence was dead at that snapshot — later BLOCKED headless, hence canon §33 Godot, then §34 Blazium; Icon B crystal-eclipse integrated; no Play proof in that snapshot). Headless only; that Unity-era proof is history, re-earned in Blazium, never inherited. Nothing is
  POCO-proven, neither 1A-Greybox nor 1A-Production passed, no APK,
  no publish without
  Neonyne's explicit go. Difficulty presets are still open pending
  Neonyne (doc 07 / mechanics §11.4). Detail: doc 06 STATE digest.
- **Development model:** agents-only. Agents do all development work — code,
  scenes, art, builds, tests, screenshots, docs, release preparation.
  Neonyne is director, decider, playtester, and gives publish go/no-go. Never
  ask Neonyne to perform manual editor, coding, asset, build, or debugging
  steps; bring decisions, evidence, playable builds, and real blockers.

## Canon snapshot

Canon imported 2026-12-26 from `~/workspace/ruinlight-design/gdd-canon.md`
(Q1–Q200 + World Q1–Q50 + §20 non-canon + §22 working proposals + later
decisions). That file wins on conflict. Labels: **[Confirmed]** canon/later
Neonyne decisions, **[Working]** authorised proposals Neonyne may revise,
**[Unresolved]** do not invent, **[Non-canon]** unapproved proposals.

- Protagonist **Elyra** **[Confirmed]**, android girl created by the
  Supreme God **Aevon** to protect the world from the outside entity
  **[Confirmed, 2026-12-26]**; **Aurelith** original name. She learns who
  created her only in the finale, told by Aevon — earlier hints allowed, no
  confirmation before then. Girl **Nia** **[Confirmed]** names her Elyra;
  staging settled (gdd §25.7), dialogue not drafted; Nia dies at the end of Chapter 3
  shielding Elyra from Ashwing, a corrupted grave-wyvern (not a true dragon, gdd §25.8). Healer **Maren Holt**
  **[Confirmed]** is a man (he/him) who only suspects Elyra's identity from
  forbidden texts; he lives with a corrupted arm/hand, loses his healing
  magic, and learns plant/herbal healing.
- Designed able to kill beings that normally cannot die in order to protect
  the world, free the trapped Aevon, and absorb corruption (not created simply
  to kill the Supreme God); ends choosing her own purpose, killing/freeing Aevon to
  protect the world, losing all crystal powers, keeping Elyra's name, no
  post-credits **[Confirmed]**.
- Fixed authored story, no branching; five regions, six
  major species, corruption from outside before the Divine War, full
  corruption irreversible **[Confirmed]**. **Exodus + gods scattered
  [Confirmed core, Neonyne, 2026-12-26; small details delegated]:** the
  races once lived together in the Center around Threnos, fled outward
  after Aevon's sacrifice, built the ring capitals (Aldenmere, Kharum
  Gathering — no permanent capital, Karadun, Lirathen) around ruined,
  unclaimed Threnos, and warred over land, resources, blame, and the gods;
  concentrations are settlement patterns, real but never exclusive, and
  blame myths are believed, never true. The eight lesser gods once worked
  under Aevon in one order centred on Threnos and went their separate ways
  after the sacrifice with no successor — Protector/Purist are
  philosophies, not blocs, and each god's stance toward Elyra is
  individual (Q29/Q31/Q32). The church's pantheon worship preserves the
  old shared order and Exodus sanctuary network; it does not mean the gods
  still act as one. Ending return to Threnos is a memorial/garden, not an
  empire. God names are **[Confirmed]** (delegated Q26); god domains,
  element/skill/chapter-beat names are **[Working]**.
- **Chapter count is not a hard limit (Neonyne, 2026-12-26): Muse is free to change the chapter count/structure as the story needs; the 12-chapter/3-arc plan (Arcs I 1–4 / II 5–8 / III 9–12, delegated fix-all 2026-12-26) is the working outline, not locked canon; the superseded 15-chapter outline must not be authored from.**
- Crystal forms (Neonyne, 2026-12-26): her floating white crystal shards
  assemble into weapon forms — Dual Blades (Radiance, Ch.1), Sword (Ember,
  Ch.2), Scythe (Void, Ch.4) — each with its own basic chain, 3 skills and
  1 ultimate that enhances that form (Eclipse Requiem variants, Ch.8).
  Form button switches unlocked forms (0.35 s morph, 1.0 s switch cooldown,
  no i-frames; cooldowns persist across forms; ultimate locks the form).
  This supersedes the old "exactly 3 normal skills + 1 ultimate, no manual
  switching" loadout. Fixed element per skill, individual cooldowns,
  separate crystal-repair energy and ultimate gauge; ultimate self-damage
  never lethal/below 1 HP **[Confirmed]**. Design:
  `~/workspace/ruinlight-design/crystal-forms/DESIGN.md`; placeholder art
  only for forms until production form art passes its gate. Weapons are her flying shards visibly assembling (§32) — never solid conventional weapons.
- Hit-to-analyse enemies, bestiary outside combat only, no defeat counts,
  locations as region/spawn areas/conditions; rare variants ~5%, readable but
  unmarked, Q200 unique-material drops yes, never a farm gate **[Confirmed]**.
- Levels + crystal progression, no conventional gear; everything scales
  including optional bosses; death always returns to last sanctuary, dungeon
  progress lost, story/crystal/bestiary kept **[Confirmed]**.
- Sanctuaries heal/repair/save/skill-reset/fast-travel, corrupted ones
  cleansed, resting respawns regular enemies only with anti-farm rules;
  optional dungeons are handcrafted rooms procedurally arranged
  **[Confirmed]**.
- Corruption is not an element, Void is distinct, corruption visuals stay
  distinct from Elyra's white crystal core/shards **[Confirmed]**.

Complete canon summary: `docs/00_MASTER_GDD.md`. Guardrails: `AGENT.md`.
Detail: docs 01–07. Unresolved/non-canon lists: master §§15–16.

## Read order

1. `README.md` (this file) — current reality.
2. `AGENT.md` — development rules, hierarchy, acceptance.
3. `docs/00_MASTER_GDD.md` — consolidated design.
4. `docs/01_LORE_WORLD_BIBLE.md` through `docs/07_DECISIONS_NEEDED.md` —
   lore, story, gameplay, art, technical design (doc 05 filename keeps UNITY for link stability; body is Blazium-headed, Unity/Godot-era wording is labelled history), roadmap/acceptance,
   and genuinely open decisions, all rewritten to current reality.
5. `docs/source/` — original consolidated GDD and first-area asset brief.
   Preserve confirmed Q/World-Q decisions and the distinction between
   confirmed canon and authorised working-canon proposals. Never discard or
   silently rewrite source material.

## How work proceeds

- Roadmap canonical: `docs/06_ROADMAP_AND_ACCEPTANCE.md` in this handoff.
  `~/workspace/ruinlight-design/roadmap.md` mirrors it only; on conflict
  doc 06 wins — update doc 06 first, then mirror.
- Agents continue along the roadmap without stopping for approval at every
  milestone. Approval is required for **publishing** (including sending an APK
  anywhere) and for **major direction changes** (engine, camera, canon,
  scope, monetisation/distribution). Everything inside the approved direction
  is the agents' job to execute and verify.
- Production assets, not placeholders — with one named exception:
  placeholders are allowed in **1A-Greybox** (playable proof) if labelled
  placeholder wherever shown and listed in its placeholder inventory.
  They must never ship in, define, or be presented as the 1A-Production
  build/demo, and never enter the Final Assets Space.
- **Eclipsia Final Assets Space** (slug `ruinlight-final-assets`) is
  **frozen/history** until the Framework V2 art pipeline (greybox →
  style lock → pilot → batch) produces new final/production assets;
  then keep it organised and exclude placeholders, old replaced sets,
  and source/tool files.
- Free assets only, each with recorded licence and provenance. Unity Asset
  Store files (historical downloads) stay out of the public repository.

## Acceptance in one line

A change is done when it is proven at the rung it claims —
STATIC→AUTOTEST (Autowork)→IMPORTED→RUNTIME→BUILT→DEVICE in
Blazium (canon §34), shown working in-game at phone size, and —
for feel or performance claims — has POCO evidence. No Unity/
Godot proof is inherited. Unverified work is labelled unverified;
NOT RUN is never PASS.


**Elyra design (approved identity, Neonyne 2026-12-26 — C Battlefield Wanderer, hood off/down; the earlier production v3 sprite was rejected and is a replaced set, not current):** short white bob, red eyes/gems, thin gold halo + round gold ear units, hood-down tattered black cloak, purple scarf/lining only, fighting outfit variant C direction (2026-12-28: combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour), black cloth gloves with gold trim kept (replaces skin-hands lock), white floating crystal shards (never purple) as a separate layer. Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Android cues (Neonyne, 2026-12-28, LEDGER D16; options 1+2 combined): at full health subtle seams, gold ear units, ring irises, sternum port; when hurt, left chassis damage reveal. Ceramic doll option 3 NOT chosen. CAST8-03 mapping: tier 0 / full health = subtle seams, gold ear units, ring irises, sternum port; D1 (≤50% HP) = left chassis reveal begins; D2 (≤25% HP) = left chassis reveal progressed / further exposed. No D1/D2 art exists yet; selection falls back to base honestly. Pure 2D at 256 PPU; Halo arc (Neonyne, 2026-12-28, LEDGER D17): Elyra starts with a FULL halo; it gets more damaged/cracked as she becomes more human and breaks completely at the end — halo damage = humanity progress (story arc), story-permanent and monotonic, never repaired by healing/rest/sanctuary/death-respawn, and distinct from the D16 battle-damage left-chassis reveal (HP-based, reversible by heal). Stage plan H0 full → H1 hairline crack → H2 cracked → H3 fractured/missing segment → H4 broken/absent (finale/epilogue); endpoints + permanence are canon, the chapter/beat mapping is proposal (state table in `studio/evidence/elyra-halo-arc-cycle9/`). Halo is a separate sprite layer like the shards (stage flag in save; orthogonal to CAST8-03 damage tier), so body frames are not re-authored per stage. No halo-stage art integrated/final; look verdict Neonyne's (D3). Not to be confused with the Cinder Halo skill. Legs (Neonyne, 2026-12-28, LEDGER D18): armoured legs / thigh boots KEPT; the soft cloth-leg variant is NOT chosen. Less arm armour + black cloth gloves with gold trim stay (D15). production candidate, not final until independent QC/playtest/device proof. Detail: doc 04 §3 + gdd-canon §26.
