# spright — Playbook (Eclipsia)

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> ⚠️ **DELETED 2026-12-27 — historical record only. Do not run, do not re-download without Neonyne go.** See BOUNDARIES.md rule 7 and `tools/APPS.md (machine-local record, wiped/not in repo)`.


> Context: **3D isometric, pixel-texture, mobile-only Android,
> Blazium 0.9.149 (Godot 4.8 line) / GDScript, agents headless.**
> Local record: `tools/APPS.md (machine-local record, wiped/not in repo)` (demote verdicts +
> integrator atlas test). Texture/atlas contract: playbook
> `41-asset-pipeline-import-validation.md` §4.3–4.4, §7.3.

## Version / path / licence
- **spright 4.0.0** (houmain / Albert Kalchmair),
  `tools/bin/spright (machine-local, wiped)` (1.4 MB). **GPL-3.0.**
  Verified locally: `--help` prints `spright 4.0.0`.
- Config-driven CLI: input definition `spright.conf` (plain text,
  diffable — agent-friendly), output sheet PNG(s) + JSON description,
  optional inja template (`-t`) for custom metadata formats.
- 4.0.0 breaking notes (upstream changelog): `*-bounds` definitions
  renamed to `*-size`; output `rect` meaning changed (now the rect
  the sprite takes on the sheet). Old configs/templates must be
  re-checked, not assumed compatible.

## Eclipsia use
- **QA / external sheets only** (APPS.md demote): occupancy/feasibility
  checks ("do these 10 assets fit a 2048² sheet, at what scale?"),
  web/Docs Space sheets, Phaser-style external exports, throwaway
  contact sheets for review.
- Atlas **planning evidence**: local integrator test — batch10 native
  rects = 3.14× a 2048² sheet (one native sheet impossible);
  half-scale packs all 10 into one 2048×2048 at 78.25% occupancy,
  padding 2, no rotation. That kind of number decides "multiple
  ≤2048 sheets at native, or one uniform adopted scale first".
- Deterministic repack checks: same conf + inputs → same layout,
  useful for diffing atlas changes in review.

## When NOT to use
- **Not the production atlas route.** Production = PIL packer/validator
  + Blazium `AtlasTexture`/`SpriteFrames` with rects the material/
  scene setup actually consumes. spright JSON is not consumed by
  Blazium; a spright sheet without a rect consumer is a picture, not
  an atlas. Adopting it for production needs a ticket that wires
  metadata → import/materials and proves it in-engine.
- Not for 3D trim sheets/atlas textures where UVs are authored in
  Blender against a fixed layout — repacking breaks every UV.
  Atlas layout is decided before UV work, not after.
- Not with rotation for pixel textures/UI (rotated rects break
  nearest sampling assumptions and normal/emissive alignment);
  local test used no rotation — keep it that way.
- Not as a trimmer by default: trim changes rects/pivots; diffuse,
  normal (`_n`) and emissive (`_e`) must share **identical rects**
  or lighting misaligns. If spright packs one map, it packs all
  three with the same conf/rects, verified by PIL.
- Not a substitute for texel-density decisions: packing half-scale
  to fit one sheet is a density change, not a packing trick.

## Step workflow
1. Ticket states purpose: QA feasibility, external sheet, or review
   contact sheet — and the rect consumer (or "none, QA only").
2. Write `spright.conf` beside the inputs: sheet constraints
   (`max-width/max-height`, `power-of-two`), `padding`, output +
   description format, input glob. Version the conf with the ticket.
3. Run `update` (default) or `rebuild` to force; `describe` /
   `describe-input` for metadata-only checks without writing sheets.
4. Validate outputs with PIL: sheet size POT/≤2048, rect count =
   input count, no overlap, padding honoured, alpha/palette intact,
   occupancy computed. spright exit 0 ≠ correct atlas.
5. If maps are packed (diffuse/`_n`/`_e`): same rects across all
   three, checked programmatically; mismatch = FAIL.
