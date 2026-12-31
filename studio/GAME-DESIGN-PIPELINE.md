# Game Design pipeline (2026-12-31)

Pipeline 4 of 8. Not a new pipeline: Story/Writing, Combat design and
Quest design are stages inside it. Owner direction: playable parts,
not million tests/non-results; deep unique characters; no generic
designs/story; merge PRs without owner. Money excluded.

Status: Chapter 1 NOT READY, Slice Proof NOT PASSED, LOCKED 0/45 min,
final art 0, POCO/fresh-player NOT RUN. Progress = LOCKED playable
minutes only (independent QC >=85+85 + POCO + owner verdict, same SHA).
Tests/specs/pages never count.

## Input -> output

Canon packet (versioned) -> segment contract -> beat sheet ->
dialogue/quest/combat data -> Coding wiring -> playable segment ->
independent design QC + fresh-player comprehension -> roadmap update.

One segment WIP, one integrator. A design lane brief must name:
segment, demo entry, player verbs, flags produced/consumed, checkpoint,
exit, proof. No segment = lane does not run unless it removes a named
blocker for that segment. Freeze new tools/specs unless segment blocker.

## Segment contract (machine-checked)

Every playable segment has one JSON contract, validated by
`studio/tools/game-design/game_design.py`:

- `id`, `chapter`, `minutes`, `entry_flag`, `exit_flag`, `checkpoint`
- `beats[]`: minutes, verb, objective, flag out, dialogue box cap
- `flags[]`: name, producer, consumer, save field, values; choice flags
  are consumed **by value** (presence-only check = FAIL: "Not yet" must
  not unlock progression)
- `combat`: verbs taught, enemy tells (RED, telegraph >=0.60s Ch1),
  frame-data source, death/checkpoint rule, assist options
- `quests[]`: giver, objective, target, turn-in, payoff flag,
  town/world change; side quest with no payoff/change is cut
- `rewards[]`: Chapter 1 exactly 2 authored verb-rewards, no tree,
  points, XP/material grind; story rewards (name/meal/register) counted
  separately and never gate combat verbs
- `anti_generic`: swap / remove-gimmick / blind-voice / cost /
  fake-choice / mystery-load checks with cited beat + fix
- `proof`: one proof per gate/part/SHA, max 3 rounds, temporal proof
  for motion, maker != QC, fresh-player thresholds, POCO gate

Validator FAIL = design not ready to wire. Validator PASS != playable,
!= QC pass, != locked minutes.

Chapter 1 contract: `studio/design/ch1-hook.segment.json` (Hook 5m).

## Story stage

See `studio/STORY-WRITING-PIPELINE.md`: 3 blind writers (character /
playable / world), reviewer team aspect floors, weighted >=85 + canon
>=85 + originality >=85 + zero S1, one-spine max-3-transplant synthesis.
Writers brief only from the versioned canon packet; stale story JSON /
drafts are history, quarantined from briefs until reconciled.

Playable story rules:
- Player does the story: every beat changes verb/space/enemy/resource/
  relationship. No unskippable scene >90s, no critical-path speech
  >4 boxes without choice/action, dialogue box <=140 chars EN.
- Mystery about the past, never about where to go next: one soft
  objective line always visible.
- Every choice: consequence soon AND later, flag setter+reader+save.
  Fake choice = FAIL.
- Mystery load cap: max 2 open hooks per 5-minute segment.
- Named character: want that can hurt, contradiction, cost, voice
  fingerprint, >=3 non-transferable details, visual cause. Kind-only
  healer / saintly amnesiac / exposition elder = anti-generic FAIL.

Canon conflicts found 2026-12-31 (resolve in canon packet v2 before
Town/Boss build; Hook greybox may proceed):
1. "El" spent in Hook vs earned intimacy marker: provisional fix —
   Hook uses "Elyra" only; "El" earned in Town/Field after a shared
   verb, flag `ch1_name_el_earned`.
2. Named/fed twice: Hook = name offered, water only; Alba's meal +
   register stays first food / belonging payoff. Maren ledger =
   patient/watch; Alba register = person. Play the two books.
3. Maren ledger page / 3-day cut / second knot imply prior contact:
   commit with present cost or cut to blank page written in-scene.
