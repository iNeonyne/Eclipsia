# Eclipsia Roadmap — DRAFT (applying studio process)

> **2026-12-29 locked-style roadmap (candidate, wins on style/camera/scale):** `studio/ROADMAP-STYLE-ARENA-CH1-2026-12-29.md` — arena proof gate to Chapter 1, Playbooks 149-152. Older roadmap below = history/planning input, not current style truth.

> ⚠️ **HISTORICAL / SUPERSEDED 2026-12-27.** Working roadmap = `studio/03-ROADMAP-P0-P1.md`; process = `10-roadmap-studio-process.md`; canonical roadmap = handoff doc 06. Do not execute from this draft (it carries superseded desktop scope).


> **Status: DRAFT for director review. Not canon, not the canonical roadmap.**
> Does not overwrite existing roadmap docs (handoff doc 06 remains canonical until Neonyne says otherwise).
> Process basis: `10-roadmap-studio-process.md` in this folder.
> **No invented dates.** Relative phases + relative sizes only: **S** = small (one focused iteration chunk), **M** = medium (several iterations / one track), **L** = large (multi-track, multi-iteration). Sizes are planning guesses to be replaced by measured slice velocity.
> Director: Neonyne. Execution: AI agents in parallel on disjoint scopes, independent QC (makers never self-QC). Publish / spend / send / canon-identity / listening-device verdicts / resume-after-stop need explicit Neonyne approval.

## 0. Where we actually are (honest baseline)

Per task context at drafting time:

- Story-driven dark-fantasy action RPG. **Locked: 3D isometric** (just pivoted from 2D iso). Engine: **Godot/Blazium 0.9.149**. Modelling: **Blender 5.2.4**. Platforms: **Android mobile-only (no desktop)**.
- Combat identity: Elyra's crystal shards assemble into **Dual Blades / Sword / Scythe**, each **3 skills + ultimate** (ultimate enhances form, also damages Elyra); **dash, soft auto-aim, enemy telegraph floor 0.45s, max 6 enemies** in an encounter.
- Chapter 1: **Briarford** (plaza / shrine / orchard / ford), cast **Nia / Maren / Alba**, **boss**. Wider scope: **5 regions, 12-chapter outline** (outline exists; later chapters not built).
- Reusable from 2D era: existing **code / dialogue / audio / UI** (reuse value to be audited per system — see Unknowns). **Town demo (2D) done** — reference for layout/dialogue flow, not a 3D asset source.
- 3D so far: **Elyra / well / stairs prototypes — not 1:1, no rig yet.** No production 3D pipeline proven end-to-end.
- **Chapter 1 not ready. Gate 1A 0/2 not passed.** Device/FPS/touch, playtest and visual-quality verdicts: NOT RUN for the 3D direction.

Plain reading: Eclipsia has a **concept + story outline + reusable 2D-era systems + 3D prototypes**. In studio terms that is **late Concept / early Pre-production for the 3D game**, regardless of how much 2D work preceded it. The pivot reset the riskiest assumptions (art pipeline, rig/animation, camera/readability, performance) to unproven. The roadmap below therefore re-proves them in risk order instead of jumping to Chapter 1 production.

## 1. Pillars (filter for every cut decision)

Derived from locked context — director to confirm/edit at Gate P0:

1. **Shard-form combat** — flying shards visibly assemble into forms; fast, readable, telegraphed (0.45s floor, ≤6 enemies).
2. **Story-first dark fantasy** — authored chapters, text dialogue, Briarford cast beats land emotionally.
3. **Readable 3D isometric world** — strong contrast, no blending, volume/depth, landmark navigation; presents well in motion, not just stills.
4. **Mobile-viable performance** — Android mobile-only (no desktop) from one build; device proof, not emulator hope.

Anything serving no pillar is a Won't until a gate re-opens it.

## 2. Phase map (relative order, no dates)

```
P0 Re-baseline ──► P1 3D Prototype ──► P2 Vertical Slice ──► P3 Ch1 Production ──► P4 Ch1 Alpha ──► P5 Ch1 Beta ──► P6 Device Proof / RC ──► (director gate) ──► Ch2+ / Regions
   (audit+lock)     (greybox fun+tech)   (Briarford street     (build Briarford      (feature-       (content-      (named build on
                                          + combat, final       full, systems         complete)       complete,       real devices)
                                          quality)              complete)                             polish/balance)
```

