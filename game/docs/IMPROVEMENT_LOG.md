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
