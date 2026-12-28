# Combat cycle2 lead — gameplay/combat + balance (2026-12-28)

HEAD 123a049. Finder routes: 07-combat-design + 17-enemy-ai +
48-game-balance; roles 04-gameplay-combat, 18-balance-designer.
Scope honoured: `game/scripts/combat3d/` (not input_buffer.gd),
tests, this evidence dir. `game/scripts/combat/` read-only
interface only. No assets/commit/APK; .github/workflows untouched.
Locks preserved: 3 forms/9 skills/ult floor-1, telegraph >=0.45 s,
cap 3 tokens, max 6 enemies, boss 66/33, buffer 200 ms,
Dual/Dawnbrand@resonance/Sword ch2/Scythe ch4/ult ch8, S2/S3 locked.

## 1. Player-proto direct-call unlock gating — DONE (maker)

Was: main gated input/HUD/restore, but `set_form/cycle_form/
try_skill/try_ultimate` on the proto fired locked verbs for any
arena/direct caller (cycle1 integrator + quest reports).
Now `player_proto.gd` carries ShardForms-parity state
(`unlocked_forms=[DUAL]`, `unlocked_skill_count=[0,1,1]`,
`ultimates_unlocked=false`, `debug_unlock_all=false`) and enforces
it in `set_form` (refuse locked), `cycle_form` (next unlocked only,
Dual-only = refused no-op, Ch.2 skips Scythe), `try_attack`
(locked current form refused), `try_skill` (-1, no cooldown
consumed), `try_ultimate` (refused pre-Ch.8). Dawnbrand is
resonance-only: `unlock_skill(DUAL,0)` refuses, `unlock_dawnbrand()`
grants. Form unlock grants S1 except Dual. Buffered locked
ultimate/skill presses are drained, never fire late after an
unlock lands inside the 200 ms window. Refusals emit
`unlock_denied(verb, form, slot)` for HUD cue wiring.
Arena player sets `debug_unlock_all=true` (QA arena, documented;
normal play never sets it).

### Integrator patch REQUIRED (out of my scope, main_3d.gd)
Until this lands, main's externally-gated Dawnbrand/Sword/Scythe/
ult verbs will be refused by the proto (safe direction: locked,
not unlocked — but a gameplay regression). Exact patch: wherever
main (re)derives story state — `_apply_loaded_state`, new-game,
and after resonance/chapter unlock beats — call:

```gdscript
if quest != null and save != null:
    player.apply_story_unlocks(
        quest.call("story_unlocks", save.get("state")))
```

`apply_story_unlocks` takes the quest `story_unlocks` dict shape
verbatim, replaces proto state, falls a now-locked current form
back to Dual. Also `tools/combat_balance_playthrough.gd` form
table must set `_main.player.debug_unlock_all = true` before its
`set_form(form)` loop — post-change probe PASSes but its
sword/scythe rows silently run as Dual (hits 5/42 identical to
Dual rows, see log 02). Probe PASS is therefore NOT form-TTK
evidence this cycle; see analytic pins below.

## 2. Balance probe rerun + TTK tuning

Baseline (log 01, pre-change): PASS. Frontline TTK 2.9-3.1 s all
forms; boss Dual 23.5 s / hp_lost 66, Sword 20.3 / 22,
Scythe 33.6 / 44; regulars 2.3-2.9 s, bruiser 6.4 s; passive
bruiser intake 96 HP/40 s (not one-shot). Gates (48): regular
1-8 s PASS, boss 15-90 s PASS (probe check is >=10 despite name).

Findings -> applied in form_kit data:
- Scythe basic DPS 25.8 vs Dual/Sword 37.5 (ratio 0.69; canon
  chain DPS ratio scythe/dual = 55/67 = 0.82). Cooldown
  0.62 -> 0.52 s: DPS 30.8, ratio 0.82. Analytic boss basic-only
  19.5 s (Dual/Sword 16.0); probe-observed estimate ~28-29 s
  after overhead. NOT probe-verified (gating, above): NOT RUN.
- Dual reach 2.6 -> 2.9 (canon radius ratio dual/sword 92/108 =
  0.85; was 0.76). Post-change probe (log 02): Dual boss TTK
  23.6 s, hp_lost 66 -> 0. Bot-dependent (dash-out steering),
  not human intake proof; direction is right, magnitude unproven.
- Skill cooldowns aligned to canon §27.3 (see inventory):
  radiant_waltz 9->10, cinder_halo 6->8, emberfall 8->9,
  forgeheart 9->12, umbral 6->12, reapers_toll 8->9.

Proposals NOT applied (need mechanic/canon decision first):
- Canon skill damage (hits x mult x 20 AP: Dawnbrand 44,
  Twinfall 48, Waltz 55, Cinder 32, Emberfall 44, Forgeheart
  24+shield, Umbral 60, Toll 36, Grave Orbit 36) must land WITH
  the canon mechanics, not on current candidate kinds.
