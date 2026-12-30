# Lane 8 — Layout / Integration + 82-role Ledger (2026-12-30)

Candidate only. **Strictly-final art 0. Gate 1A 0/18. Chapter 1 NOT READY.**
Device/FPS/touch, fresh-player playtest and user look verdict NOT RUN/owed
(user style verdict 07:41 "art style is good" is style direction, not asset final).
No commit/push/spend. No other lane dirs edited. No new art generated this run:
proof composed from existing image-gen candidates; scripts = ledger/BFS/proof only.
Maker did **not** self-QC-score this layout — independent QC + user verdict owed.

## Files
- `ledger82.csv` — exact 82 rows (+header), paths/QC/status **before this run**
- `README.md` — this file (same ledger as table below)
- `proof_layout_day_1280x720.png`, `proof_layout_night_1280x720.png`

## Counts (exact)
Tiles 21 · Houses 8 · Props 10 · People 17 ·
Mobs 3 · VFX 6 · Interiors 6 · UI 5 ·
DayNight 6 = **82**
(source: `Eclipsia/studio/evidence/iso-lock-2026-12-30/REMAKE-INVENTORY.md`)

Status before this run: CANDIDATE 9, FAIL-candidate 20, KEEP-candidate 3, KEEP/PARTIAL 1, MISSING 12, PARTIAL 28, PASS-candidate 9
PASS-candidate means QC>=75 AND style-fit>=75 for that set — never final.
System evidence not counted as roles: slice v3 QC78/style76, shadow QC81,
Laigter QC83, weather skill QC86 (weather art style63 FAIL).

## Watabou Briarford layout — fix plan + proof
Always Watabou first: seed7 natural roll adapted to canon (not a literal copy,
never grid/arena skeleton; QC72 Tiled grid skeleton stays superseded history).
Anchors forced: west ford/bridge entry -> bent lane -> Market Green (well/stalls)
-> bent N-S lane -> stair lane -> Alba's Hearth on raised terrace (z1, 32px step);
smithy west/south plot, cottages on irregular plots, orchard SE, fields/gardens S,
bent east lane. Production redraw owed in Tiled/LDtk with autotile truth under
no-grid decal/patch visual layer.

Fixes vs prior failures (layout QC62 FAIL; M2 layout6 floating water;
day/night proof QC1 60 / QC2 62 / QC3 65 FAIL):
1. **Floating water killed:** river = west columns x0-1, full height, z0 only,
   shore transition x2, bridge deck+rails only at y9 crossing, stepping-stone
   ford y14 on the water plane. `water_on_terrace=0`. No water sprite is ever
   pasted at elevation or over land.
2. **Height grounded:** Alba terrace z1 with retaining/cliff faces drawn down
   to z0 on S/E edges; only stair cells (16,6)-(16,7) change elevation.
