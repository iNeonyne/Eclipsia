# Eclipsia Open-World Design Brief (Neonyne pivot, 2026-12-27)

Canon: `gdd-canon.md` §30 supersedes §29. Planning/docs only —
building paused, Gate 1A not passed, ground fix-2 stopped/unfrozen.

## Benchmarks (≥3, per studio rules)

1. **The Legend of Zelda: Breath of the Wild** — landmark/triangle
   guidance: terrain occludes and reveals, towers/vistas orient,
   "see a thing, go to the thing", restrained markers.
   Eclipsia translation (isometric, no climb/glide): landmark
   hierarchy per region (capital silhouette, sanctuary light,
   banner roads), terraces/ridges as occlusion triangles,
   vista shelves that reveal the next pull. Reject: tower-climb
   map unlock as ritual; use map fragments + NPC knowledge.
2. **Genshin Impact** — mobile open world proof: distinct
   god-ruled regions, curiosity rewards everywhere, world level
   scaling, waypoint network, region-by-region expansion.
   Translation: five god regions already match; sanctuary =
   waypoint; everything-scales within regional bands ≈ world
   level. Reject: gacha/resin/checklist icon density, storage
   bloat (100GB+), marker-chase questing.
3. **Elden Ring** — open field + hand-authored legacy dungeons,
   Sites of Grace (checkpoint/fast travel/guidance trail), map
   fragments, danger-gated regions, no quest markers.
   Translation: sanctuaries = grace; capitals/god seats =
   legacy-dungeon equivalents; corruption fronts = Caelid-style
   danger gates; journal place+person instead of pins.
   Reject: Souls punishment economy (no rune loss, no stamina/
   poise import), opacity that needs a wiki.

Falsifiable test for first open-region prototype: uncoached
player, after tutorial beats, chooses a direction, finds a
meaningful POI ≤45s p90 travel, can state where the main quest
waits without a marker, and returns via sanctuary fast travel —
on device at target FPS. Fail = guidance/density redesign, not
more markers.

## Design implications

- **Streaming as design system:** cells sized to camera+speed,
  predictive load + hysteresis, Addressables per region/cell,
  LOD/proxy for distant landmarks (silhouette only), delta
  persistence by stable ID (cleared camps, cleansed pools,
  opened shortcuts survive unload), seam sweep returns memory
  to baseline. Existing WestCells 4/16 proof becomes the seed,
  not a side experiment.
- **Region connectivity:** Exodus ring + spokes already authored:
  West–South–East–North ring roads, Center spokes, inland sea
  crossing. Each border gets ≥2 crossings (main road + dangerous/
  secret route) so gating one never soft-locks exploration.
- **POI density/travel:** meaningful pull ~every 30s travel,
  p90 dead time ≤45s (existing level_design numbers now apply
  world-wide); anchor/major/minor/micro tiers, anchors authored,
  scatter masked/seeded last. World area is capped by this
  density at production quality — smaller dense world beats
  large empty one.
- **Fast travel/sanctuaries (decided Neonyne, 2026-12-27):**
  sanctuary-to-sanctuary only, free; no combat/boss-room
  travel, death returns to last sanctuary (gameplay-only).
  Density:
  one sanctuary per settlement cluster + route sanctuaries so
  death never costs >~2 min re-travel.
- **Scaling (decided Neonyne, 2026-12-27):** everything scales
  within regional min/max bands; no fixed-danger pockets.
  Danger gradient toward Center/corruption and god seats;
  enemy level displayed; optional bosses scale too.
- **Gating (delegated decision, Muse, 2026-12-27):** soft
  gating — most of the continent reachable early, Center/god
  seats story-locked diegetically.
- **World size (decided Neonyne, 2026-12-27):** dense compact
  continent, handcrafted density over size.
- **Quest guidance (decided Neonyne, 2026-12-27):** main-quest
  journal (place + person + story reason), NPC directions,
  road/banner/sanctuary-light guidance, map fragments reveal
  shape not icons, discovered-only optional markers, and an
  optional main-quest marker/compass toggle (journal+landmarks
  default).
- **Chapter 1 West as first open region:** stays — crater wake,
  first fight, Nia/Maren, sanctuary/Dawnbrand/Dual Blades,
  naming, Remnant, Briarford meal as ordered main quests;
  Briarford/Millow/Veywatch/graves/corruption front explorable
  freely after tutorial beats; Aldenmere = diegetic story lock
  inside open West. Changes — map must grow beyond 128×128
  slice or be re-scoped as region 1 of a larger West; region
  borders, route network, POI budget and streaming proof become
  Gate-relevant; dialogue triggers must tolerate out-of-order
  arrival (guard lines, no early reveals).
- **Performance/memory (120 FPS mobile):** resident set = player
  cell + neighbours + landmark proxies; texture budget per cell
  with ASTC; cast/VFX residency-by-need (481 MiB all-loaded cast
  split is not viable); draw-call budget via ground atlas/merger
  extended world-wide; thermal ladder 120→60→40 protects sim/
  telegraphs first. Device proof owed; no open-world claim
  without seam-crossing FPS/memory evidence on a real phone.

## Decisions recorded (2026-12-27)

1. Region lock order: **soft gating** — most continent reachable
   early, Center/god seats story-locked (delegated, Muse).
2. Scaling: **everything scales in regional bands** (Neonyne).
3. Fast travel: **sanctuary-to-sanctuary only, free** (Neonyne).
4. Guidance: **optional main-quest marker/compass toggle**,
   journal+landmarks default (Neonyne).
5. World size: **dense compact continent** (Neonyne).
