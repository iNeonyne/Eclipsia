# Eclipsia Chapter 1 — QA + Release + Improver audit (2026-12-26)

Read-only audit. No game/art/level/story files edited, no APK built,
nothing published/pushed/deleted. Skills: `game_making_workflow`
(QA/release/improver teams, §5 proof annotations, §8 release gate),
`unity_android_game_builds` (packaging proof, freeze, truthful state).
Tree was **not frozen** — parallel teams edited files within the last
30 min during this audit — so results are a snapshot, not a gate verdict
on a frozen revision.

## Verdict: NOT release-ready; Gate 1A NOT passed (confirmed)

Static/headless health is genuinely green; everything that makes it a
*game on a phone* is still unproven or candidate-grade.

### Reproduced this audit [ran]
- `python3 Tools/run_validators.py --all` → **PASS, 22/22 validators**
  (81/81 core checks + 17 standalone), exit 0, 2026-12-26T13:58Z.
- `bash Tools/run_self_tests.sh` → Roslyn compile **8/8 assemblies OK**,
  **26/26 self-test suites PASS**, ALL GREEN, exit 0.
- `python3 Tools/validate_benchmark.py` → **27 PASS / 11 WARN / 4 FAIL**,
  exit 1, "BENCHMARK NOT PASSED — candidate != final". Deliberately not
  wired into `--all` (Docs/CH1-BENCHMARK.md:53) because the FAILs are
  real Gate 1A gaps.
- `python3 -m unittest test_validators test_difficulty_chapter1`
  (from Tools/) → **17 tests OK** (negative/mutation tests; not part of
  the `--all` gate command).

### The 4 benchmark FAILs [ran: validate_benchmark.py]
1. Cast/enemies/boss have no directional (8-dir) sheets — single south
   pose + breath/lean, candidate only.
2. Elyra/cast final grading FAIL (Elyra 48/109 frames, density gap;
   cast candidates FAIL final).
3. VFX final grading FAIL — all 4 sets; re-QC + in-engine telegraph
   measurement + POCO FPS owed.
4. Gate 1A / POCO proof absent — neither 1A-Greybox nor 1A-Production
   passed; no 15–20 min thermal soak, sustained 120 FPS, touch verdict,
   or device playtest recorded.

### Soft passes hiding inside the green gate [seen: validator output]
- `validate_iso_tiles.py`: PASS with **4 gaps** (no directional
  edge/convex/concave transition pieces; 20 authored pieces per material
  pair owed).
- `validate_architecture_kit.py`: PASS with **15 art_needed specs** of
  32 pieces.
- `validate_no_placeholders.py`: PASS, but benchmark WARNs
  `Assets/Presentation/Placeholder/` (Cast/Elyra/Enemies/Environment)
  is still on disk, unreachable — a replaced set in-tree invites
  re-wiring.
- `run_validators.py --all` prints only the **last 2 lines** of each
  standalone validator, so WARN/GAP lines are invisible in gate output.

### Unproven layers [unproven]
- Unity EditMode/PlayMode tests: compile-checked only (self-test script
  phase 1); never run inside Unity in this evidence set. PlayMode =
  1 file (AddressablesRuntimeTests).
- No uncoached/blind playtest (Docs/CH1-LEVEL-QC.md, CH1-BRANCH-WALKTEST.md
  both state this; QC-05 streaming hitch + QC-08 map size still open;
  QC-01..04/07 fixed at data level).
- No device evidence of any kind; editor renderer count
  (1,117–1,151 vs 2,000 budget) is not a POCO verdict.
- Save-acceptance suite (fresh/overwrite/interrupted/corrupt/old-schema)
  proven headless only, not on a release-candidate build.

## Release-readiness blockers (ranked)

1. **Gate 1A not passed** (above): strictly-final = 10 HD props only;
   Elyra/cast/enemies/boss/tiles/forms/UI/audio are candidates.
