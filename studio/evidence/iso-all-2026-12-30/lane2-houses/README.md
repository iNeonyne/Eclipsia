# Lane 2 — Houses / Landmarks (8 roles) — CANDIDATE

Candidate only. Final art 0, Gate 1A 0/18, user verdict / device NOT RUN.
No commit/push/spend, no raw Cainos fed or included, no self-QC score
(independent QC + user look verdict owed).

Method: image-generation only for new art (old QC74 cottage / QC76 inn+smithy /
QC78 sanctuary used as style references). Scripts (`make.py`) cleanup only:
magenta key, sheet split, crop, downscale, mute/quantize, binary alpha,
warm `#4F2913` edge outline, slab integration cut, night palette grade
(cool grade + warm windows/lanterns/forge/candles re-lit), anchors, proofs.
Locks aimed: 2:1 iso, Cainos muted, roof ~55–65% grey countable shingles,
stone plinth/ground + timber/plaster upper, SE lit / SW darker, context-first
Watabou plots (door/path/elevation in `anchors.json`), footprint collision,
Y-sort bottom vertex, occlusion-fade compatible (roof layer split owed at
integration), day/night static lights, moving parts parked with anchors
reserved (smoke/sign/laundry/banner/flames/gate doors — none baked animated).

## Per role

1. **Cottage** — `cottage_a.png` 272×275 (keep, old QC74 base, door SE),
   `cottage_b.png` 272×275 (keep QC76 derived, door SW). Footprint 4×3 / 3×4.
   Plot: Market Green lane, garden east.
2. **Two-storey house** — `two_storey_a.png` 291×300, `two_storey_b.png`
   290×300 (NEW image-gen, both ridge orientations, door SE / SW, no sign/awning
   so it reads distinct from the inn). Footprint 4×3 / 3×4. Plot: Market Green
   north row. Honest note: reads as tall 1.5–2 storey (two window levels on
   gable, stone only as plinth) — QC may ask for a stronger stone ground floor.
3. **Inn — Alba's Hearth** — `inn_a.png` 326×330 (keep QC76, door SE),
   `inn_b.png` 323×330 (NEW image-gen, gable SE / door SW, awning+blank sign+
   lantern). Footprint 5×4 / 4×5, E1 terrace NE of Market Green, sign to square.
   First sheet attempt returned inn in orientation A again — rejected, regenerated.
4. **Smithy** — `smithy_a.png` 297×300 (keep QC76, forge arch SE),
   `smithy_b.png` 293×300 (NEW image-gen, forge arch on SE gable, tools/barrels
   SW wall). Footprint 4×4. Plot: ford lane west, forge frontage to lane.
5. **Sanctuary (Dawnbrand)** — `sanctuary.png` 320×285 (keep QC78 art,
   integration cut: diorama slab side walls erased flush with the paving
   diamond's lower 2:1 edges; steps/rubble below the edge removed so terrain
   terrace + stairs provide the E1 transition). Footprint 5×5, E1.
6. **Resonance gate** — `resonance_gate.png` 320×275 (keep QC78 art, same
   slab-cut integration, paving flush with terrace top, path through S–N).
   Footprint 5×5, E1 threshold.
7. **Banner shrine** — `banner_shrine.png` 253×270 (NEW image-gen remake of
   QC72 FAIL: no paved slab/plinth — pillar feet, stone lanterns, candle altar,
   purple star banner on pole, threshold stones only). Footprint 3×3, E0
   Market Green edge. First sheet attempt still had a slab — rejected, regenerated.
8. **Ford gate** — `ford_gate.png` 305×250 (NEW image-gen remake of QC72 FAIL:
   stone piers + caps, timber lintel, 3 lanterns, open gate doors, dry-stone
   wing walls stepping down, cobble threshold through the opening, no water/
   ground slab). Footprint 4×3, west ford entry, lane crosses W–E.

Every sprite has a `*_night.png` lit-window/lantern variant (24 sprites total).

## Files
- `sprites/` 12 day + 12 night PNGs, binary alpha.
- `anchors.json` per sprite: role, ridge, source, size, footprint tiles,
  door/sign/lantern/chimney/windows (normalized), elevation, Watabou plot,
  collision, Y-sort origin, occlusion-fade note, static lights,
  moving anchors reserved.
- `proof_day_1280x720.png` / `proof_night_1280x720.png` — all 12 sprites
  numbered by role in a Briarford strip (river/ford west, lane, E1 terraces,
  Market Green), Elyra scale at ford gate; night = lit windows + static pools.
- `raw/` image-gen originals (incl. rejected sheet quadrants noted above).
- `make.py` reproducible cleanup/proof script.

Owed: independent QC, user look verdict, device/FPS/touch, in-engine
integration (collision/Y-sort/occlusion roof split, Laigter normals near
lamps), two-storey stone-ground-floor check.

## QC fix pass (2026-12-30, vs QC-lane1-2 lane2 78/style80 PASS-candidate conditionals)
Candidate only. Final art 0, Gate 1A 0/18, user verdict/device/integration NOT RUN, no self-QC, no commit/push/spend.
Art image-gen only (`raw/fix1/` sheets); `fix_qc.py` cleanup/proof/anchors only. Pre-fix sprites/proofs in `sprites/variant-pre-fix/`.
- Sanctuary + resonance_gate TRUE slab-cut regen image-gen: no ground diamond, no paving platform/side walls/below-edge steps; post footings + altar plinth + threshold stones only, resonance opening clear. Night variants re-graded. Sanctuary now 320x351 (taller roof than pre-fix — QC to judge scale), resonance 320x264.
- two_storey_a/b regen image-gen: coursed stone ground floor + timber sill + plaster upper, distinct from cottage/inn; doors SE (A) / SW (B) kept.
- Anchors per-sprite: south-corner anchor, collision_polygons_rel_anchor_px; ford/resonance piers blocked + centre through-path WALKABLE; sanctuary altar/footings blocked, floor walkable around; houses wall diamond (roof overhang excluded), door threshold walkable.
- Near-black warm-brown cleanup: banner_shrine 518px (matches QC count), ford_gate 253px, sanctuary/resonance/two-storey 0px <20 RGB after regen.
- Proof redone: Briarford fragment, ford water west, bent lane + door paths, E1 terrace (sanctuary/resonance flush on it, steps to lane), Elyra AT cottage door, inn door and in resonance through-path, graded at night; no checkerboard/catalogue rows, warm-brown contact shadows. Proof ground is script backdrop only, not lane1 terrain integration.
- Still owed: banner pole gap, ford threshold spill vs footprint, SW wall value depth, roof-layer occlusion split, inn blank sign decision, independent re-QC + user verdict.
