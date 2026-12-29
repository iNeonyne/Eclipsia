# Cycle 5 Lane 4 — ART/MAP/DOCS maker (candidate only)

Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0, nothing
100% done. No publish/spend/delete. No Cainos raw redistribution:
repo proofs below use own/generated candidate art only. Shot 05
recapture contains local store art and lives outside the repo:
`~/workspace/your_files/cycle5-lane4-art-map-docs_DO-NOT-COMMIT/`
**DO-NOT-COMMIT.** Independent QC, user look verdict, device/FPS/
touch, fresh-player playtest, listening: **NOT RUN / OWED.**

## Numbered proof (game size, 1280x720)
1. `01_pixel_snapper_pipeline_game-size.png` — Elyra variant 3:
   Snapper cleanup -> Unfaker palette-lock only -> manual cleanup.
2. `02_scale_tier_options_game-size.png` — env vs 150px Elyra.
3. `03_map_plan_into_town_vignette_1280x720.png` — map plan in town.
4. `elyra_variant3_snapper_unfaker_cleaned_native_candidate.png`
   (123x253 padded) + `elyra_variant3_game150_candidate.png`
   (80x160, feet anchor y=155, centre x=40). Candidates, not final.
5. Shot 05 recapture (private, DO-NOT-COMMIT, see below).

## 1 Pixel Snapper pipeline — PASS (maker check, QC owed)
Free CLI `~/workspace/tools/pixel-snapper` (MIT). Order enforced:
Snapper auto 32 colours (**no `--palette` — Snapper palette mode
FAIL**, collapsed 32->15/dulled eyes+gold in compare) -> Unfaker
`quantize --palette work/palette_lock.txt` only (32-colour lock from
manual-cleaned candidate; result uses 24 of them) -> manual cleanup
(binary alpha, zero transparent RGB: 10,894 -> 0, 1 isolated px
removed, pad/anchor). Metrics: `work/pipeline_qc.json`,
reproduce `work/build_cycle5_lane4.py`.
1px outline check 48/64/96/150: native downscale alone edge-dark
56.9/63.8/65.0/69.0% = outline breaks (FAIL); outline-fix at each
size = 100% edge-dark. Game150 candidate ships the fix; 48px
outline-fix is proportionally heavy — user/QC look owed.

## 2 Map plan into town — PASS plan/vignette, integration NOT RUN
Spine crater->sanctuary->gate->Remnant->west road->Briarford ford
->market->Alba's Hearth, branches rejoin, soft borders only (0
hard), river NW->ford at West Entry->south orchard->SE, ford core
crossing + stepping-stone loop + east broken-bridge vista,
picturesque districts 1-8, landmark at every decision, loops A/B/C.
Data + BFS spine-connected check: `town_map_plan.json`.
Defects/gaps (not hidden): town scene river is only a south ford
strip (west river not continuous); crater/sanctuary/gate/Remnant
are not yet spine geography in the town scene — gate/Remnant are
east staging after town, plan puts them before Briarford. That
geography order needs a user/director ruling before in-engine
rebuild. Walk/collision/Y-sort for vignette: NOT RUN.

## 3 Cycle4 docs defects fixed — PASS (maker check)
- D-1 SVG: `region-reference.svg` unescaped `&` x2 -> `&amp;`,
  XML parse PASS.
- D-2/D-3 overrides: 9 byte-identical `ECLIPSIA-OVERRIDE.md`
  replaced with skill-specific locks + gap-audit justification
  (accessibility-l10n, design-loop, economy, license-auditor,
  godot-code-review, inventory, particles-vfx, responsive-ui,
  tween-animation), in both `~/workspace/custom-skills/` and
  `studio/skills/` mirrors; all 9 md5 now distinct.

## 4 Shot 05 recapture — PASS (maker check)
`arena-blazium/maps/briarford_cainos_proof.gd` story shot only
(no combat/music/VFX code touched): player moved SW so
"Gate open — quiet" marker is unoccluded, candidate Remnant
sprite (char-fix, proof staging only, not integrated art) visible
at arena, grey debug circle hidden (modulate only, dummy logic
unchanged), debug status id hidden. Recaptured 1280x720 to the
private DO-NOT-COMMIT folder above. Minor defect remains: lone
gate post pillar reads stray; toast had faded by capture frame.
Test rerun: `test_cycle4_integration.gd` PASS (16 checks, exit 0).

## 5 Scale tier — FAIL unresolved, USER RULING OWED
Gate 96 / stall 80 / lamp 64 / shrine 80 / tree 112px are all
shorter than 150px Elyra. Options proofed in 02: A 48px Cainos
tier (breaks 150 lock), B redraw env native at 150-tier targets
(gate 240, stall 190, lamp 180, shrine 192, tree 288; 1px
outline, redraw cost — maker recommendation), C x2 nearest
upscale (2px pixels, density mismatch FAIL), D Elyra 96 + x1.5
(mixels FAIL). **Not resolved, not claimed resolved.**

## NOT RUN / owed
Independent QC, user look + scale-tier + gate-geography rulings,
device/FPS/touch/thermal, playtest, listening, in-engine map
integration, 8-dir/animation for cleaned Elyra, Gate 1A (0/18).
