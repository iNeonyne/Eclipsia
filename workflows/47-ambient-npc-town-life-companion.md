# 47 — Ambient NPC / Town Life + Companion Follower

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 1. Charter: a town that is alive when nobody is watching it perform; 2. Reference games — take / adapt / reject; 3. NPC tiers — spend authoring where the camera looks; 4. Architecture (Blazium/GDScript, per `40`); 5. Schedules and routines — cheap on mobile; 6. Wander and POI points; 7. States: idle, work, bark, talk, react; 8. Crowd density, logic LOD, movement without fighting the player; 9. Companion follower — Nia; 10. Day/night behaviour. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Project:** Eclipsia — story dark-fantasy action RPG, 3D isometric,
> pixel textures, **mobile-only Android touch**, Blazium/Godot GDScript,
> Blender, free tools only. Chapter 1 Briarford first. Cast in scope:
> Elyra (hero), Nia (companion; `[Canon]` dies end of Chapter 3), Maren
> (travelling healer), Alba, named villagers, unnamed ambient villagers.
> `[Canon]` Text dialogue only, no voice acting.
> **This file owns:** non-hostile life — schedules, wander/POI behaviour,
> idle/bark/talk states, crowd density + logic LOD, town vignettes,
> day/night behaviour, quest-state reactivity of townsfolk, and the
> companion-follower rules (Nia first, reusable later).
> **It does not own:** enemy brains/perception/tokens (`17`), which
> interactable is targeted and prompt/input rules (`42`), dialogue copy,
> voice, quest writing (`13`), town layout/districts/landmarks (`06`),
> GDScript architecture/testing craft (`40`), renderer/device budgets
> (`08`, `29`), save/streaming mechanics (`20`), interiors/roof
> occlusion (`43`), combat design (`07`). Cross-reference, never copy.
> **Labels:** `[Canon]` locked Eclipsia truth · `[Sourced]` external
> source cited in §19 · `[Proposal]` Eclipsia starting point to tune on
> device · `[Unknown]` not decided/measured. Never quote a `[Proposal]`
> number as a standard or as canon.
> **Excluded** (Neonyne, 2026-12-27): localization, accessibility,
> marketing, monetization. Do not re-propose them here.

## 1. Charter: a town that is alive when nobody is watching it perform

Ambient life fails in two opposite ways. Dead town: villagers frozen at
posts like shop mannequins, one line each, plaza empty between quests.
Noisy town: everyone wandering randomly, barks overlapping, bodies
shoving Elyra in doorways, schedules so complex a quest NPC is never
findable. Both read as fake; the second also costs frame time and
creates soft-locks.

> **Charter: every visible person has a job, a place, and a reason to
> move — legible in 5 seconds from the iso camera, cheap enough to run
> a whole town on a phone, and never in Elyra's way.**

Testable success criteria `[Proposal]`:

1. A fresh player standing in Briarford plaza for 30 s can say what
   three different people are doing and why (selling, carrying water,
   praying) without tapping anyone.
2. Leaving and returning at a different phase/quest state shows a
   visibly different town (who is out, where, what they say) — not the
   same tableau reset.
3. No ambient NPC ever blocks a doorway, dash lane, sanctuary, or quest
   target for more than a sidestep; Elyra never has to push through a
   crowd to play the game.
4. Nia is present, readable, and helpful-feeling, and the player never
   waits for her, rescues her, or loses a fight because of her.
5. Town life costs a bounded, measured slice of frame (§13); turning
   ambient density to zero is a debug switch, so its cost is provable.

## 2. Reference games — take / adapt / reject

Benchmarked per studio rule (≥3 reference games). Own-wording synthesis;
sources in §19.

### 2.1 Stardew Valley — authored daily schedules `[Sourced §19]`

Villagers follow authored daily routes (home → work → social spot →
home), resolved each morning by a priority chain: festival/weather/
relationship/season variants override the weekday route, which overrides
a default route; NPCs path to the next point at the listed time rather
than teleporting, so departure and arrival differ.

- **Take:** schedule-as-data with a priority resolver (first match
  wins, always a fallback); weather and event variants as schedule
  swaps, not special-case code; routes that make people *findable*
  because their day has a shape.
- **Adapt:** Stardew runs a full clock/calendar; Eclipsia Chapter 1
  does not need weekdays/seasons. Compress to phases of day (§10) and
  quest-state variants (§11). Fewer, stronger variants.
- **Reject:** schedule density that requires a wiki to find someone;
  any behaviour where an NPC destroys/overrides player-placed things
  or shoves through the player at speed. Quest-critical people must be
  findable or explicitly marked (`42` prompt/marker rules).

### 2.2 Skyrim / Creation Engine — package stack `[Sourced §19]`

Each actor holds an ordered stack of behaviour packages (escort, eat,
sleep, sandbox-at-home); the engine periodically re-evaluates and runs
the topmost package whose schedule + conditions pass, with quest-alias
packages layered above the actor's own list and a no-condition default
at the bottom so the actor always has something sensible to do.

- **Take:** the stack itself. It is the cleanest known answer to "quest
  needs her at the shrine *now*, but normally she works the stall":
  quest override > event > phase routine > default idle-at-home-post.
  Removing the override returns her to normal life with no cleanup code.
- **Adapt:** evaluate the stack on events (phase change, quest flag,
  stream-in, talk end), not on a per-NPC timer poll (§5.3). Eclipsia
  packages are small data resources, not a visual scripting system.
- **Reject:** Radiant-style generated quests and free-roam sandboxing
  across the whole map; deep condition graphs nobody can debug. If a
  package's conditions don't fit on one line, split or simplify it.

