# 75 — Puzzle Design (Dual-dagger & environmental puzzles)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: puzzle grammar, teach/test/twist sequencing, hint ladder, puzzle state/reset, Dual-dagger puzzle verbs (PB-D2: 0 floating idle crystals, Sword/Scythe paused). 06 owns map layout, 33 owns onboarding, 70 owns form presentation (paused/spec-ready), 42 owns interaction/prompts. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**75 resolution:** Church/route mechanisms read white/red-cross; purple = corruption to sever/cleanse; danger RED. Puzzles use Dual = short pure-crystal daggers, separate combat-only layer, idle hidden (PB-D2); no 12-shard sprites, no idle crystals.

## 0. Verdict

Eclipsia is an action RPG, not a puzzle game: a puzzle is a pacing
breath and a way to make the Dual daggers feel clever outside combat —
never a wall between the player and the story. [Proposal] Chapter 1:
**3–5 puzzles total, none on the critical path longer than ~3 minutes,
every main-path puzzle skippable-by-combat or hint-resolvable.** The
aha must come from rules the game already taught, not from guessing
the designer's verb.

## 1. Puzzle grammar: verbs × nouns

Write the vocabulary table before any room [Sourced: teach/test/twist
loop, verb–noun grid]. Eclipsia verbs are Dual and body (Sword/Scythe rows are paused/spec-ready only, PB-D2 — never a Ch1 or main-path requirement, no chapter schedule):

| Verb | Source | Puzzle nouns it answers |
|---|---|---|
| Cut / sever | Dual Blades | corruption tendril, rope, vine curtain, weak chain |
| Reach / pin (PAUSED) | Sword (long lane) — spec-ready only | distant crystal switch, banner rope, ice/thin wall |
| Sweep / ring (PAUSED) | Scythe — spec-ready only | ring of braziers, grass reveal, multiple small targets at once |
| Dash | body | gap, timed gate, pressure plate run |
| Stand / weight | body (+Nia) | pressure plate, counterweight, two-person door |
| Carry / place | interact (42) | key, bowl, lantern, crate (never a floating-crystal/shard key, D24) |
| Cleanse / absorb | sanctuary/corruption (73) | corrupted node, blocked shrine |

Rules:
- A noun that responds to a verb must look like it does, everywhere,
  forever (visual-language consistency). Same look = same behaviour;
  a lookalike that does nothing is a defect, not decoration.
- Colour law applies: white crystal = Elyra/sanctuary mechanisms only;
  purple = corruption to sever/cleanse (Elyra scarf/lining excepted, D25); white/red-cross = church/route mechanisms; blue/navy allowed (PB-D4).
  Never colour-code puzzle answers rainbow-style (30).
- Form affinity is a preference, never a hard lock on the main path.
  Paused Sword/Scythe (PB-D2) lock nothing, optional included, until a
  later decision unpauses them; every noun above needs a Dual/body/
  interact answer. A local puzzle gate is not a world border (D28:
  no border/wall ring or story-flag load gate; soft gating only).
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
  teach pressure plate with Nia (Briarford) → optional sever-ring
  braziers (secret, 80; Dual daggers, §10) → twist: cleanse node feeds the gate it blocks.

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
  Region load is proximity-only, eligible regardless of story flags
  (D28: load 155 m / unload 225 m, BOUNDARIES pointer) — puzzle state
  never gates region loading.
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
**Gates (2026-12-28): NOT RUN;** owner = 75 playbook maker (this file); checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

- PZ1 grammar table exists; every puzzle maps to a verb×noun cell.
- PZ2 teach room cannot fail; test adds exactly one friction (review).
- PZ3 cold tester solves main-path puzzle ≤3 min or hint ladder fires
  and bypass works; tester can explain why the solution works.
- PZ4 reset/soft-lock sweep: every state reachable back to start
  (validator + manual), save/load mid-puzzle, death mid-puzzle.
- PZ5 phone readability: noun/verb affordance readable at gameplay
  zoom, greyscale + colour-law check (30/58 evidence pack).
- PZ6 no new-verb, no paused-form lock (PB-D2; 66 reachability).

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
4. Orchard brazier ring (optional sever secret — Dual daggers, Ch1-available; paused Scythe never gates it, PB-D2; recipe reward 78/80).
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
