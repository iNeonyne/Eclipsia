# 75 — Puzzle Design (shard-form & environmental puzzles)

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
> **Overlap-cluster boundary:** balance numbers/coherence → 48 + roles/18 (this file summarises + links only).

> Owner (BOUNDARIES): puzzle grammar, teach/test/twist sequencing, hint
> ladder, puzzle state/reset, shard-form puzzle verbs. 06 owns map layout,
> 33 owns onboarding, 70 owns shard presentation, 42 owns interaction,
> 13 owns quest words. Scout gap 2026-12-27: "puzzle" scattered in 12
> files, owned by none. Labels: [Canon] [Sourced] [Proposal].
> Canon/master/Neonyne latest direction win. Gates NOT RUN.

## 0. Verdict

Eclipsia is an action RPG, not a puzzle game: a puzzle is a pacing
breath and a way to make the shard forms feel clever outside combat —
never a wall between the player and the story. [Proposal] Chapter 1:
**3–5 puzzles total, none on the critical path longer than ~3 minutes,
every main-path puzzle skippable-by-combat or hint-resolvable.** The
aha must come from rules the game already taught, not from guessing
the designer's verb.

## 1. Puzzle grammar: verbs × nouns

Write the vocabulary table before any room [Sourced: teach/test/twist
loop, verb–noun grid]. Eclipsia verbs are the forms and body:

| Verb | Source | Puzzle nouns it answers |
|---|---|---|
| Cut / sever | Dual Blades | corruption tendril, rope, vine curtain, weak chain |
| Reach / pin | Sword (long lane) | distant crystal switch, banner rope, ice/thin wall |
| Sweep / ring | Scythe | ring of braziers, grass reveal, multiple small targets at once |
| Dash | body | gap, timed gate, pressure plate run |
| Stand / weight | body (+Nia) | pressure plate, counterweight, two-person door |
| Carry / place | interact (42) | shard-key, bowl, lantern, crate |
| Cleanse / absorb | sanctuary/corruption (73) | corrupted node, blocked shrine |

Rules:
- A noun that responds to a verb must look like it does, everywhere,
  forever (visual-language consistency). Same look = same behaviour;
  a lookalike that does nothing is a defect, not decoration.
- Colour law applies: white crystal = Elyra/sanctuary mechanisms only;
  purple = corruption to sever/cleanse; navy = church/route mechanisms.
  Never colour-code puzzle answers rainbow-style (30).
- Form affinity is a preference, never a hard lock on the main path
  unless that form is guaranteed unlocked (49/66 order protection).
  Optional puzzles may require a later form — that is their reward loop.
- No new verb invented inside a puzzle. If it needs a verb, it is a
  mechanic ticket first (07/33 teach it), puzzle second.

## 2. Teach → test → twist

[Sourced] The reliable sequence: teach one idea where failure is
impossible, test it with exactly one added friction, twist rarely
(~1 twist per 3–5 teach/test pairs).

- **Teach:** one new element, no decoys, no enemies, no timer. The
  room contains only the solution's parts. Success is near-forced.
- **Test:** same rule, one friction added — geometry (around a corner),
  timing (gate closes), count (two plates), or distraction (light
  combat). Never two frictions at once; if a tester fails you must be
  able to name the one concept they missed.
- **Twist:** break the installed assumption fairly — every needed fact
  was visible before. Example: severing tendrils always opened paths;
  twist = one tendril is holding a bridge up, sever it last.
- Beat-sheet the chapter's puzzles as one-line beats before geometry
  (06 greybox after, not before). Chapter 1 example [Proposal]:
  teach sever tendril (battlefield) → test sever under light combat →
  teach pressure plate with Nia (Briarford) → optional scythe-ring
  braziers (secret, 80) → twist: cleanse node feeds the gate it blocks.

## 3. Fairness laws

1. **All facts visible from the decision point** at iso zoom (50):
   if the switch is off-screen when the door is, add a sightline,
   sound cue, or camera-safe reveal — never memory tests.
2. **Failure is information:** wrong action gives a distinct soft
   response (dull clang, shake, fizzle) within 0.3 s, never silence,
   never damage on teach/test beats.
3. **Reset without punishment:** any state can be reset in ≤2 actions
   (lever, leaving/resetting plate, auto-reset on room exit). No
   soft-lock state exists; validator proves reachability (66).
4. **No execution puzzles on glass:** timing windows ≥1.5 s [Proposal],
   no precision-aim puzzles (77 soft targeting must solve it),
   no multi-touch chords.
5. **Combat and puzzle never peak together:** either enemies pause/
   thin during solve, or the puzzle is the combat (sever the tendrils
   feeding the elite). Telegraph floor 0.45 s still applies [Canon].
