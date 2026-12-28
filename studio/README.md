# Eclipsia Studio — Autonomous Studio

> **Precedence:** see `OPERATING-CONTRACT.md` §1 (process authority; exact order there — do not restate). `workflows/BOUNDARIES.md` = playbook/subject ownership only.

Built 2026-12-27 at Neonyne's direction: *"use what you learn to make a full
game studio that doesn't need me"* / *"Build the studio"*.

**Game:** Eclipsia — story-driven dark-fantasy action RPG with an approved
**HD-2D** target: isometric 3D environments with rich pixel-art presentation
and traditional detailed 2D pixel-art characters. **Mobile-only Android**,
Blazium/GDScript + Blender. Elyra's crystal shards assemble into Dual Blades /
Sword / Scythe. Chapter 1: Briarford.

**Knowledge base:** Eclipsia Studio Playbooks — at HEAD `6dff073`+: `workflows/` (119 topic playbooks, 01–121 excl. 11/36) +
`workflows/roles/` (16 role playbooks) + `workflows/tools/`
(27 tool files), 132 finder routes. Playbook improvement loops continue per cycle;
its counts/changes are not cited as committed — re-sync this README
when it lands,
including the Playbook Scout, role 17, who researches missing/useful
playbooks and guards the library).
Every ticket brief names its playbook + role; checklists become ticket items.
**Find the right playbook before a task:** `workflows/ROUTER.md`
(task → read-first/also/role) or
`python3 workflows/find_playbook.py "<task>"` (120 task routes;
`--list` shows all, `--grep "<term>"` searches inside). Conflict or overlap?
Read `workflows/BOUNDARIES.md` first — one owner per subject,
no duplicate numbers. Newest additions: 41 asset pipeline, 42 interaction,
43 interiors/occlusion, 44 how-to-research, 45 vegetation, 46 map/navigation,
47 ambient NPC, 48 balance, 49 skills/skill trees, 50 isometric design,
51 icons, 52 rendering, 53 terrain/ground/roads/water, 54 hand-painted
texture craft, 55 cutscene/dialogue staging, 56 content authoring/data,
57 CI/headless automation, 58 QC, 59 lore/worldbuilding,
60 character controller/physics/collision, 61 enemy/creature roster; newest expansion: 04 environment-fit detailed 2D cast (EF1–EF9 NOT RUN; dedicated finder route + consumer pointers synced 2026-12-28, 132 routes),
62 chapter/arc structure, 63 character arcs/antagonists, 64 scene-writing
craft, 65 branching/consequence/endings, 66 narrative systems integration,
67 dialogue portraits (decision-blocked), 68 post-launch chapter pipeline,
69 modular building kit, 70 Elyra shard-forms production, 71 inventory/items,
72 weather/day-night system, 73 corruption system,
74 token economy/lean briefs, 75 puzzle design, 76 status/elements/poise,
77 targeting/soft lock, 78 cooking/food/rest, 79 town restoration,
80 secrets/collectibles, 81 factions/standing, 82 vendors/shops/services,
83 front-end/game flow, 84 dev tools/debug gyms, 85 traversal,
86 wildlife, 87 dynamic events, 88 minigames/trials, 89 festivals,
90 traps/hazards, 91 breakables/destruction, 92 death/respawn,
93 crafting/alchemy/repair, 94 replay/NG+/chapter select, 95 sanctuary system/services, 96 healing/recovery loop, 97 locks/keys/doors/shortcuts, 98 objective types/failure, 99 surface/material response,
100 projectiles/area attacks, 101 drops/pickups/reward delivery,
102 sky/horizon/atmosphere, 103 encounter spawning/aggro/reset,
104 fault recovery/safe fallback, 105 screen transitions/loading,
106 floating combat feedback, 107 map discovery/fog, 108 celestial
cycle, 109 audio spaces, 110 enemy variants/elites, 111 navmesh
authoring, 112 visual regression/goldens, 113 memory/stutter,
114 content lint, 115 tick budgets/staggering,
116 event bus, 117 spatial partitioning/queries, 118 pooling/
allocation, 119 deterministic fixed-tick/replay, 120 AI 2D sprite cleanup/consistency; Scout5 expansions 2026-12-28: 01 §12 HD-2D sorting/occlusion, 04 sprite lighting maps, 41 §17 256×384 atlas/memory, 31 §6A Elyra damage-state (all gates NOT RUN);
03 props/reuse, 05 rig/animation, 06 game maps/map-making, 13 writing/quests,
20 save/streaming and 21 world design expanded; 02 human-model deep dive
(image-to-3D/prompt/Blender) and 39 §18 autonomous workflow + 09 §13B
added 2026-12-28 (wave additions above are uncommitted until the fix wave lands). Counts cited: committed HEAD 119 topics / 16 roles / 27 tool files / 132 finder routes; wave counts not cited as committed. Tool status: LEDGER D11 (Blazium, Blender, Git LFS, JDK/Android — build-tools 36.1.0 + licences missing, APK FAIL config — ImageMagick, gitleaks, Unfaker, Tiled, tools/bin set installed); Pixel Snapper banned, Unfaker allowed.

> **Standing rule (Neonyne, 2026-12-27): always update the studio as we
> add Playbooks.** A new, expanded, merged or retired Playbook (topic, role
> or tool file) is **not done** until the same change also updates: the
> Playbooks index (`workflows/README.md` / `roles/README.md` /
> `tools/README.md`), `ROUTER.md` + `find_playbook.py` routes,
> `BOUNDARIES.md` ownership, this README's counts/newest-additions line,
> studio headers/counts (`00`/`01`/`02`), lead ownership/RACI in
> `01-ORG-AND-LEADS.md` when ownership changes, `STATUS.md`, and any
> roadmap/tickets the Playbook changes. The Scout owns the sync; Lead E
> checks it. No Playbook lands as an orphan the studio doesn't know about.

