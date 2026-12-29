# Eclipsia — Whole-Game Non-Character Model Inventory (plan)

> **HISTORY / SUPERSEDED (stale-info-audit banner 2026-12-30):** This document is from the Unity / 3D / HD-2D era and is **history/variant only — do not follow where it conflicts** with current truth: final game **2D high top-down, Cainos style anchor, Blazium + GDScript, Unity stopped** (Unity APK stopped by user 2026-12-29), whole-sprite chibi no parts/layers, A-114 one crystal blade, Chapter 1 NOT READY / Gate 1A 0/18. Current authority: `studio/HANDOFF-NEW-MUSE.md` → `studio/WORKFLOW-2026-12-29.md` → `studio/CURRENT.md` truth block. Nothing deleted; kept as variant/history.


Status: **planning inventory only. No modelling done, nothing final.**
Date: 2026-12-27. All existing and future items below are **candidates**
candidate only; **no independent art-QC gate** — maker checks + Neonyne look/identity verdict (code that loads/places them gets independent code QC).
Scope: buildings, props, vegetation, ground/terrain materials, arenas,
landmarks, backdrops, dungeon/architecture kits for Ch.1–12.
**Excluded entirely:** characters, enemies, bosses (incl. Gate-Widow,
Ashwing, gods, Elyra/shards), VFX, UI/portraits/icons, dialogue, audio.
Where a boss arena is listed, only its architecture/props are in scope.

Sources (lean): `studio/p0/MODELS-NEEDED-CH1.md` (Ch.1 P0/P1, asset IDs
B/P/V/G), `studio/ch2-ch3/STORY-PACK.md` (Ch.2 Marble Ruin, Ch.3 West
climax, caps), canon grep `ruinlight-design/gdd-canon.md` §7/§7.3.1
(regions/settlements), §8 (roads), §16 (sanctuaries), §18 (optional
dungeons), §22.6/§30/§36 (chapter route West→South→East→North→Center,
open world, diegetic gating), `studio/06-VERTICAL-SLICE-PREP.md` §4.3
(mobile scene envelope). Chapter count/route is the working outline,
not hard canon; region/chapter mapping below follows §22.6 as amended
by §36. Counts and tri budgets are **proposals** unless marked measured.

## 0. Anchors we already have (candidates, none final)

| Anchor | State | Role in this plan | Gap before any reuse |
|---|---|---|---|
| West house `your_files/house-blender-no-textures` | .blend+.glb, **63,244 tris measured**, flat materials, 0 textures | Style/scale anchor + source geometry for Cottage A / West house kit (§2 K-W1) | ~16–40× over house-shell budget: decimate to LOD set, pixel texture, collision proxy, in-engine/device proof. Hero/reference only at current count; which Briarford building it becomes is a look call |
| Trees A/B/C `your_files/tree-3agents` | 3 candidate .blend/.glb; C **1,495 tris measured**, flat colours, no alpha cards | Direction anchor for sage tree + all tree kits (§2 K-VEG) | Pick A/B/C/hybrid (Neonyne look verdict), then pixel texture, LOD, trunk collision, wind data; variants derived from the pick, not three parallel styles |
| Well v3 / stairs v3 `your_files/blender-practice-v3/` | Well 237 meshes/30,916 tris, stairs 164 meshes/17,296 tris (per slice prep) | Proportion reference only | Bevel-heavy, many meshes: join/atlas/decimate or remodel to prop budget; do not copy the pattern into kits |

Everything else in this document is **missing as a 3D model** (exists at
most as a 2D asset-list entry, lore look, or canon place name).

## 1. Budgets (proposals, mobile 3D iso, pixel textures)

Scene envelope (slice prep §4.3, device proof NOT RUN): mid tier
≤120 draw calls / 350–700k tris visible; low ≤80 draws / 120–250k.
Per-model caps below exist so a streamed cell + characters/enemies
(out of scope, separate budget) fits that envelope. LOD1 ≈ 40–60% of
LOD0, LOD2/impostor ≈ 10–25% where listed; small props get no LOD and
rely on culling/instancing. Collision is always a cheap proxy
(box/capsule/steps), never the render mesh.