### 2.3 Breath of the Wild — reactive town behaviour `[Sourced §19]`

Townspeople keep home/work/night routines; rain sends outdoor NPCs
running for shelter and changes their lines; night shifts gathering
spots and guard posts; some quest meetings only happen at set hours.

- **Take:** one shared world stimulus (rain, night, alarm) visibly
  changing many people's behaviour at once — the cheapest "alive"
  signal there is. Weather/night lines, not just weather/night paths.
- **Adapt:** Briarford gets 2–3 stimuli max in Chapter 1 `[Proposal]`:
  phase (day/dusk/night), quest alarm/threat state, and rain only if
  weather exists in scope (open decision §18). Each stimulus is a
  schedule-variant key, reusing §2.1's resolver.
- **Reject:** hour-gated quest meetings with no in-game signposting on
  mobile sessions; NPCs fleeing so far they empty a quest area.

### 2.4 CrossCode — overheard dialogue (Xeno Dialogues) `[Sourced §19]`

NPCs talk to *each other* in small text bubbles when the player is
near; the player can chime in on highlighted topics. Party members
also comment contextually while exploring and fighting.

- **Take:** paired/group ambient conversations at POIs (market haggle,
  well gossip, shrine prayer) — two villagers talking sells a town
  harder than ten solo wanderers, and it is pure text, matching
  `[Canon]` no-voice. Companion contextual comments as a system, not
  one-off triggers.
- **Adapt:** bubbles must survive iso camera distance + phone screen:
  short lines (`13` bark budget: <8 words `[Proposal]` there), one
  conversation audible at a time near Elyra, generous cooldowns (§7).
  Chime-in only where `42`'s one-target invariant stays intact.
- **Reject:** bubble spam as wallpaper; conversations that repeat
  verbatim every pass. Rotate variants, retire lines after quest beats.

### 2.5 God of War (2018) — companion pillars `[Sourced §19]`

Atreus was built on four pillars — support the player, never hinder,
every action helpful, no babysitting — with off-screen warping to stay
nearby and timely, and he cannot die in normal play.

- **Take:** the pillars verbatim as Nia's design law (§9.1); warping
  as a feature, not a cheat; companion never a fail state.
- **Adapt:** iso camera sees more of the world than God of War's
  close camera, so warps must be stricter (off-screen or masked, §9.4)
  and Nia's positioning must read from above, not from barks alone.
- **Reject:** directed companion combat buttons and damage-share
  balancing as a core system unless combat (`07`) asks for it — Nia's
  Chapter 1 job is presence, story, and light support (§9.6, open
  decision §18).

## 3. NPC tiers — spend authoring where the camera looks

Not every villager is a character. Tier decides schedule depth,
dialogue budget, animation set, and logic LOD floor `[Proposal]`:

| Tier | Who | Schedule | Dialogue | Count/Briarford |
|---|---|---|---|---|
| T0 Companion | Nia | Follower system (§9) | Full scenes + barks (`13`) | 1 |
| T1 Named | Maren, Alba, quest givers, stall-keepers with names | Authored phase routine + quest overrides | Talk tree + barks | 6–10 |
| T2 Role | Warden, orchard pickers, shrine attendant, carter | Role routine template, personalised POIs | 1–3 talk lines + barks | 8–14 |
| T3 Ambient | Unnamed villagers, children, elders | POI wander loop in one district | Bark or single line, some silent | 10–20 pooled |

Rules:

- A T3 villager promoted by a quest becomes T1/T2 in data first
  (name, schedule, lines) — never a quest script puppeteering a T3.
- T3 bodies are pooled/reused across districts and chapters with
  palette/prop swaps (`31` character design owns look consistency);
  T1/T2 are unique. Never pool a face the story names.
- Every tier obeys the same never-block rules (§8.3). Tier buys
  authoring, not physics privileges.
## 4. Architecture (Blazium/GDScript, per `40`)

Follow `40` layering: data in `Resource`s (read-only at runtime),
mutable state on nodes, signals up/out, calls down, few autoloads.
Proposed shape `[Proposal]` — names to confirm against the codebase
before building, per `40` §0 current-state check:

- `NpcDefinition` (Resource): id, tier, home POI, role template id,
  talk/bark set ids (`13` owns copy), animation set id, speed class,
  essential flag (unkillable/absent-proof, `42` §9.1).
- `ScheduleEntry` (Resource): priority, conditions (phase, quest flag,
  weather, town state), POI id or POI group, activity id, duration
  range, facing/anchor. A schedule is an ordered array of entries —
  the §2.2 stack, flattened into data.
- `PoiPoint` (Node3D marker in level, `06` owns placement): id,
  district, activity slots (capacity), facing, queue/wait offsets,
  tags (`market`, `shelter`, `night_ok`, `quest_stage`).
- `AmbientNpc` (CharacterBody3D scene): definition ref, current
  package, small FSM (§7), `NavigationAgent3D`, animation player/tree,
  interactable component per `42` §3 (talk target contract).
- `TownLifeDirector` (one per loaded town/region scene, **not** a new
  autoload unless `40` allowlist is amended): owns phase clock input,
  stimulus broadcast, POI slot reservations, bark arbitration, logic
  LOD assignment, density budget. NPCs register on stream-in,
  unregister on stream-out (`20`).
- `CompanionFollower` (component on Nia): §9. Separate from
  `AmbientNpc`; shares movement/avoidance helpers only.

Hard rules:

