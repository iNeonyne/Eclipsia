# Eclipsia — Improvement Log

> Created 2026-12-27 under §10 of the canonical master directive
> `~/workspace/Eclipsia-Godot/docs/MASTER_AGENT_INSTRUCTIONS.md`
> (Neonyne adopted 2026-12-27; Blazium 0.9.149 / GDScript).
> Companion docs: `IMPROVEMENT_BACKLOG.md`, `RESEARCH_LIBRARY.md`,
> `TECHNICAL_DEBT.md`, `KNOWN_ISSUES.md` (same folder).
>
> This log records work actually done, with validation stated as
> `PASS` / `FAIL` / `NOT RUN` / `BLOCKED` per check. Planned work is
> never logged as completed. Internal screenshot capture in the real
> Blazium renderer is mandatory for visual work; screenshots go to
> Neonyne only when Neonyne asks. GitHub push/PR/merge/release/APK
> upload needs explicit Neonyne approval every time.

## Entry template

```text
### YYYY-MM-DD — <short title>
- Completed: what was actually implemented/changed (files/systems).
- Why: problem addressed; expected or observed improvement.
- Research: references/techniques that influenced the decision
  (cite RESEARCH_LIBRARY.md), or "none".
- Validation: each check with PASS / FAIL / NOT RUN / BLOCKED,
  command + environment where useful. Desktop ≠ Android;
  headless import ≠ rendered proof.
- Visual evidence: internal capture reference, or NOT RUN.
- Review: independent reviewer verdict, or NOT RUN.
- Remaining issues: known limitations/risks (link KNOWN_ISSUES.md /
  TECHNICAL_DEBT.md IDs).
- Next task: next highest-value item (link IMPROVEMENT_BACKLOG.md ID).
```

## Log

### 2026-12-27 — Master directive adopted; improvement docs seeded

- Completed: documentation reconciliation only. Created the five
  master §10 docs in `~/workspace/Eclipsia-Godot/docs/`
  (`IMPROVEMENT_BACKLOG.md`, `IMPROVEMENT_LOG.md`,
  `RESEARCH_LIBRARY.md`, `TECHNICAL_DEBT.md`, `KNOWN_ISSUES.md`),
  seeded from known state; added master-directive pointers to the
  handoff README/AGENT + docs 00–07 and labelled contradictory
  active instructions superseded there; added the adoption +
  priority-order note to roadmap doc 06 and mirrored it
  byte-identically to `~/workspace/ruinlight-design/roadmap.md`.
  Lore §4 names are mapped to existing canon/handoff docs in a
  pointer table (handoff README) instead of duplicating files.
  No gameplay, art, or code change is claimed by this entry.
- Why: master §10/§14 require a maintained improvement system and
  no contradictory active instructions presented as current.
- Research: none claimed. `RESEARCH_LIBRARY.md` is seeded with
  to-study entries only — no findings are asserted there.
- Validation: documentation checks only (file creation; roadmap
  mirror byte-identity via `cmp`). Game validation at seeding:
  Gate 1A 0/2 (not passed), Chapter 1 not ready, device validation
  `NOT RUN`, visual validation `NOT RUN`, strictly-final = 10 HD
  props only.
- Visual evidence: `NOT RUN` (no visual change in this entry).
- Review: independent review of this reconciliation is for the
  parent/coordinator to obtain; makers never self-QC. Status here:
  `NOT RUN` unless recorded otherwise by the reviewer.
- Remaining issues: see `KNOWN_ISSUES.md` (writer defects,
  D1/D7/D8/D14, shard 12-pool vs canon §32, systems not yet in
  slice) and `TECHNICAL_DEBT.md` (`main.gd` extraction candidate).
- Next task: highest-value backlog item by master §16 priority
  (Foundation first) — see `IMPROVEMENT_BACKLOG.md` B-01/B-02.

### 2026-12-27 — Master-cycle docs audit (DOCS maker B)

