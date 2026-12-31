# Props taxonomy + catalogue (owner 2026-12-31: categorize/organize props)

Base `6a5ef5f9`. Chapter 1 NOT READY, Slice NOT PASSED, final art 0,
POCO NOT RUN. Candidate != done; QC >=85+85 + owner verdict lock.

## Files (single source, generated index)
- `studio/props/taxonomy.json` — closed registry (categories/tags/…)
- `studio/props/catalogue.json` — one entry per parametric kit family
- `studio/props/CATALOGUE.md` — **generated** index, never hand-edit
  (`python3 studio/tools/env-pipeline/catalogue_index.py`)
- Validator: `env_pipeline.py <manifest>` (every prop categorized) and
  `env_pipeline.py --catalogue studio/props/catalogue.json`

## Axes — never mix
| Axis | Answers | Values |
|---|---|---|
| `category`+`subcategory` | what it is | architecture/house, nature/tree, storage/crate… |
| `tier` | budget/prominence | hero/modular/dressing/scatter/tree |
| `tags[]` (<=8, registry only) | function facets | blocking/moving/emissive/instanced… |
| `interaction` | player verb | none/use/door/container/sign/mechanism/shop/inn |
| `placement`+`contexts[]` | where | ground/wall/roof/hanging… town/forest/interior… |
| `status`+`qc`+`owner_verdict` | gate | planned/candidate/qc-fail/qc-pass/locked/final/parked |
| `kit`+`variants[]` | how made | parametric family + seed/param variants |

Categories (16, closed, no `misc`): architecture, street, market,
storage, furniture, lighting, nature, water, signage, quest, hazard,
decor, terrain, workshop, farm, ruin. Subcategories in taxonomy.json. New category/subcategory/tag =
taxonomy edit + test in same PR, Mue1 gate.

## Naming
`<category>_<subcategory>_<name>[_<variant>]`, lowercase snake_case,
immutable, never reused; no tier/status/version in id. Legacy ids
(`well`, `tree`, `stall_modular`) live in `aliases`, never renamed
silently. Effect-data (lamp-pool field/fog/shaft) is **not** a prop —
catalogue the physical lamp + socket.

## Variant vs new prop
Variant iff same generator grammar, pivot, collision class,
interaction, sockets, footprint ±25%, same 64px greyscale silhouette.
Else new entry. Seed/tint/rotation/scale/phase = instance params,
never catalogue entries. Cap ~6 curated variants/family, justify more.

## Lifecycle / anti-sprawl
`planned -> candidate -> qc-fail | qc-pass (>=85+85, independent) ->
locked (+owner) -> final`; `parked/rejected` kept, ids never deleted.
Locked immutable: change = `version+1` + delta QC. New prop brief
names plot/context, expected placements, nearest existing prop and
why the variant rule fails (reuse-first). Orphan/duplicate audit per
milestone: zero placements + not locked = deprecate candidate.

## Validator enforces
Category/subcategory/tag/placement/context/interaction/status in
registry; tags non-empty, unique, <=8; scatter = no collision, no
blocking/interactable tags, interaction none; qc-pass/locked/final
require qc >=85+85, locked/final require owner_verdict; catalogue ids
unique + snake_case, alias collisions, kit + non-empty unique
variants. Validator PASS = organization/mechanics only, never look.
