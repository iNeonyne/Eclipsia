# Eclipsia — Chapter 1 Asset List (Ashes of the West)

> **Historical candidate/spec description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Elyra appearance wording below (incl. mechanical gloves/armour dress) is not the current lock.

Date: 2026-12-27 · Updated 2026-12-27: **detailed lore look per asset**
(Neonyne: "Make sure the assets list include very detailed look from the lore").
Status (updated 2026-12-27): **No QC for art (Neonyne, 2026-12-27, "No need for qc for art"):** art does not wait for an independent art-QC verdict to be used/promoted; candidate art that passes maker quality/consistency/cut/fringe checks is **usable / production-usable**. Neonyne's identity/look verdict still wins and can reject/reopen any asset. This supersedes the independent art-QC / strictly-final art gate for **art only**; code review, playthrough, device and listening proof gates, and publish/send/spend, canon/identity and resume-after-stop gates, remain unchanged. Gate 1A still 0/2, Chapter 1 not ready. Current Chapter 1 art for the
116/116 ids (+ variations, UI kit, Elyra/cast) is usable/production-usable;
manifest `status` promoted to `usable` (test-only manifests left alone).
Supersedes the earlier "list + test candidates only — no entry is final" line.
Sources: canon `gdd-canon.md` (Ch.1 spine §29.5/§30.7, West §7.3.1, boss §17.1,
Second Bowl §31, shard law §32), roadmap doc 06 (Gate 1A, caps), layout
`scripts/world/west_layout.gd` (West 3400×1500) + `briarford_small_area.gd`,
village list `your_files/village-assets/ASSET_LIST.md` (Briarford detail, reused).

**Chapter 1 scope:** wake in crater → first fight → meet Nia/Maren → Western
Shrine sanctuary / Dawnbrand Arc / Dual Blades → naming → banner road →
Remnant boss → corruption-sealed gate opens → Briarford first meal → close.
Branches: Millow, Veywatch Post (major POI/outpost, not full settlements),
Banner Road shrine point, graves secret, corruption-front secret, Briarford
ford/orchard, Second Bowl side quest. Aldenmere = vista + sealed gate only.
Church does not surface in Ch.1; Tomas/Vey do not speak in Ch.1.

## Asset rules (Neonyne, 2026-12-27) — apply to EVERY entry

- **Keep sprites separate.** Each object is its own transparent PNG.
  **Don't bake lights or shadows into the art; leave the ground shadow out**
  (runtime/contact shadow is a separate sprite, never part of the object).
- **Consistent light direction: upper-left light** on every asset, deep
  blue-green shade on right/underside, so runtime lighting looks right.
- **Manifest `variant` field:** every asset row carries `variant: day` as the
  only value for now. Night/emissive later = adding rows, not restructuring.