- Completed: documentation alignment only. Roadmap doc 06 edited
  first, then mirrored byte-identically to
  `~/workspace/ruinlight-design/roadmap.md` (`cmp` clean): gate
  wording aligned to master rulings 2/3/5 (explicit Neonyne approval
  for every push/PR/merge/release/APK upload, no pre-agreed archive
  exception; verified non-needed delete-don't-archive, canon/unique
  source only if named; listening/device gates), 256 PPU restated as
  visual-density intent (master §2), Unity-era DOTween exception
  retired. `PIPELINE.md` / `android-export.md` banners corrected:
  Blazium 0.9.149 editor + matching templates are installed
  (`~/workspace/tools/blazium/`, verified on disk), runner is
  `tools/run_blazium.sh`, import/Autowork/capture PASS per
  `BLAZIUM-FEATURES.md`; Android export (BUILT) and device proof
  remain `NOT RUN`. Board/Docs apply packs in
  `~/workspace/your_files/blazium-rework/` (`board-update.md`,
  `docs-space-refresh.md`, `rules-summary.md`) refreshed with master
  pointer/priorities, pinned 0.9.149, TileMapLayer (not Tiled) as
  production maps, MCP/network-off rule (ruling 6), internal-capture
  rule (ruling 1) and the same gate wording. **Spaces were not
  edited** — packs are prepared for the parent to apply
  (see `KNOWN_ISSUES.md` KI-10). No gameplay/art/code change claimed.
- Why: master §14 — no contradictory Unity/old-Godot/pre-master
  instructions presented as current; stale banners understated the
  installed Blazium toolchain while gate wording overstated a
  pre-agreed archive.
- Research: none claimed (alignment to master directive + on-disk
  verification only).
- Validation: `cmp` doc 06 vs mirror — identical. On-disk checks:
  Blazium binary/symlink, `export_templates/0.9.149.release/`
  (android debug/release templates), `tools/run_blazium.sh` present,
  `run_headless.sh` absent, `project.godot` present, no
  `project.blazium`. Game validation unchanged: Gate 1A 0/2 (not
  passed), Chapter 1 not ready, strictly-final = 10, device
  validation `NOT RUN`, Android export `NOT RUN`.
- Visual evidence: `NOT RUN` (no visual change in this entry;
  capture-pipeline PASS is recorded in `BLAZIUM-FEATURES.md`, not
  re-claimed here).
- Review: independent review is for the parent/coordinator to
  obtain; makers never self-QC. Status: `NOT RUN`.
- Remaining issues: KI-01–KI-10 in `KNOWN_ISSUES.md`, incl. Spaces
  apply pending (KI-10) and D1/D7/D8/D14 (KI-07, untouched here —
  detail lives with that audit).
- Next task: parent applies board/Docs packs to Spaces; then
  highest-value backlog item by master §16 (Foundation first).

### 2026-12-27 — Combat VFX unification + contrast/caps (maker, candidate)
- Completed: merged the two conflicting `CombatVfx` classes into one
  canonical `scripts/combat/combat_vfx.gd` (pooled CPUParticles2D,
  pooled shadowless PointLight2D ≤8, shard-trail ribbons, corruption
  pools, danger-telegraph discs, hit rings); root duplicate deleted,
  `scenes/vfx/combat_vfx.tscn` repointed, arena compat API kept
  (`burst_for_skill`/`burst`/`STATUS`/`total_particle_budget`).
  Hard cap ≤300 live particles including ult/boss bursts (stricter
  than canon 500 absolute), ≤100/emitter, ≤12 additive glows enforced,
  element motion identity (Radiance outward / Ember up / Void inward),
  telegraph dark-outline + lock-snap rim, trail facet/across contrast,
  corruption separation halo. Capture-found fixes: Polygon2D/Line2D
  need a stretched white texture or shader UV collapses; Polygon2D uv
  is texture-pixel space; `CPUParticles2D.visibility_rect` does not
  exist in Blazium 0.9.149; pooled emitters use `local_coords=true`.
  New `tests/gdscript/test_combat_vfx.gd` (6 tests) and internal QC
  capture `tools/capture_combat_vfx.gd` → `.qc/combat_vfx.png`.
- Why: duplicate global class, invisible ground discs, dull trail and
  an unenforced glow budget made combat feedback unreadable/unbounded.
- Research: vfx-deep-merge + design-specs hit tiers/telegraph rules
  (shape+motion identity, drawn=strike, boundary above decorative VFX).
- Validation: import PASS; Autowork PASS (105 tests, 3487 asserts,
  0 failing, exit 0); combat_vfx selftest PASS (peak exactly 300);
  arena scene headless PASS; internal real-renderer capture PASS and
  inspected (telegraph 0.15/0.55/0.95-lock + corruption + sparks +
  trail readable on dark battlefield and light marble). Android/device
  perf NOT RUN; independent QC NOT RUN (maker never self-QC).
