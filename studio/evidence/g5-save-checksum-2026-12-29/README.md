# G5 save payload checksum — 2026-12-29 (Chapter 1 code, maker)

## Chosen item and why
G5 remaining scoped work. Board/CURRENT/GATE-MAP verified first:
Gate 1A **0/18** (0/11 G + 0/7 P), Chapter 1 **NOT READY**,
G5 **NOT PASS** (S-10 separation+UI PASS; throttle/combat-gating/
backup owed; S-12 reachable but NOT PASS). Of the unblocked items,
doc05 §save integrity specifies "rotating backup ring + payload
checksum" — the checksum leg needs no user ruling (throttle interval
and ring size do), touches only `save_game.gd` (clean in tree), and
does not conflict with leak/residency/doc lanes. Soft-gate hardening
and placeholder recount were the alternatives; neither closes a
specified integrity leg.

## Change
- `game/scripts/save_game.gd`:
  - Every written save (manual, autosave, slot) is stamped with
    `payload_checksum`: SHA-256 over a canonical encoding of the
    sanitised payload (sorted keys, integral floats collapsed so a
    JSON write→parse cycle is stable), checksum key excluded.
  - `validate()` rejects a present-but-mismatching checksum as
    corruption (`ok=false`), so `load_state()` falls back to `.bak`
    or refuses honestly instead of sanitising tampered values
    (hp/flags) into live state. Error text names the checksum.
  - Pre-checksum legacy saves (no key) still load; next write
    stamps them. Checksum is never part of live state.
  - `_file_validates()` inherits the check, so a checksum-corrupt
    primary never rotates into `.bak` over the last good backup.
  - Newer-schema refusal order unchanged (schema checked first).
- New test `game/tests/gdscript/test_g5_save_checksum_20261229.gd`
  (6 tests): stamp+verify, tampered primary → backup fallback,
  tampered no-backup refusal (forged flag never applies), legacy
  load + upgrade on write, corrupt primary never rotates into
  `.bak`, canonical stability across key order / int-float shape.

## Proof (maker, headless, moving tree HEAD `1feeca80`)
- Import first via `game/tools/run_blazium.sh import`: exit 0.
- Targeted Autowork over copies in `/tmp/g5-checksum-tests`
  (new checksum test + `test_save_game` + `test_save01_slots` +
  `test_save_corpus` + `test_gate1a_g5_cycle12`), prefix-isolated
  slots: **PASS 57 tests / 343 asserts / 0 failing, 0 SCRIPT
  ERROR, 0 [FAIL]** (`targeted-tests.log`). Orphaned Objects 550
  in that combined run (main-instantiating cycle12 test included;
  not triaged here, leak lane owns it).
- First run caught a real defect: GDScript `%g` formatting is
  unsupported — fixed to `String.num(f, 17)`, rerun green above.

## Honest state
- Maker proof only; independent QC **NOT RUN** (makers never
  self-QC — QC owed by another lane/M2).
- Full suite **NOT RUN** by this lane. Device/listening/playtest/
  look **NOT RUN**.
- G5 still **NOT PASS**: S-10 throttle + never-mid-combat gating
  and the rotating backup ring (size = user ruling) remain owed;
  S-12 allocation/integrity pool still NOT PASS. This closes the
  payload-checksum leg only.
- Gate 1A still **0/18**, Chapter 1 **NOT READY**, strictly-final
  art 0. No push, no APK, no asset deletion, no ruling decided.