## Studio files

| File | What |
|---|---|
| [00-CHARTER.md](00-CHARTER.md) | Mission, locked direction, pillars, autonomy + Neonyne gates |
| [01-ORG-AND-LEADS.md](01-ORG-AND-LEADS.md) | Coordinator, 5 leads, 16 roles (HEAD), RACI, spawn rules |
| [02-OPERATING-LOOP.md](02-OPERATING-LOOP.md) | Cycle: tickets → benchmark → build → QC → integrate → digest → loop |
| [03-ROADMAP-P0-P1.md](03-ROADMAP-P0-P1.md) | Whole-game roadmap: honest baseline, phases A–G, lane map, decisions, risks (filename kept for links) |
| [04-GATES-AND-QC.md](04-GATES-AND-QC.md) | Neonyne gates, internal gates, proof ladder PASS/FAIL/NOT RUN/BLOCKED |
| [05-TICKET-SYSTEM.md](05-TICKET-SYSTEM.md) | Ticket template/states/priority, definition of done, digest format |
| [06-VERTICAL-SLICE-PREP.md](06-VERTICAL-SLICE-PREP.md) | Briarford street slice prep: bounds, Elyra, enemy, camera, assets |
| [tickets/P0-P1-TICKETS.md](tickets/P0-P1-TICKETS.md) | Legacy P0/P1 tickets + §Cycle 2 tickets C2-* (statuses current: C2-AUDIO/UI/QUEST done headless) |
| [07-BEHAVIOUR-TOUCH-MAP.md](07-BEHAVIOUR-TOUCH-MAP.md) | GiantWaffle discipline: design-doc pointer, CHANGELOG, touch/don't-touch map, playable turnaround |
| [CREATIVE-DIRECTION-VISUAL-AUDIO-NARRATIVE.md](CREATIVE-DIRECTION-VISUAL-AUDIO-NARRATIVE.md) | Approved HD-2D visual target, audio/music direction, text-only dialogue policy, narrative research mandate and canon safeguards |
| [CURRENT.md](CURRENT.md) | **Current state (1 page, overwritten each cycle) — read this first** |
| [CHANGELOG.md](CHANGELOG.md) | Append-only history (newest on top; never current truth) |
| [GATE-MAP.md](GATE-MAP.md) | Gate 1A ↔ roadmap phases A–G mapping (old P0–P6 traceability) |
| [LEDGER.md](LEDGER.md) | Metrics per cycle + decision queue + machinery honesty |
| [STATUS.md](STATUS.md) | Pointer to CURRENT.md (kept so existing links do not break) |

## Autonomy rule

The studio runs itself: coordinator decides agents/roles/tickets/parallelism,
leads spawn subagents on disjoint scopes, makers never self-QC code, one
digest per cycle, loop until the chapter is truly ready, a genuine blocker
needs Neonyne, or Neonyne says Stop.

**Neonyne is needed only for gates:** publish/send/spend · canon/identity
look verdicts · listening/device verdicts · resume-after-stop.
Everything else the studio decides and records — **studio handles
everything, gates only** (Neonyne, 2026-12-28): agents, tickets,
parallelism, research, code, models, QC and digests never wait on
Neonyne; only the gates above pause work, and only that step.

**Autonomous loop (Playbook 39 §18, 2026-12-28):** automate production +
verification, never direction/taste. Ticket contract first (scope in/out,
evidence, budget, exit, rollback; missing canon/spec = clarification gate,
never invent) → planner → executor → independent verifier → executable/
golden regression gates → checkpoint/resume from durable state → hard
budgets incl. Neonyne's token-reserve gate (no new ticket unless reserve
covers build + QC + digest) → risk-tier human-in-loop → one digest.
Reject: autonomous creative director, taste swarms, LLM judges declaring
art/story/feel/fun final, self-play balancing, unbounded loops.
Gates AU1–AU5 NOT RUN.

**Vibe-coding B pilot (Playbook 39 §19 + 09 §13C + 74 §10.1, Neonyne
approved 2026-12-28):** one-cycle pilot — Vibe Spike vs Studio
Production lanes + promotion gate, Briarford slice focus (offsetting
cut for new scope, Neonyne override), agent senses packet, tiered
traceability, WIP caps by review capacity, frozen-tree proof, isolation
pilot, fresh-context executors, reuse/hardening slice, reviewer-owned
core tests, accepted-work metrics, research stop rule, Neonyne decision
packets. Report after one cycle; keep/tune/drop with Neonyne before
permanent. Gates VB1–VB5 NOT RUN. Committed library counts 119 topics / 16 roles / 27 tool files / 132 routes (above); fix wave mid-sync uncommitted.

## Honest state at founding

Chapter 1 **not ready**. Gate 1A **0/2**. 3D prototypes (Elyra/well/stairs)
are candidates, no rig yet, device/FPS/touch/playtest **NOT RUN**.
First work = P0 re-baseline → P1 prototype → P2 vertical slice gate.
No mass production before the slice proves camera, rig, combat readability,
and mobile performance.

## Current workflow entrypoint (2026-12-28)

**Read first:** [Operating Contract](OPERATING-CONTRACT.md) → [CURRENT](CURRENT.md) → [Roadmap](03-ROADMAP-P0-P1.md) → [Gate map](GATE-MAP.md). Use the [Eclipsia Studio skill](../.agents/skills/eclipsia-studio/SKILL.md), [workflow validator](../tools/studio/validate_studio.py) and [ticket scaffold](../tools/studio/new_ticket.py).
