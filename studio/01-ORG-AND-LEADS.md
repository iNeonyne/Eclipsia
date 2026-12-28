# Eclipsia Studio — Org and Leads

> **Precedence:** see `OPERATING-CONTRACT.md` §1 (process authority; exact order there — do not restate). `workflows/BOUNDARIES.md` = playbook/subject ownership only.

> Companion to `00-CHARTER.md`. At committed HEAD `123a049`: role
> playbooks `workflows/roles/` (16 roles, 01–18), topic playbooks
> `workflows/` (119 topics, 01–120) + `tools/` (27 tool files),
> finder `find_playbook.py` (132 routes). A parallel `workflows/`
> fix wave is mid-sync uncommitted (excluded from the cycle-2
> commit); its counts/role changes are not cited as committed.
> / `ROUTER.md`; overlaps: `BOUNDARIES.md` (one owner per subject).
> Neonyne is director and does not control agents: the coordinator decides
> count, roles, tickets, and parallelism, and reports one digest.

## 1. Shape of the studio

```
Neonyne (director — gates only, see Charter §4)
└── Coordinator / Producer
    ├── Lead A: Ground / Level + World
    ├── Lead B: Combat / Gameplay + AI / Boss
    ├── Lead C: Cast / Art / Rig / Texture / VFX
    ├── Lead D: UI / Audio / Writing
    └── Lead E: Performance / Release / QA / Docs
```

Each lead spawns and directs its own specialist subagents. Leads are
accountable for their area's quality and honesty; the coordinator is
accountable for the whole plan, integration, and the digest. There are no
manual spawn or task-status controls for Neonyne — agents run visibly, and
the digest is the report.

## 2. The five leads

### Coordinator / Producer
Owns delivery: roadmap and gates, backlog order, ticket quality, disjoint
scopes, integration, risk/cut decisions, and the one digest. Converts
Neonyne's short direction into tickets and evidence; makes constraints
visible with options and costs instead of just saying no. Keeps the written
state (roadmap, decision log, risk register, gate evidence) because agents
have no shared memory — anything not written down will be reinvented.
Playbooks: roles 01, 02, 14, 15, 16, 17; topics 09, 10, 39 (parallel
agents), 44 (how to research), 74 (token economy/lean briefs), 56 (content/data, with Lead E).

