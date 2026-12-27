# Wide-linear areas: invisible streaming detail (technical only)

> **Engine note (2026-12-27):** Eclipsia production is Blazium Engine
> (MIT Godot 4.8-base fork, pin 0.9.149) + GDScript — Neonyne decision
> superseding Unity and stock Godot. Unity/Godot tool, API and package
> names below are historical source material: read them as their Blazium
> equivalents (scenes/nodes, TileMapLayer, SpriteFrames, Autowork,
> headless export via `blazium_android_game_builds`), never as a
> production dependency or gate evidence. Engine-neutral design/budget
> rules below still stand.

> Moved verbatim from `level_design/SKILL.md` in the 2026-12-26 skills refactor (selective loading). Content preserved; this file is the canonical detail, SKILL.md keeps the stub.

## Story-linear areas, invisible streaming

Neonyne direction 2026-12-26 (gdd §29): Eclipsia is story-linear
with optional branches, not open world. Within a wide-linear
chapter area, cells exist only as a loading unit; they must not
create open-world scope or let branches skip the story spine. Distilled own
wording from upstream level-design/world-streaming skills
(provenance in THIRD_PARTY.md; engine specifics stripped).

- **Cell = load unit, never a room.** Partition each region into
  spatial cells sized from measured traversal: a cell crossing at
  run/dash speed must take clearly longer than its worst measured
  load+activate time on the current test device, with margin. Author in greybox as
  one continuous layout first, cut into cells after; paths,
  landmarks, arenas and sightlines ignore cell borders.
- **Overlap seams.** Neighbouring cells overlap by at least the
  camera half-view plus lookahead, so ground/props/occluders
  exist on both sides of every border before crossing. Shared
  border props have one owner cell and stable IDs — never
  duplicated, never popping at the seam. Test walking every seam
  both ways, diagonally, dashing, and standing on the border.
- **Predictive residency.** Load set = current cell + neighbours
  in view + cells the player will enter within ~2 s at current
  velocity (dash included) + quest/sanctuary pins. Radius alone
  is not a guarantee; size from authored max speed × measured
  load latency. Prioritise collision/ground, then gameplay
  actors, then decoration/audio.
- **Hysteresis.** Unload radius larger than load radius, plus a
  minimum residency time, so border pacing never thrashes
  load/unload. Bounded activation queue: spread instantiation
  over frames inside a ms budget, never one big synchronous
  spike; deferred activation until collision-ready.
- **States, one authority.** Requested → data-ready →
  collision-ready → active are separate gates; one streaming
  manager owns residency, refcounts shared dependencies, dedupes
  shared atlases/materials. Stale requests (fast travel, death,
  direction reversal) are cancelled/invalidated by epoch, never
  activated late.
- **Blazium route:** persistent base scene (player, `Camera2D`,
  HUD `CanvasLayer`, autoload managers) + cell scenes/resources via
  threaded `ResourceLoader` (PCK packs where profiling proves need),
  async load/unload, references released on eviction. No synchronous
  scene loads in traversal, no loading screen inside a region.
  Fast travel/death: prepare and validate destination cell
  first, keep source recoverable until commit, hard-cut camera.
- **Failure is visible, not silent:** if residency cannot keep
  up, slow traversal honestly (gate, sanctuary transition) —
  never invisible walls, missing floor, or silent time dilation.
- **POI density over map size (canonical cadence).** A meaningful
  POI/landmark/encounter/secret/story beat (minor tier or above,
  `poi-placement-merge.md`) roughly every **30 s of route travel**
  (target; p90 dead time ≤45 s inside declared density — micro
  pulls every ~10–15 s are signposts, not POI payoffs, and do not
  reset this clock); empty walking is a design bug. Illustrated
  map reveals by exploration/landmarks; POI discovery persists.
- **Delta persistence.** Save only changes (collected, cleansed,
  opened, defeated, discovered) keyed by stable IDs, never whole
  cell state. Persist dirty-cell deltas before eviction or pin
  the cell; a collected reward never respawns because its cell
  reloaded. Cross-cell actors transfer ownership atomically
  under stable IDs; quest-pinned entities are never evicted.
- **Distance behaviour:** far cells resident-but-inactive;
  AI/physics/animation tick rates scale with distance and stop
  outside active range, but telegraph fairness in active combat
  never degrades. No floating origin/HLOD needed at Eclipsia
  scale unless measurements say otherwise.
- **Proof:** residency trace on the current test device (resident vs active cells,
  queue backlog, activation latency, peak memory, frame-time
  p95/max while sprinting/dashing across seams and fast
  travelling). Greybox the streaming with grey cells first:
  seamless feel proven before art, same gates as layout.