- Visual evidence: `.qc/combat_vfx.png` (internal only).
- Review: pending independent QC; status candidate, not final.
- Remaining issues: `main.gd` does not instance CombatVfx yet (central
  file, other makers active — integration ticket for lead); signature
  contrast shader still unapplied to shard sprites; hit ring faint at
  late fade in capture.
- Next task: lead integrates CombatVfx into main combat events
  (hit tick / telegraph start-lock / pool placed) + device perf proof.

### 2026-12-27 — TileMapLayer West/Briarford ground integrated (B-03/B-08)

- Completed: `scripts/world/west_layout.gd` + `west_world.gd` +
  `scenes/world/west_battlefield_briarford.tscn` integrated into live
  Main via minimal hook (`_build_west_world`, `_draw` early-return;
  old polygon helpers now dead, integrator cleanup). Fixed scout P0
  coverage: cell range derived from `local_to_map` world corners
  (was cy>=-4, ~61%, boss/gate/Briarford uncovered) → ground 1456
  cells, overlay 267, 16 materials, top share 15%, all 7 anchors
  covered. Fixed parse error + validator bracket bug. Wobbled zone
  seams x=1100/1800/2480 (noise-shifted), cliff/south bands slight
  wobble, plaza ellipse organic, 73 non-blocking grass tufts.
  Props/houses/sanctuaries/barrier foot-Y sort in Main `_world`
  (actor_container); anchors spawn/shrine/boss/Briarford unchanged;
  single sanctuary/blocker/prop set (deduped vs Main).
- Why: flat checkerboard polygon ground, no TileMapLayer in slice.
- Research: Children of Morta / HLD / CrossCode / Eastward principles
  recorded in RESEARCH_LIBRARY.md (existing benchmark doc, no new
  study claimed).
- Validation: import PASS; `--world-check` WORLD PASS (layout/source/
  mutation/coverage/materials/foot-collision/barrier); `--greybox-check`
  GREYBOX PASS incl. tilemap_ground_integrated; `--autotest` PASS;
  Autowork 105 tests / 3487 asserts PASS. Device/walk-test/independent
  QC NOT RUN. (One greybox run timed out mid-parallel shard-form edit;
  rerun PASS with 0 script errors.)
- Visual evidence: internal real-renderer captures inspected by maker:
  `~/workspace/your_files/blazium-cycle-ground/` before_spawn +
  after_spawn/shrine/boss_arena/gate/briarford_plaza/
  briarford_sanctuary. Not sent to Neonyne (not asked).
- Review: NOT RUN (independent QC pending; maker does not self-QC).
  Status: production candidate, not final.
- Remaining issues: visible diamond lattice; whole-diamond material
  transitions; corruption pools tile-stepped; flat polygon houses;
  road value close to battlefield stone; dead Main ground helpers.
- Next task: independent QC + walk-test; edge-transition tileset
  (ecotone/blend tiles) to break diamond lattice (B-08).

### 2026-12-27 — Combat shard/telegraph defects (maker, candidate)
- Completed: Dawnbrand locked by default in `ShardForms`
  (`unlocked_skill_count=[0,1,1]`, `unlock_dawnbrand()` /
  `is_dawnbrand_unlocked()`; Main's resonance wiring + save flag drive
  it, HUD fraction reads 0 while locked) closing the spawn-unlock
  half of KI-05 at the source, not only in Main. One 12-shard
  allocation table: `CombatKit.ROLE_ALLOCATIONS` now mirrors
  `ShardForms` drawn groups exactly (Dual 4+4+4, Sword 7+2+3,
  Scythe 6+4+2; ults 6+6+0 / 10+2+0 / 6+6+0; Cinder Halo ring 9 +
  orbit 3), "grip" role removed (§32 no hilt), halo positions
  id-indexed, kit `_draw` uses the single size/direction table with
  dark under-outline for light floors. Countability: orbit reserve
  rebuilt in facing space with swing duck/shift (was screen-ellipse,
  min separation ~0.1 px on diagonals), morph travel bowed +
  separation relaxation (was <1 px crossings); every form/ult/facing/
  swing layout and morph tick now >11.0 px centre separation
  (longest shard). Telegraphs: `CombatKit.try_ultimate` signature
  parse error fixed (its whole test file was silently not loading),
  `CorruptedRemnant` telegraph nodes lazy-built (pre-tree start
  crashed) + public `current_telegraph_shape()` /
  `telegraph_contains()`, reusable `Telegraph` lock fraction clamped
  to <=0.5 so the locked struck shape shows >=half the windup,
  `TelegraphDirector` refuses dead owners. Drawn=strike, 0.45 s
  floor, <=3 telegraphs / <=6 enemies unchanged and re-tested.
