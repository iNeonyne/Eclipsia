# Eclipsia Studio automation

Repository-local workflow utilities. These scripts use only the Python standard library.

## Validate the workflow

Run from the repository root:

```bash
python3 tools/studio/validate_studio.py
python3 -m unittest discover -s tools/studio/tests -v
```

The validator checks that the operating contract is present and linked from the agent entrypoints, parses the finder route table, verifies every playbook/role target exists, and reports the current topic/role/tool inventory. It does not claim engine, game, art, audio or Android readiness.

## Create a ticket

```bash
python3 tools/studio/new_ticket.py UI-014 "Touch dodge feels responsive" --owner "UI lead" --reviewer "QA lead" --priority P1
```

Tickets are created under `studio/tickets/generated/` by default. Existing files are never overwritten. Complete all placeholders and read the owning playbooks before assignment.

## Design constraints

- No network calls, credentials, paid services or external package requirements.
- No script may push, publish, merge, delete project assets or change canon.
- The operating contract remains authoritative: `studio/OPERATING-CONTRACT.md`.
