# 79 — Town Restoration & Rebuilding Progression

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: restoration projects, town-state progression, before/after world dressing, project costs/verbs (repair rules/outputs = 93). 47 owns town life/routines, 32 dressing grammar, 69 kit pieces, 13 quests, 19 costs, 20 save/streaming, 66 flags. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**D28 audit sync (2026-12-28):** restoration may open a shortcut/service, but must never create or require a border/wall ring or a story-flag load gate — traversal stays open, gating is soft only (`sealed_by_story` interactables, quest refusal, band scaling; 20/21). 'Route/shortcut opens' below means convenience, not first access to a fenced region. D24–D27 state no restoration rule here (power in levels/crystals below is progression currency, not idle floating crystals).

**79 resolution:** Restoration materials exist Ch1, used at the sanctuary workbench/hearths only (71 §8/78); town heraldry is the chosen #14101C + red cross (PB-D4 — blue/navy allowed elsewhere, not a ban).

## 0. Verdict

Restoration is Eclipsia's theme in systems form: the world is broken,
Elyra helps people mend it piece by piece, and **the town visibly
remembers**. [Proposal] Each settlement has a small authored project
list (Chapter 1 Briarford: 5–8 projects) — repair the well, reopen
the market stall, fix the bridge, relight the lamps — each changing
look, routines, services, and dialogue. Not base-building, not a
city sim, not a resource grind: authored mendings, chosen in flexible
order, permanent once done.

## 1. Project anatomy

Every project is one authored unit with five visible deltas:

| Delta | Example (well) |
|---|---|
| Look | broken well mesh → repaired variant (69 kit swap), rubble gone |
| Life | NPC routine gains well stop; queue vignette (47) |
| Service | water interactable (never a heal source — 96 closed list) or vendor unlock (82) |
| Words | barks + one short scene; journal entry (13) |
| World | route/shortcut opens, corruption cleared, sanctuary link |

A project with only a look delta is dressing (32), not restoration.
A project with only a reward popup is a quest (13), not restoration.
Require ≥3 deltas, including Life or Service.

## 2. Project lifecycle & verbs

States: `broken → known → funded/materials → building → done`.
Verbs the player uses, in escalating involvement:
**notice** (witness scene/rumour, 13 discovery) → **help** (side
quest, escort, clear corruption 73, fetch authored item) →
**fund** (coins/materials sink, 19) → **build** (short montage/
time-skip at rest, 78/72) → **celebrate** (table scene, barks).

- Not every project needs every verb; mix so restoration is not
  "pay coins 8 times". [Proposal] Ch1 mix: 2 quest-helped, 2 funded,
  1 corruption-cleared, 1 story-automatic (Second Bowl), rest optional.
- Building takes in-world time (rest/phase advance) but never real
  waiting timers, never pay-to-skip (monetization excluded).
- Order flexibility: projects independent unless authored chain
  (bridge before far-side stall). Main story never hard-gates on an
  optional project; story projects complete via story (66 flags).

## 3. Town state model

- One `town_state` per settlement = set of completed project ids +
  derived tier (Briarford 1–3, tier 1 = starting town; §10)
  computed, never hand-set (66
  one-writer law). Tier gates: ambient population density (47),
  vendor stock depth (82), festival/table scenes, map icon state (46).
- Before/after is **variant swapping**, not destruction sim: kit
  pieces have broken/repaired variants (69), collision/nav rebuilt
  per state and validated both ways (06/60). Streaming cell (64 m, PB-D8) carries
  state variants; only the active variant loads (20).
