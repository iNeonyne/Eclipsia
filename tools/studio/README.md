# Eclipsia Studio automation

Repository-local workflow utilities. These scripts use only the Python standard library.

## Validate the workflow

Run from the repository root:

```bash
python3 tools/studio/validate_studio.py
python3 -m unittest discover -s tools/studio/tests -v
```

The validator checks that the operating contract is present and linked from the agent entrypoints, parses the finder route table, verifies every playbook/role target exists, and reports the current topic/role/tool inventory. It does not claim engine, game, art, audio or Android readiness.

## Validate a sprite (121 contract)

```bash
python3 tools/studio/sprite_validator.py <png-or-dir> --tier elyra
python3 tools/studio/sprite_validator.py <master.png> --tier elyra \
  --elyra-final --palette studio/evidence/elyra-final-cycle15/validator/elyra-shared-128.json
python3 -m unittest tools/studio/tests/test_sprite_validator.py
```

Checks 256×384 runtime cell (512×768 authored master via `--master`),
alpha, feet origin, identity colours (blue/navy allowed, D21),
direction completeness, shard/idle-crystal count, and shared-palette
membership (`--palette`/`--max-colours`). `--elyra-final` is the
cycle-15 Elyra lock: 512×768 master, exactly-128 shared palette,
purple scarf/lining, blue spine core back-only, no idle crystals,
no ear layers (pixel-level ear/scarf placement and look remain
Neonyne's verdict). Contract: `workflows/121-hd2d-sprite-cast-contract.md`;
production route: `workflows/02-blender-character.md`.

## Create a ticket

```bash
python3 tools/studio/new_ticket.py UI-014 "Touch dodge feels responsive" --owner "UI lead" --reviewer "QA lead" --priority P1
```

Tickets are created under `studio/tickets/generated/` by default. Existing files are never overwritten. Complete all placeholders and read the owning playbooks before assignment.

## Design constraints

- No network calls, credentials, paid services or external package requirements.
- No script may push, publish, merge, delete project assets or change canon.
- The operating contract remains authoritative: `studio/OPERATING-CONTRACT.md`.