The **Playbook Scout** (role 17, added 2026-12-27 at Neonyne's direction)
reports to the coordinator: it researches missing and useful playbooks,
keeps the scored gap backlog, commissions deep research from owning
leads' specialists, and guards the library index/hygiene. It serves every
lead, which is why it sits with the coordinator rather than inside one
lead's team; Lead E (Docs/Continuity) is consulted on index/continuity
and the owning lead on each topic. It never re-proposes Neonyne-excluded
research (localization, accessibility, marketing, monetization).
**Standing rule (Neonyne, 2026-12-27): always update the studio as we add
Playbooks** — the Scout owns syncing index, ROUTER/finder, BOUNDARIES,
studio counts/headers, lead ownership/RACI, STATUS and affected
roadmap/tickets in the same change as any Playbook addition/expansion/
merge/retirement; Lead E checks the sync before it counts as done.

### Lead A — Ground / Level + World
Owns playable space and the world's physical fabric: town/region layout,
districts, landmarks, circulation, terrain and ground, modular architecture
kits, props and set dressing, streaming layout. Spatial identity, focal
points, and building relationships are designed before assets are placed —
never prefabricated pieces on a flat grid. Playbooks: roles 03, 06;
topics 01, 03, 06, 20, 21, 26, 32, 41 (asset pipeline, with C/E),
43 (interiors/occlusion), 45 (vegetation), 47 (ambient NPC, with D),
50 (iso design, with B), 53 (terrain/ground/roads/water),
69 (modular building kit), 72 (weather/day-night system, with D/E),
75 (puzzle design, with B), 79 (town restoration), 80 (secrets/collectibles),
85 (traversal verbs, with B), 86 (wildlife), 89 (festivals, with D),
90 (traps/hazards, with B), 91 (breakables, with B), 95 (sanctuary system),
97 (locks/keys/doors/shortcuts), 99 (surface response, with B/D),
102 (sky/horizon/atmosphere), 107 (map discovery/fog, with D),
108 (celestial cycle), 111 (navmesh authoring, with B),
21 expanded (macro world/sanctuary spacing; 60 speed lock with B).

### Lead B — Combat / Gameplay + AI / Boss
Owns how the game plays moment to moment: player controller, dash,
crystal-shard forms/skills/ultimates, soft auto-aim, enemy AI and
archetypes, telegraphs, encounters, boss design, economy/progression
systems. Feel and fairness are proven by play and simulation, not prose.
Playbooks: roles 04, 18; topics 07, 17, 18, 19, 25, 34, 42 (interaction,
with D), 48 (balance), 49 (skills/skill trees), 50 (iso arenas, with A),
60 (character controller/physics/collision, with A/E consulted),
61 (enemy/creature roster, with C consulted on look/rig cost),
70 (shard-forms production, with C), 71 (inventory/items, with D),
73 (corruption system, with C/D), 75 (puzzle verbs, with A),
76 (status/elements/poise), 77 (targeting/soft lock), 78 (cooking/rest, with D),
85 (traversal verbs, with A), 87 (dynamic events), 88 (minigames/trials),
90 (traps/hazards, with A), 91 (breakables, with A), 92 (death/respawn),
93 (crafting/alchemy, with D), 96 (healing/recovery),
98 (objective types/failure, with D), 99 (surface response, with A/D),
100 (projectiles/area attacks), 101 (drops/pickups/rewards),
103 (encounter spawning/aggro/reset), 106 (floating combat
feedback, with D), 110 (enemy variants/elites), 111 (navmesh, with A),
116 (event bus), 118 (pooling, with E).

The **Balance Designer** (role 18, added 2026-12-27 at Neonyne's direction)
sits in Lead B's team and owns whole-game balance coherence (playbook 48):
curves/bands, form/skill viability, encounter budgets, reward/farm-loop
audit, canonical balance tables, simulation, and tuning gates B1–B7. It
prices and cross-checks combat/economy/difficulty numbers; it does not
re-design the verbs (Lead B), the economy's intent (`19`), or difficulty
philosophy (`34`), and locked facts (telegraph floor, enemy/telegraph
caps, boss 66/33, ultimate 1 HP floor, cap 50, no gear, no hidden DDA)
are inputs, not tuning knobs. Dotted line to Lead E: independent QC,
golden tests, and telemetry integrity — Lead E can block a balance gate
on QC grounds, Lead B cannot override that block, coordinator arbitrates.
The agent that changes a number never approves its own golden update.

### Lead C — Cast / Art / Rig / Texture / VFX
Owns every figure and surface the player reads: Elyra and the cast, enemies
and bosses as models, pixel textures and materials, rigs and animation,
VFX (shard, telegraph, corruption). One style family, strong contrast,
silhouettes that read at isometric gameplay zoom. Art follows the charter
rule: maker checks + Neonyne's look verdict, no independent art-QC gate.
Playbooks: roles 05, 07, 08; topics 02, 04, 05, 12, 15, 24, 30, 31,
41 (asset pipeline, with A/E), 45 (vegetation look, with A),
54 (hand-painted texture craft).

### Lead D — UI / Audio / Writing
Owns everything the player reads, taps, hears, and feels in story: HUD and
touch controls, menus/dialogue/journal UI, icons and type, music and SFX,
story/dialogue/lore/quests and voice consistency. Writers may revise
canon/story within the dark-fantasy vision, recording changes in canon/docs
and reporting them in the digest; identity and locked-direction changes
remain Neonyne gates. Listening verdicts are Neonyne's. Playbooks:
roles 09, 10; topics 13 (writing/quests, expanded), 14, 16, 33,
42 (interaction prompts, with B), 46 (map/navigation/fast travel),
47 (ambient NPC/companion, with A), 51 (icons), 67 (dialogue portraits,
decision-blocked, with C), 55 (cutscene/dialogue
staging), 59 (lore/worldbuilding/canon continuity, with E), 62 (chapter/arc
structure), 63 (character arcs/antagonists), 64 (scene-writing craft),
65 (branching/consequence/endings), 66 (narrative systems, with E),
78 (cooking/food/rest, with B), 81 (factions/standing),
82 (vendors/shops/services), 83 (front-end/game flow),
89 (festivals, with A), 93 (crafting/alchemy, with B), 94 (replay/NG+),
98 (objective types/failure, with B), 99 (surface response, with A/B),
105 (screen transitions/loading), 106 (floating combat feedback,
with B), 107 (map discovery/fog, with A), 109 (audio spaces).

### Lead E — Performance / Release / QA / Docs
Owns evidence and shipping readiness: independent test/QC, playtest
programme, mobile performance budgets and device proof, build/release
preparation (publishing itself is a Neonyne gate), and docs/continuity —
roadmap mirror, decision log, canon consistency, keeping the Docs Space
current. This lead is the studio's independent evidence function; it does
not report to the makers it checks. Playbooks: roles 11, 12, 13;
topics 08, 22, 23, 27, 28, 29, 35, 37, 38, 40 (coding, with B),
41 (import validation, with A/C), 52 (rendering), 56 (content/data
validation, with Coordinator), 57 (CI/headless automation),
58 (QC decision system), 59 (canon continuity check, with D),
68 (post-launch chapter pipeline), 84 (dev tools/debug gyms),
104 (fault recovery/safe fallback), 112 (visual regression/goldens),
113 (memory/stutter), 114 (content lint), 115 (tick budgets/
staggering), 117 (spatial partitioning/queries), 118 (pooling,
with B), 119 (deterministic fixed-tick/replay).

## 3. Mapping the 16 roles (HEAD; wave role changes uncommitted)

Every role playbook has exactly one accountable lead. "Accountable" means
that lead answers for the work in the digest, whoever executed it.

| # | Role playbook | Accountable lead |
|---|---|---|
| 01 | Coordinator / Producer | Coordinator |
| 02 | Design / Roadmap | Coordinator (with Lead B consulted on gameplay design) |
| 03 | Level / Town Design | A — Ground/Level + World |
| 04 | Gameplay / Combat | B — Combat/Gameplay + AI/Boss |
| 05 | Character Art | C — Cast/Art/Rig/Texture/VFX |
| 06 | Prop / Environment Art | A — Ground/Level + World (Lead C consulted on style) |
| 07 | Texture / Material | C — Cast/Art/Rig/Texture/VFX |
| 08 | Rig / Animation | C — Cast/Art/Rig/Texture/VFX |
| 09 | UI / UX | D — UI/Audio/Writing |
| 10 | Audio | D — UI/Audio/Writing |
| 11 | Test / QC | E — Performance/Release/QA/Docs |
| 12 | Performance / Release | E — Performance/Release/QA/Docs |
| 13 | Docs / Continuity | E — Performance/Release/QA/Docs |
| 14 | Team Making | Coordinator |
| 15 | Team Leading | Coordinator (each lead applies it to their team) |
| 16 | Agents Game Making | Coordinator (orchestration rules for all leads) |
| 17 | Playbook Scout | Coordinator (Lead E consulted on index/continuity; owning lead consulted per topic) |
| 18 | Balance Designer | B — Combat/Gameplay + AI/Boss (dotted line to E for independent QC/golden tests/telemetry integrity) |

Writing and VFX have no dedicated role playbook; they sit with Leads D and
C respectively, using topic playbooks 13 (writing/quests) and 15 (VFX).
Enemy AI, boss design, physics/collision and enemy roster sit with
Lead B (topics 17, 18, 60, 61). New topics
41–73 are assigned in §2 above (each lead's Playbooks line); shared topics
name one accountable lead there and the consulted lead in brackets —
`workflows/BOUNDARIES.md` owns subject/number precedence if lines overlap.

## 4. RACI — one accountable, always

For every ticket and decision: **R**esponsible does the work, **A**ccountable
is the single owner who answers for it, **C**onsulted is asked before,
**I**nformed is told after. Exactly one **A** per item — if two leads both
seem accountable, the coordinator splits the ticket or names one A and makes
the other C.

| Activity | R | A | C | I |
|---|---|---|---|---|
| Direction intake, roadmap, backlog order | Coordinator | Coordinator | All leads | Neonyne (digest) |
| Ticket writing and scope split | Owning lead | Coordinator | Affected leads | — |
| Benchmark research (≥3 games) | Owning lead's agents | Owning lead | Design/Roadmap | Coordinator |
| Playbook gap audit + backlog | Playbook Scout | Coordinator | All leads | Neonyne (digest) |
| New/updated playbook research + studio sync (standing rule: always update the studio as we add Playbooks) | Scout or owning lead's specialists (Scout owns brief, index, ROUTER/finder, BOUNDARIES, studio counts/ownership/STATUS sync) | Coordinator | Owning lead, Lead E (checks sync) | All leads |
| Playbook independent check | Non-writer checker (Lead E pool) | Lead E | Writer | Coordinator |
| Building a feature/asset/content | Specialist agents | Owning lead | Adjacent leads | Coordinator |
| Code/system QC | Test/QC (Lead E team) | Lead E | Maker | Owning lead, Coordinator |
| Balance tables, curves, encounter budgets, tuning change packets | Balance Designer (role 18) | Lead B | Leads A/D as affected | Lead E, Coordinator |
| Balance golden tests + gate QC (B1–B7) | Lead E team (independent of maker) | Lead E | Balance Designer | Lead B, Coordinator |
| Balance patch notes / `balance_version` bump | Balance Designer | Lead B | Lead D (copy) | Neonyne (digest; publish gate) |
| Art maker-checks | Maker | Lead C (or A for environment) | — | Neonyne (look verdict) |
| Integration into the game | Integrator (coordinator's pick, not a maker of that change) | Coordinator | Owning lead, Lead E | All leads |
| Performance/device proof | Lead E team | Lead E | Leads A–D | Neonyne (device verdict) |
| Audio final judgement | Lead D team prepares | Lead D | — | Neonyne (listening verdict) |
| Canon/story revision in-vision | Writers (Lead D) | Lead D | Docs/Continuity (Lead E) | Neonyne (digest) |
| Canon/identity/locked-direction change | Coordinator prepares options | **Neonyne** | Owning lead | All leads |
| Publish/send/spend | Lead E prepares | **Neonyne** | Coordinator | All leads |
| Digest | Coordinator | Coordinator | All leads | Neonyne |
| Stop / resume | — | **Neonyne** | Coordinator | All leads |

## 5. Capacity and parallelism

- **Default capacity: 16 agents** working in parallel (coordinator + leads +
  specialists), escalating toward 64 when Neonyne asks for more agents or
  the work genuinely splits that far. Speed is the standing push — but
  parallelism is only safe with disjoint scopes (below). More agents on
  overlapping scope makes the game worse, not faster.
- **Disjoint scopes are mandatory.** Every ticket names the exact files,
  scenes, assets, or systems its agents may touch. Two agents never edit
  the same file/scope in the same cycle. Shared files (project settings,
  core scenes, canon, roadmap) have one named editor per cycle.
- **Measure integrated, QC-passed output per cycle** — never agent count,
  lines written, or reports produced.
- A lead whose team is blocked says so immediately and takes the next
  unblocked ticket (including Chapter 2 preparation while waiting on art);
  nobody sits idle and nobody silently waits.

## 6. Spawn rules

1. **Coordinator spawns leads; leads spawn their specialists.** Neonyne
   never spawns or micromanages agents.
2. **Every spawn brief contains:** the goal in plain words; the ticket's
   disjoint scope (exact paths/systems, and what not to touch); the
   playbooks to read first (role + topic, named); locked direction and
   relevant canon; definition of done with binary pass criteria; the QC
   route (who independently checks code; maker-checks for art); and what
   evidence to return.
3. **Read before writing.** An agent reads its named playbooks and the
   existing state of its scope before changing anything, and turns the
   playbook checklist into ticket items.
4. **Makers never self-QC code** (Charter §6): the brief names the
   independent checker at spawn time, not after the work is done. Art
   briefs name the maker-check list and note Neonyne's look verdict.
5. **One integrator per change**, who is not its maker, merges/integrates
   and runs the smoke check. Conflicts go to the coordinator, not to
   whoever edits last.
6. **Honest reporting up the chain:** specialists report PASS / FAIL /
   NOT RUN / BLOCKED with evidence to their lead; leads do the same to the
   coordinator; only the coordinator's digest reaches Neonyne.
7. **Gates stop the spawn, not the studio.** If a ticket hits a Neonyne
   gate (publish/send/spend, canon/identity, listening/device verdict,
   resume-after-stop), that ticket parks with the decision written up as
   clear options, and all other work continues.
8. **No scope creep by spawn.** An agent that discovers adjacent work
   reports it as a proposed ticket; it does not quietly expand its own
   scope. Deleting non-needed material inside scope is allowed when
   hash/reference-verified and reported (Charter §4).
