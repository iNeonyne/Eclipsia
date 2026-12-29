# Eclipsia Studio — Autonomous Studio

> **Playbooks archived 2026-12-29 (user decision):** all playbooks preserved at `archive/playbooks-2026-12-29/workflows/` (152 numbered, 216 files total, manifest-verified). Archived playbooks are historical reference only, not active authority; `workflows/README.md` is now only a pointer stub. References below to archived paths are lookup-only.

> **UNITY WORKFLOW TRUTH 2026-12-29 (user direction, supersedes stale HD-2D/Blazium-first wording below; history preserved, do not follow conflicts):** Eclipsia moves to **Unity** workflow now — proof slice first, then decision gate, no full migration before user look/feel verdict. Chapter 1 first, **grey, no textures, simple layout**, open isometric, mobile Android (POCO X6 Pro class). Art: **3D detailed anime**; 2D kept only for UI/portraits/textures. **Assets kept; Chapter 1 map deleted by user choice, no archive** — rebuild fresh simple in Unity, do not restore/copy old map as active. Characters/mobs: **simple 3D placeholders only; no mob/character 3D models until user says** (Mint CC0 bases are candidate bases only). **MC/Elyra updates only inside hourly studio update**, not separate updates. Gate 1A **0/18**, Chapter 1 **NOT READY**, strictly-final art **0**; device/FPS/touch/listening/playtest/look NOT RUN.
>
> **Clean Unity workflow:** read `archive/playbooks-2026-12-29/workflows/146-unity-unity7.md` first for any Unity task (finder: `python3 archive/playbooks-2026-12-29/workflows/find_playbook.py "unity addressables gltfast humanoid"`). Unity 6.7 LTS compatibility first; **Unity 7 beta feature only if proven better** than 6.7 in recorded test/device proof, labelled beta-risk, with fallback. C# clean structure, data/dialogue/story as text/JSON separate from code, pinned package versions + lockfile, one plugin at a time with proof + licence recorded. Day-1 free stack: URP, Input System, Cinemachine, Addressables, **glTFast (required: Unity cannot import GLB natively; M2 59 + Mint bases are GLB)**, uGUI/TextMeshPro, AI Navigation, Test Framework, Yarn Spinner, DOTween free; UniVRM/MToon only if VRM route (VRM 1.0 only). No paid plugin/purchase without approval.
>
> **Non-negotiables before first Unity build:** **Addressables remote catalog + content-state preservation set up before first build** or small updates never work; durable Android keystore decision; signing break vs Blazium debug APK noted. Small updates = Addressables (GitHub test channel; Play build later = Play Asset Delivery/In-App Updates, self-updater removed). **Humanoid** rig/retarget is the character win (Mint bases unrigged: rig → Humanoid Avatar → retarget proof or honest FAIL).
>
> **Proof tooling (adapted Danm72/ai-gamedev-kit ideas, MIT):** dev-only JSON **bridge** (`get_state`/real input/`screenshot`, localhost, stripped from release/Play), API lookup do-not-guess pinned to exact editor/package versions, **guard** hooks (`tools/unity_guard.py`), **process cap** (`tools/engine_slot.sh`), proof before done (player-camera screenshot at game size, test failed first or independent breaker). CLI stays backbone; Beckett/Unity MCP = live-debug extra only, tested on copy. Independent code QC, makers never self-QC; honest PASS/FAIL/NOT RUN; no push/APK/release without explicit approval for that release; no force-push; Pixel Snapper banned.
>
> **Multi-Muse lanes (user 2026-12-29: include M2 in Unity rewrite; set studio up for two or more Muses):** Lane A (this Muse) = integrator default + Unity proof/core/integration/QC coordination, MC candidate, keep other Muses updated. **M2 (Lane B) now also codes Unity C# in separate claimed files/systems** (Playbook 137 §9 + claim board), plus its Chapter 1 mesh work under the same mesh rules: mesh only, no textures, no mobs/characters, max parallel, do not send/show below 90% QC/reviews, old different = variant keep. Future Muses join as Lane C, D, … by onboarding (137 §9.7), never by editing unclaimed files. One integrator per cycle; disjoint write scopes; interface contracts first; **makers never self-QC code/proof — QC Muse ≠ maker Muse**. Keep M2/other Muses updated with docs only — **never send 3D model files** unless user changes the sharing rule. Hourly studio card on the hour (MC inside it only); hard rule: at 10M tokens left stop everything and upload everything to GitHub.


> **Precedence:** see `OPERATING-CONTRACT.md` §1 (process authority; exact order there — do not restate). `archive/playbooks-2026-12-29/workflows/BOUNDARIES.md` = playbook/subject ownership only.

Built 2026-12-27 at Neonyne's direction: *"use what you learn to make a full
game studio that doesn't need me"* / *"Build the studio"*.