- Why: baseline Autowork was RED (5 failing asserts + 1 test file not
  loading): Dawnbrand from spawn, two conflicting shard counts,
  shards overlapping in stills/morphs, telegraph crash pre-ready.
- Research: existing benchmark hypotheses only (handoff
  REFERENCE_GAME_STUDIES): HLD anticipation/fair encounters ->
  lock-beat + floor; CrossCode teach-one-verb-safely -> Dawnbrand
  gated to its teaching beat; Unsighted ability reuse only inside
  approved progression -> no early unlock. No new study claimed;
  RESEARCH_LIBRARY rows stay TO STUDY.
- Validation: `tools/run_blazium.sh all` PASS (import, Autowork
  105 tests / 3487 asserts, autotest incl.
  dawnbrand_locked_before_resonance +
  dawnbrand_unlocked_after_resonance, headless run). New/updated
  Autowork tests in test_shard_forms / test_combat_kit /
  test_combat_telegraph_vfx. Device/Android NOT RUN; independent QC
  NOT RUN (maker never self-QC). Note: a parallel maker's
  `npc_dialogue_trigger.gd` parse break landed after the all-PASS
  run and blacked later captures — not this ticket's files.
- Visual evidence: internal real-renderer capture
  `.qc/combat_capture.png` inspected (spawn, Dawnbrand LOCKED in
  HUD, reserve arc behind Elyra); shards small/pale on tan ground at
  gameplay zoom — dark under-outline added after inspection,
  recapture after a minimal repair of that parallel parse break
  (prompt_enabled setter) shows countable outlined shards + a live
  red telegraph circle. Not sent to Neonyne (not asked). Final
  Autowork rerun: 107 tests, only failure is parallel
  test_cast_catalog npc prompt (not this ticket); autotest + headless
  run PASS separately.
- Review: pending independent QC; candidate, not final.
- Remaining issues: KI-06 (12-pool itself is not in canon §32 —
  implemented as directed, canon decision still owed); three
  telegraph systems coexist (Main token pool + remnant built-in is
  live; TelegraphManager / TelegraphDirector are arena/QA only) —
  consolidation ticket owed; shard on-screen size/contrast at phone
  resolution unproven (device NOT RUN).
- Next task: independent QC of shard countability + telegraph
  fairness in renderer; consolidate telegraph systems (B-05/B-06).

### 2026-12-27 — Scope D: test baseline + docs truth (art pause, no art)

- Completed: documentation/test-baseline only; no gameplay, art,
  asset, or scene edits. Updated `KNOWN_ISSUES.md` (KI-02 baseline,
  KI-03/KI-04 re-verify notes, KI-09 final-10 demotion, new KI-11
  art-pause/placeholder fallbacks, KI-12 Autowork failure),
  `IMPROVEMENT_BACKLOG.md` (art-pause header, B-02/B-05/B-08/B-09/
  B-10/B-12 updates, new B-13/B-14/B-15), `TECHNICAL_DEBT.md`
  (TD-02/TD-06 corrections, new TD-08/TD-09/TD-10),
  `RESEARCH_LIBRARY.md` (benchmark gates `BLOCKED` pending merge).
  `tools/proof_ladder.sh` and `scripts/autotest.gd` needed no fix:
  ladder ran end-to-end and the autotest harness passed 32/32.
  Note: ladder rung named AUTOTEST actually runs Autowork
  (`--aw-dir=res://tests/gdscript`); the `scripts/autotest.gd`
  harness is separate (`tools/run_blazium.sh autotest`).
- Why: Neonyne paused art until the style is fixed (2026-12-27);
  Chapter 1 continues WITHOUT ART. Docs still claimed strictly-
  final = 10 HD props and pre-pause state. 494 placeholder files
  reported deleted (relayed count, not re-counted by scope D);
  `_draw_placeholder_body` fallbacks remain in `scripts/elyra.gd`
  and `scripts/corrupted_remnant.gd` until final sprites —
  `BLOCKED`-by-art-pause, not deleted. Former final-10 demoted for
  style mismatch; strictly-final treated as 0 pending independent
  re-QC (this entry is not a re-QC verdict).
- Research: none new. Benchmark gates `BLOCKED` pending merge-team
  sync (contents not verified here); RESEARCH_LIBRARY stays
  TO STUDY.
