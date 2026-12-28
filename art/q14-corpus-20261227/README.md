# Q-14 save corpus seed pack — 2026-12-27 (pack only)

38 cases built per `../q14-save-audio-20261227/01-save-corpus-seed-design.md`
(numbered cases 1–38; variants folded into their case: case 14 both
manual/autosave directions, cases 25–33 with-backup + no-backup,
case 37 corrupt-primary variant, case 38 storage-full + mid-load specs).
**No live-project file was edited.** Skills: eclipsia-autonomous-studio,
eclipsia_game_dev, game_making_workflow, unity_android_game_builds.

## Honest status: candidate seed, NOT gate evidence

- Progression cases 1–14 are **synthetic seed candidates**: schema-accurate
  files hand-authored from a read-only audit of `SaveData/SaveSerializer/
  SaveStore/GameSaveSession/Chapter1Slice/DifficultyPresets` (envelope
  `{schemaVersion,checksum,payload}`, checksum = SHA-256 of raw payload,
  C# field order, real step/flag/sanctuary/skill IDs). The design rule is
  real byte-for-byte saves from a named build — **each progression file
  must be replaced by a real capture (build id/commit recorded) before
  any Q-14/gate claim.** They exist so the corpus runner/CI can be built
  and reviewed now.
- Derived/version/unknown/corrupt cases (15–35) are labelled synthetic
  derivatives with the exact mutation recorded in `manifest.json`.
  Case 15 is the exact v0 fixture payload from `SaveSelfTests.cs`.
- Fault cases 36–38 are fault-injection specs (`fault/*.fault.json`) plus
  fixture file sets; they need a fault-injecting FS runner against copies.
- Case 37's corrupt-primary variant pins design §6.1 (unvalidated backup
  rotation): expected to **fail against current code** until fixed.
- Case 24 respawn fallback is marked UNVERIFIED (§6.4) — behaviour to pin,
  not proven. Case 10 gap: no cleansed-pool/shortcut save-delta system
  found, so no fake IDs. Case 9: only 2 Ch.1 sanctuaries found in code.

## Layout

- `manifest.json` — 38 cases: id/kind/schema, files, per-file SHA-256,
  mutation, notes, expected outcome (status, migrated, restored step,
  boss, unlocks, unknown IDs preserved, quarantine, unchanged-original,
  player-facing detail class, writes-blocked, case extras).
- `expected/NN-<id>.json` — per-case expected outcome (mirrors manifest).
- `schema-v0/`, `schema-v1/` — progression/version saves.
- `derived/` (+ `derived/no-backup/`) — unknown-ID, migration, corrupt.
- `fault/` — interruption specs + fixtures.
- `tools/generate_corpus.py` — deterministic regeneration (fixed ticks).
- `tools/validate_corpus.py` — validation; writes `VALIDATION.md`.

## Validation (ran)

`python3 tools/validate_corpus.py` → **PASS**: 38 cases, 70 case files,
44 envelope-ok, 22 intentionally corrupt/newer; manifest+expected JSON
parse, every SHA-256 matches, envelope checksums verify over raw payload,
bounds mirror of `SaveData.Validate`, corrupt cases corrupt for the stated
class, status vocabulary, spot invariants (4097-list, 0-byte empty,
case-14 tick order). Mutation spot-check: flipping one payload digit in a
copy made the validator FAIL (hash + checksum), exit 1; original re-PASS.
Manifest SHA-256: `ef677dd8a8af2ccf14a1f3d91fb880e561130b8dc6c25c840b6ef8d2e6234ea3`.

## NOT RUN / owed by integrator

Real-build seeding of cases 1–14, Unity/C# corpus runner in CI (mandatory
on every save-format change, never `--fast`-skippable), fault-FS runner,
POCO device leg (force-stop mid-autosave, N→N+1 upgrade, clear-storage),
independent QC review of expected outcomes (maker ≠ checker). Python
mirror validation proves pack self-consistency only.