- **No per-NPC `_process` polling for schedule/bark/POI decisions.**
  Decisions are event-driven (director tick, phase/flag change, arrival,
  talk end) plus staggered low-rate checks (§8.2). Movement itself
  runs in `_physics_process` only while actually moving `[Sourced
  §19: idle vs physics processing are separate costs; turn both off
  when unused]`.
- **IDs, not node references, in data and saves.** POI ids, NPC ids,
  package ids survive streaming and reload (`20`, `40` §2.5). A
  schedule entry pointing at a missing POI id is a validation error at
  load in debug, a fallback-to-home-post in release — never a crash,
  never a frozen NPC.
- Seed per NPC/phase from save data; reload must not reshuffle town.
## 5. Schedules and routines — cheap on mobile

### 5.1 Phase-based, not clock-based (Chapter 1)

`[Proposal]` Briarford runs on **phases**, not a minute clock:
`dawn / day / dusk / night`, advanced by story beats, sanctuary rest,
and (if adopted) a slow world timer — open decision §18. Phases give
Stardew/BotW-style routine change at a fraction of the authoring and
testing cost, and fit mobile session lengths: a player who plays
8 minutes still sees the town change state at authored moments.

- Each T1/T2 NPC authors 2–4 phase entries, not 24 hourly ones.
  Example shape (Maren, healer): dawn = shrine terrace (tending),
  day = plaza edge / house calls loop, dusk = well + market,
  night = lodging interior or absent (door line). Exact beats are
  writers' call (`13`); this file owns the mechanism.
- Phase length if timer-driven: long enough to finish a quest leg
  without the giver walking away mid-objective `[Proposal: ≥6–10 min
  real time per phase in towns]`, and **quest overrides freeze the
  relevant NPC** regardless of phase (§11).
- Sanctuary rest `[Canon: death/rest returns to sanctuary]` is a
  legitimate phase-advance: rest → dawn, town repopulated. That one
  rule teaches day/night without a clock UI.

### 5.2 The resolver (package stack, flattened)

On any re-evaluation, walk the NPC's entries top-down; first entry
whose conditions all pass wins `[Sourced pattern §19]`:

1. **Quest/scene override** (stage flag) — escort, wait-at-shrine,
   flee-to-hall, festival post.
2. **Stimulus variant** — alarm, rain-shelter, night (if not already
   the phase entry).
3. **Phase routine** — the authored day shape.
4. **Default** — home post / district wander. No conditions. Always
   exists. An NPC with no winning entry is a data bug (§4 validation).

Conditions are a closed vocabulary `[Proposal]`: `phase ==`,
`quest_flag`, `town_state`, `weather ==`, `companion_present`,
`talked_today`. New condition types need director support + a test;
no arbitrary expressions in data.

### 5.3 When re-evaluation happens (the cheap part)

- Phase change, town-state change, quest flag change: director
  broadcasts once; NPCs re-resolve in staggered batches (§8.2), not
  all in one frame.
- Arrival at POI, activity timer end, talk end, stream-in: that NPC
  only.
- **Never** per-frame, never on a 1 s timer for the whole town.
  A town of 30 NPCs re-resolving is 30 small array walks; spread over
  0.5 s it is noise. The expensive parts are paths and animation,
  handled in §8/§12.
- Transition behaviour: walk to the new POI (visible life), unless
  off-screen/streamed-out, in which case place directly. Never
  teleport in view except companion warp rules (§9.4) and stall
  recovery (§8.4). Departure jitter `[Proposal: 0–20 s per NPC]` so a
  phase change is a town stirring, not a synchronised march.

## 6. Wander and POI points

Wander is not "pick a random point on the navmesh". Random-point
wander reads as lost; POI wander reads as errands.

- **POI graph, authored per district** (`06` owns district layout;
  this file owns point semantics): each POI has capacity slots with
  individual offsets/facings (two people at a well stand *at* the
  well, not inside each other), activity id, and tags. Slot
  reservation via director prevents five villagers choosing the same
  stall front; full POI = pick next candidate, never queue in a lane.
- **T3 loop:** pick weighted POI in home district (nearby > far,
  activity variety > repeat), walk, dwell `[Proposal: 6–20 s]`
  doing the activity, repeat. Weight down POIs Elyra is standing in
  (no crowding the player) and POIs behind quest gates.
- **T1/T2:** POIs come from schedule entries; between entries they may
  do a short local loop around their post (keeper rearranges crates,
  warden patrols two points) instead of standing statue-still.
- **Paths between POIs are the town's circulation** (`06` loop plaza →
  shrine → orchard → ford). If a routine route crosses a combat arena,
  a dash lane, or a one-way drop, the route is wrong — reroute in
  data, do not add avoidance hacks. Audit routes on the navmesh debug
  view before art polish (same rule as `17` §6.2).
- **Facing matters at iso:** activity facing is authored per slot
  (face stall, face shrine, face each other for pairs). An NPC
  idling with back to their activity reads broken from above.
## 7. States: idle, work, bark, talk, react

One small FSM per NPC `[Proposal]`, explicit states with tick timers
per `40` §2.4. States: `at_post` (idle/work activity), `walking`,
`talking` (player dialogue, `42` owns entry/exit), `paired_chat`
(§7.3), `reacting` (startle/flee/shelter), `absent` (interior/night,
body hidden or streamed out), `held` (scene/quest freeze).

### 7.1 Idle and work

- Idle is an activity, not an absence: sweep, stir pot, mend net,
  pray, watch ford, shell peas. Activity = animation clip + optional
  prop + optional loop bark. §12 covers clip reuse; the rule here is
  **no visible NPC stands in bind-pose stillness for >5 s**
  `[Proposal]` — breathing/weight-shift idle is the floor.
