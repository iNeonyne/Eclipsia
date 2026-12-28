# Gate 1A blocker burn-down map — cycle 3 entry (2026-12-28)

> Read-only map. No gate is passed, upgraded, or re-scored here.
> Sources: `studio/CURRENT.md`, `studio/GATE-MAP.md`,
> `studio/04-GATES-AND-QC.md`, `studio/LEDGER.md`,
> `studio/DECISION-PROPOSALS-CYCLE2-2026-12-28.md`,
> `studio/GATE1A-AUDIT-2026-12-28.md` (historical), canonical criteria
> `docs/docs/06_ROADMAP_AND_ACCEPTANCE.md` §5 (+ §8/§9, Q-8/Q-9/Q-10–Q-14),
> evidence dirs listed in §6. Tree at map time: HEAD `123a049` +
> cycle-2 game lanes uncommitted + Playbook (`workflows/`) wave
> mid-commit. Nothing was staged/committed/pushed for this map.

## 0. Honest headline

- **Gate 1A: 0/2. G1A-G 0/11 PASS, G1A-P 0/7 PASS. Chapter 1 NOT READY.**
  No evidence found that contradicts this. Every item below is
  FAIL, NOT RUN, or BLOCKED; several have strong headless sub-legs,
  and a sub-leg PASS never upgrades its item (04 §4 proof ladder).
- Strongest sub-legs (all headless/moving-tree, none gate-passing):
  full Autowork **520 tests / 37,890 asserts / 0 failing** after
  integrator wiring; Ch1 route walk **35/35 no-teleport**
  (`max_step_m=0.397<0.5`, scripted dialogue/boss, HP topped);
  Briarford collision **136 placements capsule-cast**; audio registry
  **80 events wired in `main_3d`**; combat scope Dual-only enforced
  fail-closed, ult floor + 200 ms buffer code PASS.
- Hard FAILs standing: **residency 2,063.85 MiB vs 80 hard / 64 target**
  (G6), **APK export FAIL (config)** — Android build-tools 36.1.0
  missing, only 34.0.0, no licences dir, adb blocked, no APK (G7),
  **placeholder/final-art zero** (G1A-P item 1), **Q-14 stale pins /
  Q-9 unmeasured** (G11), character audit FAILs (cast/enemy 8-dir
  unwired, shard countability, navy elsewhere).
- NOT RUN, in full: device/FPS/touch/thermal, listening, fresh-player
  playtest, Neonyne look/playtest verdicts, EF1–EF9, FPS-equivalence,
  renderer draws, frozen-tree rerun of the cycle-2 tree.
  Independent code QC of cycle 2 is still owed (makers ≠ QC, 04 §5).
- Critical path in one line: **freeze + independent QC → D13 residency
  decision → frozen truth rerun (G6) → build-tools 36 → APK BUILT
  (G7) → device + fresh-player legs (G1/G2/G8/G9) → G1A-G verdict →
  production fitting (EF9 first) → device soak + listening + Neonyne
  verdict → G1A-P verdict.** G1A-P cannot close before G1A-G: doc06 §5
  makes G1A-P a re-run of G1A-G acceptance on the production build,
  and production fitting is authorised by passing G1A-G.

Blocker classes used below (primary first): **code-fixable now** /
**needs user decision D#** (LEDGER §2; D2/D4/D7/D8 are studio/
coordinator-owned, the rest Neonyne) / **needs device** /
**needs art verdict** (Neonyne look/identity; there is no art-QC
gate) / **needs frozen tree**. "Owner lane" = maker lane; every
code/proof verdict additionally needs independent QC (role 11).

## 1. G1A-G (greybox, 11 items) — 0/11 PASS