- Save: project ids in save (20); old saves migrate with projects
  defaulting broken; a done project never un-dones (except authored
  story damage with a re-mend path, writers' call 62/63).
- Corruption interaction (73): corrupted projects must be cleansed
  before repair; plaza corruption ban [Canon] means Briarford plaza
  projects are mundane mending, corruption projects live outside it.

## 4. Costs & economy guardrails

- Costs are sinks with a face: coins to named carpenter, timber from
  orchard quest, stone from quarry POI — never abstract "wood x50"
  grind (19 anti-grind; 71 §8: materials exist Ch1 for
  cooking/restoration, sanctuary workbench/hearth use only —
  named project materials, never a field crafting inventory).
- Total optional restoration cost per chapter is budgeted against
  chapter coin income (19/48) so a normal player can afford most
  projects without farming; completionists are not taxed.
- Rewards are the deltas themselves + small permanent conveniences
  (shortcut, service, hearth 78). No stat power from restoration —
  power stays in levels/crystals [Canon no gear].

## 5. People, not projects

- Each project has an owner NPC with want/verb/motif (31) who asks,
  works, and reacts. Anonymous notice-board projects are banned as
  the primary channel (13 side-quest discovery law); a ledger prop
  may summarise known projects (46 objective clarity).
- Workers appear during building state (47 routines), scaffolding
  dressing (32/69), hammering audio (14). Done state removes
  scaffolding cleanly — no eternal construction.
- Failure/refusal: declining help keeps project known, NPC asks
  again later without guilt mechanics; no town decay if ignored,
  no reputation loss (81 memory bits only).

## 6. Chapter/region scaling

Chapter 1 Briarford proves the loop small. Later settlements reuse
the system with regional project flavours (59 cultures, 69 culture
kits): South waterworks, East forge/dragon-roost, North archive/
garden, Center memorial restoration toward epilogue Garden Rows
[Canon]. Capital-scale restoration is chapter-story, not 30 projects.
Post-launch chapters add projects via 68 pipeline, save-compatible.

## 7. Data & validation

ProjectDef (56): `id, town, owner_npc, verbs[], cost, prerequisites[],
deltas{look_variant, routine_set, service, scene_id, route_flag},
state_flag`. Validator: variant pair exists, nav valid in both
states, owner NPC exists, cost within chapter budget, no main-path
gate on optional project, before/after capture pair for review (58).

## 8. Anti-patterns

Base-building freedom · resource grind · real-time build timers ·
project = pay coins, popup, nothing changes · eternal scaffolding ·
town decay punishment · restoration stat power · 30 identical
projects · broken state blocking main route with no alternative.

## 9. Gates (all NOT RUN)
**Gates (2026-12-28): NOT RUN;** owner = 79 playbook maker (this file); checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

- RS1 Ch1 project list authored with ≥3 deltas each, verb mix met.
- RS2 before/after capture pair per project at phone zoom (58).
- RS3 nav/collision valid in broken, building, done states (06/60).
- RS4 save/load + migration + streaming swap per state (20).
- RS5 cost budget vs chapter income signed by 48/19 owners.
- RS6 routines/services/barks change verified in populated capture.

## 10. Worked Chapter 1 slice [Proposal]

Briarford projects: Second Bowl reopening (story), well repair
(quest-help), market stall rebuild (funded, unlocks vendor 82),
lamp relighting (funded, night routines), orchard fence/bridge
(corruption-clear outside plaza). Shrine-path mending is NOT counted
as a settled Ch1 project: shrine identity is pending LEDGER D4 (95,
shrine ≠ sanctuary); it may only be added, as an optional project
with no sanctuary services, if that ruling lands.
Tier 1→2 at 3 projects: population + trader visits; tier 3 at 5:
table festival scene. Each project capture pair before/after.

## 11. Ticket checklist

- [ ] ProjectDef complete; ≥3 deltas incl. Life or Service
- [ ] Owner NPC carded; ask/work/react barks written
- [ ] Broken/building/done variants + nav valid in all states
- [ ] Cost inside chapter budget (19/48); materials are key items
- [ ] No main-path gate on optional project; order flexibility
- [ ] Town tier derived from project set, never hand-set
- [ ] Save/migration/streaming swap tested per state
- [ ] Before/after phone captures; gates RS1–RS6 stated
- [ ] Scaffolding/workers appear in building state, gone when done
- [ ] Decline path: project stays known, no decay, no guilt loop

## 12. Worked example — well repair, end to end [Proposal]

Walk the §10 well project through §2 states; each row must be
observable in-world, not only in a journal or popup:

| State | Player sees / does | System truth |
|---|---|---|
| `broken` | rubble, dry well, owner NPC want stated in dialogue | project id absent from `town_state`; broken variant + its nav active |
| `known` | ledger/journal summarises the ask; declining leaves it known | no cost taken, no decay, no reputation loss (§5) |
| `funded/materials` | help verb completed or authored materials handed to the named owner | cost recorded against the §4 chapter budget; materials leave as key items, never as a field-crafting stock |
| `building` | scaffolding + workers on routine, hammering audio; route still passable or honestly diverted | building variant + nav valid; advance tied to rest/phase, never a real waiting timer |
| `done` | repaired variant, rubble and scaffolding gone, queue vignette at the well, barks change | project id in `town_state`; tier re-derived, never hand-set; done never un-dones on save/load |

Pass reading: a reviewer who never opened the journal can still
tell the town changed (Look + Life), and the water interactable
grants no healing (§1 Service row; 96 closed list).

## 13. Failure modes & recovery

- **Look-only completion:** variant swaps but routines, barks and
  service stay broken-state → not restoration (§1); ticket reopens,
  deltas completed before the project counts toward tier.
- **Nav trap in one state:** broken/building/done collision or nav
  blocks the main route with no alternative → defect against RS3;
  fix the variant pair, never teleport the player around it.
- **Tier drift:** tier edited directly, or a done project lost on
  migration/streaming swap → restore derivation from the project
  set (§3); old-save default stays broken, done stays done.
- **Eternal construction:** scaffolding/workers persist after
  `done`, or vanish during `building` → state-variant mismatch;
  capture both states and repair the swap, not the dressing.
- **Guilt/decay pressure:** declining or ignoring a project
  punishes the player → remove the penalty; project stays `known`
  and the owner asks again later (§5).
- **Corruption shortcut:** a corrupted project repaired without
  cleansing, or corruption placed in the Briarford plaza → blocked
  by §3; cleanse-first order and plaza ban are not tuning knobs.

## 14. Evidence bundle (what unblocks RS1–RS6)

Per project, filed together so an independent checker can re-walk
it without trusting the maker: ProjectDef export (§7 fields),
before/building/after capture set at phone zoom from a matched
camera, nav/collision validation output for every state,
save → load → migrate round-trip record showing the project set
and derived tier, cost line traced to the signed chapter budget
(19/48), and a populated capture or routine log showing the Life
or Service delta. Name the build/commit the captures came from.
Until that bundle exists for a gate, its verdict stays **NOT RUN**
(§9) — a written project list alone passes nothing.
