# 150 — Pretty 2D Environment & Depth: Painted Ground, Scatter, Layered Town, No 3D Buildings

> Locks: user 2026-12-29 "100% this style" + "environment too its pretty" + "without 3d building" — high-angle three-quarter top-down, pretty soft painterly-pixel environment, 2D depth layers, **no 3D buildings**, 2D characters/mobs (149), RED telegraphs only, Android-only. Technique 100% from reference; colours are Eclipsia dark-fantasy grade, not reference copy.
> Owner: pretty 2D environment method — ground chunks/autotile, paths, scatter, trees/buildings/props as layered sprites, lighting/fog/depth stack. Character = 149, VFX = 151, camera/sorting/performance/proof = 152, world planning/spine = 148, town craft = 06, vegetation = 45, terrain = 53. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Status: **Candidate method, no environment built/proven in this style. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0.** M2 3D meshes are candidate/parked inputs, not this environment; placing them does not satisfy "no 3D buildings". Device/FPS/playtest/look verdict NOT RUN.

Pretty is a system, not a painting: soft ground + dense small
detail + upright sorted objects + baked light with few dynamic
lights + fog/parallax/foreground framing. A beautiful flat
background characters cannot walk behind is a poster, not a world.

## 1. Look target

- Soft painterly-pixel: saturated-but-muted fields with value
  variation, tan dirt paths soft edges, thousands of tiny
  flowers/grass details, gentle shadows, bright sky-light feel —
  regraded dark-fantasy: muted fields, purple corruption accents,
  warm town light, vivid violet reserved Elyra/corruption reads.
- Ground low contrast, even brightness. Dramatic light baked into
  ground creates chunk seams/quilt; bake soft ambient variation
  only, dynamic light/shadow from overlays (§5).
- Combat lanes stay readable: scatter density drops in arenas/
  dodge lanes, telegraphs (RED shape+colour) never buried by
  flowers, fog, or foreground. Pretty never beats readability.
- Grey/layout proof still first per beat (148): route, collision,
  sorting, streaming pass plain or they do not pass pretty.

## 2. Ground: hybrid painted chunks + autotile

- **Hand-painted chunks** 1024² or 2048² for hero areas (plaza,
  shrine, boss arena, sanctuary): continuous painting, no tile
  repetition, paths/fields blend organically. Stream chunks
  around player (Addressables groups per area, 146/148).
- **Autotile/rule-tile** for large repeatable terrain (fields,
  dirt, stone, water edges): Unity Rule Tiles (2D Tilemap
  Extras) pick edge/corner from neighbours; chunk-mode tilemap
  rendering batched/cheap, Individual mode only where tiles must
  interleave with characters.
- **Paths as painted ribbons/decals** over ground: spline strip,
  soft alpha edge, organic curves a tile grid cannot do. Path
  ribbon also carries route readability/landmark direction (148).
- Route B (152): ground painted in **plan view** like a map on a
  flat plane, camera tilt creates three-quarter look; paths/fields
  tile/stream like a map. Route A fallback: ground art drawn
  three-quarter in screen space. Same chunk art budget either way;
  decide in slice, do not paint both.
- Seams: chunk borders share palette/value, overlap feather,
  scatter/decal cover joins; screenshot seam check at game size
  is a PASS item, not eyeball-later.

## 3. Scatter detail (the alive layer)

- Grass tufts, flowers, pebbles, twigs, petals: instanced/atlased
  sprites scattered by density maps, thousands of instances, one
  atlas, wind sway vertex shader (cheap, no per-object update).
- Density higher near paths/edges/walls, clear in combat lanes,
  doorways, sanctuary/respawn, streaming boundaries.
- Interactive grass bend-on-walk: shader/position-texture trick,
  nice-to-have after slice, never proof blocker.
- Scatter is dressing, not collision; gameplay blockers are
  explicit props/collision (148), never a flower that stops dash.

## 4. Trees, buildings, props — all 2D layered sprites

- Every tall object split: **base** (trunk/walls, sorts with
  characters at feet pivot), **canopy/roof** (foreground layer,
  fades ~40% alpha when player behind it), **shadow blob**
  baked/ellipse, optional **light pool** at night.
- Buildings painted three-quarter: front facade + visible roof
  plane + side-wall hint. No 3D building meshes, no exceptions
  without user reversing the lock. Interiors = separate
  scene/layer swap, roof hides (43 owns occlusion transitions).
- Props (stalls, crates, lamps, fences, well, banners): same
  split/sort rules; animated props (banner, lamp flicker, water)
  shader or 4–8 frame flipbook.
- Silhouette/landmark first (148): shrine, gate, rooftops readable
  from previous beat; detail second. Markers-off test still passes.
- Old M2/GLB assets kept as variants/reference; they are not
  placed as buildings in this style. Deleting them is not implied.

## 5. Lighting, fog, depth stack

```text
far parallax hills/sky → fog band → ground chunks
→ ground decals/shadows/rings → Y-sorted world (characters,
props, building bases) → canopy/roof foreground
→ near foreground silhouettes (bottom corners, slight dark/blur)
→ VFX (151) → UI
```

