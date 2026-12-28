# 34 — Difficulty & Balancing Playbook (Assists, Tuning, Death Loop)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


> **Project:** Eclipsia — story-driven dark-fantasy action RPG, **3D isometric,
> pixel-texture style, mobile-only Android (no desktop)**, Blazium 0.9.149 /
> Godot + GDScript. Chapter 1: Briarford.
> **Authority:** canon / master directive win over this file. Publish, spend,
> identity, device and listening verdicts are Neonyne gates.
> **Labels:** **[L]** locked canon/brief · **[S]** sourced (URL §13) ·
> **[P]** Eclipsia proposal, tune by spreadsheet + playtest.
> **Distinct from `19-economy-progression.md`:** 19 owns XP/crystal/coin
> faucets, costs and power growth. This file owns *felt challenge*:
> difficulty options, assists, enemy/boss tuning, death cost, regional
> bands as challenge, and the tuning loop. Where numbers meet (player
> power vs enemy HP), 19 supplies player power; this file supplies the
> target time-to-kill / hits-to-die and proves it in playtests.
> **Out of scope:** monetization, localization, accessibility programme,
> marketing. (Assists below are difficulty design; they do not claim to
> be an accessibility programme.)

---

## 1. Purpose

Eclipsia is a story game with fast crystal-shard combat on a phone.
Difficulty must therefore satisfy three players at once:

1. The story player who must reach Chapter 1's ending without a wall.
2. The action player who wants telegraphs, dash timing and form choice
   to matter — mastery must be visible.
3. The interrupted mobile player whose "skill" varies by bus ride,
   battery, thumb fatigue and screen size.

Locked combat facts this file tunes around **[L]**: forms Dual Blades /
Sword / Scythe, 3 skills + ultimate per form, ultimate enhances the form
and damages Elyra herself (never below 1 HP), dash, soft auto-aim,
telegraph floor 0.45 s, max 6 enemies / 3 simultaneous telegraphs,
boss phases at 66% / 33% HP, sanctuary respawn + free fast travel,
input buffer 200 ms, regional-band scaling direction, ordered main
quest in an open world.

## 2. Principles

1. **Difficulty is a relationship, not a number.** It is the balance
   between player ability and the barriers the game raises; the same
   fight is easy for one player and a wall for another **[S1]**. Tune
   the relationship (hits-to-die, time-to-kill, reaction window), not
   raw HP in isolation.
2. **Flow, in waves.** Challenge matched to growing skill, in a sawtooth:
   introduce (dip) → practise → peak → rest → next mechanic **[S1][S2]**.
   A straight-line ramp and a flat line both fail; rests are designed,
   not empty space between fights.
3. **Hard but fair = readable.** Every damaging thing is telegraphed
   (≥0.45 s floor **[L]**), every death is explainable by the player in
   one sentence ("I dashed into the second shape"). If testers say
   "unfair/random", that is a tuning bug, not a skill issue, until
   proven otherwise.
4. **Options without shame.** Descriptive names, changeable any time
   without losing progress, separate assists for separate barriers
   **[S1]** (Xbox Accessibility Guideline 108 / Game Accessibility
   Guidelines as summarised there). Never mocking names, never locked
   endings/content behind difficulty **[P, following S3]**.
5. **Assists adjust one barrier at a time.** Celeste's Assist Mode
   (game speed down to 50%, extra dashes, invincibility) and Hades'
   God Mode (20% damage resistance, +2% per death, cap 80%) are the
   reference philosophies: player chooses how much help, game does not
   punish the choice **[S3]**. Numbers are **[S]** for those games;
   Eclipsia equivalents are **[P]** in §4.
6. **Death is information with a price, not a tax on story.** Souls-like
   reframing — death as data point — only works if the run-back is
   short and something is learned/kept **[S2]**. Sanctuary loop §7.
7. **Numbers live in one spreadsheet.** Every tuning value in one table
   with formula columns (DPS, TTK, hits-to-die), tuned with playtest
   data, not vibes **[S1]**. If a number exists only in a scene file,
   it does not exist for balancing.
8. **Change one knob per tuning iteration.** Enemy HP, damage, count,
   telegraph time and aggression are different knobs with different
   felt effects **[S4]**; turning three at once teaches nothing.

