---
name: npc-routines-anchors
description: Eclipsia NPC routines and anchors — every town NPC gets exactly 3 anchors (home, work, Market Green/social), priority story > event > weather > routine, no clock-gated shops in Chapter 1, fixed talk spots, and a data schema. Use when placing/scheduling Briarford or any Chapter 1 NPC, when NPCs wander randomly, vanish, block doors/paths, or a quest/shop NPC cannot be found, or when writing NPC schedule data. Owns routines/anchors/talk spots; settlement-design owns town logic, game-ai owns decision models (FSM/BT/utility/pathfinding), world-layout-qc owns scoring the result.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# NPC Routines & Anchors

Purpose: a small town the player can learn. An NPC the player can predict
("the smith is at the forge, or at Market Green at dusk") feels alive;
an NPC wandering at random feels like a bug, and a quest NPC who is
never where the quest says is a softlock in practice. Consistency over
wandering, always.

## When to use

Placing or scheduling any Chapter 1 town NPC; adding a shop/quest/
service NPC; NPCs read as random, missing, duplicated, or in the way;
writing/reviewing NPC schedule data; a playtest/QC report says "couldn't
find X". Not for enemy/combat AI, not for town layout itself.

## Owns vs adjacent

| This skill owns | Adjacent skill owns |
|---|---|
| Anchors, routine tables, priority resolution, talk spots, schedule data schema, findability | `settlement-design` — town logic: districts, functions, why home/work/market sit where they do |
| Which anchor wins right now, and where the NPC stands to be talked to | `game-ai` — decision models: FSM/BT/utility, perception, steering, A* pathfinding between anchors |
| The routine as authored data | `world-layout-qc` — scoring: NPC-anchor axis, density, blockers; QC only, never authors routines |
| | `dialogue-systems` / `quest-mission-design` — what they say / quest logic; this skill only guarantees they are findable when it matters |
| | `cainos-style-copy` — how the NPC looks; never schedule by sprite |

Boundary rule: if the question is "where should the smithy be?" →
settlement-design. "How does he path there without sticking on corners?"
→ game-ai. "Where is he at dusk, and can the player find him?" → here.
"Does the town pass?" → world-layout-qc.

## The 3-anchor rule

Every named/talking NPC has **exactly 3 anchors**:

1. **Home** — where they sleep / start and end the day. A door or a
   specific interior/exterior spot tied to their house. Homeless/visitor
   NPCs anchor to inn bed, camp, or shrine bench — still named, still one.
2. **Work** — forge, stall, counter, field, dock, shrine post. Their
   function in the town, visible doing it (idle/work anim at the spot,
   not standing in the road nearby).
3. **Market Green / social** — the shared social anchor: Market Green
   bench, well, inn table, shrine steps. This is what makes the town
   feel populated at gathering times and gives the player one place to
   sweep for anyone.

Rules:

- No 4th anchor in Chapter 1. A 4th place is a story/event override
  (below), not a routine. More anchors = less learnable = worse.
- Anchors are **points with facing**, not zones. "Somewhere near the
  forge" is not an anchor; `(tile x,y, facing, talk_spot)` is.
- Crowd/background extras (no name, no dialogue) may share a social
  anchor pool, but still anchor — no free-roam wanderers in Chapter 1.
- Two NPCs may share an anchor point only at different routine blocks;
  same-block sharing needs distinct points (bench seats, stall sides),
  never stacked sprites.
- Anchor must be reachable, on walkable ground, Y-sort correct, and not
  inside another NPC's talk spot (below).

## Priority: story > event > weather > routine

Resolve the NPC's current anchor by strict priority. Higher wins
outright; never blend, never randomise between layers.

1. **Story** — quest/cutscene placement. If the story needs Maren at the
   gate, she is at the gate, full stop, until the beat releases her.
   Story placement also pins the talk spot and disables routine drift.
2. **Event** — town event (market day, festival, alarm, funeral).
   Event table overrides routine for its duration; NPCs go to their
   event anchor (usually Market Green) or their event post.