- Activity interrupts cleanly: talk, alarm, phase change all cancel
  the activity loop; props parented to hand/world must not leak
  (prop returns to POI anchor or hides with the state).

### 7.2 Barks (ambient lines)

Copy and voice are `13` §3.4 (≥3 variants per trigger, priority +
cooldown, <8 words). This file owns *when the system may speak*:

- **One ambient line audible near Elyra at a time** `[Proposal]`,
  arbitrated by director: nearest speaker wins, quest-relevant bark
  outranks flavour, paired chat outranks solo bark.
- Global cooldown `[Proposal: 6–10 s]` between ambient lines near
  Elyra; per-NPC cooldown `[Proposal: 45–90 s]`; no bark while a
  dialogue/prompt is open (`42` one-target invariant), in combat
  (except alarm/flee lines), or during cutscene holds.
- Triggers: Elyra approaches (greeting, once per phase), phase
  change, weather/stimulus, quest-state change, Nia present (people
  react to the pair, not just Elyra — cheap relationship storytelling),
  corruption proximity at east edge (never plaza, `06` rule).
- Bark presentation: small bubble above head, readable at iso zoom on
  phone, auto-expires `[Proposal: 2.5–4 s]`, never blocks tap targets
  (`16`/`29` own layout). If it needs a tap to dismiss, it is dialogue,
  not a bark.

### 7.3 Paired vignette conversations

Two (max three) NPCs at paired POI slots exchange 2–4 short lines
(CrossCode pattern §2.4). Authored as data: participants (roles or
named), POI, phase/quest conditions, line sequence, cooldown, retire
flag. Player walking away pauses/ends it; player talking to a
participant ends it cleanly and the partner returns to routine.
Chime-in prompts only via `42` target system, never a second prompt.

### 7.4 React: alarm, flee, shelter

- Combat starting near townsfolk: T1/T2/T3 **leave the arena** to
  shelter POIs (doorways, hall, shrine steps), cower/cover activity,
  no cheering, no wandering through telegraphs. They are never
  combat targets in Chapter 1 `[Proposal]`; enemy perception ignores
  them (`17` owns enemy senses — confirm the ignore list there).
- Alarm is a town_state (§11), not per-NPC panic simulation: one
  broadcast, staggered departures, doors close. All-clear returns
  people via resolver, with "aftermath" bark variants.
## 8. Crowd density, logic LOD, movement without fighting the player

### 8.1 Density budgets `[Proposal — tune on device, §13]`

Iso camera shows a lot of town at once; density is read per screen,
not per town.

| Scope | Budget |
|---|---|
| Visible on screen, plaza peak (day/market) | 14–20 bodies incl. Elyra + Nia |
| Visible on screen, lanes/orchard/ford | 6–10 |
| Active (simulated) in loaded town | ≤32 T1–T3 + Nia |
| Walking simultaneously | ≤12 (rest at posts) |
| Avoidance-enabled simultaneously | ≤8 (§8.3) |
| Paired conversations near Elyra | 1 audible, ≤3 running town-wide |

If Briarford feels empty at these numbers, fix POI placement and
crossing routes first (`06`), not the cap. If it feels crowded,
cut T3 before touching named routines.

### 8.2 Logic LOD and staggering

Extend `17` §12 tick tiers to non-hostiles; director assigns tier by
distance-to-Elyra + visibility, with hysteresis, on a staggered
round-robin (a few NPCs re-tiered per frame, never all at once):

| Tier | Who | Brain/schedule | Movement | Animation |
|---|---|---|---|---|
| Near | On/near screen | Event-driven + bark checks staggered 0.25 s | Physics frame while walking | Full |
| Mid | In town, off screen | Resolver on events only | Simplified: move at reduced tick or lerp along path; no avoidance | Frozen/low-rate; resume on approach |
| Far/absent | Streamed out / interior / night | State only (package id + POI id in save delta) | None; placed on stream-in per resolver | None |

- Mid-tier NPCs arriving at a POI while off-screen just *are* there
  when Elyra arrives — that is the point. Never simulate what the
  camera cannot see beyond package/POI bookkeeping.
- Stagger phases, barks, repaths, re-tiers with per-NPC phase offsets
  (same anti-spike rule as `17` §12). Six NPCs pathing on one frame
  after a phase change is a self-inflicted hitch.
- `_process`/`_physics_process` off when idle-at-post or absent
  `[Sourced §19]`; timers via director tick, not per-NPC `Timer`
  nodes by default (`40` craft rules apply).

### 8.3 Navigation, steering, avoidance — and never blocking Elyra

Reuse `17` §6 contract (NavigationAgent3D never moves the body; our
code sets velocity; `get_next_path_position()` once per physics frame
while path-following; repath on change, not per frame; wait a physics
frame after spawn/stream-in before querying). Ambient-specific rules:

- **Avoidance is opt-in and scarce.** Godot RVO avoidance
  (`avoidance_enabled`, `velocity_computed` safe-velocity) has
  significant cost with many registered agents and should only be
  enabled on agents that currently need it `[Sourced §19]`. Enable
  it only for Near-tier NPCs actively walking in shared lanes;
  at-post and Mid/Far NPCs have it off. Tune `neighbor_distance`
  down and `max_neighbors` small `[Proposal: 4–6]`; avoidance radius
  is spacing preference, bake radius is legality (`17` §6.2).
