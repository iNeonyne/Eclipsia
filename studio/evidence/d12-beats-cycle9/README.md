# D12 S2/S3 milestone beats — cycle 9 (maker evidence)

Maker only. Independent code QC **owed** (maker ≠ QC). Device /
playtest / listening verdicts: **NOT RUN**. No git add/commit/push,
no `workflows/` touched, no asset edits.

## Definition found (and the ambiguity, flagged)

No document names authored beats that grant S2/S3. Sources read:

- `studio/LEDGER.md` D12: pre-built `skill_milestones` save field
  (tier 0/1/2, legacy all-zero, corrupt locks), `story_unlocks`
  reads it, "no beats granted/invented, ShardForms read still owed".
- `studio/DECISION-PROPOSALS-CYCLE2-2026-12-28.md` D12: recommends
  option B (dedicated save field, stable generic placeholder IDs
  e.g. `milestone_s2`/`milestone_s3` in code/tests only, never
  player-facing; authored beat → idempotent once-only logged grant
  API → save field; derive fail-closed; old saves empty; backfill
  none until a mapping table is approved). Decision items left to
  Neonyne: which beats, A vs B, backfill.
- Canon `story/gdd-canon.md` §27.2/§28.1 + `story/crystal-forms/
  DESIGN.md`: S2/S3 unlock by crystal upgrade / skill-tree
  milestones in the same arc as the form, **player-paced with
  resonance flavour only, never scripted story beats**; exact nodes
  = progression ticket (still owed). Ch.1 is Dual + Dawnbrand only.
- Ticket C2-S23-01 scope OUT: inventing milestone beats/chapters/
  names; grind/counter unlocks; chapter-number backfill.

**Ambiguity flagged:** user approval (2026-12-28) is taken as
approving proposal B's engineering shape. The canon nodes/beats
themselves remain unnamed in every doc, so none were invented: no
authored beat, dialogue line, or player-facing text was added, and
no Ch.1 data grants a milestone. What landed is the complete grant
path an authored beat will call. If approval instead meant specific
named beats, they are not in the repo and this lane needs them.

**Shape divergence, kept deliberately:** proposal B sketched a
`crystal_milestones: []` ID list; the pre-built, ledger-acknowledged
shape is per-form `skill_milestones` tiers. Kept the tiers (no
schema churn, existing tests/derivation intact) and layered stable
beat IDs on top.

## Implemented

- `game/scripts/quest_second_bowl.gd`
  - `MILESTONE_BEATS`: six placeholder beat IDs
    `milestone_<form>_s2|s3` (dual_blades/sword/scythe) → form,
    tier 1/2, mirror flag `flag_milestone_<form>_s2|s3_done`.
    IDs append-only (renaming orphans mirror flags in saves).
  - `grant_milestone_beat(state, beat_id)` — the only S2/S3 grant
    path. Idempotent/once-only (`granted=true` exactly once, replay
    is no-op success `already_granted`); S3 before S2 refuses
    (`requires_s2_milestone_first`, nothing recorded); unknown ID
    fails closed. Writes tier + mirror flag; derivation never reads
    the flag, so flag-without-tier unlocks nothing. Beat earned
    before form/S1 unlock records but stays hidden in
    `story_unlocks` until S1 lands (never leaks Dawnbrand Arc).
  - Dialogue hook: a main-chain trigger rule may declare
    `grants_milestone_beats`; `on_dialogue_finished` pre-validates
    (unknown ID / S3-without-S2, counting same-list grants) and
    refuses the whole finish atomically on data drift, else grants
    with the beat and reports the beat ID in `applied` only when
    the tier rose (caller's once-only presentation/log token).
    Replay of an already-seen sequence never backfills a grant
    added to data later (backfill policy: none). Side sequences
    grant via `grant_milestone_beat` directly.
  - No Ch.1 trigger rule declares a grant (asserted in tests), so
    the Ch.1 route is unchanged: S2/S3 locked throughout.
- `game/scripts/save_game.gd`
  - `grant_skill_milestone(state, form_id, tier)` static grant over
    a state dict; instance `record_skill_milestone` delegates
    (existing API/tests unchanged). Whole field rewritten sanitised:
    corrupt tiers on other forms lock to 0 rather than being
    carried forward; unknown form keys drop (validate parity).
- `game/scripts/shard_forms.gd` (the owed ShardForms read)
  - `apply_story_unlocks(unlocks)` mirroring the 3D proto: replaces
    forms/slot counts/ultimate from `story_unlocks(state)`, corrupt
    slot values lock instead of coercing, locked current form falls
    back to Dual. Integrator call-site in the 2D path still owed
    (no current caller of `unlock_dawnbrand` either); 3D path
    already syncs via `main_3d._sync_story_unlocks`.

Not done / owed: canon progression nodes (which crystal/tree nodes
grant each beat, any cost/material), authored beat content or
presentation, HUD change (3D HUD already gates on `can_use_skill`),
2D integrator call-site, independent QC, device/playtest.

Open canon question for Neonyne: grant is not chapter-gated
(derivation gates usability per form/S1). A future authored Dual
beat placed in Ch.1 would unlock Dual S2/S3 in Ch.1; current data
declares none. If Ch.1 must hard-lock S2/S3 regardless of beats,
that is a one-line gate once decided.

## Tests (Blazium 0.9.149 headless, `--aw-file`, per-run save prefix)

Test-first: new suite run before implementation = parse error,
0 tests (red). After:

| Suite | Tests | Asserts | Result |
|---|---|---|---|
| `test_d12_milestone_beats_cycle9` (new) | 5 | 65 | PASS |
| `test_dialogue_walk_ch1` (route walk) | 6 | 459 | PASS |
| `test_quest_dialogue_lane` | 9 | 89 | PASS |
| `test_systems_cycle2` | 8 | 90 | PASS |
| `test_integrator_cycle2` | 4 | 63 | PASS |
| `test_shard_forms` | 15 | 1685 | PASS |
| `test_save_game` | 14 | 79 | PASS |
| `test_dialogue_trigger_coverage` | 8 | 206 | PASS |

New suite covers: grant idempotence/order/unknown-ID, mirror flag,
per-form independence, pre-resonance record without S1 leak,
Ch.2-gated Sword S2, save round-trip, legacy no-backfill, corrupt
lock + clean rewrite, dialogue trigger grant + atomic refusal +
no-backfill replay, no Ch.1 grant declared, ShardForms sync
replace/corrupt/fallback.

Headless route: `game/tools/run_blazium.sh playthrough` —
**PLAYTHROUGH PASS** (full Ch.1 chain incl. Second Bowl, chapter 2
advance, `no_teleport_max_step_lt_0.5m`, max_step 0.397 m).

## Files changed (unstaged, on top of prior staged lane work)

- `game/scripts/quest_second_bowl.gd` (+116)
- `game/scripts/save_game.gd` (+20/−6)
- `game/scripts/shard_forms.gd` (+39)
- `game/tests/gdscript/test_d12_milestone_beats_cycle9.gd` (+ `.uid`,
  engine-generated)
- this evidence file