| Category | LOD0 tris | Notes |
|---|---|---|
| House / small building shell | 1,500–4,000 | Modular kit assembly, shared atlas; roof/door/window/chimney as kit pieces, not baked per house |
| Landmark building (inn, shrine, guild hall, archive wing) | 2,500–6,000 | One per settlement max at top of range |
| Capital hero piece (main gate, forge stack, archive tower, Threnos gate) | 4,000–8,000 | ≤2–3 per capital; everything behind it is kit/backdrop |
| Gate / arch / bridge / lift structure | 2,000–5,000 | Walkable collision; moving parts (lift platform, gate doors) separate meshes |
| Arena architecture set (whole set, excl. boss) | 6,000–15,000 | Reuses region kit; unique spend only on silhouette + telegraph-readable floor |
| Sanctuary (shrine + crystal + plinth) | 2,000–4,000 + crystal 200–600 | One base kit, region dressings; white crystal = sanctuary/Elyra only |
| Street/farm/market prop | 100–900 | Instanced; shared prop atlas per region |
| Small dressing (crate, pot, grave stone, sign) | 50–300 | No LOD; merge/instance aggressively |
| Hero tree | ≤1,500 | Anchor C measured 1,495; trunk capsule only |
| Scatter vegetation instance | 20–200 | Alpha-card/clump, GPU-instanced, impostor/LOD at distance |
| Rock / rubble / ruin chunk | 100–1,200 | 3–5 shapes per region, scaled/rotated, never one repeated hero rock |
| Backdrop / vista silhouette | 500–3,000 per vista | Flat-shaded low-detail shells; never playable geometry |
| Ground material set | — (texture set) | Seamless pixel albedo+normal (+rough/emissive where needed) on terrain geometry; terrain mesh budget set by streaming design, TBD |
| Dungeon room shell piece | 500–2,000 | Handcrafted room kit, region-skinned (§18) |

Texture discipline: one shared pixel-texture atlas per region kit +
one global corruption atlas + one global marble/sanctuary atlas;
variants are palette/trim swaps on the atlas, not new textures per
building. Corruption is purple emissive language everywhere; white
crystal never used as generic decoration; banner + small red
cross ≤1 per prop, West/church only (D14: warm ink-black field +
red cross + gold trim; D14 heraldry stands, not reverted; **blue/navy allowed per D21 — no-blue rule removed, no navy purge**).

## 2. Reuse-kit strategy (the whole-game multiplier)

Rule: **build kits, dress regions.** A new region should be ~60–70%
reused geometry with new palette/trim/roof/vegetation dressing and
only ~30–40% genuinely new meshes (its capital hero pieces, signature
props, signature vegetation, ground set). No region gets a bespoke
version of a crate, fence, stairs, or market stall.

| Kit | Contents (built once) | Reused as |
|---|---|---|
| K-CORE Architecture | Wall segments (straight/corner/door/window), floor slab, stairs, terrace wall, arch, column (tall/ruined/fallen), roof frames (gable/hip/flat), door, window lit/unlit, chimney, awning, balcony, fence run+gate, bridge span+rails | Every region; region identity from material atlas + roof profile + trim pieces |
| K-CORE Props | Crate, barrel, sack, pot, table, bench, lamp post, signpost, notice board, cart (hand/trader), market stall frame, well, banner pole, route marker, grave stone, firewood stack, haystack, repair bench | Every settlement; goods/dressing swaps tell the region story |
| K-SANCT Sanctuary | Plinth/steps, shrine frame, floating white crystal, offering bowl, pool ring, cleansing-state swap (corrupted↔clean), fast-travel marker | All sanctuaries incl. corrupted/pool variants; region dressing only (cloth, stone tint) |
| K-RUIN Ruin/war | Broken wall, rubble piles ×4, crater rim, war remains cluster (non-graphic helmets/shields/spears), broken banner, fallen statue parts, relic plinth (empty/looted states) | Battlefield, Aldenmere, abandoned kingdoms (South), Threnos, dungeon dressing |
| K-CORR Corruption | Spike cluster, pool disc/edge, vein strip (wall/floor), stained-base decal geometry, rift shard cluster, black-ice slab (North skin), drought-crack strip (South skin), crystal-vein strip (East skin) | One geometry family, region skins; severed/cleansed state = swap or scale-down, authored per §36.4 |
| K-VEG Vegetation | Trunk set ×3, canopy blobs ×4, pine, dead tree, bush, tufts, ivy patch, reeds, crop rows; alpha-card scatter system, wind data, impostor LOD | Region species = trunk/canopy/palette recombinations; only signature trees are new (sage, orchard, thorn, pale pine, dead Center trees) |
| K-GROUND Terrain | Terrain chunk streaming, path/road spline dressing, edge/transition blends, cliff pieces, stream/river pieces, ford/shore pieces | Material sets per region (§3–§7); geometry shared |
| K-BACK Backdrop | Distant capital silhouettes, mountain/lake/coast horizon shells, god-seat silhouettes | Vista only; replaced by real kit when a place becomes playable |
| K-DUN Dungeon | Room shells (rect/round/corridor/door/stairs/pit/bridge), trap/telegraph floor pieces, reward plinth, entrance portal frame | §18 optional dungeons, region-skinned; profiles are data, not new models per dungeon |
| K-STATE State variants | Before/after pairs: looted↔laid-down, corrupted↔cleansed, dry↔flowing, frozen↔melted, cold-forge↔lit-forge, occupied↔abandoned | Built as swaps on the same base mesh wherever the story changes a place (Ch.2 statue, Ch.3 pool/grave, Ch.5 springs, Ch.7 thaw, Ch.10 cold forges, epilogue garden) |

