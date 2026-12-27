# Q-2 cliff-mesh — INDEPENDENT QC verdict, cycle 1 (2026-12-27)

Reviewer made none of fix-2/Q-2/Q-0 ground and did not make this
pack (maker never self-QC). Live tree read-only; this file is the
only write. No integration/publish/delete/GitHub; no screenshots
to Neonyne. Skills read: `level_design`,
`eclipsia-autonomous-studio`; roadmap Q-2 row + prior
`studio-prep/q2-ground-fix2/{REPORT,QC-VERDICT}.md` read.

## Overall: **PASS-for-integration (with conditions below)**

This is **not** final, **not** a Q-2 pass, and promotes nothing.
Board truth unchanged: **Q-2 FAIL/BLOCKED, 217/226 hash-exact,
skirt/trim FAIL-final both versions, cliff-mesh studio-chosen,
Gate 1A 0/2, strictly-final 10, 0 ground sets final.** The pack
may be integrated as a candidate once the prior QC conditions
(Q-0 stamp + explicit tree-free confirmation, fresh `--check`)
and the conditions in §4 hold; Q-2 exit is re-judged only after
the NOT RUN proof in §5. NOT RUN ≠ PASS throughout.

## 1. Independently re-run evidence (this run)

| Check | Result |
|---|---|
| Validator re-run `validate_q2_cliff_mesh.py` | Exit 0, **86 PASS**, output byte-identical to `validation.log` |
| Live baseline drift (3 target files) | **No drift**: live sha256 = MANIFEST baseline exactly (`GroundField.cs 19a8b242…`, `GreyboxLevelBuilder.cs 41cf6ac6…`, `GroundFieldSelfTests.cs d2029c65…`) |
| Patch in `/tmp` on pristine live copies | `patch -p1 --dry-run` clean, apply clean, all 3 results `cmp`-identical to `patched/*.cs`, no `.rej`/`.orig` |
| Patch scope | Exactly 3 files, 650 lines; no collision/HeightField/IsoMath file; no `Collider` string in patch |
| MANIFEST.json pack hashes | All 10 listed files re-hash to the recorded values |
| Delta-9 disposition | Validator re-hashed all 9 (prep + snapshot + live-unchanged + `.meta`); QC spot-checks (cobble a/b, trim_ne) match `delta-9-manifest.json`; cobble 0 visible-pixel diffs re-measured; disposition (canonise live cobble bytes or adopt Q-2 per prior QC cond. 3; 6 skirt/trim superseded, never `--adopt-q2-repaired`, no delete, atlas exclusion only after mesh QC) is sound and consistent with prior QC |
| Anchors vs live | `UseCliffMeshForCorrupted` single definition, builder reads it (no second copy); mask bits verified against `IsoTileSpec` (N=1<<0, E=1<<2, S=1<<4=16, W=1<<6; loop is cardinal-only `i += 2`, so no diagonal-only suppression hole); `sampler` is in scope at the `BuildTerraceHead` call site and is the same sampler whose `Material`/`Band` feed `GroundField.Resolve`, so plan suppression and builder mesh cannot diverge on material/band source |
| Geometry math | Lift 0.85 verified in `ElyraMetrics.HeightBandLift`/`IsoMath.GroundToRender`; drop-1 face 0.85u, cell render width √1.25≈1.118u, SW corner vertex shared exactly, drop-2 = 1.70u; UV `edgeLen*0.5` / `drop*0.8` and bottom colour ×0.52 match legacy `CliffMesh` line-for-line (incl. winding 0,1,2/0,2,3); segment endpoints clamp to authored rect; ridge terrace is integer rect (-62,52,10×10,band 1) so clamping is exact there |
| Sorting | Face/coping orders verified in code: face `order-2`, coping `order+3`, tiles +1, decals +2 — unchanged contract, one merged mesh per terrace face (same single-order limitation as legacy whole-edge face; per-cell foot-Y contingency correctly deferred to walk-test evidence) |
| Collision | Zero change verified: no collider/HeightField/band/rect edit; drawn edge = authored rect edge (exceptions: finding 6) |
| 256 PPU / pure-2D | Honest: geometry carrier reusing existing `CliffMaterial` (Sprites/Default + `cliff_strata_hd` 256×256, Point/Repeat verified in `ProductionArt.CliffTexture`, texture alpha fully opaque re-measured); ~114 px/render-unit horizontal density arithmetic checks (256px / 2u / 1.118); labelled candidate-never-final with a proper Phase-2 256 PPU authored-texture spec. No new shader/material/art pipeline |
| Mesh ownership | `EmitCliffMesh` tracks owned mesh + owner component, matching the legacy overflow pattern; no cache leak introduced |
| Rollback | Flag restores skirt/trim names, slope pieces and legacy Diamonds (all three paths check the one flag); full revert = reverse patch, 3 files, no asset/scene/save state. Caveat: finding 8 |

