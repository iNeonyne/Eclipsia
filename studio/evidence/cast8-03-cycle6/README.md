# CAST8-03 damage-state selection — cycle6 (maker lane, code only)

Date: 2026-12-28. Ticket: CAST8-03 from
`studio/evidence/cast8dir-cycle3/README.md` (P0 damage variants
absent end-to-end). **No art created or edited, no git
add/commit/push, no `workflows/` edits.** Maker only —
**independent QC owed; makers never self-QC.** No visual /
device / playtest / listening verdict is claimed; all NOT RUN.
Working tree already carried other lanes' uncommitted changes
(incl. in two files touched here); this lane's edits are the
CAST8-03-marked blocks below.

## Premise (asserted in tests, flips loudly when art lands)

No runtime damage art exists: no Elyra
`atlas/elyra_<action>_body_d1|d2.png` page for any of the 12
actions, no enemy `<id>_damage_spriteframes.tres` overlay for
any of the 8 cast_ch1 ids. Selection therefore falls back to
base anims today and the status strings say so — nothing is
tinted/faked into a pretend robotic reveal or crack overlay.

## What was implemented

### Shared resolver — `game/scripts/hd2d/damage_variant.gd` (new, +`.uid`)
`Hd2dDamageVariant`, pure logic, no nodes/assets:
- Tiers: 0 base, 1 D1 at HP frac **≤0.50**, 2 D2 at **≤0.25**
  (enemy ≤50/≤25 spec; Elyra reuses the same thresholds as a
  tuning proposal in one place until design locks separate
  integrity numbers — callers can pass their own).
- **Hysteresis**: damage direction applies at the threshold;
  healing must clear threshold **+0.05** to step back down
  (52% holds D1, 56% clears; 28% holds D2, 31% → D1), so HP
  hovering at a threshold cannot flicker the variant.
  Multi-tier jumps apply in one call both ways. NaN keeps the
  current tier; invalid HP/max reads as full (never claims
  damage art on bad numbers).
- Variant naming contract for the art tickets:
  anim `<state>_<dir>_d1|_d2`; Elyra body page
  `atlas/elyra_<action>_body_d1|d2.png` (same 256×384 grid /
  row order); enemy overlay set
  `cast_ch1/<id>_damage_spriteframes.tres`.
- A variant state counts present only with **all 8 dirs**
  (≥1 frame each); partial = absent, never half-merged, so
  facing changes can't pop variant↔base.
- `resolve_state_anim` falls back **tier-by-tier**
  (D2 absent → D1 → base) and reports `tier_used`/`fell_back`;
  `status_for` gives honest strings: `d0:base:idle`,
  `d1:variant:idle`, `d2:fallback_d1:walk`,
  `d1:fallback_base:hurt`.
- `merge_variant_anims(dst, src, dirs)` copies complete
  `*_d1/*_d2` anims from an overlay set (speed/loop/frame
  durations preserved, never overwrites).

### Elyra — `game/scripts/hd2d/elyra_hd2d_controller.gd`
- `set_damage_state(0|1|2) -> damage_status`,
  `set_hp_fraction(frac)`, `set_health(hp, max)`;
  `damage_state` / `damage_tier_used` / `damage_status` vars.
- `bind_player` now also hooks `health_changed` (initial sync
  from `hp` + `max_hp`/`MAX_HP`, disconnect on unbind).
- Body layer resolves `<action>_<dir8>[_d1|_d2]`; D1/D2 body
  **pages load on demand if present** (absent pages cached,
  streamed-group release also drops variant anims/pages).
  `merge_damage_variant_frames(overlay)` is the `.tres` route.
- **Shard layer is never variant-swapped** — exactly 12
  crystals invariant (D2 halo flicker stays separate art).
- Tier change preserves `_anim_t` phase: no clip restart.

### Enemy — `game/scripts/combat3d/enemy_sprite_layer.gd`
- `set_damage_tier(0|1|2)`, `set_hp_fraction(frac)`;
  `damage_tier` / `damage_tier_used` / `damage_status` vars.
  Existing `status` (`bound:<id>…`) format unchanged.
- Resolution runs on the **played** visual state (caster
  windup plays idle, so `idle_d1` is what tier-1 windup
  resolves to), via static `anim_for_damage(...)`.
- `bind()` merges `<id>_damage_spriteframes.tres` **if
  present** (bound set duplicated first; shared loaded
  resource never mutated; `:damage_anims=N` appended to
  status only then). `merge_damage_variant_frames` seam for
  tests/future routes.
- Anim switches preserve frame + sub-frame progress
  (`_play_preserving`): no restart on tier/sector change.
- Boss phase behaviour unchanged (recorded, no fake swap;
  single-direction p2/p3 set still unwired).

### Dummy — `game/scripts/combat3d/remnant_dummy.gd` (minimal)
- `_sync_damage_tier()` pushes `hp_frac()` into the layer on
  HP loss (before anim refresh), revive (full HP → tier 0),
  and sprite (re)bind; mirrors `damage_tier`/`damage_status`.
  Capsule-fallback enemies record tier + honest status too.

## Tests — `game/tests/gdscript/test_cast8_03_damage_variant.gd` (new, +`.uid`)

7 tests, fake 4×4-texture variant sets (logic stand-ins, not
art): thresholds/hysteresis edges, resolver fallback chain +
status strings, partial-variant rejection, real-tree no-art
premise, Elyra fallback→fake-D1/D2 switch (shard anim +
crystal count invariant, phase preserved), Elyra
`health_changed` hook + unbind, enemy fallback→fake-overlay
switch (frame preserved, revive clears, capsule records),
partial-set played-state resolution.

Run (Blazium headless, test copied to a temp `--aw-dir`,
removed after; one warm `--import` to register the new
`class_name`/uids):

- CAST8-03 alone: **7 tests, 114 passing asserts, 0 failing**.
- Neighbour regression (cast8-01 + elyra residency + enemy01
  boss + hd2d character + cast8-03): **45 tests, 6,793
  passing asserts, 0 failing**.

Full suite NOT RUN this lane.

## Art tickets this unblocks (still owed, not done here)

1. Elyra D1/D2 body pages per action (at minimum
   idle/walk/hurt 8-dir per audit) at
   `game/assets/characters/elyra_ch1/atlas/elyra_<action>_body_d1|d2.png`
   — drop-in, no code change; the no-art premise test will
   fail loudly to announce arrival.
2. Enemy overlay sets `cast_ch1/<id>_damage_spriteframes.tres`
   with `<state>_<dir>_d1|d2` (idle/walk/attack/hurt/death).
3. Boss phases 8-dir set (CAST8-01/03 remainder) and D2 shard
   halo layer remain separate.

## Honest verdict

Selection plumbing: **maker-complete, QC owed**. Damage
*visuals*: **FAIL/absent** (no art) with clean, honestly
reported base fallback. Visual/device/playtest/listening:
**NOT RUN**.
