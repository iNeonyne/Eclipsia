# 77 — Targeting, Soft Lock & Aim Assist (touch iso)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: target selection/priority, soft-lock cone, magnetism, manual-aim drag, target switching, aim feedback/haptics. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**77 resolution:** Move 4.5, buffer 200 ms, RED telegraphs; targeting assist/accessibility options IN SCOPE. **D24–D28 audit sync (2026-12-28):** live reach/magnetism is Dual short pure-crystal daggers only (D26, combat layer; idle 0 floating crystals D24 — reticle/assist never anchors to a floating crystal); Sword lane / Scythe ring targeting is paused/spec-ready. Candidates in an early-visited region are valid targets at band-scaled values (D28) — targeting never story-flag-gates or border-locks a region; streaming unload is proximity-only.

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
4. Distance (nearer wins; live reach = Dual short, D26/07 ranges;
   Sword lane / Scythe ring reach is paused/spec-ready only).
5. Last-attacked stickiness: small bonus so combos don't hop targets
   between hits unless a higher rule fires.
6. Lowest HP% only as final tiebreak [Sourced pattern], never primary —
   finishing fodder while a caster lives feels like a bug.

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
- Live form: Dual daggers, strongest magnetism (short range, D26).
  Sword lane-lock / Scythe ring magnetism is paused/spec-ready
  (D26) — no Ch1 data, settings, or fixtures may require it.
  Ultimate: lock-assisted,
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
Accessibility baseline owner is role 09 / topic 16 (PB-D11); this file
supplies the targeting options those surfaces expose.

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
**Gates (2026-12-28): NOT RUN;** owner = 77 playbook maker (this file); checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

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
the best §2 candidate in cone (not simply the nearest); caster begins interruptible cast → priority rule 2
makes next tap face caster; player drags a Dual skill manually
to hit both (manual aim, §1 — no Sword lane, paused D26); tap boss portrait in boss fight hard-locks; dash away
keeps lock dimmed 1.5 s. Score log (84) reviewed after playtest for
every wrong-target complaint.

## 12. Ticket checklist

- [ ] SkillDef target_mode declared for every live Dual skill (lane/ring modes paused/spec-ready, D26)
- [ ] Priority scoring unit fixtures pass (caster/boss/tiebreak)
- [ ] Cone/magnetism values in data, collision-safe (60 sweep)
- [ ] Manual aim preview = real hit area; cancel zone works
- [ ] Lock lifecycle: death/range/LOS/streaming/phase clears
- [ ] Reticle soft vs hard distinct, shape not colour alone
- [ ] Haptics 3 strengths + settings; assist settings feel-only
- [ ] Wrong-target playtest rate recorded; gates TG1–TG6 stated

## 13. Worked example — caster priority, tap by tap [Proposal]

Expand the §11 arena (regulars + caster) into a diagnosable
sequence; every choice must be explainable from the §2 order and
the §5 score log:

| Beat | Input | Expected targeting truth |
|---|---|---|
| Opening | tap attack with regulars in the facing cone | soft target = best §2 candidate; facing snaps at startup, magnetism slides only within swept collision (§3) |
| Cast begins | caster starts an interruptible cast (76 tell) | no mid-swing retarget; the *next* tap re-evaluates and rule 2 (telegraphing/casting) outranks nearer fodder |
| Manual override | drag the Dual skill aim across caster + regular | drag beats lock and soft (§1 intent order); preview shape equals the real hit area; drag to cancel mark aborts with no cast |
| Buffered input | skill pressed during recovery | target re-evaluated at execution, not at press (§1); the buffered skill follows the caster if still casting |
| Target dies | locked/soft target dies mid-combo | lock clears, combo continues toward facing if no candidate; Elyra never spins uncommanded (§4) |
| Dash away | dash out of range, then return | dash aims by stick, never by target; lock dims, holds per §4, then clears or re-acquires honestly |

Pass reading: for each beat the player can say *why* the attack
went where it did, and the score log agrees with that reason.

## 14. Failure modes & recovery

- **Fodder-steal:** lowest-HP or nearest enemy repeatedly wins
  over a casting threat → priority order broken (§2); fix scoring,
  never teach the player to work around it.
- **Combo hop:** target changes between hits with no higher rule
  firing → stickiness missing or tiebreak non-deterministic;
  fixture it (TG1) before tuning feel.
- **Magnetism through geometry:** startup slide crosses collision
  or a wall → swept-movement defect (60, TG5); shorten via data,
  never allow the slide to ignore collision.
- **Lying preview:** manual-aim shape differs from the hit area,
  or cancel mark fails one-thumb → defect per §5/TG3, not a
  player-skill issue.
- **Zombie lock:** lock survives death, streaming unload, boss
  untargetable phase, or long LOS loss → lifecycle defect (§4,
  TG4); clear and re-pick on next input.
- **Assist as balance:** changing assist strength alters damage,
  telegraph fairness, or Chapter 1 completability → settings have
  leaked into balance (§6, TG6); assist scales cone/magnetism only.

## 15. Evidence bundle (what unblocks TG1–TG6)

Filed together per claim: priority fixture results with score
logs for caster-vs-fodder, boss-vs-adds and tiebreak cases;
phone capture or recording of manual aim + cancel showing
preview = hit area; lock-lifecycle record across death, range,
LOS, streaming and boss phase; collision-sweep test output for
magnetism and dash; assist-setting comparison showing feel-only
change; and the playtest wrong-target log with each complaint
traced to a score-log reason. Name the build/commit and device
class the captures came from. Until that bundle exists for a
gate, its verdict stays **NOT RUN** (§9) — unit fixtures alone
do not pass the phone-playtest gates.
