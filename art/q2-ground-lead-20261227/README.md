# Q-2 GROUND MAKER/INTEGRATOR — lead prep pack (2026-12-27)

Skills read first: eclipsia-autonomous-studio, eclipsia_game_dev,
level_design + ground-terrain-design.md, game_making_workflow.
Spec: `~/workspace/your_files/q2-ground-20261227/INTEGRATION-SPEC.md`
(226 integrate / 129 superseded, hashes verified, 9 repairs).
Chapter 1 open world canon §30. Ground: **candidate, 0 sets final,
Gate 1A not passed, Chapter 1 not done.** No publish/APK/spend/delete/
canon. Screenshots to Neonyne OFF; internal captures only after freeze.

## Verdict of this prep run

- Integration into live tree: **BLOCKED** (no Q-0 frozen stamp; tree
  still moving — see STAMP-CHECK.md). Nothing in `~/workspace/Eclipsia`
  was edited by this agent; all checks were read-only.
- Prep pack: **PASS** (script check-mode run, see below).
- Validators / self-tests / captures / walk / telegraph / device:
  **NOT RUN** (would be invalid on an unfrozen tree owned by Q-0/Q-1;
  NOT RUN ≠ PASS).

## What Q-0/Q-1 already landed (read-only verified 03:21Z)

- `Eclipsia/Docs/GROUND-FIX2-MANIFEST.json`: candidate, integrated_count
  220, superseded 129 label-only, transitions regenerated 154 +
  value-transformed 139 + new pairs 208, atlas packable contract
  sprites 921 (pool decals + Pieces excluded with reasons).
- Hash reconciliation vs Q-2 226-manifest: **sources 226/226 OK;
  destinations 217 match, 9 differ, 0 missing, 0 missing .meta.**
  The 9 = 3 `decal_cobble_frame_breaker_{a,b,c}` (Q-0 diamond-clipped
  its own way) + 6 `skirt/trim_corrupted_*` (Q-0 regenerated its own).
  Adopting Q-2's repaired 9 over Q-0's versions is an independent-QC /
  coordinator decision — the script skips them by default.
- `ground-fix2-integration/captures/` empty; `unity-atlas.log` ends at
  display failure (`cannot open display`) — atlas repack NOT proven.
- Live code hooks already moving: GroundField.cs / GroundFieldSelfTests.cs
  (TuftHabitat, frame-breaker tests present), GreyboxLevelBuilder.cs,
  GroundOverhaulScreenshot.cs, Tools/run_gate.py + run_validators.py
  (edited 03:20:58Z, during this prep — tree unfrozen).

## Files in this pack

| File | Purpose |
|---|---|
| `STAMP-CHECK.md` | Frozen-stamp evidence (absent) + exact re-check |
| `integrate_q2_ground.py` | Exact integration/reconcile script; dry-run default, fail-closed apply, backup + rollback |
| `COMMANDS.md` | Exact command sequence once stamped + tree free |
| `TRANSITIONS-REGEN-PLAN.md` | Transition regen order, pairs, completeness checks |
| `WALK-TELEGRAPH-PROOF-PLAN.md` | W1–W10 + T1–T10 + 23 recaptures, pass/fail, sidecars |
| `ROLLBACK.md` | Rollback routes (script backup, snapshot-before, manifest) |

## Script proof (ran, read-only)

```
$ python3 integrate_q2_ground.py --check
sources_bad=0 dest_match=217 dest_diff=9 dest_missing=0 meta_missing=0 superseded_label_only=129
CHECK ONLY (read-only). No files written.   exit 0
$ python3 integrate_q2_ground.py --apply   # no stamp
BLOCKED: no Q-0 frozen stamp file; refusing to edit live tree   exit 3
```

## Remaining integrator hooks (from spec §3, unchanged)

Pool builder quad + delete flat wash diamonds; AO suppression;
composition warp + recipes in TileKeyFor/ComposeMaterial + metrics
re-dump + recorded gate-revision decision; water/foam anim hook
(160 ms, `hash(gx,gy)%4`, a-variant) or explicit static fallback;
piece placement (bridge/ford/millrace/shrine/headland/scar/market/
well, slopes sorting/collision); shrine append-only decision;
TuftHabitat deny-list (no tufts marble/paving/water/corrupted);
masked transform over ALL marble/dirt/rock `trans_*` stems;
atlas repack measured; compile; freeze; proof; independent QC.
Open: t-axis water flow set (new art ticket, never flip directional
flow), corrupted skirt/trim accept-or-cliff-mesh-fallback.
