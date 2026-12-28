# 77 — Targeting, Soft Lock & Aim Assist (touch iso)

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, 120). QC:
> independent code QC; no independent art-QC gate — Neonyne's look
> verdict decides art. Draw tiers are single-source in
> [BOUNDARIES.md](BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this file.
> Topics own rules/numbers; roles own RACI/handoffs. Older numbers,
> directions and snapshots below are superseded/historical where
> they conflict with this header. NOT RUN gates: owner is this
> topic's owner (BOUNDARIES) with the companion role; unblock =
> named evidence (in-engine capture / device run / Neonyne verdict
> as the gate states), never intention.

> Owner (BOUNDARIES): target selection/priority, soft-lock cone,
> magnetism, manual-aim drag, target switching, aim feedback/haptics.
> 07 owns combat rules, 42 interaction targeting, 29 touch layout,
> 60 hit mechanics, 25 feel/buffer. Scout gap 2026-12-27: "lock-on"
> in only 2 files. Labels: [Canon] [Sourced] [Proposal]. Gates NOT RUN.

## 0. Verdict

On glass, aiming is the hardest part of action combat [Sourced]:
solve it with three layers that work together — **tap = soft-target
the right enemy, drag = aim by hand, tap-enemy = hard lock for the
one dangerous target** — and always a way out (cancel zone). The
player should blame their decision, never the targeting, when a hit
lands on the wrong enemy. No hard lock-on camera: fixed iso rotation
(50) means lock affects facing/attacks, never camera orbit.

## 1. The three layers

| Layer | Input | Behaviour |
|---|---|---|
| Soft target (default) | tap attack/skill | pick best enemy by priority (§2), face + step toward it (magnetism §3) |
| Manual aim | drag from skill button | ground line/circle preview, release fires; drag to cancel mark aborts [Sourced] |
| Hard lock | tap enemy portrait/body region or lock button | attacks/skills prefer locked target until dead/out of range/toggled off |

- Tap vs drag threshold and 200 ms input buffer are canon/25/42;
  targeting must respect buffered inputs — a buffered skill re-evaluates
  its target at execution, not at press.
- Manual aim always overrides soft target; hard lock never overrides
  a manual drag. Priority of intent: drag > lock > soft.
- Dash aims by movement stick direction, never by target (07); dash
  through/away from lock must feel free, lock re-acquires after.

## 2. Target priority (deterministic, explainable)

Score candidates in range + facing cone; pick highest. [Proposal]
weights, tuned by playtest, order of importance:

1. Hard-locked target (if valid).
2. Enemy currently telegraphing / casting interruptible (76 tell) —
   hitting the threat is usually the intent.
3. Facing-cone centrality (angle from Elyra facing / stick direction).
4. Distance (nearer wins; reach per form: Dual short, Sword lane,
   Scythe ring — 70 allocations, 07 ranges).
5. Lowest HP% only as tiebreak [Sourced pattern], never primary —
   finishing fodder while a caster lives feels like a bug.
6. Last-attacked stickiness: small bonus so combos don't hop targets
   between hits unless a higher rule fires.

Exclusions: dead/dying, untargetable phases (18), behind full cover
for ranged skills (line-of-sight check 60), NPCs/companions (47),
puzzle nouns unless skill declares puzzle verb (75). Boss is always
a valid candidate; adds never steal lock from boss automatically.

## 3. Magnetism & facing

- Soft-lock cone [Proposal 35–50°] and reach extension ~1.2× weapon
  reach, startup slide ≤0.5 m toward target [Sourced heuristics] —
  enough to forgive touch imprecision, never teleporting Elyra
  across the arena or through collision (60 swept movement).
- Facing snaps at attack startup, then tracks only within a small
  arc during the swing; whiffing past a dodging enemy stays possible
  (skill expression, 25 frame data).
- Form differences: Dual Blades strongest magnetism (short range),
  Sword lane-lock (targets along the lane), Scythe ring (centre on
  Elyra, targeting only picks facing). Ultimate: lock-assisted,
  never auto-homing to a new target mid-cast.
- Projectiles: mild homing only where skill declares it; manual-aim
  projectiles fly true. Homing strength is data (56), capped so
  enemy dodge/telegraph fairness (07) survives.

## 4. Switching & losing target

- Flick right stick area / tap lock again = cycle to next priority
  target; switch is instant, shown by reticle move + tick sound.
- Target dies: lock clears, soft target re-picks next input; combo
  continues toward facing if no candidate (never spins Elyra 180°
  uncommanded).
- Target leaves range/LOS: lock holds [Proposal 1.5 s] with dimmed
  reticle, then clears. Streaming unload (20) clears cleanly.
- Reticle: small shape under/at target (not colour alone, 51),
  distinct for soft (subtle, only during attack) vs hard lock
  (persistent). No reticle clutter on every enemy.

## 5. Feedback & haptics

- Hit confirm: sound + tiny hitstop (25) + optional haptic tick;
  target-switch tick; lock-on thunk; manual-aim preview uses ground
  shape matching the real hit area (60) — preview lying is a defect.
- Haptics: [Proposal] 3 strengths only (tick / hit / heavy-break),
  settings toggle + strength (83), never on every DoT tick (76),
  respect Android vibration permission/absence gracefully (38).
- Wrong-target complaint is a bug class: log target scores in dev
  builds (84) so playtest reports are diagnosable, telemetry event
  `target_switch_manual` rate as quality signal (23).

## 6. Settings (player-facing, 83 owns screens)

Aim assist strength (Off / Standard / Strong — scales cone +
magnetism, never damage), lock toggle vs hold, auto-face on/off.
Defaults = Standard; changing assist never changes balance numbers
(48) or telegraph fairness. No setting required to finish Chapter 1.

## 7. Implementation shape

One `TargetingService` (40 architecture): candidates query via
physics layers (60), scoring pure function unit-tested with fixture
scenes, deterministic tiebreak by entity id. Skills declare
`target_mode: soft|lane|ring|manual|self` in SkillDef (49/56).
Interaction targeting (42) is a separate system — combat target
never steals the interact prompt and vice versa.

## 8. Anti-patterns

Nearest-enemy-only targeting · lock camera fighting iso view ·
magnetism sliding through walls · target hopping mid-combo ·
preview shape ≠ hit shape · homing that negates telegraphs ·
aim assist secretly changing damage · reticles on everything.

## 9. Gates (all NOT RUN)

- TG1 priority fixtures: caster vs fodder, boss vs adds, tiebreaks —
  unit tests pass, choices explainable from score log.
- TG2 phone playtest: wrong-target rate low; players can state why
  each attack went where it did.
- TG3 manual aim + cancel works one-thumb; preview = hit area proof.
- TG4 lock lifecycle: death/range/LOS/streaming/boss-phase clears.
- TG5 magnetism never breaks collision (60 sweep tests) or dash.
- TG6 assist settings change feel only; Ch1 completable on Off.

## 10. Sources

[Sourced] Tap auto-aim / drag manual / lock-on layering, cancel mark:
https://draftborn.com/blog/touch-controls-action-combat/
Touch heuristics (cone, magnetism, priority order):
https://skillmd.com/skills/bindaksu/gamedev-combat-designer
Wider touch soft-lock cone example:
https://github.com/miguelsolorio/necromantle/blob/HEAD/docs/mobile-plan.md
Eclipsia numbers are [Proposal] until TG gates run on device.

## 11. Worked Chapter 1 slice [Proposal]

Vertical-slice arena: 3 regulars + 1 caster. Tap attack soft-targets
nearest in cone; caster begins interruptible cast → priority rule 2
makes next tap face caster; player drags Sword skill lane manually
to hit both; tap boss portrait in boss fight hard-locks; dash away
keeps lock dimmed 1.5 s. Score log (84) reviewed after playtest for
every wrong-target complaint.

## 12. Ticket checklist

- [ ] SkillDef target_mode declared for every skill/form
- [ ] Priority scoring unit fixtures pass (caster/boss/tiebreak)
- [ ] Cone/magnetism values in data, collision-safe (60 sweep)
- [ ] Manual aim preview = real hit area; cancel zone works
- [ ] Lock lifecycle: death/range/LOS/streaming/phase clears
- [ ] Reticle soft vs hard distinct, shape not colour alone
- [ ] Haptics 3 strengths + settings; assist settings feel-only
- [ ] Wrong-target playtest rate recorded; gates TG1–TG6 stated
