# Elyra locked-design dark-town previews — cycle 15, lane 6

Date: 2026-12-28. Maker conformance only. **User look verdict: NOT RUN.**
Nothing integrated into shipping assets; no git/commit/push; `workflows/`
not touched.

## Locked refs (outside repo, read-only, 512×768, 128 colours)

| View | Source | sha256 |
|---|---|---|
| front | `~/workspace/elyra-res/front-fixed-512x768-128c.png` | `f86bb4dff2d21b6b2ba0e9813b981f102ec4671cf0f706d59c3562ecc740d594` |
| back | `~/workspace/elyra-res/back-fixed-512x768-128c.png` | `21fc402510341cee65c85c6be9ae80d1c4982f10f005413fbdd7b0508802ce54` |
| side | `~/workspace/elyra-res/side-nocore-512x768-128c.png` | `f0f44abbbd1236cdeffb288a712253d45a8a412a9b8640890380af28cab8a0c2` |

## Previews

- `preview_elyra_locked_darktown_1x.png` — 1280×720. Left→right:
  front / back / side, feet aligned, figure height 560 px.
- `preview_elyra_locked_darktown_2x.png` — 2560×1440, exact 2×
  NEAREST upscale of the 1x preview (pixel-crisp, no new detail).
- `elyra_{front,back,side}_nocrystal_alpha_512x768.png` — crystal-free
  alpha cutouts of the locked refs, same canvas as the refs.
- `build_previews.py` + `metrics.json` — reproducible build + hashes,
  body bounding boxes, dropped-component counts.

## How made (honest method)

- **Crystals ditched (LEDGER D24):** the locked refs still carry the
  pre-ditch floating white shards. They are detached components on a
  pure-black ground, so the cutout keeps only the largest component
  (body + halo, pixels verbatim, nothing repainted) and drops every
  detached shard: front 14 shard-sized components (116–786 px) + specks,
  back 14 (62–800 px) + specks, side 14 (117–793 px). Idle crystal
  count in the previews: **0**.
- **Dark town:** existing capture
  `studio/evidence/ef9-recapture-cycle10/town_plaza_wide.png`
  (1280×720, sha256
  `abd5f184926810c6f4be6564c20a3123570f5d33395a6a00b094260261ca74f4`)
  graded dark in the build script (RGB ×(0.30, 0.34, 0.48) + vignette).
  This is a graded preview backdrop, **not** an in-game night capture
  and not evidence for any lighting gate.
- Soft contact shadows are preview-only compositing, not sprite art.

## Locked design as recorded (LEDGER D25, cycle 15)

White jaw-length bob; full gold halo; **no ear units**; **purple scarf**
wrap + single long tail kept (resolves the D22 scarf ambiguity) with
purple inside lining, purple <15%; black variant-C combat gown, high
slits, long side panels, bare arms with clean joint seams, black cloth
gloves with gold trim, armoured thigh boots with gold knee diamonds and
bands, heeled; dress gold minimal. **Core:** no chest core (front),
no core visible in side profile (`side-nocore`), blue segmented spine
core on the back running upper-back→waist, gold-framed — **8 orb
segments as drawn in `back-fixed`**, superseding D22's "short, upper
back, 3 segments" wording (flagged for the user look verdict, NOT RUN).
**Crystals: 0 in idle** (D24 ditched/paused; weapon-form shard assembly
remains an OPEN user decision, combat not redesigned).

Canon sync by this lane: `studio/LEDGER.md` (D25 + D3 note),
`studio/03-ROADMAP-P0-P1.md` (banner, locks, decision table, cycle-15
update), `studio/evidence/elyra-model-sheet-cycle10/README.md`
(D25 banner + body sections). `workflows/` sync owed to Playbook loop.
