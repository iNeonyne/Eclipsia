# Eclipsia — Godot assets (candidate, not final)

> **Status: candidate only — not final, not production-approved.**
> Nothing here is final until independent QC promotes it (strictly-final
> remains the 10 HD props). **Elyra's crystal shards are WHITE**
> (canon §26/§33 palette law; purple = scarf/lining + corruption only,
> red = eyes/gems only). The `vfx/crystal_shard_{purple,red,gold}.png`
> files and any purple/red-shard description below are superseded
> legacy candidates — do not use them as Elyra's shards; white-shard
> replacements are owed. Title Ruinlight below is historical.

Candidate pixel-art PNGs for the Godot first-area slice
(Western Awakening Battlefield). Transparent backgrounds except UI portraits
and `qa/contact_sheet.png`. Import in Godot: **Filter: Nearest, Mipmaps: off,
Compression: Lossless** (automate via `.import` defaults / import script —
agents-only, no manual editor steps for Neonyne).

Identity/style sources: locked Elyra `ruinlight-design/main-character-locked.png`
(short white/silver bob, gold halo/crescent, black/purple/gold segmented robot
gothic armour-cloth, red/coral core+eyes, floating shards (**white per current canon — purple/red shard art here is superseded candidate**), **no
blue/teal on Elyra** — automated check: 0 blue/teal-dominant pixels in
`elyra_atlas_16dir.png`) and approved first-area reference
`ruinlight-design/first-area-style-reference.webp` (warm cracked stone, white
marble/vines, golden shrine, ink-black banners red cross gold trim (D14), green reclaiming grass,
purple corruption pools; corruption is not an element and never Elyra-red).

## Asset rules (Neonyne, 2026-12-27)

- **Keep sprites separate.** Each object is its own transparent PNG.
  Don't bake lights or shadows into the art; leave the ground shadow out
  (runtime/contact shadow is a separate sprite, never part of the object).
- **Consistent light direction:** upper-left light on every asset, so
  runtime lighting looks right.
- **Manifest `variant` field:** every asset row carries `variant`, with
  `day` as the only value for now. Night/emissive later = adding rows
  (`variant: night` / `variant: emissive`), not restructuring.