3. **Weather** — rain/storm/ashfall sends outdoor workers under cover:
   work anchor → covered variant (awning, doorway, inn) or home.
   Weather never moves a shop/quest NPC somewhere unfindable (below).
4. **Routine** — the default daily table over the 3 anchors.

Every override names its release condition (quest flag, event end,
weather clear). An override with no release = NPC lost forever = blocker.
On release, NPC returns to whatever routine block is current — not to
where they "would have been" simulated minute-by-minute.

## No clock-gated shops in Chapter 1

- **Shops and services are never closed by the clock in Chapter 1.**
  No "come back at 9am", no shopkeeper asleep/unfindable, no locked
  shop door at night blocking progress, purchases, or quest turn-in.
- The shopkeeper still has 3 anchors and a visible routine — but the
  **service follows the person**: talk to them at work, Market Green,
  or home doorstep and the shop opens. Or keep them at the work anchor
  during all playable hours and let only flavour NPCs keep hours.
- Same for quest turn-in, healing, save, and any Gate 1A-required
  service: findable and usable whenever the player can reach the town.
- Day/night is mood and routine flavour in Chapter 1, never a lock.
  Clock-gating may be revisited in a later chapter only with a user
  ruling; do not smuggle it in via "realism".

## Talk spots

- Every anchor has a **talk spot**: the tile(s) the player stands on to
  talk, plus the NPC's facing toward it. Author it; don't leave it to
  proximity radius luck.
- Talk spot is on the path side, never behind a counter the player
  can't cross unless the counter-talk is the designed interaction
  (then the spot is at the counter front, NPC facing out).
- Talk spot never on a door tile, never in a doorway, never on the
  golden path's narrow point — talking must not block traffic or the
  player's own route, and the NPC body never blocks a door/path.
- If the player talks mid-transit between anchors, NPC stops, faces
  player, dialogue runs; after, resumes to the resolved anchor. Never
  walk away mid-dialogue, never drag the player.
- Interaction prompt/range must reach the talk spot at game size on
  touch — verified in scene, not assumed (device check still NOT RUN
  until run; see locks).

## Routine table (Chapter 1 shape)

Keep blocks coarse — 4 blocks beat 24 hourly slots nobody can learn:

| Block | Typical anchor |
|---|---|
| Morning | Work (home → work transit at block start) |
| Midday | Work, or Market Green for social/errand NPCs |
| Dusk | Market Green / social — the gathering beat; town reads alive |
| Night | Home (flavour NPCs); shop/quest NPCs stay findable per above |

- Stagger block transitions by a few minutes per NPC so the whole town
  doesn't teleport/march in lockstep; transit is walking, visible,
  on paths — never fade-teleport in view of the player. Off-screen
  repositioning on block change is fine.
- Idle behaviour at anchor: work anim, sit, sweep, tend stall, chat
  pair. Standing statue-still facing south at all 3 anchors = FAIL;
  the anchor must read as the activity.
- Pair/group beats at Market Green (two NPCs facing each other) are
  authored as matched anchors, not emergent wandering.

## Data schema

One record per NPC; data-driven, no per-NPC code branches. GDScript
Resource or JSON/CSV loaded into a Dictionary — same fields either way.

```text
npc_id            string   unique, stable ("smith_tomas")
display_name      string
role              enum     shop | quest | service | flavour | crowd
home_anchor       Anchor
work_anchor       Anchor
social_anchor     Anchor   # Market Green or named social spot
routine           [ {block: morning|midday|dusk|night,
                     anchor: home|work|social,
                     idle: anim_id, offset_min: int} ]   # covers all 4 blocks
weather_anchor    enum     home|work|social|covered_variant_of_work
service_always    bool     true for shop/quest/service in Ch1 (see lock)
story_overrides   [ {flag, anchor_point, talk_spot, release_flag} ]
event_overrides   [ {event_id, anchor_point, talk_spot} ]

Anchor = { scene, tile: Vector2i, facing: N|S|E|W,
           talk_spot: Vector2i, idle: anim_id }
```