| ID | Criterion (doc06 §5, short) | Verdict | Evidence / why not PASS | Blocker class | Owner lane | Next concrete step |
|---|---|---|---|---|---|---|
| G1 | Fresh-save playthrough wake→boss→meal, any-order West, no soft-lock, death→sanctuary | **NOT RUN** | Headless route PASS 35/35 no-teleport, but dialogue/boss programmatic, HP topped, boss combat in-route NOT RUN, no fresh save, any-order roaming unproven (`ch1-route-2026-12-28`, `town-cycle2`) | needs device (touch build) + needs user decision **D1** (healing model changes difficulty being measured); secondary: needs frozen tree | Quest/dialogue + integrator; playtest facilitator ≠ maker | Land D1 (proposal: capped flask B) or explicitly playtest under model A; then fresh-save human run on APK build, any-order West order recorded, deaths/soft-locks logged. Headless any-order route variants can be added now, but do not substitute. |
| G2 | Open-region proof: marker-off legibility, POI p90 ≤45 s, journal unaided, no invisible walls | **NOT RUN** | Q-8 artefacts absent: no border register, cadence heatmap, or uncoached probe (audit; CURRENT next-step 4) | code-fixable now (register/heatmap) + needs device (uncoached probe is a fresh human on touch) | Level/town + quest | C2-PLACE-01 second half: border register + meaningful-POI heatmap (micros excluded, p50/p90/max) from current layout; probe waits for G7 APK + a fresh tester. |
| G3 | Collision/sorting walk-test every prop type, camera all directions + arena edges, seams, reachability/one-way-return | **NOT RUN** | Town leg strong: 136 Briarford placements capsule-cast PASS headless, authored dressing + region fallback fixed after FAIL, occlusion shadow-restore fixed (`town-cycle2`). Every-prop-type matrix, camera-direction matrix, seam walk, device NOT RUN; EF6 rescale would reopen it | code-fixable now (matrix completion) + needs frozen tree; secondary: needs device, needs user decision **D5** (camera pitch A/B) | Level/town | Enumerate the matrix explicitly (prop types × approach dirs × camera dirs, region props beyond Briarford, seams) and run it headless on the frozen tree; record which cells remain device-only. Re-run after any EF6 rescale. |
| G4 | Combat scope: Dual+Dawnbrand only (CF-1), ult floor 1 HP, 200 ms buffer, telegraphs readable (placeholder form) | **NOT RUN** (was FAIL on scope, cycle 1) | Scope leg reconciled: Ch1 Dual-only enforced fail-closed incl. proto direct calls (`combat-cycle2`), ult floor/buffer code PASS, balance PASS headless teleport-staged. Phone-size telegraph readability NOT RUN; drawn=strike shape truth unmeasured (Q-9 leg, see G11) | needs device (readability at phone size) + code-fixable now (drawn=strike measurement); secondary: needs user decision **D2** closure confirmation (coordinator) | Combat + UI/touch | Measure drawn vs strike shape per telegraph headless/rendered now; phone-size readability leg rides the G7/G8 device run. Coordinator confirms D2 closure in LEDGER. |
| G5 | Save/sanctuary suite (§8): discover/rest/repair/reset/fast-travel/death-return on stable IDs | **NOT RUN** | Save/sanctuary guards + routing PASS headless; §8 acceptance list (interrupted mid-save/load, corrupt+backup restore, unknown IDs, old-schema migration, overwrite-asks) not evidenced as a suite; Q-14 corpus not seeded in Blazium (G11) | code-fixable now; secondary: needs user decision **D4** (sanctuary IDs), **D7** (fast-travel scope, default sanctuary-only) | Systems/save | Turn §8 save acceptance into an enumerated test list with one test per bullet, run on frozen tree; interrupted-write and corrupt-restore cases are the likely gaps. Corpus seeding is G11. |
| G6 | Truth ladder clean, 30/60/120 FPS same combat outcomes, Q-1 green on frozen tree | **FAIL** | Residency 2,063.85 MiB vs 80 hard (audit 8/15) is the standing FAIL (`truth-2026-12-28`, LEDGER). Full Autowork PASS 520/37,890/0 is on a moving tree (diff-hash bound, `integrator-cycle2`); frozen rerun owed (C2-TRUTH-02). FPS-equivalence NOT RUN. 249 ObjectDB exit leaks remain | needs user decision **D13** (shipping set / export-exclude / 63 `.import`) + needs frozen tree; secondary: code-fixable now (FPS-equivalence harness, leak hunt) | Perf/release + independent QC | D13 decision pack → apply export-excludes → freeze → C2-TRUTH-02 full rerun (import/Autowork/route/residency/perf) signed by QC ≠ makers. FPS-equivalence harness (same input script at 30/60/120) can be built before D13 lands. |
| G7 | APK packaging: installable ARM64 export, BUILT read-back, install/smoke, labelled greybox | **FAIL (config)** / install+smoke **NOT RUN** | Export attempted cycle 2, exit 1: build-tools 36.1.0 required, 34.0.0 installed, no licences dir, adb daemon blocked; no APK produced, nothing sent (`release-cycle2`). An empty `evidence/apk-cycle3/` dir appeared during this map — no report in it yet, so no verdict change | code-fixable now (install build-tools 36 + licences — free tooling, D11 route) + needs device (install/smoke); secondary: needs frozen tree, **D10** go before any send | Perf/release | Install build-tools 36.1.0 + accept licences, rerun export (C2-BUILT-01), read back hash/size/version/signer/debuggable from the APK file, install+smoke on POCO. No send/publish without D10 go. |
| G8 | Touch layout reachable, safe area/punch-hole, zones never hide telegraphs, left-handed mirror | **NOT RUN** | dp floors/safe-area/mirror code PASS headless after unit≠dp fix (`ui-touch-2026-12-28`, `ui-cycle2`); two-thumb device run, both rotations, gesture+3-button nav NOT RUN | needs device; secondary: needs user decision **D5** (pitch affects HUD sightlines) | UI/touch | Device checklist from 04 §6 (move+dash+skill together, ult under pressure, dialogue exit, Back through menus, rotations, nav modes) on the G7 APK; log mis-taps. |
| G9 | Placeholder inventory attached + uncoached playtest diary | **NOT RUN** | Neither artefact exists (audit; C2-PLACE-01 not yet done). Strictly-final art 0, everything candidate, but uninventoried | code-fixable now (inventory) + needs device (diary needs fresh human on build) | Coordinator + all maker lanes (inventory); playtest facilitator (diary) | C2-PLACE-01: inventory every placeholder/marker/temp sound/missing system with its G1A-P replacement and owner; diary rides the G1/G2 fresh-player session — same session, three items (G1/G2/G9), one diary. |
| G10 | Q-8 West-opening exit: border register zero invisible walls, ≥2 crossings/future border, cadence heatmap, scale labelled opening subregion | **NOT RUN** | Same missing artefacts as G2; crossings/scale-label legs also unevidenced. West crossing ~24.6 s / enclosed-in-effect concern from doc06 Q-8 still stands unanswered | code-fixable now (register/heatmap/crossing audit) + needs device (probe leg, shared with G2) | Level/town + design/roadmap | Same C2-PLACE-01 work as G2 plus: per-border crossing sites listed with diegetic closure reason, one-way-drop return proof in route graph, "opening subregion" label applied in status claims. G2 and G10 should be scored from one evidence pack (see §5). |
| G11 | Q-14 save corpus seeded + Q-9 Signature telegraph placeholder-readable | **FAIL** | Q-14: 44-case corpus exists as candidate prep, pins stale (`dawnbrand` vs `dawnbrand_arc`, D4 sanctuary IDs), real-build seeding + Blazium Autowork run NOT RUN. Q-9: signature constants in code, drawn=strike + readability unmeasured | code-fixable now (re-pin, seed, measure) + needs user decision **D4** (sanctuary IDs block seeding either way); secondary: needs device (readability leg) | Systems/save (Q-14) + combat (Q-9) | D4 ruling → re-pin corpus (corpusVersion bump), seed from real build, run in Blazium Autowork; Q-9 drawn=strike measurement + placeholder readability capture at phone size. |