2. **No POCO verdict + no fresh packaging proof on a frozen tree.**
   Only APK on disk is stale `Builds/ticketc-proof/…0.1.0…apk`
   (26 MB, 07:39, predates today's integration); latest attempt
   `Builds/ch1-20261226-1442/` produced no APK. Per
   unity_android_game_builds: never call a demo close while packaging
   on the current tree is unproven. (No APK authorised in this ticket.)
3. **No shippable signing/identity**: `androidUseCustomKeystore: 0`
   (debug key), package id `com.eclipsia.game` unconfirmed-final,
   bundleVersion 0.1.0 / versionCode 1, `scriptingBackend: {}`
   (IL2CPP implicit, not pinned) [seen: ProjectSettings.asset].
   Keystore + Secure Vault passwords = Neonyne gate.
4. **Dev-only package in manifest**: `com.yasirkula.ingamedebugconsole`
   still pinned [seen: Packages/manifest.json:22] — remove/disable and
   re-prove packaging after removal.
5. **Missing release artefacts**: app icon/splash (slots empty),
   credits, privacy/data inventory, changelog, age-rating answers,
   store listing (parked until channel chosen; separate go per channel).
6. **No frozen release identity**: live project has no `.git`; GitHub
   staging snapshot is behind/dirty and hourly sync is stopped, so no
   checksum-able tree can be claimed until a deliberate gitleaks-first
   snapshot is authorised. (No GitHub action taken here.)
7. **Explicit Neonyne go** required per channel+version for any
   publish/APK send — not given, not requested by this audit.
   Updater two-version test: N/A (no updater in game code) unless it
   enters release scope.

Consistent with Docs/RELEASE-READINESS-CH1.md (16:20 refresh); this
audit independently re-verified items 1–4 against the live tree.

## Improver proposals (max 3, ranked)

### 1. One-command truth gate with WARN/GAP accounting + frozen-tree stamp
Evidence: gate is green while benchmark FAILs sit outside it, iso-tiles
passes with 4 gaps, architecture kit passes with 15 art_needed, and
`--all` truncates each validator to its last 2 lines; negative tests
(17 OK) aren't in the gate at all; the tree moved during this audit, so
"22/22" has no revision attached. Proposal (QA-owned, no domain files):
a `Tools/run_gate.py` that runs validators + self-tests + unittest
negative tests + benchmark, prints PASS/WARN/GAP/FAIL counts per suite
(never truncating warnings), stamps a content hash/manifest of
Assets+Tools+ProjectSettings, and exits with distinct codes
(green / green-with-gaps / red). Benchmark stays red until Gate 1A
gaps close — but visible in the same output every time, so nobody
quotes "22/22" as the whole story. Cost: one script, zero game changes.

### 2. Negative-test (mutation) coverage for the 18 unguarded validators
Evidence: `test_validators.py` mutation-tests only the 4 core greybox
validators (camera/collision/combat/greybox); the 17 standalone
validators + benchmark have no "must FAIL on broken data" tests, yet
several are presence-only checks (benchmark itself notes
validate_modular_walls "proves presence/alpha only"). A validator that
can't fail is documentation, not a gate (game_making_workflow §5
mutation check). Proposal: per-validator broken-fixture tests, starting
with the load-bearing ones — no_placeholders (re-wire a placeholder
path), west_map (seal the spine), candidate_integration (drop a sprite),
dialogue (break a knot) — wired into proposal 1's gate. Cost: test
fixtures only; catches silent validator rot as parallel teams edit.

### 3. Single asset-status ledger as source of truth for final/candidate
Evidence: status claims are scattered and have already contradicted
each other — CH1-AUDIT.md (superseded) says strictly-final = 0,
CH1-ART-SWEEP/CH1-NO-PLACEHOLDERS/benchmark say 10 HD props;
Docs/asset-registry.json covers a your_files staging folder (141
assets), not the in-project sets with their QC state. Every team
re-derives "what's final" from prose. Proposal: one machine-readable
ledger in Docs/ (asset/set → status: placeholder/candidate/final,
QC evidence link, device-proof flag) generated/checked by a validator
that FAILs when a doc claims final for a set the ledger calls
candidate, and when `Assets/Presentation/Placeholder/` content is
referenced by runtime code. Feeds the Final Assets Space and the
release checklist from one place. Cost: ledger + one validator;
art team owns status changes, QA owns the check (maker ≠ checker).

---

## Update 2026-12-26T14:16Z — independent QA re-audit + truth gate landed

Skills: `game_making_workflow` (QA/release/improver, maker != checker),
`eclipsia_game_dev`. No makers' code/art/level/story fixed; no
APK/publish/GitHub/delete. Tools/docs only: `Tools/run_gate.py` (new)
+ one `Tools/README.md` line + this update.

### Verdict: Chapter 1 NOT done; Gate 1A NOT passed; tree UNFROZEN

The 13:58Z "22/22 validators PASS" no longer holds. Reproduced
[ran] this audit:

