# Eclipsia — Development Roadmap & Acceptance Criteria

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
> need Neonyne's explicit go; no art-QC gate (Neonyne 2026-12-27: maker checks +
> Neonyne look verdict; code makers never self-QC); Chapter 1 fully made before later chapters.
> Master §4 lore-doc names are mapped to existing canon/handoff docs
> in the pointer table in the handoff `README.md` — do not create
> duplicate LORE/WORLD_HISTORY/etc. files.

> **Roadmap adoption note (2026-12-27):** this roadmap adopts the
> master directive above. Default priority order for selecting work
> is Foundation > Core gameplay > World construction > Chapter 1 >
> Polish (master §16; critical defects may take precedence). This
> note does **not** renumber, reorder, or replace the existing
> queue/gates below — Gate 1A remains 0/2 and Chapter 1 not ready
> until earned and independently QC'd with playtest + device proof.


> **Canonical roadmap.** This file is the only roadmap. Canonical source:
> `~/workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/06_ROADMAP_AND_ACCEPTANCE.md`.
> `~/workspace/ruinlight-design/roadmap.md` is a byte-identical mirror —
> edit this file first, then mirror; on conflict this file wins.
> Story/design canon lives in `~/workspace/ruinlight-design/gdd-canon.md`
> and wins over this roadmap. Live counts/detail: `PROGRESS.md`,
> `CHANGELOG.md`; production project `~/workspace/Eclipsia-Godot`
> (Blazium Engine 0.9.149 + GDScript, canon §34; MIT Godot fork,
> Godot 4.8 line). Unity/Godot-era ledgers
> (`Eclipsia/Docs/ASSET-STATUS-LEDGER-CH1.md`,
> `Eclipsia/Docs/GATE1A-FROZEN-TRUTH-GATE.md`) are archive/history;
> open decisions:
> `07_DECISIONS_NEEDED.md`. Rebuilt 2026-12-27 for open-world canon §30
> and the autonomous-studio workflow. No publish/push/spend/delete is
> authorised by this document. **Revised 2026-12-27 after independent
> critic SEND BACK:** West-opening ticket Q-8, counted C1 cap ledger
> (§6.2), adopted POI/anchor budgets reconciled to West's 17 POIs
> (§6.1), C2–C12 outline-only denominators (§7), velocity honesty
> (§1), ability-vs-§27 spec tickets AB-1/AB-2, dialogue-authorisation
> timing (§2.7), gate risk-scaling (§8), and missing tickets
> Q-9–Q-14 (Signature telegraph, Q-10 Blazium import compression
> [Unity-era: ASTC trial], residency budget, Q-12 resource/scene
> streaming [Unity-era: Addressables on Android], lower-tier
> device, save corpus).
> **Cycle-2 docs-truth revision (2026-12-27, continuous studio):**
> Q-0 done (`d17bde29`), Q-1 RED (validators 95/5/4, benchmark
> 30/4/11), Gate 1A 0/2, strictly-final 10, ground fix-2 220+129,
> Q-10 in_review NOT locked, Q-11 in_review (149.1 MiB FAIL), Q-12
> FAIL 4/16, Q-14 in_review — 44-case merged corpus of record
> (manifest `8f207365bfdf921beb5da5bf28a98600ab2e4f7c9d0c9302667bde9ade4544f6`,
> corpusVersion 2, candidate/NOT gate evidence), all 15 §11
> decisions decided. ETA estimate ~4–8 more cycles to Chapter 1
> ready (basis §1/STATE velocity; estimate, not a date/commitment).
> No gate or asset is upgraded by this revision; NOT RUN ≠ PASS.
> **Cycle-4 perf/docs revision (2026-12-27, docs integration pack —
> coordinator integrates doc 06 first, then mirror):** D-X1 DECIDED
> (studio): `sq_west_second_bowl` opens in Chapter 1 after
> `flag_first_meal_done` (+ `flag_region_west_open`); it is the one
> Chapter 1 side quest; Tomas stays Ch.2+. Q-10/Q-11/Q-14 in_review
> CONDITIONAL prep, Q-12 fail CONDITIONAL prep — independent QC
> complete on prep slices, none locked/passed/exit evidence. Q-10:
> 5/5 telegraph sheets registered incl. `telegraph-boss`, gate tool
> 66/66, ASTC NOT locked, Unity-encoder/POCO NOT RUN. Q-11: planned
> enemies 21.9532≤26, boss+FX 12.0547≤13 (conditional on ASTC4 +
> NPOT atlas prototype), all-resident 149.1 MiB FAIL stands, device
> NOT RUN. Q-12: FAIL 4/16 stands; root cause = proof-subset only +
> PackTogether default + Linux-only build; fix pack ready (audit
> 63/63, mutations 22/22, csc PASS), editor BLOCKED exit 198,
> Android/device NOT RUN. Q-14: 44-case corpus of record, headless
> 38 pass / 4 FAIL pins / 2 NOT RUN (exit 1), D4 sanctuary-ID
> decision owed at seeding, seeding/EditMode/device NOT RUN.
> Gate 1A 0/2, strictly-final 10, Q-1 RED. NOT RUN ≠ PASS.
> **Studio-cycle docs revision (2026-12-27, post art-reset — supersedes
> strictly-final/asset figures above and in STATE where they conflict;
> no canon change, no gate upgraded):** Neonyne art reset deleted all
> prior art (7,432 files; `Eclipsia-Godot/docs/ART_RESET_2026-12-27.md`),
> so **strictly-final = 0** (the HD-10 are deleted history, not current
> finals) and Gate 1A stays **0/2**, Chapter 1 not ready, device
> **NOT RUN**. New modular West candidate art is landing in parallel
> teams: snapshot 2026-12-27 ~10:20 UTC = **427 candidate PNGs** on disk
> in `Eclipsia-Godot/assets/` (props 148, vegetation 116, cast 85,
> VFX 32, enemies 27, UI 16, buildings 3; counts include
> `_day`/`_n`/`_e` variants, not distinct objects; ground 0 PNGs yet;
> count rose 267→427 within a minute as teams landed — recount), plus 111 audio files kept through
> the reset — **all candidate, none final**, independent QC owed,
> counts move as teams land work (live manifest:
> `Eclipsia-Godot/docs/ASSETS.md`). **Chapter 2 prep only:**
> `your_files/ch2-assets/PREP_REPORT_CH2.md` + `ASSET_LIST_CH2.md`
> (63 art manifest entries + 13 audio reserve = 76/80 cap, 18 code-prep
> tickets proposed, 0 dialogue drafted — Ch.2 dialogue not authorised);
> prep authorises no Ch.2 building/generation ahead of Chapter 1.
> **Tools:** Blazium headless CLI + Autowork is the proven route
> (MCP/network editor services off); asset cut route = pixfix chroma
> (per-asset key colour) + despill/choke; Pixelorama, cosprite
> (localhost-only), spritefusion normals/snapper, Laigter, PixelLight 2D,
> Resurrect 64 palette, Sculta (spatial reference only, not production
> art), OpenCode idle — versions/licences/gotchas in
> `~/workspace/tools/APPS.md`; project tools in `Eclipsia-Godot/tools/`
> (asset_validator, capture_*, proof_ladder, residency_audit).
> NOT RUN ≠ PASS; no publish/push/APK authorised by this revision.
> **Engine change (Neonyne, 2026-12-27; canon §34): production is
> Blazium Engine 0.9.149 + GDScript** (`~/workspace/Eclipsia-Godot`,
> legacy folder name), superseding the same-day Godot 4.8 decision
> (canon §33, history) and Unity + C# (headless licence BLOCKED,
> batchmode exit 198, 0 entitlements). Blazium is an MIT Godot fork
> on the Godot 4.8 line (latest stable 2026-12-26): no account, no
> royalty, `--headless` automation; `project.godot` opens unchanged
> (`project.blazium` conversion is a toolchain step); Android export
> needs matching Blazium templates, **never Godot templates**.
> Unity/Godot-specific items below (Addressables Q-12, Unity-encoder
> ASTC leg, EditMode legs, Godot import/autotest/APK proof) are
> re-derived/re-run as Blazium equivalents — NOT RUN/FAIL carries
> over, **no pass is inherited**. Historical Unity/Godot wording
> below is labelled history unless restated for Blazium. **Queue
> titles of record:** Q-10 = Blazium import compression, Q-12 =
> resource/scene streaming; acceptance below is Blazium/headless
> unless marked Unity/Godot-era history. Gate 1A **0/2**, Chapter 1
> **not ready**, device proof **NOT RUN**.
> This STATE digest is the board of record — briefs point here.

## STATE digest (reconciled 2026-12-28 — read this first)

> **3D/mobile reconciliation (lane 5, GATE-MAP-01).** Direction:
> **3D isometric, pixel-style textures, mobile-only Android (no
> desktop)**, Blazium 0.9.149/GDScript, open world (canon §30),
> Chapter 1 first. Canon/story unchanged; no identity change. The
> 2026-12-27 STATE below is **historical** (2D integrator cycle:
> 205 tests, pure-2D text, 116/116 PNGs) and is superseded wherever
> it conflicts with this block, `studio/CURRENT.md`, and
> `studio/GATE-MAP.md` (Gate 1A ↔ P0–P6 map recorded there; P1≠G1A-G,
> P2≠G1A-P; verdicts at P4/P6). Q-items written for 2D art (Q-2
> ground sheets, Q-4 cast256, Q-5 VFX sheets) are read as their 3D
> equivalents (terrain/material, 3D cast/Elyra, 3D VFX) with the
> same exit intent; Unity-era legs stay history, never inherited.

- **Gate 1A: 0/2 — NOT PASSED (0/11 G1A-G, 0/7 G1A-P PASS, audit
  2026-12-28 `studio/GATE1A-AUDIT-2026-12-28.md`). Chapter 1 NOT
  READY. Strictly-final art 0; no art-QC gate** (maker conformance +
  Neonyne look/identity verdict; code makers never self-QC).
- **Position:** P0 done; P1 skeleton built, exit gate not passed
  (fresh-tester touch + Android smoke NOT RUN); P2 slice partial
  (no fresh-player finish, device perf, measured unit costs);
  P3 partial candidate content; P4–P6 not started.
- **Latest proof:** cycle6 independent QC — Autowork 296/11,124 PASS,
  culled draws ≤164/180 PASS, residency 74.9 MiB (≤80 hard, >64
  target), headless Ch1 25/25 (teleports). Cycle7 maker log (QC
  owed): no-teleport route walk PASS, residency 37.15 MiB,
  Autowork 291/11,054. Q-1 frozen-tree truth gate still owed
  (TRUTH-01); suite-count drift 296 vs 291 unresolved.
- **NOT RUN:** device/FPS/touch/thermal, APK BUILT on current tree,
  listening, fresh-player playtest, Neonyne verdicts. **BLOCKED:**
  Q-13 lower-tier — claim stays POCO-class-only (itself NOT RUN).
- **Library:** 119 Playbook topics + 18 roles + 31 tool files,
  118 finder routes; B-pilot running (VB1–VB5 NOT RUN).
- **Next:** TRUTH-01 → SLICE-01 → BUILT-01 → PLAY-01 (owners/deps in
  GATE1A audit). Decision queue: `studio/LEDGER.md` §2. Publish/
  send/spend, canon/identity, listening/device, resume-after-stop
  and every GitHub push/APK need Neonyne's explicit go.

### Historical STATE (2026-12-27, superseded — do not quote as current)


- **Integrator final cycle (2026-12-27 ~11:05 UTC, supersedes test/asset
  counts below where they conflict; no gate upgraded):** Blazium
  0.9.149 import `PASS`; Autowork **205 tests / 5038 passing asserts /
  0 failing** (34 orphans); autotest **32/32 PASS**; world-check
  **39/39 PASS** (manifest ids 685, placed 128, missing 0, hand lights
  6); greybox **17/17 PASS**; runtime 180 frames `PASS`; BUILT/APK
  `NOT RUN` this cycle, DEVICE `NOT RUN`, listening/playtest/QC verdicts
  `NOT RUN`. Ch.1 asset list coverage **116/116 ids present on disk**
  in project (1155 PNGs incl. day/normal/emissive/variations; candidate
  only, strictly-final still **0**); variations batch 120 PNGs
  (flip/palette/scale/cluster/fence + transitions) in
  `your_files/ch1-assets/variations/out/`, not all integrated.
  Integrator wiring fixes: Elyra 16-dir body+separate shard
  AnimatedSprite2D now in-game (was invisible: legacy atlas absent),
  enemy/boss candidate sprites, Nia/Maren/Alba static candidate bodies,
  HUD/dialogue candidate portraits, Dawnbrand label clipping.
  Internal real-renderer captures inspected (village day/night, UI kit,
  journal, Elyra/NPC/boss anchors; `.qc/integrator_final/`, not sent to
  Neonyne): village props/houses rich but ground still reads as large
  flat checker diamonds, black void at east edge, purple corruption in
  Briarford plaza (canon violation), rectangular corruption pools,
  greybox world labels visible/overlapping, main HUD plain vs UI-kit
  candidate, Elyra/NPC animation + cast consistency QC owed.
  **Gate 1A 0/2, Chapter 1 NOT ready.** Next: ground material/transition
  rework + plaza corruption removal + void/camera bounds, independent
  QC + playthrough, device proof (Neonyne gate).

