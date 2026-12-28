# Independent QC — cycle17 Elyra integration prep (manifest/loader) — 2026-12-28

QC wrote no production/art code (only this evidence dir). No
git/commit/push, `workflows/` untouched, nothing adopted/copied into
`game/`. Maker claims: `elyra-integrate-cycle17/` (manifest 41 anims/
211 frames, dry-run PASS 47/47, loader prototype, GDScript parse PASS).
QC method: static recompute only (`check_cycle17.py`, log 01) — maker
builder and GDScript were **not** run by QC; engine playback, device,
playtest, listening and Neonyne look/identity verdicts NOT RUN.
No independent art-QC gate (maker conformance + look verdict only).

## Verdict: QC FAIL (claims as stated) — manifest data PASS exact

**28/35 checks PASS, exit 1.** Every substantive manifest number
recomputed exactly from disk (below). QC fails the prep as stated for
7 claim/contract defects — none corrupts the manifest data, but the
loader contract and dry-run claims overstate what the code does, and
one blocker contradicts a standing lock. Fixes owed before wiring;
adoption still needs Neonyne's explicit go + look verdict.

1. **Loader fail-closed contract mismatch (code).** Header/README:
   `build()` "returns {} + errors if the manifest or any required
   page is absent… Never a half-built / invisible Elyra." Actual:
   missing page → blank frame substituted, groups still returned
   with `ok=false` + `missing_page:` errors. A caller that ignores
   `ok`/`errors` gets half-built invisible anims. Either return no
   groups on any error, or correct the contract to "caller MUST
   check ok" everywhere it is stated.
2. **Malformed manifest crashes, not errors (code).** Direct
   indexing `anim["name"/"fps"/"loop"/"dir"]`, `frame["atlas"]`,
   `atlas["page"/"col"/"row"]` → runtime error instead of
   `errors[]`; negative col/row unchecked (region test only checks
   upper bounds). Schema string alone does not make it fail-closed.
3. **`_validate` coverage gap (code).** Only idle/walk presence is
   validated. Attack/static/halo absence or wrong frame counts pass
   silently; body anim is named `attack_dual` (no `_<dir8>` suffix
   the controller contract requires) with warnings only — no error
   an integrator can gate on.
4. **Dry-run does not simulate the loader (claim).** 47 checks =
   41× `fps>0` + anim-names-unique + regions-in-pages + 4 coverage
   *sums*. No grouping/alias/pose-filter/blank/missing-page/
   validate logic, despite builder comment "simulates
   elyra_cycle17_loader.gd logic". Region check is tautological:
   pages are derived from max col/row, then "all regions inside"
   is appended unconditionally `True`. Coverage sums would pass
   with duplicated/missing pose-dir combos. (QC's own loader
   simulation below passes — the logic is fine, the claim is not.)
5. **Residency field contradicts VRAM plan (data).** All 24 idle
   anims (poses A+B+C) are `residency: "resident"`, but the
   57.0 MiB resident estimate and wiring plan assume one chosen
   pose resident, others on-demand. A residency system driven by
   this field loads all three poses (89.0 MiB resident, not 57.0).
6. **Shard blocker stale vs D24 (claim).** README blocker 7 /
   manifest: "direction lock + controller show 12 white shards as
   separate sprites… state how the 12-shard layer poses over the
   new bodies." The lock (D24) is the opposite for idle: crystals
   ditched/paused, **0 floating idle crystals**, weapon-form
   assembly OPEN. Controller *code* still defaults 12 shards ON
   (pre-D24). Reconciliation is a Neonyne weapon-form decision +
   controller change, not only shard pose metadata re-author.
7. **GDScript parse evidence weak (evidence).**
   `gdscript-check.txt` is the engine banner only — no command,
   exit code, or error output recorded. Parse PASS is plausible
   but not evidenced by the log as filed. QC did not rerun it
   (static QC); engine integration/playback NOT RUN either way.

Minor wording caveat (not a FAIL): README atlas grid "row = dir8"
holds for idle/walk; static/halo rows are compact 0/1/2 (s/n/w)
and attack row 0. Loader uses manifest row directly, so harmless,
but the wiring plan should state the exception.

