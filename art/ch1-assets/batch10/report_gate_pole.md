# Batch10 — village gate + banner pole (day, magenta key)

Status: **candidates, not final** — independent QC pending (maker does not self-QC).

## Assets
| Asset | Size | Pivot | Files |
|---|---|---|---|
| `west_village_gate` | 1508×1300 | [754, 1299] bottom-centre / passage centre | `.png`, `_n.png`, `_e.png` |
| `west_banner_pole` | 776×1592 | [284, 1591] bottom-centre of stone base | `.png`, `_n.png`, `_e.png` |

- Gate: warm cracked-stone pillars, dark timber lintel + shingle cap, open transparent passage, one navy banner with small heraldic red cross (heraldry fix 2026-12-27), two hanging amber lanterns, moss/iron bands. No ground, no shadow.
- Pole: wooden pole + crossbar, gold finial, one faded navy banner with small heraldic red cross, gold trim and frayed swallowtail (heraldry fix 2026-12-27), rope/iron bands, stacked-stone base. No ground, no shadow.
- Both: 2:1 dimetric iso, neutral midday upper-left light, deep blue-green right/underside shade, generated on solid magenta `#FF00FF` (key recorded in manifest, variant `day`).

## Pipeline
1. `media.image_gen` (sources in `raw/`, sha256 in manifest).
2. Pixfix combined cut: `pixfix --no-config process in.png out.png --chroma-key FF00FF --chroma-tolerance 0.25 --no-quantize --grid-size 2 --overwrite`.
3. Despill/choke: 2-pass choke of magenta-tinted edge px + 2px edge-band despill, stray components <64px removed (gate 18px, pole 4px), trimmed, binary alpha.
4. Normal: `spritefusion-sprite-normals` defaults (OpenGL), same size/alpha as albedo.
5. Emissive: black base with sprite alpha; gate lantern glass only (1,451 warm px in the two lantern boxes), pole pure black (no lantern).

## Validation
- Alpha values `[0, 255]` on albedo, `_n`, `_e` for both; `_n`/`_e` sizes match albedo.
- Magenta fringe edge px (m>60): **0 / 0**. Interior magenta px (m>120): **0 / 0**.
- Normal mean RGB over opaque ≈ [128, 127, 246] (flat-facing baseline, sane).
- Preview `preview_gate_pole.png` inspected on dark + light: clean edges, no magenta halo, gate passage fully transparent, banners navy/gold readable on both backgrounds.

## Notes / caveats
- Gate stone reads warm/golden under the upper-left light — within West warm-stone look, but QC may judge it slightly sunset-leaning vs neutral midday.
- Pole crossbar extends empty to the left of the pole (banner hangs on the right side only) — usable as-is, flagging for QC.
- Manifest is `manifest_gate_pole.json` (batch10 dir is shared with parallel batches; merge into the batch manifest at integration).
- Script: `process_gate_pole.py` (despill/choke, emissive, manifest, preview; pivot for gate corrected to footprint centre in manifest).
