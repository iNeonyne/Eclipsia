# Eclipsia Studio — Workflow Architecture

**Owner:** Studio Director/coordinator. **Game Director:** Neonyne.  
**Scope:** orchestration, research, implementation, integration, QA, documentation, and repository hygiene. This does not redefine game canon or technical design.

## 1. Principles
1. **One entry point, specialised references.** `AGENTS.md` is the global contract; `studio/WORKFLOW-INDEX.md` is the map; charter/loop/ticket/gates remain detailed owners; `workflows/` remains the specialist library.
2. **Evidence before status.** Completion requires acceptance criteria and independent evidence, not an agent's self-report.
3. **Parallelise independent work.** Every ticket has one accountable lead and explicit write scope. Shared-file work is serialised.
4. **Research feeds a decision.** Substantial work compares at least three useful game references when meaningful, records sources, and ends with an Eclipsia-specific decision/prototype.
5. **Independent QA is required for material work.** Implementers do not self-approve; QA may reject or mark NOT RUN.
6. **Protect owner authority.** Routine execution is autonomous. Canon/identity, irreversible actions, spending, publishing, and external distribution remain owner-gated.
7. **No duplicate knowledge systems.** Add a playbook only for a demonstrated gap.

## 2. Roles and accountability
The existing 18 role guides are the catalogue. The coordinator selects staffing based on the work, runtime capacity, and integration constraints—not a fixed headcount.

| Function | Accountable owner | Handoff |
|---|---|---|
| Direction, roadmap, tickets | Studio Director / planning lead | Ready tickets and scope |
| Research/benchmark | Research specialist under ticket lead | Source log and recommendation |
| World/level, combat, art, animation/VFX, audio, UI | Owning discipline lead | Candidate and evidence |
| Engineering/integration | Engineering lead / named integrator | Buildable change, tests, rollback |
| Performance/Android | Performance/release lead | Device/build measurements |
| Code/gameplay QA | Independent QA role | PASS/FAIL/NOT RUN and evidence |
| Narrative continuity | Narrative/docs lead + independent review | Canon-safe change and review |
| Docs/repository hygiene | Docs/continuity lead | Index/router/count/link sync |

## 3. Standard cycle
```text
Owner direction + CURRENT + roadmap
                 |
          Scope and risk check
                 |
       Research / playbook gap scan
                 |
         Ready ticket decomposition
                 |
   Parallel implementation on disjoint scopes
                 |
        Integration and local validation
                 |
        Independent QA and evidence review
                 |
       Repair loop or accepted integration
                 |
   CURRENT + CHANGELOG + LEDGER + digest
                 |
            Next cycle
```

### Entry
Read current status, canonical roadmap, open tickets, and previous digest. Reconcile scope against canon, approved direction, blockers, and gates. Identify playbooks, role guides, actually available runtime skills, and tool references. Research is timeboxed and must produce a decision artifact.

### Ready tickets
Every ticket has a player-visible goal, one accountable lead, bounded write scope, dependencies, references, acceptance criteria, evidence plan, reviewer, exit condition, and rollback. Every shared file has one writer at a time.

### Implementation and integration
Use isolated worktrees when supported. Keep generated output and experiments separate from canonical source. Integrate small increments and run focused tests. The integrator records the exact source revision tested. Failures are repaired or reported, never hidden behind a later passing check.

### Independent QA
QA receives criteria and a candidate revision, not the maker's conclusion. It verifies independently, records environment/commands, and returns PASS, FAIL, NOT RUN, or BLOCKED. Material failures return to the maker. QA does not approve its own implementation.

### Cycle exit
Update only affected records: `CURRENT.md` (current state), `CHANGELOG.md` (append-only changes), `LEDGER.md` (metrics/decisions), `GATE-MAP.md` and canonical roadmap (only when criteria change). When the playbook library changes, update studio/workflow indexes, router, finder, boundaries, and counts together.

End with one digest: outcome, changes, evidence, QA verdict, gate impact, blockers, and next cycle.

## 4. Research standard
For substantial features, compare at least three relevant games when meaningful. Prefer primary evidence: developer postmortems, talks, technical breakdowns, official documentation, and direct gameplay inspection. Record the question, source URL/date, observed vs inferred facts, transferable principle, Eclipsia-specific change, risks, prototype/test, and adopt/reject/defer decision. Do not copy proprietary assets, code, characters, maps, music, or distinctive expression. Research must not displace building without naming what it displaces.

## 5. Quality and evidence ladder
| Work | Minimum evidence |
|---|---|
| Documentation/process | Link validation, consistency checks, independent review |
| Code/system | Focused tests, project suite, import/headless check, code review |
| Gameplay/level | Real in-engine capture and repeatable playtest; no scripted teleport presented as player proof |
| Art/animation/VFX | Real renderer output at target camera/resolution, asset conformance, visual review |
| Audio | Technical mix checks plus separate phone listening verdict |
| Performance | Reproducible build/scene, device/OS, frame-time/memory/thermal evidence |
| Android delivery | Actual APK build, install/launch/smoke on named device; signing/distribution gates separate |

Use `04-GATES-AND-QC.md`, `GATE-MAP.md`, and `docs/docs/06_ROADMAP_AND_ACCEPTANCE.md`. The workflow validator is documentation hygiene only; it cannot pass a game gate.

## 6. Skills, playbooks, tools
The repository library is the default Eclipsia procedure source. Route through `workflows/ROUTER.md`, search with `find_playbook.py`, and use `BOUNDARIES.md` for ownership.

Inspect the active Muse/runtime skill catalogue before a task. Use applicable installed skills, but never invent identifiers or assume an installation path. A Unity-only Android build skill is not technical authority for Blazium/GDScript; use the Blazium and Android playbooks. A new Blazium-specific runtime skill is optional, not a blocker: create one only after demonstrating a repeated gap and defining an application test.

Do not install third-party skills, plugins, or tools automatically. Verify source, licence, capabilities, permissions, network access, and security implications; surface material additions for owner approval. Use `tools/APPS.md` and `workflows/tools/` as the approved inventory.

## 7. Repository changes and approvals
- Local-first by default. Remote branch/push/PR/merge/release/APK upload each require explicit user approval for that action.
- Never force-push or rewrite shared history.
- Create checkpoints before broad refactors and risky moves.
- Before deleting/merging documentation, search inbound references, compare unique material, migrate to the owner, update indexes/links, and record disposition.
- Keep compatibility pointers where removal would break useful history.
- Do not touch generated caches, unique evidence, approved art, or source assets during workflow cleanup.
- One-time approval is not standing permission.

## 8. Automation
`tools/studio/validate_workflow.py` is a standard-library entry-point and Markdown-link check. Tests are in `tools/studio/tests/`; GitHub Actions runs them on pull requests and pushes to `main`. It does not validate game assets, engine runtime, gameplay, or device performance. No paid service or new runtime dependency is required.
