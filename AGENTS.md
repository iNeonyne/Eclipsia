# Eclipsia — Agent Operating Instructions

This repository is the source workspace for **Eclipsia**, a story-driven dark-fantasy action RPG built with **Blazium Engine 0.9.149 + GDScript**, targeting **Android only**. Briarford / Chapter 1 is the current production priority. Read the current state before assuming any milestone is complete.

## Start here
1. Read [studio/WORKFLOW-INDEX.md](studio/WORKFLOW-INDEX.md).
2. Read [studio/CURRENT.md](studio/CURRENT.md), [studio/00-CHARTER.md](studio/00-CHARTER.md), and [studio/02-OPERATING-LOOP.md](studio/02-OPERATING-LOOP.md).
3. For assigned work, read [studio/05-TICKET-SYSTEM.md](studio/05-TICKET-SYSTEM.md), relevant topic playbooks in `workflows/`, role guides in `workflows/roles/`, and tool guides in `workflows/tools/`.
4. Read [workflows/BOUNDARIES.md](workflows/BOUNDARIES.md) whenever playbooks overlap or conflict.
5. Check canonical acceptance criteria before claiming completion.

Do not read all 120 playbooks for every task. Route to the smallest relevant set and follow its cross-links.

## Authority and truth
When instructions disagree, use this order:
1. System/developer safety requirements and the user's latest explicit direction.
2. Confirmed canon in `story/gdd-canon.md` and approved source-of-truth design documents.
3. Master GDD, lore bible, story bible, gameplay spec, art bible, technical design, and canonical roadmap in `docs/docs/`.
4. Studio charter, operating loop, gates/QC, and ticket contract in `studio/`.
5. Owning topic playbook and `workflows/BOUNDARIES.md`.
6. Role and tool playbooks.
7. Current-state summaries, tickets, reports, and agent assumptions.

A lower-level summary never silently overrides a higher-level source. If a real conflict remains, stop only affected work, record both sources and consequences, and escalate it. Continue independent work. Label material **Confirmed**, **Working**, **Unresolved**, or **Non-canon** accurately. Research findings and agent assumptions are not canon.

## Studio lifecycle
The Studio Director/coordinator owns planning and orchestration. The coordinator:
- Converts approved direction and the current roadmap into small, player-visible tickets.
- Routes each ticket to the owning lead, role guide, topic playbooks, and required tools.
- Splits work into disjoint file/system scopes; shared files have one active writer.
- Uses isolated worktrees when the runtime supports them; otherwise serialises shared-file integration.
- Researches substantial decisions before implementation. Compare at least three relevant games when meaningful; record sources, transferable lessons, and an Eclipsia-specific recommendation/prototype.
- Keeps makers separate from independent QA. A maker cannot be the sole approver of their own code, gameplay, performance, or evidence.
- Integrates accepted work, runs applicable tests, updates status/history, and issues one concise director's digest.
- Continues the next cycle without waiting for routine owner input; stop only at a genuine owner gate, a hard blocker with no safe work remaining, or an explicit Stop.

The user is Game Director, not the agent dispatcher. Do not ask the user to perform manual editor, coding, or agent-management steps. Ask only for decisions that genuinely belong to the owner.

## Ticket and quality contract
Every production ticket identifies:
- Player-visible goal and pillar served.
- One accountable lead and specialist role(s).
- Exact allowed/forbidden paths and systems; one owner per shared file.
- Required playbooks, available runtime skills, and tool references.
- Acceptance criteria mapped to tests, captures, measurements, or other evidence.
- Dependencies, risk, size/timebox, exit condition, rollback/checkpoint.
- Independent reviewer and verification environment.

Report every criterion as **PASS**, **FAIL**, **NOT RUN**, or **BLOCKED**. Include command, environment, result, and artifact path where possible. Keep headless checks, renderer checks, Android-device checks, listening checks, visual judgement, and owner playtest verdicts distinct. Chapter 1 is not ready until its canonical gate passes with required fresh-player, in-engine, packaging, Android-device evidence, and owner verdict. A partial slice or passing unit suite is not proof of readiness.

## Project guardrails
- Android-only product target. POCO X6 Pro is a reference device, not the only device class to consider.
- Use the pinned Blazium/GDScript project; verify current engine/tool versions before relying on old commands.
- Free/open-source tools and properly licensed/original assets by default. No paid API, paid middleware, or unapproved spending.
- Preserve established canon, reveal timing, character knowledge tiers, shard identity, palette laws, and world continuity.
- No ads, microtransactions, subscriptions, or paid gameplay systems.
- Make local checkpoints before risky changes. Never force-push, rewrite shared history, or destroy unique source material.
- Remove only proven duplicates, superseded files, or disposable generated output after checking references and preserving unique source/evidence. Record meaningful deletions/merges.
- Local-first is the default. GitHub push, PR creation, merge, release, and APK distribution each require explicit user approval for that action. One-time approval is not standing permission.

## Skills, playbooks, and tools
- The repository's `workflows/` library is the primary Eclipsia knowledge base: topic playbooks, role guides, tool guides, router, finder, and boundaries.
- Inspect the active Muse/runtime skill catalogue; use relevant skills only when actually available. Never invent a skill name or assume an installation path.
- A Unity-only build skill is not technical authority for this Blazium/GDScript project. Use Blazium and Android playbooks.
- Do not download, install, or merge third-party skills/tools automatically. Search by task, verify source/licence/capabilities/security, and surface material additions for owner approval.
- Do not create a new skill when an existing role/playbook or executable validator covers the need. A proposed skill must close a demonstrated gap and include a validation plan.
- Use only approved tool routes in `tools/APPS.md` and `workflows/tools/`. A tool found on disk is not automatically approved.

## Repository hygiene and validation
- `studio/CURRENT.md` is the mutable current-state snapshot; `studio/CHANGELOG.md` is append-only; `studio/STATUS.md` is a compatibility pointer.
- `studio/LEDGER.md` holds metrics/decisions; `studio/GATE-MAP.md` maps phases to acceptance gates.
- Do not create a second GDD, lore bible, story bible, roadmap, or competing status dashboard.
- After studio workflow changes, run `python -m unittest discover -s tools/studio/tests -v` and `python tools/studio/validate_workflow.py --links`.
- Run the game's own relevant headless tests and Android build/device checks for runtime changes. A docs validator does not validate gameplay.

## Reporting
Send one digest: outcome, files changed, tests/evidence, independent QA verdict, unresolved risks, gate impact, and next recommended cycle. Never report work as done when required verification was not run.
