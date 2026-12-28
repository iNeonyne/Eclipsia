# Eclipsia Ch1 HD — Independent Re-QC Report V2 (strict)

Reviewer: independent QC (not a maker). Date: 2026-12-26.
Scope: maker-a/b/d fixed props (15 incl. new fence 03b/03c), maker-c-v2 tiles (18),
maker-e-v2 VFX (6) = **39 assets**, re-checked against every FAIL/fix item in
`QC-REPORT.md`, approved refs `ch1-final-10-v2/01_sanctuary_shrine.png`,
`02_briarford_house.png`, `03_ancient_tree.png`, dark + light + small (25%),
seams/joins composited independently at declared pitch, canon colour rules,
telegraph exactness measured per frame, scale standard **PPU 128, Elyra 192px = 1.5u**.
Contact sheet: `QC-CONTACT-SHEET-V2.png` (refs + props at QC declared heights with
Elyra 1.5u bar, tiles dark/light, VFX peaks dark/light/25%, fence-join and
boss-spill evidence panels). No assets/Unity edited; only this report + sheet written.

## Headline verdict

**PASS 30 / 39. FAIL 9 / 39.** (Was 9/31 in QC-REPORT.md.)

- **Props: 13/15 PASS.** All canon/clipping fixes verified: padding restored,
  gate arch open, purple crystals gone from pool + rubble. Two FAILs remain:
  gate pivot metadata is wrong (art is fine), and the new tileable fence 03b
  does not join at its declared pitch — the maker's own join proof shows the gaps.
- **Tiles: 15/18 PASS.** The flat/neon family failure is genuinely fixed:
  muted HD materials, no gold motif, no crystal glyphs, no seam lines in 3×3,
  transitions exist. FAIL: both terrace blocks (smooth 3D-render look, grass top
  does not match the grass tile) and one straight-edged transition.
- **VFX: 2/6 PASS.** Hit spark and the unchanged telegraph circle pass.
  Dawnbrand/dualblade are white crystal now but read as a feather crescent and
  a symmetric X/butterfly, not iso sweeps; heal vanishes on light; boss cone
  edge is exact but the corruption body spills outside it in active/dissipate
  frames — a telegraph-exactness fail, still the most dangerous asset.

PASS = final-candidate for Neonyne verdict, **not final, not integration-ready**
until the systemic items below are closed.

## Systemic issues (still open)

1. **Scale table still does not exist in metadata.** PPU 128 / Elyra 1.5u is now
   adopted by maker-c-v2 (tile = 2.0×1.0u) and maker-e-v2 (radii in ground units),
   and maker-a declares gate 4.0u / banner 2.6u / column 3.0u. But maker-b/d
   metadata still declares canvas heights (wagon/crystal/dead-tree/stall/well
   4.0u, bush 3.0u, rubble 2.5u, fence 2.75u) while the QC-declared heights
   (3.2/2.4/3.6/3.2/2.8/1.6/1.4/≈1.1u) live only in notes or in QC-REPORT.md.
   Two different heights per prop in writing = integrator will pick the wrong one.
   Fix once, centrally: one scale table (prop → declared height, import scale,
   re-derived pivot), and delete/rename the canvas-height fields so only one
   number survives. I PASS art marked `*` below on that condition, as in V1.
2. **"Footprint centre" pivots are actually south-anchor points.** Measured
   pivots sit at the front/south tip of each base (gate x=0.685, fence x=0.21,
   stall x=0.377), not the footprint centre QC-REPORT.md asked for. A consistent
   south-anchor convention is workable for foot-Y sorting **if declared as such**;
   labelled "footprint centre" it will misplace every asymmetric prop. Rename the
   convention in metadata, and add footprint size / collision box per prop —
   still declared by **none** of A/B/D.
3. **Filter mismatch:** props/tiles are hard-alpha point-filter art (0 semi-alpha
   px everywhere, verified); VFX are bilinear with 4k–99k semi-alpha px/frame.
   At PPU 128 with non-integer import scales the VFX will fringe differently from
   the props. Decide one filtering rule before integration and re-export the loser.
4. **Tile grain is finer/photographic vs prop clusters.** Tiles now match the
   props in palette/value, but grass/dirt/corruption texture grain is much finer
   than the chunky cluster detail of tree/bush/house. Acceptable as background
   (narrower value/saturation — verified: grass luma 66, dirt 55, corruption 26–28)
   except marble plaza (luma 174–177, brightest ground in the set): Elyra's white
   hair/crystal will need her dark outline to hold on it. Check in-engine, not here.

## Per-asset verdicts

