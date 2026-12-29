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
# MC-ready group: composite + all six layer files in one invocation
python3 tools/studio/sprite_validator.py --tier elyra --mc-ready \
  --palette <shared-128.json> <composite.png> <layers-dir>/*.png
python3 -m unittest tools/studio/tests/test_sprite_validator.py
```

Checks 256×384 runtime cell (512×768 authored master via `--master`),
alpha, feet origin, identity colours (blue/navy allowed, D21),
direction completeness, shard/idle-crystal count, and shared-palette
membership (`--palette`/`--max-colours`). `--elyra-final` is the
cycle-15 Elyra lock: 512×768 master, exactly-128 shared palette,
purple scarf/lining, blue spine core back-only, no idle crystals,
no ear layers (pixel-level ear/scarf placement and look remain
Neonyne's verdict). `--layers` checks true separate layers
(body/scarf-skirt/halo/core/weapon/effects, layer-token filenames
on the composite canvas; core/weapon/effects may be transparent
where hidden) as layers — not as bodies — requires all six per
group, and verifies exact recomposite against a supplied
composite (no composite = recomposite NOT RUN). `--mc-ready`
(121 cycle-21) implies `--elyra-final --layers` and adds:
transparent frame/no stray alpha/semi only at the silhouette
edge, halo thin ring with transparent interior (a detached halo
ring is not a floating crystal; a filled gold disc FAILs),
idle/standing feet anchor at the design target, purple <15%,
and palette membership including semi edge RGB. A validator PASS
is one done-leg only; artist review, integration and Neonyne's
look verdict are separate. Pixel Snapper is banned (PB-D13);
Unfaker is allowed. Contract: `workflows/121-hd2d-sprite-cast-contract.md`;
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