Variant axes, in order of preference (cheapest first): palette/atlas
swap → trim/dressing swap → roof/profile swap → scale/rotation/mirror
→ damage/state swap → new mesh (last resort, needs a named reason).
Interiors: **no interior models in Ch.1 list; whole-game interior
scope is undecided.** This plan budgets zero interiors and flags a
decision gate before Ch.2 production: if authored interiors are
approved, add one K-INT dressing kit (~20 pieces: hearth, bed, shelf,
table set, counter) reusing exterior shells — do not build per-house
interiors.

Manifest discipline (story pack caps): ≤80 manifest assets per
chapter, denominator brief before production. Model batches below are
sized to fit inside that cap alongside characters/enemies/VFX/UI;
if a batch would breach it, dressing variants slide a chapter, hero
pieces do not.

## 3. Batch Ch.1-rest — West opening (Briarford, battlefield, Millow, Veywatch)

Ch.1 P0 slice non-character subset first (proves the street), then P1
rest. IDs are Ch.1 asset-list IDs from MODELS-NEEDED-CH1.md.

### 3a. P0 slice (non-character part)

| Model | Count | Tris each | Kit / anchor |
|---|---|---|---|
| Cottage A (B3) + recolour/roof variants | 1 hero + 2–3 variants | 1.5–4k shell | K-W1 from house anchor, decimated |
| Inn (B4), blank hanging sign separate mesh | 1 | 2.5–5k | K-CORE + landmark dressing |
| Alba cottage B (B5, thatched) | 1 | 1.5–4k | K-W1 thatch roof variant |
| Briarford shrine/sanctuary (B2) + floating crystal | 1 | 2–4k + crystal | K-SANCT base build |
| Sage tree (V1) + scale/rotation variants | 1 hero + 2–3 | ≤1.5k | K-VEG from tree anchor pick |
| Street prop kit: well P13, market stall P17, lamp P16, fence+gate P14/P15, banner pole P5, route marker P10, crates/barrels P18, shared table P23 | 8 | 100–900 | K-CORE Props base build |
| Ground set: plaza cobble G10, grass G6, stone path G8, worn road G9, sanctuary marble G11, grass/plaza edge G18 | 6 material sets + terrain | — | K-GROUND base build |

P0 non-character total: ~13 model groups / ~17 meshes + 6 ground sets.

### 3b. P1 Ch.1 full (rest)