6. Record conf, command, occupancy, sheet count/size in the ticket.
   Production claims still need Blazium import + capture (`NOT RUN`
   until then).

## Exact agent commands
```bash
cd <repo-root>  # historical command; tool NOT INSTALLED
tools/bin/spright --help
# Default: reads ./spright.conf, writes sheet(s) + spright.json
tools/bin/spright
# Explicit input/output, verbose:
tools/bin/spright -i path/spright.conf -o path/spright.json -v
# Force regeneration even if inputs unchanged:
tools/bin/spright -m rebuild -i path/spright.conf
# Metadata only (no texture files / no packing):
tools/bin/spright -m describe       -i path/spright.conf
tools/bin/spright -m describe-input -i path/spright.conf
# Auto-complete a conf with deduced sprite info (review the diff!):
tools/bin/spright -m complete -i path/spright.conf
# Custom metadata via template:
tools/bin/spright -t template.inja -o out.h -i path/spright.conf
# Prepend path to all output files:
tools/bin/spright -p outdir/ -i path/spright.conf
```
Minimal conf shape (upstream simple-packing example, own values):
```perl
max-width 2048
max-height 2048
power-of-two true
padding 2
output
  json
input
  glob "sprites/*.png"
```
Exact definition syntax: upstream README reference; verify against
4.0.0 (`*-size`, not `*-bounds`) with a `describe-input` dry run
before a batch.

## Gotchas / failure modes
- **Update mode is incremental**: unchanged inputs may skip output
  regeneration — stale sheet, fresh-looking timestamp confusion.
  Use `-m rebuild` for proof runs and hash outputs.
- `-m complete` rewrites the conf in place (default output = input).
  Run it on a copy; review what it deduced (pivots, IDs, grids).
- Padding 2 at native scale may be too tight for mip bleed on 3D
  textures (playbook 41: ≥4 px at 256 atlas + dilation). QA packing
  numbers don't transfer to production without the mip argument.
- Occupancy ≠ quality: 78% packed at half-scale proved fit, not
  look. Scale/density verdict needs in-engine capture.
- Glob order / filesystem order can change layout between machines;
  sort inputs explicitly where the conf allows, record the conf.
- Colorkey/grid/annotation features exist upstream — Eclipsia cut
  route is pixfix chroma + despill/choke (APPS.md); don't fork the
  cut pipeline through spright.
- GPL-3.0 tool: fine as a local CLI; don't vendor its code into the
  game or ship it in the APK.

## QC checklist (PASS / FAIL / NOT RUN)
| Check | PASS | FAIL | NOT RUN |
|---|---|---|---|
| Purpose = QA/external, rect consumer named | ticket states both | production claim, no consumer | purpose unstated |
| Conf versioned, 4.0.0 syntax (`*-size`) | conf in ticket/repo | stale `*-bounds` conf | conf not kept |
| Sheet size POT, ≤2048, count = inputs | PIL-verified | oversize/missing/overlap | not validated |
| Padding + no rotation (pixel) | conf + PIL check | rotation on, padding 0 | not checked |
| Diffuse/`_n`/`_e` identical rects | programmatic match | rect mismatch | single-map only / not checked |
| Occupancy + scale recorded | numbers in ticket | "fits" without numbers | not measured |
| Blazium import/capture (if production claimed) | import + capture pass | import/look fail | **default: NOT RUN** |

## Verdict
~~**DEMOTE — QA/external only.** Keep the binary for atlas feasibility,~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
external/web sheets and review contact sheets. Production atlasing
stays PIL → Blazium `AtlasTexture`/`SpriteFrames`; promoting spright
needs a metadata-consumer ticket + in-engine proof, not enthusiasm.

## Sources
- https://github.com/houmain/spright
- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (4.0.0 pin, demote verdict,
  integrator atlas test numbers), `tools/bin/spright --help`
  (modes/flags verified 2026-12-27),
  `workflows/41-asset-pipeline-import-validation.md` §4.3–4.4.