- Validation: `tools/proof_ladder.sh` (Blazium 0.9.149) — STATIC
  `PASS` (residency audit 7/7), IMPORTED `PASS`, AUTOTEST/Autowork
  `FAIL` (107 tests, 3521 passing asserts, 3 failing asserts, 16
  orphaned objects), RUNTIME `PASS` (headless 180 frames), BUILT
  `NOT RUN` (no --with-apk), DEVICE `NOT RUN`; ladder exit 1.
  All 3 failing asserts are in one test,
  `test_cast_catalog.gd::test_npc_prompt_scrim_footprint_and_proximity`
  (assert_true failed; `fired.size()` expected 1 got 0;
  out-of-bounds `fired[0]`, line 135) — classified **code**
  (NPC proximity/prompt/dialogue signal), pre-existing, not
  art-pause-related (KI-12/B-13). Earlier reported static
  combat_vfx/audio failures did not reproduce in this run.
  `tools/run_blazium.sh autotest` — `PASS`, 32/32 checks ok
  (incl. dawnbrand locked/unlocked, meal/west-open, second-bowl).
  Parallel makers were editing gameplay concurrently, so counts
  are a point-in-time baseline. Gate 1A 0/2; Chapter 1 not ready.
- Visual evidence: `NOT RUN` (art paused; no visual change).
- Review: independent QC `NOT RUN` (maker never self-QC).
- Remaining issues: KI-01–KI-12; device `NOT RUN`; benchmark
  gates `BLOCKED` pending merge (B-14).
- Next task: B-13 (gameplay owner fixes NPC-prompt test, rerun
  Autowork green); B-14 after merge lands.

### 2026-12-27 — PERF/DOCS lead: proof rerun + perf/export audit (no art)

- Completed: docs only (`IMPROVEMENT_BACKLOG.md` B-04 extraction
  plan + B-16 no-duplicate/hash-check gate, `KNOWN_ISSUES.md`
  KI-13, `TECHNICAL_DEBT.md` TD-01/TD-02 notes, this entry).
  No art/assets/combat/dialogue scripts edited; no GitHub ops.
- Validation (Blazium 0.9.149.release, moving tree — 4 files
  changed during ladder, KI-13): STATIC `PASS` 7/7 (residency:
  128 textures, 73 shipped, 14.91 MiB RGBA shipped vs 64/80
  MiB target/hard, all-assets 145.36 MiB; mutations `PASS`),
  IMPORTED `PASS`, Autowork `FAIL` (107 tests, 3521/3 asserts,
  KI-12), autotest harness `PASS` 32/32, RUNTIME `PASS`
  (180 frames; 8 leaked ObjectDB instances + 2 resources in
  use at exit warnings), BUILT `NOT RUN` (tree not frozen;
  stale debug APK 44,482,650 B from 06:07 UTC, package
  `com.eclipsia.game`, arm64-only, excludes candidate256/qa/
  source256/tests/tools verified in preset), DEVICE `NOT RUN`.
  Asset validator self-test mutation `PASS`.
- Perf audit (static only, no device numbers): 120 FPS cap +
  60 Hz physics + GL Compatibility + nearest filter set;
  30 GDScript files/~13k lines, 62 preloads, 12 `_process`,
  29 `queue_redraw` sites. FPS/thermal/draw-calls/PSS `NOT RUN`.
- Review: self-check only, labelled; independent QC `NOT RUN`.
- Remaining: Gate 1A 0/2, Chapter 1 not ready, Q-12 `FAIL`,
  Q-13 `BLOCKED` (no lower-tier device), Q-14 stale pin.
- Next: freeze tree → full ladder incl. BUILT; B-13 fix;
  PR #9/#10 merge agent lands, then doc re-check.

### 2026-12-27 — Docs-truth fix after QC FAIL (no art/code/GitHub)

- Completed: docs only (`KNOWN_ISSUES.md`, `TECHNICAL_DEBT.md`,
  `IMPROVEMENT_BACKLOG.md`, this log, `README.md`,
  `docs/android-export.md`). Corrections supersede the dated
  entries above where they conflict; history above is not rewritten.
