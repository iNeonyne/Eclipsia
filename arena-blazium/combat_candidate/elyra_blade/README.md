# Elyra crystal blade candidate — Lane B2, resume cycle 1

**Candidate only.** Combat canon **A-114 RULED by user 2026-12-29: ONE
crystal blade in Chapter 1, shards appear on attack only, Dual/Sword/
Scythe forms later, NO idle floating crystals.** Numbers below are
starting defaults to tune, not canon beyond that ruling. Not integrated
into `main.gd`/`main.tscn`/`project.godot` or Lane B files (untouched).
Device/touch/user look verdict **NOT RUN**; independent QC owed.

## The rule, in code
`elyra_blade.gd` state machine: `idle → assemble → swing → recovery →
(idle | next combo step | cooldown)`.

- **Idle/walk/cooldown: no blade, no shards.** `shards_visible()` is
  false and `current_shard_positions()` is *empty* (not faded) — the
  A-114 guarantee is structural, and tests assert it.
- **Assemble** (0.12/0.08/0.10 s): 7 violet/cyan shards fly in from a
  scattered ring and form one blade. No hitbox.
- **Swing** (0.14/0.14/0.18 s): blade sweeps the arc, hitbox live only
  here (layer 16, mask 32), arc polygon = hit volume.
- **Recovery** (0.18/0.18/0.32 s): blade gone, shards disperse and fade.
  Press buffered late in swing (≤0.10 s left) or in recovery chains the
  next combo hit; otherwise a 0.35 s combo window holds the next step
  with shards fully gone.
- **Finisher** → 0.45 s cooldown (Lane B `CooldownTracker`), combo resets.

## Combo numbers (blade_data.gd)
| Hit | Assemble | Swing | Recovery | Damage | Knockback | Arc |
|---|---|---|---|---|---|---|
| 1 | 0.12 | 0.14 | 0.18 | 10 | 140 | 120 px, ±50° |
| 2 | 0.08 | 0.14 | 0.18 | 12 | 160 | 125 px, ±55°, reverse sweep |
| 3 finisher | 0.10 | 0.18 | 0.32 | 18 | 300 | 140 px, ±65° |

Full combo ≈ 1.44 s + 0.45 s cooldown; 40 damage if all three land.
Movement: rooted in assemble/swing, 40% speed in recovery
(`move_speed_factor()`). Aim commits at attack start (no mid-swing
steering). Hit-stop values (0.03/0.03/0.06) ride the `hit_landed`
signal — integrator applies shake/hit-stop; candidate never touches
`Engine.time_scale`.

## Lane B compatibility (read, not edited)
Damage leaves only as Lane B `DamageData.make(amount, &"elyra",
swing_id, knockback)` into `HealthComponent.take_damage`. Once per
target per swing; arc test mirrors Lane B wedge math (squash 0.45).
**Trap found + tested:** enemy `HealthComponent` must be
`setup(hp, 0.0)` — the default 0.60 s i-frames eat combo hits 2–3.
Player i-frames stay 0.60. Blade VFX violet/cyan/gold, **never red**
(red = enemy telegraph only); tests assert no blade colour reads red.

## Forms
Dual/Sword/Scythe exist only as disabled data stubs in `blade_data.gd`
(`enabled: false`, unlock chapter 2/2/3). `try_switch_form()` refuses
everything except the one crystal blade in Chapter 1. No ultimates.

## Touch attack button (touch_attack_button.gd)
Drop-in sibling `CanvasLayer` (does not edit Lane B `touch_controls.gd`):
Attack r64 at `(w-250, h-230)`, multi-touch by `event.index`, signal
`attack_pressed` → integrator connects to `elyra_blade.try_attack()`.
Tests assert no overlap with Lane B Dodge/Interact at 1280×720.
**Recommended final layout after device test:** Attack (primary, r64)
takes the Dodge spot nearest the thumb corner `(w-110, h-130)`, Dodge
shifts to `(w-250, h-230)`, Interact stays. Draw via a `Control` child
using `button_ring_points()`; `cooldown_fraction` drives the sweep.
Keyboard/pad: integrator adds `attack` action to InputMap (J / pad X
suggested); `elyra_blade._unhandled_input` already funnels it, guarded
by `InputMap.has_action`.

## Integrator checklist
1. Add `ElyraBlade` node under player; set `facing_angle` from movement.
2. Enemy hurtbox on layer 32 (dummy has none yet); physics overlap
   calls `try_hit(...)` — live-scene overlap proof still owed.
3. Enemy health `setup(hp, 0.0)`; player health keeps 0.60 i-frames.
4. Connect touch `attack_pressed` + InputMap `attack` → `try_attack()`.
5. Apply hit-stop/shake from `hit_landed`; HUD cooldown from signals.

## Test
```
cd ~/workspace/Eclipsia/arena-blazium
~/workspace/tools/bin/blazium --headless --path . \
  --script res://combat_candidate/elyra_blade/tests/test_elyra_blade.gd
# RESULT pass=61 fail=0, exit 0 (Blazium 0.9.149)
~/workspace/tools/bin/gdlint combat_candidate/elyra_blade/*.gd \
  combat_candidate/elyra_blade/tests/*.gd
```
Lane B suite re-run after this lane: `pass=38 fail=0` (untouched).
Known noise: headless exit RID leaks for test-created nodes, same as
Lane B. In-engine screenshot **NOT RUN** — diagram proof only
(`studio/evidence/resume-cycle1-laneB2/blade-timeline.png`).