## 2. G1A-P (production, 7 items) — 0/7 PASS

All G1A-P items additionally require G1A-G acceptance re-run on the
production build with no regression (doc06 §5). None can be scored
PASS before G1A-G passes, whatever their individual legs do.

| ID | Criterion (doc06 §5, short) | Verdict | Evidence / why not PASS | Blocker class | Owner lane | Next concrete step |
|---|---|---|---|---|---|---|
| G1A-P item 1 | Placeholder inventory zero in shipped build; shipped sets final or listed candidate with gate impact | **FAIL** | Strictly-final art **0**, all candidate; Elyra metadata PASS (256×384, 8-dir, 96 anims, 12 shards) but shard countability FAIL (closest pair 1.43 px, 34 centres clipped), Alba/Maren/Nia + enemy 8-dir gens exist unwired, navy elsewhere FAIL (shrine_keeper 27.83%, remnant banner 15.96%, messenger 8.53%), skin hands NOT RUN, heraldic banner navy retained unreconciled (`character-cycle2`, CURRENT) | needs art verdict (**D3** Elyra pick/look, **D14** navy replacement) + code-fixable now (wire cast/enemy 8-dir, shard spacing, navy purge audit C2-NAVY-01); secondary: needs user decision **D13** (shipped-set list) | Character/art + town; Neonyne look verdict | EF9 ranking first (below), then mass repaint/rescale once — not before. Wire existing 8-dir gens now (code, no new art). C2-NAVY-01 audit incl. banner retention ruling under D14. |
| G1A-P item 2 | Production audio listened on POCO speaker + headphones | **NOT RUN** | Registry PASS headless, 80 events wired in main, 79/79 one-shot cues covered, death double-duck fixed; audio lane's own tests were scratch-harness, real-tree leg is the integrator full-suite PASS. Listening/mix/phone speaker NOT RUN — Neonyne gate (04 §2/§6) | needs device + needs art verdict (listening verdict is Neonyne's); secondary: code-fixable now (unwired rows: sanctuary menu, shield_block, analysis, pool telegraph, wood footsteps) | Audio; Neonyne listening | Wire or explicitly descope the 5 no-flow rows; prepare in-context listening pack on the G7 APK (route, not isolated files); Neonyne listens speaker+headphones. |
| G1A-P item 3 | Readability: one cast family, presentation variants, contact shadows, telegraph shape truth at phone size bright+low light | **NOT RUN** | EF1–EF9 all NOT RUN (env-fit code metrics PASS headless only, door 0.90H vs EF6 1.15–1.35H); no phone-size/greyscale proof; cast family not yet one wired set (item 1 FAILs) | needs art verdict (EF9 look leg = Neonyne) + needs device (EF9 device leg, phone-size proof); secondary: code-fixable now (C2-EF9-01 A/B pack on real renderer) | HD-2D/env-fit + character; Neonyne verdict | C2-EF9-01: A/B ranking pack (density/outline/grounding/palette/scale) on real renderer — desktop ranking only, cannot pass EF9. Must land before Phase C mass repaint or content is built twice (GATE-MAP EF sequencing). |
| G1A-P item 4 | Device proof §9: fresh APK frozen tree, 15–20 min thermal soak, sustained FPS, streaming seams, residency in budget, touch + audio verdicts | **NOT RUN** | No device run at all; no APK exists (G7 FAIL config); residency FAIL headless already (G6) | needs device + needs frozen tree + needs user decision **D6** (Mobile vs Compatibility renderer), **D13** (residency) | Perf/release; Neonyne device verdict | Strictly downstream of G6+G7. Prepare §9 evidence template now (device/SoC/RAM/Android/renderer/preset/route/duration/cold-warm/frame ms median-p95-p99/PSS/thermal per 04 §6) so the first device session collects gate-grade data, not anecdotes. |
| G1A-P item 5 | Q-9 final, Q-10 compression decided, Q-11 residency on device, Q-12 streaming Android, Q-14 corpus green | **NOT RUN** | Q-9 unmeasured (G11); Q-10 ASTC4 conditional/not locked, Blazium re-measure + POCO delta NOT RUN, adopting it overturns uncompressed-pixel rule; Q-11 budget not ready to lock, device/PSS NOT RUN; Q-12 Android streaming NOT RUN; Q-14 stale pins (G11) | needs device (Q-11/Q-12 legs) + needs user decision **D8** (Q-10 per page class), **D13**, **D4**; secondary: code-fixable now (Q-10 Blazium trial, Q-14 re-pin) | Perf/release + systems | Q-10 controlled Blazium trial on representative sheets (rejected trial is a valid exit); Q-14 re-pin with G11; Q-11/Q-12 device legs ride item 4 session. |
| G1A-P item 6 | Q-13 lower-tier result, or claim explicitly downgraded to POCO-class | **BLOCKED** | No Helio G99-class device/run; claim already POCO-class-only in CURRENT/GATE-MAP/LEDGER, and POCO itself NOT RUN, so even the downgraded claim is unproven | needs user decision **D9** (hardware) / needs device | Perf/release; Neonyne hardware | Either obtain G99-class device or keep the downgrade wording verbatim in the gate report. Note the wording paradox in §5 — as written, the downgrade alone could read as a pass; GATE-MAP scores it BLOCKED and this map keeps that. |
| G1A-P item 7 | Neonyne POCO playtest verdict | **NOT RUN** | Neonyne gate; no build exists to play, nothing sent (D10) | needs device + needs user decision **D10** (send go for that exact build) + needs art verdict (feel/readability/identity are the verdict content) | Coordinator prepares pack; Neonyne verdicts | Last item in the whole gate. Prepare verdict pack (named build+hash, known issues, what is/isn't proven) only once items 1–6 legs exist; ask D10 for that build specifically. |

### EF1–EF9 (inputs to G1A-P items 1/3/4/7, not separate gates)

All **NOT RUN** (GATE-MAP EF table; `hd2d-envfit-2026-12-28` headless
metrics PASS are measured inputs only). EF1 density, EF2 detail
hierarchy, EF3 value band, EF4 saturation, EF5 edge language,
EF6 H-ratio scale, EF7 grounding, EF8 shared light (SL1–SL8
dependency), EF9 A/B proof. Blocker class: **code-fixable now** for
the C2-EF9-01 ranking pack (real renderer, desktop), then
**needs art verdict** (Neonyne look leg) + **needs device** (POCO
FPS/thermal leg) to pass EF9. Owner: HD-2D/env-fit lane.
Sequencing is the point: EF9 ranking before Phase C mass
repaint/rescale, or town surfaces/doors get built twice.

## 3. Decision queue → gate impact (LEDGER §2)

| # | Decision | Owner | Gates blocked | State |
|---|---|---|---|---|
| D1 | Healing/consumable model (proposal B: capped flask) | Neonyne | G1 (fairness of the measured run), slice | Proposal filed; pre-built shape behind QA flag, production field healing refused — does not pre-empt |
| D2 | CF-1 Dual-only scope | Coordinator confirm | G4 verdict | Enforced in code cycle 1; closure confirmation owed |
| D3 | Elyra candidate pick + look verdict | Neonyne | G1A-P item 1 (and 3) | Pending; candidates only, final 0 |
| D4 | Sanctuary IDs (`sanctuary_banner_road` vs shrine) | Studio | G11/Q-14, G5 | Corpus must not seed either way until ruled |
| D5 | Camera pitch −35.264° vs −30° | Device run | G3, G8 | Working lock −35.264°; A/B needs device |
| D6 | Renderer Mobile vs Compatibility | Device proof | G1A-P items 4, 5 | Compatibility proven headless; Mobile unproven (no Vulkan on VM) |
| D7 | Fast travel sanctuary-only vs anywhere-safe | Neonyne/studio | G5 | Default sanctuary-to-sanctuary |
| D8 | Q-10 compression per page class | Studio + device | G1A-P item 5 | Uncompressed/lossless default; ASTC not locked |
| D9 | Q-13 lower-tier device | Neonyne/hardware | G1A-P item 6 | BLOCKED; claim POCO-class-only |
| D10 | Publish/send/APK/push, each time | Neonyne | G7 send leg, G1A-P item 7 | Not authorised; nothing sent |
| D11 | Local tool set | Coordinator | G7 (build-tools 36) | Installed set recorded; build-tools 36.1.0 + licences missing |
| D12 | S2/S3 crystal-milestone source | Neonyne (beats) + studio (shape) | No Gate 1A item directly (Ch1 is Dual+Dawnbrand by design); blocks C2-S23-01 | Proposal filed; `skill_milestones` shape landed, S2/S3 locked fail-closed, ShardForms read owed |
| D13 | Residency shipping set / export-exclude / `.import` | Neonyne (asset-adjacent) | **G6**, G1A-P items 1/4/5 — biggest single blocker | Nothing staged; FAIL 2,063.85 vs 80 MiB |
| D14 | Navy replacement heraldry/palette | Neonyne | G1A-P item 1, banner/stall dressing | Removal locked; replacement not invented; heraldic banner navy retention unreconciled, not approved |

## 4. Dependency order, cycles 3–5 (proposal)

Realism note: cycles are work batches, not dates. G1A-G verdict is
plausibly a cycle-4/5 event if D13 + device access land early;
G1A-P verdict inside cycle 5 requires EF9 + repaint + soak +
listening + Neonyne verdict all landing without a rework round —
treat that as the optimistic edge, not the plan. NOT RUN aging
(04 §4): gate NOT RUNs first seen 2026-12-28 escalate after >1 cycle
— the coordinator must cut, re-scope, or send Neonyne a decision
packet each cycle they survive; no new content in a system whose
gate proof is aged NOT RUN unless it unblocks that proof.

### Cycle 3 — freeze, measure, prepare (no Neonyne verdict needed)

1. **Land the tree**: commit cycle-2 lanes + Playbook wave as
   separate, labelled commits (coordinator call; zero assets unless
   D13/D10 say otherwise) so a frozen tree exists at all. Everything
   gate-grade waits on this.
2. **Independent QC of cycle 2** (role 11 ≠ makers): full-suite
   rerun on the frozen tree, oracle-first spot checks. Until then
   cycle-2 PASSes are maker claims.
3. **Install build-tools 36.1.0 + licences** (D11 free-tool route) →
   C2-BUILT-01 export + read-back. APK exists ≠ sent (D10).
4. **C2-PLACE-01**: placeholder inventory (G9) + Q-8 border
   register/heatmap/crossings (G2/G10) from current layout.
5. **C2-NAVY-01** purge audit incl. banner retention; **wire cast/
   enemy 8-dir gens**; shard-countability fix options measured
   (art change itself waits D3/EF9).
6. **Code-now measurements**: FPS-equivalence harness (G6 leg),
   telegraph drawn=strike (G4/G11), §8 save-suite enumeration (G5),
   G3 matrix completion headless, Q-10 Blazium trial (item 5 leg),
   Q-14 re-pin prep (seeding waits D4).
7. **C2-EF9-01 ranking pack** on real renderer (desktop A/B only).
8. **Decision packets to Neonyne** (one batch, evidence attached):
   D13 shipping set, D14 navy replacement, D1 flask, D3 Elyra look,
   D4 sanctuary IDs (studio ruling recorded), D2 closure (coordinator).

### Cycle 4 — decide, prove greybox on device, G1A-G verdict attempt

1. Apply D13 (export-excludes, `.import` ruling, dedupe/mipmap/page
   fixes) → residency re-audit → **C2-TRUTH-02 frozen rerun** signed
   by independent QC → G6 can go green.
2. APK from frozen truth-green tree → install/smoke on POCO (G7),
   touch checklist (G8), D5 pitch A/B, D6 renderer check.
3. Fresh-player session (one session, three items): fresh-save
   any-order playthrough (G1, under decided D1), marker-off probe
   (G2/G10), uncoached diary (G9). Facilitator ≠ maker.
4. Close G3/G4/G5/G11 device + corpus legs; EF9 look verdict pack
   to Neonyne (ranking + captures only if asked).
5. **G1A-G verdict** (Phase B/D exit, coordinator + independent QC):
   11/11 PASS on frozen tree or named FAIL/NOT RUN with rework
   tickets. Passing authorises production fitting in Ch1 only.

### Cycle 5 — production fitting + device proof, G1A-P verdict attempt

1. Phase C mass repaint/rescale per EF9 ranking + D3/D14 rulings;
   placeholder inventory → zero in shipped build (item 1); cast one
   family, readability captures phone-size bright/low (item 3).
2. Audio final pass + in-context listening pack → Neonyne listening
   verdict speaker+headphones (item 2).
3. §9 device proof: 15–20 min thermal soak, sustained FPS, streaming
   seams, residency/PSS, touch (item 4); Q-9 final / Q-10 decided /
   Q-11 on device / Q-12 Android / Q-14 green (item 5); Q-13 run or
   downgrade wording in report (item 6, D9).
4. G1A-G acceptance re-run on production build (regression reopens
   the affected greybox check).
5. D10 go for the exact build → **Neonyne POCO playtest verdict**
   (item 7). Only then Gate 1A / C1 passes and C2 production may
   start. Any FAIL here loops back with named rework — fix rounds
   cap at 3 per item (doc06 §5), then re-scope/split/scrap.

Parallelism that is safe: cycle-3 items 3–7 are disjoint lanes;
EF9 pack ∥ placeholder/Q-8 ∥ navy/wiring ∥ save/corpus prep.
Not parallelisable: frozen rerun ∥ edits to the same tree;
device legs before an APK exists; mass repaint before EF9;
Neonyne verdicts before their evidence packs.

## 5. Unmeasurable / vague / conflicting criteria — flagged, rewrites proposed only

Nothing below changes a criterion. Rewrites are proposals for
change control (04 §3: criteria written before the phase, bar does
not move to fit what got built; identity-level changes are Neonyne's).

1. **G1A-P item 1 vs the no-art-QC lock (conflict, fix first).**
   Doc06 §5 says shipped sets "final by independent QC"; the
   2026-12-28 lock (CURRENT, 04 §5, AGENTS) says there is **no
   independent art-QC gate** — maker conformance checks + Neonyne
   look verdict. As written the item is unpassable without breaking
   the lock, or passable only by re-imposing the banned gate.
   *Proposed rewrite:* "…every shipped set passes maker conformance
   checks (cell/dirs/budget/navy/skin-hands, numbers cited) and
   carries Neonyne's look verdict, or is explicitly listed candidate
   with gate impact stated; strictly-final count quoted with
   denominator." Needs Neonyne/coordinator change-control ruling.
2. **G1A-P item 4 FPS target vs 04 §6 (conflict).** Doc06 §8/§9
   demand sustained **120 FPS render**; 04 §6 design target is
   Balanced **60 sustained warm, 90 optional, 120 opt-in** on strong
   devices, "never the design centre", POCO X6 Pro upper-mid not
   minimum spec. Both cannot be the pass bar.
   *Proposed rewrite:* pick one bar in one place, e.g. "sustained
   60 FPS warm on POCO-class at Balanced (frame ms median/p95/p99
   stated), quality-ladder steps logged; 90/120 reported as
   headroom, not gate" — or keep 120 and accept it as a hard bar
   with eyes open. Neonyne decision (quality bar = identity-level).
3. **G6 / Q-1 denominators (unmeasurable as cited).** Q-1 RED is
   quoted as "validators 95/5/4, benchmark 30/4/11" with component
   labels "not expanded — cite the Q-1 report, never guess"
   (doc06 §5), and its exit text mixes Unity-era figures with the
   Blazium ladder. A gate item whose numbers cannot be expanded
   cannot be re-run by a new QC.
   *Proposed rewrite:* G6 = enumerated checklist: residency ≤80
   hard MiB (audit command + version), Autowork 0 failing/0 SCRIPT
   ERROR on frozen hash, import clean, route walk PASS, FPS-
   equivalence script same outcomes 30/60/120, exit leaks = 0 or
   waived with count. Retire Q-1 board figures to history.
4. **G1 fresh-save playthrough (no sample/threshold).** One run or
   five? Deaths allowed how many? Time bound? "No blocking bugs"
   undefined (severity scale exists in 04 §5 but is not cited).
   *Proposed rewrite:* "≥2 fresh testers (≥1 never briefed beyond
   controls), each completes wake→meal on touch build; 0 blocker/
   major defects open (04 §5 severities); deaths, stuck points,
   completion time recorded per tester; any-order leg: West POIs
   visited in ≥2 distinct orders across testers."
5. **G2/G10 duplication + "legible" (vague, double-counted).** G2
   and G10 are the same Q-8 evidence scored twice, so one missing
   register fails two items and one pack passes two — inflates both
   directions. "Route legible at every fork", "one landmark orients
   the region", "journal sufficient unaided" have no test.
   *Proposed rewrite:* merge into one Q-8 item (denominator 11→10,
   change control) or keep both but state G10 = artefacts exist,
   G2 = probe outcome; probe pass = "fresh tester, marker off,
   names main-quest direction correctly at ≥4/5 sampled forks and
   reaches a meaningful POI ≤45 s (p90 across testers)".
6. **G3 "every prop type" vs "every prop" (scope ambiguity).**
   Doc06 says every prop *type*; GATE-MAP/audit say every prop.
   136-placement capsule-cast satisfies one reading, not the other;
   camera "tested all directions" has no direction count.
   *Proposed rewrite:* "every placed solid in Briarford + region
   props blocked before centre in capsule-cast (N/N stated, gates/
   crater exceptions listed); camera clamp/deadzone checked at 8
   headings × arena edges; seams crossed at dash speed, pop-in/
   hitch counted (editor leg), device leg in G1A-P."
7. **G4/G11/item 3 "readable" (vague).** Telegraph/Signature
   readability at phone size, greyscale, bright+low light: no
   viewer count, distance, brightness, or error threshold; drawn=
   strike has no tolerance.
   *Proposed rewrite:* "drawn vs strike shape IoU ≥0.95 measured
   per telegraph (Signature included); ≥4/5 fresh viewers at phone
   size, greyscale, correctly name dodge direction within the
   telegraph window; bright/low-light = stated lux or screen-
   brightness settings recorded."
8. **G5 "§8 suite passes" (suite not enumerated).** §8 save
   acceptance is a prose list; no test IDs, so "passes" is whatever
   the maker ran.
   *Proposed rewrite:* enumerate S-1…S-n mapping 1:1 to §8 bullets
   (fresh, overwrite-asks, interrupted save/load, missing, old
   schema, unknown IDs, corrupt+backup, death-holds-progress) in
   the ticket; PASS = all green on frozen tree + Q-14 corpus green.
9. **G8 "reachable" / "never hide telegraphs" (vague).** No reach
   envelope, mis-tap budget, or occlusion measure; dp floors exist
   in playbooks 16/29 but are not cited in the criterion.
   *Proposed rewrite:* "all targets ≥48 dp, gaps ≥8 dp, choices
   ≥56 dp (measured on device build); scripted two-thumb sequence
   (move+dash+skill, ult) completed with ≤1 mis-tap per tester;
   telegraph area occlusion by touch zones = 0 px in capture matrix;
   mirror + both rotations + gesture/3-button nav checked N/N."
10. **G9 diary (no falsifier).** "Diary filed" passes if a file
    exists, however thin.
    *Proposed rewrite:* diary must record per tester: first
    confusing fork, hesitations >10 s, deaths, skips, marker-off
    direction statement; gate leg = diary filed **and** every
    blocker/major finding ticketed. (Diary quality itself stays
    human-judged; completeness is countable.)
11. **G1A-P item 2 listening (no loudness bar approved).** §8
    proposes ≈−18 LUFS / ≤−1 dBTP "against the target Neonyne
    approves" — unapproved, so mix PASS is pure verdict. That is
    legitimate for a Neonyne gate, but should be labelled as such.
    *Proposed rewrite:* "listened speaker+headphones in context;
    measured integrated LUFS/true-peak reported; Neonyne verdict
    recorded verbatim" — measurement reported, verdict decides.
12. **G1A-P item 3 "one style family" (vague).** No measurable
    family test; EF1–EF8 numbers exist in playbook 04 but the item
    does not cite them.
    *Proposed rewrite:* "EF1–EF8 measured values inside playbook-04
    bands (table attached) + EF9 ranking winner shipped + Neonyne
    look verdict; presentation variants captured white/light/dark/
    battlefield N/N cast."
13. **G1A-P item 6 downgrade paradox (self-passing wording).**
    "Q-13 result, **or** claim downgraded" — the downgrade wording
    already appears in CURRENT/GATE-MAP, so a literal reading passes
    today with zero device evidence; GATE-MAP scores BLOCKED.
    *Proposed rewrite:* either "Q-13 run on G99-class tier" (hard)
    or "claim downgraded in gate report **and** POCO device proof
    (item 4) PASS" (downgrade only meaningful once the retained
    claim is proven). Coordinator/Neonyne ruling; until then
    BLOCKED stands.
