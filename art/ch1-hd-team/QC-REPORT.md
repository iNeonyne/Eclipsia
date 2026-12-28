# Eclipsia Ch1 HD Team — Independent QC Report

Reviewer: independent QC (not a maker). Date: 2026-12-26.
Scope: maker-a (3), maker-b (4), maker-c (12 tiles), maker-d (6), maker-e (6 VFX sets)
= **31 assets**, viewed individually + maker previews, dark/light, small (50%/25%),
against approved `ch1-final-10-v2/01_sanctuary_shrine.png`, `02_briarford_house.png`,
`03_ancient_tree.png`, per `eclipsia_game_dev` skill + `chapter1-assets/QC-RUBRIC.md`.
Contact sheet: `QC-CONTACT-SHEET.png` (all 31 + 3 approved refs, dark panel + light panel,
props at common 0.5× scale, Elyra 1.5u scale bar). No assets/Unity edited.

## Headline verdict

**Props (A/B/D): the HD detailed-pixel family is genuinely matched** — same painterly
cluster density, warm light from above/front-left, ivy, stone/wood rendering as the
approved shrine/house/tree. This is not the rejected flat set. **8 of 13 props PASS**
as final-candidates; 5 FAIL on fixable canon/clipping grounds (below).

**Tiles (C) and VFX (E): FAIL as a family.** They are flat procedural/vector-style
work sitting next to HD detailed props — exactly the style-family break rubric §9.10
calls the most common Ch1 failure. Only the red telegraph circle passes. Neonyne
rejected the previous set as way too bad and asked for detailed pixel; shipping
neon-flat tiles + thin crescent VFX under these props would repeat that rejection.

**Score: PASS 9 / 31. FAIL 22 / 31.**

## Systemic issues (apply before per-asset verdicts)

1. **PPU/scale standard conflict — coordinator decision needed.** Rubric/skill say
   one PPU 48, Elyra 48×72px = 1.5u. The approved HD family is 512px tall at
   metadata PPU 128 = 4.0u. Both cannot hold: at PPU 48 the house is 10.7u tall;
   at PPU 128 a 72px Elyra is 0.56u (knee-high to the well). The HD approval
   implicitly supersedes the rubric's pixel-density rules (props measure
   14k–50k colours, 0 semi-alpha — painterly HD, not ≤64-colour sprites; that is
   the approved look, so I do **not** fail props for colour count). But the
   standard must be written down: **adopt PPU 128 HD, Elyra re-authored ≈192px
   tall (1.5u)**, update rubric §2/§6/§7, or every future asset re-litigates this.
   Tiles (256px diamond) and VFX (PPU 48 metadata) currently declare a third and
   fourth density — VFX radii in units (Dawnbrand 2.46u, boss sweep 3.88u) are
   enormous next to a 1.5u Elyra.
2. **Canvas-height normalisation, not world scale.** Almost every prop is exported
   512px/4.0u regardless of what it is: banner pole = house height, signpost 3.5u,
   fence 2.5u (taller than Elyra), bush 3.0u, well 4.0u, crystal cluster 4.0u
   (ancient-tree height). Maker-a metadata even says "integrator may scale
   per-prop (e.g. banner ~0.75x)". Per-prop non-integer scaling = per-prop pixel
   density = style-family break at runtime. Fix once, centrally: a declared
   relative world-height table (suggested in verdicts), re-export or import-scale
   from that table only, pivot re-derived after scaling. I PASS art where this is
   the only issue, but **no prop is integration-ready until the table exists**.
3. **Pivot metadata is nominal, not measured.** Every prop declares pivot
   (0.5, 0.02) or (0.5, 0.0) regardless of footprint; alpha bboxes bottom out
   3–6px above canvas bottom, and asymmetric bases (gate, wagon, fence, rubble)
   do not have their footprint centre at x=0.5. Footprint size/collision box is
   declared by **none** of A/B/D (rubric §7 requires it). Sorting by foot-Y will
   be wrong for gate/wagon/fence until footprint centre + size are measured per prop.
4. **Canon colour scan (props):** white crystal ✓ (cluster, shrine ref), red cross
   on navy ✓ (banner, gate banner, signpost pennant), purple = corruption ✓ except
   **purple crystal shapes** in corruption pool + rubble (rubric §9.1 hard fail:
   crystal silhouette must be white-only; corruption must be cracked/organic,
   never faceted crystal). Red is otherwise well contained (roses/berries/roofs
   are naturalistic, acceptable; market-stall valance cross on cream dilutes the
   navy-banner heraldry — minor, noted).
5. **Transparency/fringe:** all 13 props 0 semi-alpha px, clean flood-fill edges,
   no halo/fringe on dark or light, no baked shadows ✓. White marble/crystal
   keeps a dark edge on light bg ✓; dark wagon/dead-tree keep value steps on
   dark bg ✓. Exception: **edge-touching bboxes** (maker-a all three, fence) =
   extraction clipped at canvas edge, zero padding — see verdicts.

## Per-asset verdicts