- Ultimate: proto 15% HP/8 s/CD20/x1.5 vs canon 8%/12 s/gauge/
  +35%/400% burst. Floor-1 lock holds either way; numbers are a
  design call, flagged not changed.
- Poise: Dual basic poise 8 x 5 hits = frontline pool 40 exactly
  at kill hit, so Dual basics never stagger a frontline before
  death; Sword (16) breaks on hit 3 of 4. Proposal: Dual basic
  poise 8 -> 11 (break on hit 4, one punish hit) — not applied,
  needs playtest feel verdict.

## 3. Enemy AI / poise audit (remnant_dummy, arena)

Fixed:
- WINDUP/ACTIVE had no self-timeout: if arena/main never resolved
  the telegraph, the enemy stuck forever (`can_windup` false).
  Failsafe: telegraph + 0.5 s grace -> RECOVERY. Owner resolution
  still wins (arena/main resolve at expiry).
- `apply_displacement` dragged hyperarmor bruiser/boss off their
  committed telegraph marker (separation already respected this;
  pull/knockback did not). Hyperarmor now refuses displacement,
  returns bool; non-armored pull counterplay unchanged.

Audited, no change (honest state):
- Poise: break resets pool + immunity = break_time + 4 s (no
  stun-lock); regen after 3 s quiet at 25%/s; hyperarmor judged
  at hit time so phase-crossing hit cannot also break poise.
  Armored/immune hits do not reset the quiet timer, so regen can
  run during a long windup sequence — minor, proposal only.
- Boss 66/33: while-loop multi-phase crossing emits per phase;
  stagger window survives phase transition; telegraph floor
  0.45 held in all phases (P2 lane 0.7, P3 slam 0.6).
- Leash: aggro x1.5 hysteresis, RETURN ignores target, home
  arrival full reset, damage re-aggros from IDLE/RETURN.
- Caster kites to preferred 5.5 (range 7); no strafe/orbit —
  readability candidate, not a bug.
- ACTIVE is entered and left in the same arena tick (strike
  resolves instantly): hyperarmor ACTIVE window is effectively
  zero-length. Finding for feel/VFX lane, not changed.
- Launch is visual-only (mesh arc, no state interrupt beyond
  poise). Tied to forgeheart_aegis mechanic mismatch below.
- Counter (radiant_waltz candidate): negates any single hit
  incl. boss, retaliation only wired in arena, not main.

## 4. Skill mechanics vs canon ids inventory (code-side fix)

Was: form_kit ids were working labels (`dual_gap_close` etc.)
found nowhere else; canon ids lived in ShardForms/CombatKit/VFX.
Now ids ARE canon ids, each skill carries `canon_name`, `canon`
{hits, mult, cooldown}, and `mechanic_status:
candidate_mismatch`. Ultimate ids added (`twin_seraphim`,
`cinder_sovereign`, `pale_harvest`). Every mechanic still
mismatches canon — this is inventory truth, not a claim of
implementation:

| Canon skill | Canon mechanic | Proto kind today |
|---|---|---|
| dawnbrand_arc | 2 hits, 150° arc | gap_close dash-strike |
| twinfall_cross | 3 hits, dash-through 3.2u | cross_aoe |
| radiant_waltz | 5 hits, pull-in 360° | counter (negate+retaliate) |
| cinder_halo | shards leave into ring 360° | lane wave |
| emberfall_cleave | burning line | thrust, poise 60 |
| forgeheart_aegis | 14% max-HP shield | launch |
| umbral_lance | pierce lane + mark | sweep AoE + knockback |
| reapers_toll | 360°, marked +50% | pull-in |
| grave_orbit | 4 timed orbit hits | ring + instant burn |
| ultimates x3 | per-form Eclipse Requiem | shared enhance + self-damage |

## 5. Tests (Blazium 0.9.149 headless, --aw-file, logs alongside)

- test_combat_cycle2_lead (new, 9 tests): PASS (92 asserts)
- test_combat3d: PASS (186) · test_combat01_telegraph: PASS (1380)
- test_combat_enemy_lane: PASS (38) · test_enemy01_remnant_boss:
  PASS (5808)
- test_shard_forms: PASS (1685) · test_combat_kit: PASS (149) ·
  test_combat_lead: PASS (55) — interface parity untouched
- Balance probe baseline: PASS (log 01). Post-change: PASS with
  mislabelled form rows (log 02) — form TTK rerun NOT RUN until
  probe debug-unlock patch lands.
- Full autowork suite: NOT RUN (parallel lanes editing tree).
- Device/playtest/listening: NOT RUN.
- Independent QC: owed (maker does not self-QC).