6. **Skippable main path:** after hint tier 3 (§4), offer the diegetic
   bypass (Nia/Maren helps, alternate route, combat alternative).
   Optional/secret puzzles may stay unsolved forever.

## 4. Hint ladder (diegetic first)

| Tier | Trigger [Proposal] | Hint form |
|---|---|---|
| 0 | always | geometry/light/sound affordance (32) |
| 1 | 45 s no progress | companion bark points at the noun ("That rope's frayed…") |
| 2 | 90 s | journal objective rewords to name the verb (13/46) |
| 3 | 150 s or player asks | companion demonstrates/assists; main path opens bypass |
| — | optional puzzles | tiers 0–2 only; no bypass, reward is the point |

Hints nudge toward discovery, never state the full solution in text.
Bark arbitration and one-current-objective rules: 47/46.

## 5. State, save, streaming

- Puzzle state is authored data: `puzzle_id`, stage enum, reset policy,
  solved flag in the one registry (66). Solved main-path puzzles stay
  solved across save/load/death; teach rooms may reset on sanctuary
  respawn only if unsolved.
- Partial progress (2 of 3 braziers) persists in-session and in save
  for optional puzzles; never decay timers while app backgrounded.
- Puzzle actors stream with their chunk (20); a puzzle must never
  span a streaming boundary in a way that unloads its noun mid-solve.
- Multiplayer-style "both plates at once" uses Nia AI placement (47),
  never a second player or precise timing.

## 6. Production brief (one page per puzzle)

Fields: id · map/room (06) · beat (teach/test/twist) · verb×noun ·
one-sentence aha · facts-visible list · frictions (≤1 test) · failure
response · reset · hint lines T1/T2 · bypass (main) · reward (80) ·
assets reused (03/69, new asset = justify) · state flags · test cases.
A puzzle needing a new enemy, interior, or mechanic is reclassified
as a feature ticket or cut (13 side-quest cost discipline).

## 7. Anti-patterns

Guess-the-verb · hidden switch with no affordance · pixel-hunt at iso
zoom · reset-by-death · timer + combat + new rule stacked · solution
in a lore book elsewhere · colour-only signalling · puzzle that
teaches a rule used once ever · unskippable block puzzle in a story
game · "stand here" with no visible plate language.

## 8. Gates (all NOT RUN)

- PZ1 grammar table exists; every puzzle maps to a verb×noun cell.
- PZ2 teach room cannot fail; test adds exactly one friction (review).
- PZ3 cold tester solves main-path puzzle ≤3 min or hint ladder fires
  and bypass works; tester can explain why the solution works.
- PZ4 reset/soft-lock sweep: every state reachable back to start
  (validator + manual), save/load mid-puzzle, death mid-puzzle.
- PZ5 phone readability: noun/verb affordance readable at gameplay
  zoom, greyscale + colour-law check (30/58 evidence pack).
- PZ6 no new-verb, no form-lock before unlock (66 reachability).

## 9. Sources

[Sourced] Teach/test/twist loop and verb–noun vocabulary:
https://gamedesignerx.com/blog/teach-test-twist-a-puzzle-design-loop-that-players-can-actually-read
Environmental puzzle narrative/feedback method:
https://pulsegeek.com/articles/design-environmental-puzzles-that-tell-a-story/
Aha-moment fairness (facts before contradiction):
https://gamedesign.gg/articles/puzzle-game-design/
All Eclipsia counts/timings above are [Proposal] until PZ gates run.

## 10. Worked Chapter 1 slice [Proposal]

1. Battlefield tendril gate (teach sever, no enemies, Nia bark T1).
2. Sanctuary approach: sever under light combat (test, one friction).
3. Briarford well-yard pressure plate with Nia (teach stand/weight).
4. Orchard brazier ring (optional scythe secret, recipe reward 78/80).
5. Millow road cleanse-node twist (node feeds the gate it blocks).
Each ships with the §6 one-page brief; total main-path solve budget
≤9 minutes across Chapter 1, optional excluded.

## 11. Ticket checklist

- [ ] Verb×noun cell named; noun affordance matches game-wide language
- [ ] Beat labelled teach/test/twist; test adds exactly one friction
- [ ] All facts visible at iso zoom from decision point (capture)
- [ ] Failure response distinct, soft, ≤0.3 s; reset ≤2 actions
- [ ] Hint lines T1/T2 written; main-path bypass authored
- [ ] State flags in registry; save/death/streaming behaviour tested
- [ ] Reward budgeted (80/19); assets reused or justified
- [ ] Cold-tester solve + explain-why recorded; gates PZ1–PZ6 stated