- `python3 Tools/run_validators.py --all` (14:14Z) -> **FAIL, exit 1**:
  core 81/81, but `validate_pixel_perfect_camera.py` 15/16.
- `python3 Tools/validate_benchmark.py` -> **27 PASS / 11 WARN /
  4 FAIL, exit 1** (unchanged benchmark; FAILs below).
- `bash Tools/run_self_tests.sh` -> Roslyn **8/8 assemblies**,
  **26/26 suites PASS**, exit 0 (script itself was edited at
  14:14:52Z mid-run, hence stderr noise; rerun inside gate clean).
- `python3 -m unittest test_validators test_difficulty_chapter1`
  -> **17 tests OK**.
- `python3 Tools/run_gate.py` (new, 14:16Z) -> **RED + UNFROZEN,
  exit 3**: suites 2/4 passed; **24 files changed during the
  ~69 s gate** (ArtSpec.cs, WestMapLevel/TiledWestMap, Ch1Next256
  metas...). Stamp before `b048190115bc5ade`, after
  `8f0045fe8d3a4865`. Any result quoted without a stamp today is
  a snapshot of a moving tree, not a gate verdict.

### Validator red, classified (owners fix, QA does not)

1. `validate_pixel_perfect_camera.py` [FAIL] "C# constants match
   mirror": brittle string match. Constants were refactored at
   14:14:49Z to `ArtSpec.LegacyBasePpu/LegacyHdPpu` (values still
   48/128, WorldPpu 256); validator still greps for literal
   `BasePpu = 48` / `PixelsPerUnit = 48f`. Stale check, not a
   camera maths failure (15/16, POCO integer scale 2 holds).
   Owner: code/validator maker — update mirror to resolve ArtSpec.
2. `validate_asset_naming.py` 8/9: new `Assets/Presentation/
   Ch1Next256/` PNGs on disk but not registered in the naming
   manifest (onDisk 1174, grandfathered 1058, new 80, >=10
   unregistered). Real in-progress integration gap; owner: art/
   naming maker registers them (or the set is not ready to land).
3. `validate_tiled_map.py` failed inside the gate, **PASS on
   immediate rerun** (425 props, 8 terraces, 7 stairs): transient
   mid-edit state, exactly what the UNFROZEN stamp exists to catch.
- Soft passes still hiding in green suites: iso-tiles PASS with
  **4 gaps** (20 transition pieces/pair owed); architecture kit
  **15 art_needed** of 32; audio **66/111 wired** (45 unwired,
  awaiting gameplay events); `Assets/Presentation/Placeholder/`
  still on disk (266 PNGs, unreachable).

### Exact blockers to "Chapter 1 done" (ranked)

1. **Benchmark 4 FAILs** [ran]: (a) cast/enemies/boss no 8-dir
   sheets (single south pose); (b) Elyra/cast FAIL final grading
   (Elyra 48/109 frames, density gap); (c) all 4 VFX sets FAIL
   final; (d) Gate 1A/POCO proof absent (no thermal soak, 120 FPS,
   touch, device playtest). Strictly-final remains HD-10 props
   (+ shrine HD states per SPEC E-04); everything else candidate.
2. **Validator suite red** (items 1-2 above) on an **unfrozen
   tree**: no frozen revision exists to gate; live project has no
   `.git`, GitHub snapshot behind. Chapter 1 cannot be declared
   done against a tree that changes 24 files per minute.
3. **No uncoached/blind playtest; no Unity EditMode/PlayMode run**
   (compile-checked only; PlayMode = 1 file). Level QC-05
   streaming hitch + QC-08 map-size still open; branch walk-test
   is BFS/headless candidate evidence only, feel unproven.
4. **Candidate re-QC owed** (independent checker, consistency +
   rubric + in-engine playtest, device where applicable): grass/
   tiles, modular joins/rooftops/roots, HD env + 256 sets, UI,
   audio (0 final; listening + POCO speaker/headphone mix owed),
   palette/volume by eye at phone size, cast side-by-side.
5. **Release identity**: debug signing (`androidUseCustomKeystore:
   0`), package id `com.eclipsia.game` unconfirmed, version
   0.1.0/code 1, `scriptingBackend: {}` unpinned, icon/splash
   empty, dev-only `com.yasirkula.ingamedebugconsole` in manifest,
   no fresh packaging proof on a frozen tree (only stale 07:39
   proof APK), credits/privacy/changelog absent. Keystore +
   publish/APK go are Neonyne gates; neither requested nor given.

### Improver: one-command truth gate IMPLEMENTED (proposal 1)

