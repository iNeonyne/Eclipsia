# Gate 1A cycle 12 — G5 remaining + flask assert (2026-12-28, maker)

> **Gate 1A: still 0/2. G5 NOT PASS overall. Chapter 1 NOT READY.**
> S-10 separation leg PASS headless; S-12 services plumbed but
> **NOT PASS** (spec below). Device / playtest / listening /
> Neonyne verdicts: **NOT RUN**. No git add/commit/push;
> `workflows/` untouched; no asset edits. **Blue allowed (D21).**
> **Independent QC owed** — maker cannot QC own code.

Tree: HEAD `6dff073a…`, dirty 571 → 583 entries (parallel lanes;
**not frozen**). Blazium 0.9.149.release. `logs/00-env.txt`,
pre-edit hashes `logs/00-pre-edit-sha256.txt`. One import refresh
(`logs/00-import.log`) was needed for a parallel lane's new
`CastResidency` global class; first runs also hit that lane's
mid-edit parse error in `elyra_hd2d_controller.gd:470` (2 failing
asserts = that parse error only) — rerun after it landed: clean.

## Proof run (headless, `--aw-file`, prefix-isolated slots)

| Proof | Verdict | Evidence |
|---|---|---|
| `test_save02_main_death` (flask asserts added) | **PASS** 3 tests / 40 asserts (was 34) / 0 failing, exit 0 | `logs/01-test_save02_main_death.log` |
| `test_gate1a_g5_cycle12` (new: S-10 + S-12) | **PASS** 7 tests / 62 asserts / 0 failing, exit 0 | `logs/01-test_gate1a_g5_cycle12.log` |
| Regression targeted (8 files) | **PASS** all exit 0: save01 8/104, save_corpus 21/47, save_game 14/79, gate1a_g5_g11_cycle11 10/323, quest_dialogue_lane 9/89, systems_cycle2 8/90, narrative_objectives_save_slots 6/89, ui_front_end 5/24 | `logs/02-regress-*.log` |
| Full autowork suite | **NOT RUN** by this lane (frozen rerun + QC owed) | — |

## Flask assert (QC gap closed)

`test_save02_main_death.gd`: death-ok now drains flask to 1 charge
pre-death and asserts refill to cap live **and** persisted
(`world_deltas.systems.flask_charges`); refused-respawn asserts
flask stays at 1 (in-session wake, no sanctuary, no refill);
no-save death asserts empty flask refills (full restore).

## S-10 autosave/manual — docs clear, implemented

Doc05 is explicit: "Autosave: own slot, safe boundaries,
throttled, never clobbering manual saves or mid-combat"; doc06
Save row: "autosave never clobbers manual saves". No ruling
needed for the separation itself, so it is implemented:

- `SaveGame.autosave_path/save_autosave/load_autosave/
  clear_autosave/load_slot_with_autosave` — each manual slot gets
  a disjoint autosave file (prefix-isolated in tests like slots).
- `Main3D._persist(confirm)`: `confirm=true` (sanctuary rest,
  slot claim, save-and-title) = MANUAL → slot file;
  `confirm=false` = AUTOSAVE → autosave file only.
  `last_persist_kind` records which landed.
- Continue/Load merges: newer valid wins (`saved_at_unix`, tie =
  autosave — it is written after the manual it follows in a
  session; new-game claim clears the autosave so no stale
  profile can tie-win). Corrupt manual + valid autosave recovers
  from autosave, `recovered=true`, `save_kind="autosave"`.
- `slot_summary` reflects the merged load; autosave-only slot is
  `recovered`, never `empty`. Slot delete + new-game claim clear
  the autosave too.
- Asserted: manual file byte-identical across an autosave;
  autosave progress loadable via merge; manual alone unchanged;
  corrupt-manual recovery; paths disjoint; invalid slot refused.

**S-10 verdict: PASS headless for the §8 bullet** ("autosave
never clobbers manual saves"). Remaining doc05 legs **NOT
implemented**: throttle, safe-boundary/mid-combat gating,
rotating backup ring + checksum. Those need tuning/ruling
values, not invented here.

## S-12 sanctuary repair / skill-reset — defined in principle, NOT PASS

Docs define the services: doc00 §13 sanctuaries provide
"healing, repair, saving, skill management, skill-tree resets,
fast travel"; doc01/doc02 "skill-tree resets (resets only
here)"; doc03 "Sanctuary rest = full heal/repair" and "**Free
respec at sanctuaries; crystal ranks permanent**". Implemented
to that definition:

- `Sanctuary.SERVICES` closed list += `repair`, `skill_reset`
  (sanctuary only; shrine refused; discovery required).
- `Main3D.try_sanctuary_service(service, sanctuary_id)`:
  guards unknown service / not-a-sanctuary (incl. shrine ids) /
  not-discovered / in-combat, every verdict recorded in
  `last_sanctuary_service_result`, refusals change nothing.
  - `repair`: full restore via recovery `sanctuary_rest`
    (HP to max, ult debt repaid, flask refilled), free.
  - `skill_reset`: free (`cost=0`), preserves
    `skill_milestones` verbatim (they are the crystal ranks).
- Stub UI: `ServiceScreen.open_sanctuary(id)` sanctuary mode
  with Repair / Reset-skills rows routing through
  `service_requested` → main (never vendor-paid); asserted
  end-to-end headless.

**Why S-12 is still NOT PASS (spec for the remaining work):**

1. **No allocatable skill state exists.** There is no skill-tree
   point allocation anywhere in save/systems to refund;
   `allocations_reset=0, allocation_system="none_yet"` is
   reported, not faked. When allocation lands, reset must
   refund it here and only here, milestones untouched.
2. **No crystal-integrity pool in the 3D main path.** Integrity
   + repair energy live in 2D `elyra.gd` (`heal_full` repairs
   integrity); `Combat3DPlayerProto`/`SysRecovery` have no such
   pool, so repair's integrity leg reports
   `integrity_modelled=false`. Porting the pool is a systems
   decision (separate pools per doc03), not a sanctuary ticket.
3. **Stub UI unreachable in live play.** Sanctuary interact
   still rests immediately; opening the menu from interact is a
   UX ruling + playtest leg (device NOT RUN).

## G5 remaining after cycle12

- S-10: separation PASS headless; throttle/combat gating owed.
- S-12: NOT PASS per spec above (allocation state, integrity
  pool, live UI reachability).
- Frozen-tree full suite + independent QC + device legs NOT RUN.
- Integrator: GATE-MAP/roadmap/CURRENT sync (not edited here).
