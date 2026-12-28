# Eclipsia autonomous studio — Muse execution guide

This is an execution companion to [the studio workflow index](../../studio/WORKFLOW-INDEX.md), [the architecture](../../studio/WORKFLOW-ARCHITECTURE.md), and the root [AGENTS.md](../../AGENTS.md). It does not replace the charter, operating loop, ticket contract, or game specifications.

## Workspace preflight
1. Open the trusted local Eclipsia checkout in Muse.
2. Confirm repository root and current branch; inspect `git status` before editing.
3. Read `AGENTS.md`, `studio/CURRENT.md`, `studio/00-CHARTER.md`, and `studio/02-OPERATING-LOOP.md`.
4. Read the ticket, relevant playbooks, role guides, and tool references.
5. Confirm the engine/runtime version and which Muse skills/tools are actually available. Do not infer availability from an old note.

## Run the studio
Start with the user's direction or the next approved roadmap goal. The coordinator owns the cycle: scope, research, tickets, delegation, integration, independent QA, evidence, status updates, and one digest.

Use the current role catalogue in `workflows/roles/README.md`. Spawn only the roles needed for the work. Prefer maximum safe parallelism across disjoint scopes; isolate work with runtime-managed worktrees where supported. Serialise shared-file changes and assign one integrator.

For substantial work, research first and compare at least three relevant games when meaningful. Research must produce an Eclipsia-specific decision, prototype, or documented rejection—not an endless reading phase.

## Quality gates
- Makers do not self-approve material code, gameplay, performance, or evidence.
- Record PASS / FAIL / NOT RUN / BLOCKED per acceptance criterion.
- Attach reproducible commands, captures, measurements, build identifiers, and artifact paths.
- Keep headless, in-engine, Android-device, audio-listening, visual, and owner-playtest verdicts separate.
- A workflow/documentation validator cannot pass a game gate or declare Chapter 1 ready.

## Skills and tools
Use runtime skills only after confirming they are installed and relevant. Repository playbooks are the stable Eclipsia-specific reference. Do not use Unity-only build instructions for Blazium/GDScript. Approved tools and constraints are listed in `tools/APPS.md` and `workflows/tools/README.md`.

Do not install/import third-party skills, plugins, tools, paid APIs, or middleware automatically. Check source, licence, permissions, network access, and security impact; obtain owner approval for material additions.

## Repository and remote actions
Local-first is the default. Keep checkpoints before risky work. Never force-push or rewrite shared history. Before moving/deleting files, search inbound references, preserve unique source/evidence, update indexes, and record disposition.

Remote push, PR creation, merge, release, and APK distribution each require explicit user approval for that action. Approval is scoped to the current requested action only. Never publish a release or distribute an APK merely because a build passed.

## Validation
From the repository root:
```bash
python -m unittest discover -s tools/studio/tests -v
python tools/studio/validate_workflow.py --links
```
Then run relevant Blazium headless tests, Android build, and device checks for game/runtime changes. Report the exact checks not run.