- **Key background colour chosen per asset (Neonyne 2026-12-27):** generate on a clean plain key background whose colour is opposite / absent from the subject, so cutouts stay easy. White only when subject has no white/pale parts (bad for white crystal/marble/hair); magenta/green key when subject lacks that colour (never magenta where purple corruption/scarf must survive, never green for foliage); black only when subject has no dark cloak/roof. Record key colour in manifest.
- **Default cut route — combined pixfix chroma + despill/choke (Neonyne 2026-12-27, "Use it"):** (1) generate on the per-asset key colour above; (2) cut with pixfix chroma-key so the key is removed everywhere, including enclosed holes flood-fill cannot reach — e.g. magenta: `tools/bin/pixfix --no-config process in.png out.png --chroma-key FF00FF --chroma-tolerance 0.25 --no-quantize --grid-size 2 --overwrite` (substitute the asset's key hex; tune tolerance up for a noisy key — the 0.05 default left heavy residue in testing; `--remove-bg` mode is NOT the default for saturated keys); (3) despill/choke pass after pixfix: choke edge pixels carrying a strong key-colour tint (~1 px bite, up to 2 passes), despill/unmix the key colour in a ~2 px edge band while protecting matching subject colours, then trim to a binary-alpha (0/255) transparent PNG. Validate fringe + interior key-colour counts (target 0) and dark/light/saturated previews before calling it an asset. Evidence (shrine HQ on magenta, 2026-12-27): combined = 0 fringe / 0 interior magenta, ~1.4 s/image; pixfix alone = 701 fringe / 20 interior; flood-fill alone = 7,682 interior magenta left in enclosed gaps. Caveats: pixfix grid-2 snap slightly pixelates detail and choke trims thin tips — inspect thin detail, never choke harder to fix a loose key. Flood-fill alone or another route only when combined fails, with the reason recorded; rembg/BiRefNet was deleted 2026-12-27 and is not the route.
  shadow blob, no text, no watermark (ground tiles are the only exception:
  flat 2:1 diamond filling the frame edge-to-edge, seamless).
- **Quality: HIGH / production quality only** — final-asset standard, no
  placeholders, no low-detail/geometric/flat sprites, no blurry or soft
  edges. Every generation must aim for reference-level clustered detail.
- Style: high-detail isometric pixel art, clustered hand-painted pixel
  masses, neutral midday daylight upper-left, NOT sunset, NOT golden hour, rich saturated colour, crisp
  pixel edges. West look: warm cracked stone, white marble ruins, navy
  banners, green nature reclaiming, lived-in village warmth.
- Palette semantics: white = crystal/sanctuary only; purple = corruption
  only (never in Briarford plaza); navy = banners/route; red = danger/eyes
  only, not decoration. No blue outfit on Elyra.
- Scale anchor: Elyra ≈112 px tall in game. Generate large (≥1024 px
  subject), downscale in conversion, never upscale. Pivot = bottom-front
  footprint point unless stated. Lossless PNG, no mipmaps.
- No placeholders, no duplicate packs — hash-check before creating, one
  canonical copy. Modular parts assembled in-game.
- Audio is **not** in this list (art only); existing audio files are kept.

**Priority:** P0 = main-quest spine, cannot ship Ch.1 without it ·
P1 = village/branches/side quest · P2 = dressing/density, deferrable.
Roadmap cap note: doc 06 proposes ≤100 manifest entries for shipped Ch.1;
this list is 116 entries, so ~16 P2 entries are the defer/cut pool if the
cap is frozen as proposed. Enemy role→family mapping is still unrecorded
(doc 06 Q-0) — roles below are what code/canon name, family count TBD.


## Lore look bible — Chapter 1 / West (canon-derived, apply to EVERY entry)

Source: canon §7.3.1 West, §7.5–7.6, §11 corruption, §13 cast, §16 sanctuaries,
§26 Elyra, §31 Second Bowl, §32 shard law; art bible §4 palette semantics.
Where canon is silent, detail below is **working design direction** (materials/
wear/dressing), never a new story fact, name, symbol meaning or reveal.

- **Region identity — grief + ordinary life:** post-Exodus majority-human West
  living among a fallen kingdom. Every scene mixes mourning (ruins, graves,
  war remains, faded heraldry) with continuing life (bread, herbs, laundry-
  warm windows as emissive later, tended gardens, repaired tools). Never
  pure grimdark, never cosy fantasy with the war erased.
- **Aldenmere / old kingdom material language:** white/pale marble, warm
  cracked limestone, gold sanctuary fittings, grand plazas, classical
  columns/pediments/arches. Ruin = centuries of weather + nature reclaiming
  (moss, ivy, grass in seams), not fresh battle scorch everywhere; scorch/
  ash is reserved for crater, arena and corruption fronts.
- **Village material language (Briarford/Millow):** whitewashed plaster,
  warm fieldstone, dark timber framing, thatch or muted terracotta tile
  (roof plane only), brick chimneys, plank doors, iron bands/rings, clay
  pots, woven baskets/sacks, herb bundles. Hand-repaired, patched, lived-in;
  no pristine theme-park cottages, no navy roofs/awnings/walls.
- **Heraldry / symbols:** navy banner/cloth with a **heraldic red cross**
  (small, ≤2% of a prop; vivid navy ≤10%, max one navy banner per prop) =
  West/Aldenmere route + church-adjacent signage. It is guidance, not
  decoration — do not scatter navy/red masses. No white-crystal emblem on
  banners (white crystal belongs to Elyra/sanctuaries only). No readable
  text, runes or invented god sigils on signs/plaques (blank boards; text
  stamped in code if ever needed). Church does not surface in Ch.1: no
  church cast, processions, inquisitor gear or pantheon iconography beyond
  Alba's quiet village priestess dress and old route banners.
- **Seraphine / Radiance (secret protection):** warm white-gold light,
  gold sanctuary fittings, tended white flowers, a slightly-too-warm pool
  of light at shrines/Alba's table. Clues only — **no Seraphine figure,
  face, wings, feather emblem or labelled shrine to her in Ch.1.**
- **Sanctuaries:** white marble + gold + floating **white** crystal over a
  basin, navy cloth accent, vines/white flowers; healing/repair/rest/fast-
  travel place, safe radius readable at a glance. Dawnbrand resonance =
  Radiance white-gold answering white shards, never purple/red.
- **Corruption (outside entity overwriting the world, §11):** dark purple/
  violet glossy pools, veins, spikes and seams; unnatural growth, distorted
  silhouettes, remnant soldiers replaying the war. Not an element, never
  white/gold/red-crystal, never in Briarford plaza or Alba's home. Purple
  on Elyra is scarf/lining only and must read cloth, not corruption.
- **Elyra / shards (§26/§32):** C Battlefield Wanderer hood off, white bob,
  red eyes/gems only, thin gold halo + round gold ear units, tattered black
  cloak, purple scarf/lining only, black armour dress, mechanical gloves/
  boots; weapons are countable flying **white** shards with visible gaps,
  no hilt/grip/solid blade. No blue outfit, no red/purple/gold crystals.
- **People / culture:** Briarford = bread + herb soup, orchard/ford, shared
  table, Alba's ordinary kindness; Millow = farming that feeds Briarford,
  grain/herbs, repair of scavenged relics; Veywatch = small scout
  waystation, orders + doubt, not evil/fortress. Minorities are normal:
  beastfolk traders passing through, artificial-being repairers (free
  people, families — not robots-as-servants, not Elyra's siblings).
  Species concentration is never exclusive; no region-uniform costumes.
- **Food / Second Bowl (§31):** bread loaves, herb soup pot, bowls, shared
  bench table = the emotional centre. Food looks simple, hot, handmade;
  no feast, no meat banquet, no tavern excess. Carry pot is heavy/lidded
  with cloth handles; steam is a separate sprite.
- **Nature reclaiming:** clustered green grass, ivy, moss, white/yellow
  wildflowers growing through cracked stone = grief becoming renewal.
  Dead/pale vegetation only at corruption front; lush green never inside
  corruption pools.
- **Colour law recap:** white = Elyra crystal/sanctuary; purple =
  corruption (cloth scarf excepted); navy+red cross = route/heraldry;
  red = eyes/gems/telegraphs/heraldic cross/muted roof only; gold =
  halo/sanctuary/Radiance edge. Original colours kept (Resurrect-64 is a
  guide only, no hard palette lock — Neonyne 2026-12-27).

## Counts

| Category | Entries |
|---|---:|
| Ground | 20 |
| Buildings / structures | 16 |
| Props | 26 |
| Vegetation | 11 |
| Characters | 10 |
| Enemies / boss | 7 |
| VFX / telegraphs | 12 |
| UI / portraits / icons | 14 |
| **Total** | **116** |

---

## 1. Ground (20) — seamless 512×256 diamonds, pivot centre

| # | Asset | Description | Where / priority |
|---|---|---|---|
| G1 | `west_ground_warm_cracked` | Warm tan cracked stone slabs, hairline cracks, dust in joints, sparse dry grass in cracks, bright top-left, blue-green shade bottom-right **Lore look:** old Aldenmere battlefield paving, warm limestone slabs split by centuries, dust + dry grass in joints; grief underfoot, no scorch except near crater/arena. | Battlefield base field · P0 |
| G2 | `west_ground_cracked_marble` | Pale white-grey marble paving, broken corners, moss in seams, faint gold vein **Lore look:** divine/kingdom marble paving, pale warm white, gold vein remnant, moss seams; sanctuary/ruin pockets only, never village street. | Ruin pockets, shrine approach · P0 |
| G3 | `west_ground_dirt_light` | Pale dry packed dirt, small pebbles, faint wheel ruts **Lore look:** commoners' packed-earth track between fields, wheel ruts from Millow grain carts, pebbles + straw flecks. | Banner-road fields · P1 |
| G4 | `west_ground_dirt_mid` | Warm brown dirt, scattered stones, dry tufts at edges **Lore look:** battlefield soil churned long ago, now dry tufts + small stones; muted brown so war remains/props read. | Battlefield patches · P0 |
| G5 | `west_ground_dirt_dark` | Dark rich soil, damp sheen top-left, root flecks **Lore look:** tended dark garden/ford-bank soil, damp sheen, root + herb flecks; ordinary-life fertility, no corruption tint. | Gardens, ford banks · P1 |
| G6 | `west_ground_grass` | Lush clustered green grass blades, tiny white/yellow wildflowers, darker green patches **Lore look:** Briarford living green, clustered blades + white/yellow wildflowers; renewal after grief, brightest green in Ch.1. | Briarford base field · P0 |
| G7 | `west_ground_grass_edge` | Thinner reclaiming grass over cracked stone, stone showing through **Lore look:** nature reclaiming cracked kingdom stone, grass winning over marble/limestone; the West in one tile. | Ecotone bands everywhere · P0 |
| G8 | `west_ground_stone_path` | Worn grey-tan flagstone road, rounded stones, moss joints, cracked stones **Lore look:** old kingdom road still used by villagers/traders, worn flagstones, moss joints, cart-polished centre. | Main road 300,860→3050,760 · P0 |
| G9 | `west_ground_road_worn` | Road edge material: packed dirt + broken flagstones fading out **Lore look:** road shoulder where kingdom paving fails into dirt; broken flagstone teeth, dry grass, route still readable. | Road shoulders · P0 |
| G10 | `west_ground_plaza` | Warm cobblestone plaza paving, rounded stones, moss in joints **Lore look:** Briarford plaza cobbles, warm rounded stones polished by feet/market days, moss only at edges; no purple, no heraldry inlay. | Briarford plaza ellipse 2960,750 · P0 |
| G11 | `west_ground_sanctuary` | Smooth white marble sanctuary floor, gold inlay ring lines, soft warm light **Lore look:** sanctuary apron marble, smooth pale stone + thin gold inlay rings; safe-radius read, white/gold only. | Both sanctuary aprons · P0 |
| G12 | `west_ground_boss_floor` | Dark ash-stone arena floor, radial crack pattern, quiet centre for telegraphs **Lore look:** remnant arena ash-stone, radial cracks from old impact/corruption, quiet centre so telegraphs own the colour. | Remnant arena 2100,700 · P0 |
| G13 | `west_ground_ash` | Grey ash field, scorched flecks, dead grass wisps **Lore look:** ash field at corruption front, grey scorched flecks + dead wisps; transition tile, never village ground. | Arena approach, pool rims · P0 |
| G14 | `west_ground_cliff` | Rocky cliff-top stone, stratified warm rock, sparse grass lip **Lore look:** north cliff-top warm stratified rock, sparse grass lip; boundary reads as terrain, not invisible wall. | North boundary band · P1 |
| G15 | `west_ground_corruption` | Dark purple corruption pool surface, glossy, lighter purple swirls, scorched rim **Lore look:** outside-entity corruption pool, glossy dark purple + lighter violet swirls, scorched rim; overwriting the world, not magic water. | 5 pools + south band · P0 |
| G16 | `west_ground_corruption_deep` | Near-black purple deep corruption, brighter violet veins, crystal flecks **Lore look:** deep corruption centre, near-black purple + violet veins + dark crystal flecks; strongest wrongness, boss/sealed-gate areas. | Pool centres, south band · P0 |
| G17 | `west_ground_grass_dirt_edge` | Half grass / half dirt diamond, organic wobbly boundary, seamless straight edges **Lore look:** organic seam where meadow meets track; wobbly boundary, no grid edge, reclaiming not landscaped. | Material seams · P1 |
| G18 | `west_ground_grass_plaza_edge` | Half grass / half cobblestone, wobbly boundary, moss creep **Lore look:** plaza cobbles surrendering to grass at village edge; moss creep, tended centre vs wild rim. | Plaza edge · P1 |
| G19 | `west_ground_stream` | Clear blue-green stream water, foam flecks, visible pebble bed, flow lines **Lore look:** Briarford ford stream, clear blue-green water over pebbles, foam flecks; clean life-giving water, no purple sheen. | Ford stream · P1 |
| G20 | `west_ground_ford_gravel` | Shallow wet gravel ford bed, stones above waterline, wet sheen **Lore look:** shallow ford gravel, wet stones above waterline, cart/foot crossing wear; trader route made visible. | Ford crossing · P1 |

## 2. Buildings / structures (16) — pivot bottom-front footprint

| # | Asset | Description | Size / where / priority |
|---|---|---|---|
| B1 | `west_shrine_western` | First sanctuary: white marble stepped plinth, two columns + broken pediment, floating white crystal cluster over basin, gold trim, one navy cloth with small heraldic red cross, vines/white flowers **Lore look:** Western Shrine sanctuary: white marble plinth/columns/broken pediment, floating white crystal over basin, gold fittings, one navy cloth with small heraldic red cross, vines + white flowers; Dawnbrand resonance place, Seraphine warmth hinted only by light. | ≈190 px · 620,560 · P0 |
| B2 | `west_shrine_briarford` | Same sanctuary language, warmer/lived-in: flower offerings, lantern hooks, tended vines, no purple **Lore look:** Briarford sanctuary, same marble/gold/white-crystal language but tended daily: flower offerings, lantern hooks, swept steps, no purple; village heart, not church monument. | ≈190 px · 2920,620 · P0 |
| B3 | `west_house_cottage_a` | Whitewashed plaster + warm stone cottage, tiled roof, chimney, round door, flower-box windows, ivy **Lore look:** Briarford cottage, whitewashed plaster + warm stone, muted terracotta tile roof, flower boxes, ivy, patched plaster; ordinary life among ruins. | ≈210 px · 2780,460 · P0 |
| B4 | `west_house_inn` | Two-storey inn, timber-framed upper floor, hanging sign bracket (blank), wide door, lanterns, plaza landmark **Lore look:** Briarford inn/common house, timber-framed upper floor, blank hanging sign, wide welcoming door, lanterns; travellers/traders, no tavern excess. | ≈240 px · 3050,430 · P0 |
| B5 | `west_house_cottage_b` | Thatched-roof cottage, moss patches, brick chimney, climbing roses, firewood stack, stone door step — Alba's house candidate **Lore look:** Alba's thatched cottage candidate, mossy thatch, brick chimney, climbing roses, firewood, herb bundles by door; first-meal home, warmest house in Ch.1. | ≈220 px · 2820,1040 · P0 |
| B6 | `west_house_workshop` | Stone ground floor, wide open timber doors, dark interior + workbench silhouette, shingled roof, dormer, herb bundles **Lore look:** village workshop, stone base + wide timber doors, dark interior with bench silhouette, shingles, herb bundles; repair culture, scavenged parts, no forge-glow baked in. | ≈200 px · 3100,1020 · P1 |
| B7 | `west_gate_chokepoint` | Weathered stone gate in broken wall, heavy timber doors ajar, navy banner, rubble at foot **Lore look:** old kingdom chokepoint gate, weathered stone + broken wall, heavy timber doors ajar, one faded navy banner with small red cross, rubble; diegetic blocker with visible cause. | ≈190 px · 1250,560 · P0 |
| B8 | `west_gate_village_east` | Welcoming village gate: two stone pillars + lanterns, timber lintel, open doors, ivy/white flowers, one navy cloth with small heraldic red cross **Lore look:** Briarford east gate, welcoming stone pillars + lanterns, timber lintel, ivy/white flowers, one navy cloth with small heraldic red cross; village threshold, not fortress. | ≈210 px · 3260,760 · P1 |
| B9 | `west_wall_broken` | Broken white marble wall segment, arched window opening, ivy, rubble — visible-cause blocker **Lore look:** broken white-marble kingdom wall, arched opening, ivy + rubble; fallen Aldenmere grandeur at human scale. | ≈110 px · chokepoint/boundaries · P0 |
| B10 | `west_terrace_wall` | Flagstone retaining-wall run, moss, top lip, 2:1 diagonal, tiles end to end **Lore look:** flagstone terrace retaining wall, moss + worn lip, hand-laid village/kingdom repair; elevation with a cause. | ≈48 px tall run · shrine terrace · P1 |
| B11 | `west_stone_steps` | Wide worn stone steps, five treads, mossy edges **Lore look:** wide worn stone steps, five treads, mossy edges, centre polished by feet; shrine-terrace circulation. | ≈96 px wide · path→terrace · P1 |
| B12 | `west_millow_farmhouse` | Farming-village house: stone + timber, thatch, grain sacks, herb drying rack **Lore look:** Millow farmhouse, stone + timber + thatch, grain sacks, herb drying rack; the village that feeds Briarford. | ≈200 px · Millow POI · P1 |
| B13 | `west_millow_barn` | Timber barn, wide doors, hay loft opening, cart tracks wear, ivy **Lore look:** Millow timber barn, wide doors, hay loft, cart-track wear, ivy; grain/hay storage, no red barn paint. | ≈190 px · Millow POI · P1 |
| B14 | `west_veywatch_post` | Small scout waystation: stone watch platform/tower, one navy banner with small heraldic red cross, lantern, supply crates — not evil, not fortress **Lore look:** Veywatch scout waystation, small stone watch platform, one navy banner with small heraldic red cross, lantern, supply crates; orders + doubt, explicitly not evil, not a fortress, no church cast in Ch.1. | ≈220 px · Veywatch POI · P1 |
| B15 | `west_aldenmere_gate_sealed` | Grand marble city gate, sealed, one faded navy banner, corruption staining at base, diegetic story lock **Lore look:** Aldenmere sealed grand gate, marble + one faded navy banner with small red cross (max one banner per prop), corruption staining only at base; ruined capital warning, story lock with visible cause. | ≈260 px · Aldenmere approach · P1 |
| B16 | `west_aldenmere_vista` | Distant ruined capital silhouette backdrop layer: marble towers/plazas, broken domes, haze — background only, not walkable **Lore look:** distant Aldenmere silhouette, marble towers/broken domes/plazas in haze; fallen post-Exodus capital, backdrop only, no walkable detail, no king's palace glamour. | Wide backdrop · horizon · P2 |

## 3. Props (26) — pivot bottom-front centre unless stated

| # | Asset | Description | Size / where / priority |
|---|---|---|---|
| P1 | `west_prop_crater` | Awakening crater rim: cracked warm stone ring, scorched centre, small white crystal flecks, grass reclaiming edge **Lore look:** awakening crater, cracked warm stone ring, scorched centre, tiny white crystal flecks, grass reclaiming rim; Elyra arrived here, cause unexplained in Ch.1. | ≈96 px · 300,920 spawn · P0 |
| P2 | `west_prop_column_tall` | Standing white marble column, capital intact, vines, gold band remnant **Lore look:** standing Aldenmere marble column, capital intact, vines, faint gold band; classical kingdom grandeur. | ≈190 px · battlefield · P0 |
| P3 | `west_prop_column_ruined` | Broken marble column, jagged top, fallen capital beside it, vines **Lore look:** broken marble column, jagged top, fallen capital, vines; grief + reclaiming in one prop. | ≈120 px · ruins · P0 |
| P4 | `west_prop_column_fallen` | Fallen column drum lying horizontal, moss top, cracked rings **Lore look:** fallen column drum, moss top, cracked rings; battlefield obstacle/cover, long footprint. | ≈56 px, long footprint · battlefield · P1 |
| P5 | `west_prop_banner` | Tall pole + crossbar, long navy banner, small heraldic red cross, cloth folds, frayed hem, gold finial **Lore look:** banner-road pole, long navy banner with small heraldic red cross, frayed hem, gold finial; route guidance, one banner only, no crystal emblem. | ≈150 px · banner road · P0 |
| P6 | `west_prop_banner_broken` | Snapped banner pole leaning, torn faded navy cloth trailing (small red cross remnant only emblem), splintered wood **Lore look:** snapped banner pole, torn faded navy cloth trailing with small red cross remnant, splintered wood; fallen kingdom, route memory fading. | ≈104 px · battlefield · P1 |
| P7 | `west_prop_war_remains` | Non-graphic soldier remains cluster: rusted helmets, shield, broken sword in ground, tattered cloth, grass through **Lore look:** non-graphic war remains: rusted helmets, shield, broken sword in ground, tattered cloth, grass through; thousands implied by reuse, never gore. | ≈64 px · battlefield/graves · P0 |
| P8 | `west_prop_spear_cluster` | Cluster of planted rusted spears/lances, tattered undyed pennant strips **Lore look:** planted rusted spears/lances with tattered pennant strips (undyed cloth only; no extra navy banners); battlefield grave-marker feel. | ≈96 px · battlefield · P1 |
| P9 | `west_prop_corruption_spike` | Dark purple crystal spikes erupting from cracked earth, violet glow cracks — corruption only **Lore look:** corruption spikes, dark purple crystal erupting from cracked earth, violet glow cracks; outside-entity growth, never white crystal. | ≈118 px · pools/sealed road · P0 |
| P10 | `west_prop_route_marker` | Carved stone route marker, navy paint band, carved arrow/notch glyph (no crystal emblem), moss base **Lore look:** carved stone route marker, navy paint band + simple carved arrow/notch glyph, moss base; guidance without readable text or invented sigils. | ≈120 px · road forks · P0 |
| P11 | `west_prop_rock` | Warm grey rock cluster, moss top-left, small stones at foot **Lore look:** warm grey field rock cluster, moss top-left, small stones; West plains geology, ford/edge dressing. | ≈52 px · edges/ford · P1 |
| P12 | `west_prop_rubble_large` | Marble rubble pile, broken blocks, dust, grass tufts **Lore look:** marble rubble pile, broken kingdom blocks, dust, grass tufts; ruin pockets + arena approach. | ≈56 px · ruins/arena approach · P1 |
| P13 | `west_prop_well` | Stone village well, timber posts + shingled cap, rope + bucket, moss, water glint **Lore look:** Briarford stone well, timber posts + shingled cap, rope/bucket, moss, water glint; daily-life centre, clean water. | ≈110 px · Briarford plaza · P1 |
| P14 | `west_prop_fence_straight` | Rustic fence run, four uneven posts, two rails, moss/ivy, 2:1 diagonal, tiles end to end **Lore look:** rustic village fence, uneven posts + two rails, moss/ivy; gardens/yards, hand-made not military palisade. | ≈64 px tall, 128 run · yards/gardens · P1 |
| P15 | `west_prop_fence_gate` | Garden gate in short fence run, arched rail, diagonal brace, iron ring, slightly ajar, white flowers **Lore look:** garden gate, arched rail, diagonal brace, iron ring, slightly ajar, white flowers; welcome, not defence. | ≈80 px · yard entrances · P2 |
| P16 | `west_prop_lamp_post` | Iron lamp post, curved arm, warm amber glass lantern, stone base, ivy foot **Lore look:** iron lamp post, curved arm, amber glass lantern (emissive separate later), stone base, ivy foot; village care after dark. | ≈120 px · plaza/road bends · P1 |
| P17 | `west_prop_market_stall` | Market stall: counter, four posts, cream-and-rust striped awning, bread/herbs/pots/apples, sacks below **Lore look:** market stall, cream + muted rust awning (no saturated red mass), bread/herbs/pots/apples, sacks; Briarford trade + food culture. | ≈130 px · plaza · P1 |
| P18 | `west_prop_crates_barrels` | Two iron-banded barrels, three stacked crates, grain sack, clay amphora, straw/moss **Lore look:** barrels/crates/grain sack/clay amphora, iron bands, straw/moss; scavenger/village storage, patched + reused. | ≈70 px · dressing · P2 |
| P19 | `west_prop_signpost` | Wooden signpost, two blank arrow boards (no readable text), lantern hook **Lore look:** wooden signpost, two blank arrow boards, lantern hook; no readable text, route choice made physical. | ≈110 px · lane forks · P2 |
| P20 | `west_prop_cart` | Wooden handcart, two big wheels, hay + sacks load, handles resting **Lore look:** wooden handcart, big wheels, hay + sacks, handles resting; Millow-to-Briarford food route. | ≈90 px · lanes/Millow · P2 |
| P21 | `west_prop_haystack` | Round golden haystack, centre pole, pitchfork leaning **Lore look:** golden haystack, centre pole, pitchfork; Millow harvest that feeds Briarford. | ≈110 px · Millow/farm edge · P2 |
| P22 | `west_prop_grave_stone` | Tended grave: rounded headstone, white flowers, small lantern — gentle, not spooky **Lore look:** tended grave, rounded headstone, white flowers, small lantern; gentle mourning, graves secret, never spooky/horror. | ≈56 px · graves secret/Briarford · P1 |
| P23 | `west_prop_shared_table` | Shared meal table: long wood table, soup pot, bread loaves, bowls, benches — first-meal/Second Bowl centre **Lore look:** shared meal table, long wood table, herb soup pot, bread, bowls, benches; first meal + Second Bowl emotional centre, simple handmade food. | ≈90 px · Alba's/Briarford · P0 |
| P24 | `west_prop_carry_pot` | Heavy lidded soup pot with cloth handles, steam wisp separate — Second Bowl carry item **Lore look:** heavy lidded soup pot, cloth handles, steam separate; Second Bowl carry item, care made heavy. | ≈40 px · quest item · P1 |
| P25 | `west_prop_repair_bench` | Repairer's workbench: tools, cart wheel, scavenged relic parts, oil lamp **Lore look:** Millow repair bench, tools, cart wheel, scavenged relic parts, oil lamp; artificial-being repairer culture, mending not gear-crafting. | ≈80 px · Millow · P1 |
| P26 | `west_prop_trader_cart` | Ford trader's pack cart: covered goods, hanging herbs, scales, sacks **Lore look:** ford trader pack cart, covered goods, hanging herbs, scales, sacks; beastfolk/minority trader presence normal in West. | ≈100 px · ford · P1 |

## 4. Vegetation (11) — pivot trunk/base front, no ground patch

| # | Asset | Description | Size / where / priority |
|---|---|---|---|
| V1 | `west_veg_tree_sage` | Large village/battlefield tree: gnarled trunk/roots, clustered leaf masses, yellow-green top-left, blue-green shadow right **Lore look:** great West tree, gnarled trunk/roots, clustered leaf masses, yellow-green top-left, blue-green shade; shade for road/plaza, older than the village. | ≈170–260 px · plaza/road · P0 |
| V2 | `west_veg_tree_orchard` | Small apple tree, red apples in clustered leaves, ladder leaning **Lore look:** orchard apple tree, red apples small in clustered leaves, ladder; Briarford food + ordinary kindness (red = fruit only, small). | ≈170 px · orchard/yards · P1 |
| V3 | `west_veg_tree_pine` | Tall pine, layered dark-green needle clusters, straight trunk **Lore look:** tall pine, layered dark-green needles; north treeline boundary, colder/darker than village green. | ≈190 px · north treeline · P2 |
| V4 | `west_veg_tree_dead` | Leafless gnarled dead tree, pale bark, crow branch **Lore look:** dead gnarled tree, pale bark, crow branch; corruption front only, life withdrawn. | ≈180 px · corruption front only · P1 |
| V5 | `west_veg_bush_flowers` | Round flowering bush, pink/white blossom clusters, stones at foot **Lore look:** flowering bush, pink/white blossom clusters, stones; tended house corners, renewal. | ≈64 px · house corners/fences · P2 |
| V6 | `west_veg_herb_garden` | Herb bed: dark soil rows, clustered herbs, tiny purple/white flowers, plank edging, watering can **Lore look:** herb garden bed, dark soil rows, clustered herbs, tiny white/purple flowers (natural purple, small — not corruption), plank edging, watering can; Alba/Maren herbal world. | 160×80 bed · Alba/yards · P1 |
| V7 | `west_veg_grass_tuft` | Small grass tuft scatter decal, clustered blades, seed heads **Lore look:** grass tuft scatter, clustered blades + seed heads; reclaiming density without noise. | ≈32 px · ground density · P2 |
| V8 | `west_veg_flower_patch` | Wildflower patch decal, white/yellow/pink clusters **Lore look:** wildflower patch, white/yellow/pink clusters; meadow renewal, cleansing preview. | ≈32 px · meadows/plaza edge · P2 |
| V9 | `west_veg_ivy_overlay` | Climbing ivy/vine overlay piece for walls/columns, leaves + tendrils, transparent gaps **Lore look:** ivy/vine overlay, leaves + tendrils, transparent gaps; nature reclaiming marble/timber, modular. | ≈96 px · ruins/houses · P2 |
| V10 | `west_veg_reeds` | Stream reeds + cattails cluster, wet base stones **Lore look:** ford reeds + cattails, wet base stones; clean stream life. | ≈64 px · ford banks · P2 |
| V11 | `west_veg_wheat` | Golden wheat sheaf patch, clustered stalks, poppies **Lore look:** golden wheat patch, clustered stalks + poppies; Millow fields feeding Briarford. | ≈64 px · Millow fields · P2 |

## 5. Characters (10) — identity-locked, same style family/scale, pivot feet centre

Sprite sets = idle/walk 4-direction + action poses as one manifest entry each.
Per-character consistency is a hard rule; side-by-side check before batches.

| # | Asset | Description | Priority |
|---|---|---|---|
| C1 | `char_elyra_body` | Elyra C Battlefield Wanderer, hood off/down: short white bob, red eyes/gems, thin gold halo, round gold ear units, tattered black cloak, purple scarf/lining only, black armour dress, mechanical gloves/boots. Idle/walk/dash/hurt/down + attack poses. **Shards NOT baked in** (C2) **Lore look:** Elyra C hood-off identity lock: white bob, red eyes/gems, thin gold halo, round gold ear units, tattered black cloak, purple scarf/lining only, black armour dress, mechanical gloves/boots; person first, weapon second; shards separate. | P0 |
| C2 | `char_elyra_shards` | White crystal shard set as separate layer: countable discrete shards, visible gaps, orbit + Dual Blades arrangement frames — never a solid weapon, no hilt/grip (§32) **Lore look:** countable flying white shards, visible gaps, orbit + Dual Blades arrangements; §32 law — never solid blade, hilt, grip or red/purple/gold crystal. | P0 |
| C3 | `char_nia` | Nia: brave young girl, village clothes, herb pouch, expressive idle/walk/talk poses **Lore look:** Nia, brave stubborn village girl, practical Briarford clothes, herb pouch, expressive poses; she names Elyra — warmth + courage, no princess/church dress. | P0 |
| C4 | `char_maren` | Maren Holt: travelling healer man, worn coat, herb satchel, staff, kind tired face **Lore look:** Maren Holt, travelling healer man, worn coat, herb satchel, staff, kind tired face; suspects from forbidden texts, confirms nothing in Ch.1, no corrupted arm yet (that cost is later). | P0 |
| C5 | `char_alba` | Sister Alba: warm village priestess, simple robes/apron, bread/herb basket poses **Lore look:** Sister Alba, warm village priestess of Seraphine, simple robes + apron, bread/herb basket; non-political ordinary kindness, no church regalia/pantheon iconography. | P0 |
| C6 | `char_millow_repairer` | Millow Repairer (unnamed, quest-scene only): work apron, tools, artificial-being repairer look per canon minorities **Lore look:** Millow Repairer, quest-scene only, work apron + tools, artificial-being repairer (free person, family/work life implied); mends tools/carts/relics, not a robot servant. | P1 |
| C7 | `char_ford_trader` | Ford Trader (unnamed, quest-scene only): travel cloak, pack, scales **Lore look:** ford Trader, quest-scene only, travel cloak + pack + scales; minority trader presence normal, Second Bowl ledger role. | P1 |
| C8 | `char_villager_woman` | Ambient Briarford/Millow woman, village dress, basket — silent ambient, no speaking role **Lore look:** ambient Briarford/Millow woman, village dress + basket, silent; mixed everyday population, no speaking role. | P2 |
| C9 | `char_villager_man` | Ambient village man, work clothes, tool/bucket poses **Lore look:** ambient village man, work clothes + tool/bucket, silent; farming/repair labour. | P2 |
| C10 | `char_villager_child` | Ambient village child, simple tunic, play/idle poses **Lore look:** ambient village child, simple tunic, play/idle, silent; ordinary life continuing. | P2 |

## 6. Enemies / boss (7) — pivot feet centre, purple corruption distinct from white crystal

| # | Asset | Description | Priority |
|---|---|---|---|
| E1 | `enemy_swarm_husk` | Small corrupted husk, hunched, purple crystal growths, fast scuttle poses **Lore look:** small corrupted husk, hunched, dark purple crystal growths, fast scuttle; corruption overwriting a living thing, never white crystal. | P0 |
| E2 | `enemy_remnant_soldier` | Front-line remnant soldier endlessly replaying war: rusted armour, shield + sword, purple seams **Lore look:** remnant soldier endlessly replaying the war, rusted armour, shield + sword, purple seams in cracks; grief as enemy, faded navy cloth remnant allowed small. | P0 |
| E3 | `enemy_rusher` | Lean corrupted rusher, elongated limbs, lunge poses, red danger accent **Lore look:** lean corrupted rusher, elongated limbs, lunge poses, red only as telegraph/danger accent; distorted geography in body form. | P0 |
| E4 | `enemy_shield_remnant` | Heavy remnant with tower shield of fused marble/armour, slow advance **Lore look:** heavy shield remnant, tower shield of fused marble/armour, slow advance; Aldenmere defence replaying forever. | P1 |
| E5 | `enemy_caster` | Corrupted caster, floating purple shards (never white), cast poses **Lore look:** corrupted caster, floating dark purple shards (never white, never Elyra-like), cast poses; corruption mimicking power wrongly. | P1 |
| E6 | `enemy_bruiser` | Large corrupted bruiser, crystal-plated arms, slam poses **Lore look:** large corrupted bruiser, purple crystal-plated arms, slam poses; monstrous transformation, readable silhouette. | P1 |
| E7 | `boss_corrupted_remnant` | Ch.1 boss: towering corrupted battlefield remnant, fused armour/one tattered navy banner/spears, purple core, phase 66%/33% damage states, signature attack poses **Lore look:** Ch.1 boss corrupted battlefield remnant, towering fused armour/one tattered navy banner (small red cross remnant)/spears, dark purple core, 66%/33% damage states; the war itself refusing to rest, exact design not canon-locked. | P0 |

## 7. VFX / telegraphs (12) — separate transparent PNGs, no baked ground shadow

Telegraph rule: drawn shape = strike shape, readable by shape/value/motion
at phone size, grayscale-safe backup cue, ≥0.45 s floor.

| # | Asset | Description | Priority |
|---|---|---|---|
| F1 | `vfx_dawnbrand_arc` | Dawnbrand Arc: golden-white shard arc slash, discrete shard segments in the arc **Lore look:** Dawnbrand Arc, golden-white Radiance slash made of discrete white shard segments; sanctuary resonance, never solid sword arc. | P0 |
| F2 | `vfx_dual_slash` | Dual Blades basic-chain slash arcs, white shard trails, 3-hit variants **Lore look:** Dual Blades slash arcs, white shard trails in 3-hit variants; countable shards even in motion. | P0 |
| F3 | `vfx_dash_trail` | Dash afterimage/shard streak, white + faint purple scarf echo **Lore look:** dash afterimage, white shard streak + faint purple scarf echo (cloth purple, not corruption). | P0 |
| F4 | `vfx_hit_spark` | Hit impact: white shard sparks + small crystal flecks, enemy-hit variant **Lore look:** hit spark, white shard sparks + crystal flecks; enemy-hit variant keeps purple corruption flecks separate. | P0 |
| F5 | `vfx_sanctuary_resonance` | Sanctuary glow ring, rising white motes, Dawnbrand resonance burst **Lore look:** sanctuary resonance ring, rising white motes + white-gold Dawnbrand burst; Seraphine warmth as light only. | P0 |
| F6 | `vfx_corruption_pulse` | Corruption pool pulse/tendril overlay, purple glow creep (animated frames) **Lore look:** corruption pulse/tendril overlay, purple glow creep; outside-entity overwriting, animated, never elemental. | P1 |
| F7 | `vfx_telegraph_circle` | Filled circle telegraph, edge ring + fill, danger red/purple **Lore look:** circle telegraph, danger red/purple fill + bright edge + shape cue; drawn = strike, grayscale-safe. | P0 |
| F8 | `vfx_telegraph_cone` | Cone telegraph matching sweep strike volume, rotatable **Lore look:** cone telegraph matching sweep volume, rotatable; shape/value/motion readable at phone size. | P0 |
| F9 | `vfx_telegraph_line` | Line/lane telegraph matching charge/projectile path **Lore look:** line/lane telegraph matching charge/projectile path; no decorative red elsewhere diluting it. | P0 |
| F10 | `vfx_telegraph_ring` | Ring/donut telegraph, safe centre clearly readable **Lore look:** ring/donut telegraph, safe centre unmistakable; fairness over spectacle. | P1 |
| F11 | `vfx_telegraph_signature` | Boss Signature telegraph: largest presentation, unique shape/colour cue **Lore look:** boss Signature telegraph, largest unique shape/colour cue; remnant's war-memory attack, ≥0.45 s floor. | P0 |
| F12 | `vfx_cleanse_heal` | Cleanse/heal/repair burst: white-gold motes, corruption dissolving to petals/grass sparkle **Lore look:** cleanse/heal/repair burst, white-gold motes, corruption dissolving toward petal/grass sparkle; renewal, not holy explosion. | P1 |

## 8. UI / portraits / icons (14) — screen-space, white-bg rule n/a, still `variant: day`

| # | Asset | Description | Priority |
|---|---|---|---|
| U1 | `ui_hud_frame` | HUD health/energy frame + boss health bar, crystal-shard motif, readable on light/dark **Lore look:** HUD frame, crystal-shard motif in white/gold on dark navy panel, boss bar; readable light/dark, no purple corruption styling for Elyra. | P0 |
| U2 | `ui_skill_buttons` | Skill button set: Dawnbrand + locked-skill states, cooldown sweep overlay **Lore look:** skill buttons, Dawnbrand white-gold icon + locked states, cooldown sweep; locked = not yet resonated, no fake element colours for Ch.2+ forms. | P0 |
| U3 | `ui_action_icons` | Dash / form-switch / interact prompt icons, touch-size safe **Lore look:** dash/form-switch/interact icons, touch-safe; form icon = orbiting white shards, never solid weapon silhouette. | P0 |
| U4 | `ui_joystick` | Virtual joystick base + knob, translucent crystal style **Lore look:** virtual joystick, translucent white-crystal style on dark base; thumb-readable, no purple. | P0 |
| U5 | `ui_dialogue_box` | Dialogue box + nameplate, parchment/marble frame, advance indicator **Lore look:** dialogue box, parchment + pale marble frame, thin gold rule, advance indicator; village warmth + kingdom memory. | P0 |
| U6 | `ui_portrait_elyra` | Elyra dialogue portrait, identity-locked to C1, neutral + hurt variants **Lore look:** Elyra portrait identity-locked to C1, neutral + hurt; same face/hair/halo/ear units, red eyes/gems only. | P0 |
| U7 | `ui_portrait_nia` | Nia dialogue portrait, identity-locked to C3 **Lore look:** Nia portrait identity-locked to C3; brave/warm expression range, village clothes. | P0 |
| U8 | `ui_portrait_maren` | Maren dialogue portrait, identity-locked to C4 **Lore look:** Maren portrait identity-locked to C4; kind tired healer man, no corruption yet. | P0 |
| U9 | `ui_portrait_alba` | Alba dialogue portrait, identity-locked to C5 **Lore look:** Alba portrait identity-locked to C5; warm priestess, apron/basket language, no church regalia. | P0 |
| U10 | `ui_journal_codex` | Journal/codex panel frame + quest/codex icons **Lore look:** journal/codex panel, parchment/marble + gold, quest/codex icons (bread/herb/table motifs allowed small); Second Bowl journal is memory, not loot log. | P1 |
| U11 | `ui_map_west` | West map fragment art: battlefield/road/Briarford shapes, no icon vomit **Lore look:** West map fragment, battlefield/road/Briarford/ford shapes in warm stone/green/navy route line; no icon vomit, Aldenmere as ruined warning. | P1 |
| U12 | `ui_marker_compass` | Optional main-quest marker/compass + sanctuary/POI discovered icons **Lore look:** optional marker/compass + sanctuary/POI icons, white crystal = sanctuary, navy = route; minimal markers, diegetic guidance first. | P1 |
| U13 | `ui_sanctuary_menu` | Sanctuary menu icon set: rest/repair/reset/fast-travel **Lore look:** sanctuary menu icons rest/repair/reset/fast-travel, white/gold crystal language; functions in-world, death-respawn never referenced. | P1 |
| U14 | `ui_title_icon_splash` | Title logo, app icon (crystal eclipse), splash art **Lore look:** title/app icon/splash, crystal eclipse (white crystal + dark disc + thin gold), Eclipsia name; no purple crystal, no entity face reveal. | P1 |

---

## Not in Chapter 1 (do not make yet)

Sword form (Ch.2), Scythe (Ch.4), Cinder Halo/Umbral/Eclipse Requiem,
ultimates beyond Ch.1 kit, Aldenmere interior/city set, church cast,
Tomas/Vey speaking art, other regions (South/East/North/Center), night/
emissive variants (manifest rows later), side-camera art (parked).

## Build order (after list approval — nothing generated yet)

1. P0 spine set first: ground G1–G16 core, B1–B5/B7/B9, P1–P3/P5/P7/P9/P10/P23,
   V1, C1–C5, E1–E3/E7, F1–F5/F7–F9/F11, U1–U9.
2. Convert each: per-asset key colour, combined pixfix chroma + despill/choke cut, trimmed, transparent PNG, pivot, normal + emissive where lit,
   `variant: day` manifest row, lossless import, sorting walk-test.
3. Compose West route + Briarford in Blazium from layout anchors,
   real-renderer capture, show Neonyne. P1/P2 only after P0 look approved.
