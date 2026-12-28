# Systems / streaming / save-adjacent lane — 2026-12-28

Scope: `game/scripts/systems/`, `game/scripts/streaming_coordinator.gd`,
`game/scripts/telegraph.gd`, `telegraph_manager.gd`, `telegraph_pool.gd`,
`game/scripts/combat/` (not combat3d/input_buffer), related tests.
HEAD `ead539c` + parallel-lane uncommitted work (main_3d, elyra,
save_game, shard_forms, input_buffer, telegraph_marker_3d, .github —
not touched). No assets, no commit/push/APK. Blazium 0.9.149 headless,
mobile-only Android target (device NOT RUN).

## Headline finding: token budget mismatch (fixed)

Main's new budget (uncommitted main_3d): bruiser/boss major windup
costs **2 tokens**, others 1, cap **3 tokens**, grant spacing 0.3 s.
TelegraphManager / TelegraphPool / TelegraphDirector counted every
telegraph as 1, so 3 majors (6 tokens) passed their cap. All three
now take an optional `token_cost` (default 1, backwards compatible),
enforce `tokens_used + cost <= 3`, and expose `tokens_used()` /
`telegraph_tokens_used()`. `active_*_count()` still counts
shapes/holders. Re-acquiring a held token at a higher cost re-checks
the budget. Integrator must pass `int(enemy.attack_params()
["token_cost"])` and must not double-budget (main's own
`_telegraph_tokens_used()` AND manager) for the same windup.

## Other fixes

- Manager enemy cap is live-only (dead hp<=0/NaN never registers,
  death frees the slot); director auto-registers telegraph owners so
  a 7th live enemy cannot bypass <=6; dead/freed owners free their
  telegraph token immediately (no tick required).
- Boss phases 66/33: thresholds verified in telegraph/director/
  manager helpers; non-finite HP fraction is phase 1, never 3;
  double-threshold crossing lands phase 3 and cancels the telegraph.
  Poise interface (combat3d, read-only): hyperarmor bruiser/boss
  windups resist poise break; phase crossing -> RECOVERY and poise
  break -> STAGGERED both leave WINDUP, which main/arena use to
  cancel the marker and free the token. Consistent, no change.
- Streaming/fast-travel: failed `claim_chunk` (failure cooldown) no
  longer leaks the pin (pinned chunks never unload); empty pin reason
  reported as `empty_reason`, not `unknown_id`; cache-hit / resident
  claims emit `chunk_activate_requested` (previously no signal ever
  fired, fast travel would wait forever); queued claims start the
  threaded adapter when auto mode was enabled late; plan
  deactivate/cancel now emit `chunk_deactivate_requested` /
  `chunk_load_cancelled` and hide/disable auto instances; threaded
  load with no `chunk_root` (or non-scene) fails loudly instead of
  marking LOADED with no instance (already_loaded soft-lock);
  NaN focus/delta and freed player/save guards.
- Systems guards: NaN status buildup no longer triggers instantly,
  NaN/negative ticks don't wedge status/cooking/VFX timers, NaN/INF
  XP and NaN save values don't poison progression, heal never lowers
  HP when the ult-debt ceiling sits below current HP, negative
  ingredient counts are invalid (not free passes), unknown rest kind
  cannot forge hearth healing, perf audit ignores hidden CanvasItem
  (Node2D) subtrees, triangle cache is WeakRef-guarded against
  instance-id reuse.

## Tests (PASS)

New `game/tests/gdscript/test_systems_streaming_lane.gd`: 10 tests,
108 asserts, PASS (`logs/01-*.log`). It first caught a real prune bug:
typed-array `filter` lambdas cannot receive freed holders (conversion
error) and the untyped result cannot assign back — manager/director/
pool prunes are manual Variant loops now.

Existing related suites, all PASS (`logs/02-*.log`, `logs/03-*.log`):
streaming_coordinator 1, combat_telegraph_vfx 19, systems_progression
7, systems_perf_budget 3, resource_streaming 13, combat_kit 17,
ch1_code_qa 10, combat01_telegraph 8, enemy01_remnant_boss 10.

Baseline note: first run before import had 0 tests (no global class
cache, exit 0 — a false green, `logs/00-baseline-streaming.log`).
`--import` timed out at 300 s / 49% reimport (`logs/00-import.log`,
exit 124); class cache from parallel work let tests run. Import
completion NOT RUN here; generated `.import` files left untouched
for the integrator (asset lane).

## NOT RUN / risks

- Device/Android, threaded-load seam hitch, residency: NOT RUN.
- `tick_chunks()` is still integrator-driven (physics tick only runs
  the 2D cell core); main/world lane must call it after
  `set_focus_3d()` or chunk streaming stays inert.
- Auto threaded adapter still does not apply save deltas or call
  `chunks.activate()` — integrator owns delta-then-activate order.
- Director auto-register: boss counts toward the 6 (arena parity);
  manager keeps boss+adds outside its registry per its header.
  Integrator picks one model per encounter, not both.
- Recovery ult-debt ceiling fix is unreachable until
  `CONSUMABLE_MODEL` is decided (field consumable refused today).
