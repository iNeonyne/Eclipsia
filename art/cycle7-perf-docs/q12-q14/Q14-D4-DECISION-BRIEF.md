# Q-14 Save corpus + D4 Banner Road — decision brief (Cycle 7 maker B)

**Verdict unchanged: CONDITIONAL prep. Corpus 44, corpusVersion 2,
candidate/NOT gate evidence, seededFrom null. Seeding/EditMode/device
NOT RUN (licence BLOCKED).** Fresh measurement: `measurements.json`.

## 1. Corpus state (parsed)

44 cases (kinds: progression-synthetic-seed 14, derived-corrupt 15,
derived-unknown-id 5, version-migration 4, fault-interruption 3, edge 2,
derived 1; expected: Loaded 28, LoadedFromBackup 10, NoValidSave 4,
RefusedNewerVersion 1, NoSave 1), manifest SHA-256
`8f207365bfdf921b…` (matches doc06), status candidate-seed-pack,
`seededFrom.buildId/commit/reviewedBy = null`. Headless pins stand:
38 pass / 4 FAIL (37, 39, 43, 44) / 2 NOT RUN (9 D4, 24 respawn).
Quote **44 only** — 38 was pack A / pass count, never corpus size.

## 2. D4: the contradiction, exactly

Decision #13 (studio-delegated, recorded in doc06): **Banner Road demoted
to shrine POI — cap wins, no respawn/fast-travel node** (Ch.1 sanctuary
cap = 1; also fixes the QC-03 respawn-regression trap). Live code still
registers it as a full sanctuary node. Fresh hits, non-test files (3):

| File:line | Role |
|---|---|
| `Data/WestMapLevel.cs:244` | POI `sanctuary_banner_road`, kind `sanctuary` |
| `Data/TiledWestMap.cs:600` | same POI, Tiled source |
| `Presentation/GreyboxBootstrap.cs:273–285` | auto-registers **every** sanctuary-kind POI except `sanctuary_awakening` into `SanctuaryService` + catalogue — so the POI kind alone creates the respawn/fast-travel node |
| `Presentation/GreyboxBootstrap.cs:1388,1410,1418` | `HoldRespawnFor("sanctuary_banner_road")` QC-03 guard + travel-context hold note |
| Tests: `Data/WestMapSelfTests.cs:51,61,148`, `Gameplay/Sanctuary/SanctuaryTravelSelfTests.cs:17` | assert the POI/node exists |

`millow_shrine`: **0 non-test files** — test-only (`SanctuarySelfTests`,
`SaveSelfTests.cs:52`), never a real node, **never alias it** to Banner
Road. `sanctuary_awakening` (First Sanctuary POI) is correctly excluded
from auto-registration; service id is `Gate1ASanctuaryId`.

## 3. Options

**A. Implement #13 (recommended — it is already the recorded decision).**
Touch list, in order, at seeding/integration (not by this maker):
1. `WestMapLevel.cs:244` + `TiledWestMap.cs:600`: POI kind
   `sanctuary` → shrine POI kind (keep id/name/position/prop; heal/discover
   flavour may stay, respawn/fast-travel registration must not).
   Auto-registration in GreyboxBootstrap then excludes it with **no
   bootstrap registration change needed**.
2. `GreyboxBootstrap.cs` `HoldRespawnFor` + travel-context hold
   (1388/1410/1418): becomes dead code — remove, or keep only if a future
   second sanctuary needs the guard; removing is cleaner and the QC-03
   trap it guarded no longer exists.
3. Self-tests: `WestMapSelfTests` assert shrine-POI-not-sanctuary;
   `SanctuaryTravelSelfTests` Banner constant re-pointed/retired.
4. Corpus: case 9 `c1-sanctuary-network` re-seeded from the real build
   (network = First Sanctuary only in Ch.1); **corpusVersion 2 → 3**,
   old case 9 tombstoned, never silently edited/renumbered;
   `seededFrom` filled with build id/commit/reviewer (maker ≠ checker).
5. Q14-D3: runner registered-set updated in the same change.
Cost: small, mechanical. Risk: Alba-leg runback lengthens (respawn stays
First Sanctuary) — that is the cap decision's accepted consequence;
level team confirms runback is tolerable in playtest.

**B. Formally reverse #13 (grandfather 2 sanctuaries).** Requires
recording the reversal + repayment (C2 ≤1 new in West, C3 = 0, region
total still 3) in doc06 §6.2/§11, keeping the QC-03 hold logic, and
seeding case 9 with both IDs. Cost: cap ledger reopened; decision
churn. Only if playtest proves the runback unacceptable.

Either way: **do not silently seed either ID set**; the choice + build
id/commit go in manifest `seededFrom` with the corpusVersion bump.

## 4. Q14-D1/D2/D3 static prep (QC conditions)

- **D1 harness/script shipping:** CI spec already tightened
  (`q14-merged/CI-SPEC.md`: exhaustive triggers, exit 0/1/2 with
  2 = BLOCKED never PASS, no-retry-to-green, artefact retention).
  Remaining: ship harness + runner into the live tree at integration,
  mutation spot-check red on wiring.
- **D2 malformed JSON on missing-corpus path:** runner must emit valid
  JSON + exit 2 when corpus/manifest is missing — add that case to the
  runner's own tests before wiring; never a traceback-as-verdict.
- **D3 registered-set at D4:** covered in option A step 5 / option B
  seeding; validator here pins banner/millow file sets so drift is red.

## NOT RUN (never PASS)
Real-build seeding, Unity EditMode corpus execution, fault-FS runner,
POCO save leg (force-stop mid-autosave, upgrade install, clear-storage),
player-facing corrupt/overwrite UI, world-delta persistence through
unload/reload/fast-travel.
