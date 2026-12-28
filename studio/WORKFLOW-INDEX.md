# Eclipsia Studio — Workflow Index

Single entry point for agents and humans. It routes to existing authoritative documents; it does not replace them.

## First read

| Need | Read |
|---|---|
| Current project truth | [CURRENT.md](CURRENT.md) |
| Mission, pillars, authority, approval gates | [00-CHARTER.md](00-CHARTER.md) |
| Cycle lifecycle and orchestration | [02-OPERATING-LOOP.md](02-OPERATING-LOOP.md) |
| Team structure and RACI | [01-ORG-AND-LEADS.md](01-ORG-AND-LEADS.md) |
| Ticket format and readiness | [05-TICKET-SYSTEM.md](05-TICKET-SYSTEM.md) |
| Evidence and readiness gates | [04-GATES-AND-QC.md](04-GATES-AND-QC.md), [GATE-MAP.md](GATE-MAP.md) |
| Metrics and decisions | [LEDGER.md](LEDGER.md) |
| History | [CHANGELOG.md](CHANGELOG.md) |
| Task → playbooks | [../workflows/ROUTER.md](../workflows/ROUTER.md) |
| Ownership/conflicts | [../workflows/BOUNDARIES.md](../workflows/BOUNDARIES.md) |
| Search playbooks | [../workflows/find_playbook.py](../workflows/find_playbook.py) |
| Roles | [../workflows/roles/README.md](../workflows/roles/README.md) |
| Tools | [../workflows/tools/README.md](../workflows/tools/README.md), [../tools/APPS.md](../tools/APPS.md) |
| Skills vs playbooks vs tools | [SKILLS-AND-PLAYBOOKS.md](SKILLS-AND-PLAYBOOKS.md) |
| Operating architecture | [WORKFLOW-ARCHITECTURE.md](WORKFLOW-ARCHITECTURE.md) |

## Task routing
1. Identify the player-visible outcome.
2. Search `workflows/ROUTER.md` or run `python workflows/find_playbook.py "<task>"`.
3. Read primary playbook(s), relevant role guide(s), and tool guide(s).
4. Read `workflows/BOUNDARIES.md` if ownership overlaps.
5. Put references and checklists into the ticket.
6. Assign one accountable lead and one independent reviewer.
7. Define evidence before implementation.

Current inventory: **120 topic playbooks, 18 role guides, 31 tool guides, 120 finder routes**. Keep counts and routing synchronised when the library changes.

## Source-of-truth map
- Game canon: `story/gdd-canon.md`.
- Design specifications: `docs/docs/00_MASTER_GDD.md` through `07_DECISIONS_NEEDED.md`, following canon and charter precedence.
- Production roadmap: `docs/docs/06_ROADMAP_AND_ACCEPTANCE.md`; update its mirror only after the canonical document.
- Studio rules: charter, org/leads, operating loop, gates/QC, and ticket system.
- Mutable status: `CURRENT.md`; `STATUS.md` remains a compatibility pointer.
- History/metrics: `CHANGELOG.md` and `LEDGER.md`.
- Specialist knowledge: topic, role, and tool guides under `workflows/`.

## Change policy
A new topic, role, or tool guide must be indexed, routed, assigned one owner in `BOUNDARIES.md`, and reflected in counts in the same change. Put process rules in their process owner; do not copy them into every role guide.

Do not delete an overlapping guide until inbound references are searched, unique material is migrated, every index/router/reference is updated, and disposition is recorded. If uncertain, keep it as a legacy pointer.

## Automation
```bash
python -m unittest discover -s tools/studio/tests -v
python tools/studio/validate_workflow.py --links
```
The validator checks required operating files and local links in root entry points. It does not replace game tests, independent QA, renderer validation, or Android device proof.
