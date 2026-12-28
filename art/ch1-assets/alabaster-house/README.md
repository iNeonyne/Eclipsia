# Alabaster-style house — game assets (candidate)

Converted 2026-12-27 from concept
`workspace/imagine_media/media-generation-alabaster-dawn-inspired-detail-0-191ca15a-26b6-44e5-a5c7-7070654d9ca5.webp`
(1600×1600, white background). Style direction only — no Alabaster Dawn asset copied.

## Files
- `west_house_alabaster.png` — main building, transparent, grass base/path + chimney smoke removed, 1282×1166, pivot bottom-centre [641, 1165]
- `west_house_alabaster_n.png` — normal map (spritefusion-sprite-normals defaults, OpenGL; import sRGB off), same size/alpha
- `west_house_alabaster_e.png` — emissive mask (window panes + lantern), same size/alpha, black elsewhere
- `west_house_alabaster_with_ground.png` — reference variant keeping the grass base (not for placement; no baked ground rule)
- `parts/` — 12 modular overlay crops: roof, chimney, wall_body, door,
  window_left/front/side/dormer, banner, lantern, flower_box_front, steps
- `manifest.json` — sizes, offsets (source + main), pivot, hashes, validation
- `preview_dark.png` / `preview_light.png` / `preview_saturated.png` /
  `preview_emissive_night.png` / `preview_parts.png`
- `process_alabaster_house.py` — reproducible conversion (raw/ holds source PNG + pixfix outputs)

## Route
pixfix chroma-key `FFFFFF` tolerance 0.25, grid 2, no quantize (source bg was
white — a poor key for whitewash, so enclosed transparent holes were filled
back from source to protect walls), near-white fringe choke + despill, trim,
binary alpha. Smoke keyed out with the white background.

## Honest limits
- Status: **candidate**, not integrated in game, no in-engine capture yet.
- Parts are polygon/rect **overlay crops** from the same cut: behind-part
  pixels are not inpainted, so they swap/overlay at manifest offsets but are
  not clean recomposable layers. `wall_body` = building minus roof/chimney.
- 44 near-white edge px remain (stone/chimney highlights at the silhouette);
  no white halo visible on dark/light previews.
- Emissive is pane highlights + lantern only; side/gable windows are
  shuttered/dark in the source and stay dark.
- Small grass/flower remnants remain at the foundation line (planting, not a ground patch).
- One navy banner with small red cross, as generated (banner law OK).