- Baked base grade in art + global tint (time of day/corruption)
  + few dynamic 2D lights (lamps, spells, Elyra halo glow).
  Budget ≤8 visible dynamic, no shadow-casting point lights on
  mobile (152). URP 2D lights cost per light; count them.
- Fog: layered gradient planes/sprites between depth bands +
  distance fog in Route B; purple-tinted corruption areas.
  God-rays additive quads, very low alpha, overdraw-counted.
- Foreground framing is half the depth feel and costs almost
  nothing — but never occludes player/telegraph at gameplay
  moments; fade rules same as canopy/roof.
- Water/cliffs/stairs: animated shader water foam edge, cliff
  faces tall sprites Y-sort origin at base, height faked by
  sorting + shadow offset (no real Z gameplay unless Route B).

## 6. Tools & AI use

- Free, installed 2026-12-29: Krita 5.3.5 (painting), Tiled 1.12.2 /
  LDtk 1.5.3 (layout/collision JSON), Unity Tilemap 1.0.0 +
  Tilemap Extras 11.0.0 Rule Tiles + Sprite Atlas module (in
  EclipsiaProof manifest, resolve PASS), custom scatter painter
  (editor brush density/erase). Pixelorama 1.2.5 / LibreSprite 1.3 cleanup.
  Pixel Snapper BANNED; Unfaker allowed.
- AI generation for reference and first-pass painting only.
  Final chunks need seam cleanup, palette lock, readability pass.
  Generated maps flatten gameplay objects into background if not
  layered — always generate **base ground only**, props/characters
  separate. Numbered variants, same light, game-size proof.
- Addressables streaming per area/chunk; update channel rules
  146. No paid tool/asset pack without explicit approval + price.

## 7. Production order

1. Grey layout + sorting walk-behind test (148/152).
2. One hero chunk painted (field + path + plaza edge) + scatter.
3. One building + trees/props split base/roof, fade proof.
4. Fog/parallax/foreground/light pool grade pass.
5. Device screenshot/video game size → user look verdict.
6. Only then chunk set, districts, Chapter 1 areas scale-up.

## 8. Risks

Chunk seams/quilt; scatter burying telegraphs; canopy/roof
sorting bugs; overdraw from fog/foreground/additive layers;
AI flattening; palette drift chunk-to-chunk; pretty poster with
no walk-behind depth. Proof gate 152 decides with device evidence.

## 9. Checklist

- [ ] No 3D buildings; base/roof split + fade every tall object
- [ ] Painted chunks hero + autotile repeat + path ribbons
- [ ] Scatter instanced, lanes clear, wind shader, one atlas
- [ ] Depth stack §5 present; foreground never hides gameplay
- [ ] Dynamic lights ≤8 visible; fog/god-rays overdraw-counted
- [ ] Seams/palette/readability checked game size on device
- [ ] User look verdict; candidate ≠ final; Gate unchanged

## 10. Guides researched 2026-12-29 — gaps filled

- **Secondary textures (Happy Harvest method):** do not bake
  shadows into sprites; keep sprites flat, put volume in
  normal/mask secondary textures for rim light + 2D light
  response on characters/props/tiles. Tilemaps get matching
  normal/mask counterparts same layout. Cost: extra art pass —
  hero props/Elyra first, scatter never. Route B lit-sprite
  material (152) is the equivalent decision point; pick one in
  slice, not both.
- **Tilemap renderer modes:** Chunk = batched/cheap for ground/
  walls; Individual = per-tile sorting interleaved with
  characters (trees/wall tops) but costlier; SRP Batch mode
  where supported — Chunk is incompatible with SRP Batcher.
  Rule Tiles (Tilemap Extras) pick edge/corner from neighbours;
  newer Auto Tile (2×2/3×3 masks) quicker for standard sets if
  present in pinned package — verify in EclipsiaProof, do not
  assume. Atlas padding/anti-bleeding mandatory or tile seams
  shimmer at glancing camera angles.
- **2D lights:** Sprite-Lit-Default compatible by default;
  filter lights by Target Sorting Layers/Rendering Layers so
  lamp pools hit ground/props, not UI/VFX; volumetric intensity
  low or overdraw (152). Global light = time-of-day grade;
  negative lights = corruption/shadow pools (Happy Harvest).
- Reference environment evidence (Reddit clip): bright soft
  fields, tan paths, tiny flowers/grass, upright sprites on
  foreshortened ground, elliptical rings — technique copied,
  palette regraded dark-fantasy (§1). Author workflow evidence
  in 149 §10; environment generation there was AI
  sprites/backgrounds + reference iteration — our rule stands:
  AI base-ground only, layered cleanup, no flattened gameplay.
- Links: Happy Harvest techniques
  https://unity.com/blog/games/happy-harvest-demo-latest-2d-techniques
  Unity Learn 2D tech art essentials (sorting/URP 2D)
  https://learn.unity.com/article/2d-in-unity-tech-art-essentials
  Create 2D light in URP (official)
  https://docs.unity.cn/7000.0/Documentation/Manual/urp/2d-light-properties-explained.html