- Shard pool (KI-06/TD-03/B-06): earlier "12-pool not in canon §32"
  was FALSE. Canon §32.7 (line 3225) states exactly 12 (4L/5M/3S),
  recorded 2026-12-27 explicitly matching `scripts/shard_forms.gd`
  `SHARD_COUNT = 12`, which cited §32 — circular citation,
  agent-recorded provenance, no Neonyne approval shown;
  `shard_forms.gd` disavows 12 as a Neonyne canon decision. Open
  question is now canon-decision legitimacy, a Neonyne gate. Canon
  was not edited.
- Streaming (KI-13/TD-02/B-03): decision logic now in
  `scripts/world/resource_streaming.gd`, still unwired/logic-only
  (no ResourceLoader/nodes; threaded adapter export-excluded
  `tools/resource_streamer.gd`); Q-12 `FAIL` as a game system.
- Test baseline (KI-02/TD-06/TD-10/B-13 + backlog header): stale
  107-test `FAIL` (3521/3) superseded — current Autowork 163 tests /
  3956 passing / 0 failing, autotest 32/32, import `PASS`
  (QC-reproduced). Shipped-set residency 21.91 MiB RGBA / 75
  textures (raised from 14.91 MiB/73 by benchmark art from a
  separate authorized team).
- README scope/status and dialogue-trigger wording updated to
  current candidate truth (15 gated sequences incl. Nia/Maren
  triggers, art paused, strictly-final 0 pending re-QC);
  `docs/android-export.md` strictly-final 10 → 0 demoted pending
  re-QC/art paused. TD-04/B-07 stale "only `ch1_wake`" updated to
  fixed-candidate/QC-owed.
- Validation: docs re-read and cross-checked against canon §32.7,
  `scripts/shard_forms.gd` header, and
  `scripts/world/resource_streaming.gd` (no in-game references).
  No tests run by this docs ticket; test counts are QC-reproduced
  figures relayed in the ticket. Gate 1A 0/2, Chapter 1 not ready,
  device/visual `NOT RUN`.
- Review: independent QC pending (maker never self-QC).

## 2026-12-27 — Ch.1 code/QA non-art slice (candidate, independent QC owed)
- Completed: HUD/input dash-lock repair (Elyra input lock cancels dash +
  drops buffer under dialogue/journal; interact/form-switch buffered not
  fired mid-dash; hitstop extends existing buffer expiry; respawn clears
  dash state; TouchControls HUD excluded rects so VOL/JOURNAL taps never
  start the stick); journal/codex UI hooks (scripts/ui/journal_codex.gd
  read-only entries, locked text never exposed, HUD JOURNAL button/panel,
  main-quest place+person+reason); chapter increment (ch1_close -> 2 via
  SaveGame.advance_chapter, legacy close-flag saves validate to 2, choice
  sets one-step/integral only, Second Bowl objective retired in Ch.2+);
  bounded streaming adoption (scripts/streaming_coordinator.gd wires
  ResourceStreaming decisions + delta mirror into Main at 4 Hz; no
  threaded load/free of resident West world — Q-12 device leg NOT RUN);
  bounded main.gd extraction (telegraph token pool ->
  scripts/telegraph_pool.gd, Main delegates, contract unchanged);
  save pin (SaveGame.PINNED_IDS exact IDs incl. dawnbrand_arc).
- Validation: import PASS; Autowork 198 tests / 4094 passing / 8 failing
  asserts — all 8 in parallel test_world_assembly.gd (disjoint scope,
  not this slice; baseline before slice 179/4004/0, this slice +10 tests
  all passing); autotest PASS; headless run 180 PASS. Visual/device/
  BUILT NOT RUN. Gate 1A 0/2, Chapter 1 not ready, no publish.

## 2026-12-27 — FIX cycle D: audio wiring + journal capture + Q-12 bound
- Completed: normalized audio pack installed over `assets/audio/`
  (111/111 hash-verified vs audit MANIFEST; loops -18 LUFS/OGG q6,
  SFX tier peaks + de-click, close stem repaired — second half now
  -20.6 dB mean, was digital silence); `.import loop=true` x13;
  REGISTRY loop filenames corrected .wav->.ogg x13; all 111 files in
  cue map (68 previously unwired, telegraphs first: 4 enemy families
  x5, boss telegraph/slam/sweep/stagger/rise/defeat, death, repair,
  sanctuary, gate, dirt/ford/wood steps, close stem, 5 ambience);
  master limiter ceiling -1 dB, Ambience bus -5 dB, combat stem
  -6 dB layer, hum/pool -8 dB total, tier-1 priority duck -5 dB/0.7 s
  (telegraphs/player-hurt/death, stacks with dialogue -8 dB);
  main.gd call sites (enemy/boss telegraph+strike+hit+defeat, Elyra
  hurt/heavy/low-HP/death/dash/footsteps/form/repair/skid, sanctuary
  heal/secured/save, dialogue choice, journal open/close, Dawnbrand
  ready/unlock, pot pickup, road-ruins ambience). Wired-but-uncalled
  (no zone/mechanic yet, honest): rusher/shield/swarm families,
  aldenmere/interior ambience, corruption-pool/sanctuary-hum loops
  (single ambience channel), gate_resonance_denied, repair_start/
  denied, sanctuary menu open/close, blade_finisher, weakness/resist/
  shield_block/stagger_break, landing, level_up (ch1_close only).