| Group | Models | Count | Tris each |
|---|---|---|---|
| Battlefield/route | Western shrine B1 (K-SANCT dress), chokepoint gate B7, broken wall B9, crater P1, columns P2–P4, war remains P7, spear cluster P8, broken banner P6, corruption spike P9, rock P11, rubble P12 | 13 | 200–2.5k; gate/shrine 2–4k |
| Briarford rest | Workshop B6, east gate B8, terrace wall B10, stone steps B11, signpost P19, cart P20, carry pot P24, grave stone P22 | 8 | 100–3k |
| Millow + Veywatch + Aldenmere approach | Farmhouse B12, barn B13, Veywatch post B14, sealed gate B15 (corruption staining at base only), repair bench P25, trader cart P26, haystack P21 | 7 | 300–5k; sealed gate 3–6k hero |
| Vegetation | Orchard tree V2, dead tree V4, herb garden V6 hero; pine V3, bush V5, tufts V7/V8, ivy V9, reeds V10, wheat V11 scatter | 3 hero + 6 scatter | trees ≤1.5k; scatter 20–200/instance |
| Ground rest | G1–G5, G7, G12–G17, G19–G20: battlefield ash/dirt, marble, boss-arena floor, corruption ×2, cliff, stream, ford | 14 material sets | — |
| Aldenmere vista backdrop B16 | Distant ruined-capital silhouette (not playable in Ch.1) | 1 | 500–3k backdrop |

Ch.1-rest total: ~42 model groups + 20 ground sets cumulative.
Exit state: K-CORE, K-SANCT, K-RUIN, K-CORR, K-VEG, K-GROUND, K-BACK
all exist in West skin; every later region is a re-skin + signature set.

## 4. Batch Ch.2 — The Marble Ruin (Millow / Aldenmere / Marble Ruin / Gate-Widow arena)

