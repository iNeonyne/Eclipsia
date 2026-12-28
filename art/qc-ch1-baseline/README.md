# Independent QC — Chapter 1 baseline (moving tree)

- **When:** 2026-12-28 04:41–04:43 UTC (07:41–07:43 Asia/Damascus). **Tree NOT frozen:**
  lanes editing during audit (`briarford_models.gd` 04:34, `test_cycle8_integrator.gd`
  04:37, `scripts/hd2d/facing16.gd` 04:39, `assets/characters/` 04:42 UTC); two other
  Blazium runs (Autowork + perf) were live concurrently, so QC did **not** launch a
  duplicate heavy run — evidence below is QC static inspection + Lane C harness logs
  (`studio/ch1-2h/lane-c/logs/`, 04:32–04:39 UTC) treated as maker/harness evidence,
  not QC-reproduced PASS. No game code/art edited. No publish/spend/GitHub/device claim.
- **Playbooks (finder first):** 58 QC, 27 QA/playtest, 41 asset pipeline, 30 art
  direction, 40 GDScript testing, 52 rendering/draws; role 11-test-qc.
  Criteria of record: doc06 §5 via `studio/GATE-MAP.md` (G1A-G 11 + G1A-P 7 = 18).
- **Locks given for this cycle vs tree:** iso ortho **9** / Elyra **256×384, 8-dir core,
  16 stretch, portrait v3, 12 white 2D crystals** / draws **≤150**. Tree today does
  **not** match most of these (see B1–B3) — that mismatch is the baseline finding.
- **Gate 1A: 0/2, 0/18 PASS. Chapter 1 NOT READY.** Device/touch/FPS/listening/
  fresh-player/Neonyne verdicts: **NOT RUN**.

## Evidence snapshot (bounded, dated)

| Check | Result | Bound |
|---|---|---|
| Import (Lane C 01) | PASS (clean scan, Hd2d classes registered) | harness log, unfrozen tree |
| Autowork (Lane C 02) | **FAIL: 356 tests, 19,092 passing asserts, 26 failing asserts** | incl. transient parse errors mid-edit (below) |
| Route walk spawn→shrine→boss→meal→Second Bowl (Lane C 03) | PASS, 34 beats, no-teleport max step 0.397 m | headless scripted walk, maker harness, pre-HD2D-wiring |
| Draws worst view (Lane C 05, Xvfb/llvmpipe) | renderer worst **135** (plaza 134, alba_door 135, spawn 114, ford 112) ≤150; static est. worst 118; all-resident (not worst view) 496 | landscape 1280×720, ortho 12, **without** HD2D Elyra/cast in main; not device FPS |
| Residency (Lane C 06) | NOT RUN at audit (log empty, still running) | — |
| Elyra capture inspected | `your_files/elyra-hd2d-8dir/briarford_hd2d_hero.png` (real renderer, ortho ~6 proof framing per QC-GATE) | not production ortho 9 / portrait |

Autowork 26 fails cluster: `test_main_integration` (briarford_models parse error
`_post_fold_surfaces()` not found at line 746 — **transient**: function now exists at
line 957, file edited 04:34 during the run), `test_world_models:73`,
`test_cycle7_integrator:46 ground_colour`, `test_cycle5_integrator:53/154`,
`test_cycle8_integrator:71` parse (`id` not declared — file since edited 04:37),
8× `assert_not_null` in `test_cycle4_integrator` NPC staging, 12× `assert_true`.
Verdict: suite is **red on a moving tree**; no count (296/291/356 drift) may be
quoted as green until a frozen-tree rerun. Save/load/respawn and 3-form combat have
tests in-suite but cannot be called PASS while the suite is red.

## Placeholder inventory — main route (spawn → ford → shrine → plaza/Alba)

