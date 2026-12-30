# Asset role-fit audit — master (2026-12-30)

**Question (user, 2026-12-30 02:45):** before any super-custom art, can an
existing/downloaded asset fill the named role with small changes? Use/edit it
if it fits; custom-make only when none fills the role.

**Answer in one line:** of **54 Chapter 1 roles, 22 need no custom art**
(USE 2 + EDIT-USE 20) and **32 are CUSTOM** — but 9 of those 32 are custom
*only* because of the open townsfolk scale decision (see flag below), and
several more are conditional/partial. Truly-unavoidable custom is far smaller
than the blanket "houses/cast/gate/height = custom" category list in older
docs; this audit supersedes that blanket list (see Conflict note).

Candidate audit only. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0,
nothing 100% done. Device/FPS/touch/playtest/user look verdict NOT RUN.
Every USE/EDIT-USE below still owes in-situ proof at game size in its named
slot + independent QC ≥70 + user verdict. Candidate ≠ done.
No commit/push/delete/spend/download in this lane.

Sources: `partA-people.md`+`partA.csv` (people/mobs/portraits/icons/VFX),
`partB-env.md`+`partB.csv` (houses/props/environment/interior),
`partC-height.md`+`partC.csv` (height roles), `licences.md` (pack licences).
Fit = score after small edits only; EDIT-USE/USE requires fit ≥70 **and** no
perspective/scale/licence/identity blocker. Slots are natural-Watabou slots
(bent lanes, irregular plots, square/well, orchard/woodland edges, terraces
E0–E3) per Always-Watabou (2026-12-30 02:46); the Tiled grid skeleton is
superseded, so tile coordinates in part C are span/rise measurements only and
exact plots must be re-measured on the natural layout.

## Counts

| Part | Roles | USE | EDIT-USE | CUSTOM |
|---|---:|---:|---:|---:|
| A — people/mobs/portraits/icons/VFX | 26 | 0 | 4 | 22 |
| B — houses/props/environment/interior | 13 | 2 | 7 | 4 |
| C — height | 15 | 0 | 9 | 6 |
| **Total** | **54** | **2** | **20** | **32** |

Top no-custom wins: `terrain_props` 92 and `graves` 90 (Cainos-native USE);
`dash_afterimage` 85 (derived from Elyra herself); `stall` 82,
`telegraphs`/`smoke_forge` 80; `house_cottage`/`hearth_interior` 78;
retaining wall 88, plinth 85 (Cainos TX Struct crops — sheet inspection
corrected the height lane's "no Cainos cliff/stair/bridge pieces" filename
search: TX Struct holds wall blocks, diagonal stair flights and arches).

Conditional EDIT-USE (proof failure reclassifies to CUSTOM, no new audit):
`smithy` 71 (forge accessory must not read as interior stove),
`ford_gate` 72 (fortress towers must be cropped out), stone `Bridge` 72
(timber plank bridge = custom), `Ramp` 72, palisade 74 (secondary
Veywatch/gate slots only, too military for Briarford terrace lip),
Millow/Veywatch height parts 70 (building verdict separate),
`crater_set` 74 (flat scatter alone fails; read comes from elevation layout).
`icons_ch1` 76 is EDIT-USE with two tiny in-style custom draws inside it
(bowl, banner). `dash_afterimage` depends on `elyra_set` locking first.
**Provenance flag:** Cozy Village is AI-generated (PixelLab) disclosed;
licence allows use, but if the user rejects it on provenance,
`house_cottage`/`smithy` fall back to CUSTOM (Andbri variants) and counts change.

## ⚑ Decision flag — townsfolk scale (user call, blocks 9 roles)

Townsfolk are CUSTOM **only because of the 48px cast-scale decision**.
No Empty Streets villagers are exact-role, 152-frame sets (idle/walk/work
8-dir + talk/carry/eat/greet) but body ≈31px, ~2-head square chibi vs the
40–48px / 3.2–3.6-head family: 1× reads as a child beside 48px Elyra,
integer 2× = 62px overshoots the 50px door. Recolour/outline/shadow cannot
fix height — that is a scale blocker, not a small edit.

