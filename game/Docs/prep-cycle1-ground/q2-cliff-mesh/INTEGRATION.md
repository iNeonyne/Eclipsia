# Q-2 cliff-mesh — coordinator integration steps (in order)

Maker pack, candidate only. No self-QC verdict. Gate 1A 0/2,
strictly-final 10, Q-2 remains FAIL/BLOCKED until independent
QC re-judges. Free only; no publish/spend/delete/canon/GitHub;
no screenshots to Neonyne (internal QC captures only).

## Pack contents

| File | What |
|---|---|
| `q2-cliff-mesh.patch` | Unified diff, exactly 3 live files (650 lines) |
| `patched/{GroundField,GreyboxLevelBuilder,GroundFieldSelfTests}.cs` | Full patched copies (patch result, byte-identical) |
| `DESIGN.md` | Geometry/UV/value, 256 PPU compliance+risk, sorting/foot-Y, collision, rollback |
| `DELTA-9-DISPOSITION.md` + `delta-9-disposition.json` | Per-file 9-delta disposition |
| `validate_q2_cliff_mesh.py` + `validation.log` | Static validator, 86 PASS at pack time |
| `MANIFEST.json` | Pack file hashes + live baseline hashes |

## Preconditions (fail closed)

1. Q-0 stamp + explicit tree-free confirmation on file
   (QC-VERDICT condition 1). Baseline snapshot alone is not enough.
2. Re-run the pack validator; it fails closed if any of the 3
   live target files or the 9 delta tiles drifted from the
   recorded baseline:
   `python3 Docs/prep-cycle1-ground/q2-cliff-mesh/validate_q2_cliff_mesh.py`
   Drift ⇒ rebase the patch / re-audit delta-9 first, do not force.
3. Fresh ground `--check` recorded (expect 217/9/0 or explain
   every delta): per `studio-prep/q2-ground-fix2/REPORT.md`.

## Apply

4. Back up the 3 target files, then from `~/workspace/Eclipsia`:
   `patch -p1 < Docs/prep-cycle1-ground/q2-cliff-mesh/q2-cliff-mesh.patch`
   (or copy `patched/*.cs` over the targets — validator proves
   both routes byte-identical). Files touched, nothing else:
   - `Assets/Data/GroundField.cs` — flag, plan fields, corrupted suppression
   - `Assets/Gameplay/GreyboxLevelBuilder.cs` — decal guard, segmented faces/coping
   - `Assets/Data/GroundFieldSelfTests.cs` — 10 new expectations
   Anchors: `GroundField.UseCliffMeshForCorrupted`,
   `plan.CliffMesh`, `BuildCorruptedCliffMesh`,
   `BuildCopingTrim`, `BuildLegacyCliffRuns`,
   `LastCorruptedCliffSegmentCount`, `[Q2-CLIFFMESH]` log.
5. Delta-9 manifest annotation (no PNG copies, no deletes):
   cobble 3 = canonical-live hashes (or adopt Q-2 bytes if
   coordinator chooses, `.meta` untouched); skirt/trim 6 =
   `superseded_by: q2-cliff-mesh`. Update
   `Docs/GROUND-FIX2-MANIFEST.json` + 226-manifest so one hash
   set is truth. Never `--adopt-q2-repaired` for the 6.

## Validation commands (coordinator/integrator runs; maker NOT RUN)

6. Compile in Unity (batchmode display route fixed first) +
   `GroundFieldSelfTests` + full self-test suites. New
   expectations must pass; grass skirt/trim names unchanged.
7. Build West, check the trigger log: `[Q2-CLIFFMESH] terrace
   terrace_corruption_ridge: N segments` with N > 0 and
   `LastCorruptedCliffSegmentCount` recorded. N = 0 ⇒ edge cells
   did not resolve corrupted; stop, that is a FAIL, not a pass.
8. Internal QC captures (not to Neonyne): corruption ridge
   S/W faces + SW corner + N/E coping, A/B via
   `GroundField.UseCliffMeshForCorrupted` false/true, phone
   size + grayscale, telegraph overlay. Score vs live-Q0 and
   Q-2 tiles; reviewer made none of fix2/Q-2/Q-0 ground.
9. Walk-test: hug every corrupted terrace edge/corner (clipping,
   invisible wall, actor-vs-face sorting in front/behind/above),
   drop off edge, stair climb unchanged. W1–W10 + T1–T10 per
   `ground-fix2-proof` plans.
10. Atlas repack (exclude the 6 retired tiles only after step 8
    QC), registry fix, validators, full truth gate (never
    `--fast`) on the frozen tree. Roadmap/doc 06 Q-2 row updated
    from the frozen hash audit (0/349 is stale).

## Rollback

- Instant: `GroundField.UseCliffMeshForCorrupted = false`
  (legacy skirt/trim + slope pieces return; also QC A/B).
- Full: reverse-apply patch / restore the 3 backups. No asset,
  scene, save or collision state is touched by this pack.

## NOT RUN list (≠ PASS — maker ran none of these)

Unity compile; self-tests in engine; in-engine captures/A-B;
walk-test W1–W10; telegraph T1–T10 (phone + grayscale);
atlas repack; registry/validators/truth gate on frozen tree;
composition metrics re-dump; device/POCO proof (Gate
1A-Production scope); independent re-review. Maker evidence is
static/offline only: `validation.log` (86 PASS: delta-9 hashes,
cobble visible-identity, patch applies + reproduces patched
copies, anchors, no collision files, brace balance, geometry
math, value prediction).