3. **No grid:** stone-slab bent lanes (3 direction changes), irregular plots,
   90 seed7 no-grid decals crossing tile seams, farmland/orchard/garden blocks
   at plot angles. Diamond seams remain a known tile defect (ledger #01-09).
4. **Density:** 6 houses (distinct cottage A/B, inn A, smithy B — no single
   flipped placeholder), 12 trees, 20 props (well/stalls/lanterns/crates/
   barrels/fences/bushes/signpost/woodpile/sacks), decals. Still below final
   "no empty streets" density — townsfolk set is QC55 FAIL, so no crowd faked.
5. **Collision/occlusion:** house footprints 2x2 blocked, trees/props blocked,
   river blocked except bridge, terrace edge blocked except stairs; render
   Y-sorted by x+y. Elyra (qcfix v3 SE) stands on open lane S of Market Green
   with contact shadow — visible day and night, not behind a house. Engine
   fade-behind-house occlusion still owed in Blazium (proof is composition).
6. **Night:** grade + lit-window house variants + lantern/well pools
   (fake pools; max 8 real PointLight2D + Laigter normals near lamps in engine).

### BFS proof (script, this run)
```json
{
  "seed": 7,
  "grid": [
    24,
    18
  ],
  "reachable": 349,
  "doors": [
    [
      8,
      7
    ],
    [
      14,
      5
    ],
    [
      7,
      14
    ],
    [
      15,
      15
    ],
    [
      20,
      5
    ],
    [
      21,
      10
    ]
  ],
  "doors_reachable": [
    true,
    true,
    true,
    true,
    true,
    true
  ],
  "green_reachable": true,
  "alba_door_reachable": true,
  "east_reachable": true,
  "bridge_reachable": true,
  "cliff_leaks_blocked": 19,
  "river_cells": 36,
  "water_on_terrace": 0
}
```
All 6 doors reachable from west bridge entry (0,9); Market Green, Alba door,
east exit and bridge reachable; 19 cliff-edge transitions blocked (no leaks
through non-stair elevation changes). BFS proves grid reachability only —
not engine collision, touch, FPS or look.

### Known defects / owed (honest)
- Houses used are procedural-drawn candidates (rule risk: image-gen only) —
  image-gen redo or independent QC + user verdict must decide; ledger #22-25.
- Tiles v2 style73 FAIL; proof inherits that. Cobble avoided (speckle).
- Terrace retaining reads as grey slab on E edge; stairs sprite small.
- Bridge deck is wood-floor tiles + rails, not the bridge_arch sprite.
- Decal brown patches can read pasted; engine placement rules owed.
- No townsfolk/crowd (QC55), no lit sign/smoke (anchors only), night is
  grade+pools simulation, not engine lights. Independent QC NOT RUN.

## Ledger (82 rows, before this run)
Paths relative to `~/workspace/your_files/`. `— none` = no iso candidate
(top-down history exists for some, kept as variant, not counted).

| id | group | role | existing candidate path | QC before | status | next fix |
|---|---|---|---|---|---|---|
| 01 | Tiles | Grass family (4 variants) | iso-tiles-cainos-v2/tiles/grass_v1..v4.png | 76/style73 FAIL (v2 r2); P0 79/76 superseded | FAIL-candidate | User: P0 'not same as Caino'; v2 style<75 redo/flatten |
| 02 | Tiles | Dirt | iso-tiles-cainos-v2/tiles/dirt.png | 76/style73 FAIL (v2 r2) | FAIL-candidate | Palette/flatten fix + re-QC |
| 03 | Tiles | Path (bent lane) | iso-tiles-cainos-v2/tiles/path.png + iso-tiles-nogrid/patches/bent_dirt_path.png | 76/style73 FAIL; nogrid 76/77 PASS | PARTIAL | Anchor patch to lane edges in engine |
| 04 | Tiles | Cobble / stone slab lane | iso-tiles-cainos-v2/tiles/stone_slab.png (cobble.png speckle) | 76/style73 FAIL (v2 r2) | FAIL-candidate | Use stone_slab; cobble redo at native res |
| 05 | Tiles | Water / ford edge | iso-tiles-cainos-v2/tiles/water.png,water_f2.png,trans_shore.png | 76/style73 FAIL (v2 r2) | FAIL-candidate | Grounded banks only (M2 layout6 floating-water fix); anim frames owed |
| 06 | Tiles | Sand | iso-tiles-nogrid/decals/sand_patch.png (decal only) | nogrid 76/77 PASS (set) | PARTIAL | Full sand autotile family missing |
| 07 | Tiles | Corruption tile family | — none iso | NOT RUN | MISSING | Image-gen family P1 (crater spine) |
| 08 | Tiles | Farmland / wood floor | iso-tiles-cainos-v2/tiles/farmland.png,wood_floor.png | 76/style73 FAIL (v2 r2) | FAIL-candidate | Farmland=recoloured furrows; redo |
| 09 | Tiles | Wang-16 autotiles (6 atlases) | iso-tiles-cainos-v2/autotile/wang16_*.png | 76/style73 FAIL (v2 r2) | FAIL-candidate | Collision/transition truth; edge tuft clusters owed |
| 10 | Tiles | No-grid decals+patches (24+8) | iso-tiles-nogrid/decals/,iso-tiles-nogrid/patches/ | 76/style77 PASS (r2) | PASS-candidate | Engine placement/density rules; Y-sort tufts/reeds |
| 11 | Tiles | Cliff face SE/SW+lip/corners | iso-tiles-cainos-v2/height/cliff_block.png | 76/style73 FAIL (v2 r2); P0 79/76 | FAIL-candidate | Sides too dark brown; corner set owed |
| 12 | Tiles | Retaining wall | iso-tiles-cainos-v2/height/retaining_wall.png | 76/style73 FAIL (v2 r2) | FAIL-candidate | Terrace edge proof in layout; re-QC |
| 13 | Tiles | Stairs NE axis | iso-tiles-cainos-v2/height/stairs_ne.png | 76/style73 FAIL (v2 r2) | FAIL-candidate | Collision step + occlusion proof |
| 14 | Tiles | Stairs NW axis | iso-tiles-cainos-v2/height/stairs_nw.png | 76/style73 FAIL (v2 r2) | FAIL-candidate | Collision step + occlusion proof |
| 15 | Tiles | Ramp | iso-tiles-cainos-v2/height/ramp.png | 76/style73 FAIL (v2 r2) | FAIL-candidate | Slope walk proof owed |
| 16 | Tiles | Bridge deck+arch (west ford) | iso-tiles-cainos-v2/height/bridge_deck.png,bridge_arch.png | 76/style73 FAIL; deck reads platform | FAIL-candidate | Deck-on-axis redo; rails/ford stones |
| 17 | Tiles | Waterfall | iso-tiles-cainos-v2/height/waterfall.png | 76/style73 FAIL (v2 r2) | FAIL-candidate | Anim + plunge pool owed |
| 18 | Tiles | Palisade (Veywatch) | — none iso | NOT RUN | MISSING | Image-gen P1 |
| 19 | Tiles | Plinth / shrine steps | ch1-landmarks-boss/sprites/sanctuary_dawnbrand.png (baked) | NOT RUN | PARTIAL | Separate tile set owed |
| 20 | Tiles | Gate threshold | ch1-landmarks-boss/sprites/resonance_gate.png (baked) | NOT RUN | PARTIAL | Separate threshold tile owed |
| 21 | Tiles | Crater rim/scorch + Millow/Veywatch height | ch1-landmarks-boss/sprites/crater.png; ch1-landmarks/sprites/millow.png,veywatch.png (baked diorama) | NOT RUN | PARTIAL | Cut dioramas to terrain/height/collision |
| 22 | Houses | Cottage (A+B orientations) | iso-houses-cainos/sprites/cottage_A_day.png,cottage_B_day.png (+night/shadow) | NOT RUN (prior set 74/style72 FAIL) | CANDIDATE | Procedural-drawn=rule risk; image-gen redo or QC+user verdict |
| 23 | Houses | Two-storey house | — none iso | NOT RUN | MISSING | Image-gen P2 variant |
| 24 | Houses | Alba's Hearth inn (A+B) | iso-houses-cainos/sprites/inn_A_day.png,inn_B_day.png (+night/shadow) | NOT RUN (prior set 74/style72 FAIL) | CANDIDATE | Terrace plot context proof; sign/lantern anchors |
| 25 | Houses | Smithy (A+B) | iso-houses-cainos/sprites/smithy_A_day.png,smithy_B_day.png (+night/shadow) | NOT RUN (prior set 74/style72 FAIL) | CANDIDATE | Forge annex/ember frontage owed |
| 26 | Houses | Sanctuary + Dawnbrand shrine | ch1-landmarks-boss/sprites/sanctuary_dawnbrand.png | NOT RUN | CANDIDATE | Cut to footprint/collision; crystal separate |
| 27 | Houses | Resonance gate open/closed+crank | ch1-landmarks-boss/sprites/resonance_gate.png (1 state) | NOT RUN | PARTIAL | Open/closed/crank states owed |
| 28 | Houses | Banner shrine raised/fallen | ch1-landmarks/sprites/banner_shrine.png (1 state) | NOT RUN | PARTIAL | Fallen state owed |
| 29 | Houses | Ford gate | ch1-landmarks/sprites/ford_gate.png | NOT RUN | CANDIDATE | West-ford integration + collision |
| 30 | Props | Trees (large+orchard) | iso-props-v4-iso-audit/sprites/tree_large.png,tree_orchard.png | 76/style77 PASS (v4 r1); borderline | PASS-candidate | Baked plot slab blend; occlusion fade |
| 31 | Props | Bushes (+flower) | iso-props-v4-iso-audit/sprites/bush.png,bush_flower.png | 76/style77 PASS (v4 set) | PASS-candidate | Slab blend in engine |
| 32 | Props | Market stall + clutter set | iso-props-v4-iso-audit/sprites/stall.png | 76/style77 PASS (v4 set) | PARTIAL | Clutter variants missing |
| 33 | Props | Well (Market Green) | iso-props-v4-iso-audit/sprites/well.png | 76/style77 PASS (v4 set) | PASS-candidate | No floating parts check in situ |
| 34 | Props | Lantern post | iso-props-v4-iso-audit/sprites/lantern.png | 76/style77 PASS; chunky plinth | PASS-candidate | On/off + light anchor (see DayNight) |
| 35 | Props | Signpost (NE/NW boards) | iso-props-v4-iso-audit/sprites/signpost.png | 76/style77 PASS; redo fix re-QC owed | PARTIAL | Re-QC fixed signpost |
| 36 | Props | Crates/barrels/sacks/woodpile | iso-props-v4-iso-audit/sprites/crates.png,barrels.png,sacks_basket.png,woodpile.png | 76/style77 PASS; sacks borderline | PASS-candidate | Contact shadows in situ |
| 37 | Props | Fences NE/NW+corner | iso-props-v4-iso-audit/sprites/fence_ne.png,fence_nw.png,fence_corner.png | 76/style77 PASS; corner redo rejected/old kept | PARTIAL | Corner + tall pickets fix |
| 38 | Props | Graves (round+broken) | iso-props-v4-iso-audit/sprites/grave_round.png,grave_broken.png | 76/style77 PASS set; graves per-prop FAIL, redo re-QC owed | PARTIAL | Re-QC foreshortened slabs |
| 39 | Props | Corruption/crater/sanctuary props | — none iso (crater baked only) | NOT RUN | MISSING | Image-gen crystal/rock props P1 |
| 40 | People | Elyra keyframe S/SE | iso-people-mobs-qcfix/elyra_v3/idle/elyra_idle_SE.png | 76/style75 PASS narrow (people r2) | PASS-candidate | USER keyframe verdict owed (final) |
| 41 | People | Elyra walk 8-dir | iso-people-mobs-qcfix/elyra_v3/ + walk_frames/ | 76/style75 PASS narrow; motion subtle | PARTIAL | True stride/contact proof |
| 42 | People | Elyra combat set (attack/dash/hurt/death) | iso-combat-pack/ (proof) + ch1-vfx-ui-audio/vfx/frames/ | combat 84/style76 PASS (proof pack) | PARTIAL | Full dirs/states as sprites owed; 1 blade, shards attack-only |
| 43 | People | Cast: Nia | — none iso | NOT RUN | MISSING | Keyframe->set P1 |
| 44 | People | Cast: Maren | — none iso | NOT RUN | MISSING | Keyframe->set P1 |
| 45 | People | Cast: Alba | iso-people-mobs/cast/01_alba_SE.png (+S/N) | 76/style75 PASS narrow (set) | PARTIAL | Walk+routine full set owed |
| 46 | People | Cast: Millow Repairer | — none iso | NOT RUN | MISSING | Keyframe->set P1 |
| 47 | People | Cast: Ford Trader | — none iso | NOT RUN | MISSING | Keyframe->set P1 |
| 48 | People | Townsfolk: smith | iso-people-mobs/cast/04_smith_SE.png (+S/N) | 76/style75 PASS narrow (set) | PARTIAL | 8-dir set owed |
| 49 | People | Townsfolk: stall/market woman | iso-townsfolk-directions/market_woman/ (8-dir+walk) | 55/style68 FAIL (directions set) | FAIL-candidate | Regen; do not mass-produce |
| 50 | People | Townsfolk: farmer | iso-townsfolk-directions/farmer/ | 55/style68 FAIL | FAIL-candidate | Regen; E/W height pop fix |
| 51 | People | Townsfolk: elder | iso-people-mobs/cast/07_elder_SE.png (+S/N) | 76/style75 PASS narrow (set) | PARTIAL | 8-dir set owed |
| 52 | People | Townsfolk: child/teen apprentice | iso-townsfolk-directions/teen_apprentice/ | 55/style68 FAIL | FAIL-candidate | Regen (saturation) |
| 53 | People | Townsfolk: keeper (guard/herbalist/carpenter/baker/fisher pool) | iso-townsfolk-directions/{guard,herbalist,carpenter,baker,fisher}/ | 55/style68 FAIL; carpenter floats 9px | FAIL-candidate | Role-name lock vs inventory; regen |
| 54 | People | Townsfolk: fisher | iso-townsfolk-directions/fisher/ | 55/style68 FAIL | FAIL-candidate | Regen |
| 55 | People | Townsfolk: baker | iso-townsfolk-directions/baker/ | 55/style68 FAIL | FAIL-candidate | Regen |
| 56 | People | Routine/work frames (set) | iso-townsfolk-directions/work/ | 55/style68 FAIL (with directions) | FAIL-candidate | After idle/walk regen + verdict |
| 57 | Mobs | Husk (first mob) | iso-people-mobs-qcfix/husk_v3/ + iso-people-mobs/husk/ | 76/style75 PASS narrow; combat husk 84 | PARTIAL | True stride; windup pose owed |
| 58 | Mobs | Remnant boss (+phases/telegraphs) | ch1-landmarks-boss/sprites/remnant_boss.png | NOT RUN | PARTIAL | Phases/telegraphs/arena owed |
| 59 | Mobs | Brute (only if confirmed) | — none; unconfirmed | NOT RUN | MISSING | Confirm canon before any art |
| 60 | VFX | Dawnbrand VFX | — none iso | NOT RUN | MISSING | Image-gen P1 |
| 61 | VFX | Crystal blade + shard set (attack-only) | ch1-vfx-ui-audio/vfx/frames/ (slash/shards) | 77/style75 PASS borderline (vfx-ui r2) | PARTIAL | Iso ground-plane sweep; no idle crystals |
| 62 | VFX | Dash afterimage | iso-combat-pack/ + slice code (derived) | 84/style76 PASS (combat proof) | PARTIAL | Sprite set from locked Elyra |
| 63 | VFX | RED telegraphs iso ellipse/wedge | iso-people-mobs/husk/telegraph_red_ellipse_64x32.png,96x48.png | 77/style75 PASS; 2:1 exact | PASS-candidate | Night readability test owed |
| 64 | VFX | Smoke forge/hearth set | — anchors only (iso-houses-cainos/anchors.json) | NOT RUN | MISSING | Image-gen smoke; no baked smoke |
| 65 | VFX | Hit/death + weather particles (rain splash/snow) | weather-v2/ (skill/system); art style63 FAIL prior | weather skill 86; art 63 FAIL | PARTIAL | Particle atlas image-gen; prepare-now only |
| 66 | Interiors | Alba hearth room cutaway | iso-interiors/proof_alba_inn_day_1280x720.png (baked room) | NOT RUN | CANDIDATE | Split baked NPC/props to sprites; 48px density |
| 67 | Interiors | Cottage room cutaway | iso-interiors/proof_cottage_day_1280x720.png (baked room) | NOT RUN | CANDIDATE | Split sprites; visitor=Elyra lock |
| 68 | Interiors | Smithy room cutaway | iso-interiors/proof_smithy_day_1280x720.png (baked room) | NOT RUN | CANDIDATE | Split sprites; forge glow |
| 69 | Interiors | Interior floor/wall set | iso-interiors/ (baked in rooms only) | NOT RUN | PARTIAL | Reusable tile set owed |
| 70 | Interiors | Furniture set iso | iso-interiors/ (baked only) | NOT RUN | PARTIAL | Separate furniture sprites owed |
| 71 | Interiors | Fireplace + counter/shelves | iso-interiors/ (baked only); sanctuary interior none | NOT RUN | PARTIAL | Separate sprites; sanctuary room decide |
| 72 | UI | Icons Ch1 (Cainos, bowl/banner owed) | ch1-vfx-ui-audio/ui/icon_*.png | 77/style75 PASS borderline (set) | KEEP/PARTIAL | Bowl/banner tiny draws owed |
| 73 | UI | HUD (HP/stamina/buttons) | ch1-vfx-ui-audio/ui/hud_*.png | 77/style75 PASS borderline | KEEP-candidate | User HUD pick verdict owed |
| 74 | UI | Menus/dialogue/inventory panels | ch1-vfx-ui-audio/ui/hud_dialogue_box.png,hud_minimap_frame.png | 77/style75 PASS borderline | KEEP-candidate | Font lock owed |
| 75 | UI | Touch controls (joystick/buttons) | ch1-vfx-ui-audio/ui/hud_joystick_*.png,hud_btn_*.png | 77/style75 PASS borderline | KEEP-candidate | Device touch proof NOT RUN |
| 76 | UI | Portraits refresh (main+side) | ch1-vfx-ui-audio/ui/portrait_*.png | 77/style75 PASS; painterly held at bar | PARTIAL | Refresh after sprite lock |
| 77 | DayNight | Day/night grades x4 (dawn/day/dusk/night) | briarford-iso-daynight/ + iso-slice-v3/proof_slice_day/night_1280x720.png | slice 78/style76 PASS; layout proof 62 FAIL | PARTIAL | Grade LUT lock; dawn/dusk stops |
| 78 | DayNight | Lit-window variants per house | iso-houses-cainos/sprites/*_night.png (6) | NOT RUN | CANDIDATE | Per-plot variants; no flat yellow |
| 79 | DayNight | Lantern on/off + light pools (max 8 real) | iso-props-v4-iso-audit/sprites/lantern.png + slice pools | slice 78/style76 PASS | PARTIAL | On/off sprite set; Laigter normals near lamps (83) |
| 80 | DayNight | Forge/hearth glow | iso-interiors/proof_*_night_1280x720.png (grade+pools) | NOT RUN | PARTIAL | Engine light proof owed |
| 81 | DayNight | Crystal glow (Dawnbrand/blade) | — none locked | NOT RUN | MISSING | After Dawnbrand art |
| 82 | DayNight | Night shadow fade / static shadow system | iso-houses-cainos/sprites/*_shadow.png; shadow system QC81 | 81 PASS (system evidence) | PASS-candidate | Integrate per-asset shadows |

## Integration order (next, gated)
P0: Elyra keyframe user verdict + device/FPS/touch proof before mass production;
tiles style fix + re-QC; houses image-gen/QC decision; this layout independent
QC -> Tiled/LDtk redraw -> Blazium collision/Y-sort/occlusion integration.
P1: west spine (crater/sanctuary/gate/Remnant), cast Nia/Maren/Repairer/Trader,
townsfolk regen (QC55), corruption/palisade/Dawnbrand. P2: interiors split to
sprites, two-storey, portraits refresh. Nothing above is final or Gate-passed.

## QC FIX 2026-12-30 (qc/QC-lane7-8.md: 74/68 FAIL) — candidate, no self-QC
Scripts (reproducible): `build_layout.py` (writes `grid.json` + proofs),
`bfs.py` (reads grid.json, writes `bfs_result.json`), `update_ledger.py`.
Art: existing image-gen candidates lane1 tiles / lane2 houses / lane3 props /
lane4 people (read-only); scripts compose proof only.
- **Denser Watabou layout:** bent lanes, Market Green well+2 stalls+cart/pots,
  7 distinct houses (smithy_a, cottage_a/b, two_storey_a/b, inn_a Alba,
  banner_shrine — image-gen lane2, procedural-house risk removed for proof),
  13 distinct townsfolk/cast, 47 props/trees, 280 decals, farmland/orchard.
- **Height visible:** Alba inn on z1 terrace (NE), stone rim, cliff/retaining
  faces on south+west terrace edges, wide stairs sprite at stair cells
  (15,6)-(16,6) — only elevation-changing cells in grid.
- **Bridge/ford:** bridge_arch + wooden deck/rails on axis over west river
  (y8), stepping-stone ford y14, river z0 only, `water_on_terrace=0`.
- **Night:** lane2 *_night houses (registered lit windows), soft 2:1 iso
  ellipse pools with smooth falloff (no hard discs), blue-dark grade w/ lift.
- **BFS delivered + reproducible:** `grid.json` (24x18, terrain/elevation/
  blocked/doors) + `bfs.py`; result: reachable 332, all 7 doors reachable,
  Green/Alba/east/bridge/ford reachable, cliff_leaks_blocked 9,
  river_cells 32, water_on_terrace 0 (`bfs_result.json`).
- **Ledger updated post-fix:** `ledger82.csv` keeps 82 rows + original
  columns, adds `status_post_fix`/`evidence_post_fix`
  (CANDIDATE-postfix 26, PARTIAL-postfix 31, unchanged 25). **No PASS claimed.**
Still owed: independent re-QC, user verdict, Tiled/LDtk redraw + autotile,
Blazium collision/Y-sort/occlusion, device/FPS/touch/playtest.
**Final 0, Gate 0/18, Chapter 1 NOT READY.**