## 3. Difficulty options philosophy **[P]**

Recommendation: **3 presets + independent assists**, changeable any
time from pause/sanctuary, no progress loss, no content gating.

| Preset **[P names]** | For whom | What changes (multipliers vs Standard) |
|---|---|---|
| **Story** | "I am here for Elyra and Briarford" | Enemy damage ×0.5, enemy HP ×0.8, telegraphs +0.15 s, max simultaneous telegraphs 2, ultimate self-cost halved |
| **Standard** (default, balanced-around) | First playthrough | ×1.0 everything; canon caps (6 enemies / 3 telegraphs **[L]**) |
| **Eclipse** | Action players, replay | Enemy damage ×1.35, HP ×1.15, aggression/cooldowns faster, telegraphs at canon floor (never below 0.45 s **[L]**), elites more frequent |

Why 3 and not 4+: guidance suggests four or more presets ideally
**[S1]**; a small studio balancing 3 presets × assists honestly beats
5 presets balanced by spreadsheet fiction. Revisit if playtest data
shows a gap between Story and Standard **[P]**. This trade-off is an
open decision (§12), not a settled claim.

Rules:

- Default is Standard; the choice is offered after first sanctuary /
  in pause (see `33`), with one-line descriptions of *what changes*,
  not who the player is. No "for beginners" shaming copy.
- Changing preset mid-boss: allowed, applies from next phase/attempt;
  never silently mid-telegraph.
- Presets never change: story, endings, quest rewards, crystal/XP
  rates (that is `19` territory and must not become a difficulty tax),
  enemy *patterns* (only numbers/timing/counts within canon caps).
- Eclipse is not "the real game". Marketing/copy must not imply Story
  players finished a lesser Eclipsia.

## 4. Assists (separate from presets) **[P]**

Each assist is a single-barrier dial, combinable with any preset,
described plainly in the menu:

| Assist | Range **[P]** | Barrier it removes | Guardrail |
|---|---|---|---|
| Damage taken | 100% / 75% / 50% / 25% | Execution mistakes | Does not change enemy HP/TTK |
| Telegraph time | +0 / +0.15 / +0.30 s | Reaction speed | Floor stays ≥0.45 s **[L]**; shapes unchanged |
| Dash cooldown | 100% / 75% / 50% | Positioning panic | Dash distance/i-frames unchanged |
| Auto-aim strength | Standard / Strong | Touch aiming | Never full lock-on that plays itself |
| Ultimate self-cost | Full / Half / None | Fear of pressing ultimate | Canon cost exists **[L]**; assist is player choice, recorded in save |
| Enemy count cap | 6 **[L]** / 4 / 3 | Overwhelm / readability | Story spawns respect cap by queueing, not deleting quest enemies |
| "Sanctuary mercy" | Off / On: after 3 deaths to same encounter, offer +25% damage resistance for that encounter | Wall-breaking, Hades-like **[S3 pattern]** | Offered, never auto-applied silently; expires on victory/leave |

Explicitly **not** assists: invincibility as a marketed mode, skip-boss
button, auto-play. (Celeste offers invincibility **[S3]**; Eclipsia's
story/action promise makes damage/telegraph dials the honest equivalent
**[P]** — open decision §12 if Neonyne wants a full assist floor.)

Save file records preset + assists; playtest reports always state them.
A balance claim without difficulty state is invalid evidence.

## 5. Dynamic difficulty (DDA) — pros, cons, verdict

DDA = game silently adjusts challenge from measured performance
(deaths, accuracy, time-to-kill) **[S5]**. Reference points: Resident
Evil 4's hidden scaling tiers, Left 4 Dead's AI Director pacing spawns
from estimated stress, Mario Kart rubber-banding **[S5][S2]**.