- **Elyra is not an avoidance obstacle to fight.** Ambient NPCs yield:
  if Elyra's predicted path crosses theirs within `[Proposal: 1.2 m]`,
  NPC slows/stops/sidesteps to a lane edge; Elyra's movement is never
  slowed, pushed, or re-routed by a villager. Implementation options
  in order of preference: (1) no physical collision between Elyra and
  T2/T3 bodies at all (ghost pass-through with sidestep acting),
  (2) soft push-out resolving in Elyra's favour, (3) hard collision —
  rejected for ambient crowds. Named NPCs may have gentle collision
  only where talk staging needs it, and never in doorways.
  Open decision §18, but "villager as wall" is not an option.
- **Dash lanes and doorways are sacred:** POIs, dwell points, and
  paired-chat slots never placed in doorway thresholds, stair
  landings, sanctuary approach, or ford crossing (`43` transitions,
  `42` approach-space rule). NPCs crossing those lanes keep moving;
  no stopping to chat in a threshold.
- Speeds `[Proposal]`: stroll 1.2–1.6 m/s, purposeful 1.8–2.2 m/s,
  flee/shelter 2.6–3.2 m/s, all below Elyra's run/dash so the player
  always overtakes cleanly. Children/elders at low end. Speed changes
  ease, never snap (except startle).

### 8.4 Stuck recovery (ambient edition)

Same ladder as `17` §6.1, gentler: commanded speed > threshold but
displacement ~0 for `[Proposal: 0.8 s]` → repath once → sidestep to
nearest navmesh point → if off-screen, place at target POI → if
on-screen and still stuck, give up gracefully: stop, play idle
activity, retry next resolver event. A villager quietly sweeping
where they wedged is invisible; a villager vibrating against a crate
is a screenshot. Log every stall with NPC/POI id in debug builds.

## 9. Companion follower — Nia

### 9.1 Pillars (design law)

From §2.5 `[Sourced pattern]`, restated for Eclipsia: **support
Elyra, never hinder her, every action helpful, no babysitting.**
Nia's Chapter 1 job `[Proposal]`: narrative presence, town-life
reactor (people talk to the pair), gentle guidance (looks/points
toward points of interest), light combat support only if `07` asks.
She is not a second health bar, inventory, or puzzle key unless a
quest explicitly stages it — and then the quest, not the follower
system, owns the staging.

### 9.2 Follow geometry

Iso camera + touch movement: Nia must read as "with Elyra" without
covering her, her shards, or telegraphs.

