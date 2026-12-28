# Q-14 save corpus — synthetic seed (2026-12-27)

**Verdict: PASS as a synthetic format/corruption seed corpus (45/45).
Q-14 itself is NOT closed** — see NOT_RUN below. No live-project file was
edited; save code was read only. Skills: eclipsia-autonomous-studio,
eclipsia_game_dev, game_making_workflow, unity_android_game_builds.
Seed design: `../q14-save-audio-20261227/01-save-corpus-seed-design.md`
+ `corpus-manifest.template.json`.

## Live format pinned (read-only audit)

- `Assets/Core/Save/SaveData.cs` — `CurrentSchemaVersion = 1`; bounds
  chapter 1–20, level 1–50, ID lists ≤4096, stable-ID shape, slider ranges.
- `Assets/Core/Save/SaveSerializer.cs` — envelope
  `{schemaVersion, checksum, payload}`, checksum = SHA-256 hex of the
  **raw payload text**; newer schema refused before checksum; v0→v1
  stamp migration; unknown fields ignored, missing fields default;
  canonical payload field order (fixtures match it byte-shape).
- `Assets/Core/Save/SaveStore.cs` — `Loaded / LoadedFromBackup / NoSave /
  NoValidSave / RefusedNewerVersion`; `.bak` fallback; corrupt files
  quarantined as `.corrupt-<ticks>`, never deleted; newer refused untouched.
- `Assets/Core/Save/SaveSelfTests.cs` — v0 fixture payload reused
  byte-for-byte in `schema-v0/v0-legacy.json`.
- `Assets/Core/Difficulty/DifficultyPresets.cs` — Story slider bundle
  copied into `c1-difficulty-preset`.

## Contents

- `schema-v0/` (1 file), `schema-v1/` (16 files), `derived/` (33 files)
  — 45 cases / 50 files total: 14 synthetic progression-shaped,
  1 old-version, 11 derived (unknown fields/IDs, newer, legacy-complete,
  no-save, leftover-tmp…), 17 derived-corrupt, 2 edge (all-bounds-valid
  incl. 4096-id list; level 51).
  Expected outcomes: 25 Loaded, 3 LoadedFromBackup, 15 NoValidSave,
  1 RefusedNewerVersion, 1 NoSave.
- `manifest.json` — per case: kind, files, schema version, exact mutation,
  expected status/step/boss/migrated/quarantine/unchanged/unknown-IDs,
  SHA-256 per file, tombstone flag, provenance, NOT_RUN list.
- `make_corpus.py` — deterministic generator (fixed ticks); rerunning it
  reproduces fixtures + manifest byte-for-byte.
- `validate_corpus.py` — independent validator mirroring
  Deserialize + Validate + Store.Load on temp copies (corpus never
  modified); checks manifest hashes, unlisted/missing files, status,
  migration, quarantine, original-unchanged, step, boss flag, unlocks,
  unknown-ID preservation, manual-vs-autosave continue pick.
- `test-run-output.txt` — actual run: **45 pass, 0 failures, exit 0**,
  plus mutation spot-check (one payload digit flipped in a copy →
  validator red, exit 1), per seed design §5.

Run: `python3 validate_corpus.py` (exit 0/1).

## Honest limits / NOT_RUN

- **Progression cases are synthetic**, hand-authored payloads with
  recomputed checksums — labelled `synthetic-progression-shaped` in the
  manifest. Seed design §2 requires real gate saves copied byte-for-byte;
  those do not exist yet, so this corpus pins format/migration/corruption
  behaviour only and must be supplemented before Q-14 closes.
- Session restore reconciliation NOT_RUN (legacy-complete demotion,
  unknown step/region/sanctuary fallback — `GameSaveSession` behaviour,
  incl. the unverified respawn fallback, seed §6.4).
- Fault injection NOT_RUN (kill after temp/rotation/rename, storage-full,
  mid-load kill; only a leftover-`.tmp` fixture is included). Known code
  risks from seed §6 (backup rotation trusts unvalidated primary, one
  backup generation, wall-clock newest-wins) are recorded, not fixed here.
- POCO device save leg NOT_RUN; Unity/C# execution against this corpus
  NOT_RUN (validator is a Python mirror — integrator should wire the
  corpus into the C# gate runner and re-run).
- `c1-sanctuary-network` uses only sanctuary IDs found in live code
  (`sanctuary`, `millow_shrine`); the full Ch.1 network is unverified.
  World-delta case (seed #10) not faked: no cleansed-pool/shortcut delta
  IDs were verified in save code, so it is a gap, not a fixture.