### Maker A — marble set
| Asset | Verdict | Reason / exact fix |
|---|---|---|
| 04_marble_gate | **FAIL** | Art/family PASS (cracked marble, ivy, navy/red-cross banner, reads dark+light+small). FAIL: bbox touches both canvas edges (0px margin L/R) — ivy/rubble clipped at extraction; hanging banner blocks the gate opening (reads as wall, not passable gate — if walk-through is intended it must move to a pillar face). Fix: re-extract with ≥8px padding all round; move/remove centre banner or declare gate non-passable; measure footprint centre (not x=0.5). |
| 05_navy_banner_red_cross | **FAIL** | Canon perfect (navy, red cross, gold trim, torn hem). FAIL: 0px L/R margin (clipped finial/hem tips); 4.0u = house height. Fix: pad ≥8px; declare world height ≈2.6u in scale table. |
| 06_marble_column | **FAIL** | Art PASS, capital/fluting/ivy match shrine. FAIL: 0px L/R margin; 4.0u single column = shrine height (a lone column that tall reads as landmark, not scatter prop). Fix: pad ≥8px; declare ≈3.0u, or supply broken/short variant for scatter use. |

### Maker B — battlefield set
| Asset | Verdict | Reason / exact fix |
|---|---|---|
| war_wagon | **PASS final-candidate** | Detailed, volumetric, navy tarp/shield, barrels/spear read at 25%. Dark-on-dark holds via rim/value steps. Scale table: ≈3.2u tall / footprint ≈3.8×2u, footprint centre measured (spear tip skews bbox). |
| corruption_pool_thorns | **FAIL** | Pool/thorns/near-black core are right, but the rim is ringed with **faceted purple crystals** — rubric §9.1, crystal = white only. Fix: replace crystal shards with cracked black-violet corruption growths (organic, no facets/points reading as crystal); keep pool. Also declare ground-decal sorting band + hazard footprint = pool ellipse, not sprite rect. |
| white_crystal_cluster | **PASS final-candidate** | White-only crystals ✓, warm edge tint still reads white on dark and light, rock/ivy base matches tree/shrine ground treatment. Scale table: 4.0u is tree-height — declare ≈2.4u unless intended as landmark. |
| dead_tree_grave_set | **PASS final-candidate** | Best B asset; silhouette, gravestones, sword, navy rags, dark/light/small all read; pairs with ancient tree. Scale ≈3.6u. |

### Maker D — Briarford set
| Asset | Verdict | Reason / exact fix |
|---|---|---|
| 01_briarford_signpost | **PASS final-candidate** | Carved boards, lantern, navy/red-cross pennant ✓. Scale table: 3.5u is absurd for a signpost — declare ≈2.2u. |
| 02_briarford_market_stall | **PASS final-candidate** | Rich, volumetric, produce/barrel/sacks read small; navy/cream awning fits house palette. Minor: red cross on cream valance (heraldry is navy-banner) — recolour valance cross to navy or remove. Scale ≈3.2u. |
| 03_briarford_fence_segment | **FAIL** | Art PASS (split-rail+picket, roses, ivy) but bbox touches left edge (0px margin, post clipped) and a fence segment must **tile/end-cap cleanly** — neither end is a clean join, and no straight-run/corner variants or join pitch are declared. Fix: pad/re-extract; declare join pitch + supply end-post and corner pieces, or label single decorative segment only. Scale: 2.5u declared vs ≈1.1u wanted. |
| 04_briar_bush_grass_tuft | **PASS final-candidate** | Matches ancient-tree foliage language (yellow-green top light, ferns). It is a large bush, not a tuft — rename/declare ≈1.6u bush; a true low tuft variant is still missing. Red berries acceptable. |
| 05_battlefield_rubble_pile | **FAIL** | Excellent rubble/column/roof-tile detail, but contains a **small faceted purple crystal** (centre-right) — §9.1 hard fail, same as pool. Fix: paint out crystal → cracked corruption stain or plain stone; re-QC. Scale ≈1.4u. |
| 06_briarford_well | **PASS final-candidate** | Stone ring, crank/bucket, red tile roof echoing house, iso footprint diamond clean. Scale table: 4.0u → declare ≈2.8u. |