4. Rewards: Dawnbrand/Dual Blades vs Shard Dash-Strike + Halo
   Parry-Counter vs A-114 one blade. Provisional: one blade only;
   "Dawnbrand" is Briarford's name for it, not a form; reward ids
   `shard_dash` / `halo_parry` stay, display names relationship-taught
   (owner override). No XP/material rewards.
5. Chapter order: Hook naming -> Town -> Field -> Boss -> Exit.
   Nia/Maren appear in Hook; follower/assist waits until Field.

## Combat stage

Design spec -> frame data as data -> Coding hitbox/tells -> Character/
Env art -> temporal QC + fresh-player. Animation illustrates frame
data, never redefines it.

- Teach one verb at a time, prompt at moment of need (CrossCode):
  Hook teaches move -> ATK -> dodge (RED telegraph) -> guard.
  First enemy dies to plain combo; break-by-interrupt only later.
- Perfect dodge = slow-time positioning; perfect guard = counter
  window (differentiated, Ys lesson). Guard counter gated by Reward 2;
  blocking works before it.
- Assist options are design, not cheat: damage taken, telegraph
  length sliders. Touch-first: ATK/DODGE/GUARD/SKILL/USE big buttons,
  hold-ATK heavy needs press+release+hold input path.
- Combat needs space, not just numbers: facing/range, telegraph ground
  shape at iso 35/45, displacement, knockback, hurt i-frames, enemy
  approach/leash/attack token, death -> checkpoint <3s to control,
  flags kept. Slow-time must scale scene/enemy time, not just a timer.
- Canon A-114: one crystal blade, shards only on attack active frames,
  never idle crystals. RED telegraphs only.

Current truth: `CombatGreybox` logic candidate (combo/heavy/dodge/
guard/parry/stagger, tested logic) is **not wired** in demo; demo ATK
is placeholder slash, no enemy/HUD/touch dodge-guard. Next playable
step is wiring, not more design: combat+quest+HUD+1 enemy+DODGE/GUARD
into demo at iso 35/45, one smoke-replay proof.

## Quest stage

Quest = giver + objective verb + target + turn-in + payoff flag +
visible town/world change. Fetch/collect with no change = cut.
Optional quests never gate rewards or main comprehension.

- Town plays bell debts, not a generic board/shop/rumour checklist:
  scratched debts are the diegetic quest board; each debt is a short
  verb (carry/listen/mend) revealing one household, order chosen by
  player, consequence read later. Ask verb must change a flag/item/
  quest state, not only print lore (Octopath lesson, one verb only).
- Main chain Hook->Town->Field->Boss->Exit is one flag table:
  producer/consumer/checkpoint/save/exit per segment. Flags written
  and never consumed = FAIL. Quest completion grants its reward in
  the same chain, idempotently; no manual caller gap.
- Side quests cap 3-5 Ch1, each story payoff + town change.

Current truth: `QuestState` logic candidate (exactly 2 rewards,
idempotent) is **not wired**; dialogue choices set flags by presence,
so decline choices can unlock progression — fix by value before Town.

## QC gates

Mechanical: segment validator (above) + referenced docs exist +
dialogue caps/line IDs + canon lint (no early creator/entity/prophecy
reveals, no respawn explanation in story).
Independent design QC (maker != QC): comprehension / verb-teach /
pacing / choice-meaning / quest-payoff, each >=85 to lock segment;
below = text defects/fixes, no owner pictures below art bar.
Fresh-player Hook: >=4/5 finish <=7 min unaided, >=4/5 can say who
named Elyra and why she follows, 0 softlocks, deaths median <=2.
NOT RUN until run; agent playthrough is not a substitute.
Art QC 85+85, POCO, owner verdict still gate LOCKED minutes.

## Research basis (adopt / adapt / reject)

CrossCode adopt one-verb teach + assist, reject twin-stick/tree.
Ys adopt perfect-defence reward, reject attribute gating/swap Ch1.
Octopath adopt one town verb + day/night states, reject reputation.
Eastward adopt hearth warmth, reject front-loaded exposition/errands.
Hyper Light adopt 2 verb-rewards + forgiving checkpoint, reject
wordlessness/directionless opening. Detail: JRPG-ACTION-DESIGN.md.

## Handoffs

Character: concept brief only after story gate; concept shown + owner
verdict before build (Elyra exempt). Coding: segment contract, flag
table, frame data. Environment: traversable route, spawn/collision/
door/occlusion at 35/45. Audio/UI: objective line, journal, prompts.
QC: walkthrough + comprehension questions + temporal proof.