- **Direction:** open-world action RPG (gdd §30, Neonyne 2026-12-27,
  superseding §29 linear-with-branches). One connected, dense compact
  continent; fixed authored story as an ordered main-quest chain;
  diegetic soft gating; everything scales in regional bands;
  sanctuary-to-sanctuary fast travel, free; optional main-quest
  marker/compass toggle (journal + landmarks default); streaming is a
  core design system. Pure 2D isometric pixel art, 256 PPU visual-density
  intent for new world-space art (master §2: translated into
  Blazium texture resolution/sprite scale/camera zoom/pixel
  density, not a literal Unity setting); Blazium Engine 0.9.149 + GDScript (canon §34,
  superseding same-day Godot 4.8 §33 and Unity + C#); 120 FPS render / 60 Hz sim target on
  most mobiles (POCO X6 Pro 5G is the current test target only).
- **Production sequence — chapter by chapter (Neonyne, 2026-12-27):**
  "We work chapter per chapter." Finish Chapter 1 (West, the first open
  region) and pass its gate, including device proof, **before building
  later chapters**. Later chapters/regions in this roadmap are
  **planned only — not built ahead**, however ready their outlines are.
  This is a production rule, not a player rule: in the finished game
  exploration follows §30 soft gating within whatever scope is built
  and unlocked; the studio simply does not build that scope early.
  Planning, canon and paper design for later chapters may continue;
  production tickets for C2+ content wait for the C1 gate (see §2).
- **Current position:** Chapter 1 / Gate 1A, in the repair queue.
  **Gate 1A is not passed — neither 1A-Greybox nor 1A-Production.**
  Chapter 1 is not done or shippable. No current APK is published or
  sent; only a stale proof APK exists. Building was stopped by Neonyne
  on 2026-12-27 during ground fix round 2 integration, then resumed
  the same day ("start studio"). **Q-0 resume audit is done
  (`d17bde29`, as given); Q-1 frozen-tree truth gate is RED**
  (validators 95/5/4, benchmark 30/4/11 — figures as given, component
  labels not expanded here), so no gate verdict may be quoted.
  Ground fix-2 accounting is **220+129** (as given; adjudication
  accounting, not a landed or final count). West as built is still
  enclosed, not yet the §30 open region G1A-G requires.
- **Strictly-final assets: 0** (2026-12-27 art reset deleted all prior
  art incl. the former HD-10 finals; see header studio-cycle revision).
  Candidate snapshot ~10:20 UTC: 427 modular West PNGs (props 148,
  vegetation 116, cast 85, VFX 32, enemies 27, UI 16, buildings 3,
  incl. variants; moving fast — recount) + 111 audio, all
  candidate-not-final, QC owed. Everything else is candidate,
  FAIL-final, placeholder or missing —
  see the queue in §5 for denominators. Elyra C Battlefield Wanderer
  hood-off is the approved identity (candidate sheet, not final).
  Game Icon B (crystal eclipse) is integrated (candidate; splash owed).
  Unity headless licence BLOCKED (batchmode exit 198, 0 entitlements,
  reverified 2026-12-27) — **resolved by leaving Unity**: canon §34
  ports production to Blazium Engine 0.9.149 + GDScript (via same-day
  Godot §33, now history), which needs no licence/account to build/test/export. Unity compile/EditMode/
  Addressables/ASTC-encoder proof stays historical NOT RUN/FAIL,
  re-derived/re-run in Blazium, never inherited as pass.
- **Q-1 truth gate: RED** (cycle-1 board figures as given:
  validators 95/5/4, benchmark 30/4/11; component labels/denominators
  are not expanded in this roadmap and must be cited from the Q-1
  report, never guessed). This supersedes the 2026-12-26 unfrozen
  snapshot (validators 21/22, benchmark 27 PASS / 10 WARN / 4 FAIL).
  A green frozen-tree full-gate rerun is owed before any gate
  verdict is quoted; RED is not gate evidence of a pass.
- **Current queue (in order, §5):** Q-0 resume audit done
  (`d17bde29`, as given) → Q-1 truth gate RED, repair to green →
  ground fix-2 completion + independent
  re-review → telegraph shape truth incl. Signature (Q-3/Q-9) →
  **West-opening Q-8** (open soft gating/POI cadence at open scale, D28 no borders)
  → cast/Elyra density + consistency → VFX re-QC → Blazium import
  compression/residency/resource-scene streaming/save-corpus
  (Q-10–Q-12/Q-14) → 1A-Greybox verdict →
  1A-Production (placeholder zero, POCO device proof, lower-tier
  claim Q-13) → C1 pass. Nothing in C2+ production starts
  before C1 passes.
- **West scale honesty:** as built West is 128×128 u, ~24.6 s straight
  crossing, 13 zones / **17 POIs** (6 road micro-pulls, 11 meaningful).
  That is a dense **opening subregion**, not yet a completed open
  region at §30 scale. §6.1 adopts completed-region POI/anchor budgets
  and reconciles the 17 against them; Q-8 proves open soft gating
  and cadence honestly at that scale (D28: no borders). Calling the current map a
  finished region would be a false claim.
- **Velocity honesty:** chapters closed **0/12**, Gate 1A sub-gates
  passed **0/2**, strictly-final assets **0** (post art-reset), ground fix-2
  **220+129** (as given; adjudication accounting, not landed/final).
  ETA **estimate ~4–8 more cycles** to Chapter 1 ready (basis: 0/12
  chapters, Gate 1A 0/2, Q-1 RED, Q-10–Q-14 in_review/FAIL, device
  legs NOT RUN, ground re-review owed; estimate only, not a date).
  There is **no measured chapter velocity** and therefore
  no honest date, chapters-per-year, or whole-game duration estimate
  (§1). C2–C12 are **outline-only** (§7): known fixed counts are
  tabled, everything else is set at that chapter's start brief —
  no percentage or date may be quoted for them before then.
- **C1 cap ledger is over cap in places** (§6.2, counted): sanctuaries,
  settlements-as-counted, speaking cast and on-disk asset pools all
  exceed per-chapter caps as naively counted. Each overrun carries a
  named grandfather-or-cut disposition with repayment; none is
  silently grandfathered.
- **Binding rules:** agents-only development (Neonyne directs, decides,
  playtests, publish go/no-go; never asked for manual dev steps);
  coordinator decides agent count/roles/tickets, one status digest;
  art has no independent QC gate (maker checks + Neonyne look verdict;
  code/proof makers never self-QC) — historical line corrected 2026-12-28;
  publish/send/spend, canon/identity, listening/device verdicts
  and resume-after-stop remain Neonyne gates (resume-after-stop was
  granted 2026-12-27, "start studio"; verified non-needed material
  is deleted, hash/reference-verified and reported — canon/unique
  source only if Neonyne names it); local checkout authoritative,
  GitHub `iNeonyne/Eclipsia` milestone mirror only, with explicit
  Neonyne approval for **every** push/PR/merge/release/APK
  upload/distribution (no pre-agreed archive exception; validation
  + redacted gitleaks first, never force-push); free assets/packages only unless Neonyne approves an
  exception; no new placeholders (labelled greybox/form tests excepted);
  progress screenshots off unless Neonyne asks (real Blazium captures
  only); Chapter 1 dialogue authorised, later dialogue not yet;
  text-only dialogue, no voice acting.
- **Decisions: ALL 15 in §11 are DECIDED (2026-12-27)** — studio-
  delegated: #1 difficulty presets, #3 keystore not yet, #4 splash
  dark landscape, #5 Ashes of the West = Ch1 title only, #8 Elyra
  human-look rejected (**superseded 2026-12-28 by LEDGER D16
  android cues, options 1+2; ceramic doll option 3 NOT chosen**),
  #9 input buffer 200 ms locked, #10
  playable-immediately opening, #12 C2 dialogue NOT authorised, #13
  Banner Road demoted to shrine, #14 lower-tier Helio G99-class
  (claims POCO-class only until it runs), #15 West opening
  subregion. Neonyne: #2 package id `com.eclipsia.game` ("Sure"),
  #6 menu music Later, #7 Unity Hub sign-in No need, #11 publish/APK
  go "When I say". Nothing in §11 is waiting; publish/spend gates
  still need Neonyne's explicit go each time.

## 1. How to read this roadmap

- **Playable increments, not systems.** Every milestone is phrased as
  something the player can do and Neonyne can judge by playing.
  Foundation work (streaming, save, packaging) is ticketed inside or
  before the chapter gate that needs it, never as a parallel phase
  plan. There is no Phase 0 restart; current position is Gate 1A.
- **Chapter gates C1–C12** (12-chapter / 3-arc working outline;
  chapter count is not a hard limit — Neonyne 2026-12-26 — and changes
  are made openly in canon/docs, never by silent accretion). C1 =
  Gate 1A = 1A-Greybox → 1A-Production; C1 passes only when
  1A-Production passes. Each later chapter inherits the
  1A-Production evidence bar (§8, risk-scaled by tier) plus its
  chapter-specific acceptance (§7). A chapter greybox alone never
  passes its gate, and no tier passes with placeholders shipped.
- **Stable IDs.** Gates/milestones keep their IDs forever: `G1A-G`,
  `G1A-P`, `C1`–`C12`, `CF-1`–`CF-5`, `Q-*` queue items, `REL-*`
  release gates. Retired items stay as tombstones (§12), never
  renumbered or reused. Cite IDs in tickets/commits/reports.
- **Status words, never blurred:** *placeholder* (test-only, labelled,
  inventoried; no new ones), *candidate / production candidate*
  (integrated, independent QC pending or FAIL-final), *production*
  (approved direction, integrated), *final* (independent QC pass:
  consistency side-by-side + measured rubric + in-engine playtest,
  device proof where applicable — touch/HUD, audio mix, VFX/combat
  perf and telegraphs, animation feel, streaming/thermal; static
  props/tiles proven in editor at phone resolution + sorting
  walk-test owe no per-asset device proof). Maker never checks own
  work. Neonyne may reject/reopen anything; no verdict is awaited for
  final promotion.
- **Percentages carry denominators.** Any "% done" states which
  checklist it counts and how many items pass / fail / are blocked /
  not run. Asset counts split by status and by integrated vs on-disk.
  A check not run is NOT RUN, never PASS, and downgrades the verdict;
  verdicts use PASS / FAIL / BLOCKED / NOT RUN / UNVERIFIABLE.
  Editor/headless evidence never substitutes for device evidence.
- **Estimates and velocity honesty.** Measured velocity today is
  **zero chapters closed**: Gate 1A (both sub-gates) not passed (0/2),
  C1 not done, strictly-final 0 assets (post art-reset), ground fix-2 220+129 (as
  given; adjudication accounting, not landed/final), ground
  overhaul FAIL-final on independent review, no device verdict. The
  studio has closed many tickets and candidate packs, but ticket
  count is not chapter velocity — candidate packs that fail QC are
  rework, not progress, and counting them as velocity is how the
  Morta failure mode happens (planned 6 months, shipped after 5
  years; benchmark RG-005). Therefore: **no calendar dates, no
  chapters-per-year, no whole-game duration, and no replication
  discount** ("region 2 will be cheaper per POI") may be quoted until
  C1 actually passes. That replication claim is a hypothesis to be
  tested at the C2/C4 region slices, not a planning input. This
  roadmap commits to sequence and gates only. At C1 close the
  coordinator records the first real velocity basis — tickets closed
  vs sent back, fix rounds per queue item, manifest entries per POI/
  anchor, agent/machine/waiting time split, build/device cycle times,
  QC pass rate first-time — and only then forecasts C2 as a range
  with that basis stated. Each later chapter re-forecasts from the
  previous chapter's actuals; a forecast older than one chapter is
  stale and must be labelled a guess. Dates move when velocity
  disappoints; gates and the fully-made quality bar (§8) do not.
- **MoSCoW + cut triggers** (§10): Must = gate fails without it;
  Should/Could items carry a pre-agreed observable cut trigger.
  Cutting a Must is a scope change needing Neonyne's approval.

## 2. Chapter-by-chapter production rule

Neonyne, 2026-12-27: **"We work chapter per chapter."**

1. **One chapter in production at a time.** All production capacity
   (code, art, level, audio, QA) serves the current chapter gate —
   today C1/Gate 1A — until it passes. Later chapters exist in this
   roadmap as plans with acceptance criteria; no production tickets,
   asset batches, map building or dialogue drafting for them start
   early. (Chapter 1 dialogue is authorised; later dialogue is not.)
2. **The gate is the unlock.** C(n+1) production starts only after
   C(n) passes its full gate: production art/audio, placeholder
   inventory zero for that chapter's shipped scope, frozen truth
   gate green, and device proof (POCO thermal/touch/readability +
   Neonyne playtest verdict). A greybox pass unlocks production work
   *within* the same chapter, never the next chapter.
3. **Exploration ≠ production order.** In-game, §30 soft gating lets
   the player roam most of the built continent early, with Center and
   god seats story-locked diegetically. That describes the finished
   game's freedom inside built scope. It does not authorise building
   South/East/North/Center content while West/C1 is unfinished; in a
   C1 build, unbuilt scope is simply not present, and West's own
   locks (e.g. Aldenmere's gate) are diegetic soft story locks,
   never invisible walls or borders (D28).
4. **Shared foundations are built just-in-time.** Streaming cells,
   sanctuary network, scaling bands, journal/marker, save/world-state
   are proven at West scale in C1 and extended chapter by chapter as
   each region is built — designed world-capable, implemented only to
   the current chapter's need. No speculative whole-continent build.
5. **Paper work may run ahead, labelled as plan.** Canon, outlines,
   region briefs, benchmarks and decision preparation for later
   chapters are allowed and encouraged so each chapter starts ready;
   they are never reported as built content and never consume the
   current chapter's asset/scope budget.
6. **Exceptions need a named reason.** A cross-chapter enabler (e.g.
   CF-2 form-switch wiring, already landed headless ahead of C2) may
   land early only when it is small, disjoint, placeholder-labelled
   where applicable, and recorded here with its reason. It never
   becomes a precedent for building the next chapter's content.
7. **Dialogue authorisation timing.** Chapter 1 dialogue is authorised;
   later chapters' dialogue is **not** authorised until Neonyne says
   so, chapter by chapter. Timing rule so writing never stalls a
   chapter and never runs ahead unauthorised: the coordinator asks for
   C(n) dialogue authorisation **in the C(n−1) gate-pass digest**
   (one decision among ≤3, with scene/trigger count from the outline),
   so an authorised chapter starts with drafting unblocked. Before
   authorisation, paper work only: outlines, voice cards, beat lists,
   trigger maps — no drafted lines, no Ink, no integration. If
   authorisation is declined or deferred, greybox/mechanics/art for
   C(n) may proceed, but its gate **cannot pass** and no placeholder
   dialogue ships; the chapter is reported blocked-on-authorisation,
   not quietly filled with temp text. Authorisation for one chapter
   never implies the next. Text only, no voice acting, always.
8. **Chapter-start denominator brief.** C2–C12 are outline-only (§7).
   Before any production ticket for C(n) is READY, the coordinator
   publishes its denominator brief: countable checklist with planned
   counts for zones/POIs by tier, settlements, sanctuaries, enemy
   families/variants, boss/trial, side quests, speaking cast,
   dialogue triggers/lines budget, form/ability unlock spec (AB-1),
   manifest-entry allocation vs §6 caps, and the gate risk tier (§8).
   Percentages for C(n) exist only against that brief. A chapter
   without a denominator brief has no "% done" — only outline status.

## 3. Studio workflow (how every chapter is built)

The autonomous studio runs each chapter as dependency-aware tickets
under one coordinator (skills: `eclipsia-autonomous-studio`,
`eclipsia_game_dev`, `level_design`, `game_making_workflow`;
benchmark ≥3 reference games for substantial work, lessons recorded
in `REFERENCE_GAME_STUDIES.md`).

1. **Discover:** inspect git state, this roadmap, canon, open defects,
   tests, actual assets; name stale/contradictory instructions.
2. **Plan:** tickets with player-facing goal, acceptance with
   denominators, owner role, files in/out, dependencies, risk,
   rollback, evidence required. Riskiest question first (camera,
   clipping, thermals, packaging before dependent content).
3. **Challenge:** independent planner attacks missing acceptance,
   hidden dependencies, canon conflicts, scope creep.
4. **Execute:** dependency-ready tickets in parallel, disjoint file
   ownership, separate worktree per parallel writer, one integrator.
   Roles: implementer, reviewer, security, playtester, gardener,
   designer, improver; specialist teams (art/code/level/story/audio/
   QA/release) with maker ≠ checker throughout. Capacity: default 16
   agents in the root tree, escalate only when the dependency graph
   justifies it (pool max 64); never spawn for appearance.
5. **Test:** focused tests first, then integrated validators/builds.
   Visual/level work needs real Blazium captures at the exact revision
   (internal QC evidence; screenshots to Neonyne stay off unless
   asked). Perf claims need real-device evidence. Mutation spot-check
   test-bearing tickets: break it once, confirm a test goes red.
   Iteration budget: 3 fix rounds against the same acceptance, then
   re-scope/split/scrap decision — never loop silently.
6. **Review:** independent reviewer on the frozen revision against
   ticket acceptance and invariants; findings route back to the maker.
7. **Integrate:** one integrator merges, verifies integrated =
   reviewed revision, reruns the truth gate on the frozen tree.
8. **Improve:** whole-experience scan each substantial cycle (world,
   art, gameplay, engineering, experience, production); rank ≤3
   actionable improvements with evidence/cost/risk; execute in-scope
   safe ones, ticket larger ones, hold owner-gated ones.
9. **Deliver:** update this roadmap + mirror, PROGRESS/CHANGELOG,
   Docs Space, Final Assets Space (final/production only); one
   evidence-backed digest to Neonyne — playable result, tickets
   done/sent back/blocked, percentages with denominators, asset
   counts by status, known broken/untested, ≤3 decisions needed.
   GitHub mirroring only at a completed major milestone with
   Neonyne's owner-go (§9).

Ticket minimum fields: goal in player terms; source authority
(canon/decision + label); files in/out; dependencies and approvals;
scope-budget ledger line (§6); validation layers that apply by truth-ladder rung (STATIC
parse/`--check-only` → AUTOTEST Autowork headless → IMPORTED
`--headless --import` → RUNTIME headless boot/tick → BUILT export
read-back → DEVICE; manual/visual capture alongside) with commands;
rollback;
evidence required + tests not run declared; risk flags (save format,
updater, permissions, licences, secrets). Proof annotations inline:
`[ran: …]`, `[seen: capture]`, `[device: model, numbers]`,
`[unproven: why]` — unannotated claims are treated as unproven.

## 4. Open-world design system (canon §30 — what every chapter builds toward)

Canon §30 (Neonyne 2026-12-27) supersedes §29 wherever they conflict.
All other canon is preserved: fixed authored story, no branching
endings, reveal order (creator truth finale-only; entity notices
Elyra at Nia's death), Nia's death end of Ch.3, crystal forms and
unlock beats, palette/art law (white crystals; purple scarf/lining
only; red eyes/gems/telegraph only; corruption visually distinct),
everything scales, death-to-sanctuary gameplay-only.

1. **One connected continent, freely explored.** Five regions (West,
   South, East, North, Center) form one continuous world traversed on
   foot in any direction terrain and danger allow. Settlements,
   sanctuaries, secrets, side quests, optional bosses, dungeons and
   lore sites are places in the world, discoverable in any order
   within built/unlocked scope; no loop-back requirement.
2. **Ordered main-quest chain.** Beats, revelations, form unlocks and
   god encounters fire in authored order and cannot be skipped,
   reordered or replaced by exploration. Main quests wait at their
   places/people; wandering and optional content between beats is
   expected. No exploration reward grants a required story flag
   early; dialogue triggers must tolerate out-of-order arrival (guard
   lines, no early reveals).
3. **Diegetic soft gating.** Most of the continent is reachable early
   if the player can survive it (delegated decision, Muse,
   2026-12-27); Center and god seats are story-locked with in-world
   reasons (guarded passes, sealed gates, church cordons, resonance
   locks, broken bridges, corruption fronts, terrain). Danger teaches
   the route. Never invisible walls, never "come back later" UI.
   **No borders (Neonyne, 2026-12-28, LEDGER D28):** no border/wall
   ring and no story-flag streaming gate; sealed gates are story
   locks on the gate interactable only and can be walked around.
   Route variety (main road + dangerous/secret route) remains design
   guidance, not a border-crossing gate leg.
4. **Regional-band scaling.** Everything scales within regional
   min/max bands (Neonyne 2026-12-27) — no fixed-danger pockets that
   stay deadly regardless of progression. Danger gradient rises
   toward Center/corruption and god seats; enemy level is displayed;
   optional bosses scale too. Bands are data per region/subzone,
   tuned per chapter as that region is built.
5. **Guidance without a funnel.** Landmarks, roads, banners,
   sanctuary light, NPC directions, map fragments (shape, not icons)
   and a main-quest journal (place + person + story reason, not a
   pin-chase) lead by default. Optional main-quest marker/compass
   toggle (Neonyne 2026-12-27); optional-content markers are
   discovered-only; no icon vomit. Meaningful POI pull roughly every
   30 s of route travel, p90 dead time ≤45 s; every POI arrival shows
   a next pull; getting lost must be interesting, never empty.
   Adopted POI/anchor budgets and the West-17 reconciliation are in
   §6.1 — cadence is proven in travel time with road micro-pulls
   excluded from "meaningful", never by POI count alone.
6. **Sanctuaries are the network.** Discovered sanctuaries are
   respawn, rest, repair, skill-reset and fast-travel nodes. Fast
   travel is sanctuary-to-sanctuary only and free (Neonyne
   2026-12-27); never in combat or dungeon boss rooms. Density: one
   per settlement cluster plus route sanctuaries so death never costs
   more than ~2 minutes of re-travel.
7. **Streaming is a core design system.** Invisible cells sized to
   camera + speed, predictive load + hysteresis, Blazium
   resource/scene streaming per region/cell (threaded
   `ResourceLoader` load/unload, Q-12), LOD/proxy silhouettes for distant landmarks, delta
   persistence by stable ID (cleared camps, cleansed pools, opened
   shortcuts survive unload), seam sweep returns memory to baseline,
   seam/hitch budgets enforced on device. Designed with the world,
   proven chapter by chapter at the current region's scale.
8. **Dense compact continent.** Handcrafted density over size
   (Neonyne 2026-12-27); world area is capped by POI density at
   production quality and the 120 FPS mobile budget, never by map
   bragging. Smaller dense world beats large empty one — if density
   or perf cannot be held, cut area/content, not quality (§10).
9. **Chapter 1 / West is the first open region — built as an opening
   subregion first.** Authored tutorial beats stay sequenced (wake →
   first fight → Nia/Maren → sanctuary/Dawnbrand/Dual Blades →
   naming), then the built West opens for free exploration; Remnant
   boss and Briarford meal remain main-quest beats; Briarford/Millow/
   Veywatch/graves/corruption front are freely explorable; Aldenmere's
   gate is a diegetic story lock inside an explorable West, not a
   chapter wall. Scale honesty: the built 128×128 u / 17-POI map is
   the opening subregion of West; the completed West region (Aldenmere
   interior C2, remaining field POIs and border crossings C2–C3, §6.1)
   is finished across C1–C3 under the chapter-by-chapter rule.
   Unbuilt West scope in a C1 build is diegetically closed or absent —
   never empty traversable field pretending to be content (Q-8).

Benchmarks (detail: `your_files/open-world-pivot/OPEN-WORLD-DESIGN-BRIEF.md`):
Breath of the Wild (landmark/triangle guidance; reject tower-climb
map ritual), Genshin Impact (mobile god-region proof, waypoint
network, band scaling; reject gacha/checklist/storage bloat), Elden
Ring (open field + authored legacy sites, grace network, map
fragments, danger gating; reject punishment economy and wiki-opacity).
Falsifiable first-open-region test: uncoached player, after tutorial
beats, chooses a direction, finds a meaningful POI within p90 ≤45 s
travel, can state where the main quest waits without a marker, and
returns via sanctuary fast travel — on device at target FPS. Fail =
guidance/density redesign, not more markers.


## 5. Current queue — Chapter 1 repair and Gate 1A (the only production work)

Status truth as of 2026-12-28 (STATE block above wins; rows below keep
their dated evidence, 2D-art rows read as 3D equivalents per STATE).
**Strictly-final = 0 (HD-10 deleted in art reset; §5 header corrected
2026-12-28). Gate 1A (both sub-gates) not passed (0/2).
Chapter 1 not done. No current APK published or sent.**

| ID | Item | Status truth | Exit evidence |
|---|---|---|---|
| Q-0 | Resume audit (building stopped mid ground fix-2, resumed 2026-12-27 "start studio") | **DONE (`d17bde29`, as given)** — audit artefact/commit to be cited verbatim at integration; Q-1 is now the blocking truth gate | Audit report: what landed, what is partial/broken, frozen baseline stamp; no new content until baseline is known |
| Q-1 | Frozen-tree truth gate (`GATE1A-FROZEN-TRUTH-GATE.md`) | **RED** (cycle-1 board figures as given: validators 95/5/4, benchmark 30/4/11; component labels/denominators not expanded here — cite the Q-1 report, never guess). Supersedes the 2026-12-26 unfrozen snapshot (validators 21/22, benchmark 27 PASS/10 WARN/4 FAIL) | Full `run_gate.py` (never `--fast`) exit 0 on frozen tree, stamp before = after; validators 24/24 (5 core + 19 extra; stale 22/22 retired); benchmark 0 FAIL; all self-test suites green; mutation spot-checks red-capable; independent reviewer signs the JSON, WARN/GAP lines untruncated; Blazium headless truth ladder on `Eclipsia-Godot` (STATIC→AUTOTEST→IMPORTED→RUNTIME) green at the same frozen revision — Unity-era gate figures above are history, not evidence |
| Q-2 | Ground fix round 2 | Ground overhaul integrated as candidate (0 ground sets final); independent review FAILED it — corruption pools still flat purple rectangles, settlement composition/repetition/water/slope defects, transitions approximated, roads straight ribbons, no walk-test/device proof. Fix-2 candidate packs are on disk; fix-2 accounting is **220+129** (as given; adjudication accounting — 220 integrate + 129 superseded per independent Q-2 QC — not a fully-integrated, re-reviewed or final claim; independent re-review, walk-test and device proof remain owed per exit evidence) | Fix-2 fully integrated or explicitly reverted per pack; independent re-review PASS on the review rubric (same-camera honesty, material field, transitions/corners incl. water bank + cleansed↔corrupted, bent roads/flared junctions, repetition metrics, combat-quiet ground); sorting/collision walk-test; telegraphs readable over every ground material at phone size + grayscale |
| Q-3 | Telegraph truth | FAIL-final: drawn telegraph shape ≠ strike shape — every enemy role draws the same ellipse whatever its cone/line/ring/circle strike volume; boss pool draws a ring over a filled-circle strike and boss sweep cone is never rotated to its direction; tier presentation is keyed by radius, not tier, and no Signature attack/sheet exists (independent QC + A2 audit, 2026-12-27) | Measured drawn-vs-strike shape match per telegraph type; readable by shape/value/motion/sound at phone size, bright + low light, grayscale/colour-vision backup cue; ≤3 simultaneous telegraphs, ≤6 normal live enemies held in encounter data |
| Q-4 | Cast / Elyra | Elyra C hood-off candidate (full action set missing); cast256 17 PNGs / 10 characters candidate FAIL-final (Tomas/Vey 256 missing; 6144-high canvas vs 3072 Android cap ≈128 effective PPU until split; canvas audit denominator is 19 cast/FX sheets — Nia pilot split landed, remaining 18 sheets not migrated, all-19-resident at true 256 PPU ≈481.5 MiB ASTC (Unity-era estimate; re-derive under Q-10), so residency-by-need is owed, not optional); cast HD 41 PNGs single-pose FAIL-final; 141 city-world registry candidates (16 integrated), 16 Production256 env, 18 Ch1Next256 (0 integrated), legacy 78 PNGs candidate/rejected mix | Identity sheets + cardinal turnaround approved before batches; cast side-by-side at same scale on white/marble/dark/battlefield, actual + enlarged; canvas-cap split landed with density re-QC; per-character consistency (same face/hair/outfit/palette across directions/actions/portrait); independent QC promotion per set — final count moves only then |
| Q-5 | VFX | 4 sets V-01..V-04, 7–8 sheets, candidate FAIL-final all 4 | Re-QC per set: element identity (white crystals ≠ corruption ≠ Void), timing/readability in motion, sorting/occlusion, reduced shake/flash/VFX settings, POCO FPS in representative combat |
| Q-6 | Audio / UI candidates | Audio 123 clips, 116/123 wired, 7 unwired, 0 final; UI 114 PNGs candidate; dialogue Ch.1 candidate (9 triggers, validator 14/14) | Listening pack verdict (Neonyne's ear) + POCO speaker/headphone mix; UI touch/HUD device proof, accessibility text floors + colour-blind simulation; dialogue in-game feel on device |
| Q-7 | Packaging / device proof | **Historical Unity-era denominators (superseded; re-derive in Blazium):** No fresh packaging proof on current tree; stale proof APK only; texture memory FAIL if all resident — labelled denominators (S4): 1,998 textures / 3,120.8 MiB RGBA (all Assets) and `Production256` 38 sheets recursive / 2,028.4 MiB RGBA / 149.1 MiB effective ASTC, vs Q-4's 481.5 MiB for 19 cast/FX sheets at true 256 PPU and the ledger's 35 top-level PNG sheets (different denominators, not contradictions; the old unlabelled 1,790 MiB figure is retired). Addressables static audit 4/16 WestCells (Q-12); Linux-editor bundle 4,167,799 B (3.97 MiB / 4 cells, S6 — not 592 KB), per-cell cap to re-derive from first PackSeparately Android listing (divide-by-4 ≤1.25/0.75 MiB must not gate, Q-12); Android/POCO streaming NOT RUN; Q-7 whole ticket not_run | §9 device proof on frozen tree, after Neonyne APK go |
| Q-8 | **West-opening: open soft gating, POI cadence at open scale (D28 no borders)** | **D28 (2026-12-28): border FAIL legs removed by design decision; soft-gating/streaming-scope test PASS headless maker, human/open-scale legs NOT RUN.** Historical status: West as built was described enclosed in effect: 128×128 u (~24.6 s crossing), Aldenmere vista sealed pre-boss + city gate closed, corruption front as de-facto wall, no authored region-border crossings, 17 POIs of which 6 are road micro-pulls; encounter pockets outside crater were combat-empty at last level QC. §30 requires an open region, not a wide-linear slice with the walls renamed | See Q-8 detail below the table. Exit (D28): soft-gating register (story locks/quest refusal/band scaling/streaming scope), cadence heatmap with micros excluded, uncoached open-region probe, no borders/invisible walls — all before G1A-G verdict |
| Q-9 | **Telegraph Signature attack + sheet** | No Signature attack/sheet exists (Q-3); signature band is spec'd (1.05 s nominal, boss-only, sole band above heavy; floor 0.45 s for every attack) but unbuilt and unmeasured | Signature spec + sheet per boss: drawn shape = strike shape measured, largest telegraph presentation, unique pose/shape/colour/sound cue readable at phone size + grayscale, ≤3 simultaneous telegraphs held, recovery window authored; Remnant Signature passes independent QC before G1A-P, and every later boss inherits the sheet requirement at its chapter brief |
| Q-10 | **Blazium import compression for pixel pages** (Unity-era title: ASTC trial) | **Historical Unity-era status (superseded, not exit evidence):** Current rule is uncompressed pixel pages + ASTC only for non-pixel art; all-resident texture memory FAILs (Q-4/Q-7) and cast256 at true 256 PPU ≈481.5 MiB ASTC if all 19 sheets resident — compression alone does not fix residency, and ASTC on pixel art risks palette/banding/point-sampling damage. **2026-12-27 in_review CONDITIONAL prep, NOT locked (not exit evidence):** independent QC complete on prep slice; 5/5 telegraph sheets registered incl. `telegraph-boss` (1536×192), gate tool 66/66, 23 rows; headless ASTC trial run; ASTC 4×4 proposed for hero/cast/enemy/boss/UI/telegraph, 6×6 for ground/props/soft-VFX, 8×8 rejected for pixel/alpha; independent QC: trial numbers PASS, ASTC4 CONDITIONAL PASS **NOT LOCKED**, **ASTC 6×6 cast FAIL (alpha leak, max-err 171–239 — D3: 6×6 is not approved for cast)**, zoom-contact evidence FAIL; Unity-encoder re-measure, in-engine captures and POCO delta NOT RUN; adopting ASTC4 overturns the uncompressed-pixel rule = Neonyne/skill-amendment gate | Controlled trial in Blazium on representative sheets (Elyra, cast, ground, UI): Blazium import compression modes/settings per page class vs lossless/uncompressed, measured imported size + VRAM, side-by-side Blazium captures at phone size + enlarged, palette/edge/alpha damage scored by independent QC, POCO frame/residency delta. Decision recorded (adopt per page class / reject) before G1A-P residency lock; Unity-encoder/ASTC numbers in the status cell are history and must be re-measured through Blazium import; a rejected trial is a valid exit, an unrun trial is NOT RUN |
| Q-11 | **Residency budget (numeric)** | **Unity-era ASTC-conditional figures (superseded; re-derive under Q-10 Blazium import compression):** **2026-12-27 in_review CONDITIONAL prep, NOT READY TO LOCK (not exit evidence):** planned/packed-sim enemies 21.9532≤26 and boss+FX 12.0547≤13 (FX ASTC6 reserve 0.3027 MiB; conditional on ASTC4 adoption + NPOT atlas prototype — POT-forced boss 16.0>13 FAIL; device/PSS NOT RUN); provisional budget derived — textures+RT+transient ≤128 MiB hard / 96 target (textures alone ≤80/64), PSS ≤900/750 provisional; current all-`Production256`-resident (38 sheets recursive) 149.1 MiB effective ASTC = **FAIL** vs 80 and vs 128; validator on current-state manifest FAIL (7 breaches + 4 NOT RUN); independent QC: **NOT READY TO LOCK** (per-class allocations to rebalance, PSS/device NOT RUN). Resident built cells ≤13 enforced; the loader's 25 is the theoretical hysteresis ring, not the enforced resident count | Numeric budget set from device evidence: resident texture MiB, total PSS ceiling, resident cells, atlas pages, per-cell + neighbours + landmark proxies; validator/report enforces it in CI; seam sweep returns memory to baseline ± stated tolerance; worst-case route (settlement + combat + seam crossings) measured on POCO. Budget breach = gate FAIL, fixed by residency-by-need/cuts, never by raising the number silently |
| Q-12 | **Resource/scene streaming on Android** (Unity-era title: Addressables on Android) | **Historical Unity-era status (superseded, not exit evidence):** **2026-12-27 fail CONDITIONAL prep (not exit evidence):** WestCells **4/16 FAIL** stands — root cause proven, not a bundling bug: proof-subset hardcoded (central 2×2 only, full-16 is menu-only), PackTogether untouched group default (`m_BundleMode: 0`), Linux-only content build (target never switched). Fix pack ready to integrate (`studio-prep/cycle3-perf/q12-fix/`: PackSeparately + `UseDefaultSchemaSettings=false` hardening, assignment-level static audit 63/63, mutation suite 22/22, csc PASS compile-only); Unity-editor execution **BLOCKED exit 198** (headless licence, attempted — not NOT RUN); `Resources/` 149,160,793 B measured Cycle 3 (roadmap snapshot 143,504,799 B drifted) **FAIL**; Linux-editor bundle 4,167,799 B (3.97 MiB / 4 cells — not 592 KB; the ≤1.25/0.75 MiB divide-by-4 per-cell cap must NOT gate — re-derive from first PackSeparately Android listing); Android bundle/content-state, Analyze duplicates and POCO load/streaming NOT RUN, while §30 makes streaming a core design system | West-scale Blazium resource/scene streaming proof on device: threaded load/unload of region/cell scenes+resources at dash speed across seams, predictive load + hysteresis, no pop-in/hitch beyond stated ms budget, resident set within Q-11 budget, exported PCK/bundle sizes recorded, delta persistence by stable ID through unload/reload/fast travel. Headless import/runtime proof never substitutes for the device leg; Unity Addressables bundle/catalogue evidence is history only |
| Q-13 | **Lower-tier device (most-mobiles claim)** | **2026-12-27 blocked:** lower-tier floor DECIDED (§11 #14, Helio G99-class Mali-G57 MC2 / 6 GB / 120 Hz) but no run on that tier; only test target is POCO X6 Pro 5G, most-mobiles claim UNVERIFIABLE, claims POCO-class-only | Same worst-case route on decided Helio G99-class tier; same worst-case route + thermal soak on that tier, quality-ladder behaviour logged, 120→60→40 panel-divisor steps proven. Until it runs, every status claim says "POCO-class only; most-mobiles / lower-tier BLOCKED (NOT RUN)" ("proven on POCO" only after Q-7 device proof actually runs) and REL-1 cannot claim most-mobiles support. No device available = BLOCKED with the claim downgraded, never assumed |
| Q-14 | **Save corpus** | **2026-12-27 in_review CONDITIONAL prep (not exit evidence):** **44-case merged corpus of record** (`studio-prep/perf-cycle1/q14-merged/`, 38 pack-A + 6 deduped pack-B cases, 39 B cases not re-added dispositioned; manifest SHA-256 `8f207365bfdf921beb5da5bf28a98600ab2e4f7c9d0c9302667bde9ade4544f6`, corpusVersion 2, status candidate/NOT gate evidence, seededFrom null; Python validator PASS 44 cases/77 files, mutation red-capable; headless Mono runner 38 pass / 4 FAIL pins (37, 39, 43, 44 — 43/44 expected `[dawnbrand]`, canonical applied ID is `dawnbrand_arc`) / 2 NOT RUN (9 D4, 24 respawn-fallback unverified), exit 1; QC conditions Q14-D1 harness/script shipping, Q14-D2 malformed JSON on missing-corpus path, Q14-D3 runner registered-set update at D4 resolution). Old 38/45 packs tombstoned — quote 44 only (38 was pack A / pass count, never corpus size). Real-build seeding, Unity EditMode execution and device leg NOT RUN (headless Mono ran; it is not EditMode/device proof). **D4 owed:** decision #13 demoted Banner Road to shrine POI but live code still registers `sanctuary_banner_road` as respawn/fast-travel node; `millow_shrine` is test-only, never a real node, never alias it — implement #13 or formally reverse it at seeding (corpusVersion bump), do not silently seed either ID set | Corpus started in C1 and grown every chapter: fresh/early/mid/post-boss/post-chapter saves, every schema version ever shipped to a gate, world-state deltas (cleared camps, cleansed pools, opened shortcuts, sanctuary network), unknown-ID and corrupt fixtures; corpus runs in the Blazium headless autotest (AUTOTEST rung) on every save-format change; Unity EditMode/Mono legs in the status cell are history; interrupted mid-save/mid-load and backup-restore proven against corpus copies. Corpus is a gate artefact, versioned with the build that produced it |

**Q-8 detail — West-opening ticket (Must for G1A-G).** Player-facing
goal: after the tutorial beats, Elyra can roam the built West in any
direction terrain and danger allow, understand where the main quest
waits without a marker, and never meet an invisible wall or an empty
field pretending to be a region. Acceptance, all countable:

- **Soft-gating register (D28, replaces border register):** every
  gate/lock listed with its soft treatment — story lock on the gate
  interactable, quest-machine refusal of early/out-of-order beats,
  danger/band scaling — plus streaming scope (proximity load/unload
  hysteresis; every non-dormant region eligible regardless of story
  flags; PH-01 dormant duplicate sole exclusion). No borders, zero
  invisible walls, zero "come back later" UI; walk-around of sealed
  gates is intended and tested headless. Vista fallback collision
  mismatch is G3 debt, not a Q-8 border leg.
- **Routes:** main road + dangerous/secret route variety (§4.3) is
  design guidance, not a crossing-count gate leg. One-way drops
  prove return to sanctuary/exit in the route graph; no soft-lock
  of exploration by any single lock.
- **POI cadence at open scale:** dead-time heatmap over authored routes
  **and** free-roam desire lines, meaningful POIs only (minor+;
  the 6 road micro-pulls excluded — they do not reset the beat clock),
  reporting p50/p90/max against ~30 s pull / p90 ≤45 s. Current
  validator figures (p90 ~8 s, max ~15 s) pass because the map is
  small; Q-8 additionally requires content cadence — encounter pockets
  or authored beats in every combat-labelled zone (≤6 live enemies,
  ≤3 telegraphs), so legs like sanctuary→Briarford are not empty
  walking. Fail = add minor POI/encounter within §6.1–§6.2 budgets or
  shrink/relabel space, never add markers.
- **Scale verdict recorded:** built West labelled opening subregion
  (§4.9/§6.1) in every status claim until C2–C3 complete the region;
  empty north/wilds cells either filled, cut, or explicitly justified
  as quiet/danger space in the region brief.
- **Uncoached probe:** fresh player, tutorial done, chooses a
  direction, finds a meaningful POI within p90 ≤45 s, states where the
  main quest waits marker-off, returns via sanctuary fast travel;
  diary filed (hesitations, wrong turns, deaths, cold zones).

Queue order is dependency order: Q-0 → Q-1 baseline → Q-2/Q-3/Q-4/Q-5
in parallel (disjoint files, independent QC) with Q-8 greybox work
alongside Q-2 (same layout truth) and Q-9 inside Q-3 → Q-10/Q-11/
Q-12/Q-14 before any G1A-P residency/streaming/save claim → Q-1 rerun
frozen → G1A-G verdict (Q-8 exit inside it) → production fitting →
G1A-P verdict (Q-6/Q-7/Q-13 device evidence inside it). Fix rounds
cap at 3 per item (§3); exhausting them triggers re-scope/split/scrap,
not a fourth identical round.

### Gate 1A — two sequential sub-gates, never one blended verdict

**G1A-G — 1A-Greybox (playable proof; placeholder allowed, labelled
and inventoried).** Proves the West slice *plays* as the first open
region. All of:

- [ ] Fresh-save playthrough: wake → first fight → Nia/Maren → first
  sanctuary/Dawnbrand → naming → free exploration of West (Briarford/
  Millow/Veywatch/graves/corruption front in any order) → Remnant
  boss → Briarford meal/close, no soft-locks, no blocking bugs,
  death returns to last sanctuary; main-quest beats cannot fire
  early or out of order however the player roams.
- [ ] Open-region proof: main-quest route legible at every fork without
  markers; one West landmark orients the region; POI pull ~30 s,
  p90 dead time ≤45 s on authored routes; journal (place + person)
  sufficient unaided; marker/compass toggle works and defaults off;
  Aldenmere gate diegetic, no invisible walls anywhere in West.
- [ ] Level/camera: foot-box collision + foot-Y sorting walk-tested
  against every prop type (no clipping, no invisible walls); camera
  follow/deadzone/lookahead/clamp tested all directions + arena
  edges; room/route-graph reachability + soft-lock + one-way-return
  checks pass; streaming seams walk-tested, no pop-in/hitch in
  editor proof (device seam proof belongs to G1A-P).
- [ ] Combat/resources: Dual Blades + Dawnbrand only (Form button
  hidden, CF-1); Dawnbrand always Radiance, no element swap, no 4th
  skill slot; independent cooldowns / repair energy / ultimate gauge;
  ultimate self-damage never drops Elyra below 1 HP (Neonyne balance
  rule, gdd-canon 2026-12-25: balanced, never punishing/lethal, capped
  tuning data, upgrades reduce it — recorded here as the canon/docs
  note; already in canon, not a new decision); 200 ms input buffer into
  60 Hz sim; telegraphs readable in placeholder form (final-art
  readability re-judged in G1A-P; no telegraph relies on temp audio).
- [ ] Save/sanctuary: discover/rest/repair/reset/fast-travel
  (sanctuary-to-sanctuary, free, never in combat/boss room) and
  death-return on stable IDs; save acceptance suite (§8) passes.
- [ ] Blazium headless truth ladder clean (STATIC→AUTOTEST→IMPORTED→RUNTIME); same input script at 30/60/120 render
  FPS gives same combat outcomes; truth gate Q-1 green on frozen tree.
- [ ] APK packaging proof: installable Blazium Android export (ARM64, BUILT rung + read-back), version/
  identity recorded, install/smoke-launch evidenced, labelled
  greybox/placeholder; local vs published labelled; no publish/send
  without go. Packaging proof ≠ POCO feel/thermal verdict.
- [ ] Touch layout: joystick bands, dash/attack/skill/ultimate,
  interact reachable with buffering (editor/simulated input OK here);
  phone-size captures inside safe area, clear of punch-hole; touch
  zones never hide telegraphs; left-handed mirror works.
- [ ] Placeholder inventory attached (every placeholder/marker/temp
  sound/missing system + its G1A-P replacement); uncoached playtest
  diary filed (first confusing fork, hesitations, deaths, skips).
- [ ] Q-8 West-opening exit (D28): soft-gating register, no borders
  / zero invisible walls, meaningful-POI cadence heatmap (micros
  excluded) + encounter-content cadence, uncoached probe, scale
  labelled opening subregion.
- [ ] Q-14 save corpus seeded (C1 schema + world-state fixtures) and
  Q-9 Signature telegraph present in placeholder-readable form.

Passing G1A-G authorises production art/audio fitted to the proven
layout *within Chapter 1*. It does not pass C1, does not prove
feel/thermals/final readability, and never unlocks C2 production.
Layout/mechanics changes after G1A-G reopen the affected checks.

**G1A-P — 1A-Production (production art/audio; device verdict on the POCO X6 Pro test target — a pass there does not prove the most-mobiles target).**
G1A-G acceptance re-run on the production build; a production
regression reopens the affected greybox check. All of:

- [ ] Production art fitted to proven greybox, placeholder inventory
  audited to **zero** in the shipped build; every shipped set final
  by independent QC or explicitly listed candidate with gate impact
  stated (candidate ≠ final; strictly-final count quoted with its
  denominator).
- [ ] Production audio: mixer routing, loudness, telegraph cues with
  visual counterparts; listened to on POCO speaker + headphones.
- [ ] Readability: cast one style family, white/light/dark/battlefield
  presentation, contact shadows, telegraph shape truth (Q-3) at phone
  size in bright + low light.
- [ ] Device proof (§9): fresh APK on frozen tree; 15–20 min thermal
  soak, sustained 120 FPS render / 60 Hz sim (median/p95/worst frame
  ms), quality-ladder steps logged, temperature/battery recorded;
  streaming seam crossings without hitch/pop-in; texture residency
  within budget; touch/HUD verdict; audio mix verdict.
- [ ] Q-9 Signature sheet final-QC'd; Q-10 Blazium import compression
  decided per page class; Q-11 numeric residency budget met on
  device; Q-12 resource/scene streaming proven on Android at West
  scale; Q-14 save corpus green in Blazium Autowork (AUTOTEST rung). Any of
  these NOT RUN downgrades the verdict by name — G1A-P does not pass
  on headless/editor substitutes for the device legs.
- [ ] Q-13 lower-tier result, or the claim explicitly downgraded to
  POCO-class in the gate report (most-mobiles stays UNVERIFIABLE).
- [ ] Neonyne POCO playtest verdict (fluidity, controls, thermals,
  sanctuary/bestiary/death loop, readability, open-region guidance
  without markers). **Only then Gate 1A / C1 passes** and C2
  production may start.

## 6. Content budget and scope caps

Caps bound what agents may start; they never override Neonyne/canon.
Every chapter ticket carries a one-line ledger (planned/used/
remaining) at brief, greybox and art-batch start: forecast >90% of a
cap warns; >100% stops new starts in that category until a cut plan
brings it back under. Detail: `eclipsia_game_dev/scope-budget.md`.

| Category | Whole-game cap | Per-chapter cap |
|---|---|---|
| Chapters | 12 working outline (3 arcs × 4); count not a hard limit | 1 main-region focus + ≤1 revisit/transition |
| Regions / settlements | 5 regions, no 6th; ≤4 named settlements/region | ≤1 region debut, ≤1 new settlement |
| Sanctuaries | 15 (3/region) | ≤2 new (1 story + 1 optional/corrupted); Ch.1/finale 1 |
| Enemy families | 24 base; ≤1 rare + 1 corrupted variant each | ≤2 new base families (finale 0) |
| Bosses | ≤11 main (Ch.8 Echo trial boss-free) + 5 optional (1/region, incl. Ashwing) | ≤1 main boss/trial, ≤1 optional unlock |
| Side quests | 10 (2/region) | ≤1 newly unlocked (finale 0); micro-beats get no quest UI/rewards |
| Speaking cast | existing production cast (canon §24.10) | ≤2 newly speaking characters |
| New production assets | sum of chapter caps, no separate pool | ≤80 new manifest entries (100 region-debut/finale, 40 pure revisit); sub-caps 12 env prop/tile families, 4 VFX sets, 1 music track, 12 SFX |

Open-world additions (production caps, not canon): POI tiers
(anchor/major/minor/micro) budgeted per region brief before placement
— anchors authored story-first, scatter seeded/masked last, never
over authored sites; route travel-time spacing and dead-time
coverage (p50/p90/max) proven on heatmap before art; region area is
capped by the §4 density + perf budgets, so area growth without POI
budget is an automatic cap breach. Asset counting: 1 manifest entry
= 1 authored deliverable (set/prop/tile family/VFX set/UI element/
track/SFX); frames/directions inside a set don't multiply it; a
palette/material variant is 1 entry, not a new family; placeholders
scheduled to become production that chapter count against the cap.

Cut order when over cap: (1) freeze new starts, count overrun in
units; (2) cut optional first (side quest → environmental beat,
optional boss → variant/rematch, extra sanctuary/settlement merged,
no new fast-travel node); (3) reuse before authoring; (4) merge
beats/subzones, demote speaking NPCs; (5) defer post-launch only if
story/save/progression don't depend on it, no placeholder hooks
shipped; (6) budget raise last — explicit Neonyne/coordinator
decision naming equal units cut elsewhere or the accepted cost;
borrowing names its repayment chapter; splitting to evade a cap is
prohibited. Never cut locked canon beats, telegraph clarity,
sanctuary save/death loop, accessibility, art consistency or
120 FPS/60 Hz to meet budget — cut breadth before depth/quality.

### 6.1 Adopted POI/anchor budgets — reconciled to West's 17 POIs

Adopted from the roadmap benchmark (RG-005, `BENCHMARK.md` §5:
Genshin/BotW/Elden Ring density, Children of Morta/Hades production
scope), corrected for Eclipsia's caps. Benchmark hypothesis per region
was anchor 3–5 / major 4–8 / minor 12–25 / micro 25–60. **Adopted
completed-region budget** (one region, finished across its chapters):

| Tier | Node duration | Adopted per completed region | Authoring |
|---|---|---|---|
| Anchor (capital/god seat, settlement, sanctuary, boss arena) | session / 20+ min | **4–5** | fully authored, story-first |
| Major (corrupted site, optional-boss arena, dungeon/ruin, side-quest site) | 10–20 min | **6–8** | authored, kit-reuse |
| Minor (camp, shrine, grave field, pool cluster, shortcut) | 2–5 min | **10–14** | authored placement, family reuse |
| Micro (vista, lore prop, glint, environmental beat) | <1 min | **12–20**, main routes first, cut first | seeded/masked scatter, never over authored sites |
| **Total** | | **32–47** | anchor+major target 25–35% of total |

Why micro is 12–20, not the benchmark's 25–60: Genshin micro-density
is checklist content backed by a live-service economy Eclipsia
rejects; Morta/Hades teach that authored nodes, not map area, are the
currency at 256 PPU (Morta 6 months planned → 5 years shipped), and
Eclipsia has no collectible economy to pay micros off with. Elden
Ring's anchor:field lesson is adopted as a **ratio**, not a count:
production money concentrates in anchors, the field reuses families
and kits, and density is raised on revisits instead of area. If
dead-time (p90 ≤45 s, meaningful POIs only) fails inside this budget,
the region **shrinks** — spacing is never stretched and micros are
never added past cap to wallpaper empty field.

**West reconciliation (counted, current build):** 17 POIs =
**4 anchor** (First Sanctuary, Briarford, Remnant Clearing, Aldenmere
Gate Vista) + **4 major** (Millow, Veywatch Post, Banner Road Shrine,
Corruption Front) + **3 minor** (Awakening Crater, Battlefield Graves,
West Wilds Ruin) + **6 micro** (road signposts). Meaningful = 11.
Against the adopted completed-region budget West is anchor-complete
but field-thin: anchor+major = 8/17 ≈ 47% (target 25–35%), minors and
micros are 9 against a 22–34 completed-region allowance. That is the
Elden ratio inverted in count — anchors clustered inside a ~25 s
crossing with roads for a field — and it is exactly why the current
map is an opening subregion, not a completed region. Completion
across C2–C3 therefore adds **field, not anchors**: +15 to +30 POIs
total (anchor +0–1, Aldenmere city replacing the vista anchor;
major +2–4; minor +7–11; micro +6–14), reaching 32–47 with the ratio
inside target. C1 additions, if Q-8 cadence fails, are minor/micro
swaps inside §6.2 caps only — no new C1 anchor or major. Every other
region brief adopts this table or records a reasoned deviation
before placement; POI tiers are budgeted before art, scatter last.

### 6.2 C1 cap ledger — counted, grandfather-or-cut

Counted from the 2026-12-27 asset-ledger/level-QC snapshot; Q-0
re-derives on the frozen tree before any gate quote. "Grandfather"
means a recorded one-time exception with named repayment — never a
silent cap raise. Default when no decision is recorded: **the cap
wins and the cut applies.**

| Category | Cap | Counted C1 | Verdict / disposition |
|---|---|---|---|
| Settlements | ≤1 new/chapter; ≤4/region | West named 4/4 (Briarford, Millow, Veywatch, Aldenmere); C1 explorable villages 3 + Aldenmere gate only | **Over by 2 as counted. CUT/DEMOTE:** Briarford is the sole C1 settlement in the ledger; Millow/Veywatch count as major POI/outpost (canon names unchanged, no settlement systems or dressing depth), Aldenmere counts in C2. Alternative if coordinator rejects demotion: grandfather +2, repayment C2/C3 new settlements = Aldenmere only, then 0 |
| Sanctuaries | Ch.1 = 1; 3/region | Built 2 (First + Banner Road); planned West 3/3 | **Over by 1. Decision before G1A-G:** default CUT/DEMOTE Banner Road to shrine POI (no respawn/fast-travel node — also fixes the respawn-regression trap, level QC-03); or GRANDFATHER 2 with repayment C2 ≤1 new (Aldenmere approach), C3 = 0 new in West, region total still 3 |
| Speaking cast | ≤2 newly speaking/chapter | Elyra + Nia + Maren + Alba (§24.10 core cast) plus Millow Repairer (#1) + ford Trader (#2), unnamed, Second-Bowl quest-scene only (gdd §31.2) | **2/2 full — inside cap, no grandfather, no C2 repayment.** Ambient/unnamed role speakers count against the cap; there is no ambient-speaker exception (Cycle 3 exception withdrawn, §31.2). Captain Vey and Tomas Reed do not speak in Ch.1 — any C1 line for them, or any new ambient speaker, reopens this ledger |
| Enemy families | ≤2 new base families/chapter; 24 whole-game | ≥6 named roles in C1 material (swarm, front-line, rusher, shield, caster, bruiser) + Remnant boss; role→family mapping not recorded | **UNVERIFIABLE as counted — BLOCKED cap claim.** Q-0 ledger ticket maps every C1 role to base family/variant: either the role set is ≤2 families with variants (recorded, with variant art counted in assets) or roles are cut from C1 shipped encounters to fit. No new family starts until mapped |
| Bosses | ≤1 main + ≤1 optional unlock/chapter | 1 main (Remnant), 0 optional | Inside cap |
| Side quests | ≤1 newly unlocked/chapter; 2/region | C1 newly unlocked 1 (`sq_west_second_bowl`, D-X1 decided studio Cycle 3 resume: opens Ch.1 after `flag_first_meal_done` + `flag_region_west_open`, the one Ch.1 side quest, Tomas Ch.2+); West planned 2/2 (Second Bowl Ch.1, Tomas Ch.2+; Veywatch register retired) | Inside cap; West side-quest budget is full — no third West quest without a cut |
| VFX sets | ≤4/chapter | 4 sets V-01..V-04, all FAIL-final | At cap (100%): freeze new VFX sets in C1; Signature telegraph (Q-9) is drawn from the existing telegraph set budget, not a 5th set |
| New production assets | ≤100 manifest entries (region debut); sub-caps 12 env families, 4 VFX, 1 music, 12 SFX | On-disk pools overlap and exceed any honest C1 count: 141 city-world registry candidates (16 integrated), 18 Ch1Next256 (0 integrated), 16 Production256 env, 35 Production256 sheets, 41 cast-HD PNGs, 114 UI PNGs, 123 audio clips (116 wired), 317 ground-pack candidates / 380 integrated files, 78 legacy PNGs. PNGs ≠ manifest entries, but no conversion makes all of this ≤100 | **Over — freeze required.** Q-0/Q-1 produce the counted shipped-C1 manifest (1 entry = 1 authored deliverable, §6 counting rules) frozen at **≤100 entries**; proposed allocation to freeze against: cast/enemy/boss sets 12, env prop/tile/ground families 12 (sub-cap), VFX 4 (sub-cap), UI elements 20, audio 13 (1 music + 12 SFX sub-cap), settlement/prop dressing 25, portraits/icon/splash/misc 14 = 100. Everything outside the frozen 100 is assigned in writing to C2, C3, deferred, or cut/rejected (legacy PPU48/128 and replaced sets are cut, never grandfathered). Grandfathering any entry past 100 requires equal entries cut from C2's cap, named in the ledger. Audio/UI pools are the clearest overruns: 123 clips and 114 PNGs ship only as their frozen entry counts, the rest wait for their chapter |

Ledger rule going forward: every chapter brief (§2.8) carries this
table for its chapter at brief, greybox and art-batch start; >90%
warns, >100% stops new starts in that category. Borrowing names its
repayment chapter; splitting a deliverable to evade a cap is
prohibited; cross-category offsets need the same explicit swap.

Hard out-of-scope until Neonyne says go: side camera, Unity or
stock-Godot production (return; Blazium is production per canon §34), gear/loot, parry/stamina/lock-on/auto-battle, gacha/
rarity, monetisation/dark patterns, branching endings, voice acting,
multiplayer/live-ops, C#/.NET or addon adoption without a measured-
bottleneck decision (canon §34: GDScript, pinned Blazium 0.9.149 + matching templates, no addons), paid
assets/packages/tools, later-chapter dialogue drafting, building
later chapters ahead of the current gate (§2).

## 7. Chapter-by-chapter roadmap (C1 in production; C2–C12 planned only)

Story order traces gdd §23–§25 / doc 02; invents no canon. Route:
West Ch.1–3 → South Ch.4–5 → East Ch.6 → North Ch.7 → Inland Sea
Ch.8 → West grave + church lands Ch.9 → East return Ch.10 (high pass
reopened by Kaizhar's dragon terms; closed to a god-killer after
Morvain — visible, explained, reopened by story, never invisible) →
Center Ch.11–12. Each chapter: greybox-first internally, region
built/extended to production, gate = §8 evidence bar at its risk tier
+ chapter acceptance below + device proof + Neonyne verdict. The
quality bar is fully-made at every tier — risk-scaling (§8) scales
evidence breadth, never the bar itself. **Only C1 is in
production. C2–C12 are OUTLINE-ONLY plans; building them waits for
the previous gate (§2), and no percentage, date or velocity claim may
be quoted for them** until their chapter-start denominator brief
(§2.8) converts the outline into a countable checklist. The table
below gives every count that is actually known today (canon-fixed
beats + §6 cap ceilings); "at brief" means the count does not exist
yet and inventing it now would be false precision. Dialogue for each
chapter is authorised only per §2.7 (asked at the previous gate);
ability unlocks only per AB-1/AB-2 below. Exploration inside each chapter follows §30: the built
continent so far stays freely roamable (soft gating, band scaling,
sanctuary network) while main quests advance in order.

**C2–C12 known denominators (outline-only; ceilings are §6 caps, not
plans):**

| Ch. | Region | Boss/trial (fixed) | Form/ability (fixed) | Caps ceiling: assets / enemy fam. / side quest / speaking | POIs, zones, dialogue triggers, sanctuary & settlement counts |
|---|---|---|---|---|---|
| C2 | West/Aldenmere | 1 main (Gate-Widow) | Sword + Cinder Halo (CF-3) | ≤80 / ≤2 / ≤1 / ≤2 (no speaking repayment owed — C1 ledger 2/2 inside cap, §31.2/§6.2) | at brief; West POI completion share (§6.1) assigned here or C3 |
| C3 | West | Ashwing encounter (survives; optional-boss slot Ch.9) | Corruption Severance (AB-1) | ≤80 / ≤2 / ≤1 / ≤2 | at brief; West region POI total must reach 32–47 by C3 close |
| C4 | South debut | 1 main (Thornmother) | Scythe + Umbral Lance (CF-4) | ≤100 / ≤2 / ≤1 / ≤2 | at brief vs §6.1 completed-region budget (South finished across C4–C5) |
| C5 | South | 1 main (Ashkar remnant) | Aegis Bloom (AB-1) | ≤80 / ≤2 / ≤1 / ≤2 | at brief; South POI total 32–47 by C5 close |
| C6 | East debut | 1 main (Drowned Counterweight) | Stoneheart Guard + Stormstep (AB-1, unstacking spec owed) | ≤100 / ≤2 / ≤1 / ≤2 | at brief (East finished across C6 + C10 return) |
| C7 | North debut | 1 main (Morvain) | Frostveil (AB-1) | ≤100 / ≤2 / ≤1 / ≤2 | at brief (North finished across C7–C8) |
| C8 | North shore | 0 boss — Echo trial (fixed) | Tidebound Recall + 3 ultimates (CF-5/AB-1) | ≤80 / ≤2 / ≤1 / ≤2 | at brief; Arc II continuity save Ch.1–8 |
| C9 | West/church lands revisit | 1 main (Corvin, lives) | — | ≤40 revisit / ≤2 / ≤1 / ≤2 | at brief; revisit density raised, area not (§6.1) |
| C10 | East return | 1 main (Ashkar) | — | ≤40 revisit / ≤2 / ≤1 / ≤2 | at brief |
| C11 | Center debut | 1 main (Thalor) | free-choice verbs (playable, counted at brief) | ≤100 / ≤2 / ≤1 / ≤2 | at brief; hardest streaming/perf scope |
| C12 | Center finale | 1 main (Aevon's corpse) | powers lost (fixed) | ≤100 finale / **0** enemy fam. / **0** side quests / ≤2 | at brief; full-story carried-save completion |

Whole-game ceilings behind the table: 5 regions, ≤4 settlements and
3 sanctuaries per region, 24 enemy families, ≤11 main + 5 optional
bosses, 10 side quests. A chapter brief that needs more than its
ceiling is a cut-plan conversation before production, not after.

### Arc I — Awakening (Chapters 1–4)

#### C1 — Chapter 1 — Ashes of the West (West, first open region) — IN PRODUCTION, gate not passed

- **Player can:** wake, meet Nia/Maren, establish first sanctuary,
  unlock Dawnbrand, then freely explore West and finish the Remnant
  main quest and Briarford meal.
- **Boss/form:** corrupted battlefield remnant; Dual Blades +
  Dawnbrand Arc only (CF-1).
- **Acceptance:** §5 queue cleared; G1A-G then G1A-P checklists all
  pass with evidence; Nia/Alba/Maren voice cards pass blind test;
  falsifiable open-region test (§4) passes on device. C1 passes only
  at G1A-P.

#### C2 — Chapter 2 — The Marble Ruin (West / Aldenmere) — planned, OUTLINE-ONLY

- **Player can:** enter Aldenmere (diegetic lock opens by story),
  explore its districts and West villages, protect Nia.
- **Boss/form:** Gate-Widow of Aldenmere; Sword form + Cinder Halo
  unlock (CF-3; CF-2 switching already landed headless, placeholder
  art only — production form art and device feel owed here).
- **Acceptance:** Cinder shield readable, brief/local limit taught in
  play; Aldenmere settlement morphology (districts, street hierarchy,
  landmark navigation) passes level QC; West streaming/scaling bands
  re-proven at enlarged scope; inherited §8 bar.

#### C3 — Chapter 3 — What the Dead Leave (West) — planned, OUTLINE-ONLY

- **Player can:** face church scouts, cleanse a corrupted sanctuary,
  survive Ashwing; Nia dies shielding Elyra (canon; entity notices
  Elyra as crystals destabilise).
- **Boss/form:** Ashwing, corrupted grave-wyvern (survives; optional
  Ch.9-return boss); Corruption Severance, limit shown.
- **Acceptance:** Severance limit playable before the death; Vey
  accusation staging never confirms creator; Maren silent; sanctuary
  cleansing world-state persists through streaming/save; §8 bar.

#### C4 — Chapter 4 — Kingdom of Dust (South debut) — planned, OUTLINE-ONLY

- **Player can:** cross into South (≥2 border crossings), meet
  beastfolk clans, explore South settlements/sanctuaries freely
  within soft gating.
- **Boss/form:** Thornmother (sever corruption tethers; she lives
  scarred); Scythe form + Umbral Lance (CF-4).
- **Acceptance:** South region brief → landform/anchors/routes/
  districts/ecology → greybox → art gates pass; band scaling proven
  across West↔South; Pip refusal, Maren leaves; Pip not a Nia
  replacement in voice/art; South side quests ≤2; §8 bar.

### Arc II — Revelation (Chapters 5–8)

#### C5 — Chapter 5 — The Ember Remnant (South) — planned, OUTLINE-ONLY

- **Player can:** confront the Ashkar remnant, stabilise corruption.
- **Boss/form:** Ashkar remnant; Aegis Bloom.
- **Acceptance:** remnant never Ashkar himself; Seraphine clue
  noticeable and deniable; "made to kill a god" beat without creator
  confirmation; §8 bar.

#### C6 — Chapter 6 — Fortresses of Stone (East debut) — planned, OUTLINE-ONLY

- **Player can:** explore East fortresses/lifts, sight a dragon.
- **Boss/form:** Drowned Counterweight (corrupted lift-engine);
  Stoneheart Guard + Stormstep (modifiers, not parry verbs).
- **Acceptance:** two unlocks spaced by play, not stacked cutscene;
  verticality/lift traversal collision+sorting proven; Selene
  dead-drop and Maren's unsent letter staged within bounded
  knowledge; §8 bar.

#### C7 — Chapter 7 — The Frozen Archive (North debut) — planned, OUTLINE-ONLY

- **Player can:** explore North archive, thaw routes, kill corrupted
  Morvain (mercy) — first god death.
- **Boss/form:** corrupted Morvain; Frostveil.
- **Acceptance:** thaw/world-state change visible and persistent;
  church/elf/god reactions in barks/quests as individuals, never
  blocs; missing-page beat; East high-pass closure explained
  diegetically; §8 bar.

#### C8 — Chapter 8 — The Inland Sea / Eclipse Memory (North shore) — planned, OUTLINE-ONLY

- **Player can:** reach the Tide shrine, dive the memory, refuse the
  Nia-voice mimicry.
- **Boss/form:** none by design — Echo of Aurelith memory trial;
  Tidebound Recall + Eclipse Requiem climax, all three form
  ultimates unlock (CF-5, form DPS parity ±10%/60 s, no boss requires
  a specific form).
- **Acceptance:** Eclipse alone as climax; mimicry wrong in
  voice-card terms; inland-sea crossing/streaming proven; §8 bar.
  Arc II close = mid-game continuity save Ch.1–8 end-to-end.

### Arc III — Truth (Chapters 9–12)

#### C9 — Chapter 9 — The Hollow Choir (West grave → church lands) — planned, OUTLINE-ONLY

- **Player can:** revisit West grave, enter church stronghold,
  choose her name again.
- **Boss/form:** Father Corvin (defeated, lives confined to
  waystation service; Vey refuses hunt order, becomes road-warden).
- **Acceptance:** grave quiet beat separate from boss; Maren
  confession cause traceable to Ch.6–7 clues; Selene takes power;
  Seraphine recognised by Elyra alone; revisit world-state (West
  changed by absence) proven; §8 bar. Ch.1 text does not replay on
  this return: all Ch.1 dialogue/barks/notices (incl. Second Bowl)
  carry `play_window: ch1` and retired at Chapter 1 close (gdd
  §31.3) — no Ch.1 grief-barks or Second Bowl lines on the Ch.9
  revisit; an incomplete Second Bowl completes only via that
  chapter's authorised aged pass, never with retired Ch.1 text.

#### C10 — Chapter 10 — The Dragon's Terms (East return) — planned, OUTLINE-ONLY

- **Player can:** reopen the high pass on dragon terms, defend
  Emberstep/Karadun, kill Ashkar (normal god, defending people).
- **Acceptance:** Ashkar open challenge, no chosen massacre;
  cold-forge world state; Nia-shape refused; East revisit density/
  scaling re-proven; §8 bar.

#### C11 — Chapter 11 — Capital of Ruin (Center debut) — planned, OUTLINE-ONLY

- **Player can:** pass the storm-rift gate into ruined Threnos,
  refuse Vexara, earn free choice.
- **Boss/form:** corrupted Thalor (killed).
- **Acceptance:** Center story-lock opens diegetically only here;
  free-choice verbs playable (cook/serve soup, eat, open the Threnos
  gate herself), not cutscene/menu; Center density/streaming/perf at
  hardest scope; §8 bar.

#### C12 — Chapter 12 — Corpse of God / Eclipsia (Center → epilogue) — planned, OUTLINE-ONLY

- **Player can:** refuse the mimic, free Aevon, absorb/destroy
  corruption, lose powers/crystals, go home to a quiet life.
- **Boss/form:** Aevon's corpse (entity-controlled); powers lost.
- **Acceptance:** finale verbs playable in canon order (kill/free
  Aevon → absorb/destroy → powers lost → quiet meal/garden);
  creator revealed by Aevon only here; absorption cost visible; no
  travelling-alone epilogue; full-story completion from carried
  save; canon checklist sign-off; §8 bar. Finale asset cap 100,
  0 new enemy families/side quests (§6).

### Crystal-form tickets (gdd §27)

Placeholder art only for forms until production form art passes the
identity-sheet/turnaround gate; placeholder form art is labelled and
never enters Final Assets.

- **CF-1 (C1):** Dual Blades + Dawnbrand only; Form button hidden.
- **CF-2 — DONE 2026-12-26** (headless/editor proof, placeholder art,
  no device feel proof; recorded early-landing exception, §2.6):
  form cycling, 0.35 s morph cancelling basic recovery only, no
  i-frames, 1.0 s switch cooldown, per-skill cooldowns persist across
  forms, shared ultimate gauge, ultimate locks form, save/load of
  unlocked + current form.
- **CF-3 (C2):** Sword/Ember chain + Cinder Halo, Emberfall Cleave,
  Forgeheart Aegis; first real form-switch teaching beat.
- **CF-4 (C4):** Scythe/Void chain + Umbral Lance, Reaper's Toll,
  Grave Orbit; mark/harvest parity vs other forms.
- **CF-5 (C8):** ultimate variants (Twin Seraphim / Cinder Sovereign
  / Pale Harvest); parity and no-required-form checks above.

### Ability-unlock spec tickets vs §27 (AB-1/AB-2)

§27 fixes the form system (3 forms × basic chain + 3 skills +
form-enhancing ultimate, Form button, no 4th skill button) and states
the six major abilities (Severance Ch.3, Aegis Bloom Ch.5, Stoneheart
Guard + Stormstep Ch.6, Frostveil Ch.7, Tidebound Recall Ch.8) "stay
as-is: combo-route/passive additions, not form skills". That is a
canon statement, not a spec: trigger, resource, HUD, form interaction
and teaching beat for each ability are currently unspecified, and
§27.2 leaves Skill 2/3 unlock nodes to a progression ticket that does
not exist yet. Two tickets close this before the chapters that need
them (paper/spec work may run ahead per §2.5; implementation waits
for its chapter):

- **AB-1 — Major-ability spec (before C3 production; one spec sheet
  per ability, 6/6):** exact trigger/input (no new button — combo
  route, dash modifier, perfect-play proc, or sanctuary/world verb),
  element and corruption interaction, cooldown/resource (never a
  fourth resource without a decision), behaviour during form morph
  (0.35 s), switch cooldown and ultimate form-lock, HUD/telegraph
  presentation, skill-tree nodes that may modify it (never change
  element, never gate story), save flags, teaching beat
  (teach→develop→twist→combine) and its canon limit made playable
  (e.g. Severance cannot purge full corruption — shown before Nia's
  death, not explained after). Unstacking is specified, not assumed:
  C6's two abilities are spaced by play with separate teaching beats;
  C8 Tidebound + three ultimates is the climax stack and must prove
  form DPS parity ±10%/60 s and no-required-form with Tidebound
  active. Acceptance: 6 spec sheets reviewed against §27 invariants
  by an independent checker; any ability needing a new button,
  element swap or parry verb is a canon decision for Neonyne, not a
  spec choice.
- **AB-2 — Form Skill 2/3 progression spec (before C2 production):**
  exact crystal-upgrade/tree milestones unlocking Skill 2 and Skill 3
  for each form (6 unlocks), costs, respec rule, and proof that no
  node gates story progress on rare/optional drops and no boss
  requires a Skill 2/3 the player may not have. Dual Blades Skill 2/3
  timing inside C1/C2 is stated explicitly so C1 balance is not tuned
  around skills the player does not own.

## 8. Cross-discipline acceptance and evidence matrix (every chapter gate)

A gate does not pass because the project imports, an autotest is
green, or a screenshot looks right alone. Evidence states what was
checked, on what build/revision, and where (editor, headless, POCO).
Skipped/blocked = not proven, listed with reason and denominator.

**Gate risk-scaling.** Every chapter gate is fully-made: production
art/audio, placeholder inventory zero in shipped scope, frozen truth
gate green, device proof, Neonyne verdict. What scales with risk is
evidence breadth — how much must be re-proven — never that bar.
Tier is assigned in the chapter denominator brief (§2.8) and can only
be raised, not lowered, once production starts.

| Tier | Applies to | Evidence breadth |
|---|---|---|
| **A — debut / finale / new system** | Region debuts (C4/C6/C7/C11), finale C12, first form/ability of a kind (C2 switch teaching, C3 Severance, C8 ultimates), streaming scale-up, save-schema change | Full matrix below; full capture matrix; uncoached probe; 15–20 min thermal soak on worst-case route; lower-tier spot check (Q-13) once profile exists; save-corpus full run |
| **B — continuation** | Same-region chapters (C3/C5/C8), ability addition without new system | Full matrix for changed areas; regression subset for unchanged (truth gate + corpus + seam sweep still full); soak on chapter worst-case route; cast side-by-side for new/changed characters only |
| **C — revisit** | C9/C10 revisits, no new region/system | Changed-area matrix + world-state/revisit proof; truth gate, corpus, placeholder-zero and device soak still full; capture matrix limited to changed areas |

**Never scaled at any tier:** telegraph shape truth and readability,
save integrity + corpus, canon/reveal-order checks, placeholder-zero,
art consistency for anything shipped, 120 FPS/60 Hz device verdict,
accessibility floors, Neonyne playtest verdict, NOT RUN ≠ PASS.
A Tier C gate that fails a never-scaled item fails exactly as hard
as Tier A. Risk-scaling exists so revisit chapters do not re-prove
unchanged systems at debut cost — it is not a discount on quality,
and quoting a Tier C pass as debut-grade proof is a false claim.

| Area | Minimum evidence |
|---|---|
| Gameplay | Spec reference, reproducible playthrough, input edge cases (buffering, cancel windows, death loop) |
| Combat | Telegraph shape truth incl. Signature sheet (Q-9) + readability at phone size/grayscale, hit/interruption behaviour, cooldown/resource independence, ability-vs-§27 spec compliance (AB-1/AB-2); **§32.6 freeze-frame acceptance (every form/skill/ultimate): freeze any frame — discrete white shards with visible gaps must be countable in the silhouette (12-shard pool, §32.7) and forming/scattering travel visible in the morph; a form reading as a solid conventional blade/sword/scythe in a still FAILS, however good the swing feels** |
| Open world | Route-graph reachability/soft-lock/one-way-return, POI tier counts vs §6.1 + meaningful-POI dead-time coverage (micros excluded), guidance unaided (marker off), band-scaling spot checks, soft-gating register + streaming scope (Q-8, D28 no borders), sanctuary network + fast-travel rules, delta persistence through unload/reload/fast travel, Blazium resource/scene streaming seam proof on Android (Q-12) at Tier A |
| Narrative | Canon label + source per beat, quest-state re-entry/skip/save-load review, out-of-order arrival tolerance, no early creator/trapped-consciousness confirmation, blame myths never truth, gods/church never unified blocs |
| Art | In-camera Blazium capture (not just asset file), Blazium import settings (256 PPU density intent, filter/mipmaps/compression per Q-10 decision, foot pivot), per-character + cross-cast consistency, white/light/dark/battlefield presentation, manifest + licence/provenance per asset |
| Animation/VFX | Timing/readability in motion, sorting/occlusion, reduced shake/flash/VFX reviewed |
| Enemy/boss | State/phase coverage, telegraphs + recovery windows, arena bounds, exploit/soft-lock checks, scaling behaviour, AI perception/search/stuck tests (no through-wall omniscience) |
| Level | Metrics from real controller, greybox proven before art, navigation/collision/sorting walk-tests, traversal + encounter playthrough, uncoached playtest diary; a validator proves only what it checks |
| UI | Resolution/safe-area/punch-hole, touch + keyboard routes, accessibility checklist, empty/error states, journal/marker-toggle behaviour |
| Save | Save suite below; Q-14 versioned corpus through migration chain green in CI; autosave never clobbers manual saves |
| Architecture | Dependencies/lifecycle/ownership reviewed (design in doc 05); findings resolved or waived on record |
| Build | Reproducible build from clean frozen state, version/identity + checksum, smoke test on target; Q-11 residency budget + Q-10 Blazium import-compression decision evidenced; headless truth ladder (STATIC→AUTOTEST→IMPORTED→RUNTIME→BUILT) recorded at the frozen revision; lower-tier claim labelled per Q-13 |
| Release | §9 checklist incl. Neonyne's explicit publish/APK go for that build |

**Test separation** — lightest test that proves the claim, by Blazium
truth-ladder rung: STATIC parse/`--check-only` (structure only) →
AUTOTEST Autowork headless (pure rules, movement/combat/quest/persistence
fixtures, same outcomes at 30/60/120 FPS) → IMPORTED
`--headless --import` (assets/scenes load) → RUNTIME headless
boot/tick → BUILT export read-back → manual/visual (readability,
sorting, comprehension) → DEVICE (touch, safe area, sustained
FPS/thermal, battery, load/streaming). A lower rung never proves a
higher one; Unity EditMode/PlayMode wording in older entries is
history. Record build,
revision, environment, pass/fail/skipped counts, reproduction steps,
captures where visual.

**Save acceptance** (all must behave safely — no crash, no silent
wipe, no soft-lock): fresh profile; overwrite asks first; interrupted
mid-save/mid-load leaves old or new intact; missing file = "no save";
old schema migrates or is refused with a clear message; unknown IDs
preserved/set aside safely; corrupt save detected, player told,
backup actually restores; story/crystal/bestiary progress kept
through death holds after recovery.

**Performance acceptance** (device evidence; headless numbers gate
regressions only): repeatable worst-case route (sanctuary →
exploration → multi-enemy combat → combo/ultimate → boss, plus
streaming seam crossings at region scale) in a release-like build on
the POCO; frame time ms median/p95/worst, not FPS alone; CPU-vs-GPU
triage before fixing; ≥3 runs, sub-spread changes are noise; budgets
120 FPS render (8.33 ms) + 60 Hz sim, tick/draw-call/particle/
allocation budgets from doc 05, ~0 B/frame steady-state GC in combat,
20–30% thermal headroom; cold-run first-use hitches checked; 15–20
min thermal soak, first vs last minute, ladder steps/render scale/
temperature/battery logged. Sustained miss after the ladder = gate
failure, never a silent retarget. Simulation, input buffering,
interpolation and telegraph clarity never degrade for render scale.

**Audio acceptance** (production chapters): every source routed to a
named mixer group, none bypassing sliders; slider→dB + mute-at-zero
verified; ducking never overwrites player setting or pumps; loudness
measured over a representative session against the target Neonyne
approves (§11; proposal ≈−18 LUFS integrated, true peak ≤−1 dBTP);
no clipping at busiest moment, loop seams click-free; repeated SFX
vary with capped polyphony; rare variants unmarked, no sting;
telegraph cues audible with visual counterparts; adaptive music (to
approved scope) switches on bar/phrase boundaries without threshold
oscillation; listened to on POCO speaker + headphones. Blazium audio
buses only, no FMOD/Wwise/addons (canon §34).

## 9. Release and device proof

**Device proof (owed at G1A-P and every chapter gate; POCO X6 Pro 5G
is the current test target, the game targets most mobiles):** fresh
installable APK (Blazium Android export, ARM64) built from the frozen, truth-gate-green
tree — never a stale proof APK; version/build identity + SHA-256
recorded; install + smoke launch; touch/HUD/safe-area verdict;
15–20 min thermal soak in representative combat + streaming routes
with sustained 120 FPS render / 60 Hz sim numbers (§8); texture
residency measured within budget; audio speaker/headphone mix;
Neonyne playtest verdict. Packaging proof (G1A-G) and device verdict
(G1A-P) are different claims and are never substituted. **Claim
language:** until Q-13 runs on the decided Helio G99-class tier
(currently blocked), device claims read "POCO-class only;
most-mobiles / lower-tier BLOCKED (NOT RUN)" — and "proven on
POCO X6 Pro" only once Q-7 device proof has actually run
(currently not_run) — in gate reports, release notes and status
digests alike. REL-1 may not claim most-mobiles support on POCO
evidence alone. Sending an
APK anywhere needs Neonyne's explicit go for that build.

**Milestone archive (GitHub new rules, commit 871c712; master
ruling 2, 2026-12-27):** local checkout authoritative; no routine
fetch/push/PR. At a completed major milestone, after validation +
redacted gitleaks, mirror source + tag to `iNeonyne/Eclipsia` and/or
upload the signed APK + SHA-256 to an unpublished draft release
**only with explicit Neonyne approval for that push/tag/upload —
there is no pre-agreed archive exception** (source/docs milestones
may mirror without an APK, still with that approval). Never
force-push. Publishing the draft, releasing, or sending an APK
anywhere likewise needs explicit Neonyne approval each time.

**Release gates:** `REL-1` first public build (only after C1 passes
and Neonyne chooses channel/scope — channel not yet chosen; no
Play/press spend until then); `REL-2` full-game release (after C12
gate: versioning, save migration corpus, small pack/delta updater
proven end-to-end on device with exact sizes + consent and no routine
whole-APK download, licence/secret audit, rollback/fix-forward path,
store/release preparation); post-launch fixes/approved additions
only — powers never return, no post-credits retcon, entity return
unresolved unless Neonyne decides, side camera only on explicit go.

**Release checklist (any build leaving the workspace):** approved
scope only; known issues honestly labelled incl. placeholders and
anything not device-proven; greybox builds labelled greybox in name/
notes/captures, production builds placeholder-zero; Android
permissions minimal and justified, data collection/external services
disclosed + approved before release; shipped strings checked with
fallback behaviour; accessibility defaults as decided (§11) verified
on device; credits complete, licences/provenance recorded, Asset
Store restricted files out of the public repo, no secrets in repo or
artifact; version + checksum recorded so the approved file is the
released file; rollback path documented with save compatibility
stated; Neonyne's explicit go for that build. Waivers: non-critical
items only, explicit, reason + accepted risk recorded; never covers
the publish go, canon guardrails, or calling untested work tested.

## 10. Risks and pre-agreed cut triggers

| Risk | Observable trigger | Pre-agreed response (cut breadth, never quality) |
|---|---|---|
| Ground/level quality loops (fix rounds repeat) | 3 fix rounds on same acceptance without independent PASS | Stop, re-read spec/assumptions; re-scope/split/scrap decision to Neonyne with what each round taught; shrink West dressing scope before touching layout truth |
| Open-world density unaffordable | POI p90 dead time >45 s at production quality, or region asset forecast >100% cap | Shrink region area / merge subzones; demote minor POIs to micro-beats; never spread same content thinner |
| Streaming/perf miss on device | Sustained FPS/thermal miss after quality ladder, seam hitches, residency over budget | Cut resident density/LOD distance, texture residency, VFX overdraw; smaller cells; never degrade sim/telegraphs, never silent FPS retarget |
| Cast/art consistency failure | Side-by-side QC FAIL, canvas-cap density loss unfixable by split | Freeze new character batches; re-author from identity sheets; demote speaking NPCs to one-scene locals; cut optional cast before core cast |
| Telegraph unfairness | Drawn ≠ strike shape, or unreadable at phone size/grayscale | Block encounter content on that telegraph; simplify attack set; never ship damage without readable telegraph |
| Scope creep per chapter | Ledger >90% cap (warn) / >100% (stop) | §6 cut order: optional quests/bosses/sanctuaries first, reuse, merge; budget raise only by explicit decision with equal cuts |
| Story/dialogue overrun | Dialogue drafting ahead of authorised chapter, reveal-order risk | Stop drafting; outline-only for later chapters; continuity check before integration |
| Packaging surprise | APK build/install fails at gate time | Packaging proof is a G1A-G item, not a gate-day discovery; throwaway proof early each chapter |
| Save/world-state corruption | Migration corpus or interrupted-save test fails | Block release; fix-forward + backup recovery before new content |
| Licence/provenance gap | Asset/package without recorded licence, Unity Asset Store (archive) files in repo/build | Remove from build/repo path, replace with free/CC0-fitting rework; security review before any mirror |
| Velocity shortfall | Chapter gate evidence not closing at measured rate (today: 0 chapters closed, no basis at all — §1) | Re-plan chapter scope with MoSCoW cuts and stated basis; dates move, gates don't weaken; no replication discount assumed before it is measured at a region slice |
| Anchor-heavy, field-empty region | Anchor+major share >35% of POIs, meaningful-POI cadence passes only because map is small, combat zones empty (West today: 47%, §6.1) | Add minor/micro field within §6.1 or shrink/relabel space (Q-8); never add anchors, markers or checklist micros past cap |
| Ability stacking / §27 drift | Ability spec needs new button/element/parry, or C6/C8 unlocks stack without teaching space | AB-1/AB-2 spec gate before the chapter; unstack by play spacing; canon change goes to Neonyne, never smuggled in as spec |
| Dialogue authorisation stall | C(n) dialogue not authorised at C(n−1) gate digest (§2.7) | Greybox/mechanics proceed, gate blocked-on-authorisation by name; no placeholder dialogue ships; ask again with scene counts, never draft ahead |
| Residency/compression surprise | Q-11 budget cannot be met, or Q-10 trial shows Blazium import compression damages pixel pages | Residency-by-need, atlas regrouping by co-use, density/LOD-distance cuts; uncompressed pages stay and content cuts pay for them — quality bar does not move |

MoSCoW per chapter: **Must** = main-quest chain beats, boss/trial,
form/ability unlock, region greybox→production, sanctuary network,
save/streaming/perf/device proof. **Should** = side quests (≤ cap),
optional sanctuary, settlement dressing depth. **Could** = optional
boss, extra secrets/dungeons, cosmetic variants. **Won't (this
chapter)** = next chapter's content (§2), out-of-scope list (§6).
Should/Could items slip or cut on their triggers without a scope
decision; Must cuts need Neonyne.

## 11. Decisions for Neonyne (listed, not assumed)

**ALL 15 DECIDED 2026-12-27** (record at end of this section).
Items below keep their original framing as history; the decision
record governs. Publish/spend still need Neonyne's explicit go.

1. **Difficulty presets** — OPEN: proposal is presets + granular
   assists, balance tuned at Standard, no hidden dynamic difficulty.
   Until decided: single tuned difficulty, no preset UI, no claim of
   difficulty options.
2. **Package id** `com.eclipsia.game` — **DECIDED 2026-12-27
   (Neonyne: "Sure")**. Locked as release identity; changing it
   after any signed build breaks update continuity. Keystore §11.3.
3. **Keystore** — create now or not yet; backup custody if created
   (prepare-only until then; debug signing never ships).
4. **Splash screen** pick (candidates made, not integrated); Icon B
   is integrated, on-device launcher-mask check still owed.
5. **Subtitle** "Ashes of the West" — keep as Chapter 1 title only,
   game subtitle, or drop.
6. **Menu music** — **DECIDED: Later (Neonyne, 2026-12-27)**;
   listening verdict (free Asset Store pack fills the
   gap but is very quiet; normalise + licence re-check owed) and
   overall audio/accessibility defaults (sliders, ducking, loudness
   target, shake/flash/aim-assist defaults — judged on POCO).
7. **Unity Hub GUI sign-in step** — **DECIDED: No need (Neonyne,
   2026-12-27)**; was needed to download remaining free
   Asset Store items (Editor has no signed-in session; CLI sign-in
   does not carry over). Agents-only rule means this account step is
   Neonyne's; everything after it is agent work.
8. **Elyra android cues** — **DECIDED 2026-12-28 (Neonyne, LEDGER D16):
   options 1+2 combined** — full health subtle seams, gold ear units,
   ring irises, sternum port; hurt = left chassis damage reveal
   (CAST8-03 D1 begins / D2 progressed). Ceramic doll option 3 NOT
   chosen. Art not integrated/final; look verdict Neonyne's (D3).
9. **Input buffer confirmation**
8b. **Elyra halo arc + legs** — **DECIDED 2026-12-28 (Neonyne, LEDGER D17+D18):** FULL halo at start, more damaged/cracked as she becomes more human, breaks completely at the end (H0→H4; story-permanent, never heal/rest-repaired; distinct from D16 HP chassis reveal; chapter mapping proposal, evidence `studio/evidence/elyra-halo-arc-cycle9/`; halo = separate layer like shards). Armoured legs/thigh boots KEPT, soft cloth-leg variant NOT chosen; less arm armour + black cloth gloves gold trim stay. Art not integrated/final; look verdict Neonyne's (D3).
9. **Input buffer confirmation** — implemented uniformly at 200 ms;
    120 ms in older docs is stale. Recommendation: keep 200 ms;
    confirm so docs/code lock to one number.
10. **Opening/dialogue presentation details** for Gate 1A (intro
    length, portrait+box vs in-world, sanctuary flow presentation,
    boss phase design, Dawnbrand staging specifics) — judged from
    G1A-G play, options prepared by coordinator.
11. **Publish/APK go** — **DECIDED: "When I say" (Neonyne,
    2026-12-27)** for any specific build, release channel
    choice, and any spend — each time, explicitly; nothing in this
    roadmap pre-authorises them.
12. **C2 dialogue authorisation** — asked in the C1 gate-pass digest
    per §2.7 (scene/trigger counts from outline); each later chapter
    likewise at its predecessor's gate. Until asked and granted,
    C2+ dialogue drafting is unauthorised.
13. **Banner Road sanctuary** (§6.2): demote to shrine POI (default,
    cap wins) or grandfather as C1's second sanctuary with C2/C3
    repayment. Needed before G1A-G.
14. **Lower-tier device floor** (Q-13): **DECIDED 2026-12-27
    (studio-delegated)** — Helio G99-class (Mali-G57 MC2, 6 GB, 120 Hz
    panel); claims stay POCO-class-only until Q-13 runs on that tier.
    Q-13 currently blocked (no run yet).
15. **West scale label** (§4.9/§6.1): confirm opening-subregion
    labelling and C2–C3 region completion, or direct a larger C1 West
    knowing it reopens cap ledger, POI budget and velocity basis.

**Studio-delegated decisions (2026-12-27, Neonyne pressed "Let studio
choose"; coordinator decided, recorded in Studio Live):** #1 difficulty
presets + granular assists approved (Story/Standard/Relentless, tuned at
Standard, no hidden dynamic difficulty, assists never lock story/rewards);
#3 keystore not yet — create at first release-candidate/milestone-archive
need, passwords via Secure Vault capture + second encrypted backup,
debug signing never ships; #4 splash = dark landscape candidate,
chapter-neutral, integration + launcher-mask check still owed; #5
"Ashes of the West" is Chapter 1's title only, not the game subtitle;
#8 human-look/low-health robot reveal rejected as canon — Elyra C
mechanical identity always visible, low health read via crystals/HUD
(**superseded 2026-12-28 by Neonyne LEDGER D16 android cues above**);
#9 input buffer locked at 200 ms; #10 playable-immediately opening,
portrait+box primary dialogue (in-world barks only), sanctuary rest menu;
#12 C2 dialogue NOT authorised yet — ask again in the C1 gate-pass digest
(§2.7), outline/voice-card paper work only until then; #13 Banner Road
demoted to shrine POI (cap wins, no respawn/fast-travel node); #14
lower-tier floor = Helio G99-class (Mali-G57 MC2, 6 GB, 120 Hz panel),
claims stay POCO-class-only until Q-13 runs on that tier; #15 West
confirmed as opening subregion, region completed across C2–C3.
Publish/APK/spend, listening and device verdicts remain Neonyne's.
**Neonyne decisions (2026-12-27):** #2 package id `com.eclipsia.game`
("Sure", S2 applied); #6 menu music Later; #7 Unity Hub sign-in No
need; #11 publish/APK go "When I say". With the studio-delegated
#1/#3/#4/#5/#8/#9/#10/#12/#13/#14/#15 above, **all 15 §11 decisions
are decided**; none is waiting.

## 12. History (preserved; superseded items are tombstones, not current plan)

- **Pre-restart era:** Ruinlight demo line (v0.1.0 published pre-canon
  placeholder release; v0.1.1–v0.1.3 local only), 742 imported PNGs,
  Final Assets Space 826 assets, Gradle packaging failure, building
  stopped 2026-12-26. All superseded by the restart; old counts/paths
  must not be cited as current.
- **2026-12-26 restart:** Neonyne deleted all previously made assets
  (recoverable trash), old project archived; fresh Framework V2 Unity
  project at `~/workspace/Eclipsia`; game renamed Eclipsia; Elyra C
  Battlefield Wanderer hood-off approved after v3 rejection; crystal
  forms (§27) replaced the old loadout; Chapter 1 dialogue authorised
  and drafted (Ink, 9 triggers); independent-QC final promotion
  replaced Neonyne verdict gate; HD props promoted — strictly-final
  0 → **10**, still the only finals; Gate 1A split G1A-G → G1A-P;
  greybox/mechanics/combat/save/sanctuary/streaming code landed with
  headless integrator proof (compile/self-tests/validators green at
  merge freezes; editor captures only, no device verdict).
- **2026-12-26 §29 (tombstone):** linear story with branches /
  wide-linear areas. Superseded by §30 on 2026-12-27; spine+branch
  wording is history. Its Chapter 1 beat order survives inside §30's
  main-quest chain.
- **Phase 2–9 arc gates (tombstone):** demoted 2026-12-26; sequencing
  is C1–C12 chapter gates. Their requirements (progression, art/audio
  completion, release plumbing, post-launch) survive folded into
  §7–§9; phase numbers must not be cited as current sequencing.
- **2026-12-27:** open-world pivot §30 (soft gating delegated to
  Muse; regional-band scaling, sanctuary-to-sanctuary free fast
  travel, optional marker toggle, dense compact continent decided by
  Neonyne); Icon B integrated; Unity headless licence BLOCKED exit 198 (see STATE digest); ground
  overhaul candidate integrated then FAILED independent review;
  building stopped during ground fix round 2 (partial edits possible,
  tree unfrozen/known RED), then resumed the same day ("start
  studio") with the Q-0 resume audit first in queue; GitHub local-first archive rules
  (871c712) replaced hourly/manual uploads; chapter-by-chapter
  production rule recorded (§2). Gate 1A status unchanged throughout:
  **not passed**.
- **2026-12-27 roadmap revision (critic SEND BACK):** Q-8 West-opening
  ticket, Q-9–Q-14 missing tickets, adopted POI/anchor budgets
  reconciled to West's counted 17 POIs (§6.1), counted C1 cap ledger
  with grandfather-or-cut dispositions (§6.2), C2–C12 labelled
  outline-only with known denominators tabled (§7), velocity honesty
  (0 chapters closed, no dates/replication discount, §1), AB-1/AB-2
  ability-vs-§27 spec tickets, dialogue-authorisation timing (§2.7),
  gate risk-scaling with never-scaled bar (§8). Chapter-by-chapter
  production and the fully-made quality bar unchanged; Gate 1A still
  **not passed**.
- **2026-12-27 cycle-2 docs-truth revision (continuous studio):**
  Q-0 done (`d17bde29`); Q-1 RED (validators 95/5/4, benchmark
  30/4/11); Gate 1A 0/2 and strictly-final 10 unchanged; ground
  fix-2 220+129; **all 15 §11 decisions decided** (S2 package id
  `com.eclipsia.game` DECIDED — Neonyne "Sure" — now applied, no
  longer held; menu music Later and Unity Hub No need and publish
  "When I say" per Neonyne; rest studio-delegated); Q-10
  in_review NOT locked (ASTC 6×6 cast FAIL), Q-11 in_review 149.1
  FAIL, Q-12 FAIL 4/16, Q-14 in_review 44-case merged corpus of
  record (manifest `8f207365…`, corpusVersion 2, candidate/NOT gate
  evidence, seeding/C#/device NOT RUN, D4 owed); ETA estimate ~4–8
  more cycles (basis in STATE). Nothing upgraded to PASS/locked/final.
- **2026-12-27 cycle-3/4 perf/docs + D-X1:** D-X1 decided (studio) —
  Second Bowl opens Ch.1 after first meal, Tomas Ch.2+ quarantined
  (Ch.2 dialogue not authorised); Q-10/Q-11/Q-14 in_review
  CONDITIONAL prep, Q-12 fail CONDITIONAL prep (4/16 FAIL, root
  cause + fix pack, editor BLOCKED exit 198); Q-14 headless
  38 pass / 4 FAIL / 2 NOT RUN; Q-7 not_run, Q-13 blocked;
  device legs NOT RUN. Nothing upgraded to PASS/locked/final.
- **2026-12-27 master-cycle docs audit:** stale gate wording aligned
  to master rulings 2/3/5 (explicit approval for every
  push/PR/merge/release/APK upload, no pre-agreed archive exception;
  verified non-needed delete-don't-archive; listening/device gates),
  256 PPU restated as visual-density intent, Unity-era DOTween
  exception retired. Gate 1A still 0/2, Chapter 1 not ready,
  strictly-final still 10; nothing upgraded to PASS/locked/final.
- **Apps pipeline (current):** LibreSprite sprites (pure 2D,
  256 PPU visual-density intent per master §2),
  Blazium TileMapLayer maps (Tiled greybox/reference only, LDtk cut),
  Inkscape icons, LMMS music, Audacity clean,
  ffmpeg capture, PIL validator/packer only; Sculta/Blender not the
  production pipeline (Blender optional spatial reference, never
  renders production sprites); 48/128 PPU assets are legacy migration
  inputs, never blindly upscaled. Paths/gotchas: `~/workspace/tools/APPS.md`.
  Free assets/packages only (the Unity-era DOTween exception is
  retired with Unity and does not carry into Blazium);
  CC0 only if it fits theme, recoloured/reworked.
- **2026-12-27 doc-alignment fix (writer, continuity-QC D1/D7/D8/D14):**
  speaking ledger corrected to §31.2 (2/2 full, Repairer #1/Trader #2,
  no ambient exception, no grandfather/C2 repayment); §32.6
  freeze-frame acceptance added to §8 Combat row; Ch.9 revisit
  guarded by §31.3 (Ch.1/Second Bowl text retired, no grief-bark
  replay); canon §32.7 records the 12-shard pool (4L/5M/3S;
  Dual 4+4+4 orbit, Sword 7+2+3, Scythe 6+4+2; ultimates orbit 0)
  matching `shard_forms.gd`. Docs 00/01/02/05 aligned (three shard
  forms only, Form-button switching, ultimates Ch.8, §30 open world
  not region-unlock, C hood-off not v3). No gate/asset status changed.

- **2026-12-27 six-lane integrator (main.tscn/main_3d.gd only + glue):**
  FrontEndFlow boot -> SaveGame slots (continue/load/new/delete/settings,
  save-and-title), HUD combat/dialogue/map/journal data binding, death ->
  respawn_at_sanctuary, objective-fail retry routing (Second Bowl + Ch2
  proto machine; Ch2 dialogue/zone triggers still not authorised/placed =
  wiring gap), WorldSystems focus/camera/interactables/ford/occlusion/
  sanctuary ledger, AudioWiring+registry+duck and pooled VFX dispatch
  (combat/telegraph/transform/surface/sanctuary), systems state via save
  world_deltas. Consumable model still UNDECIDED. Proof: import PASS,
  Autowork full PASS (259 tests / 5718 asserts), main headless run PASS,
  internal real-renderer capture inspected (title + gameplay, not sent).
  Device/listening/playtest NOT RUN; Gate 1A 0/2, Chapter 1 not ready.
- **Roadmap later (not now): day/night cycle + dynamic lights** —
  budget intent only (1 shadowed directional, capped omni per chunk/
  screen, distance fade, emissive fake spill); no implementation in
  Chapter 1 integration.

- **2026-12-28 cycle6 independent QC:** cycles1-5 re-run PASS
  (Autowork 296/11124, culled plaza 164 draws, residency 74.9/80
  hard, over 64 target); dead 2D playthrough/autotest hooks found
  hanging, deleted, replaced by full Ch1 headless playthrough
  tools/playthrough_ch1_3d.gd PASS 25/25 to chapter 2 (teleport
  between beats); duplicate-atlas diet shipped 364.1->131.1 MiB.
  Device/listening/playtest NOT RUN; Gate 1A 0/2, Ch1 not ready.
- **2026-12-28 Gate 1A audit (lane C, `studio/GATE1A-AUDIT-2026-12-28.md`):**
  criteria scored vs evidence — G1A-G 0/11 PASS, G1A-P 0/7 PASS,
  Gate 1A **0/2 (0%)**, Chapter 1 not ready. Headless evidence partial
  (cycle6 Autowork 296/11124, playthrough 25/25 teleport; cycle7
  route-walk no-teleport + residency 37.15 MiB per maker log, indep.
  QC owed); Q-1 frozen rerun, Q-8 artefacts, placeholder inventory,
  BUILT/APK, device/listening/playtest/Neonyne verdicts NOT RUN;
  Q-13 BLOCKED. Gate1A↔P-phase mapping still unapproved; doc06
  STATE/§5 2D-era text reconciliation ticketed (GATE-MAP-01).
  No gate/asset status upgraded by this audit.

- **2026-12-28 lane 5 (GATE-MAP-01):** STATE reconciled to 3D-iso/
  mobile-only (2026-12-27 STATE labelled historical), Gate 1A ↔ P0–P6
  map recorded in `studio/GATE-MAP.md`, §5 strictly-final header
  corrected 10→0, art-QC residue corrected to no-art-QC ruling.
  Canon/story unchanged, no gate upgraded (Gate 1A 0/2, Ch1 NOT READY).
