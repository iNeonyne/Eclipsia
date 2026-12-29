# 33 — Tutorial & Onboarding Playbook (First 5 / 15 / 60 Minutes)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: tutorial/onboarding (accessibility owner role 09, topic 16 implements, PB-D11). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

## 1. Purpose

A new player on a phone, probably interrupted, probably one thumb free at
first, must learn — by *doing*, inside Briarford's story, not in a classroom:

1. Move with a floating joystick and read an isometric field. **[L]**
2. Attack with soft auto-aim, dash out of a telegraph. **[L]**
3. Use the Chapter 1 kit only: **Dual pure-crystal daggers (combat layer
   only, idle hidden, 0 floating crystals, PB-D2) + Dawnbrand (S1)**.
   Sword/Scythe are PAUSED/spec-ready (D26) — no Ch2/Ch4 schedule, never
   taught, hinted as owned, or gated on; S2/S3 have no Ch1 grant, ultimate
   is Ch8 (49/70). Ultimate teaching below is DEFERRED to its unlock. **[L]**
4. Use the one Ch1 sanctuary — the battlefield sanctuary (95): respawn point, heal/rest beat. **Ch1
   cooking = Second Bowl hearth + sanctuary hearth only, buffs never heal
   (PB-D9/78).** Fast travel needs a second sanctuary (Ch2, 46) — DEFERRED,
   not taught with a live trip in Ch1. Healing elsewhere = limited draughts.
5. Talk, accept a quest, follow (or deliberately ignore) a marker, open the
   menu, save/quit/resume safely on mobile.

Success is not "tutorial completed". Success is: at minute 15 the player is
playing Eclipsia on purpose, can recover from a mistake without a prompt, and
wants the next story beat. At minute 60 they have met every **Ch1-owned**
verb at least once in a real fight and no verb was taught only by text.

**Non-goals:** a separate tutorial level divorced from Chapter 1; a controls
slideshow; teaching systems the player does not yet own (late forms, late
regions, endgame crafting — if it is not usable in Chapter 1, it is not
taught in Chapter 1); forcing veterans through unskippable basics on replay.

## 2. Principles (the research, compressed)

1. **The level teaches, text only labels.** "Onboarding works when the level
   teaches, not when the text does" **[S1]**; the classic pattern is
   introduce safely → demand it visibly → attach a consequence → combine
   with an older verb **[S1][S2]**. Test: a player who reads *nothing*
   should still be able to finish the opening **[S2]**.
2. **One new verb at a time.** Working memory holds roughly 3 concurrent
   novel concepts; exceeding it means the mechanic was displayed but not
   learned **[S2]**. Budget: one new binding per room/beat, two is a stretch
   **[S1]**.
3. **Just-in-time, never front-loaded.** Teach a verb in the seconds before
   it is first needed, in the place it is needed **[S2][S3]**. A prompt
   shown 3 minutes early is a prompt forgotten.
4. **Motivation before controls.** Show the promise first — Elyra (no floating shards, PB-D2),
   a threat, a person to protect — then the button that answers it.
   Teaching controls before the player knows why is the first named
   tutorial failure mode **[S3]**.
5. **Early failure is cheap and informative.** First use cannot kill;
   first consequence is small and clearly caused **[S1][S2]**. Dying during
   onboarding predicts churn; punishing instruction is anti-teaching **[S2]**.
