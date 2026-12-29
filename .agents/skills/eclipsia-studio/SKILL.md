---
name: eclipsia-studio
description: Orchestrate Eclipsia work from intake through research, playbook routing, tickets, implementation, independent QA, integration and evidence-based reporting.
---

# Eclipsia Studio

Read `AGENTS.md`, `studio/OPERATING-CONTRACT.md`, `studio/CURRENT.md`, active roadmap/gates and latest digest first.

1. Confirm no Stop/Hold is active.
2. Define player-visible outcome, milestone, scope, exclusions and acceptance evidence.
3. Check canon and latest approved creative direction.
4. Route through `archive/playbooks-2026-12-29/workflows/ROUTER.md`; resolve ownership in `archive/playbooks-2026-12-29/workflows/BOUNDARIES.md`; use `archive/playbooks-2026-12-29/workflows/find_playbook.py`.
5. Read the owning role and playbooks. Read relevant task skills before implementation.
6. For substantial work benchmark at least three relevant references; turn findings into a decision/prototype/ticket.
7. Create complete tickets with `python3 tools/studio/new_ticket.py`. Use disjoint scopes, explicit integration owner and independent reviewer.
8. Use test-first development for code/behavior where practical. Run focused and full relevant tests.
9. Makers attach evidence but do not approve their own work. QA independently checks criteria, regressions and integration.
10. Update affected docs, roadmap, ticket, gate ledger and changelog. Run `python3 tools/studio/validate_studio.py`.
11. Send one digest with PASS/FAIL/NOT RUN/BLOCKED. Never claim engine/device/art/audio readiness without matching evidence.

Never push, create PRs, merge, publish, spend, distribute APKs, change major canon/identity, decide subjective look/audio/device feel, or resume after Stop without the specific approval required by the operating contract.