- **Keep 48px family:** Alba, Ford Trader + 7 town roles stay CUSTOM
  (NES sets become pose/animation reference only).
- **Accept 31px NES townsfolk** (Elyra visibly taller/elegant above them):
  **7/8 town roles + Alba + Ford Trader flip to EDIT-USE immediately**
  (recolour to Cainos muted ramp, outline `#4F2913`, shadow `#39160A` 30%).
  `town_child` does **not** flip (no child base; adult proportions).
  This breaks family rule §2, so it is the user's call either way, and
  either way it needs in-situ proof at square/well beside Elyra at game size
  before anyone builds on it. Do not silently pick a side in production.

## Custom truly needed (32, grouped by why)

**A. Identity/function — custom regardless of scale decision (13):**
`elyra_keyframe`, `elyra_set` (identity locks + full anim set; one crystal
blade, attack-only shards, A-114), `nia`, `maren`, `millow_repairer`
(named speakers; crank/banner/work/receive frames absent everywhere),
`town_child`, `remnant`, `husk`, `brute` (only if count confirmed — do not
build until then), `portraits_main`, `portraits_side` (derive after sprite
keyframes lock), `dawnbrand_vfx`, `blade_vfx`.

**B. Scale-decision contingent (9):** `alba`, `ford_trader`, `town_smith`,
`town_stall`, `town_farmer`, `town_elder`, `town_keeper`, `town_fisher`,
`town_baker` — custom under 48px family, EDIT-USE if 31px NES accepted.

**C. Landmark/story identity (4, part B):** `inn_hearth` (named landmark,
7×5t square/terrace slot; no base is that size/identity), `sanctuary`,
`resonance_gate` (crank + open/closed states, P0), `banner_shrine`
(small; reuse recoloured Epic banner cloth as component).

**D. Height geometry absent everywhere (6, part C):** south-facing ΔE=1
stairs, shrine/processional steps, natural cliff-face autotile family
(lip/corners/side/variants), waterfall (+ animation), crater-rim cliff part,
E–W switchback stairs **for ΔE=1** (Cainos diagonal flights rise ~96px vs
32px/level; EDIT-USE only if level height is redefined or flight spans
2–3 levels with landing). Height-lane procedural tiles already fill
cliff/stairs/waterfall slots as candidates — custom budget there is
refinement/QC/user verdict, not starting from zero; do not redraw them
until QC says so.

## Merged table — Part A: people / mobs / portraits / icons / VFX (26)