Story drivers (story pack §2): Millow herb run, Aldenmere gate road,
gate shrine misused by relic scavengers, Marble Ruin, Gate-Widow
climax (masonry over Nia's position, cracked bell), statue laid down
as grave marker, road reopens. Aldenmere counts as Ch.2's settlement;
≤80 manifest cap; West POIs growing toward 32–47 by Ch.3 close.

| Sub-batch | Models (new unless marked reuse) | Count | Tris each |
|---|---|---|---|
| Millow deepening | Herb-drying racks, irrigation channel pieces, mill/waterwheel shell (village landmark), grain store, ford stepping stones, herb-run path markers | 6 | 200–3k |
| Aldenmere outer districts | Marble house shell (ruined + scavenger-occupied variants), plaza fountain (dry), broken colonnade run, grand stair, relic-trader stall dressing (reuse stall frame), scavenger camp kit (tent, lean-to, cook fire, relic crates), district gate/arch, street shrine niches | 9 groups + variants | 1.5–5k; colonnade/stair 2–4k |
| Gate road | Toll/waystation shell, broken bridge span (repair state), road shrine (misused: relic piles, price-board prop), milestone set, cart wreck | 5 | 300–4k |
| Marble Ruin (interior of ruin, open-air) | Ruin hall shell (roofless), statue plinths (empty/looted/laid-down states), relic vault door, fallen dome chunk, marble rubble set (reuse K-RUIN, marble skin), grave-name wall section | 6 | 800–5k |
| Gate-Widow arena (architecture only) | Main gate structure (hero, doors separate), bell frame/tower + cracked bell prop (state: intact→cracked→silent), arena floor with telegraph-readable rings, falling-masonry chunk set (telegraph props, instanced), shield-position cover pieces, laid-down statue grave-marker plinth + flowers state | 6 groups | gate 4–8k hero; rest 200–2.5k; set ≤15k |
| Sanctuary/ground delta | Aldenmere-approach sanctuary dressing (if grandfathered per story pack), marble plaza/road ground sets, inner-street corruption pool set (reuse K-CORR), grass-through-marble transition | 1 dressing + 4 ground sets | — |
| Vegetation delta | Marble-ruin ivy/vine set (reuse), plaza plane trees (sage variant), relic-garden herbs | 3 | ≤1.5k / scatter |

Ch.2 total: ~36 new model groups + 4 ground sets; ~60% reuse of Ch.1
kits by placed instance. B16 backdrop is retired/replaced by real
outer-district geometry as areas open (keep far silhouette for inner
Aldenmere until/unless it becomes playable).

## 5. Batch Ch.3 — What the Dead Leave (West delta only)

Story drivers (story pack §3): Veywatch scout presence, corrupted
sanctuary pool (Severance), Briarford-edge dusk climax (never plaza),
grave at Briarford. No new settlement, no new side quest; this is a
small state-variant batch, deliberately cheap.

| Models | Count | Tris / notes |
|---|---|---|
| Corrupted sanctuary pool: pool ring + anchored corruption growths + severed/cleansed state swap | 1 set | K-SANCT + K-CORR; cleansing persists (state swap, not new mesh) |
| Veywatch escalation dressing: scout tents, register desk/ledger prop, cordon posts + rope, signal brazier | 4 | 100–900, reuse camp kit |
| Briarford-edge climax set: edge-of-village fence/field pieces, bell post + fire brands (villagers' bell+fire), scorched-ground decal set | 4 | 100–1.5k; no corruption dressing in plaza |
| Nia's grave: grave stone variant (from P22), flower/herb dressing, small bench, path worn to grave (ground blend) | 1 set | 50–500; persists Ch.9 return |
| West field POI fill (toward 32–47): ruin pockets, shrine niches, war-remains clusters, herb patches, ford/shore pieces — all kit instances, ≤3 new dressing props | 3 new + instances | Scatter/props budget |

Ch.3 total: ~12 new groups, mostly state variants. West kit is now
complete; no further West building until Ch.9 return leg.

## 6. Batches Ch.4–12 by region (signature sets on shared kits)

Route per canon §22.6/§36: South Ch.4–5 → East Ch.6 → North Ch.7 →
Inland Sea shore Ch.8 → West grave + church lands Ch.9 → East return
Ch.10 → Center Ch.11–12. Each region batch = capital set + 3
settlements (canon §7.3.1) + wilderness/POI kit + vegetation set +
ground set + arena/god-seat architecture. Settlements are kit
assemblies with 2–4 signature pieces each, never bespoke villages.

### 6a. South — Kharum / Thornpaw / Slowriver / Dustmarket (Ch.4 Kingdom of Dust, Ch.5 The Ember Remnant)

Look: dry badlands + warm forest, amber earth, river-teal water/shade
accents (palette only). Corruption: drought-cracks, thorn growth.

| Group | Models | Count | Tris each |
|---|---|---|---|
| Kharum Gathering (seasonal capital) | Clan tent shells ×3 sizes, communal-pot fire circles, story-fire ring, hunt-law totem/bone arch, banner rows (clan colours; blue/navy allowed per D21), empty-gathering state (tents struck, bones/banners remain) | 7 groups + state | 300–3k |
| Thornpaw Camp | Hunting-camp shelters, drying racks, tracking-marker set, thorn palisade | 4 | 200–2k |
| Slowriver Hollow | Hollow/tree-house shells, shrinking-river bank pieces, storyteller circle, reed beds (reuse), dry-channel set → flowing state (Ch.5 springs return) | 5 + state | 300–3k |
| Dustmarket | Caravan wagons ×2, market awnings (reuse stall), dust-road toll arch, rumour notice wall | 4 | 300–2.5k |
| Abandoned kingdom ruins (South) | Sandstone ruin shells (K-RUIN re-skin), broken aqueduct spans, dry fountain/plaza | 4 | 1–5k |
| Wilderness/POI | Badlands rock/mesa set, thorn thicket, drought-crack strips (K-CORR skin), spring source pieces, shade-tree (signature), warm-forest canopy set, Ashkar hunt-standard marker props (Ch.5, architecture/prop only) | 8 | 100–1.5k |
| Ground set | Badland earth, cracked dry ground, warm-forest floor, riverbank/sand, caravan road, spring/wet ground, ash-ember ground | 7 sets | — |
| Sanctuary dressing | South shrine dressing (bone/cloth/amber stone) on K-SANCT | 1 | — |

South total: ~33 new groups + 7 ground sets.

### 6b. East — Karadun / Emberstep / Liftgate / Goldspine Roost (Ch.6 Fortresses of Stone; Ch.10 return delta)

Look: mountains, deep valleys, ancient fortresses; slate, ember
orange, dragon gold. Corruption: crystal veins through stone.
Gameplay architecture: vertical terraces, lifts, negotiated gates.

| Group | Models | Count | Tris each |
|---|---|---|---|
| Karadun Forge-City | Terraced housing shells ×2 (slate), guild hall (landmark), forge stack + chimney set (lit/cold states), high gate (dragon-negotiation gate, hero), terrace walls/ramps (reuse, slate skin), ember channel pieces | 7 groups + state | 1.5–6k; high gate 4–8k |
| Emberstep | Smithy terrace shell, forge hearth set, crystal-work bench, forge-bread oven prop | 4 | 300–3k |
| Liftgate | Lift towers ×2 heights, lift platform (moving mesh), counterweight/chain set, bridge spans (reuse + iron skin), engineer scaffold kit | 5 | 500–5k |
| Goldspine Roost | Roost terraces/perches (architecture only), offering plinth, gold-vein rock set, high-pass gate (closed state Ch.9 → reopened Ch.10) | 4 + states | 500–4k |
| Fortresses/wilderness | Ancient fortress shells ×2 (ruined/held), valley bridge, mine entrance + spoil heaps, crystal-vein strips (K-CORR skin), pine-slope set (K-VEG re-skin), scree/rock set | 7 | 300–5k |
| Ground set | Slate terrace, forge ash, mountain path, scree, valley grass, mine dirt, ember-lit stone | 7 sets | — |
| Sanctuary dressing | East shrine dressing (slate/ember/gold trim) | 1 | — |
| Ch.10 delta (return) | Cold-forge state set (reuse), public-defence plaza dressing, fear/barricade props, reopened-pass dressing | 3 + states | 100–2k |

East total: ~28 new groups + 7 ground sets (Ch.6), +3 groups Ch.10.

### 6c. North — Lirathen / Palewood / Exile's Rest / Tidewatch + Inland Sea (Ch.7 Frozen Archive, Ch.8 Inland Sea)

Look: dense ancient forest, snow valleys, frozen lakes; pale mint,
white, deep pine. Corruption: frozen black ice, memory echoes
(architecture/prop language only; echoes themselves are VFX/characters,
out of scope).

| Group | Models | Count | Tris each |
|---|---|---|---|
| Lirathen Archive-City | Archive tower/wings (landmark, on frozen lake), pale housing shells ×2, frozen-lake plaza + ice paths, memory-keeper hall shell, black-ice preservation slabs/vaults | 6 groups | 1.5–6k; archive 4–8k hero |
| Palewood | Pine village shells (snow roofs), healer/scholar house dressing, herb-drying set (reuse Millow), snow-laden pine (signature) | 4 | 300–3k |
| Exile's Rest | Rough exile shelters, palisade/watch platform, distrust-cordon dressing | 3 | 200–2k |
| Tidewatch Shore + Inland Sea (Ch.8) | Tide-guide shore houses, dock/jetty set, beached boats ×2, lighthouse/beacon shell, shore rocks, inland-sea horizon backdrop, Eclipse Memory shore arena architecture (standing stones/ring, floor) | 7 | 300–4k; arena set ≤12k |
| Wilderness/POI | Ancient pine forest set, forgotten ruin shells (K-RUIN snow skin), frozen waterfall, ice-cave entrance, meltwater stream set (thaw state Ch.7), bloom scatter (post-cleansing state) | 6 + states | 100–2.5k |
| Ground set | Snow, pine-forest floor, frozen lake ice, black ice, meltwater/mud, shore sand/shingle, archive marble-pale | 7 sets | — |
| Sanctuary dressing | North shrine dressing (pale stone/mint cloth) + frozen/corrupted state | 1 + state | — |

North total: ~27 new groups + 7 ground sets.

### 6d. Ch.9 — West grave + church lands (return leg)

Story drivers (§36.3): grave prologue, Maren returns, Corvin (boss
excluded), Selene takes power, records opened. Church lands lie on the
old exodus road between North and East. Mostly reuse + one new
settlement-scale set.

| Models | Count | Notes |
|---|---|---|
| Briarford return dressing: grave revisited state, village change props (reuse West kit) | 2 | State variants, no new buildings |
| Church lands: pantheon church shell (landmark; shrines of eight gods as architecture niches), chapter house, records/archive annex (opened state), pilgrim hostel shells ×2 (K-CORE re-skin), cordon/gate set (reuse Veywatch), register office dressing | 7 groups | 1.5–6k; church 4–8k hero |
| Exodus-road set: waystation shells, shrine kitchens, bridge camps (canon §7.2.1) — built here, back-ported as POI dressing to all regions | 4 | 300–3k |
| Hollow Choir arena architecture: choir stalls/ring, bell set (reuse Ch.2 bell language), floor | 1 set | ≤12k, boss excluded |
| Ground delta: church plaza, pilgrim road, tended graveyard | 3 sets | — |

Ch.9 total: ~14 new groups + 3 ground sets.

### 6e. Center — Threnos / Garden Rows / Asha's Sanctuary / Crater Market (Ch.11 Capital of Ruin, Ch.12 Corpse of God + epilogue)

Look: ash-white marble, gold, purple; dead forest, enormous craters,
dimensional rifts. Most dangerous region; story-locked diegetically.
Finale architecture only — Aevon/entity are characters/bosses, excluded.

| Group | Models | Count | Tris each |
|---|---|---|---|
| Threnos ruined divine capital | Ash-white marble shells ×3 (mixed-culture districts: human/elf/beastfolk/dwarf/artificial-being household dressings on shared shells), grand plaza + names-on-wall sections, pantheon shrine row (eight niches), broken dome/towers, storm-rift gate (Ch.11 arena architecture, hero), crater-rim streets | 9 groups | 1.5–6k; rift gate 4–8k |
| Garden Rows | Artificial-being family farmhouses (reuse shells + garden dressing), ration-garden rows, communal pot set (reuse South), irrigation (reuse Millow) | 3 | 300–3k |
| Asha's Sanctuary | Sanctuary-keeper refuge shells, defence wall/gate set, shared-meal hall dressing, K-SANCT grand dressing | 4 | 1–5k |
| Crater Market | Crater bowl terrain pieces, scavenger/pilgrim stalls (reuse), dangerous-pocket rift dressing | 3 | 300–3k |
| Wilderness/POI | Dead forest set (signature), crater set ×3 sizes, rift shard clusters (K-CORR grand skin), reality-distortion architecture (tilted/floating ruin chunks, authored placements), ancient battlefield grand set (K-RUIN scale-up), corpse-anchor depths architecture (finale approach: vast rib/vault forms as environment, no body/boss model) | 7 groups | 200–6k |
| Finale/epilogue states | Absorption aftermath set (corruption receded state), memorial/garden epilogue: garden spread dressing, quiet-meal table set (reuse), tended Threnos paths — **not** a restored empire | 3 state sets | Dressing budget |
| Ground set | Ash-white marble, crater ash, dead-forest floor, rift-scorched ground, garden soil, memorial grass/flowers | 6 sets | — |

Center total: ~29 new groups + 6 ground sets.

### 6f. Cross-game systems (build once, skin per region)

| System | Models | When |
|---|---|---|
| Optional dungeons (§18) | K-DUN room kit ~14 pieces + entrance frames ×5 region skins + reward plinth; handcrafted rooms, random arrangement is data | First profile with Ch.4–5 (South skin), re-skin per region thereafter; no per-dungeon models |
| Roads/bridges network (§8) | Ancient road dressing, broken/tolled/contested bridge states, waystations (Ch.9 set back-ported) | Ch.2 gate road first, extend per region |
| Coast/lakes/rivers | Shore, dock, ford, waterfall, lake-edge pieces (K-GROUND) | West coast POIs Ch.3 fill; full set North Ch.8 |
| Night/emissive variants | Emissive window/lamp/crystal materials on existing meshes — **no new geometry** | With each kit, validated in-engine |
| Backdrops | Per-capital vista shells (Aldenmere B16 first), mountain/lake/coast horizons, god-seat silhouettes | Ahead of each region; retire as playable geometry lands |

## 7. Region set summary (build checklist per region)

| Region | Buildings (signature) | Props (signature) | Vegetation (signature) | Ground sets |
|---|---|---|---|---|
| West (Ch.1–3, 9) | Cottage/inn/workshop, farmhouse/barn, Veywatch post, Aldenmere marble shells, gates (sealed/main), church (Ch.9) | Well, market stall, banner pole, relic stalls, grave stones, herb racks | Sage tree, orchard, wheat, herb garden, reeds | 20 Ch.1 + 4 Ch.2 + 3 Ch.9 |
| South (Ch.4–5) | Clan tents, hollow houses, caravan wagons, sandstone ruins | Communal pots, hunt totems, drying racks, hunt-standard markers | Shade tree, thorn thicket, warm-forest canopy | 7 |
| East (Ch.6, 10) | Terraced shells, guild hall, forge stacks, lift towers, high/pass gates, fortresses | Forge hearths, crystal benches, scaffolds, offering plinth | Slope pines, crystal-vein growths | 7 |
| North (Ch.7–8) | Archive-city, snow-roof shells, shore houses, beacon, docks | Black-ice slabs, boats, tide markers | Snow pine, ancient forest, thaw blooms | 7 |
| Center (Ch.11–12) | Threnos marble shells, shrine row, rift gate, refuge/market shells | Names-on-wall, ration gardens, rift clusters | Dead forest, epilogue garden | 6 |

## 8. Totals (planning estimate, not a commitment)

| Batch | New model groups | New ground sets | Reuse share (placed instances) |
|---|---|---|---|
| Ch.1 P0 slice (non-char) | ~13 | 6 | — (kit founding) |
| Ch.1 rest (P1) | ~42 | 14 | ~40% |
| Ch.2 Marble Ruin | ~36 | 4 | ~60% |
| Ch.3 West delta | ~12 | 0–1 | ~85% |
| South Ch.4–5 | ~33 | 7 | ~65% |
| East Ch.6 (+Ch.10 delta) | ~31 | 7 | ~65% |
| North Ch.7–8 | ~27 | 7 | ~65% |
| Ch.9 church lands | ~14 | 3 | ~70% |
| Center Ch.11–12 | ~29 | 6 | ~60% |
| Dungeons/cross-game | ~19 | — | skins only after first |
| **Whole game** | **~255 new groups** (≈380–450 individual meshes incl. variants/states) | **~55 material sets** | — |

Per-chapter model groups stay well inside the ≤80 manifest cap,
leaving room for characters/enemies/VFX/UI in the same chapter.
If scope must shrink, cut in this order: backdrop fidelity → POI
dressing variants → settlement signature props → dungeon skins.
Never cut: sanctuary kit, arena floor readability, state-variant
pairs the story shows changing, ground transition sets.

## 9. Production order (dependencies, not dates)

1. **Anchor verdicts first:** tree A/B/C pick, house-as-Cottage-A look,
   pixel-texture density on a decimated house + one tree, in-engine at
   iso on device. No kit production before maker checks + Neonyne look verdict
   — every later region inherits these two anchors.
2. **Kits in West skin:** K-CORE, K-SANCT, K-VEG, K-GROUND → P0 slice
   street → K-RUIN/K-CORR/K-BACK → Ch.1 rest. Gate 1A/Ch.1 denominator
   governs; nothing here authorises skipping it.
3. **Ch.2:** Aldenmere outer + Marble Ruin + Gate-Widow arena
   (arena floor/telegraph readability before gate hero detail);
   retire B16 backdrop piecewise. Interior-scope decision gate here.
4. **Ch.3:** state-variant batch only; West POI fill from existing kits.
5. **South → East → North:** each region = ground set + vegetation
   signature + capital hero pieces first (silhouette/landmark read),
   then settlement dressing, then POI fill. Dungeon kit first profile
   alongside South.
6. **Ch.9 church lands + exodus-road set** (back-port waystations as
   POI dressing), **Ch.10 East states** (cold forges, reopened pass).
7. **Center last:** Threnos shells → rift gate arena → finale depths
   architecture → epilogue garden states. Center reuses every kit;
   its unique spend is scale and the dead-forest/rift signatures.
8. **Every batch:** LOD + collision proxy + atlas + state variants ship
   with the model, not after; in-engine iso capture + device proof
   before the batch is called candidate-ready; makers never self-QC.

Open decisions for Neonyne/coordinator (not assumed above): tree and
house anchor verdicts; interior scope; Banner Road sanctuary
demote-vs-grandfather (affects Ch.2 sanctuary dressing count);
Aldenmere inner city playable vs permanent backdrop; dungeon first
profile timing; terrain/streaming mesh budget (sets ground geometry
caps). Final/production status: maker checks + Neonyne look verdict; no art-QC gate.