- **Key background colour chosen per asset (Neonyne 2026-12-27):** generate on a clean plain key background whose colour is opposite / absent from the subject, so cutouts stay easy. White only when subject has no white/pale parts (bad for white crystal/marble/hair); magenta/green key when subject lacks that colour (never magenta where purple corruption/scarf must survive, never green for foliage); black only when subject has no dark cloak/roof. Record key colour in manifest.
- **Default cut route — combined pixfix chroma + despill/choke (Neonyne 2026-12-27, "Use it"):** (1) generate on the per-asset key colour above; (2) cut with pixfix chroma-key so the key is removed everywhere, including enclosed holes flood-fill cannot reach — e.g. magenta: `tools/bin/pixfix --no-config process in.png out.png --chroma-key FF00FF --chroma-tolerance 0.25 --no-quantize --grid-size 2 --overwrite` (substitute the asset's key hex; tune tolerance up for a noisy key — the 0.05 default left heavy residue in testing; `--remove-bg` mode is NOT the default for saturated keys); (3) despill/choke pass after pixfix: choke edge pixels carrying a strong key-colour tint (~1 px bite, up to 2 passes), despill/unmix the key colour in a ~2 px edge band while protecting matching subject colours, then trim to a binary-alpha (0/255) transparent PNG. Validate fringe + interior key-colour counts (target 0) and dark/light/saturated previews before calling it an asset. Evidence (shrine HQ on magenta, 2026-12-27): combined = 0 fringe / 0 interior magenta, ~1.4 s/image; pixfix alone = 701 fringe / 20 interior; flood-fill alone = 7,682 interior magenta left in enclosed gaps. Caveats: pixfix grid-2 snap slightly pixelates detail and choke trims thin tips — inspect thin detail, never choke harder to fix a loose key. Flood-fill alone or another route only when combined fails, with the reason recorded; rembg/BiRefNet was deleted 2026-12-27 and is not the route.

## Characters

### Elyra — `characters/elyra_atlas_16dir.png` (480x2048)
- Grid: **16 direction rows x 5 frame columns, cell 96x128**.
- Frames (columns): `0 idle, 1 walk1, 2 walk2, 3 walk3, 4 attack`.
- Directions (rows, 0=east, counter-clockwise, matching prior
  `CharacterVisualBase.FacingIndex` convention):
  `0 E, 1 ENE, 2 NE, 3 NNE, 4 N (back), 5 NNW, 6 NW, 7 WNW, 8 W, 9 WSW,
  10 SW, 11 SSW, 12 S (front), 13 SSE, 14 SE, 15 ESE`.
  Note: first-area checklist lists directions clockwise-from-north; remap in
  code if that convention is adopted — do not redraw/reorder art silently.
- Body bbox in cell ≈ **52x75 px** (front idle bbox x21..73, y41..116;
  design target ~48x72 + halo/coat flare). **Foot pivot: (48, 116)** from
  cell top-left. Godot `Sprite2D`/`AnimatedSprite2D` with `centered=true`:
  set `offset = Vector2(0, -52)` so the foot pivot sits on the node origin
  (Y-sort by node/feet). Shards are NOT baked in — use `vfx/crystal_shard_*.png`
  as separate rig/VFX sprites.
- `characters/elyra_front_idle.png` — single front cell (row 12, idle) for
  quick placement/tests. Same pivot.
- `characters/elyra_parts/elyra_{cloak,arm_far,legs,torso,arm_near,head,halo}.png`
  — front-idle layer parts, each full 96x128 cell, draw in that order; same
  foot pivot. Rig/consistency reference, not a full 16-dir part set.

### Corrupted battlefield remnant (enemy) — `characters/enemy_remnant_atlas_8dir.png` (288x1024)
- Grid: **8 direction rows x 3 frame columns, cell 96x128**.
  Frames: `0 idle, 1 move, 2 attack`. Directions: `0 E, 1 NE, 2 N, 3 NW,
  4 W, 5 SW, 6 S (front), 7 SE`.
- Distinct hulking silhouette: horned broken helm, oversized spiked pauldron,
  dragging broken sword, tattered navy/purple cloak (red-cross banner scrap
  on back view), purple corruption cracks/eye-slit/hollow chest crystal —
  **no red core** (red is Elyra's). Body bbox front ≈ 78x91 px.
  **Foot pivot: (48, 116)**, `offset = Vector2(0, -52)` as above.
- `characters/enemy_remnant_front_idle.png` — single front cell.
- `props/prop_boss_remnant_large.png` (176x240, reused) is a larger static
  remnant/boss-arena placeholder, not an animated boss set.

## Tiles — `tiles/` (all 128x64, 2:1 iso diamond, centre pivot (64,32))
Cracked stone (`tile_cracked_stone`, `tile_stone_path`,
`tile_warm_cracked_stone`), dirt (`tile_dirt_a/b/c`), grass (`tile_grass`),
grass-reclaiming edge (`tile_grass_edge`, grass NW / dirt SE — flip/rotate in
TileSet for other edges), corruption (`tile_corruption`), sanctuary/boss
floors. Diamonds are edge-to-edge; place on a 2:1 iso grid
(step x ±64, y ±32 per tile at native size).

## Props — `props/`
Bottom-centre pivot `(width/2, height)` unless noted: ink-black red-cross banner (D14)
+ broken banner, marble columns (tall/ruined/fallen), rubble small/large,
rock, grass tufts, broken sword/shield/helmet (individual), war remains,
spear cluster, wall/gate, dead/sage trees, route marker, awakening crater
(centre pivot), corruption pool (centre pivot; `prop_corruption_pool` reused
144x72 and `prop_corruption_pool_blob` generated 128x64), corruption spike,
distant-ruins backdrop. Sanctuary: `prop_sanctuary_shrine.png` (144x176,
marble shrine + flame) and `prop_sanctuary_relic_crystal.png` (88x144,
purple crystal on pedestal) — use shrine as the sanctuary landmark, relic as
unlock/interact dressing.

## VFX / UI
- `vfx/crystal_shard_{purple,red,gold}.png` 24x36, centre pivot (12,18) — **superseded candidate; Elyra's shards are white, replacements owed**;
  `vfx/crystal_shards_sheet.png` 72x36 (3 shards side by side).
- `vfx/telegraph_ring.png` 256x128 iso ellipse, centre pivot (128,64),
  semi-transparent red fill — scale uniformly to radius.
- `vfx/telegraph_arc.png` 256x128 wedge, **origin/apex at (28,64), pointing
  +x (east)**; rotate node to facing, keep iso squash in mind.
- `vfx/shadow_ellipse.png` 96x32 soft contact shadow, centre pivot; never
  baked into character sprites.
- `ui/elyra_portrait_{neutral,determined,smile,hurt}.png` 96x96, opaque
  framed UI portraits.

## Provenance
- **Generated programmatically (Python PIL, parametric palette/proportions,
  this task):** Elyra 16-dir atlas + front cell + parts, remnant enemy 8-dir
  atlas + front cell, `tile_warm_cracked_stone`, `tile_grass_edge`,
  `prop_corruption_pool_blob`, `prop_broken_sword/shield/helmet`,
  `prop_grass_tuft_small`, telegraph ring/arc, QA contact sheet.
  Why regenerate Elyra: the prior `hero_atlas.png`
  (`ruinlight-design/art-audio-ui/pixel-assets/`, copied in Unity
  `HeroPixel/`) is 16-dir but body ≈68x124 px in its 96x128 cell, not the
  ~48x72 spec; the new atlas keeps its palette/identity/direction convention
  at the specified size. Prior atlas remains the detail reference.
- **Reused/cropped (read-only sources, Unity meta/materials/scripts/scenes
  NOT ported):** all other tiles/props/backdrop/shadow cropped per
  `ruinlight-demo/Assets/Resources/FirstArea/first_area_manifest.json` from
  `first_area_atlas.png`; crystal shards + portraits copied from
  `ruinlight-design/art-audio-ui/pixel-assets/` (same files as Unity
  `HeroPixel/`). Checklist/tickets: `ruinlight-design/first-area/`
  (FA-01..FA-22); style: `art-audio-ui/pixel-style-guide.md`,
  `western-awakening-battlefield.md`, `asset-manifest.json`.
- No external/CC0 assets; everything is project-generated.

## Known placeholders / gaps (honest list)
- Elyra/remnant are clean parametric pixel art, **not final hand-polished
  art**: 1px outlines (shapes chunk-snapped) instead of strict 2px-chunk
  outlines at this body size; walk cycle is stride/arm-swing only; attack is
  a single pose (no wind-up/recovery/hurt/dash/death states yet — FA-10).
- Remnant is basic-enemy scale; **boss-final remnant (checklist ≈256x320,
  16-dir, full state set, FA-07/FA-19) does not exist yet** — large static
  prop is the placeholder.
- Scale-convention conflict to resolve in code (agents): this task/skill spec
  hero ~48x72 in 96x128 (48 PPU) vs checklist 64 PPU / 64x32 tile / Elyra
  1.4-1.5u. Assets here follow the task spec; tiles are 128x64 diamonds.
  Pick one world-unit mapping and scale uniformly (integer where possible).
- Reused first-area props are greyer/flatter than the warm reference;
  sanctuary final appearance, Nia/Maren sprites, Dawnbrand Arc VFX, and
  distant-ruin layering are not in this batch.
- `qa/contact_sheet.png` is QA evidence only, not a game asset.

## File list
| File | Size (px) |
|---|---|
| `characters/elyra_atlas_16dir.png` | 480x2048 |
| `characters/elyra_front_idle.png` | 96x128 |
| `characters/enemy_remnant_atlas_8dir.png` | 288x1024 |
| `characters/enemy_remnant_front_idle.png` | 96x128 |
| `characters/elyra_parts/elyra_arm_far.png` | 96x128 |
| `characters/elyra_parts/elyra_arm_near.png` | 96x128 |
| `characters/elyra_parts/elyra_cloak.png` | 96x128 |
| `characters/elyra_parts/elyra_halo.png` | 96x128 |
| `characters/elyra_parts/elyra_head.png` | 96x128 |
| `characters/elyra_parts/elyra_legs.png` | 96x128 |
| `characters/elyra_parts/elyra_torso.png` | 96x128 |
| `tiles/tile_boss_floor.png` | 128x64 |
| `tiles/tile_corruption.png` | 128x64 |
| `tiles/tile_cracked_stone.png` | 128x64 |
| `tiles/tile_dirt_a.png` | 128x64 |
| `tiles/tile_dirt_b.png` | 128x64 |
| `tiles/tile_dirt_c.png` | 128x64 |
| `tiles/tile_grass.png` | 128x64 |
| `tiles/tile_grass_edge.png` | 128x64 |
| `tiles/tile_sanctuary_floor.png` | 128x64 |
| `tiles/tile_stone_path.png` | 128x64 |
| `tiles/tile_warm_cracked_stone.png` | 128x64 |
| `props/backdrop_distant_ruins.png` | 512x144 |
| `props/prop_awakening_crater.png` | 192x96 |
| `props/prop_banner.png` | 64x144 |
| `props/prop_banner_broken.png` | 64x96 |
| `props/prop_boss_remnant_large.png` | 176x240 |
| `props/prop_broken_helmet.png` | 48x44 |
| `props/prop_broken_shield.png` | 48x48 |
| `props/prop_broken_sword.png` | 48x48 |
| `props/prop_corruption_pool.png` | 144x72 |
| `props/prop_corruption_pool_blob.png` | 128x64 |
| `props/prop_corruption_spike.png` | 80x112 |
| `props/prop_gate.png` | 256x224 |
| `props/prop_grass_tuft.png` | 48x32 |
| `props/prop_grass_tuft_small.png` | 48x32 |
| `props/prop_marble_column_fallen.png` | 128x48 |
| `props/prop_marble_column_ruined.png` | 56x112 |
| `props/prop_marble_column_tall.png` | 56x192 |
| `props/prop_rock.png` | 56x36 |
| `props/prop_route_marker.png` | 64x120 |
| `props/prop_rubble_large.png` | 80x40 |
| `props/prop_rubble_small.png` | 48x24 |
| `props/prop_sanctuary_relic_crystal.png` | 88x144 |
| `props/prop_sanctuary_shrine.png` | 144x176 |
| `props/prop_spear_cluster.png` | 64x88 |
| `props/prop_tree_dead.png` | 112x176 |
| `props/prop_tree_sage.png` | 128x168 |
| `props/prop_wall_broken.png` | 128x80 |
| `props/prop_war_remains.png` | 96x56 |
| `vfx/crystal_shard_gold.png` | 24x36 |
| `vfx/crystal_shard_purple.png` | 24x36 |
| `vfx/crystal_shard_red.png` | 24x36 |
| `vfx/crystal_shards_sheet.png` | 72x36 |
| `vfx/shadow_ellipse.png` | 96x32 |
| `vfx/telegraph_arc.png` | 256x128 |
| `vfx/telegraph_ring.png` | 256x128 |
| `ui/elyra_portrait_determined.png` | 96x96 |
| `ui/elyra_portrait_hurt.png` | 96x96 |
| `ui/elyra_portrait_neutral.png` | 96x96 |
| `ui/elyra_portrait_smile.png` | 96x96 |
| `qa/contact_sheet.png` | 1024x768 |
