# Maker D — Briarford / West village props (HD detailed pixel, final-candidate)

Concept-first, style-matched to approved ch1-final-10-v2 shrine/house/tree.
2 concept sheets in `concepts/`, extracted transparent PNGs, nearest-neighbour.
No characters, no placeholder, no Unity edits. Pending Neonyne verdict;
not integrated, not in Final Assets Space yet.

Import: PPU 128, point filter, no compression, pivot bottom-centre (0.5, 0).
World height = px height / 128 (see manifest). Integrator may scale per-prop
in scene if a smaller village scale is wanted — pixel heights are proportional
to each other (stall/well tallest at 512).

| # | File | Size px | World H (u @PPU128) |
|---|---|---|---|
| 1 | 01_briarford_signpost.png | 214x448 | 3.5 |
| 2 | 02_briarford_market_stall.png | 435x512 | 4.0 |
| 3 | 03_briarford_fence_segment.png | 336x320 | 2.5 |
| 4 | 04_briar_bush_grass_tuft.png | 370x384 | 3.0 |
| 5 | 05_battlefield_rubble_pile.png | 443x320 | 2.5 |
| 6 | 06_briarford_well.png | 377x512 | 4.0 |

Preview (dark + light): maker-d-preview-dark-light.png
Metadata: maker-d_manifest.json · Extraction: extract_maker_d.py

Canon: navy/red-cross accents sparing (signpost pennant, stall valance);
purple only as tiny corruption shard in rubble; no crystals otherwise
(white-only rule untouched). Well chosen over standalone barrel/crate set —
barrel + crates are already in the market stall.

## QC fix 2026-12-26
- 03 fence segment: +16px padding (was 0px left/clipped); decorative picket-tail segment.
- NEW 03b_briarford_fence_tileable.png: run segment, joint post at join pitch (182,-38)px;
  tile copies by that pitch, joint posts overlap exactly, rails continuous.
- NEW 03c_briarford_fence_end_post.png: end-cap post, rails cut flush.
- Join proof: fence_join_preview_dark_light.png (3 segments, dark+light).
- 05 rubble: faceted purple crystal painted out to mossy grey stone (no purple crystal).
- Preview/manifest regenerated incl. 03b/03c, measured pivots/bboxes.
- Do not re-run extract_maker_d.py without re-applying this fix.