### Maker C — tiles (all 12 FAIL)
Family failure first: flat procedural fills, 65–705 colours, no HD detail, no
material volume — beside the props these read as a different, cheaper game.
Backgrounds must be narrower in value/saturation than characters (rubric §2);
grass and marble do the opposite. Seams are technically toroidal (3×3 repeat has
no gaps) but **motifs repeat obviously** (marble gold diamonds, corruption pools,
stone-road grid) — seamless ≠ unnoticeable. No edge/transition tiles between any
materials, so the mixed preview shows hard diamond cuts everywhere. Variants a/b
are near-identical (no real variation value). Metadata PPU note ("5.33u tile or
downscale ×0.5") is undecided — a tile cannot ship with two sizes.

| Asset | Verdict | Exact fix |
|---|---|---|
| tile_grass_a/b | **FAIL** | Neon saturated green, brighter than any character/prop; flat speckle, no blade clusters/volume. Re-author in tree/bush foliage palette, desaturate ~40%, darker value, clustered detail. |
| tile_stone_road_a/b | **FAIL** | Tan checkerboard kitchen floor, not stone road; regular grid + green flecks. Re-author as irregular warm cracked stone slabs (style-ref), varied slab sizes, mortar shadow, worn centre. |
| tile_marble_plaza_a/b | **FAIL** | Blinding white (out-values shrine marble + Elyra), gold-diamond motif repeats/cuts at edges, flat. Tone to shrine-step marble value, remove or rare-ify gold motif, add slab bevel/cracks/ivy wear. |
| tile_dirt_a/b | **FAIL** | Closest to usable; still flat brown speckle, no volume/ruts/stones at HD density. Add clustered stones, cracks, darker patches; desaturate. |
| tile_corruption_a/b | **FAIL** | Flat purple with repeated pool motif + tiny purple crystal glyphs (canon §9.1 again). Re-author: near-black cracked ground, violet-magenta veins/pools irregular, no crystal shapes, motif must not tile visibly. |
| tile_terrace_cliff | **FAIL** | Rectangular brick strata, flat; grass top is the neon grass; cliff face has no rock volume/overhang shadow. Re-author rock face in prop stone language. |
| tile_terrace_stairs | **FAIL** | Front-facing flat white staircase (not dimetric), white diamond landing reads as UI glyph, **1,862 semi-alpha px** (only asset with fringe), gold centre line. Full re-author in iso, marble value matched to shrine steps, hard alpha. |

### Maker E — VFX (1 PASS / 5 FAIL)
Family failure: thin procedural crescents/sparkles at PPU 48 next to HD props;
nothing here has crystal-shard construction, volume, or HD detail. Player VFX
must read as **white crystal** (gold = trim/halo only, rubric §3) — Dawnbrand is
a solid gold crescent moon. Radii are oversized vs 1.5u Elyra (see systemic #1).

| Asset | Verdict | Reason / exact fix |
|---|---|---|
| vfx_enemy_telegraph_circle | **PASS final-candidate** | The one correct VFX: red fill+bright edge, hatch/ticks (not colour-alone), shrinking inner ring = time, lock frame, and **exactness verified — outer bbox identical (15,24)–(274,153) in all 8 frames**, iso ellipse = hit radius. Keep; re-declare radius under HD scale standard. |
| vfx_dawnbrand_arc | **FAIL** | Gold crescent moon, no white crystal shards, vertical billboard arc with no ground/iso read, rays are tick marks. Fix: re-author as white-crystal shard arc (faceted shards + white core, gold only as thin halo edge), iso-tilted sweep plane, HD detail matching props. |
| vfx_dualblade_basic | **FAIL** | Thin grey-white crescents, noisy dither dissolve, second arc vanishes on light bg. Fix: two distinct white shard blades, clean clusters, dark-plum/gold edge that survives light floors, no dither noise. |
| vfx_hit_spark | **FAIL** | Reads as a gold medical cross + dashed ring, tiny at 25%, contact point ambiguous. Fix: radial white/gold shard burst from a clear contact point, no cross silhouette, larger peak. |
| vfx_sanctuary_heal | **FAIL** | Chunky white block pillar (maker admits "chunky"), sparkles vanish on light bg, ring is a thin gold ellipse. Fix: rising white crystal motes/shards with dark edge, volumetric light column with soft stepped alpha, ring matched to shrine gold/marble. |
| vfx_boss_sweep | **FAIL — most dangerous** | Vertical purple/red lens/eye shape: no ground cone/lane telegraph, so the player cannot see the exact danger area (rubric §8 shape vocabulary + exactness); purple+red mix muddies corruption vs telegraph meaning. Fix: red ground cone telegraph (exact edge, like the circle) + separate violet-black corruption sweep body above it; never ship a damaging sweep whose shape is only a vertical effect. |

## What to do next (priority order)

1. Coordinator: lock the HD scale standard (PPU 128, Elyra ≈192px, relative
   world-height + footprint table for all 13 props) and update QC-RUBRIC —
   blocks integration of even the PASS props.
2. Quick prop fixes (hours, not re-arts): pad maker-a ×3 + fence, remove purple
   crystals (pool, rubble), gate banner decision, fence join/end pieces.
3. Re-author tiles C and VFX E in the HD detailed family (concept-first, like
   the props were) — do not patch the procedural versions. Telegraph circle
   is the template for telegraph exactness.
4. Re-QC whole set side-by-side with an HD Elyra before Final Assets Space /
   integration; current PASS = final-candidate for Neonyne verdict, not final.

## Measurements appendix
Props: 172–488 × 320–512px, 14k–50k colours, 0 semi-alpha, transparent 30–56%.
Edge-touch bboxes: gate/banner/column (L+R 0px), fence (L 0px); others 3–6px margins.
Tiles: 256×128 (terrace 256×240), 65–705 colours, stairs 1,862 semi-alpha px.
VFX cells 128–320px, 8–12 frames/set; telegraph outer bbox constant all frames;
boss-sweep/dawnbrand bboxes grow asymmetrically (pivot ≠ effect centre — verify
in engine against declared pivots before any use).