6. **Prompts are small, in-world, and fade.** ≤12 words, no pause, zero
   modal popups during movement/combat **[S1]**; icon + verb beside the
   object/button, removed after repeated successful use **[S2]**. (12 words
   is **[S]** as a guide's budget, not a law — hold it anyway **[P]**.)
7. **Touch is the teacher's medium.** Fingers cover what they touch;
   targets ≥48×48 dp with ≥8 dp spacing **[S4]**; most-used actions in
   thumb zones, risky/rare actions far away **[S5]**. Every prompt must be
   readable *while both thumbs are down*.
8. **Every step is a funnel step.** Mobile Day-1 retention averages roughly
   28–33% in cited benchmarks and most loss is in/immediately after the
   tutorial funnel **[S2]** — treat each beat as a measurable exit point
   (§10), not as decoration. (Benchmark is **[S]**, genre-mixed; do not
   use it as Eclipsia's target — set targets from own playtests **[P]**.)
9. **Interruptions are normal.** Calls, lock screen, notification shade:
   autosave + pause + resume exactly where the player was **[S5]**. A
   tutorial that breaks on interruption has failed on mobile even if it
   teaches well on a desk.

## 3. The teaching ledger (build this before building beats)

Before any Briarford opening work, maintain one row per verb. No verb ships
without all four beats scheduled. Template **[S1]**, filled for Eclipsia **[P]**:

| # | Verb | Introduce (safe) | Demand (forced use) | Consequence | Combine with |
|---|---|---|---|---|---|
| 1 | Move (floating stick) | Wake/walk beat, empty lane | Gate/door only reachable by walking | — (never punished) | Camera follow |
| 2 | Interact / talk | One NPC, big prompt | Accept first quest | Quest refuses early beat (soft gate, D28 — traversal stays open) | Move |
| 3 | Attack (soft auto-aim) | Breakable / training target | One slow enemy, alone | Enemy can hit for chip damage | Move (strafe) |
| 4 | Dash | Open ground, no enemy | One telegraphed charger, no/low damage | Same charger, real damage | Attack after dash |
| 5 | Read telegraph (0.45 s floor **[L]**) | Slow, wide, obvious floor shape | Must leave the shape | Standing in it hurts, clearly | Dash |
| 6 | Dawnbrand S1 (only Ch1 skill) | Dummy / clustered weak foes | Fight where it visibly helps | Cooldown waste = slower kill | Attack chain |
| 7 | Form swap — PAUSED (Sword/Scythe, PB-D2; spec-ready only, no schedule) | Only if a later decision unpauses a form: safe plaza/shrine moment | Enemy/ward favouring second form | Wrong form = slower, not blocked | Skill of new form |
| 8 | Skills 2–3 — DEFERRED (no Ch1 grant) | As unlocked, one at a time | Encounter built for each | As above | Swap mid-fight |
| 9 | Ultimate — DEFERRED Ch8 (hurts Elyra **[L]**) | Scripted low-stakes burst, HP cost shown | Mini-boss/elite where it turns the fight | Self-damage is the lesson; never lethal in teaching **[P]** | Dash out after |
| 10 | Sanctuary (rest/respawn) | Arrive, attune, heal | Die-or-return beat teaches respawn | Death = wake at the one Ch1 sanctuary, quest intact | Cooking/rest beat (78) |
| 11 | Fast travel — DEFERRED Ch2 (46) | Two sanctuaries known | Quest sends player back | Walking still possible (no trap) | Map/marker toggle |
| 12 | Menu / save / quit | After first sanctuary | — (never forced mid-combat) | Resume must restore state | — |

Rules for the ledger:

- Order is dependency order: dash before telegraph-pressure, attack before
  skills, one form understood before swap is demanded, sanctuary attuned
  before any fight that can realistically kill. Row 10 (sanctuary)
  executes before row 6 (Dawnbrand S1): Dawnbrand wakes by sanctuary
  resonance (62 §2/95), so no S1 beat may be staged pre-attunement
  however the rows are numbered.
- If canon unlock order differs (e.g. a form arrives later in Chapter 1),
  move the row — do not teach a locked verb "for later".
- A row with no Combine beat is not taught, only shown. Schedule the
  combine fight explicitly.
- Ledger lives with the Chapter 1 beat sheet; when beats are reordered,
  re-check the ledger, not memory **[S1]**.

## 4. First 5 minutes — minute by minute **[P]**

Targets: first input <20 s from tapping Play **[S1 budget, adopted P]**;
first success <30 s; first reward/story hook <60 s **[S6 pattern, adopted P]**.
No account, no settings wall, no difficulty lecture before movement
(difficulty choice placement: §8).

| Time | Beat | Player does | Prompt (max) | Exit risk controlled |
|---|---|---|---|---|
| 0:00 | Cold open: Briarford in trouble, Elyra present, no floating crystals (PB-D2) | Watches ≤20 s, skippable **[P]** | "Tap to skip" only | Long unskippable intro |
| ~0:20 | Control handed over mid-scene, lane ahead is empty and lit | Drags anywhere left side; stick appears under thumb | Ghost thumb + "Drag to move" (3 words) | "Where is the joystick?" — floating stick answers by appearing |
| ~0:40 | Walk to the person calling for help; camera follows, no enemies | Moves, stops, Interact button pulses in its permanent slot | "Talk" on the button itself | Button hunting; positions never move later |
| ~1:15 | Short dialogue (text **[L]**), quest accepted, marker appears | Taps through, chooses a reply if offered | Marker explained by use, not text | Dialogue wall: cap first exchange **[P]** ≤6 boxes |
| ~1:45 | Debris/corrupted growth blocks path; Dual daggers drawn (combat layer) | Taps Attack; soft auto-aim snaps to target; object breaks | Attack button pulses; no text needed | Aim anxiety on touch — auto-aim proves itself |
| ~2:30 | First enemy, alone, slow, generous HP, telegraphs widely | Attacks, maybe gets clipped for chip damage | None, or "Attack" fading | First fight must be winnable by mashing Attack **[P]** |
| ~3:15 | Second enemy type or same enemy charges with floor telegraph | Sees shape, moves/dashes out (Dash unlocks here) | Dash button appears + "Dash!" as telegraph starts | Teaching dash *before* need wastes it; here need is visible |
| ~4:00 | Small group (≤3 **[P]**, well under max 6 **[L]**; attack-token pool 1, sequential telegraphs) | Attack chain + dash out; Dawnbrand is **not** yet owned — it wakes at the sanctuary (§5), never before attunement | None new | No verb taught before it is owned; crowd read without a skill crutch |
| ~4:45 | Path opens toward sanctuary light; story beat lands | Walks, breathes, loot/quest update | Objective text updates | Rest beat after first pressure — sawtooth, not ramp |

What must NOT happen in 5 minutes: form swap demanded, ultimate explained,
map/fast-travel lecture, inventory tour, second new enemy mechanic, any
modal popup, any death that costs progress, any prompt over the centre of
the screen where telegraphs live.

## 5. Minutes 5–15 — the real game assembles **[P]**

Goal: sanctuary loop + Dawnbrand + a fight that needs two verbs together. (No form swap in Ch1.)

1. **Sanctuary attunement (~5–7 min).** Arrive at the battlefield sanctuary (sole Ch1 sanctuary, 95), attune (one tap, clear
   visual/audio confirmation), heal. Prompt: "Sanctuary — you return here"
   (4 words). Teach respawn *before* death: the fiction says it, the UI
   confirms it. Save point is automatic; say so once.
2. **Briarford as a place (~7–10 min).** One hub loop: talk, one small
   errand inside the village, one optional NPC. Teaches marker on/off by
   giving a reason to look at the village, not the arrow. No new combat
   verb here — social verbs only, one at a time.
3. **Dawnbrand depth (~10–12 min).** Safe practice with S1 timing/arc,
   then a short fight where it is visibly better than basic attacks but
   basics still work — favour, never hard-gate, in teaching. Form swap is
   paused (PB-D2) and is not previewed as an owned verb.
4. **Combine fight (~12–15 min).** 3–4 enemies **[P]**, telegraphs
   **sequential — Ch1 attack-token pool = 1** (07/17; the ≤3
   simultaneous-telegraph cap is a late-game ceiling, never the
   Ch1 pool): dash out of a telegraph → Dawnbrand into the group → finish.
   Death here respawns at the sanctuary with quest state intact and a
   short walk back — the death loop is taught by being survivable.

By 15:00 the player has: moved, talked, attacked, dashed, read a telegraph,
used Dawnbrand, attuned the sanctuary, and died-or-could-have.
Anything not yet owned (S2/S3, ultimate, fast travel) is *not* hinted with
locked grey buttons demanding explanation. Paused Sword/Scythe (PB-D2) get
no locked slot or silhouette at all — nothing promises them.

## 6. Minutes 15–60 — depth without a second tutorial **[P]**

Each later unlock repeats the four beats at smaller scale. No new UI tour.

- **Skills 2 and 3 — DEFERRED (no Ch1 grant, 49/70):** when granted,
  unlock one per story beat, ≥10 min apart **[P]**; first use against a
  target that flatters it; cooldown radial is the teacher (tap during
  cooldown = gentle shake + remaining time, never a text scolding).
- **Sword/Scythe (PAUSED, PB-D2):** no unlock chapter; if a later decision
  unpauses one, the swap teaching pattern applies then, not in Ch1 hour 1.
- **Ultimate — DEFERRED Ch8:** unlock at a scripted elite/mini-boss. First activation:
  brief slow-motion **[P]**, form enhances, HP cost visibly deducted but
  floored so teaching cannot kill (canon: ultimate damages Elyra, never
  below 1 HP **[L]**). Prompt ≤6 words: "Ultimate — it costs your health".
  Second use is player's choice in the same or next fight. If playtesters
  never press it again, the cost/benefit is unreadable — fix numbers/
  feedback (see `34`), do not add more text.
- **Fast travel — DEFERRED Ch2 (exactly 1 Ch1 sanctuary, 95/46):** second
  sanctuary attuned → map opens once, player taps the first sanctuary,
  travels. In Ch1 teach marker toggle on the full map only; no live trip.
- **First boss/elite with phases (66% / 33% **[L]**):** phase change is
  telegraphed by animation + sound + brief respite **[P]**; no new verb
  is introduced inside a boss fight, ever. Boss teaches *combination and
  patience*, using only already-owned verbs.
- **End of hour 1:** a story turn + a clear "world is bigger" vista/quest.
  Player should be able to answer, unprompted: where do I respawn, how do
  I use Dawnbrand, where do I heal/cook, how do I leave a telegraph.

## 7. Touch-teaching specifics

- **Floating joystick:** first touch anywhere in the left zone spawns the
  stick under the thumb; ghost-thumb hint animates once, stops forever
  after 3 successful moves **[P]**. Dead-zone and radius are tuned on
  device (device verdict = Neonyne gate); tutorial must not compensate
  for a bad stick with more prompts.
- **Buttons appear when taught, then never move.** Attack/Dash/
  Dawnbrand/Interact keep permanent slots (layout per `29`) once
  taught. Form/Ultimate slots do not exist in Ch1 (no dim/grey
  locked buttons, §5); they appear at their unlock chapter and
  are permanent from then on. Contextual dimming in town is
  fine; relocation is not.
- **Prompt placement:** attached to the button or the world object, never
  centre-screen, never over Elyra, never over a telegraph. Right-thumb
  prompts sit above-left of the cluster so the thumb does not cover them.
- **Input buffer 200 ms [L]** is part of teaching: a dash tapped slightly
  early during attack recovery must still come out, or players learn
  "dash doesn't work". Tutorial QC (§11) tests buffered dash explicitly.
- **Soft auto-aim [L]** is taught by success, not explanation: first
  targets are placed so Attack visibly turns Elyra; later, off-axis
  enemies prove aim assist without a settings lecture. Aim-strength
  options belong to `34`, not onboarding.
- **Two-thumb reality:** never require simultaneous left-stick + a prompt
  tap + reading. Prompts during combat are icon pulses only; words wait
  for the rest beat.
- **Safe areas:** prompts and buttons respect notch/cutout/gesture-bar
  insets on every test device; a prompt under a camera cutout is a FAIL.

## 8. Prompts, skip, replay, returning players

**Prompt system [P]:**
- Three tiers only: (a) button pulse + ≤4-word label, (b) in-world icon
  over object, (c) one-line objective update. No tier (d) modal.
- Each prompt has: trigger, success condition, idle-escalation (if no
  success in ~8 s **[P]**, pulse stronger + ghost finger; ~20 s **[P]**,
  show the verb word larger — still no pause), and retirement (after
  2–3 successes **[P]**, gone; reappears once after ≥7 days away **[P]**).
- Prompt text is written by writers, checked against canon terms (form
  names, sanctuary), and counted in words. If it needs a paragraph, it
  needs a room instead **[S1]**.

**Skip:**
- Cutscenes/dialogue: always skippable, hold-or-tap per `16`; skipping
  never skips attunement/unlock state.
- "Skip tutorial" option on New Game **[P]**: starts after the opening
  with verbs unlocked to the same state, sanctuary attuned, quest set —
  for replay/new-game-plus style restarts. It must not be the only way
  veterans survive minute 1; the normal path is already fast.
- Individual beats are *soft-skippable* by competence: if the player
  dashes before being taught, the dash beat completes silently. Never
  punish prior knowledge by forcing the demonstration.

**Replay / re-teach:**
- Pause menu → "How to play": one card per verb, picture + one sentence
  **[S6 pattern]**, plus "Replay training" — a small sanctuary courtyard
  with targets that re-runs any verb's safe-practice beat **[P]**.
- Returning after a break: first sanctuary visit re-pulses Interact
  once (fast-travel re-pulse only after its Ch2 unlock, §6);
  first combat re-pulses Dash once. No full re-tutorial.
- Difficulty/assist choice (see `34`) is offered *after* first sanctuary
  or from pause, with descriptive non-mocking names — not as a pre-game
  exam before the player knows what combat feels like **[P]**.

## 9. Step workflow (how a tutorial beat gets built)

1. **Ledger first.** Add/update the verb row (§3); name introduce/demand/
   consequence/combine beats and the story reason for each.
2. **Greybox the beat** in Briarford geometry with placeholder prompts;
   prove a no-read player can pass (internal test, thumbs only).
3. **Write prompts last**, ≤12 words, canon terms; writers review.
4. **Implement prompt state machine** in GDScript: trigger → show →
   success/idle-escalate → retire; state saved in save file (seen/retired
   per verb), never in a global that resets on death.
5. **Instrument** (§10 events) before playtest, not after.
6. **Playtest cold** (§10): fresh players, no coaching, screen recorded
   with permission; maker does not explain. Makers never self-QC final
   status — independent reviewer signs the beat.
7. **Fix the room before the text.** Order of fixes: geometry/spacing →
   enemy speed/damage → prompt timing → prompt words. Adding words is
   the last resort and needs ledger justification.
8. **Regression:** skip path, replay path, interruption (call/lock/kill
   app mid-beat), resume, death during beat, buffered inputs, small/
   large phone, notch devices.
9. **Record verdict** PASS/FAIL/NOT RUN/BLOCKED per §11 in the beat
   sheet; screenshots/video from the real Blazium renderer only.

## 10. Playtest metrics (what to count)

Instrument events **[P]** (privacy/Data safety consequences live in `35`;
no analytics SDK is approved by this file):

`first_input_time`, `beat_start/complete/skip` per ledger row,
`prompt_shown/escalated/retired`, `first_death_time/cause`,
`dash_success_after_telegraph`, `dawnbrand_first_use`, `sanctuary_attuned`,
(DEFERRED events `form_swap_count` Ch2 / `ultimate_first_use` Ch8),
`session_end_beat` (where they quit), `resume_after_interrupt`.

Read them as a funnel: % reaching each beat, median time per beat, deaths
per beat, prompt escalations per beat. Rules of interpretation **[P]**:

- A beat where >20% of cold testers escalate to tier-3 prompt = room is
  unclear; fix room. (20% is **[P]** tripwire, not a benchmark.)
- Median first-input >20 s or first-attack >120 s = opening too slow.
- Any death in minutes 0–5 in >10% of testers = consequence too early.
- Dawnbrand unused 10 min after unlock by >50% = cost/benefit unreadable. (Ultimate equivalent is Ch8.)
- Quit-point clustering on one beat beats any opinion in the room;
  watch the recordings of exactly those sessions.
- Sample honesty: 5 cold testers find gross breakage; claims like
  "90% understand dash" need n≥20 **[P]** and must state n. Never report
  a percentage without its denominator.

Qualitative checks, asked after, not during: "What does the sanctuary
do?" "Where can you cook, and does food heal?" "How do you avoid the
red shape?" Wrong answers locate the failed beat precisely.


## 10b. Worked example — the dash beat, fully specified **[P]**

Use this shape for every ledger row; a beat that cannot fill this table
is not ready to build.

| Field | Dash beat |
|---|---|
| Story reason | Corrupted charger bursts from Briarford lane; NPC shouts warning |
| Prior verbs assumed | Move, Attack (both retired prompts) |
| Introduce | Dash button fades into permanent slot as charger winds up; floor telegraph 0.45 s+ **[L floor]**, first charger slower/wider **[P]** |
| Prompt | Button pulse + "Dash!" (1 word), above-left of cluster |
| Success | Elyra exits telegraph shape before active frames, by dash *or* walking (walking counts — lesson is "leave the shape", dash is the tool) |
| Idle escalation | Across attempts, not inside one 0.45 s telegraph: failed/no-dash first charger → ghost finger taps Dash on the second, wider charger; ~8 s idle before engaging → prompt pulses stronger |
| Consequence beat | Third charger, normal speed/damage, same shape language |
| Combine beat | Charger + 2 weak enemies: dash out, Skill 1 into group |
| Failure handling | Hit = chip damage, knockback out of shape, no stun-lock; death impossible in this beat (damage floor) **[P]** |
| Retirement | 3 successful telegraph exits → prompt never returns |
| Events | `dash_prompt_shown`, `telegraph_exit_method`, `dash_beat_complete` |
| Evidence | Cold-test recordings ×5, funnel row, independent QC sign |

Prompt copy bank (writers own final wording; word counts are the point):

| Verb | Prompt | Words |
|---|---|---|
| Move | "Drag to move" | 3 |
| Talk | "Talk" (on button) | 1 |
| Attack | *(button pulse only)* | 0 |
| Dash | "Dash!" | 1 |
| Skill | *(icon pulse on first cooldown-ready)* | 0 |
| Form swap (DEFERRED Ch2) | "Swap form" | 2 |
| Ultimate (DEFERRED Ch8) | "Ultimate — it costs your health" | 5 |
| Sanctuary | "Sanctuary — you return here" | 4 |
| Fast travel (DEFERRED Ch2) | "Travel" (on sanctuary pin) | 1 |
| Marker | "Marker on/off" (in map, once) | 2 |

If a proposed prompt exceeds the bank's style — a sentence with a comma
and a condition — it is almost certainly two beats pretending to be one.
Split the beat, teach each half by doing, and the words shrink by
themselves.

**Beat-sheet checklist (per beat, before build):**

- [ ] Ledger row exists; introduce/demand/consequence/combine named
- [ ] Story reason a player would care about, in one line
- [ ] Only one new binding; prior verbs listed
- [ ] Safe first use cannot kill or soft-lock
- [ ] Prompt ≤12 words, placed off-centre, thumb-safe
- [ ] Idle escalation and retirement conditions defined
- [ ] Death/interruption/skip behaviour defined
- [ ] Events named; funnel row will show this beat
- [ ] Cold-test plan: n, device, who observes (not the maker)

## 11. QC gates
> Gate status 2026-12-28: NOT RUN until run; owner: 33 (this file); unblock: named evidence in this section (independent code QC; art = Neonyne look verdict).

Cite these gates qualified (`33 G1`–`33 G10`, BOUNDARIES rule 8 — bare G-ids collide across topics). Verdicts are only **PASS / FAIL / NOT RUN / BLOCKED**, with evidence
(build, device, n testers, recording/log reference). No "mostly PASS".

| Gate | PASS requires | FAIL examples |
|---|---|---|
| G1 Cold start | First input <20 s **[P]**, first attack <120 s **[P]**, median of cold testers | Settings/account wall; unskippable intro >20 s |
| G2 No-read run | Tester told to ignore all text finishes opening to sanctuary | Any beat impossible without reading |
| G3 One-verb rule | Ledger audit: no beat introduces 2+ new bindings | Swap + ultimate + fast travel in one beat |
| G4 Prompt discipline | All prompts ≤12 words, no modal in combat, none centre-screen | Paragraph popup; prompt over telegraph |
| G5 Touch | Targets ≥48 dp **[S4]**, safe-area clean on notch + gesture-nav devices, buffered dash (200 ms **[L]**) fires in test | Button under cutout; dash eaten by recovery |
| G6 Death teaching | First possible death respawns at attuned sanctuary, quest intact, walk-back short | Death before attunement; progress loss |
| G7 Ultimate lesson (DEFERRED — ultimate Ch8; not a Ch1 gate) | First use shows HP cost, cannot kill in teaching, testers can state the cost after | Testers think ultimate is free / refuse ever again |
| G8 Skip/replay | Skip-tutorial state == played state; How-to-play + training replay work | Skip leaves verb locked; replay crashes |
| G9 Interruption | Call/lock/kill-app mid-beat → resume same beat, prompts intact | Beat restarts, prompt state lost, save corrupt |
| G10 Funnel | §10 events fire in order on a real device build; quit-beat report produced | Events missing/duplicated; metrics from editor only |

BLOCKED is for genuine dependencies (e.g. form-swap animation not in
build, sanctuary system absent) — name the blocker and owner. NOT RUN
is honest; a gate not run cannot be called passed in any digest.

## 12. Anti-patterns

- **Controls slideshow / "press X" wall** before motivation **[S3]**.
- **Tutorial island** that teaches verbs Briarford then re-teaches.
- **All buttons live from second one**, greyed skills demanding reading.
- **Modal popup during a telegraph** — the player reads, dies, learns
  to hate prompts.
- **Hard-gating teaching fights** ("only Scythe can hurt this") — paused
  forms gate nothing ever (PB-D2); for live verbs, favour, don't force,
  until combine stage.
- **Punishing first attempts**: real damage on first telegraph, death
  before sanctuary, XP/progress loss in hour 1.
- **Prompt that never retires**, or retires before first success.
- **Teaching locked/late systems** "so you know" — forgotten by unlock.
- **Maker-coached playtests** ("just dash here") reported as onboarding
  proof. If you explained it, the game didn't teach it.
- **Fixing confusion with more text** instead of spacing/timing/enemy
  tuning.
- **Desktop-shaped tutorial**: hover tooltips, keyboard names, mouse
  precision assumptions. Mobile-only means thumbs or it didn't happen.
- **Difficulty exam at New Game** before the player has felt combat.

## 13. Open decisions (for Neonyne / studio, not assumed here)

1. Cold-open length and skip gesture; how much story before first input?
2. RESOLVED (PB-D2/D26): Dual daggers + Dawnbrand Ch1, Sword/Scythe
   PAUSED (no chapter), ultimate Ch8. Remaining: exact Dawnbrand teach beat.
3. Is "Skip tutorial" on New Game, or only after one completion?
4. Ultimate teaching (Ch8, DEFERRED): scripted elite vs mini-boss; slow-motion or not?
5. Difficulty/assist offer point: after first sanctuary vs pause-only
   (coordinate with `34` decision).
6. Training courtyard at sanctuary: yes/no, and which verbs replayable?
7. Analytics: any telemetry at all in Chapter 1 builds, or local-only
   playtest logs? (Affects Data safety in `35`; spend/privacy gate.)
8. Marker default on/off at game start (canon: toggle exists **[L]**).

## 14. Sources (accessed 2026-12-27)

- **[S1]** Nobody Reads the Tutorial: Designing a First Session That
  Teaches Itself — teaching ledger, four beats, budgets (first input
  <20 s, one binding/room, ≤12-word prompts).
  https://gamedesignerx.com/blog/nobody-reads-the-tutorial-designing-a-first-session-that-teaches-itself
- **[S2]** Onboarding & teaching research summary — kishōtenketsu four-
  beat pattern, ~3-item working memory (Hodent GDC 2016), just-in-time,
  Day-1 retention funnel.
  https://github.com/rondorkerin/gamestack/blob/HEAD/docs/research/round1-universal/U3-onboarding-and-teaching.md
- **[S3]** Game Tutorial Design mistakes — controls before motivation,
  text instead of play, cognitive overload, one pace for all.
  https://game-developers.org/game-tutorial-design-mistakes
- **[S4]** Google Playables design best practices — touch targets
  ≥48×48 dp, 8 dp spacing, contrast, brief onboarding level.
  https://developers.google.com/youtube/gaming/playables/certification/best_practices_design
- **[S5]** Mobile Game UI/UX best practices — thumb zones, instant
  feedback, win first 60 s, interruption handling.
  https://www.gamenexa.com/mobile-game-ui-ux-design/
- **[S6]** Game Tutorial Design: Plan the First Minute — first input/
  success/reward timing, numbered tutorial steps, how-to-play cards.
  https://www.tyrbo.ai/game-tutorial-design

*Source quality note:* S2 is an unpinned HEAD link — treat as a
summary, re-verify before quoting numbers from it. S4 is official Google guidance; S1–S3, S5–S6 are
practitioner guides summarising named research/practice — their numbers
are starting budgets **[S]**, and every Eclipsia application above is
labelled **[P]** until cold playtests on device prove it.