| Parameter | Starting point `[Proposal]` |
|---|---|
| Comfort offset | 1.6–2.4 m behind-side of Elyra (trailing shoulder), never directly between camera and Elyra, never on the dash line |
| Follow trigger | Elyra >2.8 m away or moving sustained → Nia moves |
| Stop distance | ≤1.6 m → settle to idle activity (look around, adjust pack) |
| Speed match | Elyra speed ×1.10–1.15 cap when catching up; never visibly racing in town (walk in town, run in wilds — match Elyra's gait class) |
| Hard leash | 14–18 m or different district/stream cell → recovery (§9.4) |
| Facing | Travel direction while moving; Elyra or POI of interest while settled; speaker during dialogue |

- **Breadcrumb following beats pure steering in tight spaces:**
  record Elyra's recent path points `[Proposal: every 0.4 m, keep
  ~6 s]`; Nia follows the trail through doorways/alleys/stairs, then
  blends back to comfort offset in open space. This is what stops
  corner-cutting into walls and doorway standoffs. Trail is runtime
  only, never saved.
- Nia never triggers interactables, never stands on quest markers,
  never occludes the prompt target. If her slot would, she picks the
  other shoulder. Occlusion fade rules (`43`) apply to her like Elyra.

### 9.3 Never block: dash, doors, combat lanes

- No collision with Elyra, ever (ghost). If Elyra dashes through
  Nia's position, Nia sidesteps/flinches — acting sells what physics
  doesn't.
- Doorway protocol: Elyra enters first; Nia follows the breadcrumb
  trail through; if the interior is small or scene-held, Nia waits
  at an authored wait POI outside or takes a witness slot inside
  (`43` interior rules decide per space, data-flagged).
- Combat: Nia keeps out of the Elyra↔target line and out of
  telegraph shapes she can perceive; repositioning is quiet and
  early, not a last-frame scramble through the fight.

### 9.4 Catch-up and teleport (warp) rules

Warping is a feature `[Sourced §19]`; visible popping is the bug.

Warp when **any** holds `[Proposal]`:
- Distance > hard leash, or Nia in a streamed-out cell Elyra left.
- Stuck ladder exhausted (§8.4) while off-screen.
- Elyra fast-travels, dies → sanctuary `[Canon]`, phase/scene change,
  or a dialogue/scene needs Nia at a witness slot *now*.
- Elyra crosses a one-way drop/gate Nia cannot path (then Nia arrives
  by an authored route or warp — never left behind a gate with a
  quest expecting her).

Warp destination: navmesh-valid point at comfort offset, preferring
off-screen or behind-camera-side; if unavoidably on-screen (small
interior), mask with door entry, fade, or scene cut — never raw pop
in plaza daylight. After warp: 0.5 s settle, no bark about it, no
physics burst. Log warps in debug; frequent warps in normal play =
follow geometry bug, fix the geometry.

### 9.5 Combat presence/absence

Open decision with `07` (§18); default proposal until decided:

- Nia is **present but not a combatant** in Chapter 1 ambient play:
  enemies ignore her (`17` perception ignore list), she cannot be
  downed, she does not deal damage, she keeps §9.3 positioning and
  reacts (flinch, callout barks per `13` — warnings, not orders).
- Authored story fights may stage her actions via scene/quest
  overrides (package stack top), which is writing (`13`), not AI.
- If `07` later adopts active support: cap contribution, no kill
  rights on named enemies, utility on long cooldowns, still
  unkillable and un-babysittable (§2.5). Any version where the player
  must heal/protect/revive Nia in normal combat breaks the pillars
  and needs explicit studio sign-off.
- Absence is also authored: scenes where Nia waits at camp/shrine/
  lodging use `held`/`absent` states with a bark/line explaining it,
  and the resolver returns her afterward. Unexplained absence reads
  as a bug; explained absence reads as story. (Post-Chapter-3, the
  follower system must support permanent absence cleanly `[Canon:
  Nia dies end of Ch3]` — no dangling references, barks, or UI.)

### 9.6 Dialogue triggers (companion)

Copy in `13`; triggers owned here `[Proposal]`:

- **Arrival/POI:** first enter district/landmark → one line, retired
  after firing, never on every pass.
- **Quest beat:** stage change → reaction line or witness-slot scene.
- **Ambient pair:** Nia + villager/Maren/Alba paired chats (§7.3)
  when Elyra lingers — the town knows Nia, which makes her loss land.
- **Idle together:** sanctuary rest, well, market browse → small
  food/rest/shared-table beats (`[Canon]` theme; Second Bowl opens
  Chapter 1 per studio decision). Cooldowns long; silence is allowed.
- **Danger:** corruption near, alarm, boss door → short warning.
- All companion lines obey §7.2 arbitration (one line near Elyra),
  never interrupt player dialogue, never repeat within a phase.

## 10. Day/night behaviour

Whether Eclipsia has a free-running clock is an open decision (§18);
the behaviour design works for both phase-advance models (§5.1).

| Phase | Town reads as | Who is out | Notes |
|---|---|---|---|
| Dawn | Waking: shutters, well queue, shrine attendant, carter loading | T1/T2 to posts, few T3 | Sanctuary rest lands here |
| Day | Market peak, orchard work, ford traffic, children | Everyone; plaza at density cap | Main quest hours |
| Dusk | Stalls closing, lamps lit, people drifting home/social | T1/T2 social posts, T3 thinning | Best vignette light; paired chats |
| Night | Quiet lanes, warden patrol, shrine lamp, lodging windows | Warden, Maren (if called), few T3, cats | Quest NPCs absent with door lines, never vanished |

Rules:

- Transitions are walks, not despawns: people head home, stalls
  close (keeper activity), lamps light (`24` lighting owns look).
  Anyone still out at night has a reason the player can guess.
- Essential services degrade gracefully: healer/quest giver at night
  = findable door/lodging line or explicit "at dawn" refusal (`42`
  charter), never a missing person with a live quest marker on air.
- Elyra/Nia barks and villager lines keyed to phase (§7.2); sleeping
  NPCs are `absent` state + interior presence only if `43` scope
  includes that interior.

## 11. Quest-state reactivity

Town state is a small authored enum per settlement `[Proposal]`:
e.g. Briarford `normal / threatened / festival / aftermath /
corruption_pressed` (`06` §7.3 already requires festival/threatened/
after variants toggling without breaking nav/routines). Each state
swaps schedule variants, POI availability, bark sets, and paired
chats through the §5.2 resolver — no per-NPC quest scripting.

- **Before/during/after:** every main quest touching Briarford lists
  its town-life delta in the quest doc (`13` §4): who moves, who
  hides, which lines retire, which vignette unlocks. No delta listed
  = town ignores the quest = review flag.
- **Quest override entries** sit atop the stack with stage conditions;
  completing/failing/abandoning the stage removes them and routines
  resume. Overrides must specify: POI, activity, talk availability,
  and what happens if Elyra leaves/dies/fast-travels (feeds §14).
- **Reactivity is visible within one screen of the quest giver:**
  aftermath barks, changed stall stock props, shrine offerings,
  repaired fence. Big world change, small local proof.
- Flags commit at authored nodes (`42` §11); town state derives from
  committed flags on load/stream-in, never from runtime-only memory.

## 12. Animation reuse

Rig/animation craft is `05`/`25`; this section is the ambient budget
and reuse contract `[Proposal]`:

- **One shared humanoid clip set** for T1–T3 + Nia locomotion/idle:
  idle, walk, run, talk gesture, sit, pray/kneel, carry, sweep/work
  loop, flinch, cower, wave/greet, sleep. Character identity comes
  from model/texture/prop/posture offsets (`31`), not bespoke clips
  per villager. Named NPCs may get 1–2 signature activities max in
  Chapter 1 (Maren tending, keeper weighing goods).
- **Activity = clip + prop + POI anchor.** Author activities once,
  reuse across towns/chapters; a new activity needs a clip or a
  convincing recombination, reviewed against the set before adding.
- No foot-sliding: speed classes (§8.3) matched to clip stride,
  playback trimmed ±10% per NPC for variety without new clips.
- LOD: Mid tier freezes or steps animation at low rate; Far tier
  none (§8.2). Animation is usually the real per-NPC cost (`17`
  §12) — cut it before cutting logic. Skeleton/bone count and clip
  compression budgets live in `05`/`08`; ambient NPCs use the
  cheapest rig that still reads at iso zoom.
- Nia shares the set plus companion-only clips only where story needs
  them (point/look, witness idle, rest/eat beat). Her readability
  comes from positioning (§9.2), not animation excess.

## 13. Performance budgets `[Proposal — measure, then freeze]`

Renderer/device truth is `08`/`29`; AI-cost method mirrors `17` §12.
Ambient life must be provably cheap because it is always on in towns.

- **Frame slice:** ambient logic (resolver, barks, LOD, steering
  decisions) <0.5 ms/frame average, no ambient-caused frame >2×
  median, measured in Briarford plaza at density cap on the test
  phone in thermal soak — not editor FPS. Movement physics and
  animation reported separately so costs are attributable.
- §8.1 caps are hard; director refuses/queues spawns beyond cap, logs it.
- **Avoidance registrations** ≤8 (§8.3) `[Sourced cost warning
  §19]`; path requests staggered, repath on change only (`17`
  §6.1); no town-wide repath on phase change — departures jittered
  (§5.3) and Mid/Far NPCs placed, not pathed.
- **No allocations in per-frame ambient code** (`40` §7): reuse
  arrays, cache node refs, no string building except bark/label
  change, no group scans, no `get_overlapping_*()` polling (`42`
  §13 same rule).
- **Kill switch:** debug flag `ambient_density = 0` (named quest NPCs
  remain) for A/B perf and bug isolation. If a frame spike survives
  density 0, it was never ambient life.

## 14. Soft-lock rules (ambient + companion)

Extends `42` §11 matrix; every rule here is a test in §16.

| Disruption | Required behaviour |
|---|---|
| Quest NPC on routine far from quest POI | Override entry wins; if stage needs her *now*, she walks (visible) or is placed off-screen — marker/prompt never points at empty air |
| Elyra talks mid-walk / mid-paired-chat | NPC stops, faces Elyra, dialogue runs (`42`); partner/chat ends cleanly; routine resumes after |
| Elyra leaves / dies → sanctuary / fast-travels mid-routine or mid-escort | State re-derives from committed flags on arrival; escort NPC waits at authored hold POI or returns home per quest doc — never stranded mid-lane forever |
| Save/reload/app-kill at any phase | Phase + town state + package ids reload; NPCs placed per resolver; no duplicate/missing named NPCs; Nia at comfort offset |
| Phase changes during dialogue | Dialogue finishes on old lines; resolver applies after talk ends; nobody walks off mid-sentence |
| Alarm/combat during paired chat/vignette | Chat aborts, participants shelter (§7.4); vignette re-arms after all-clear if not retired |
| Nia blocked by door/gate/one-way drop | Breadcrumb trail → warp rules (§9.4); quest expecting Nia never waits on pathing |
| POI slot taken / POI inside closed interior | Next candidate POI or home post; validation flags authored conflicts in debug |
| NPC wedged on geometry | §8.4 ladder ends in idle-at-spot, never vibration, never blocking a lane |
| Companion absent by story (incl. post-Ch3 `[Canon]`) | Follower system fully off; no barks/UI/markers reference her; townsfolk line sets switch |
| Density cap hit during festival/quest crowd | T3 yields first; named/quest NPCs always spawn; cap breach logged, not silently exceeded |

Design rules: guards written with recoveries (`42` §11); essential
NPCs unkillable and absent-proof; **no main-quest progress may depend
on ambient simulation succeeding** — if every T3 vanished, Chapter 1
must still complete. Ambient life is garnish that must never become
a gate.

## 15. Step-by-step workflow

1. Brief town with `06` (districts, POIs, caps, phases, states, cast).
2. Cast tiers (§3); writers (`13`) confirm line budgets per tier.
3. Author POIs: slots/facings/tags/capacities; lane audit; navmesh check.
4. Author schedules (§5): phase entries + default, then variants.
   Validate: default exists, POI ids exist, overrides have exits.
5. Map activities/animation (§12), reuse first. Barks/chats (§7).
6. Companion pass (§9) in tightest lane/door/stair first, then plaza.
7. Quest reactivity (§11) before/during/after. Perf (§13) on device.
8. Independent QC (§16) — maker never self-QCs substantial work.

## 16. QC gates — PASS / FAIL / NOT RUN / BLOCKED

Report each gate with exactly one verdict; NOT RUN is honest, never
implied PASS. Independent reviewer, not the maker.

| # | Gate | PASS evidence |
|---|---|---|
| G1 | Plaza legibility (§1.1) | Fresh-observer test or recorded capture: 3 activities named correctly |
| G2 | Phase change | Dawn→day→dusk→night walkthrough capture; no in-view despawn/pop; night posts manned |
| G3 | Never-block | Dash/door/stair/sanctuary/ford routes at density cap: Elyra never slowed/stopped by a body |
| G4 | Bark arbitration | 5 min plaza linger: no overlapping lines, no repeats inside cooldown, none over dialogue/combat |
| G5 | Paired vignettes | Market/well/shrine chats fire, end cleanly on talk-away/alarm, retire after quest beat |
| G6 | Alarm/shelter | Combat near plaza: townsfolk clear arena, return after; no NPC in telegraphs |
| G7 | Nia follow | Tight-lane/door/stair/ford loop: no doorway standoff, no dash block, warps only off-screen/masked (log attached) |
| G8 | Nia absence | Story-absent + post-Ch3 configuration: no dangling barks/UI/markers |
| G9 | Quest reactivity | Before/during/after per main quest: overrides enter/exit, lines retire, town state correct after reload |
| G10 | Soft-lock matrix | §14 rows exercised in harness/manual script, incl. death/fast-travel/app-kill |
| G11 | Perf | Device capture plaza-peak: §13 slice met, p95/worst frame reported, density-0 A/B delta |
| G12 | Stuck/stall audit | Soak run (≥10 min town idle + phase cycles): zero on-screen wedged/vibrating NPCs; stall log reviewed |

BLOCKED = named dependency missing (e.g. navmesh, interior scope,
clock decision); state the blocker and owner. FAIL = evidence shows
the rule broken; fix and re-run, do not relabel.

## 17. Anti-patterns (instant review flags)

- Random-point wander with no POI/activity ("lost villager syndrome").
- Synchronised phase march, synchronised idle loops, identical bark
  timing — chorus-line town.
- Villager as wall: hard collision in lanes/doors, crowd shoving
  Elyra, NPC stopping to chat in a threshold.
- Avoidance enabled on everyone all the time `[Sourced cost §19]`;
  per-frame repaths; per-NPC timers polling the town.
- Schedule so deep the quest giver needs a wiki; hour-gated meetings
  with no signpost; essential NPC absent with live marker.
- Bark spam: overlapping bubbles, lines over dialogue, same line
  every pass, flavour barks during crisis/alarm.
- Companion babysitting: escort fail states, revive chores, Nia
  stealing kills or standing in telegraphs, visible pop-in warps,
  waiting at doors for her to path.
- Simulation creep: needs/moods/economy/crime systems with no story
  payoff and a permanent perf/QA bill.
- Ambient gating progress: quest depends on T3 behaviour, vignette
  completion, or crowd simulation succeeding (§14).
- Copying enemy AI (`17`) for townsfolk: perception cones, tokens,
  and aggression states on a market keeper. Non-hostile life is
  schedules + POIs + arbitration, not a brain.

## 18. Open decisions (studio/Neonyne — not assumed)

1. **Clock model:** free-running day/night timer vs story/sanctuary
   phase advance only (§5.1/§10). Affects quest timing, lighting
   (`24`), save format (`20`). Proposal: phase advance first, timer
   only if playtests want it.
2. **Nia combat role:** present-noncombatant (proposal §9.5) vs
   light active support vs directed ability. Owner: combat (`07`)
   + Neonyne identity gate if it changes who Nia is.
3. **Elyra↔villager collision:** ghost + sidestep acting (proposal
   §8.3) vs soft push-out. Needs a feel test in plaza crowd.
4. **Weather scope:** rain stimulus (BotW pattern) in Chapter 1 or
   deferred? Needs weather system existence first.
5. **Interiors:** which homes/lodging are enterable (`43`) decides
   night/absent presentation and door-line count.
6. **Density caps** (§8.1) and perf slice (§13): freeze only after
   device measurement in Briarford plaza at cap.
7. **Alba's town function/routine** and Maren's exact phase beats:
   writers (`13`) to lock; mechanism here is ready for either.
8. **Festival state** in Chapter 1 or later chapter (`06` variant
   hook): authoring cost is vignettes + schedule variants, decide
   with roadmap (`10`).

## 19. Sources (accessed 2026-12-27, own-wording synthesis)

### 19.1 Godot official documentation

- Using NavigationAgents (stable) — agent never moves parent,
  avoidance opt-in, `velocity_computed` safe velocity, avoidance
  does not affect pathfinding:
  https://docs.godotengine.org/en/stable/tutorials/navigation/navigation_using_navigationagents.html
- NavigationAgent3D class (4.2) — `avoidance_enabled` cost warning
  (only enable on agents that currently require it), avoidance
  layers/mask/priority, `get_next_path_position()` every physics
  frame: https://docs.godotengine.org/en/4.2/classes/class_navigationagent3d.html
- Idle and Physics Processing (4.0) — `_process` vs
  `_physics_process` (60 Hz default), turning processing off:
  https://docs.godotengine.org/en/4.0/tutorials/scripting/idle_and_physics_processing.html

### 19.2 Reference games and companion design

- Stardew Valley villager schedules — priority-resolved daily routes,
  weather/festival/relationship variants, path-at-listed-time:
  https://teemo.dev/game-design/stardew-valley/systems/villager-schedules-and-shop-hours/
- Creation Kit, Package Stack — ordered behaviour packages,
  topmost-passing wins, quest-alias layers, unconditional default:
  https://starfield.creationkit.bethesda.net/Package_Stack
- Breath of the Wild NPC behaviour — daily routines, rain shelter,
  night shifts (secondary reporting):
  https://screenrant.com/zelda-botw-weather-mechanics-difficulty-op-ed/
  and https://fictionhorizon.com/games-with-npc-schedules-youll-actually-notice/
- CrossCode Xeno Dialogues (Radical Fish) — NPC-to-NPC overheard
  conversations, player chime-in:
  https://www.radicalfishgames.com/?p=3378
- God of War companion pillars + warping (GDC talk reporting and
  design synthesis):
  https://gamedesignerx.com/blog/companions-that-help-designing-an-ai-ally-players-don-t-resent
  and https://damienbelgames.com/an-analysis-of-connection-studying-god-of-war-2018

### 19.3 Internal cross-references

`06` level/town (districts, Briarford nodes, variants) · `13` writing
(voice, barks §3.4, quest anatomy) · `17` enemy AI (nav contract §6,
tick tiers/perf §12 — enemy-focused, not duplicated here) · `42`
interaction (one-target invariant, talk contract, soft-lock matrix
§11) · `40` coding (architecture, Resources, testing) · `08`/`29`
mobile perf/touch · `20` save/streaming · `43` interiors/occlusion ·
`05`/`25` rig/animation · `24` lighting/day-night look.
