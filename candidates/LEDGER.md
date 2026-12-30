# Candidates Ledger — M2 packs (Lane 2 + 2b + 2c integration, 2026-12-30 Asia/Damascus)

**Candidate != done. Final art: 0. Chapter 1 NOT READY. Slice Proof NOT PASSED (only gate; Gate 1A deleted owner 2026-12-30).**
Every pack below is candidate only: maker QC is M2's own claim (maker != QC),
independent QC is PENDING except the FAILs recorded in the table/notes below
(daynight1, elyrawalk1, ch1shrine1, briarbridge2, elyrakey2, briarstreet2,
briarslice1), in-engine is NOT RUN, and the user look verdict is PENDING. Nothing here is 100% done, integrated
into `game3d/`, or approved for promotion until independent QC + in-engine
proof + user verdict all land.

## How these were staged

- Source: M2 shared packs (`m2<pack>.zip`), extracted to `candidates/m2/<pack>/`
  (new top-level `candidates/` — repo had no candidates dir; `game3d/`, `story/`,
  `studio/` skeleton untouched).
- Kept per pack: GLBs, source `.py`, proof/preview PNGs, `MANIFEST.md`,
  `anchors/stats/scene_placements.json`. The `.zip` itself was NOT copied:
  extracted contents suffice, stay diffable/inspectable, and `*.zip` is an LFS
  type in `.gitattributes` (LFS budget previously exceeded — no LFS pointers added).
- Nothing had to be stripped: all 72 packs contained only
  `.glb/.png/.py/.md/.json` (no `__MACOSX`, `.DS_Store`, Unity, raw store art,
  secrets/keystores). Zip integrity (`testzip`) clean for all 72; Lane 2c
  GLB headers/lengths verified for all 160 new GLBs.
- Size: 72 packs, 2,715 files, 2,135 GLBs, 264.42 MB extracted
  (49.04 MB as source zips). Largest single file 2.53 MB
  (`briarstableyard1/yard_ground.glb`), largest pack `ch1mobwalk1` 14.67 MB —
  **no file >10 MB, no pack >50 MB, no LFS flags.**
  Lane 2c batch (5 packs, first rows): 200 files, 160 GLBs, 41.46 MB
  extracted (6.36 MB as source zips), largest new file
  `briarstableyard1/yard_ground.glb` 2.53 MB — no file >10 MB.
  (Lane 2b batch: 9 packs, 387 files, 314 GLBs, 26.38 MB extracted.)
- Cross-pack duplicates kept deliberately (620 extra copies / 29.18 MB by
  SHA-256 recount, e.g. reused ground/house GLBs; Lane 2c batch adds none —
  no exact duplicates vs existing packs or within the batch) so each pack
  stays standalone-verifiable against its manifest; git stores identical
  blobs once (235.24 MB unique extracted content).
- Not staged/committed/pushed by Lane 2/2b/2c — hourly GitHub upload cron owns that.
  `.github/workflows/studio-workflow.yml` untouched (pre-existing local change).

## Packs

