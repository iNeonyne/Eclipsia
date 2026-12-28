# Systems / save / streaming cycle2 — QC-B majors follow-up

HEAD `123a049`, moving tree (parallel lanes active). No assets, no
commit/push/APK, `.github/` and `.import` untouched.
Scope note: two named QC-B fixes live outside the listed scope —
`game/scripts/combat/telegraph_director.gd` (prune redraw) and
`game/scripts/telegraph_manager.gd` (revive cap) — edited
minimally because the task named those fixes; flagging for QC.
`sanctuary.gd` needed no change (pos contract is in save_game).

## Fixes

1. **claim_chunk already_active** (`streaming_coordinator.gd`):
   `request_load` returns `"already_" + state`, so an ACTIVE chunk
   reported `already_active`, which the claim match missed — no
   activation signal, fast travel would wait forever. Now emits
   `chunk_activate_requested` (+ auto instance show/enable) like
   cache_hit/already_loaded/already_dormant.
2. **Failed-claim pin refcount**: pins are a reason *set*, not a
   refcount. A failed claim unpinned unconditionally, stealing a
   pre-existing pin held under the same reason. Claim now records
   whether the reason pre-existed and only rolls back its own pin.
3. **Director prune redraw** (`telegraph_director.gd`):
   `_prune_active()` erased dead owners without `queue_redraw()`;
   pruning the last record left the shape painted forever
   (`_process` only redraws while active non-empty) — drawn shape
   with no strike. Prune and tick-dead-erase now redraw.
4. **Manager revive cap recheck** (`telegraph_manager.gd`, same
   fix in director): registered enemy dies (slot frees, replacement
   registers), revives while still in the registry —
   `register_enemy` returned true early, reaching 7 live. Now
   rechecks: if live count exceeds cap, the revived enemy is
   evicted (manager also releases its token), incumbents keep
   slots; it may re-register once a slot truly frees. Director
   telegraph auto-register cannot bypass either.
5. **sanctuary_pos fallback update** (`save_game.gd`): respawn
   fallback re-anchored `sanctuary_id` but kept the unknown
   anchor's `sanctuary_pos`. Now cleared to `[]` (= use fallback
   sanctuary's own respawn point) in state and result. Same bug
   class in `set_respawn_sanctuary`: re-anchoring to a different
   id without a valid pos clears pos (same-id rest keeps it).
   `validate()` now preserves explicit `[]` instead of
   resurrecting default coords under the new id. One stale
   expectation in `test_save_game.gd` updated to the new contract.
6. **Consumable model prep behind flag** (decision pending, safe):
   `CONSUMABLE_MODEL` stays `"undecided"`; production refusal
   unchanged, nothing in game code enables it. Implemented both
   candidates in `SysRecovery.use_field_consumable()` behind
   `consumable_model_override` (QA flag, default `""`):
   `items` consumes one `field_poultice`, `charges` spends a
   flask charge (`CONSUMABLE_CHARGES_MAX=3` [Proposal]) refilled
   on sanctuary rest. Consume-on-success only (committed
   telegraph / invalid HP never eat it; landed heal never free);
   ult-debt ceiling applies; `none`/invalid refuse cleanly.
   Balance validator pins the item id/category + charges cap.
   When Neonyne decides: flip the const, wire the call site +
   persistence of charges/inventory (integrator), delete loser.
7. **S2/S3 milestone save fields** (`save_game.gd`):
   `skill_milestones: {dual_blades, sword, scythe}` tier 0/1/2
   (1=S2 slot1, 2=S3 slot2; S1 stays derived from
   resonance/chapter, never stored). Default + legacy saves
   validate all-zero (locked, not invented); corrupt tiers
   (1.5/"2"/true) lock rather than truncate into an unlock;
   out-of-range clamps; unknown forms dropped. API:
   `SaveGame.skill_milestone(state, form)`,
   `has_skill_milestone(state, form, slot)`,
   `record_skill_milestone(form, tier)` (one-way, true only on
   rise), `get_skill_milestone(form)`; included in
   `slot_summary`. **Integrator/quest lane still must wire**
   `SecondBowlQuest.story_unlocks` + shard_forms to read it —
   those files were out of scope; S2/S3 stay locked in game
   until then, now with an honest save source to read.

## Tests

New `game/tests/gdscript/test_systems_cycle2.gd`: 8 tests
(already_active activation, pre-existing pin, director prune,
manager revive, director revive, sanctuary_pos fallback,
milestones, consumable flag) — PASS. Note: `queue_redraw()` is
not observable headless; the prune test pins the record-drop
behaviour the redraw hangs off, redraw itself is code-inspected.

Full Autowork suite (moving tree, point-in-time):
494 tests, 37580 passing asserts, **1 failing assert** —
`test_integrator_wiring_20261228::test_settings_consumers`
(`assert_almost_eq` 1.0 vs 0.5), parallel UI lane, not this
lane's files. All save/streaming/systems/telegraph suites PASS.
Excerpt: `logs/01-test_systems_cycle2-excerpt.log`.
Device/Android, threaded-load residency: NOT RUN.
Independent QC owed (maker does not self-QC).