14. **G7 "install/smoke evidenced" (thin).** No duration, route, or
    crash criterion; a 5-second launch could claim it.
    *Proposed rewrite:* "fresh install + upgrade-over-previous with
    save survival; cold launch to gameplay ≤ stated s; 5-min smoke
    route (move/fight/dialogue/save/reload) 0 crashes/ANRs; APK
    read-back hash/size/version/signer/debuggable attached."
15. **Cross-cutting: no NOT RUN aging in the criteria themselves.**
    04 §4 aging rule exists but doc06 §5 items carry no first-seen
    dates. *Proposed:* gate report template prints first-seen +
    age in cycles per NOT RUN item (this map's items: first seen
    ≤2026-12-28 audit; device/listening/playtest legs older).

## 6. Evidence index (dirs read for this map)

`studio/evidence/`: `audio-2026-12-28`, `audio-cycle2`,
`ch1-route-2026-12-28`, `character-cycle2`, `combat-cycle2`,
`hd2d-envfit-2026-12-28`, `integrator-2026-12-28`,
`integrator-cycle2`, `perf-2026-12-28`, `quest-2026-12-28`,
`release-cycle2`, `systems-2026-12-28`, `systems-cycle2`,
`town-cycle2`, `truth-2026-12-28`, `ui-cycle2`,
`ui-touch-2026-12-28`; `apk-cycle3` existed empty at map time
(parallel lane, no report — no verdict taken from it).
Cycle-2 tickets: `studio/tickets/P0-P1-TICKETS.md` §Cycle 2
(C2-RES-01, C2-TRUTH-02, C2-EF9-01, C2-AUDIO-01/UI-01/QUEST-01
done headless, C2-CONSUME-01, C2-S23-01, C2-PLACE-01, C2-NAVY-01,
C2-BUILT-01).

**Bottom line: Gate 1A 0/2 (0/11 G, 0/7 P), Chapter 1 NOT READY.**
The burn-down is decision- and device-bound, not code-bound: D13,
a frozen tree, build-tools 36, one POCO session, and one
fresh-player session unlock more gate items than any further
headless lane work.
