# Optimized asset production (2026-12-26)

Goal: same quality, less agent time/tokens and less texture memory.
Measured baseline: 141 candidate assets in 10 parallel maker batches,
each batch re-deriving palette/QC/manifest format by hand.

## The pipeline (one command, not per-batch judgement)

```
python3 Tools/asset_pipeline.py all     # registry + QC + lossless optimize + report
python3 Tools/asset_pipeline.py check NEW.png   # before making: duplicate?
python3 Tools/asset_pipeline.py qc      # QC only
```

- **Registry first** (`Docs/asset-registry.json`): every asset with hash,
  perceptual hash, size in world units @256 PPU, palette-semantics ratios,
  padding. Makers run `check` before generating — exact/near duplicates
  (dhash ≤24/256) are reused or made as declared variants, never remade
  by accident. This is the improver team's single-source registry proposal,
  implemented for the city/world pack; extend `--root` per pack.
- **Automated QC**: hard alpha, magenta fringe, purple=corruption only,
  red/navy sparsity, padding waste, oversize files. Agents judge style;
  scripts judge pixels. QC output: `Docs/ASSET-PIPELINE-REPORT.md`.
- **Lossless optimize**: trim transparent border (pivot compensation
  recorded in the optimized manifest) + oxipng. Pixel-identical content,
  verified per file. Originals untouched; optimized copies in
  `~/workspace/your_files/city-world-assets-optimized/`.

## Making rules that save the most

1. **Pilot 3, then batch.** New family = 3 genuinely different pilots,
   consistency check, then batch the winner's construction. Never batch
   14 unproven assets (the rejected final-10 lesson).
2. **Batch by family, one maker per family.** Houses with houses, stalls
   with stalls: shared palette ramps, roof/wall modules, sign icons.
   Variants = recolour/weathering/size of a proven base (cheap), not new
   drawings (expensive). Registry near-duplicate pairs show where this
   already worked.
3. **Shared modules before hero props.** Roof segments, windows, doors,
   stairs, fences are made once and reused across buildings; a new house
   is assembly + silhouette, not a blank canvas.
4. **Declared size tier up front** (S 0.3–0.6u / M 0.8–1.5u / L 2–3u /
   XL 4–6u @256 PPU). Canvas = tier size, so no giant canvas with 40%
   transparent padding to trim later, and nothing ships same-size.
5. **Contact sheet per family only**, one overview per pack. Sheets are
   for consistency judgement, not per-asset proof.
6. **Manifest from the tool, not by hand.** Makers write name + one-line
   description; dimensions/pivot/QC/hashes are generated. Hand-written
   manifests drift (stale tileset sheet, 4/14 cells wrong — 2026-12-26).
7. **Evidence pack = report + registry + contact sheet.** One command
   produces all three; reviewer reads the report, spot-checks the sheet.

## What not to optimize

- No blind upscale of 48/128 legacy art to 256 (re-author; scaffold only).
- No lossy quantization of candidate/final art to save MB — texture budget
  is managed by trim + atlasing in Unity, not by degrading source pixels.
- No skipping independent QC/playtest for final promotion; automation
  removes measuring, not judgement.

## Next steps

- Point `--root` at `Assets/Resources/Production` once the 256 re-author
  batches land; same registry covers in-game art.
- Unity side: SpriteAtlas per family (city/interior/world/tiles) so the
  trimmed sprites batch into few draw calls; verify sorting after trim
  using recorded pivot compensation.
- oxipng `-o 2` on full-size sources is slow; run optimize once per pack
  at integration time, not per asset during making.

## Measured on the 141-asset city/world pack (2026-12-26)

- Registry + QC: **6.5 s** for 141 assets (parallel scan, numpy palette
  checks). Duplicate check against registry: **~1 s**.
- QC: **0 fails, 15 warnings** — 14 world-nature assets carry 0.16–0.56%
  vivid-purple shadow pixels (candidate fix: desaturate shadows), 1
  corruption-spikes variant reads 13% vivid navy. No semi-alpha, no
  magenta fringe, no exact duplicates, 40 near-duplicate pairs = the
  declared variants (dedupe check correctly identifies them).
- Lossless file optimization: 47.4 MB → 47.0 MB (**1%**). Honest verdict:
  painterly 256 PPU sources are already near-incompressible and padding
  is minimal, so PNG squeezing is **not** where the win is. The win is
  registry/dedupe/automated QC (agent time) and, in Unity, atlasing +
  ASTC compression (GPU memory). Run `all` once at integration, `qc`/
  `check` during making. oxipng is opt-in (`ASSET_OXIPNG=1`): ~2 s/file
  for ~2% — not worth it per batch.