Gate 1A (existing) should be **mapped onto P1/P2 exit criteria** by the coordinator rather than run as a parallel definition — one gate vocabulary. Until that mapping is approved, report Gate 1A as-is (0/2) alongside P-phase status; do not silently redefine it.

### P0 — Re-baseline & lock (Size: S)

**Question:** What exactly survived the 2D→3D pivot, and what are we proving first?
**State at exit:** Written baseline everyone builds against; no new content production yet.

Work:
- Audit reusable 2D code/dialogue/audio/UI per system: **Keep as-is / Adapt / Rewrite / Drop**, with evidence (runs in current Blazium build? depends on 2D nodes/coords?).
- Lock technical budgets (draft values, to be validated in P1/P2): camera angle/FOV/zoom range, character scale, poly/texture budgets, draw-call/light budget, target frame rate tiers for Android mobile-only (no desktop), input (touch + desktop) scheme.
- Lock art direction for 3D iso: reference board (≥3 reference games benchmarked), material/lighting language, Elyra identity translation to 3D (hood-off identity; shards as separate layer), Briarford architecture language.
- Count Chapter 1 content list (rooms/streets, NPCs, enemies, boss, props, dialogue lines, audio cues, UI screens) — counted, not guessed.
- Write P1 + P2 gate criteria, MoSCoW (§5), risk register (§6), cut list (§7) **before** building.

**Exit gate P0:** Baseline doc approved by coordinator; reuse audit table complete; budgets + counted Ch1 list exist; P1 validation question written. **FAIL looks like:** "reuse" assumed without running it; budgets absent; Ch1 scope described in adjectives.

### P1 — 3D Prototype / First Playable (Size: M)

**Question:** Is 3D-iso shard combat fun and readable, and can Elyra move/fight in 3D at all?
**State at exit:** Greybox Briarford street fragment; Elyra (prototype model, first rig) moves, dashes, soft-aims; one form (recommend **Dual Blades** first — fastest read on shard assembly) with basic attack + 1 skill; 1 enemy type with ≥0.45s telegraph; ≤6-enemy encounter cap enforced; camera follows without clipping through test geometry.

Tracks in P1:
- *Systems:* 3D movement/collision, dash, soft auto-aim, telegraph system, encounter cap, camera follow/occlusion handling, touch + desktop input stubs.
- *Asset/pipeline:* **First rig** (Elyra), idle/run/attack/dash animation blockouts, Blender→Blazium import pipeline v1 (scale, materials, naming, manifest), shard assembly VFX blockout.
- *World:* greybox street + plaza edge (spatial identity, circulation, focal point — layout first, decoration never as ground-fix).
- *Reuse:* dialogue/UI/audio hooks proven in 3D scene or flagged Rewrite.

**Exit gate P1 (all must PASS; NOT RUN = not passed):**
- [ ] Fresh tester (not the maker) completes move → dash → fight → kill loop without developer guidance.
- [ ] Telegraphs readable at gameplay camera distance; 0.45s floor respected in data, not just intent.
- [ ] No camera clipping / character clipping through test geometry in capture.
- [ ] Rig + import pipeline repeatable by a second agent from written steps (pipeline, not heroics).
- [ ] Frame rate measured in-engine on desktop; Android build at least boots + runs the greybox (full device proof is P6, early smoke is P1).
- **Kill/pivot trigger:** combat unreadable or unfun after agreed iteration budget, or rig/pipeline cannot be made repeatable → stop, rework approach (camera, form design, rig method) before any final-quality art. Do not rescue with content.

### P2 — Vertical Slice: Briarford Street + Combat (Size: L)

**Question:** What will finished Eclipsia feel like — and what does one street / one character / one enemy really cost?
**State at exit:** One continuous, near-final-quality slice: **Briarford street → plaza edge → shrine approach** (exact bounds locked at P0), containing exploration, NPC dialogue beat (one of Nia/Maren/Alba), sanctuary/shrine interaction stub, and a full combat encounter. Target play length: a few minutes of polished continuous play — cut content, not quality.