## What recomputed PASS exact (log 01)

- **Manifest structure:** schema/status PREP_ONLY_NOT_ADOPTED;
  41 anims / 211 frames; exact name set (idle 3 poses×8 dirs,
  walk 8, attack body/weapon/trail, static s/n/w, halo s/n/w);
  per-action frames/fps/loop (idle 4@6 loop, walk 8@8 loop,
  attack 11@12 ≈0.917 s, static 1@1, halo 5@1); pose/dir fields;
  sequential indices; trail blanks exactly f00/f01/f04/f07/f10
  with hit frames f02/f05/f08/f09 present (master-only, cell
  downscale owed as stated).
- **Every file reference:** 1,015 fileinfo entries / 1,000 unique
  paths — sha256, bytes, dims (cell 256×384 / master 512×768)
  and alpha bbox all recomputed from disk, **0 mismatches**;
  duplicate references mutually consistent. Colour-lane alternate
  views included.
- **Atlas/VRAM:** 211 regions unique, `region_cell_px` exact,
  9 proposed pages dims/anims/RGBA8+mips exact and fully packed
  (no holes); resident (1 idle pose+walk+static+halo) 57.0 MiB,
  streamed attack 16.5 MiB, all pages 105.5 MiB — arithmetic exact
  (residency-field caveat #5 above).
- **Framing:** `framing_measured_cell` recomputed exact — idle
  bottoms 374–375, walk 369–378, attack 367–370, static 368
  (= controller feet pivot), halo 34–38. Registration mismatch
  blocker is real as stated; per-action pivot pop risk stands.
- **Dry-run report:** 47/47 recount, errors empty, pages/framing
  identical to manifest (composition caveat #4 above).
- **Loader simulation (QC Python mirror of loader logic):** each
  pose A/B/C → body 20 anims/110 frames (idle_<dir> alias ×8,
  walk ×8, attack_dual, static ×3), weapon 1/11, trail 1/11
  (5 blanks phase-locked), halo 3/15, zero errors with all pages
  present; all-pages-absent → 142 `missing_page` errors (147
  pose-filtered frames − 5 blanks), never silent. Schema+pose
  gate, duplicate-anim error, region bounds, unresolved-coverage
  warnings all present in code. Loader `load()`s no art;
  `game/assets/characters/elyra_cycle17/` does not exist and the
  controller does not reference the loader — prep-only as claimed.
- **Controller contract today:** ACTION_SPEC idle [4,6,true],
  walk [4,8,true], attack_dual [4,14,false], CELL 256×384,
  FEET_PIVOT (128,368), PAGE_DIR `elyra_ch1/` — manifest copy
  exact. Walk 4→8f and attack 4f@14→11f@12 spec changes owed at
  wiring, as maker stated.
- **Blockers honestly stated** (except #6): look verdict owed,
  colour↔layers divergence (neither contains the other),
  registration, idlefix off-palette / 8-dir pre-tear-fix base,
  halo double-draw, weapon single-dir cycle15, derived
  diagonals/east not authored turnaround. Strictly-final art 0.

## PASS / FAIL / NOT RUN

- Manifest data/hashes/atlas/VRAM/framing: **PASS** exact.
- Loader logic (QC simulation, all pages present): **PASS**;
  loader fail-closed contract, malformed-manifest handling,
  `_validate` coverage: **FAIL** (#1–#3, fix before wiring).
- Dry-run 47/47 arithmetic: **PASS**; "loader simulation" claim:
  **FAIL** (#4). Residency field: **FAIL** (#5). Shard blocker
  vs D24: **FAIL** (#6). GDScript parse log evidence: **FAIL**
  as filed (#7); parse itself **NOT RUN** by QC.
- Engine integration/playback, device, playtest, listening,
  Neonyne look/identity + adoption go: **NOT RUN / owed**.
- Gate 1A 0/2, Chapter 1 NOT READY — unchanged by this prep.
- Nothing staged/committed/pushed by QC; `workflows/` untouched.
