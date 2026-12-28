# Elyra D22 rebuild prep — cycle14 (candidate pipeline proof, front/back)

Date: 2026-12-28. **CANDIDATES ONLY.** Generated-source cleanup +
D22 surgery, **not hand-authored final art**. Look / palette / scarf
verdicts are Neonyne's and **NOT RUN**. No `git add`/commit/push by
this lane, `workflows/` not touched, no asset integration.
Full spec: [`REBUILD_SPEC.md`](REBUILD_SPEC.md).

## Locks applied

- **D22:** short **blue spine core, upper back, exactly 3 segments**
  (back only; front blue = 0px, no chest core); **no ear units**;
  **purple inside lining only** — no purple scarf authored, scarf
  zone withheld as a mask pending Neonyne clarification, no
  replacement invented; **gold minimal** on the body (halo exempt);
  **no centre panel**.
- **D23:** master **512×768** authored in a **256×384** runtime
  cell; runtime proof is a 2×2 dominant-colour downsample.
- **Crystals (superseding lock): ditched for now — 0 floating
  crystals in idle.** No crystal layer; each composite is one
  connected component. ⚠ Weapon-form implication (forms previously
  assembled from floating shards) is **flagged open** in
  `REBUILD_SPEC.md` §7; combat not redesigned here.
- Palette is placeholder ramps, **pending** Neonyne.

## Measured (details in `metrics.json`)

| | Front master | Front runtime | Back master | Back runtime |
|---|---|---|---|---|
| Size / feet | 512×768 / 737 | 256×384 / 368 | 512×768 / 737 | 256×384 / 368 |
| Opaque colours | 39 | 38 | 41 | 41 |
| Purple % (lining only) | 0.99 | 0.79 | 1.13 | 0.95 |
| Blue px / components | 0 / 0 | 0 / 0 | 900 / 3 | 232 / 3 |
| Body gold % (halo excl.) | 0.36 | 0.32 | 0.61 | 0.53 |
| Idle crystals | 0 | 0 | 0 | 0 |

Sprite validator (`--tier elyra`, `--master` for masters,
composite + body, front + back): **VERDICT PASS** both sets
(`validator-report.txt`). It does not verify D22 features; those
are the `metrics.json` conformance checks + Neonyne look verdict.

## Files

- `REBUILD_SPEC.md` — rebuild spec (locks, geometry, layers,
  sequence, open weapon-form question, known deltas)
- `elyra_d22_{front,back}_master_512x768.png` — master composites
- `elyra_d22_{front,back}_{body,halo_h0}_master_512x768.png` — layers
- `elyra_d22_{front,back}_runtime_256x384.png` — runtime composites
- `elyra_d22_{front,back}_{body,halo_h0}_runtime_256x384.png`
- `elyra_d22_{front,back}_scarf_withheld_mask_NOT_A_SPRITE.png` —
  evidence mask only, never a sprite layer
- `preview_front_back_master_dark.png`,
  `preview_front_back_runtime_dark_2x.png`,
  `preview_layers_master_dark.png`, `preview_annotated_d22.png`
  (red outline = withheld scarf zone)
- `metrics.json`, `validator-report.txt`,
  `palette-placeholder-ramps.txt`, `palette-placeholder.json`,
  `quantize-manifest-{front,back}.json`,
  `build_elyra_d22_cycle14.py` (reproducible; Unfaker used,
  Pixel Snapper banned/not used)

## Verdicts

- Candidate pipeline proof (front/back, master + runtime): **PASS**
  (maker conformance)
- Sprite validator: **PASS** (master + runtime)
- Hand-authored final: **NOT RUN**
- Neonyne look / palette / scarf verdicts: **NOT RUN — required**
- Weapon-form implication of 0 idle crystals: **OPEN**
- B/C poses, 8-dir, halo H1–H4, damage tiers, integration: **NOT RUN**