Validation (authoring-time, fail loud): exactly 3 anchors present;
every anchor + talk spot walkable and in-scene; routine covers all 4
blocks; `service_always=true` for shop/quest/service; every override
has a release; no two same-block anchors share a tile; talk spot ≠
door/path pinch tile. A record failing validation does not ship as a
candidate.

## Workflow

1. **Roster first**: list Chapter 1 NPCs, role each. Cut or merge
   flavour NPCs with no distinct home/work/social story — a smaller
   learnable cast beats a crowd of wanderers.
2. **Anchor pass on the plan**: mark home/work/Market Green points +
   talk spots on the town plan before placing sprites. Check door/path
   clearance and same-block collisions on paper.
3. **Routine tables**: 4 blocks each, dusk gathering intentional,
   transitions staggered.
4. **Overrides**: story/event/weather entries with releases; confirm
   priority resolution story > event > weather > routine in code/data,
   not by convention.
5. **Service check**: every shop/quest/service NPC findable + usable in
   every block and weather. Walk the matrix: 4 blocks × weather ×
   story states for required NPCs.
6. **In-scene proof**: screenshots/video at 1280×720 game size per
   block (dusk Market Green especially), talk prompt shown at each
   anchor type, transit on paths. Then independent QC (world-layout-qc
   scores; maker never self-QCs).

## Eclipsia locks

- **Chapter 1 first, simple layout.** Briarford-scale cast; no
  simulation depth (needs, economy, relationships) in Chapter 1.
- **No clock-gated shops/services in Chapter 1** (above). User ruling
  required to change.
- **QC ≥70/100 = move on** (world-layout-qc scores; <70 redo failing
  axes). Blocker at any score: required NPC unfindable/unreachable,
  override with no release, NPC/talk spot blocking door or golden path.
- **Maker never self-QCs.** Independent QC named **QC** only.
- **Candidate ≠ done.** Done = validator/QC PASS + integration + user
  verdict. Chapter 1 NOT READY, Gate 1A 0/18 until verdicts land.
- **Device NOT RUN** until actually run on the POCO X6 Pro: touch talk
  range, FPS with full cast, fresh-player find-the-smith test are
  NOT RUN, never blended into PASS.
- Cainos native scale for placement checks: 32px tile, ~48px human,
  display integer 2×/3× (style itself: `cainos-style-copy`).

## Pitfalls

- Random wander radius dressed up as "alive" — unfindable, unlearnable,
  blocks doors. The fix is anchors + idle activity, not more motion.
- Hourly schedules copied from big sim games; Chapter 1 players learn
  4 blocks, not 24 slots.
- Shopkeeper "realistically" asleep; player softlocked out of buying
  the quest item. Realism loses to the no-clock-gate lock.
- Weather/event override with no release, or story override that never
  hands back to routine — NPC stranded at the gate forever.
- Talk spot behind the stall/counter with no counter interaction, or
  prompt range that only works with keyboard precision, not touch.
- Whole town transitioning on the same tick; lockstep march / mass
  teleport in view.
- Anchors as zones ("near market") — NPC ends up in the fountain,
  in a wall, or stacked on another NPC.
- Adding a 4th/5th anchor per NPC to show off the town; each addition
  dilutes findability. Use event overrides for special places.
- Scoring your own routine table. Maker ≠ QC.

## Proof required

- Roster + anchor table (3 anchors, talk spots, routine blocks) as data,
  validation output clean.
- Block matrix for required NPCs: where each shop/quest/service NPC is
  in morning/midday/dusk/night + weather + active story beat, all
  findable/usable.
- Game-size (1280×720) screenshots: dusk Market Green gathering, one
  work anchor with idle activity, one talk prompt at a talk spot.
- Independent QC score ≥70 or blocker list; device/fresh-player
  findability explicitly NOT RUN until run.
