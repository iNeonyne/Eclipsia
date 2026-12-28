# 79 — Town Restoration & Rebuilding Progression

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

> Owner (BOUNDARIES): restoration projects, town-state progression,
> before/after world dressing, repair costs/verbs. 47 owns town life/
> routines, 32 dressing grammar, 69 kit pieces, 13 quests, 19 costs,
> 20/66 state. Scout gap 2026-12-27: "restoration" in only 6 files.
> Labels: [Canon] [Proposal]. Gates NOT RUN.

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
| Service | water/healing-adjacent interactable or vendor unlock (82) |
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
  derived tier (e.g. Briarford 0–3) computed, never hand-set (66
  one-writer law). Tier gates: ambient population density (47),
  vendor stock depth (82), festival/table scenes, map icon state (46).
- Before/after is **variant swapping**, not destruction sim: kit
  pieces have broken/repaired variants (69), collision/nav rebuilt
  per state and validated both ways (06/60). Streaming chunk carries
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
  grind (19 anti-grind, 71 no-materials stance: project materials
  are quest/key items, not a crafting inventory).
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
(corruption-clear outside plaza), shrine path mending (optional).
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