### Maker A — marble set
| Asset | Verdict | Reason / exact fix |
|---|---|---|
| 04_marble_gate | **FAIL (metadata only)** | Art fix verified: centre banner removed, arch opening fully transparent/passable, 16px padding all round (bbox 16,22–369,522 in 385×544), 0 semi-alpha, reads dark/light/small, family match with shrine. FAIL: `pivot_foot` (0.6847, 0.0404) / footprint centre (263.6, 483.1) is the right-pillar south tip, not the footprint centre — placing/sorting by it offsets the gate ~0.55u east of its opening. Exact fix: re-measure footprint diamond centre (between pillar bases, north of the south tip), update pivot, declare footprint size + passable opening width. No re-art. |
| 05_navy_banner_red_cross | **PASS final-candidate** | Padding fix verified (16px margins, 205×544), canon perfect (navy/red cross/gold trim), declared 2.6u in metadata, dark/light/small read. |
| 06_marble_column | **PASS final-candidate** | Padding fix verified (16px margins, 204×544), capital/fluting/ivy match shrine, declared 3.0u landmark in metadata. Scatter use still wants a broken/short variant (not a fail). |

### Maker B — battlefield set
| Asset | Verdict | Reason / exact fix |
|---|---|---|
| war_wagon | **PASS final-candidate*** | Unchanged V1 pass; dark-on-dark holds, reads at 25%. *Declared height ≈3.2u not in metadata (canvas 4.0u) — scale table. |
| corruption_pool_thorns | **PASS final-candidate** | Canon fix verified at native size on light: **no faceted purple crystals remain** — cracked dark rock, organic thorn tendrils, purple pool only. 16px padding, ground-decal sorting + hazard ellipse declared. Minor: pool violet is far more saturated than the near-black corruption tile; desaturate ~20% toward tile value when integrated so hazard and ground corruption read as one material. |
| white_crystal_cluster | **PASS final-candidate*** | White-only crystal ✓, dark/light read ✓. *Declare ≈2.4u (metadata canvas 4.0u = tree height). |
| dead_tree_grave_set | **PASS final-candidate*** | Unchanged V1 pass, pairs with ancient tree. *Declare ≈3.6u. Margins only 3px — acceptable, do not re-crop tighter. |

### Maker D — Briarford set
| Asset | Verdict | Reason / exact fix |
|---|---|---|
| 01_briarford_signpost | **PASS final-candidate*** | Unchanged V1 pass, navy/red-cross pennant ✓. *≈2.2u is in notes only; manifest height field still 3.5u. |
| 02_briarford_market_stall | **PASS final-candidate*** | Unchanged V1 pass. Minor V1 note still open: red cross on cream valance dilutes navy-banner heraldry — recolour to navy or remove. *Declare ≈3.2u. |
| 03_briarford_fence_segment | **PASS final-candidate** (decorative only) | Padding fix verified (16–19px margins, post no longer clipped). Correctly relabelled decorative picket-tail segment; do not use for runs (see 03b). Declared ≈1.1u in notes; manifest height field 2.75u must be replaced by scale table. |
| 03b_briarford_fence_tileable | **FAIL** | Does not tile. Composited independently at declared pitch (182,−38)px, dark and light: posts do **not** overlap, rails end cut in mid-air with visible gaps before the next post, rose vines are clipped into vertical strips, and the right joint post has no base stones/grass (alpha below y≈292 exists only under the left post) so it floats. The maker's `fence_join_preview_dark_light.png` shows the same gaps on light. Exact fix: re-author as a true run segment — joint post cloned complete with base, rails continuous to the joint post face, vine/grass not cut at the join, pitch = measured post-to-post vector (posts in the current art are ~210px apart, not 182), then prove with a 3-segment light-bg composite with no gaps/clip strips. Also supply the mirrored (NW-run) version or declare mirroring. |
| 03c_briarford_fence_end_post | **PASS final-candidate** | Post at correct fence scale, rail stubs + base stones/grass, 16px padding. Note: caps one end only — mirror in engine for the other end; declare that in manifest. |
| 04_briar_bush_grass_tuft | **PASS final-candidate*** | Unchanged V1 pass; foliage language matches ancient tree. Still a large bush, not a tuft — rename/declare ≈1.6u; true low tuft variant still missing. |
| 05_battlefield_rubble_pile | **PASS final-candidate*** | Canon fix verified: faceted purple crystal painted out, **0 saturated-purple px** in file, mossy stone in its place, no clone seam visible at native size. *Declare ≈1.4u (manifest 2.5u). |
| 06_briarford_well | **PASS final-candidate*** | Unchanged V1 pass, iso footprint clean. *Declare ≈2.8u (manifest 4.0u). |