- Journal visual capture internal PASS (real Blazium/Xvfb 1280x720,
  `.qc/journal.png`, seeded unlocks, panel readable/scrollable; NOT
  sent to Neonyne). Capture tool: `tools/capture_journal.gd`.
- Streaming Q-12 bounded honest: coordinator decision loop + delta
  mirror already in Main; added coordinator Autowork test. Still NO
  threaded load/free, seam hitch or device residency proof — Q-12
  device leg NOT RUN / FAIL stands for exit purposes.
- Validation: import PASS; Autowork 204 tests / 5027 passing asserts
  / 0 failing; autotest PASS. Listening verdict, phone speaker,
  device, BUILT/APK NOT RUN. No publish. Gate 1A/Ch1 unchanged.

## 2026-12-27 — Integrator final cycle (wiring fixes + full proof)
- Completed: Elyra 16-dir body + separate white-shard AnimatedSprite2D
  wired in `scripts/elyra.gd` (idle/walk/run/dash/attack/hurt x 16 dirs,
  foot pivot, hurt/iframe tint) — before this Elyra drew nothing in Main
  (legacy `elyra_atlas_16dir.png` absent). Enemy/boss candidate sprites
  (`enemy_remnant_soldier`, `boss_corrupted_remnant`), Nia/Maren/Alba
  static candidate bodies via CastCatalog (1-frame idle, honest),
  HUD + dialogue candidate portraits (`assets/ui/portraits/`, 256px),
  Dawnbrand LOCKED label clipping fixed. Tests updated/added
  (Elyra in-game wiring, cast catalogue, portrait overlay, HUD).
- Validation (Blazium 0.9.149.release): import PASS; Autowork 205 tests
  / 5038 passing asserts / 0 failing (34 orphans); autotest 32/32 PASS;
  world-check 39/39 PASS (manifest ids 685 day677/normal266/emissive272,
  placed 128, missing 0, hand lights 6, cells 1723, top_share 0.19);
  greybox 17/17 PASS; runtime 180 PASS. BUILT/APK NOT RUN this cycle;
  DEVICE NOT RUN; listening/playtest/independent QC NOT RUN.
- Assets: Ch.1 list 116/116 ids present in project (1155 PNGs incl.
  variants; ground339 buildings115 props145 vegetation116 cast85
  enemies27 vfx32 ui~252 elyra54); variations/out 120 PNGs not all
  integrated; 65 duplicate-content groups in project PNGs (mostly
  `_day` aliases) — dedupe ticket owed. All candidate; strictly-final 0.
- Visual (internal real-renderer Xvfb captures `.qc/integrator_final/`,
  inspected, NOT sent to Neonyne): village day/night, UI kit, journal
  (seeded 8, readable), Elyra/NPC/boss anchors. Defects: ground reads
  as large flat checker diamonds; black zigzag void east of Briarford;
  purple corruption in/near Briarford plaza (canon: never in plaza);
  corruption pools rectangular carpets; night thatch emissive blowout;
  greybox world labels visible and overlapping (Second Bowl points);
  main HUD plain dark plate vs navy/gold UI-kit candidate (kit not
  integrated); Elyra dark/small at spawn, animation transform-derived;
  NPCs static; boss label behind HUD at anchor framing.
- Review: integrator self-check only; independent QC owed (maker never
  self-QC). Gate 1A 0/2, Chapter 1 NOT ready, no publish/push/APK.
- Next: ground material/transition rework, plaza corruption removal,
  camera/void bounds, label cleanup, UI-kit integration decision,
  independent QC + full playthrough, device proof (Neonyne gate).