| Role | Slot (natural Watabou / context-first) | Verdict | Fit after | Source (best existing asset — licence) |
|---|---|---|---:|---|
| `elyra_keyframe` | Crater wake + square/well hero slot, beside Nia/Maren | **CUSTOM** | 45 | M2 elyra*/char-candidates + repo elyra candidates; no downloaded identity match — M2 candidate zip (candidate only, no user verdict) |
| `elyra_set` | All Ch1: crater, bent lanes, terrace inn meal, gate/fight | **CUSTOM** | 35 | As keyframe; Andbri adventurer 96px cells body~50px idle/walk only, dagger in hand — Andbri sampler — free commercial ONLY with credit 'Art by andbri', no redistribution |
| `nia` | Crater found-scene, bent lane escort, crank at gate | **CUSTOM** | 42 | NES innkeeper/shepherd 32x32 body31; Jstn villager_woman body22px — No Empty Streets starter (alicefeng) — free personal/commercial, modify/recolor ok, no raw redistribution, credit appreciated |
| `maren` | Sanctuary/road, square/well, banner shrine | **CUSTOM** | 45 | NES town_guard 32x32 body31; Andbri adventurer body~50 idle/walk — Andbri sampler — free commercial ONLY with credit 'Art by andbri', no redistribution |
| `alba` | Terrace inn (Alba's Hearth) door/kitchen, meal table | **CUSTOM** | 64 | NES innkeeper_cream exact role, 152f: idle8/walk8/work8/talk/carry/eat — No Empty Streets starter (alicefeng) — free personal/commercial, modify/recolor ok, no raw redistribution, credit appreciated |
| `millow_repairer` | Bent lane by smithy/terrace workshop, Second Bowl handoff | **CUSTOM** | 58 | Andbri adventurer body~50px 4dir idle/walk; NES blacksmith body31 — Andbri sampler — free commercial ONLY with credit 'Art by andbri', no redistribution |
| `ford_trader` | Ford gate/terrace edge, pack+scales, bent lane arrival | **CUSTOM** | 62 | NES merchant_cream 152f carry/talk/eat; Andbri adventurer — No Empty Streets starter (alicefeng) — free personal/commercial, modify/recolor ok, no raw redistribution, credit appreciated |
| `town_smith` | Smithy forge front, square edge | **CUSTOM** | 64 | NES blacksmith_cream 32x32 body~31px, 152f idle8/walk8/work8/talk/carry/eat/greet — No Empty Streets starter (alicefeng) — free personal/commercial, modify/recolor ok, no raw redistribution, credit appreciated |
| `town_stall` | Square/well market stall, bent lane mouth | **CUSTOM** | 64 | NES merchant_cream 32x32 body~31px, 152f idle8/walk8/work8/talk/carry/eat/greet — No Empty Streets starter (alicefeng) — free personal/commercial, modify/recolor ok, no raw redistribution, credit appreciated |
| `town_farmer` | Orchard/woodland edge plot, irregular fence line | **CUSTOM** | 64 | NES farmer_cream 32x32 body~31px, 152f idle8/walk8/work8/talk/carry/eat/greet — No Empty Streets starter (alicefeng) — free personal/commercial, modify/recolor ok, no raw redistribution, credit appreciated |
| `town_elder` | Square bench by well, terrace step | **CUSTOM** | 64 | NES shepherd_cream (grey recolor) 32x32 body~31px, 152f idle8/walk8/work8/talk/carry/eat/greet — No Empty Streets starter (alicefeng) — free personal/commercial, modify/recolor ok, no raw redistribution, credit appreciated |
| `town_child` | Bent lane/square play loop, orchard edge | **CUSTOM** | 35 | NES prop_child (held prop only); smallest villager body31 adult proportions — No Empty Streets starter (alicefeng) — free personal/commercial, modify/recolor ok, no raw redistribution, credit appreciated |
| `town_keeper` | Ford/gate post, terrace stair | **CUSTOM** | 64 | NES town_guard_cream 32x32 body~31px, 152f idle8/walk8/work8/talk/carry/eat/greet — No Empty Streets starter (alicefeng) — free personal/commercial, modify/recolor ok, no raw redistribution, credit appreciated |
| `town_fisher` | River/ford bank below terrace | **CUSTOM** | 64 | NES fisher_cream 32x32 body~31px, 152f idle8/walk8/work8/talk/carry/eat/greet — No Empty Streets starter (alicefeng) — free personal/commercial, modify/recolor ok, no raw redistribution, credit appreciated |
| `town_baker` | Terrace inn/bakery door, square carry route | **CUSTOM** | 64 | NES baker_cream 32x32 body~31px, 152f idle8/walk8/work8/talk/carry/eat/greet — No Empty Streets starter (alicefeng) — free personal/commercial, modify/recolor ok, no raw redistribution, credit appreciated |
| `remnant` | Resonance gate/field arena, terrace overlook | **CUSTOM** | 40 | Repo remnant candidates (575 hits, old tier); Andbri/Jstn skeleton+slime wrong identity — Repo existing candidate art (own project, provenance/style unverified, candidate only) |
| `husk` | Crater/ford pocket fight, bent lane ambush | **CUSTOM** | 48 | Andbri skeleton body~50 / slime; Jstn skeleton body22 — Andbri sampler — free commercial ONLY with credit 'Art by andbri', no redistribution |
| `brute` | Gate/field heavy (if confirmed) | **CUSTOM** | 38 | Andbri slime/skeleton scaled — Andbri sampler — free commercial ONLY with credit 'Art by andbri', no redistribution |
| `portraits_main` | Dialogue UI: Elyra/Nia/Maren/Alba x4 expr | **CUSTOM** | 50 | Repo ui_portrait_* 512x512 single expr, old style tier — Repo existing candidate art (own project, provenance/style unverified, candidate only) |
| `portraits_side` | Dialogue UI: Repairer/Trader x2 expr | **CUSTOM** | 15 | No repo portraits found for these two — Repo existing candidate art (own project, provenance/style unverified, candidate only) |
| `icons_ch1` | UI/inventory: blade/bowl/banner/marker/crank/thread 32x32 | **EDIT-USE** | 76 | Cainos Icons 32x32: Crystal+Iron Sword, Gear, String, Map/Rune Stone; bowl+banner absent — Cainos Icons — free/commercial, modify ok, no redistribute/resell raw, credit appreciated |
| `dawnbrand_vfx` | Sanctuary/Dawnbrand resonance moment, gate | **CUSTOM** | 48 | Repo vfx_dawnbrand_arc/burst ~570-589x640 old tier; Epic candle/torch glow — Repo existing candidate art (own project, provenance/style unverified, candidate only) |
| `blade_vfx` | Elyra attack overlay 96x96, shards assemble/slash/disperse | **CUSTOM** | 42 | Cainos Crystal icon + repo dual-slash (superseded dual canon) — Cainos Icons — free/commercial, modify ok, no redistribute/resell raw, credit appreciated |
| `dash_afterimage` | Elyra dash, bent lanes/fight 48x64 8dir 4f | **EDIT-USE** | 85 | Derived from Elyra sprite itself (tint/alpha trail) once set locks — Repo existing candidate art (own project, provenance/style unverified, candidate only) |
| `telegraphs` | RED ellipse+wedge, husk/Remnant arena ground | **EDIT-USE** | 80 | Repo cast-enemy-ch1/telegraphs 256x128, 3 colours, husk/remnant/brute variants — Repo existing candidate art (own project, provenance/style unverified, candidate only) |
| `smoke_forge` | Terrace inn chimney + smithy forge glow | **EDIT-USE** | 80 | Village Lite chimney_smoke 256x64 (8f 32x64 exact) + campfire 384x64/glow_fire_flicker_96 — Village Lite Tiny Tileset — free personal/commercial, edit ok, no pack redistribution/NFT, credit appreciated |

## Merged table — Part B: houses / props / environment / interior (13)

| Role | Slot (natural Watabou / context-first) | Verdict | Fit after | Source (best existing asset — licence) |
|---|---|---|---:|---|
| `house_cottage` | Briarford irregular plot on bent lane off Market Green, door S/SE to lane, orchard/woodland edge behind, lower/mid terrace (E1), neighbours varied houses not identical row; footprint ~4x3 tiles, Y-sort feet/base, path to door | **EDIT-USE** | 78 | Cozy Village cottage_a_day.png 176x176 content 114x145 (roof ~60%, stone base+timber gable, door ~1x1.6t) + Cainos props dressing — Cozy: free/commercial, edit ok, no redistribute raw, credit appreciated; AI-generated (PixelLab) disclosed - provenance flag; raw out of repo |
| `house_two_storey` | Briarford mid-terrace (E1/E2) irregular plot facing bent lane near square, taller neighbour to cottages, door to lane, footprint 5x3t | **EDIT-USE** | 72 | Andbri house_timbered.png 160x224 content 159x215 (south gable, stone base, timber upper, door ~1x1.7t) — Andbri: free personal/commercial WITH credit 'Art by andbri' required, no redistribute raw |
| `inn_hearth` | Alba's Hearth ON Market Green/square (well neighbour), landmark high terrace edge E2 overlooking square, wide door+tables outside to square, kitchen chimney smoke, footprint 7x5t canvas 256x288, meal payoff | **CUSTOM** | 58 | Best existing: Cozy shop_a 176 content 135x146 (awning/sign/crates) / M2 houses2 06_inn_tavern_balcony 288x320 / Andbri house — Cozy/Andbri as above; M2 candidate only, no licence issue, user verdict owed |
| `smithy` | Lane bend plot (Watabou grain), forge yard to lane, chimney, anvil/quench outside, wide door, neighbours cottages, E1, footprint ~6x4t | **EDIT-USE** | 71 | Cozy shop_a_day 176 content 135x146 + Cainos barrels/crates + Epic stove/fireplace crop as forge accessory — Cozy + Cainos (free/commercial, modify, no raw redistribute) + Epic RafaelMatos (free/commercial, modify, no repackage) |
| `stall` | Market Green/square edge, facing square/well, keeper behind counter, awning shade, footprint 3x2t canvas 96x96 | **EDIT-USE** | 82 | Jstn market_stall_red.png 96x64 content 94x57 (counter+striped awning+goods) — Jstn-1g: free/commercial, edit/combine ok, credit welcome, raw NOT in public repo (explicit) |
| `sanctuary` | Spine: crater->sanctuary E2 platform, Dawnbrand place, approach stair/ramp, Maren note, footprint ~5x4t canvas 192x192, player interact centre | **CUSTOM** | 52 | Best: M2 houses2 08_shrine_pavilion 224x256 / Cainos Struct arch 80x64+statue/sarcophagus props — M2 candidate only; Cainos as above |
| `resonance_gate` | Spine gate E2 between sanctuary and Remnant/west road, crank mechanism, open/closed states, path through centre, footprint 4x2t canvas 128x160 | **CUSTOM** | 50 | Best: Cainos Struct arch gates 80x64/64x64 + Andbri farm_gate 192x160 — Cainos; Andbri credit required |
| `banner_shrine` | Banner Shrine hill (E2/E3) off west road, raised+fallen states, Maren banner beat, stone base, wind exposure, canvas 96x128 | **CUSTOM** | 58 | Best component: Epic banner_0/2/4/6 32x64 wall banners + Cainos stone props — Epic RafaelMatos free/commercial modify, no repackage |
| `graves` | Tended+leaning markers: sanctuary/shrine edge + Briarford woodland-edge plot, 24x32 each, flowers, Y-sort base | **USE** | 90 | Cainos TX Props tombstones/cross/sarcophagus/statue crops (512x512 sheet, viewed) — Cainos Basic free/commercial, modify, no raw redistribute, credit appreciated |
| `ford_gate` | River/ford edge entry (Ch1 west ford; Watabou seed7 river-east is reference only), keeper post, path through, fence lines to banks, E0/E1, canvas 128x128 | **EDIT-USE** | 72 | Andbri farm_gate.png 192x160 (twin towers+palisade+open doors) centre crop + Modular fence tiles 128x128 — Andbri credit required; Modular Schwarnhild commercial/non-commercial edit ok, no redistribute even modified, credit appreciated |
| `crater_set` | Crater wake start: rim E2->floor E0, scorch centre, broken stone, exit toward sanctuary, canvas/set 512x512, player wake centre | **EDIT-USE** | 74 | Cainos Basic stone ground 256 + Struct cliffs/stairs/arch 512 + Props rocks/rubble + Plant sparse — Cainos as above |
| `terrain_props` | All Ch1: grass/stone/path/water edges, trees 79-113x120-139, bushes, fences, orchard/woodland edges, terraces | **USE** | 92 | Cainos Basic 11 PNGs (grass/stone 256, wall/struct/props/plant 512) - NO houses/roofs in Basic — Cainos as above |
| `hearth_interior` | Alba's Hearth interior: meal table centre, fireplace/hearth north wall, counter/shelves, Alba serve/stir paths, door S, canvas 512x384 | **EDIT-USE** | 78 | Epic Interiors: fireplace_1 128x128, big_rect_table 128x64, benches, drinks_shelf, countertops, banners; mockups 736x384 viewed — Epic RafaelMatos free/commercial, modify, no repackage/redistribute, credit appreciated; clash palette recolour only |

## Merged table — Part C: height (15)

| Role | Slot (natural Watabou / context-first) | Verdict | Fit after | Source (best existing asset — licence) |
|---|---|---|---:|---|
| `Retaining wall (built stone)` | Briarford row y17 x3-39, E1 main over E0 low gardens; also sanctuary E2 platform wall, gate terrace | **EDIT-USE** | 88 | TX Struct.png stone wall blocks (6 variants, moss/cracked) — crop one 32px course + grass lip row — Cainos Basic (itch free/commercial, modify ok, no redistribute, credit appreciated); raw out of repo |
| `Raised house foundation / plinth` | Terrace/main houses on own level; door step south onto lane (height lane steps (6,6)/(15,6)/(29,6) etc); Millow mill knoll plinth | **EDIT-USE** | 85 | TX Struct wall bottom course + TX Tileset Stone Ground top slab; Cainos Props pedestal/altar blocks for door step — Cainos Basic, as above |
| `Terrace fence / edge guard` | E2 terrace lip y7 gaps, lookout x36-39, shrine hill edge, bridge rails N/S | **EDIT-USE** | 78 | Village-Lite fence_h/fence_v/fence_post 32px (day set); alt Modular tiles-fence-32x32 chunky posts — Tiny Tileset Village LITE (free commercial, edit ok, credit appreciated, no redistribute/NFT); raw out of repo |
| `Perimeter palisade (secondary)` | Veywatch E3 post perimeter, shrine/gate enclosure | **EDIT-USE (secondary slots only)** | 74 | Andbri wooden_palisade autotile Wang set 25pc + farm_gate (Tiled .tsx) — Andbri sampler (free commercial BUT credit 'Art by andbri' REQUIRED, no redistribute); raw out of repo |
| `Bridge` | Briarford x0-3 y10-11, deck E1 over river E0 x0-2 (3-tile river, 4-tile/128px span incl bank seat), rails N/S, under-shadow; Millow leat bridge E0; west-road gully bridge | **EDIT-USE (stone bridge; proof in situ required)** | 72 | No bridge asset anywhere in library/M2/repo (filename+sheet search). Combine: TX Struct stone arch x2 (south face) + TX Tileset Stone Ground deck crop + Village-Lite fence rails — Cainos Basic + Tiny Tileset, as above |
| `Ramp (earth/cart)` | Briarford cart ramp x8-9 y17 E1->E0, east ramp (35,10) E1->E2, ford bank ramps x3-4; gate E0->E1, Millow cart ramp, shrine side ramp | **EDIT-USE** | 72 | No ramp asset. Combine: Cozy grass_dirt autotile / M2 trans3-4 dirt edge tiles (path surface) + Cainos Props rocks as edge stones — Cozy Village sample (free commercial, edit ok, credit appreciated, AI-generated art disclosed — provenance flag) or M2 trans (own studio work); Cainos Basic |
| `Stairs E-W side flight (switchbacks)` | West-road switchbacks E2->E0, crater E3->E2 switchback, Veywatch shelves E1/E2 — flights running east-west | **CUSTOM for ΔE=1 spec; EDIT-USE only if level height redefined taller or flight spans 2-3 levels with landing** | 68 | TX Struct diagonal stone stair flights x4 (clean/moss, both directions), ~4 tiles run x 3 tiles rise — Cainos Basic, as above |
| `Stairs south-facing ΔE=1 (main)` | Briarford stairs x11-12 & x29-30 y7, 2 wide, E1 lane y8 -> E2 lane y6, face row 32px; market/ford stairs, ceremonial stair | **CUSTOM** | 58 | No south flight in library. Nearest: Dungeon-LITE stairs-down tile + Jstn dungeon_kit front steps (dark blue-grey dungeon) — Tiny Tileset Dungeon LITE / Jstn starter (both free commercial, edit ok, credit appreciated/not required, raw out of repo; Jstn licence explicitly bans raw in public repo) |
| `Shrine / processional steps` | Banner Shrine E0->E1 landing->E2, straight banner-lined axis; sanctuary south stairs >=3 wide + E1 apron | **CUSTOM** | 60 | Cainos Props altar/pedestal + TX Struct side flight (wrong axis); Jstn front steps nearest axis — Cainos Basic / Jstn, as above |
| `Cliff face (natural)` | Briarford south face row y7 x3-35 + y12 x36-39 drop E2->E1, west side face x35, terrace-over-river x2 y4-6 drop E2->E0; crater rim/terraces, Veywatch shelves | **CUSTOM** | 55 | Andbri wall_cliff-rock 32px (snowy blue-grey, single tile, no lip/corners/side face); Cainos TX Struct is built stone, not natural cliff — Andbri (credit REQUIRED) / Cainos Basic |
| `Waterfall` | Briarford x2 y4-6, 32x96 slot, stream E2 x3 y0-3 -> river E0 + foam y7; Millow leat/wheel drop accent | **CUSTOM** | 40 | No waterfall anywhere. Nearest: Village-Lite water_tile animated strip (flat), Modular tiles-water (flat cyan) — Tiny Tileset / Schwarnhild Modular (free commercial, edit ok, no redistribute/AI-training, credit appreciated) |
| `Drop ledge / cracked lip (secondary)` | Crater E2->E1 drop, west-road shortcut, Veywatch back face | **EDIT-USE** | 74 | TX Struct cracked/moss wall variants + Cainos Props rocks/rubble — Cainos Basic |
| `Gate elevation / arch threshold (secondary)` | Resonance gate E2 threshold, ramp E0->E1 + stairs E1->E2 on gate axis | **EDIT-USE (threshold only)** | 76 | TX Struct stone arch (2 variants) as threshold/underpass face — Cainos Basic |
| `Crater rim / sanctuary platform (secondary)` | Crater E3 rim->E0 floor, sanctuary E2 platform + parapet | **CUSTOM (cliff part) / EDIT-USE (built parts)** | 62 | Retaining EDIT-USE + cliff CUSTOM + fence EDIT-USE composite; corruption-cracked variant from TX Struct cracked wall — Cainos Basic + custom cliff |
| `Millow raised mill / Veywatch high post (secondary)` | Mill E1 knoll over E0 fields/leat; Veywatch E3 platform+tower | **EDIT-USE (height parts); building verdict separate** | 70 | Foundation/plinth + ramp + bridge EDIT-USE; M2 houses2 07_watchtower / 08_shrine_pavilion candidates (own studio, verdict pending) — Cainos/Tiny + M2 own work |

## Asset-sourcing decision tree (role-check-first, 2026-12-30)

Run this **before** any super-custom brief, generation, or redraw — in order,
and record the outcome per role (slot, best asset, licence, fit before/after,
small-edits list, verdict, why-custom if custom):

1. **Named slot first (context-first, Always-Watabou).** Write the slot:
   exact place/plot on the natural Watabou layout (bent lane, irregular plot,
   square/well, orchard/woodland edge, terrace level), neighbours,
   ground/elevation, door/path alignment, footprint/collision/Y-sort,
   scale vs 48px human / 32px tile / door, palette/light/shadow, player
   action there. No named slot = no custom budget (dressing defaults to
   downloaded + small edits). Greybox/measure the slot before fitting art.
2. **Search existing first.** Assets library (all packs, sheets inspected —
   not filename search alone; TX Struct hid walls/stairs/arches), repo art,
   and M2 candidates. M2/repo candidates are candidate-only: no user verdict
   = not counted as fit. Note provenance flags (e.g. Cozy AI-disclosed).
3. **Licence check.** Commercial use? Credit? Raw redistribution? If the
   licence blocks the intended use, the asset is out regardless of fit.
   Hard rules: **Andbri credit "Art by andbri" is REQUIRED** (credits/store
   page) whenever Andbri art is used; **raw store PNGs never enter the
   public repo** (any pack — edited derivatives ship inside game
   builds/patch PCKs only, never as loose PNGs); **Jstn raw art is
   licence-banned from a public repository** explicitly. All other packs:
   credit appreciated/welcome only. Full table: `licences.md`.
4. **Fit score before edits** against the slot (role, perspective,
   scale/proportions, silhouette/identity, animation/state coverage, style).
5. **List the small edits** that would close the gap (definitions below).
   If closing the gap needs a not-small edit, stop: that is the why-custom.
6. **Verdict:** fit after small edits **≥70 and no blocker**
   (perspective/scale/licence/identity) → **USE / EDIT-USE**, no custom.
   Borderline 70–72 passes are conditional: name the proof condition whose
   failure reclassifies to CUSTOM without a new audit.
   Else → **CUSTOM**, with the why written down (which blocker / which
   identity, landmark, function or geometry nothing existing fills).
   Category alone ("it's a house / a stair") never justifies custom.
7. **Proof + QC + verdict, whichever branch:** in-situ proof at game size in
   the named slot (neighbours, terrace, door/path, Y-sort, scale reference)
   + isolated numbered shots; independent QC ≥70 (maker never self-QC;
   blockers fail any score); user look verdict final. Isolated-only proof,
   wrong footprint/door/path/elevation, or neighbour clash = QC blocker.
   Nothing is 100% done without validator + artist review + integration +
   user verdict.

**Small edits (allowed):** recolour / palette-lock to Cainos ramps, outline
to `#4F2913`, shadow/AO `#39160A` 30%, integer scale only, crop/pad to
canvas, combine existing parts, signage/damage/accessories, alignment to
slot/door/path/face row, flip variant, autotile setup from elevation/
neighbour mask.

**Not small (→ custom, or a new asset):** redraw silhouette or identity,
change perspective (iso side walls → south face), non-integer scale/squash,
fix body height/proportions (31px chibi → 48px family), invent missing
animation frames/states (work/crank/banner/open-closed), build a missing
autotile family (cliff lip/corners/side), or assemble flat roof-plan tiles
into a house. If the "edit" is most of the drawing, it is custom — say so
and brief it context-first instead of pretending it is an edit.

## Conflict note (older docs)

WORKFLOW §17 / HANDOFF §20 / CURRENT truth update list houses/inn/smithy,
bridge/cliff/stairs/waterfall etc. as super-custom *categories*, and
HANDOFF §19 / CURRENT list "houses, Elyra/cast keyframes, gate/shrine/
sanctuary, transitions" as the custom-fit exception. This audit narrows
that: `house_cottage`, `house_two_storey`, `smithy`, stone `Bridge` and
`Ramp` are EDIT-USE, so category membership no longer justifies custom —
only a failed role check (step 6) does. The context-first brief/proof rules
for whatever *is* custom are unchanged. Height (§17/§20) and Always-Watabou
(§18/§21) sections stand; this file only adds the sourcing gate in front of
them. Townsfolk scale (flag above) is unresolved and must not be assumed
either way by production lanes.
