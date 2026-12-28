# D1 flask consumable — cycle 9 (maker lane)

Date: 2026-12-28. Decision: Neonyne approved the capped
refillable flask model (LEDGER D1 / DECISION-PROPOSALS-CYCLE2
option B). Maker only; **independent QC owed** (makers never
self-QC). No git add/commit/push by this lane; `workflows/`
untouched; no asset edits. Tree was moving under parallel lanes
throughout; results below are this lane's runs on that tree.

## What was built

- **Balance tables** (`game/scripts/systems/balance_tables.gd`):
  `CONSUMABLE_MODEL="charges"`, cap 3 (Ch.1), one charge heals
  40% max HP over 2.0 s, drink lock 1.2 s, interruptible, never
  repays ult debt. `FLASK_REFILL_SOURCES` closed list:
  sanctuary rest, meal/cooking rest, death respawn.
  `validate_all()` rejects tuning drift between the `FLASK_*`
  consts and the `HEALING.field_consumable` row, and rejects
  any return of the deleted potion model. Loser deleted:
  `field_poultice` item, Briarford market stock line, and
  `craft_field_poultice` recipe are gone (no shop, no farming,
  no inventory stack). Cleanse tonic remains status-only data.
- **Recovery** (`game/scripts/systems/recovery.gd`): QA
  `consumable_model_override` flag and items model deleted.
  `use_flask()` spends the charge at drink start, refuses
  (spending nothing) on empty/already-drinking/committed
  telegraph/invalid HP/nothing-healable (full HP or ult-debt
  ceiling reached). `tick_flask()` lands heal evenly over 2 s,
  never crossing the ult-debt ceiling; hostile delta is a
  no-op. `cancel_flask()` is the damage interrupt: remaining
  heal dies, charge never refunded. `heal()` refills on
  sanctuary + meal rest only and refuses `field_consumable`
  (`flask_via_use_flask`, no instant-heal bypass).
  `refill_flask()` accepts only the closed source list — shrine
  and healer never refill. `clear_ult_debt()` (death respawn)
  also refills. Fresh flask starts full.
- **Save persistence**: charges + ult debt ride
  `world_deltas.systems` (`recovery` dict + flat
  `flask_charges`/`ult_debt` mirrors) via main
  `_sync_state_from_live`/`_apply_loaded_state`. Load sanitises:
  clamp [0, cap], corrupt present value fails closed to 0,
  missing key (pre-flask legacy save) starts full. Drink state
  is transient and never persisted. Drink start/finish and
  interrupt persist immediately so a spent charge survives quit.
- **Main wiring** (`game/scripts/main_3d.gd`): `try_use_flask()`
  (busy refusal during dialogue/service/title, denied cue on
  refusal, existing `sanctuary_heal` cue on drink — no flask cue
  exists in the registry yet, none invented), `_tick_flask()` in
  `_physics_process`, 1.2 s lock zeroes movement and drains
  buffered attack/dash/skill/ult/form verbs so none fires late,
  any HP drop while drinking interrupts (incl. ult self-damage),
  sanctuary rest + meal-rest service refresh HUD after refill,
  shrine examine explicitly does not refill, death respawn
  refills **only on a successful respawn** (refused respawn
  refills nothing; the pre-existing clear-before-check order was
  fixed for this). Keyboard `flask` action (F) added to
  `game/project.godot`, routed via `_unhandled_input`.
- **HUD count** (`mobile_touch_cluster.gd`, `mobile_hud.gd`):
  always-visible 56dp FLASK touch button on the outer arc
  outside the mash arc (slot 216/212dp; ≥8dp gaps to every
  other button, mirrored layout included), charge pips under
  the label in the existing static draw batch (no extra draw),
  `set_flask_charges()` on cluster + MobileHud, locked/denied
  press state when empty or mid-drink, town context does not
  dim it. Generic "FLASK" verb only — canon name/flavour and
  icon are Neonyne's, not invented.

## Tests (headless, Blazium 0.9.149)

New `game/tests/gdscript/test_d1_flask_cycle9.gd` (8 tests):
balance contract + loser deletion, drink/heal-over-time/lock
timing, interrupt spends charge, refusals, ult-debt ceiling,
closed refill sources (shrine/healer refused, sanctuary/meal/
cooking/death refill), save dict sanitise (clamp/corrupt/
legacy), touch layout gaps/pips/press/locked, and main-level
busy refusal → touch drink → lock drain → damage interrupt →
shrine no-refill → sanctuary refill → meal-rest refill → save
round-trip/legacy/corrupt → death refill.

Stale pins updated: `test_systems_cycle2` (behind-flag test →
production model), `test_systems_progression` (flask reason,
audit model, alchemy lock via cleanse tonic),
`test_main_integration` (model/charges round-trip),
`test_systems_streaming_lane` (comment/reason).

Results (logs in `logs/`):

- `02-d1-flask-test.txt`: **PASS 8 tests / 148 asserts / 0
  failing** (first run `01-…` failed 6 asserts: wake dialogue
  correctly blocked the drink; test now asserts the busy
  refusal explicitly, then closes dialogue — product behaviour
  unchanged).
- `03-test_systems_cycle2.txt`: PASS 8 / 90.
- `03-test_systems_progression.txt`: PASS 7 / 80.
- `03-test_systems_streaming_lane.txt`: PASS 10 / 108.
- `03-test_ui_touch_lane_20261228.txt`: PASS 8 / 205.
- `04-test_main_integration.txt`: PASS 8 / 102.
- `04-test_save01_slots.txt`: PASS 8 / 104.
- `04-test_ui_cycle2_20261228.txt`: PASS 6 / 36.
- `04-test_slice_ui_lane6.txt`: PASS 5 / 28.

Full-suite run: NOT RUN by this lane (parallel lanes were
running suites on the moving tree; integrator/QC to run the
frozen full suite). Device, phone readability of pips,
listening, and human playtest: NOT RUN.

## Owed / open

- Independent code QC (this lane is maker only).
- Canon flask name/flavour/icon + tutorial beat (first charge
  taught after first fight, before shrine) — Neonyne/design;
  not invented here. No drink animation exists (lock + cue
  only); HD-2D drink anim is cast/art lane.
- Dedicated flask audio cue (registry currently reuses
  `sanctuary_heal` / `ui_denied`).
- Tuning falsifiers from the proposal stand for playtest:
  ≥2 charges unspent on first clear = too generous; >50% boss
  deaths at 0 charges with full backtrack = too tight.
- LEDGER D1 row closure is coordinator's (this lane did not
  edit LEDGER/CURRENT).