## 2026-12-27 — Studio tiles cycle (SpriteTerrain ground, all materials)
- SpriteTerrain v0.4.0 (MIT, Neonyne approved run) own tests PASS
  (ALL_V9_CORE_CLI_MCP_TESTS_PASSED, template blob47 PASS). CLI has
  no auto-seamless input mode; documented half-shift cosine feather
  implemented in builder script
  (your_files/ch1-assets/ground/sprite-terrain/build_sprite_terrain_tiles.py).
- Seamless detail now covers all 16 WestLayout materials in
  SEAMLESS_DETAIL (west_world.gd), sampled over macro field;
  west_macro_ground.png rebaked. Seam ratios ≤1.14 (rule ≤1.5),
  hash-check PASS, duplicate aliases removed from project.
- Level: plaza ellipse corruption-free by construction + ash
  ecotone buffer + lobed pools + east grass apron pinned in
  west_layout.gd validate_layout(); world prompt labels
  nearest-only in main.gd. 3 new Autowork tests.
- Validation: import PASS, autotest PASS, playthrough 52/52 PASS,
  world-check PASS (43/43 pre-removal; WORLD PASS after),
  Autowork 215 tests / 6110 asserts / 0 failing. Real-renderer
  captures .qc/tiles_cycle/ + .qc/tiles_cycle2/: checker diamonds
  largely gone, cobble/grass texture reads; flat tan/grey macro
  zones remain the main ground defect; Elyra v2 visible, right
  scale, shards separate but small. Placed world assets removed
  per Neonyne direction (concurrent), so cycle2 captures are
  ground-only by design.
- NOT RUN: device/FPS/touch, listening, Neonyne playtest/look
  verdict. Gate 1A 0/2, Chapter 1 NOT ready. No publish/push/APK.
- Next: macro zone value/texture unification, shard readability,
  NPC prompt arbiter, device proof on Neonyne go.

## 2026-12-28 — Cycle7: HUD overlap, authored ground/tree, leaks, diet, walk

- HUD: form label clipped/ellipsised + wider share + 13px (was
  spilling off plate), shard pips fit, touch cluster hidden in
  dialogue/service context (was peeking under dialogue box),
  CompactHud off-tree viewport guards.
- Ground/tree authored: Briarford ground is now a vertex-colour
  zone mesh (plaza stone, curved streets, ford water, orchard soil,
  battlefield ash, contact darkening; cull-disabled flat grid,
  sRGB vertex colours) replacing flat pale box + straight street
  slabs; greybox ground dressing hidden (duplicate-name fix:
  force_readable_name so PROTO_ prefixes match — mint proto cone
  trees/street segs were leaking through). Tree leaf/bark palette
  deepened once-only (RegionModels.author_tree_palette, Briarford
  + streamed regions).
- Exit leaks: playthrough/capture/perf tools free Main + drain
  frames; playthrough/capture/runtime logs show 0 leaked instances
  (cycle6 playthrough: 12 ObjectDB + 4 resources). Autowork harness
  exit leaks remain (test-framework orphans, not game exit).
- Duplicate shipped diet + residency target: dedupe_atlas.py
  generalised to all embedded GLB images (118 GLBs rewritten to
  canonical shared/ textures, 273 sidecars deleted, hash-verified,
  mipmaps on); cast bodies 512x640->256x320, Elyra HQ ceramic/cloak
  1024->512; unreferenced ui_*.png/ui atlas/duplicate panels
  export-excluded. Residency audit now counts GLB uri textures and
  checks target + duplicate waste: worst resident 74.90 -> 37.15
  MiB (target 64 PASS), all-shipped 131.10 -> 57.39 MiB, duplicate
  waste 33.66 -> 1.48 MiB (small icon/button convention dupes).
- Route collision walk: playthrough_ch1_3d.gd walks the full Ch1
  route with real Input + move_and_slide (spawn->ford->shrine->
  boss->Alba->Millow->ford->cart->Alba), stuck-escape sidestep,
  ford-lane crossing, max step 0.397 m (no teleports), PASS.
  Dialogue finish + boss kill still programmatic; HP topped per
  leg (route proof, not combat balance).
- Validation: import PASS; Autowork PASS (291 tests / 11054
  asserts / 0 failing this run); residency 13/13 PASS; perf worst
  culled 82/180 draws; capture .qc/cycle7/ 900x506 real renderer
  inspected (HUD fits, no touch overlap, ground zones + deep tree
  read). BUILT/DEVICE/listening NOT RUN. Gate 1A 0/2, Ch1 not
  ready, no publish.