## 2. Double-face / coping / slope-skip hunt

- **Front double-face: none found.** Corrupted S/W cells are
  skipped by slope pieces (incl. SW corner cell, whose corner
  sprite would cover both faces) and by legacy runs; mesh is
  the only face. Non-corrupted cells keep pieces/legacy runs.
- **N/E coping:** legacy Diamonds replaced only where a back-edge
  cell is corrupted *with* a drop; otherwise whole-edge legacy
  Diamonds byte-identical in geometry/colour/order. Segmented
  legacy runs elsewhere are geometry-identical, more nodes.
- **Slope skip is material-only (no drop check)** — see finding 5.

## 3. Numbered findings (none blocking integration; 1–4 are
## integration conditions, 5–10 fix-or-record)

1. **Trigger threshold too weak (condition).** INTEGRATION step 7
   accepts segment count N > 0. For the ridge (10 S + 10 W cells)
   N=1 would "pass" while 19 edge cells resolved non-corrupted.
   Integrator must record the expected N from edge-cell material
   truth and explain every missing segment, not just N > 0.
2. **Segment counter not reset by the build (condition).**
   `LastCorruptedCliffSegmentCount` accumulates; only
   `ResetGroundStats` clears it and `BeginCellVisuals` never
   calls it (only the screenshot tool does). Step 7 must call
   `ResetGroundStats` before the measured build (or record a
   before/after delta), else the count can include prior
   builds/cells and prove nothing.
3. **Manifest annotation order (condition).** INTEGRATION step 5
   annotates the 6 tiles `superseded_by` *before* compile/
   captures/walk (steps 6–9). If mesh QC then fails, manifests
   claim superseded while rollback A/B still needs the tiles.
   Either move annotation after step 8, or record it as
   provisional/reversible in the same commit.
4. **Apply hygiene (condition).** Step 4 names no backup
   location, no post-apply hash check against `patched/*.cs`,
   no `.rej` check, and the copy-`patched/` route bypasses patch
   context. Integrator: back up to a named path, apply via
   patch (not copy), verify 3 post-apply hashes =
   `patched/` hashes in MANIFEST, confirm no rejects.
   Preconditions (Q-0 stamp + tree-free, validator fail-closed
   on drift, fresh `--check` 217/9/0) are otherwise complete
   and correctly fail-closed.
5. **No-drop front edge loses its face, undocumented.**
   Slope/legacy skip checks material only; mesh then skips
   drop ≤ 0. A corrupted front cell against same/higher ground
   gets *no* face where slope art drew one. Geometrically
   defensible (no elevation break) and inconsistent with the
   back edge (no-drop corrupted keeps legacy Diamond), but
   DESIGN claims only "no two faces" and never states this
   removal. Record it; walk-test must hug a no-drop corrupted
   edge if one exists in West.
6. **Drawn ≠ blocking at the stair mouth (inherited).** Mesh
   (like slope pieces before it) draws a face across the
   corruption-ridge stair frontage (stair rect x −58…−55.6 at
   y=52; `Band()` ignores stairs, so drop=1). The face says
   "blocked" where the route climbs. Not introduced by this
   pack, but DESIGN's "drawn boundary == blocking boundary"
   is overstated until the walk-test/capture scores the stair
   mouth specifically.