**Game:** Eclipsia — story-driven dark-fantasy action RPG with an approved
**HD-2D** target: isometric 3D environments with rich pixel-art presentation
and traditional detailed 2D pixel-art characters. **Mobile-only Android**,
Blazium/GDScript + Blender. Elyra's crystal shards assemble into Dual Blades /
Sword / Scythe. Chapter 1: Briarford.

**Knowledge base:** Eclipsia Studio Playbooks — on disk (synced 2026-12-29): `archive/playbooks-2026-12-29/workflows/` (144 topic playbooks, 01–148 excl. cut 11/36) +
`archive/playbooks-2026-12-29/workflows/roles/` (16 role playbooks) + `archive/playbooks-2026-12-29/workflows/tools/`
(28 tool files), 160 finder routes. Playbook improvement loops continue per cycle,
including the Playbook Scout, role 17, who researches missing/useful
playbooks and guards the library.
Every ticket brief names its playbook + role; checklists become ticket items.
**Find the right playbook before a task:** `archive/playbooks-2026-12-29/workflows/ROUTER.md`
(task → read-first/also/role) or
`python3 archive/playbooks-2026-12-29/workflows/find_playbook.py "<task>"` (158 task routes;
`--list` shows all, `--grep "<term>"` searches inside). Conflict or overlap?
Read `archive/playbooks-2026-12-29/workflows/BOUNDARIES.md` first — one owner per subject,
no duplicate numbers. Newest additions: 41 asset pipeline, 42 interaction,
43 interiors/occlusion, 44 how-to-research, 45 vegetation, 46 map/navigation,
47 ambient NPC, 48 balance, 49 skills/skill trees, 50 isometric design,
51 icons, 52 rendering, 53 terrain/ground/roads/water, 54 hand-painted
texture craft, 55 cutscene/dialogue staging, 56 content authoring/data,
57 CI/headless automation, 58 QC, 59 lore/worldbuilding,
60 character controller/physics/collision, 61 enemy/creature roster; newest expansion: 04 environment-fit detailed 2D cast (EF1–EF9 NOT RUN; dedicated finder route + consumer pointers synced 2026-12-28; 160 routes on disk),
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
allocation, 119 deterministic fixed-tick/replay, 120 AI 2D sprite cleanup/consistency, 121 HD-2D sprite cast contract, 122 portrait/dialogue expression, 123 weapon/shard layer, 124 total-size budget, 125 chapter estimation/ETA, 126 art-agent review, 127 sprite-sheet making (Pixelorama), 128 HD-2D fit/integration proof, 129 studio knowledge handoffs/portable skills, 130 video watch, 131 image-reference ledger, 132 workspace authoring, 133 HD-2D production routing, 134 materials/bake checklist, 135 motion-take ledger, 136 freshness/single-source-of-truth, 137 two-Muse studio, 138 image-to-3D mesh, 139 Marmor workflow, 140 parallel 3D modelling (added 2026-12-29); Scout5 expansions 2026-12-28: 01 §12 HD-2D sorting/occlusion, 04 sprite lighting maps, 41 §17 256×384 atlas/memory, 31 §6A Elyra damage-state (all gates NOT RUN);
03 props/reuse, 05 rig/animation, 06 game maps/map-making, 13 writing/quests,
20 save/streaming and 21 world design expanded; 02 human-model deep dive
(image-to-3D/prompt/Blender) and 39 §18 autonomous workflow + 09 §13B
added 2026-12-28. Counts cited: on disk (synced 2026-12-29) 146 topics / 16 roles / 28 tool files / 160 finder routes. Tool status: LEDGER D11 (Blazium, Blender, Git LFS, JDK/Android — build-tools 36.1.0 + licences missing, APK FAIL config — ImageMagick, gitleaks, Unfaker, Tiled, tools/bin set installed); Pixel Snapper banned, Unfaker allowed.

> **Standing rule (Neonyne, 2026-12-27): always update the studio as we
> add Playbooks.** A new, expanded, merged or retired Playbook (topic, role
> or tool file) is **not done** until the same change also updates: the
> Playbooks index (`archive/playbooks-2026-12-29/workflows/README.md` / `roles/README.md` /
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
permanent. Gates VB1–VB5 NOT RUN. Library counts on disk (above): 146 topics / 16 roles / 28 tool files / 160 routes.

## Honest state at founding

Chapter 1 **not ready**. Gate 1A **0/2**. 3D prototypes (Elyra/well/stairs)
are candidates, no rig yet, device/FPS/touch/playtest **NOT RUN**.
First work = P0 re-baseline → P1 prototype → P2 vertical slice gate.
No mass production before the slice proves camera, rig, combat readability,
and mobile performance.

## Current workflow entrypoint (2026-12-28)

**Read first:** [Operating Contract](OPERATING-CONTRACT.md) → [CURRENT](CURRENT.md) → [Roadmap](03-ROADMAP-P0-P1.md) → [Gate map](GATE-MAP.md). Use the [Eclipsia Studio skill](../.agents/skills/eclipsia-studio/SKILL.md), [workflow validator](../tools/studio/validate_studio.py) and [ticket scaffold](../tools/studio/new_ticket.py).