1. **Elyra body in main = 3D HQ GLB** (`assets/models/elyra/elyra_hq.glb` via
   `player_proto.gd` DEFAULT_VISUAL_PATH, capsule fallback) + **3D shard rig**
   (`combat3d/shard_rig.gd`, 12 shards). The HD2D module
   (`scripts/hd2d/elyra_hd2d_controller.gd`, `crystal_field_2d.gd`, `facing16.gd`,
   landed 04:33–04:39) is **not referenced by `main_3d.gd`/`main.tscn`** — 2D Elyra
   and 12 white **2D** crystals are not the in-game body yet.
2. **Enemies = capsule protos** (`main_3d.gd:374` "Capsule protos until cast models
   land"; `Combat3DRemnantDummy` for ford frontline/boss + route guards).
3. **NPCs = procedural capsule/cone staging + Label3D nameplates**
   (`scripts/world/npc_staging.gd:7,76,131`) on the plaza route.
4. **Greybox scene still loaded** under models (`GREYBOX_PATH`, replaced prefixes
   hidden incl. `PROTO_Label*`; streets/plaza/ford/markers remain the layout source).
   Any prefix not in the hide-list leaks into the shipped view — needs a walked
   visual sweep, NOT RUN here.
5. **Ground** in hero capture reads as large flat checker diamonds; blob shadow
   under Elyra; flat macro ground/void at wide ortho (also on record in QC-GATE).
6. Ch2 proto quest + Ch3–12 enemy spawns wired in main (scope leak risk for Ch1
   slice; chapter-gated, unverified by play).

## Elyra identity / flatness (existing capture, QC-inspected)

Hero capture: white bob ✓, red eyes ✓, thin gold halo ✓, hood off ✓.
**FAIL items:** purple cloak **dominates** exterior/tails (canon: purple scarf/lining
only), white dress panel vs black armour dress, ear units barely read, 12 shards
read as **large flat white paper planes** (not faceted crystal, count not reliably
readable at a glance), Elyra oversized vs well/stall at proof framing, billboard
flatness vs 3D props (no painted-under joints; rectangle-masked parts per QC-GATE).
8-dir cells on disk are **640×1024** (`assets/characters/elyra_hd2d_8dir/*_full.png`),
not 256×384; no `elyra_hd2d_16dir/` in project (16-dir candidate exists only in
`your_files/elyra-16dir-candidate/`, idle/walk strips, unaudited, not integrated).
Portrait v3 = single pose, reference only (QC-GATE F1/F2/F4 FAIL). Identity/look
verdict remains Neonyne's; QC promotion count today: **0 final-candidate, 0 final**.

## Ranked findings

### Blockers
- **B1 — Lock mismatch: camera/viewport.** `CAMERA_ORTHO_SIZE := 12.0`
  (`main_3d.gd:65`), viewport **1280×720 landscape** expand (`project.godot:17-18`).
  Ortho 9 + portrait stretch not in tree; every readability/draw/HUD number above is
  at the old framing and must be re-measured after the change.
- **B2 — HD2D Elyra/crystals not wired into main** (inventory #1). Route walk PASS
  was walked by the 3D/capsule body, not the 2D MC. F5/F6/F8 cannot pass.
- **B3 — Autowork red (26 failing asserts) on unfrozen tree; suite-count drift
  unresolved.** No frozen-tree truth gate (TRUTH-01/Q-1) = no gate verdict quotable.
- **B4 — Placeholder-zero false on main route:** enemy capsules, NPC capsule staging
  + nameplates, greybox underlay (inventory #2–#4).
- **B5 — Elyra identity/flatness FAIL** at gameplay read (purple dominance, white
  panel, paper-plane shards, 640×1024 cells vs 256×384, 8-dir only in project).

### Major
- **M1 — Draws ≤150 only bounded-proven** (135 worst, llvmpipe, ortho 12 landscape,
  no HD2D cast/crystals, shadow = 32 of plaza 134). Ortho 9 sees less (helps) but
  portrait + 12 2D shards + cast billboards are unmeasured; all-resident 496 shows
  culling dependence. Re-measure worst view after B1/B2.
- **M2 — Save/load/respawn, 3 forms/skills/ult-floor:** code + tests exist, suite red
  + no fresh-save human playthrough ⇒ NOT RUN as gate evidence.
- **M3 — Collision/camera walk-test every prop, roof occlusion, touch layout/safe
  area/mirror:** NOT RUN (touch especially invalid until portrait lock lands).
- **M4 — Open-West proof (marker-off, POI cadence), Q-8/Q-9/Q-14:** NOT RUN / stale
  pins on record. **M5 — APK BUILT + install/smoke on current tree:** NOT RUN.

### Minor
- Leaked-instance/RID warnings at Autowork exit (253 ObjectDB instances); ALSA dummy
  audio in VM logs (expected headless, not a game defect); `fallback_collision=
  west_aldenmere_vista_73` in perf log; shrine white/blue clash + bright tufts +
  canopy blobs on record from town captures; HUD oversized at old framing (recheck
  at portrait).

## Gate 1A table (18 criteria — PASS/FAIL/NOT RUN)

| ID | Criterion | Verdict | Why (one line) |
|---|---|---|---|
| G1 | Fresh-save playthrough wake→boss→meal, any-order West | NOT RUN | scripted walk PASS only; no fresh human/any-order |
| G2 | Open-region proof, marker-off, POI p90 ≤45 s | NOT RUN | Q-8 unproven |
| G3 | Collision/camera walk-test every prop | NOT RUN | no walked sweep this cycle |
| G4 | Combat scope/telegraphs/ult floor/buffer | FAIL | 3 forms in code but suite red; phone readability NOT RUN; 2D-crystal forms unwired |
| G5 | Save/sanctuary suite | NOT RUN | tests exist, suite red, no frozen rerun |
| G6 | Truth ladder / Q-1 green frozen | FAIL | 26 failing asserts, moving tree, count drift |
| G7 | APK packaging BUILT + install/smoke | NOT RUN | no build this cycle |
| G8 | Touch layout/safe area/mirror | NOT RUN | portrait lock not in tree |
| G9 | Placeholder inventory + uncoached diary | FAIL | inventory done here (placeholders present); diary NOT RUN |
| G10 | Q-8 West-opening exit | NOT RUN | — |
| G11 | Q-14 corpus seeded + Q-9 Signature readable | FAIL | stale pins / unmeasured (on record) |
| G1A-P1 | Placeholder zero, shipped sets listed | FAIL | B4; final art 0 |
| G1A-P2 | Production audio listened (POCO) | NOT RUN | Neonyne gate |
| G1A-P3 | Readability, one cast family, phone size | NOT RUN | B5 flags; portrait/phone unproven |
| G1A-P4 | Device proof (thermal/FPS/streaming/touch) | NOT RUN | Neonyne gate |
| G1A-P5 | Q-9 final, Q-10/11/12/14 device legs | NOT RUN | — |
| G1A-P6 | Q-13 lower-tier or claim downgraded | BLOCKED | claim stays POCO-class-only (itself NOT RUN) |
| G1A-P7 | Neonyne POCO playtest verdict | NOT RUN | Neonyne gate |

**Total: 0 PASS / 6 FAIL / 11 NOT RUN / 1 BLOCKED. Gate 1A 0/2. Chapter 1 not ready.**

## What closes this baseline (owners = integrator/lanes, QC re-runs)

1. Land B1 (ortho 9 + portrait) and B2 (HD2D Elyra 8-dir core wired, 12 2D crystals)
   in main, then **freeze tree**, rerun import/Autowork/walk/perf/residency in one
   harness; QC reproduces numbers before any PASS is quoted.
2. Fix/retire the 26 failing asserts (separate transient mid-edit parse errors from
   real cycle4/5/7 failures); explain suite-count drift.
3. Replace or hide route placeholders (enemy/NPC capsules, nameplates, greybox
   leaks) or list them as declared slice limits — placeholder-zero stays FAIL until then.
4. Elyra F1 pass at ortho 9 portrait: purple lining-only, black armour dress, ear
   units, faceted countable 12 shards, 256×384 cells; capture set for Neonyne look verdict.
5. Device/playtest/listening/APK remain Neonyne-gated NOT RUN — print next to any
   promotion label.
