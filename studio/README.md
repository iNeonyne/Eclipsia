# Eclipsia Studio — Autonomous Studio

Built 2026-12-27 at Neonyne's direction: *"use what you learn to make a full
game studio that doesn't need me"* / *"Build the studio"*.

**Game:** Eclipsia — story dark-fantasy action RPG, **3D isometric**,
**pixel-texture 3D** art (for now), **mobile-only Android, no desktop**,
Blazium/Godot + Blender. Elyra's crystal shards assemble into Dual Blades /
Sword / Scythe. Chapter 1: Briarford.

**Knowledge base:** Eclipsia Studio Playbooks — `~/workspace/workflows/`
(89 topic playbooks, 01–89) + `~/workspace/workflows/roles/` (18 role playbooks,
01–18) + `~/workspace/workflows/tools/` (31 tool files),
including the Playbook Scout, role 17, who researches missing/useful
playbooks and guards the library).
Every ticket brief names its playbook + role; checklists become ticket items.
**Find the right playbook before a task:** `~/workspace/workflows/ROUTER.md`
(task → read-first/also/role) or
`python3 ~/workspace/workflows/find_playbook.py "<task>"` (83 task routes;
`--list` shows all, `--grep "<term>"` searches inside). Conflict or overlap?
Read `~/workspace/workflows/BOUNDARIES.md` first — one owner per subject,
no duplicate numbers. Newest additions: 41 asset pipeline, 42 interaction,
43 interiors/occlusion, 44 how-to-research, 45 vegetation, 46 map/navigation,
47 ambient NPC, 48 balance, 49 skills/skill trees, 50 isometric design,
51 icons, 52 rendering, 53 terrain/ground/roads/water, 54 hand-painted
texture craft, 55 cutscene/dialogue staging, 56 content authoring/data,
57 CI/headless automation, 58 QC, 59 lore/worldbuilding,
60 character controller/physics/collision, 61 enemy/creature roster,
62 chapter/arc structure, 63 character arcs/antagonists, 64 scene-writing
craft, 65 branching/consequence/endings, 66 narrative systems integration,
67 dialogue portraits (decision-blocked), 68 post-launch chapter pipeline,
69 modular building kit, 70 Elyra shard-forms production, 71 inventory/items,
72 weather/day-night system, 73 corruption system,
74 token economy/lean briefs, 75 puzzle design, 76 status/elements/poise,
77 targeting/soft lock, 78 cooking/food/rest, 79 town restoration,
80 secrets/collectibles, 81 factions/standing, 82 vendors/shops/services,
83 front-end/game flow, 84 dev tools/debug gyms;
03 props/reuse, 05 rig/animation, 06 game maps/map-making, 13 writing/quests,
20 save/streaming and 21 world design expanded. Counts verified 2026-12-27.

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
| [01-ORG-AND-LEADS.md](01-ORG-AND-LEADS.md) | Coordinator, 5 leads, 18 roles, RACI, spawn rules |
| [02-OPERATING-LOOP.md](02-OPERATING-LOOP.md) | Cycle: tickets → benchmark → build → QC → integrate → digest → loop |
| [03-ROADMAP-P0-P1.md](03-ROADMAP-P0-P1.md) | P0 re-baseline, P1 3D prototype, P2 vertical-slice gate |
| [04-GATES-AND-QC.md](04-GATES-AND-QC.md) | Neonyne gates, internal gates, proof ladder PASS/FAIL/NOT RUN/BLOCKED |
| [05-TICKET-SYSTEM.md](05-TICKET-SYSTEM.md) | Ticket template/states/priority, definition of done, digest format |
| [06-VERTICAL-SLICE-PREP.md](06-VERTICAL-SLICE-PREP.md) | Briarford street slice prep: bounds, Elyra, enemy, camera, assets |
| [tickets/P0-P1-TICKETS.md](tickets/P0-P1-TICKETS.md) | Concrete P0/P1 tickets by lead, parallel batches |
| [STATUS.md](STATUS.md) | Honest current state + next cycle |

## Autonomy rule

The studio runs itself: coordinator decides agents/roles/tickets/parallelism,
leads spawn subagents on disjoint scopes, makers never self-QC code, one
digest per cycle, loop until the chapter is truly ready, a genuine blocker
needs Neonyne, or Neonyne says Stop.

**Neonyne is needed only for gates:** publish/send/spend · canon/identity
look verdicts · listening/device verdicts · resume-after-stop.
Everything else the studio decides and records.

## Honest state at founding

Chapter 1 **not ready**. Gate 1A **0/2**. 3D prototypes (Elyra/well/stairs)
are candidates, no rig yet, device/FPS/touch/playtest **NOT RUN**.
First work = P0 re-baseline → P1 prototype → P2 vertical slice gate.
No mass production before the slice proves camera, rig, combat readability,
and mobile performance.