7. **Coping corner/UV defects (minor, visual).** NE corner:
   N and E coping quads overlap the 0.28² corner square in one
   mesh (same colour/alpha-1, so no darkening; E pattern wins
   deterministically — a seam, not a hole; legacy Diamonds
   overlapped too). Coping UV resets per cell (strata seam
   every cell, unlike the front face's accumulated u), and the
   E strip maps its long axis to v=0.28, so strata density is
   anisotropic vs the N strip. Score in captures; fix is
   bounded (accumulate u, swap E-strip UV axes, trim corner).
8. **Rollback is not "instant" at runtime.** The flag is a
   static bool with no debug UI; toggling needs a code edit +
   rebuild (or cell rebuild in editor). A/B captures (step 8)
   must state how each side was produced. Also the self-test
   flips the flag without try/finally — a throw mid-test
   leaves it false for later suites.
9. **Claim inaccuracies (docs).** (a) "10 new expectations" —
   actually **9** (88 vs 79 `Expect` lines). (b) "+1 draw call
   per corrupted terrace" — coping adds a second mesh, and
   segmented legacy Diamond runs can add several more nodes on
   mixed edges. (c) Code comment value "~lum 38/48" vs
   validator 36.6/46.4. (d) Value prediction ignores the
   ×0.52 bottom-vertex alpha (0.52) blending with ground
   behind — top-edge prediction stands, bottom will read
   lighter/different; QC measures in-engine. (e) "Fractional
   terraces keep exact edges" — geometry clamps, but material
   is sampled from the floor cell whose centre may sit outside
   a fractional rect (e.g. vista shelf y=52.6, veywatch
   x=54.5); exact only for integer rects like the ridge.
10. **Validator evidence hygiene.** (a) Baseline PASS lines
    print the failure detail ("live file drifted…") even on
    PASS — misleading log, though exit code and hashes are
    correct. (b) If PIL is missing, pixel/value checks warn
    but RESULT still PASSes — a NOT RUN check must downgrade
    the result. (c) Anchor checks are substring presence and
    geometry/tints are re-derived constants in Python, not
    read from the C# — they prove the pack is self-consistent,
    not that the C# compiles or behaves. That is exactly why
    §5 remains NOT RUN.

## 4. Conditions for integration (all, in order, fail closed)

1. Prior QC conditions 1–2: Q-0 stamp + explicit tree-free
   confirmation on file; fresh ground `--check` recorded
   (expect 217/9/0 or explain every delta).
2. Re-run pack validator immediately before applying; any
   drift ⇒ rebase/re-audit, do not force (validator already
   fails closed on the 3 baseline hashes + delta-9).
3. Apply per finding 4 (named backup, patch route, post-apply
   hashes, no rejects); delta-9 annotation per finding 3;
   cobble canonical-hash decision recorded (one hash truth).
4. Compile + self-tests; segment evidence per findings 1–2
   (reset first, expected N explained per missing segment;
   N=0 or unexplained shortfall = FAIL, stop).
5. Internal QC captures + walk/telegraph proof (§5) scored by
   a reviewer who made none of fix-2/Q-2/Q-0 ground, incl.
   stair mouth (finding 6), NE coping corner (7), no-drop
   edge if present (5), A/B flag sides labelled (8).
6. Only after 5: atlas repack excluding the 6, registry fix,
   full truth gate (never `--fast`) on frozen tree, roadmap/
   doc 06 Q-2 row updated from frozen hash audit.

## 5. NOT RUN (≠ PASS — none of these ran in this QC)

Unity compile; `GroundFieldSelfTests` + full self-test suites
in engine; in-engine build of West / segment log; internal QC
captures + A/B (phone size + grayscale); walk-test W1–W10
(clipping, invisible wall, actor-vs-face sorting
front/behind/above, drop-off, stair climb); telegraph T1–T10
over the new face/top (Q-3 shape≠strike remains FAIL-final
independently); atlas repack; registry/validators/truth gate
on frozen tree; composition metrics re-dump; device/POCO
proof (Gate 1A-Production scope); independent re-review of
the full Q-2 rubric. This QC is static/offline only:
validator re-run, patch reproduction, hash audits, code read.

**Bottom line:** pack is honest, self-consistent, correctly
scoped to the FAIL defect class, and safe to integrate as a
candidate under §4. Q-2 remains **FAIL/BLOCKED** until the
§5 proof passes independent re-review; nothing here is final.