**Pros:** keeps players in flow without menu choices; rescues a player
having a bad session; pacing variety (Director-style spawn timing).
**Cons:** noticed DDA feels unfair/rigged ("rubber-banding keeps games
engaging but can feel unfair the moment players notice it" **[S2]**);
hidden stat changes break mastery learning (was that win mine?);
interacts unpredictably with presets/assists/regional bands; hard to
QC — every fight has two tunings, the shown and the secret.

**Eclipsia verdict [P]: no hidden stat DDA.** Instead:
- Explicit presets + assists (player-owned difficulty).
- Sanctuary mercy as an *offered*, visible, expiring aid (§4).
- Director-*style pacing only*: spawn timing/queueing within canon
  caps (6/3 **[L]**) may breathe based on current pressure — e.g. next
  enemy enters after a telegraph resolves — because that is encounter
  choreography, not secret stat surgery. Any pacing rule must be
  documented in the encounter sheet and identical across presets
  except where §3 says otherwise.
- If a future chapter wants DDA, it needs its own design note, opt-out,
  and playtest proof that players cannot detect stat changes. Default
  answer stays no.

## 6. Enemy & encounter tuning

### 6.1 The tuning table (one spreadsheet, formula columns) **[S1 method]**

Columns per enemy: HP, damage/hit, telegraph s, cooldown s, speed,
role (chaser / charger / ranged / tank / support), region band,
XP/crystal (from `19`), then formulas: TTK per form, hits-to-die for
Elyra at expected level, DPS pressure in a 3-enemy group.

Target bands **[P]** (Standard, player at band-appropriate level):

| Metric | Trash enemy | Elite | Boss |
|---|---|---|---|
| Time-to-kill (focused, one form) | 3–6 s | 20–40 s | 2.5–4.5 min total |
| Hits to kill Elyra (full HP, no heal) | 6–10 hits | 4–6 hits | 3–5 hits per phase mistake pattern |
| Telegraph | 0.6–0.9 s | 0.5–0.8 s | 0.45–0.8 s, never <0.45 **[L]** |
| Recovery/punish window after attack | ≥0.8 s | ≥0.6 s | ≥0.7 s after big attacks |
| Deaths expected, first attempt (median tester) | ~0 | 0–1 | 1–3 |

These are starting hypotheses. A boss at 6 minutes with 0 deaths is a
sponge; a trash mob at 12 s TTK is a tax. Both are FAILs against the
table even if "balanced" by feel.

### 6.2 Encounter composition rules **[P]**

- Canon caps are ceilings: ≤6 active enemies, ≤3 simultaneous
  telegraphs **[L]**. Teaching/early Briarford: ≤4 / ≤2 (see `33`).
- One new enemy type at a time; second appearance pairs it with a known
  type; third appearance is the exam. Never debut two mechanics in one
  fight.
- Roles before numbers: a fight is hard because a charger forces dash
  while a ranged enemy punishes standing still — not because HP rose.
  Adding a pattern/mix raises felt difficulty with novelty; raising
  only HP/damage is the easiest knob and the easiest to spot **[S4]**.
- Telegraph language is global: same shape/colour/sound family = same
  meaning in every region. Difficulty never comes from re-learning
  what red means. (Colour-vision specifics belong to the accessibility
  programme, out of scope here; shape+sound redundancy is still
  required by fairness principle §2.3.)
- Spawn fairness: no off-screen charger telegraphs, no spawn-inside-
  telegraph, queue spawns visibly (gate/portal/approach) so count cap
  never feels like teleporting punishment.
- Form relevance: some enemies favour a form (arc vs single-target vs
  reach) but no normal enemy is immune to a form. Hard immunity is a
  boss-phase mechanic at most, telegraphed in fiction.

### 6.3 Boss tuning (phases 66% / 33% **[L]**)

- Phase 1 teaches the boss's two core attacks at generous telegraphs;
  Phase 2 (≤66%) adds one mechanic or combination; Phase 3 (≤33%)
  combines known attacks at higher density — escalation by *new
  behaviour*, not only stat inflation **[S6 pattern]**.
- Phase transition: brief respite + clear audio/visual signature;
  player can heal/reposition; no damage during transition cutscene
  unless the player can also act.
- Adds (summoned enemies) count toward canon caps; boss + adds must
  never produce >3 simultaneous telegraphs **[L]**.
- Enrage timers: none in Chapter 1 **[P]**. A story boss that walls a
  slow-but-learning player on a clock contradicts §2.6.
- Boss HP is tuned from TTK target (§6.1) using expected form DPS from
  `19`, then verified by timed playtests per preset. If Story TTK
  exceeds Standard TTK, multipliers are wrong (Story HP ×0.8 **[P]**).
- Every boss attack row lists: telegraph s, shape, damage, recovery,
  dash-answer, form-answer, assist interaction (telegraph assist adds
  time; it never removes the shape).

## 7. Death loop & sanctuary

Canon: death returns Elyra to last sanctuary; free sanctuary-to-
sanctuary fast travel once discovered **[L]**.

Tuning rules **[P]**:

- **Cost of death = position + time + consumables used.** No XP loss,
  no crystal loss, no quest reset, no equipment damage (no gear **[L]**
  per `19`). Story players must never fear death more than the fight.
- **Run-back budget:** ≤60 s from sanctuary respawn to re-engaging the
  thing that killed you, in Chapter 1; ≤90 s later chapters. Measure
  it; a 3-minute run-back through respawned trash is difficulty by
  tedium. Fast travel + shortcuts exist to honour this budget.
- **Respawn rules:** normal enemies in the immediate area reset;
  elites/bosses reset fully (phase 1) — partial boss HP persistence
  teaches suicide-rushing; opened gates/shortcuts/quest flags persist.
- **Heal economy:** sanctuary rest fully heals; in-field healing is
  limited (consumable/cooldown per `19`) so attrition matters between
  sanctuaries. Sanctuary spacing is therefore a difficulty knob:
  Chapter 1 sanctuaries before/after each peak, never two peaks
  without a rest option.
- **Death screen:** one line of cause if known ("Caught in the
  charger's path"), respawn prompt, assist/preset shortcut after
  repeated deaths ("Adjust difficulty?" → menu, no shame copy).
  Death-to-control time ≤5 s **[P]**; no unskippable death cutscene
  after the first.
- **Ultimate self-damage** can never be the killing blow (floor 1 HP
  **[L]**) — death by your own ultimate in a story game reads as a
  bug, however canon the cost is.

## 8. Regional-band scaling

Direction **[L]**: open world, ordered main quest, diegetic gating,
regional bands. Method: **bounded hybrid scaling** **[S7]** — each
area has an authored level band; encounters adjust only inside the
band; a few deliberately over/under-levelled places remain.

Rules **[P]**:

1. Every region/sub-area sheet states: band (e.g. Briarford outskirts
   Lv 1–5, deeper West Lv 5–9 — numbers illustrative **[P]**, real
   bands from `19`/`21`), intended arrival level, sanctuary locations,
   "danger sign" fiction (corruption density, NPC warnings, enemy
   silhouettes) so geography communicates risk **[S7]**.
2. Inside the band, enemy level = clamp(player level, band min, band
   max) or authored fixed per encounter — pick one per area and write
   it down. Bosses/elites are authored fixed, never scaled to player.
3. Returning over-levelled must feel powerful: old trash dies in 1–2
   hits, and that is a *reward*, not a bug to scale away **[S7]**.
   Unrestricted scaling that makes every region identical is rejected.
4. Entering under-levelled is allowed (open world) but legible: damage
   numbers, enemy nameplate level/band hint, and NPC warning agree.
   Diegetic gates (bridge out, ward, story lock) beat invisible walls;
   a stat wall with no fiction is a FAIL.
5. Scaling changes composition/variant before raw stats where possible
   (armoured variant, extra role) **[S7]**; HP-only scaling is the
   last resort and capped inside the band.
6. Main-quest encounters are tuned to the *expected* level on arrival
   via ordered chain; side content may sit ±2 levels **[P]** around
   it. If playtesters arrive 4 levels under because quest XP was
   skipped, that is a `19` faucet problem — do not secretly scale the
   boss down (see DDA verdict §5).

## 9. Playtest tuning loop (step workflow)

1. **Hypothesis:** name the felt problem ("Briarford charger kills
   story players"), the knob, the change, the predicted metric move.
   One knob per iteration (§2.8).
2. **Spreadsheet first:** update tuning table, check TTK/hits-to-die
   formulas across presets and band levels; no scene-only edits.
3. **Build & instrument:** deaths by encounter/cause, TTK per enemy,
   damage taken per fight, dash-after-telegraph success, ultimate use
   rate, preset/assist state, time sanctuary→death→re-engage.
4. **Cold + returning testers:** n stated always; median and worst-
   quartile reported, not only averages. Maker does not coach; maker
   does not self-QC the verdict.
5. **Compare to target bands** (§6.1) and funnel (quit points, death
   clusters). A death cluster at one telegraph = readability fix
   before damage fix.
6. **Decide:** keep / revert / iterate; record in tuning log with
   build, numbers before/after, evidence. Reverted changes stay in
   the log so they are not re-tried by amnesia.
7. **Regression across presets:** Story must be strictly easier on
   every metric; Eclipse strictly harder; assists monotonic (more
   assist never harder). Automated spreadsheet checks + one played
   fight per preset.
8. **Device truth:** tuning done on editor/mouse is NOT RUN for mobile
   difficulty. Touch latency, thumb occlusion and 200 ms buffer **[L]**
   are part of reaction windows; final tuning passes happen on phone
   (device verdict gate = Neonyne).

Cadence **[P]**: tuning pass per encounter when built, per chapter
when assembled, and after any `19` power-curve change (player DPS/HP
change invalidates every TTK in this file until re-checked).

## 10. Checklists

**Per encounter:**
- [ ] Band, intended level, preset multipliers applied from table
- [ ] ≤6 enemies / ≤3 telegraphs **[L]**; roles listed, one new thing max
- [ ] Every attack: telegraph ≥0.45 s **[L]**, shape/sound consistent
- [ ] TTK + hits-to-die inside §6.1 bands (spreadsheet formula shown)
- [ ] Sanctuary/run-back ≤60 s (Ch.1) **[P]**; rest before peak
- [ ] Form favour without form immunity; ultimate useful, not required
- [ ] Death cause explainable; respawn state defined

**Per boss:**
- [ ] Phases at 66/33 **[L]**, each adds behaviour, transition respite
- [ ] Attack table complete; adds respect caps; no enrage (Ch.1)
- [ ] Timed TTK per preset inside target; median deaths 1–3 first try **[P]**

**Per difficulty change:**
- [ ] One knob, hypothesis, predicted metric, tuning-log entry
- [ ] Spreadsheet updated before scene; presets/assists monotonic
- [ ] Played on device; n and difficulty states reported


## 11. QC gates

Verdicts only **PASS / FAIL / NOT RUN / BLOCKED**, with build, device,
preset/assist state and n testers as evidence.

| Gate | PASS requires | FAIL examples |
|---|---|---|
| G1 Readability | ≥90% **[P]** of deaths, tester can name the telegraph/cause unprompted | "Random/unfair" cluster; off-screen damage |
| G2 Canon caps | No fight exceeds 6 enemies / 3 telegraphs **[L]**; telegraphs ≥0.45 s **[L]** incl. Eclipse | Eclipse shortens below floor; adds break cap |
| G3 TTK bands | Trash/elite/boss TTK + hits-to-die inside §6.1 **[P]** on device, per preset | Sponge boss; one-hit trash on Standard |
| G4 Preset honesty | Story strictly easier, Eclipse strictly harder, on deaths/TTK/damage-taken | Story TTK > Standard; Eclipse only HP+ |
| G5 Assist monotonicity | Each assist step measurably eases its barrier, combinable, changeable mid-game without progress loss | Assist locks save/ending; shame copy |
| G6 Death loop | Respawn at sanctuary, run-back ≤60 s Ch.1 **[P]**, no XP/crystal/quest loss, death-to-control ≤5 s **[P]** | 3-min run-back; progress tax |
| G7 Regional bands | Band sheets exist; under-level entry legible; over-level return feels powerful; bosses fixed | Whole world scales to player; invisible stat wall |
| G8 No hidden DDA | Code/design audit: no silent stat adjustment; mercy is offered/visible | Secret damage scaling found in build |
| G9 Ultimate balance | Ultimate used voluntarily after teaching; self-cost never kills **[L]**; not mandatory for normal fights | Nobody presses it / every fight requires it |
| G10 Tuning log | Every number change logged with hypothesis + evidence; spreadsheet == build values | Scene-only numbers; unlogged "feel" tweaks |

BLOCKED examples: player power curve from `19` not yet fixed (TTK
cannot be proven), boss not built, no device build. Name blocker/owner.
NOT RUN is a valid, honest verdict; it blocks any "balanced" claim.

## 12. Anti-patterns & open decisions

**Anti-patterns:**
- Difficulty = enemy HP sponge; Eclipse = same fight, longer.
- Mocking preset names, locked endings, reduced rewards on Story.
- Hidden rubber-banding/DDA stat surgery (§5).
- Telegraphs below 0.45 s **[L]** "for hardcore players" — floor is canon.
- Death taxes: XP/currency loss, quest reset, long run-backs, respawned
  gauntlets between sanctuary and boss.
- Full level scaling that erases place identity and growth **[S7]**.
- Tuning on desktop/editor and calling mobile difficulty done.
- Changing HP + damage + count + telegraph in one "balance pass".
- Averaging away the worst quartile — story players live there.
- Balancing around the best tester (or the maker) as "normal".

**Open decisions:**
1. Presets: 3 (this file) vs 4+ per guidance **[S1]**? Names final?
2. Assist floor: is there an invincibility/story-skip option, Celeste-
   style **[S3]**, or are dials the floor? (Identity/promise call.)
3. Sanctuary mercy: threshold (3 deaths **[P]**), size, expiry — and
   does it exist on Eclipse?
4. Ultimate self-cost values per form and assist interaction (`19`/`07`
   own numbers; this file owns felt fairness).
5. Regional band numbers per area and clamp-vs-fixed per encounter.
6. Boss death expectation: is 1–3 median deaths **[P]** right for a
   story-first Chapter 1, or should first boss be near-zero-death?
7. Enemy level display: shown, band hint only, or fiction only?
8. New Game+ / post-game Eclipse modifiers — later chapter decision,
   do not build in Chapter 1.

## 13. Sources (accessed 2026-12-27)

- **[S1]** Difficulty and balancing guide — waves/rests, 4+ presets,
  change any time, separate assists, descriptive names (Xbox
  Accessibility Guideline 108; Game Accessibility Guidelines),
  spreadsheet + playtest-data tuning.
  https://playtested.guide/make-games/guides/difficulty-and-balancing/
- **[S2]** How Game Difficulty Works — flow theory, rubber-banding
  fairness risk, soulslike death-as-information, DDA history
  (Resident Evil 4, Left 4 Dead AI Director).
  https://scihub101.com/gaming/how-game-difficulty-works-the-science-of-challenge-and-flow
- **[S3]** Difficulty setting guide — Celeste Assist Mode (50% speed,
  extra dashes, invincibility) and Hades God Mode (20% + 2%/death,
  cap 80%) numbers and philosophy.
  https://perthro.io/blog/2026-10-03-how-to-choose-a-difficulty-setting
- **[S4]** Game Difficulty Design: Hard but Fair — five difficulty
  knobs (execution/decision/information/time/cost), pattern-mix vs
  stat inflation, cost of failure.
  https://www.kekestudio.app/blog/difficulty-design
- **[S5]** Dynamic Difficulty Adjustment — monitor→heuristic→actuator,
  invisibility requirement, RE4/Left 4 Dead/Mario Kart examples.
  https://ludolib.net/en/game-design--and--art/game-design/dynamic-difficulty-adjustment
- **[S6]** Boss design reference — telegraph-react-punish loop, phase
  escalation by new mechanics not stat inflation.
  https://salt-and-steel.pages.dev/docs/15/boss-design
- **[S7]** Level scaling vs fixed enemies — bounded hybrid scaling:
  authored bands, clamp inside band, preserve over/under-levelled
  places and visible growth.
  https://www.cloudspress.com/level-scaling-vs-fixed-level-enemies-which-rpg-system-is-better/

*Source quality note:* S1 summarises official accessibility guidance;
S3's Celeste/Hades numbers are widely reported design facts; S2/S4–S7
are practitioner/theory sources. All Eclipsia multipliers, bands and
targets above are **[P]** until device playtests prove them.