### Maker C v2 — tiles (15 PASS / 3 FAIL)
Family failure fixed: 4.6k–26k colours/tile (was 65–705), 0 semi-alpha everywhere
(stairs fringe gone), 256×128 diamonds at PPU 128 = 2.0×1.0u (size ambiguity resolved),
3×3 repeats show **no seam lines/gaps** in any material; a/b variants are genuinely
different crops and the a/b mix breaks motif repetition. Background values are now
narrower than props (see systemic #4 for marble).

| Asset | Verdict | Reason / exact fix |
|---|---|---|
| tile_grass_a / _b | **PASS final-candidate** | Muted olive clusters, luma 66/sat 0.52 (neon gone), repeat clean, sits under tree/shrine in mixed preview without out-shouting them. Grain finer than prop foliage — monitor in-engine. |
| tile_stone_road_a / _b | **PASS final-candidate** | Irregular warm cracked flagstones, dark mortar, moss joints — checkerboard gone. Slab motif repeats in pure-a 3×3; a/b mix (70/30) required, as maker states. |
| tile_marble_plaza_a / _b | **PASS final-candidate** | Gold-diamond motif gone, subtle veins/cracks, slab bevel reads. Brightest ground (luma ~175): acceptable for shrine plaza, but verify Elyra (white hair/crystal) contrast on it in-engine; tone down ~10% if she washes out. |
| tile_dirt_a / _b | **PASS final-candidate** | Clodded brown dirt, embedded stones, luma 55; repeat clean, battlefield-appropriate. |
| tile_corruption_a / _b | **PASS final-candidate** | Near-black cracked earth (luma 26–28), violet veins/pools, **no crystal shapes/glyphs** ✓ canon. Pool dots repeat visibly in pure-a; a/b mix mandatory. |
| tile_terrace_cliff | **FAIL** | Style-family break remains here: smooth photographic/3D-render cube, grass top is a different smoother/brighter green than tile_grass (adjacent grass tiles will not match), brown cliff face vs grey prop stone, hard straight top edges with no overhang/ivy break. Also south-corner piece only. Exact fix: re-author top from the actual grass tile texture and cliff face in prop stone language (grey, clustered, ivy/roots breaking the top edge), or drop terrace pieces from Ch1 scope until level design proves the height-band need. |
| tile_terrace_stairs | **FAIL** | Same family break, plus stairs are beige stone matching neither marble plaza nor shrine steps, grass lip overhangs the top step, bottom step lands on a rock wedge so the walkable line is unclear. Exact fix: as cliff, plus stair treads in marble-plaza material, top step flush with terrace top, bottom step flush with ground tile; prove adjacency in a mixed composite (current mixed preview floats both terrace pieces isolated — adjacency unproven). |
| tile_transition_dirt_corruption | **PASS final-candidate** | Ragged boundary + dark fringe, materials match parents. |
| tile_transition_grass_corruption | **PASS final-candidate** | Ragged corruption creep into grass, canon-clean. |
| tile_transition_grass_dirt | **FAIL** | Boundary is a straight diagonal half/half split — in a run this draws a ruler-straight grass/dirt line, exactly the hard diamond cut transitions exist to prevent. Exact fix: ragged boundary like grass_corruption (grass tufts invading dirt, dirt patches in grass), keep parent textures/values. |
| tile_transition_grass_stone | **PASS final-candidate** | Straight-ish edge is correct for a paved road border; slabs cut cleanly. |
| tile_transition_marble_grass | **PASS final-candidate** | Broken/ruined marble edge into grass reads intentional beside shrine. |
| tile_transition_stone_dirt | **PASS final-candidate** | Road-edge read correct; dirt side matches tile_dirt. |

Known limits accepted (not fails): transitions cover one boundary axis (mirror/flip
for others), no corner transitions yet — level design must not promise corners
until they exist.

### Maker E v2 — VFX (2 PASS / 6)
Scale standard fixed (PPU 128, radii in ground units vs Elyra 1.5u) and white-crystal
canon mostly fixed. Remaining failures are shape/read failures, not colour failures.

| Asset | Verdict | Reason / exact fix |
|---|---|---|
| vfx_enemy_telegraph_circle | **PASS final-candidate** | Kept pixel-identical to V1 pass (sheet sha256 verified equal), outer bbox (15,24)–(274,153) identical in all 8 frames, radius re-declared 1.02u at PPU 128, hatch/ticks + shrinking ring + lock frame. Template for telegraph exactness. |
| vfx_hit_spark | **PASS final-candidate** | Radial white/gold splinter burst from clear contact centre, no cross silhouette, no ring, reads dark/light/25%. Peak bbox 279×240px ≈ 2.2u Ø vs declared 2.34u — close enough for a contact effect. |
| vfx_dawnbrand_arc | **FAIL** | White crystal now ✓, but shape is still a vertical feather/scale **crescent moon**, not an iso-tilted sweep: peak bbox 353×330px = 2.76×2.58u tower beside 1.5u Elyra, no ground-plane read, f2–f3 wedge reveal shows a clipped chunk. Exact fix: re-author in the ground plane — shard arc swept across an iso ellipse sector (like boss cone geometry but player-white), height ≤ ~1.2u above ground, reach 2.0u from pivot, reveal following the sweep direction. Do not reuse the crescent silhouette. |
| vfx_dualblade_basic | **FAIL** | Reads as a symmetric **X / butterfly wings**, not two staggered slashes: both ribbons present at full size together at peak (348×337px ≈ 2.7u tall), second slash greys out f4–f7 instead of reading as a fresh cut, thin feather detail vanishes at 25% leaving an X mark. Exact fix: two sequential arc slashes offset in time and angle (second starts as first fades, neither forms a symmetric X with the other), broader shard ribbons with dark outline, total height ≤ ~1.8u. |
| vfx_sanctuary_heal | **FAIL** | On light bg the motes nearly vanish (only faint outlines), at 25% only the ring survives; ring is a clean drawn gold ellipse (UI-like, less painterly than every prop), no volumetric column (faint brown smudge), ring Ø 2.82u is huge vs Elyra. Exact fix: larger dark-edged white crystal motes/shards readable on marble plaza, ring re-drawn in shrine gold/marble language with broken/segmented edge, ring radius ≤ ~0.9u unless design wants a sanctuary-wide zone (then declare it a zone, not a character heal). Loop wrap itself is fine. |
| vfx_boss_sweep | **FAIL — most dangerous** | Red cone geometry itself is exact: red bbox (108,54)–(523,394) identical in all 12 frames, hatch + growing inner cone + lock ✓. FAIL on exactness of the whole read: corruption body **spills outside the red cone** — measured purple px outside the cone bbox: f7 = 2, f8 (active) = 136, f9 = 1,255, f10 = 3,828, f11 = 6,996 — and visually bursts past the NE arc, telling the player the danger area is bigger/different than the telegraph. Corruption also sits only in the cone's northern half (no sweep across the 110°), and the full-size red cone lingers faded through dissipate f9–f11 after damage ends. Exact fix: mask/clip corruption strictly inside the cone polygon in every frame (0 px outside), animate it sweeping across the full cone during active frames, and remove/shrink the red cone the frame damage ends. Re-verify with per-frame outside-cone pixel count = 0. |

## What to do next (priority order)

1. Coordinator: write the one scale table (declared heights above + import scales
   + pivot convention renamed south-anchor + footprint/collision per prop) and
   purge canvas-height fields from maker-b/d metadata. Blocks integration of
   even the PASS props.
2. Quick fixes: gate pivot re-measure (metadata only); fence 03b re-author with
   honest join proof; transition_grass_dirt ragged boundary; stall valance cross.
3. VFX re-author dawnbrand/dualblade/heal shapes (ground-plane, smaller vs Elyra,
   light-bg read); boss sweep clip-to-cone + sweep animation. Telegraph circle
   and hit spark are done — do not touch.
4. Terrace cliff/stairs: re-author in tile/prop materials with adjacency proof,
   or cut from Ch1 scope.
5. Re-QC FAILs only, then Neonyne verdict on the PASS set before Final Assets
   Space / integration. Nothing here is final yet.

## Measurements appendix
Props: margins 16px+ on all fixed A/D assets (pool 15–16px), 0 semi-alpha, 11k–49k
colours; rubble saturated-purple px = 0; pool purple is pool/thorn only, no facets.
Gate bbox (16,22)–(369,522)/385×544, pivot (0.6847,0.0404). Fence 03b 332×352,
join composited at (182,−38)px: gaps + clipped vines + floating joint post.
Tiles: 256×128 (terrace 256×240), 0 semi-alpha, luma corruption 26–28 / dirt 55 /
grass 66 / stone 110–112 / marble 174–177; 3×3 repeats seam-free.
VFX: telegraph bbox constant all frames + sheet hash identical to maker-e;
boss red bbox constant all 12 frames, purple outside cone f7=2/f8=136/f9=1,255/
f10=3,828/f11=6,996 px; dawnbrand peak 353×330px, dualblade peak 348×337px,
hit-spark peak 279×240px, heal ring Ø≈357px (Elyra = 192px at PPU 128).