Must include (all core systems at minimum):
- Elyra final-quality model + rig + core animation set (idle/run/dash/hurt/death + Dual Blades attacks/skills; Sword/Scythe at least form-swap + basic attack if locked as slice Must at P0 — otherwise explicitly deferred to P3, see §5).
- Shards visibly assembling into form(s); ultimate demonstrated if form is in slice scope (incl. self-damage rule).
- 2 enemy types max, telegraphs, soft auto-aim, dash, health/death → sanctuary respawn loop.
- Final-quality street environment set (modular buildings/props, ground materials with real transitions, lighting/day look), UI (HUD, dialogue, pause), audio (music sting/loop, combat SFX, UI) at target quality.
- Save/load stub, settings stub, Android mobile-only (no desktop) builds of the slice.
- **Measured unit costs:** one building module, one prop, one NPC, one enemy, one street segment, one animation — actual agent-time incl. rework/QC. This is a deliverable, not a by-product.

**Exit gate P2 (the big gate):**
- [ ] Maker conformance + technical validation for `production` art status (58 §11A.1) in real Blazium renderer captures + playable build; independent QC re-runs code/proof claims only (makers don't self-QC code/proof), Neonyne look verdict decides look — no independent art-QC gate (PB-D14).
- [ ] Playtest: fresh players finish slice, report combat readable/fun; dialogue beat lands; no guidance needed.
- [ ] Performance: slice meets draft frame budget on desktop + at least one real Android device (smoke tier; full matrix P6).
- [ ] Unit costs measured; Ch1 forecast rebuilt from them (features × polish × content vs capacity). If forecast doesn't fit, scope cuts (§7) applied **now**, before P3.
- [ ] Post-mortem: Keep / Rework / Defer / Cut per system.
- **Decision:** Proceed to Ch1 production / Proceed with rework list / One more constrained slice iteration / Pivot-shelve. Director informed with evidence; identity/look verdicts are Neonyne's; art status is `blockout / candidate / production` (58 §11A.1, maker conformance + technical validation) and independent QC covers code/proof claims only (PB-D14).
- **Kill trigger:** quality bar missed *or* unit cost × Ch1 content exceeds capacity even after §7 cuts → shrink Ch1 (fewer areas/enemies/forms at same quality) or rework pipeline. Entering P3 on hope is prohibited by this draft.

### P3 — Chapter 1 Production (Size: L)

**Question:** Build all of Briarford Chapter 1 through the proven pipeline.
**State at exit:** All Ch1 areas (plaza / shrine / orchard / ford), full cast (Nia/Maren/Alba + supporting NPCs), all three forms (Dual Blades/Sword/Scythe, 3 skills + ultimate each), enemy set, **boss**, quest/dialogue flow start-to-finish in rough-but-complete form.

Tracks (parallel, disjoint scopes, shared integration cadence):
- *Systems:* remaining forms/skills/ultimates, boss AI/phases, quest/state, sanctuary/fast-travel within Ch1 scope, progression/crystal stub as designed, settings/save completeness.
- *Asset:* NPC/enemy/boss models+rigs+animations, modular Briarford kit expansion, orchard/ford environment sets, VFX per form, icons/UI art.
- *World/level:* plaza, shrine, orchard, ford layouts; circulation, landmarks, encounter placement (≤6, telegraph sightlines), ground/transition quality.
- *Narrative/audio/UI:* Ch1 dialogue implementation, music/SFX set, HUD/menus/journal as scoped.
- *QA/perf (continuous, not end-loaded):* integrated builds, playtests, capture QC, Android smoke per milestone.

**Exit gate P3 → Alpha entry:** content list from P0 checked item-by-item; missing items are named with owner, not discovered at alpha.

### P4 — Chapter 1 Alpha (Size: M)

**Question:** Is everything in, even if rough?
**State:** **Feature-complete Ch1**: playable start-to-finish (opening → boss → chapter end state), all forms/skills/ultimates, all areas/cast/boss present in some working form. Placeholder polish allowed; missing features not allowed.
**Rules:** No new features/systems after alpha entry without explicit director/coordinator approval recorded as a scope change with a trade (what moves down).
**Exit gate P4:** Full playthrough by non-maker without developer intervention or progression blockers; feature checklist PASS/FAIL/NOT RUN published; bug list triaged (blocker/major/minor); performance snapshot on device.

### P5 — Chapter 1 Beta (Size: M)

**Question:** Is Ch1 stable, balanced, polished?
**State:** **Content-complete/locked Ch1**: final art/audio/text in, only fixes/balance/polish. External/fresh playtest round; difficulty + telegraph fairness tuning; localisation-ready text lock if applicable.
**Exit gate P5:** Zero known blocker/critical bugs; no progression soft-locks in full playthroughs; balance pass signed by independent QC; performance at target on test device(s); content lock declared in writing.

### P6 — Device Proof / Release Candidate (Size: M)

**Question:** Does this exact build hold up on real hardware and store rules?
**State:** Named RC build (version + hash), Android mobile-only (no desktop).
Work: device matrix (at minimum: current test phone tier + one lower tier if obtainable; desktop reference), full sessions (first launch, full Ch1, save/resume, interruptions/backgrounding, offline), sustained performance (frame time, memory, thermal/battery, startup/load, download/installed size), touch-control verdict, store-readiness checklist (signing, declarations, screenshots from real build, rating) — **preparation only; publish/send/spend still need explicit Neonyne approval.**
**Exit gate P6:** Device proof report PASS/FAIL/NOT RUN per criterion; residual risks accepted in writing with owner/workaround; director decision point: ship Ch1 as demo/release, continue to Ch2, or iterate. **No APK/distribution without explicit go.**

### Beyond Ch1 (not sized — deliberately)

Chapters 2–12 and the other 4 regions stay at **outline level** until Ch1 beta/device proof. Each future chapter/region re-enters at P2-lite (slice of its new biome/enemy/mechanic) → production → alpha → beta, reusing Ch1 pipelines and measured unit costs. Sizing them now would be invented precision. The 12-chapter outline is a story asset, not a production commitment.

## 3. Track view (who builds what, when)

| Track | P0 | P1 | P2 Slice | P3 Production | P4 Alpha | P5 Beta | P6 RC |
|---|---|---|---|---|---|---|---|
| Systems/code | reuse audit, budgets | movement/dash/aim/telegraph/camera | combat+dialogue+save stubs final-quality | forms/boss/quest/progression | feature freeze, fixes | balance, stability | perf, lifecycle, store tech |
| Character/asset | art direction, scale lock | first rig, blockout anims | Elyra final, 1 NPC, ≤2 enemies, street kit | full cast/enemies/boss, orchard/ford kits | gap-fill only | polish only | size/optimisation |
| World/level | counted Ch1 list, layout intent | greybox street | street→plaza→shrine final | plaza/shrine/orchard/ford full | playable-complete check | encounter/balance tuning | — |
| Narrative/audio/UI | dialogue/audio reuse audit | hooks proven | one beat + HUD/dialogue/audio final-quality | full Ch1 dialogue/music/SFX/UI | text complete | text lock, mix pass | store assets from real build |
| QA/QC/perf | gate criteria written | playtest + capture | independent QC + unit-cost measure | integrated builds, smoke on Android | full playthrough, triage | external playtest, blocker=0 | device matrix proof |

## 4. Dependencies & critical path (draft)

Critical path (zero-float chain — slip here slips everything):

```
Reuse audit + budgets (P0)
  → Elyra rig + import pipeline (P1) ──► animation set ──► combat feel (P1/P2)
  → Camera + telegraph readability (P1) ──► encounter design (P2/P3) ──► boss (P3)
  → Slice unit costs (P2) ──► Ch1 scope lock ──► P3 production volume
  → All forms/skills (P3) ──► Alpha feature-complete (P4) ──► Beta content lock (P5) ──► Device proof (P6)
```

Key dependencies (deliverable / owner / needed-by phase):

| Dependency | Blocks | Notes |
|---|---|---|
| Rig + animation pipeline repeatable | Every character/enemy/boss; combat polish | Single biggest unknown today (no rig yet). Risk-first: P1. |
| Camera/occlusion solution in 3D iso | Level design, encounter readability, art scale | Prove in greybox before final street art. |
| Modular Briarford kit + ground/material language | Plaza/orchard/ford production | Slice street is the kit proof; don't build 4 areas before 1 street passes QC. |
| Form/skill design data (3 forms × 3 skills + ult) | Animation, VFX, UI, balance, boss design | Dual Blades first; Sword/Scythe data can be designed in parallel, built after slice verdict. |
| Dialogue/quest state system (reuse verdict) | NPC beats, chapter flow, alpha playthrough | Audit in P0; rewrite decision is a P1 blocker if Keep fails. |
| Android build + device access | Perf verdicts at every gate | Smoke early (P1/P2), proof late (P6). Device verdict needs Neonyne gate where applicable. |
| Independent QC capacity | Every gate | Parallel makers without parallel QC = queue. Staff QC as a track, not a favour. |
| Director approvals (identity/publish/spend) | Look lock (P2), any distribution (P6+) | Batch decisions at gates; don't drip-block tracks. |

Float work (can slip/help critical path): extra props/variants, orchard/ford dressing, additional SFX, UI polish beyond slice set, Ch2 writing/design exploration (only if it doesn't steal Ch1 critical capacity; parallel Ch2 *production* before Ch1 slice passes is a Won't in this draft).

## 5. MoSCoW for Chapter 1 (draft — lock at P0)

**Must (Ch1 fails without):** 3D iso movement/camera/dash/soft-aim; telegraph system (0.45s floor, ≤6); Elyra rigged + animated; Dual Blades/Sword/Scythe with 3 skills + ultimate each *(by alpha; slice may carry subset — see P2)*; Briarford plaza/shrine/orchard/ford playable; Nia/Maren/Alba beats; boss encounter; dialogue system; HUD/save/settings; sanctuary respawn; Android+desktop builds; independent QC + device proof.
**Should:** form-swap fluidity polish, enemy variety beyond minimum, ambient NPC life, day-look lighting polish, journal/map aids, accessibility options (text size, telegraph assists).
**Could:** extra props/variants, optional side content in Briarford, photo/capture niceties, extra music layers, cosmetic shard trails.
**Won't (this chapter):** Regions 2–5 production, Chapters 2–12 production, multiplayer, voice acting (text dialogue only), conventional gear/loot systems, open-world streaming beyond Ch1 needs, new forms beyond the three, publish/store launch without director go.

Musts must fit in ~half–60% of capacity; if P2 unit costs say they don't, §7 cuts fire — Must list shrinks by director decision, not by silent slippage.

## 6. Risk register (draft)

| # | Risk (specific) | P×I | Trigger (observable) | Response |
|---|---|---|---|---|
| R1 | 3D rig/animation pipeline (Blender 5.2.4 → Blazium) cannot produce repeatable, good-looking Elyra animation; every character queues behind it | High×Large | P1 rig not repeatable by 2nd agent, or anims fail QC twice | Proactive: P1 spike first, one character only. Contingency: simplify rig/anim set, stylise motion, cut animation count before cutting forms. Owner: character track. |
| R2 | 3D iso camera occludes combat / telegraphs unreadable at gameplay zoom, esp. on phone screen | Med×Large | Fresh testers miss telegraphs / lose Elyra in P1/P2 playtest | Proactive: greybox readability test, contrast/telegraph language, occlusion fade. Contingency: camera angle/zoom change, encounter arenas opened up, enemy cap below 6 in tight spaces. |
| R3 | Slice unit cost × Ch1 content exceeds agent capacity (scope = features×polish×content) | High×Large | P2 measured costs forecast Ch1 beyond capacity after Could/Should cuts | §7 cut order; shrink areas/enemies/variants at same quality; director scope decision at P2 gate. |
| R4 | 2D-era code/dialogue/audio/UI reuse is less than assumed (2D assumptions baked in) | Med×Med | P0 audit marks core system Rewrite | Budget rewrite in P1; do not build P2 slice on unproven reuse. |
| R5 | Android performance/thermal fails at final art density (lights, VFX shards, draw calls) | Med×Large | P2 slice misses frame budget on real device | Budgets at P0, smoke at P1/P2, modular kit + material discipline; contingency: density/light/VFX scaling tiers. |
| R6 | Parallel agents produce inconsistent style/scale (the "every banner different" failure in 3D form) | High×Med | Slice QC finds style/scale drift across makers | Art bible + kit + reference captures; independent QC per asset; WIP limits; one integrator. |
| R7 | Boss + 3 forms × (3 skills+ult) design/animation/VFX volume underestimated | Med×Large | P3 form/boss tasks repeatedly split/overrun | Dual Blades slice proof first; data-driven skills; boss built from proven enemy/telegraph parts. |
| R8 | Gate definitions drift (Gate 1A vs P-phases vs "Ch1 ready") → false readiness claims | Med×Med | Status reports use undefined % / mixed gates | One vocabulary, PASS/FAIL/NOT RUN per criterion, Ch1 ready only after P5+P6 + playtest/device proof. |
| R9 | Director-approval bottlenecks (identity/publish) stall tracks or get bypassed | Low×Med | Tracks idle awaiting verdict; or work proceeds without go | Batch decisions at gates with evidence packs; gates respected — no publish/spend/send without explicit go. |
| R10 | Story scope (12 chapters/5 regions) pulls production before Ch1 proven | Med×Large | Ch2/region production starts pre-P2-pass | Won't list (§5); outline/design exploration only with spare capacity. |

Review top-3 at every gate; update probability/impact with evidence; preserve why decisions changed.

## 7. What to cut first (pre-agreed order)

When a gate forecast doesn't fit, cut in this order — quality of Musts last:

1. **Coulds** entirely (extra props/variants, side content, cosmetic trails).
2. **Shoulds** with workarounds (ambient life, journal/map aids → simpler versions).
3. **Content quantity at same quality:** fewer orchard/ford sub-areas, fewer enemy variants (reuse rigs/anims), fewer NPCs with dialogue, smaller Briarford footprint.
4. **Feature variants:** skill variants/VFX flourishes per form (keep 3 skills + ult identity; simplify execution), boss phase count (keep boss, fewer phases).
5. **Slice/alpha subsetting:** Sword/Scythe full skill sets move P2→P3 (already allowed); ultimate polish deferred to beta.
6. **Only by director decision:** quality bar, a whole form, a whole Ch1 area, boss removal, platform drop. These change the game's identity — never a scheduling tweak.

Never cut: telegraph readability, independent QC, device proof, save/resume integrity. Cutting proof to save time manufactures false readiness.

## 8. Honest unknowns (what this draft does not know)

- **No measured velocity** for 3D modelling/rigging/animation/import/QC in this team+toolchain yet — all S/M/L sizes are guesses until P2 unit costs exist. Any date derived before P2 would be fiction.
- **Reuse fraction** of 2D code/dialogue/audio/UI unknown until P0 audit runs it in the 3D build.
- **Rig approach** (bone count, IK, cloth/hair/shard attachment, facial needs) undecided; Elyra/well/stairs prototypes are not 1:1 and unrigged.
- **Performance envelope**: target FPS tiers, device floor, thermal behaviour, installed size — draft budgets needed at P0, proof at P2/P6. "120 FPS on most mobiles" type targets must be re-validated for 3D, not inherited from 2D.
- **Camera final**: angle/zoom/occlusion solution unproven in 3D streets + combat.
- **Touch control scheme** for dash/aim/form-swap/skills/ultimate unproven with fresh players.
- **Boss design** specifics, enemy roster count, Ch1 play length, dialogue volume — counted at P0, not assumed here.
- **Audio/UI final scope** for 3D (spatial audio needs, HUD readability on phone) unscoped.
- **Gate 1A mapping** to P1/P2 criteria needs coordinator/director approval; currently 0/2.
- **Capacity**: agent parallelism helps only with disjoint scopes + QC/integration capacity; effective throughput unknown until P1/P2.
- **Distribution route** (store vs direct, monetisation) not decided in this draft and gated by Neonyne approval regardless.

## 9. Reporting format per gate (proposed)

One digest per gate (no per-agent spam): Phase + gate criteria PASS/FAIL/NOT RUN · Evidence (build/captures/test report) · Measured velocity/unit cost vs plan · Top risks + triggers · Cuts applied · Decision needed from Neonyne (if any) · Next phase + its gate criteria. Chapter 1 is "ready" only when P5 beta + P6 device proof + playtest pass — never on internal checks alone.

## 10. Sources

Process sources are listed in full in `10-roadmap-studio-process.md` §11 (Ubisoft creative process, producer milestone/estimation guides, GDC agile, MoSCoW, critical path, mobile release testing). Eclipsia facts above come from the task context supplied for this draft; where they conflict with older docs/memory (e.g. 2D vs 3D), the then-locked 3D-isometric pivot in the task context was followed [HISTORICAL — superseded 2026-12-28 by HD-2D detailed 2D cast in iso 3D town] and flagged for director confirmation at P0.