`python3 Tools/run_gate.py` — validators + benchmark + negative
tests + self-tests in one output; every WARN/GAP/FAIL/art_needed/
unwired line printed (never tail-truncated); content stamp of
Assets+Tools+ProjectSettings+Packages before/after with changed-
file list; exit 0 green / 2 green-with-gaps-or-partial / 1 red /
3 unfrozen. `--fast` (partial, can never report plain green),
`--verbose`, `--json`, `--stamp-only`, `--self-test` (parser +
verdict logic, PASS [ran]). Read-only (forces
PYTHONDONTWRITEBYTECODE). First real run is the RED + UNFROZEN
result above — the gate immediately proved why it was needed.
Next improver items unchanged: mutation tests for the 17
standalone validators; single asset-status ledger.

### QA fix round: 2 validator items (2026-12-26 ~14:27-14:30 UTC)

Ownership: Tools/validators + this doc only. No game code/art/level/
audio/dialogue edited; no APK/publish/GitHub/delete.

1. **Pixel-perfect camera stale string-match — FIXED at root.**
   C# literals moved behind ArtSpec indirection
   (`BasePpu = ArtSpec.LegacyBasePpu`, `PixelsPerUnit =
   ArtSpec.LegacyBasePpu`), so `"BasePpu = 48"` failed on correct
   code. `validate_pixel_perfect_camera.py` now parses and resolves
   the const chain numerically (class-scoped, so
   `WorldPpu = ArtSpec.WorldPpu` is not a self-cycle) and asserts
   exact values 48/128/256/384, band 0.10/0.15, ortho 6.0.
   `ElyraMetrics.PixelsPerUnit` must be a declared tier (48 legacy
   or 256 WorldPpu when Elyra flips; 100/other = drift FAIL) —
   principled, not a weakening: camera constants stay exact.
   [ran: validator 16/16 PASS; --self-test 14/14 incl. 8 mutations
   rejected: LegacyBasePpu 50, LegacyHdPpu 96, WorldPpu 128, band
   0.25, ortho 7.5, PixelsPerUnit 100, broken reference,
   unresolvable expression]
2. **Ch1Next256 unregistered — FIXED by registration, not
   grandfathering.** Ticket said 10; tree had moved: 18 assets x
   Presentation/Resources = 36 files. All 36 registered in
   `Tools/asset_naming_manifest.json` newAssets (80 -> 116):
   candidate (their manifest: candidate-not-integrated-not-final),
   ppuTier 256, declaredWorldHeight from
   `manifest_ch1next256.json` world_u, pairId per stem; pairs
   verified byte-identical, every entry pre-validated with the
   validator's own entry_errors (meta PPU/filter/compression).
   [ran: naming self-test 22/22; in-memory mutations caught:
   dropping a pair re-fails registration, tier 128 / height 0 fail
   conformance, broken pairId fails duplicate-basename check]
3. **New finding (parallel team, outside QA ownership):**
   `Assets/Resources/Production/elyra_c_hood_off_256_sheet.png` +
   `elyra_c_white_shards_256_sheet.png` (landed 14:21 UTC) are
   unregistered and non-conforming (lowercase, no CHAR_ prefix,
   not in a <Name>256 density root, no Presentation pair).
   Registering them as-is would fail entry_errors; grandfathering
   would silence the standard (forbidden). Naming validator
   correctly FAILs 8/9 on exactly these 2. Owner: art/integrator
   (rename to CHAR_..._256 in a density root + pair + register,
   or record an explicit standard exception).

Stamped gate [ran: `python3 Tools/run_gate.py --json`, stamp
before 1e7e1bfaec8edeb1, after 49750a98660cc248, exit 3]:
validators --all 21/22 (only asset_naming, item 3 above; was
20/22), benchmark unchanged 27 PASS / 11 WARN / 4 FAIL, negative
unittests PASS, Roslyn+Mono self-tests PASS. **UNFROZEN:** 17
files changed mid-run (VFX sheets/make_vfx.py/ch1-vfx.json,
CityWorld256/ProductionArt/LevelPlacement256Screenshot code) —
snapshot only, not a frozen-tree verdict; rerun when parallel
teams land. Independent verdict: **Gate 1A NOT passed** (neither
1A-Greybox nor 1A-Production; benchmark 4 FAILs stand: 8-dir
cast sheets, Elyra/cast final grading, VFX final grading, POCO
proof). Static pass != runtime/visual/device; candidate != final.