| Pack | Maker | Claimed QC | Independent QC | Status | In-engine | User verdict | GLBs | Size | Path |
|---|---|---|---|---|---|---|---:|---:|---|
| elyraattack1 | M2 | 75.0 (45/60 maker-QC) | PENDING | candidate | NOT RUN | PENDING | 21 | 7.73 MB | `candidates/m2/elyraattack1/` |
| briarnightmarket1 | M2 | 75.0 (45/60 maker-QC) | PENDING | candidate | NOT RUN | PENDING | 22 | 5.94 MB | `candidates/m2/briarnightmarket1/` |
| ch1mobwalk1 | M2 | 75.0 (45/60 maker-QC) | PENDING | candidate | NOT RUN | PENDING | 72 | 14.67 MB | `candidates/m2/ch1mobwalk1/` |
| briarstableyard1 | M2 | 75.0 (45/60 maker-QC) | PENDING | candidate | NOT RUN | PENDING | 33 | 7.40 MB | `candidates/m2/briarstableyard1/` |
| briaralley1 | M2 | 75.0 (45/60 maker-QC) | PENDING | candidate | NOT RUN | PENDING | 12 | 5.72 MB | `candidates/m2/briaralley1/` |
| briarsmithy2 | M2 | 75.0 (45/60 maker-QC) | PENDING | candidate | NOT RUN | PENDING | 16 | 1.84 MB | `candidates/m2/briarsmithy2/` |
| daynight1 | M2 | 75.0 (45/60 maker-QC) | **FAIL 63 (style 60)** | candidate — **FIX-PENDING: ground grid defect, daynight2 fix in progress on M2; do not present as clean pass** | NOT RUN | PENDING | 17 | 4.29 MB | `candidates/m2/daynight1/` |
| ch1caveentrance1 | M2 | 76.7 (46/60 maker-QC) | PENDING | candidate | NOT RUN | PENDING | 76 | 2.03 MB | `candidates/m2/ch1caveentrance1/` |
| elyrawalk1 | M2 | 75.0 (45/60 maker-QC) | **FAIL 55** | candidate | NOT RUN | PENDING | 6 | 4.25 MB | `candidates/m2/elyrawalk1/` |
| ch1shrine1 | M2 | 76.7 (46/60 maker-QC) | **FAIL 67** | candidate | NOT RUN | PENDING | 58 | 1.67 MB | `candidates/m2/ch1shrine1/` |
| briarfence1 | M2 | 76.7 (46/60 maker-QC) | PENDING | candidate | NOT RUN | PENDING | 16 | 3.61 MB | `candidates/m2/briarfence1/` |
| briarterrace1 | M2 | 75.0 (45/60 maker-QC) | PENDING | candidate | NOT RUN | PENDING | 51 | 3.41 MB | `candidates/m2/briarterrace1/` |
| briarbridge2 | M2 | 75.0 (45/60 maker-QC) | **FAIL 58** | candidate | NOT RUN | PENDING | 45 | 2.49 MB | `candidates/m2/briarbridge2/` |
| briarinnint2 | M2 | 76.7 (46/60 maker-QC) | PENDING | candidate | NOT RUN | PENDING | 29 | 2.78 MB | `candidates/m2/briarinnint2/` |
| elyrakey2 | M2 | 76.7 (46/60 maker-QC) | **FAIL 57** | candidate | NOT RUN | PENDING | 7 | 5.08 MB | `candidates/m2/elyrakey2/` |
| briarstreet2 | M2 | 76.7 (46/60 maker-QC) | **FAIL 68** | candidate | NOT RUN | PENDING | 20 | 5.53 MB | `candidates/m2/briarstreet2/` |
| briarslice1 | M2 | 75.0 (45/60 maker-QC) | **FAIL 63** | candidate | NOT RUN | PENDING | 80 | 6.49 MB | `candidates/m2/briarslice1/` |
| briarmarket2 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 19 | 5.50 MB | `candidates/m2/briarmarket2/` |
| briarfordgate2 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 45 | 2.86 MB | `candidates/m2/briarfordgate2/` |
| ch1arena1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 88 | 1.86 MB | `candidates/m2/ch1arena1/` |
| npcdialogue1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 15 | 5.80 MB | `candidates/m2/npcdialogue1/` |
| castwalk1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 24 | 10.46 MB | `candidates/m2/castwalk1/` |
| briarroof1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 20 | 5.50 MB | `candidates/m2/briarroof1/` |
| ch1boss1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 8 | 4.94 MB | `candidates/m2/ch1boss1/` |
| ch1weather1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 15 | 4.46 MB | `candidates/m2/ch1weather1/` |
| castidle1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate (defect: boxy torsos / simple faces; castface fix running on M2 side) | NOT RUN | PENDING | 32 | 14.36 MB | `candidates/m2/castidle1/` |
| briarquest1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate (defect: boxy torsos / simple faces; castface fix running on M2 side) | NOT RUN | PENDING | 33 | 10.10 MB | `candidates/m2/briarquest1/` |
| albadoor1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 22 | 2.44 MB | `candidates/m2/albadoor1/` |
| ch1path1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 55 | 3.72 MB | `candidates/m2/ch1path1/` |
| houseintkit1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 23 | 1.89 MB | `candidates/m2/houseintkit1/` |
| signkit1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 13 | 3.77 MB | `candidates/m2/signkit1/` |
| elyrashard1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 24 | 0.83 MB | `candidates/m2/elyrashard1/` |
| briargarden1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 18 | 3.77 MB | `candidates/m2/briargarden1/` |
| mobch1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 18 | 6.47 MB | `candidates/m2/mobch1/` |
| forestch1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 61 | 1.61 MB | `candidates/m2/forestch1/` |
| wellplaza1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 26 | 8.05 MB | `candidates/m2/wellplaza1/` |
| heightkit1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 46 | 2.27 MB | `candidates/m2/heightkit1/` |
| briarprops1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 22 | 4.32 MB | `candidates/m2/briarprops1/` |
| townsfolk1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 20 | 8.81 MB | `candidates/m2/townsfolk1/` |
| briarford1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 46 | 4.61 MB | `candidates/m2/briarford1/` |
| bridge1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 44 | 2.46 MB | `candidates/m2/bridge1/` |
| remnant1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 44 | 3.27 MB | `candidates/m2/remnant1/` |
| alba1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 17 | 2.35 MB | `candidates/m2/alba1/` |
| elder1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 17 | 1.62 MB | `candidates/m2/elder1/` |
| smithy1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 12 | 0.99 MB | `candidates/m2/smithy1/` |
| inn1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 20 | 1.88 MB | `candidates/m2/inn1/` |
| cottage1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 23 | 1.84 MB | `candidates/m2/cottage1/` |
| millow1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 47 | 4.65 MB | `candidates/m2/millow1/` |
| veywatch1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 44 | 1.99 MB | `candidates/m2/veywatch1/` |
| terrain2 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 16 | 0.50 MB | `candidates/m2/terrain2/` |
| dungeon1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 19 | 1.09 MB | `candidates/m2/dungeon1/` |
| envkit2 | M2 | 78.3 (47/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 30 | 0.95 MB | `candidates/m2/envkit2/` |
| cast3 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 7 | 3.25 MB | `candidates/m2/cast3/` |
| props2 | M2 | 78.3 (47/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 13 | 1.74 MB | `candidates/m2/props2/` |
| mobs2 | M2 | 78.3 (47/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 6 | 2.41 MB | `candidates/m2/mobs2/` |
| interior1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 14 | 1.14 MB | `candidates/m2/interior1/` |
| landmarks1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 8 | 1.39 MB | `candidates/m2/landmarks1/` |
| housekit2 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 44 | 4.14 MB | `candidates/m2/housekit2/` |
| village1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 37 | 3.61 MB | `candidates/m2/village1/` |
| forest1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 42 | 1.51 MB | `candidates/m2/forest1/` |
| sanctuary1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 44 | 1.99 MB | `candidates/m2/sanctuary1/` |
| graveyard1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 42 | 1.58 MB | `candidates/m2/graveyard1/` |
| crater1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 22 | 0.95 MB | `candidates/m2/crater1/` |
| farm1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 23 | 1.79 MB | `candidates/m2/farm1/` |
| swamp1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 28 | 1.25 MB | `candidates/m2/swamp1/` |
| harbor1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 27 | 1.33 MB | `candidates/m2/harbor1/` |
| mine1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 22 | 1.14 MB | `candidates/m2/mine1/` |
| market1 | M2 | 76.7 (46/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 16 | 1.96 MB | `candidates/m2/market1/` |
| pass1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 44 | 2.21 MB | `candidates/m2/pass1/` |
| boss1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 27 | 1.25 MB | `candidates/m2/boss1/` |
| cave1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 20 | 1.12 MB | `candidates/m2/cave1/` |
| watch1 | M2 | 75.0 (45/60 maker-QC) | PENDING (Lane 1) | candidate | NOT RUN | PENDING | 42 | 1.75 MB | `candidates/m2/watch1/` |

Group note: first 5 rows (elyraattack1..briaralley1) are the Lane 2c Ch1
batch; next 9 rows (briarsmithy2..briarinnint2) are Lane 2b; next 25 rows
(elyrakey2..townsfolk1) are the previous Ch1-serving set; remaining 33
(briarford1..watch1) are earlier Ch1 core. All 72 named target zips were
found — none NOT FOUND. Lane 2b/2c claimed QC cross-checked against each
pack's own `MANIFEST.md` and matches the batch claim exactly (Lane 2c all
45/60=75.0); maker claims only, independent QC PENDING for the Lane 2c
batch, FAIL where recorded in the table for earlier packs.

Independent QC FAIL note (2026-12-30, scores as reported to Lane 2c; maker
claims above do not override): daynight1 63/style 60, elyrawalk1 55,
ch1shrine1 67, briarbridge2 58, elyrakey2 57, briarstreet2 68,
briarslice1 63 — all FAIL (<75), candidate only, not done. `daynight1`
additionally FIX-PENDING: ground grid defect, `daynight2` fix running on
M2 — do not present daynight1 as a clean pass; keep both versions when
daynight2 lands, none deleted.

Lane 2c overlaps (both/all versions kept, none deleted, QC/user to pick):
- `elyraattack1` (7 attack/cast/hurt keyframes + LOD1/COL, no rig claim)
  overlaps `elyrakey2` (idle/walk/attack/cast/hurt keyframes, indep. QC
  FAIL 57) and `elyrawalk1` (walk cycle only, indep. QC FAIL 55);
  scaffold reused from both per its manifest. Complementary poses, not a
  declared supersession of either.
- `briarnightmarket1` (night-market kit, scaffold from briarmarket2)
  overlaps `briarmarket2` (day market kit, same stall/house/well roles)
  and `daynight1` (lit windows/lamps/lanterns, indep. QC FAIL 63/style 60,
  FIX-PENDING ground grid). Night variant vs day kit + lighting kit —
  QC/user to pick/combine; none superseded.
- `ch1mobwalk1` (6 mobs x walk1/walk2/attack windup/strike + LOD1/COL)
  overlaps `mobch1` (same 6 mobs idle/attack/hurt) and `mobs2`; forms
  adapted from mobch1 per its manifest. Walk/attack extension, not a
  declared supersession; idle/hurt still only in mobch1.
- `briarstableyard1` (stable shell/stalls/horse/yard) — no direct stable
  pack among the 67 prior candidates (only `veywatch1` fort stable piece
  and skipped generic `stable1` in M2 shared, not integrated); new role,
  overlaps only generic cart/fence/crates/lantern props elsewhere.
- `briaralley1` (alley/backlane, scaffold from briarstreet2) overlaps
  `briarstreet2` (street kit, indep. QC FAIL 68; houses/lamp/stall/well
  roles) — narrower backlane variant, not a declared supersession.
Manifest-vs-contents note: `briarnightmarket1`/`briaralley1` manifests
claim visual+LOD1+COL per asset, but the zips contain only the 22/12
visual GLBs (no `_LOD1`/`COL_` files) — recorded as-is for independent QC.

Defect note (2026-12-30): `castidle1` and `briarquest1` have boxy torsos /
simple faces; a castface fix is running on the M2 side. Both stay candidate
only — do not promote before the fix + independent QC + user verdict.

## Supersession within candidates (both versions kept, none deleted)

- `smithy1` -> `briarsmithy2`: smithy1 is interior props only;
  briarsmithy2 is the Briarford smithy exterior + cutaway interior (reuses 5
  `interior1` pieces verbatim). briarsmithy2 is the slice-facing version;
  smithy1 kept as variant until QC/user verdict.
- `bridge1` -> `briarbridge2`: v2 bridge/ford integration kit supersedes
  bridge1's role; bridge1 kept as variant.
- `inn1` -> `briarinnint2`: inn1 is the earlier inn interior;
  briarinnint2 is the dense Alba's Hearth common room and supersedes inn1's
  role. `interior1` (generic interior kit, source/framework for both
  briarsmithy2 reuse and briarinnint2) and `houseintkit1` (modular house
  interior) are NOT superseded by briarinnint2 — different scope, kept.
- Overlaps for QC/user to pick, not declared superseded: `cave1` (cave biome)
  vs `ch1caveentrance1` (entrance kit); `heightkit1` (height kit, scaffold
  source) vs `briarterrace1` (terraced street integration); `castwalk1`
  (cast walk) vs `elyrawalk1` (Elyra-only walk keyframes, no rig claim). Claimed QC parsed from each pack's
own `MANIFEST.md` (`45/60=75.0`, `46/60=76.7`, `47/60=78.3` for
envkit2/props2/mobs2); these are maker claims only, not verified scores.

## Skipped / superseded (left in M2 shared, not deleted)

- Superseded by newer integrated version: `elyrakey1`->elyrakey2,
  `briarstreet1`->briarstreet2, `marketgreen1`->briarmarket2,
  `towngate1`+`westford1`->briarfordgate2, `terrain1`->terrain2,
  `envkit1`->envkit2, `housekit1`->housekit2, `props1`->props2,
  `mobs1`->mobs2, `cast1`/`cast2` (m2) ->cast3.
  Note: `market1` kept as earlier core kit; it overlaps briarmarket2's role —
  independent QC / user verdict should pick one for the slice.
- Generic sprawl, not Ch1-serving: autumn1, tailor1, chapel1, stable1,
  orchard1, quarry1, river1, winter1, observatory1, greenhouse1, bakery1,
  mushroom1, waterfall1, camp1, library1, alchemist1, coast1.
- Old iso / pre-rebuild / other-lane material: all `iso*.zip`, `cainos-c*.zip`
  (raw-store-adjacent, never in repo), `cont*.zip`, `houses*.zip`, `elyra*.zip`,
  non-m2 `cast*.zip`, `height*.zip`, `cottsmith*.zip`, `autotile*.zip`,
  `atlas.zip`, `env-tex.zip`, Unity packs, and audit/playbook docs.

## LFS / upload status (2026-12-30 12:09)

GLBs in this ledger are **local only, not on GitHub**: Git LFS budget
verified EXCEEDED (LFS API 403), user condition "check budget first"
binds, plain-git GLBs forbidden. 2,135 GLBs / 234.4 MB held local
(206.7 MB unique, 618 duplicate copies = 27.7 MB dup bytes),
gitignored via `candidates/**/*.glb`. Uploaded: this ledger, proofs,
manifests, JSON, source .py. Restore path: LFS budget restored ->
remove gitignore line -> `git add candidates` (`.gitattributes`
routes *.glb to LFS pointers) -> push.
