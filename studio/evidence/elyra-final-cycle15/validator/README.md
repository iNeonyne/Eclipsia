# Elyra final cycle 15 — validator + shared palette (lane 5, maker only)

Date: 2026-12-28. **Independent code QC OWED** (maker never
self-QCs). No git add/commit/push, `workflows/` not touched, no
asset integration. Validator PASS is not a look verdict;
Neonyne look/identity verdict and device/playtest are NOT RUN.

## Locked spec applied

- **512×768 authored master** in the **256×384 runtime cell**
  (D23; masters never ship resident).
- **One shared 128-colour palette** across views/states
  (transparent is not a palette colour).
- **No crystals in idle** (D24: 0 floating idle crystals;
  non-idle/weapon-form counts unchanged, still open).
- **Blue spine core on the back only** (D22; no chest core,
  front/side show no blue core).
- **Purple scarf AND purple lining** (cycle-15 lock resolves
  the D22 scarf ambiguity in favour of the purple scarf).
- **No ear units** (D22: none — no disc/fin/hardware).

## Palette extraction

Sources `~/workspace/elyra-res/{front-fixed,back-fixed,
side-nocore}-512x768-128c.png` are each 128 colours but barely
overlap: **union 370, intersection 4** — so there was no shared
palette to copy; one had to be derived. `extract_shared_palette.py`
pools all non-black pixels of the three views (335,002 px, 369
colours; pure black is background), quantizes to 127 with PIL
MAXCOVERAGE (lowest worst-case remap distance of the PIL
methods tried: mean 3.09 / max 9.2 RGB distance, vs MEDIANCUT
5.03 / 52.2), and reserves `#000000` as the 128th colour.
Deterministic: two runs byte-identical (sha256 checked).

Outputs: `elyra-shared-128.{json,gpl,hex}` + `-swatch.png`
(all four load to the identical 128 set, `palette-membership.txt`),
`metrics.json`, and `*-shared128.png` nearest-colour remap
previews — **proof of palette viability only, not final art**
(RGB on black, no alpha). Remap: front 59 / back 68 / side 51
colours used, 0 off-palette, mean RGB distance 3.24 / 2.65 /
3.85, max ≤9.27; purple/blue/red pixel counts preserved exactly
(front purple 4,032 blue 0; back purple 8,737 blue 2,108;
side purple 7,342 blue 0). Palette identity colours: purple 15,
blue 3, navy 5, white 10, red 11. Source views themselves are
**non-conforming** to the shared palette (88 / 72 / 94 colours
off-palette) and to the sprite contract (RGB, no alpha) —
remap/re-author onto the shared palette with alpha is owed by
the art lanes; nothing here integrates them.

## Validator changes (both validators, mirrored)

`tools/studio/sprite_validator.py` and
`game/tools/sprite_validator.py` (+ both test files,
`tools/studio/README.md`):

- `--palette FILE` (JSON/.gpl/.hex/PNG swatch): opaque colours
  must be palette members; metrics `colours_used`,
  `off_palette_{colours,px,examples}`; off-palette = FAIL.
- `--max-colours N`: FAIL if distinct opaque colours exceed N.
  Palette/count also apply to `.tres` runtime frames in the
  game validator (runtime cells share the palette).
- `--elyra-final`: requires `--tier elyra` and a palette of
  exactly 128 colours (else exit 2); implies `--master`
  512×768 + `--max-colours 128`; loose PNGs only. Gates:
  purple scarf/lining presence (≥0.1% opaque), spine-core
  placement (back dirs need upper-central blue ≥0.05% opaque;
  front/side dirs FAIL above 0.1% blue), detached alpha
  component ≥200px in idle = floating-crystal FAIL (halo-named
  layers exempt), ear-token layer files FAIL (any Elyra tier).
- Stale docstrings corrected: chest core → spine core back,
  ear pending → no ear, purple-lining-only → purple
  scarf/lining, palette pending → shared 128.
- Honest limits: ear absence in pixels, scarf-vs-lining
  placement, spine-core segment count/shape, baked-in idle
  crystals touching the body, and look are **not** machine-
  verified — Neonyne verdict. Blue remains allowed generally
  (D21); placement is gated only under `--elyra-final`.

Usage:

```bash
python3 tools/studio/sprite_validator.py <master.png> --tier elyra \
  --elyra-final --palette studio/evidence/elyra-final-cycle15/validator/elyra-shared-128.json
```

## Evidence runs

- `validator-sources.txt` / `validator-remapped.txt` /
  `validator-game-remapped.txt`: `--elyra-final` on source and
  remapped masters — **FAIL, no alpha channel** (expected and
  honest; palette conformance of the remap is proven separately
  in `palette-membership.txt` + `metrics.json`, since the
  validator rightly refuses RGB sprites before colour checks).
- Maker tests (not QC): studio suite 26 tests OK, game suite
  26 tests OK (full files, 2026-12-28).
  New: studio `ElyraFinalCycle15Test` (8 tests), game
  `ElyraFinalCycle15Test` (6 tests) — constants, palette
  formats, front pass, spine-core back-only, purple required,
  off-palette/cap, idle detached crystal vs halo exempt, ear
  layer, palette-size exit 2, runtime-cell rejection.

## Owed / NOT RUN

- Independent code QC of both validators + tests + extractor: **OWED**.
- Neonyne look verdict (palette, scarf/lining, spine core): **NOT RUN**.
- Art remap/re-author onto shared palette with alpha: owed (art lanes).
- `workflows/` + LEDGER/CURRENT sync of the cycle-15 lock: owed
  to their owners (not edited here). Device/playtest: NOT RUN.
