# TRUTH-01 — senses proof packet (Lane 1/6, Studio Production)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Maker proof only; independent QC owed. Chapter 1 NOT ready, Gate 1A 0/2.
Playbooks: 39 §19 (B-pilot senses/frozen proof), 52 (worst-view),
57 (headless ladder), 27 (QA). Read-only on game/studio; this file only.

## Tree identity / drift (39 §19.3.7: drift invalidates frozen proof)

- Window: 2026-12-28 03:33–03:44 UTC (06:33–06:44 Asia/Damascus).
  Engine: Blazium v0.9.149.release (4.8.dev.blazium).60a2daaec.
- Start hashes: project.godot `c9219f58…`, scenes/main.tscn
  `1ab3fe0f…`, scripts/main_3d.gd `4a53f7ae…`; counts
  scripts+scenes+tests=278 files, assets=5,254, tree 493M.
- **DRIFT CONFIRMED — tree was NOT frozen.** Other lanes edited
  throughout: perf_budget.gd 03:32:59 (seconds pre-start) and again
  03:40:15, perf_worst_view.gd 03:37:15, main_3d.gd 03:42:31
  (hash `4a53f7ae…` → `b4a966c9…`), briarford_models.gd /
  region_models.gd / authored_dressing.gd 03:43:42; file count
  278 → 281. project.godot/main.tscn hashes unchanged.
- Consequence: every rung below ran on a *different* tree state.
  Numbers are a moving-tree snapshot, **not** a frozen-tree proof.
  Failures may be mid-edit states of other lanes; not chased here.

## Verdicts

| Check | Verdict | Numbers |
|---|---|---|
| Headless import (`--import`) | PASS | exit 0, 0 ERROR / 0 WARNING |
| Runtime boot (`--quit-after 180`) | PASS | exit 0, 0 ERROR / 0 WARNING |
| Autowork suite (`--aw-dir=res://tests/gdscript`) | **FAIL** | 309 tests, 12,195 passing asserts, **5 failing asserts** (below) |
| Ch1 playthrough, walked no-teleport | **FAIL** | 34/35 checks PASS; `walk_to_shrine` FAIL (stuck at (-3.78,0,-4.85), target (-9.2,0,-8.2)); max_step 0.397 m < 0.5 PASS; 0 ERROR/WARNING |
| Perf worst-view (Xvfb llvmpipe renderer, 1280×720) | **FAIL** | worst plaza **338 draws** / 171,225 prims vs budget 150 (script) and 180 (LEDGER); spawn 304, alba_door 331, ford 199. Plaza split: shadow 124, UI 65, 3D-main 149. Static culled worst 319 (plaza), all-resident 639 draws / 323,312 tris |
| Residency audit (`residency_audit.py`) | **FAIL** (11/13) | worst resident 51.77 MiB (always 30.52 + briarford 13.00 + west_ch1 8.25) PASS vs 64 target / 80 hard; FAIL `model_mipmaps_on` (1/783 unmipmapped), FAIL `duplicate_shipped_waste_le_2mib` (94 dup groups, 273.41 MiB waste; all_shipped 325.83 MiB) |
| Log scan | **FAIL** (leaks) | Autowork exit: 249 ObjectDB instances leaked, 50 leaked-instance-dependency warnings, RID leaks (18 body/7 area/25 shape/50 material/50 mesh/50 instance); 0 script/parse errors anywhere. Import/runtime/playthrough logs clean. Perf log: 1 ERROR (audio ERR_CANT_OPEN, Xvfb), 2 WARNING (vsync/audio fallback) |
| Capture contact sheet | NOT RUN | tree drifting + packet already FAIL; capture on a moving tree proves nothing |
| APK BUILT | NOT RUN | not requested this lane (no --with-apk) |
| Device/FPS/touch/thermal, listening, fresh-player, Neonyne verdict | NOT RUN | unchanged; no device claims made |

Proof ladder overall: **FAIL** (STATIC FAIL, IMPORTED PASS,
AUTOTEST FAIL, RUNTIME PASS, BUILT/DEVICE NOT RUN).

## Failing asserts (Autowork, 5)

1. `test_systems_perf_budget::test_audit_counts_scene` — assert_eq
   expected 2, got 3.
2. `test_cycle3_integrator::test_region_ground_tiles_merged` —
   assert_true (ch2 merged 80→78).
3. `test_cycle5_integrator::test_plaza_draw_calls_within_budget` —
   "plaza draws 191" + assert_true (Briarford merged 127→339).
4. `test_slice_ui_lane6::test_hidden_cluster_ignores_title_taps` —
   "visible cluster must fire".

## Drift vs prior records (LEDGER/CURRENT)

- Autowork: cycle6 QC 296/11,124 PASS; cycle7 maker 291/11,054;
  now 309/12,195 with 5 failing — suite still growing/moving,
  296-vs-291 question superseded, not resolved.
- Draws: cycle6 culled plaza 164/180 PASS; cycle7 maker worst 82;
  now renderer plaza 338, static 319, test-internal 191 — three
  different numbers on three tree states; budget itself disagrees
  (150 in perf script vs 180 in LEDGER) — owner to reconcile.
- Residency: cycle6 74.9 MiB; cycle7 maker 37.15; now 51.77 MiB
  worst-resident (new streaming-aware accounting + new duplicate-
  waste check). Not comparable 1:1; duplicate waste 273.41 MiB is
  the new headline defect.
- Playthrough: cycle7 maker no-teleport PASS; now walk_to_shrine
  stuck (collision/dressing edits in flight during window are a
  plausible cause — unproven, needs frozen rerun).

## Blockers / next ticket

1. **TRUTH-02 (next): frozen-tree rerun** — coordinator declares an
   integration window, lanes stop editing shared surfaces, rerun
   ladder + playthrough + perf on one hash; only that packet can
   PASS/FAIL the gate. VB2/VB3 stay NOT RUN until then.
2. Perf owner: plaza 338 draws (shadow 124 + UI 65 are the named
   cost owners; merged instances 127→339) + reconcile 150-vs-180
   budget in BOUNDARIES.
3. Asset owner: duplicate shipped textures 94 groups / 273.41 MiB
   waste; 1 unmipmapped model texture.
4. Route owner: walk_to_shrine stuck point (-3.78,-4.85) collision
   check on frozen tree.
5. Leak owner: Autowork exit leaks (249 ObjectDB) — pre-existing
   cycle6 note, still open.
