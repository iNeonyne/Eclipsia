# 148 — World Planning: Open Isometric, Chapter 1 Spine, Soft Gating, Streaming & Unity Grey Rebuild

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only); Chapter 1 grey/no textures/simple layout, only-3D placeholders, no mob/character models until user says, no borders/open soft gating (ledger D28), no hard RAM cap (optimise/stream).
> Owner: world-planning method + Chapter 1 Unity grey rebuild layout/placement/streaming plan. Macro continent/regions/density = 21, town/level craft = 06, Unity/packages/Addressables = 146, save/streaming numbers = 20, concept art = 147 (when present), meshes = 138–140. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Status: **Plan only, no map built. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0.** Old Blazium map deleted by explicit user choice 2026-12-29, no archive, assets kept; rebuild is fresh/simple in Unity, never old-map copy. Device/FPS/touch/playtest/look verdict NOT RUN.

World planning answers *where things are, why the player goes
there, and what loads when* — before meshes, textures, or code.
A pretty map that fails route, quest, streaming, or phone proof
is a candidate, not a world.

## 1. Principles (hard)

1. **Open world isometric, simple first.** One readable landmass,
   fixed isometric camera (146/50), routes readable at game size
   on POCO. Chapter 1 layout stays simple (user 2026-12-29):
   one spine, few optional branches, no maze, no filler POIs.
2. **No borders, soft gating only (ledger D28).** No invisible walls,
   wall rings, story-flag load gates, or "area locked" popups.
   Gating = `sealed_by_story` interactables the player can walk
   around, quest refusal dialogue, enemy danger-band scaling,
   geography that reads honestly (cliff, deep water, ruin rubble
   with a visible way around later). If the player can see it
   and walk there, the world must not lie about it.
3. **Landmarks before markers.** Every destination has a visible
   silhouette from the previous beat: crater rim, sanctuary
   light, gate arch, Remnant arena, resonance gate, Briarford
   rooftops/shrine. Objective chip/compass (46) supports
   landmarks, never replaces them. Markers-off test must pass.
4. **Minutes, not km² (21 §20).** Size routes by travel time at
   locked move speed (21 §2.1: 4.5 m/s; dash is burst, never
   sustained travel). Pure-travel time with no decision over
   ~60–90 s in Chapter 1 = shrink, loop, or add a real beat —
   never scatter filler.
5. **Grey proves layout, colour proves nothing yet.** Chapter 1
   rebuild is grey/no textures with shared grey materials (146
   §6G palette), placeholder cast, candidate meshes. Layout,
   collision, routes, quest flow, and streaming pass grey or
   they do not pass at all.
6. **Assets kept, map fresh.** Deleted-map placements are gone;
   kept GLBs (59 M2 candidates + old variants, Mint bases),
   story/dialogue/code systems are inputs, not layout authority.
   Old different model = variant, never delete to tidy (user
   rule). Candidate mesh status carries into Unity; placing a
   candidate does not make it final.

## 2. Chapter 1 spine (locked shape, simple)

```text
1 Crater → 2 Sanctuary → 3 Gate → 4 Remnant arena
        → 5 Resonance gate → 6 Briarford (meal/close)
Optional branches loop out and rejoin; never required,
never skip a spine beat: Millow / Veywatch / Banner Shrine /
graves / corruption pockets (story owns canon, 13/62–66).
```

| Beat | Job | Landmark read | Placement rules |
|---|---|---|---|
| 1 Crater | Wake, first movement, first fight | Broken rim, battlefield scatter | Spawn facing sanctuary light; tutorial space wide, no props blocking dash; first enemy alone, telegraph readable |
| 2 Sanctuary | Rest/save anchor, Dawnbrand beat | Single warm light, shrine silhouette | Exactly 1 sanctuary in Ch1 (95); respawn point clear of aggro; NPC staging off the route line |
| 3 Gate | Threshold, teach interact/sealed | Arch framing Briarford direction | Walk-around-able if sealed; refusal dialogue, no invisible wall; sightline through to next landmark |
| 4 Remnant arena | Boss/combat proof | Open ring, banner/ruin backdrop | Flat readable floor, RED telegraphs unobstructed, no props inside dodge lanes; entrance/exit both visible; autosave never mid-aggro |
| 5 Resonance gate | Story gate, region opens | Crystal/resonance silhouette, sound cue | Soft gate: sealed interactable + quest flag, geography honest; after opening, shortcut back toward sanctuary |
| 6 Briarford | Town hub, meal/close, branches | Rooftops, shrine, market, ford | Plaza = arrival read; market/shrine/orchard/ford districts (06); NPCs on routes they walk, never blocking doors; meal interior hero space |

Rules for every beat: entry sightline names the next landmark;
exit is visible or honestly signposted (road, light, NPC line);
one new verb/system per beat maximum; optional branch rejoins
ahead of where it left, never behind a required flag; return
trip is shorter (shortcut/loop) than first trip.

## 3. Layout method (brief → grey → proof)

1. **Bubble graph first.** Nodes = beats/POIs, edges = routes
   with pure-travel seconds, gating type, landmark at each end.
   No graph, no greybox. Graph lives with the ticket/evidence,
   updated when layout changes (136 freshness).
2. **Top-down schematic.** Numbered nodes (1–6 spine), branches
   inset, north/camera yaw marked, scale bar in metres + travel
   seconds. Schematic is planning evidence, never presented as
   in-engine screenshot.
3. **Grey rebuild in Unity.** Fresh scene(s), grey palette,
   candidate meshes via glTFast (146: Unity cannot import GLB
   natively), simple 3D placeholders for cast/mobs, collision
   from `_COL` naming (146 §6H), NavMesh baked and checked
   (111). One Muse per scene/prefab, integrator owns main
   scene/ProjectSettings/Addressables (137 §9).
4. **Route proof.** Scripted/bridge walk crater → Briarford,
   no teleport, max step recorded, collision wedges = FAIL.
   Then branch walks, return shortcut, markers-off landmark
   check, fresh-save quest spine to meal/close.
5. **Screenshot proof.** Fixed same-angle set (146 §6G): far
   whole-route, plaza game-size, arena telegraph, dialogue/HUD,
   landmark sightlines. Numbered, filed by date+build.
6. **User verdict.** Look/feel/layout verdict is the user's,
   final (PB-D14). Agent review informs; candidate ≠ done.
   Asset/world 100% only with validator + review + integration
   + user verdict.

## 4. Quest, NPC, enemy placement

- **Quests:** spine beats in order, wide-linear; branches
  optional, loop/rejoin, never required flags, never skip beats
  (13/62–66 own story). Quest giver placed where the previous
  beat ends, not across town. Objective text names landmark +
  direction, not only a marker.
- **NPCs:** named cast staged at story beats (Nia/Maren/Alba
  line), ambient villagers on short readable routes with
  talk-freeze/sidestep so they never block the player route.
  Placeholder bodies until user approves character models;
  dialogue/portraits are 2D-kept systems. No NPC stands in a
  doorway, arena lane, or streaming boundary.
- **Enemies:** danger bands rise along the spine; first fight
  solo, packs only after dash/telegraph taught; boss arena
  isolated from ambient aggro. Spawn/aggro/reset per 103;
  no enemy spawns on top of sanctuary/respawn or inside town
  safe space. RED telegraphs readable on grey and later colour.
- **Interactables:** sealed-by-story objects look sealed
  (chains, resonance lock, rubble) and explain themselves in
  dialogue/inspect; opening one is a visible world change.
- **Pickups/secrets:** reward exploration off the spine, never
  required power on a branch; discovery by landmark/sightline,
  not "?" spam (21 §8.4, 107).

## 5. Streaming & Addressables (plan before first build)

- **Addressables from day 1 (146):** remote catalog configured
  before first build or small updates are impossible later;
  preserve `addressables_content_state.bin`; Cannot-Change vs
  Can-Change groups decided in the world plan, not after.
  Chapter/region = content group boundary; grey proof slice
  already ships one small downloadable update or updater parity
  FAILs (migration plan G3).
- **Cells:** planning cell 64 m, proximity load/unload per
  BOUNDARIES single-source table (20/21 own numbers; do not
  restate a second table here). Every non-dormant region
  eligible regardless of story flags (ledger D28) — streaming never
  becomes a border.
- **Boundaries at beats, not mid-route:** load/unload seams at
  gate, resonance gate, town edge — places the player pauses.
  Never unload the arena, sanctuary, or active quest space.
  Hysteresis so boundary pacing does not thrash loads.
- **Residency:** optimise/stream, no hard RAM cap; report PSS,
  draws, tris, frame time on POCO or NOT RUN. LOD0/1/2 + `_COL`
  naming per mesh (146 §6H); far view culled/LOD proof in
  whole-route screenshot, not plaza close-up.
- **Rollback:** bad content update recovers to previous catalog
  + save snapshot without reinstall/save loss (146 §6H);
  deliberate bad-patch test is proof, not a hope.

## 6. Performance on POCO (world-planning share)

Budgets are single-source in BOUNDARIES (draws design ≤120 /
target ≤150 / ship-block >300; 60 FPS design, stable 30 floor
in proof; visible tris ≤250k pre-shadow). World planning owns
keeping the *worst view* inside them: far whole-route and
plaza views are the design views, not close-ups. Levers, in
order: fewer distinct materials (grey palette), static
batching/SRP Batcher/instancing tested with real counts, LOD +
occlusion/culling, prop density cut per screen (never route
structure), fog/simple lighting before post. Editor FPS is not
proof; device proof on POCO X6 Pro 5G class or NOT RUN.
Unity 7 feature only if proven better than 6.7 LTS in recorded
test/device proof, beta-risk labelled, fallback kept (146 §1).

## 7. Multi-Muse world work (137)

Claim before write; one Muse per scene/prefab; integrator owns
main scene, ProjectSettings, Packages, Addressables groups,
input actions. M2 may take claimed code/mesh lanes (Enemies/
UI/Quests folders, mesh rules unchanged: mesh only, no
textures, no mobs/characters, ≥90% QC, manifest); anything may
move between Muses provided versions stay current everywhere
(user 2026-12-29) — stale copy = defect. Maker never self-QCs
route/streaming proof; independent QC reruns the walk.

## 8. QC checklist (PASS / FAIL / NOT RUN, honest)

- [ ] Bubble graph + numbered top-down schematic current
- [ ] Spine walk crater→Briarford, no teleport, no wedge
- [ ] Branches optional, rejoin, no required flag, no beat skip
- [ ] Soft gating only: sealed walk-around, refusal, bands;
      zero invisible walls / story-flag load gates
- [ ] Markers-off: next landmark findable from each beat
- [ ] Arena telegraphs readable, dodge lanes clear, aggro sane
- [ ] NPC routes never block player; sanctuary respawn safe
- [ ] Streaming seams at beats; no thrash; Addressables update
      + bad-patch rollback proof (or NOT RUN + owner)
- [ ] Worst-view draws/tris/FPS/memory on POCO (or NOT RUN)
- [ ] Same-angle screenshot set, numbered, date+build filed
- [ ] Independent QC rerun; user look/feel verdict recorded

## 9. Anti-patterns (reject on sight)

Invisible walls; locked-area popups; marker-only navigation;
filler POI scatter; maze town; props in dodge lanes; NPC in
doorway; streaming boundary mid-arena; second budget table;
old-map placement copied as authority; candidate mesh called
final; editor FPS called device proof; texture/colour work
before grey route passes; character/mob models before user
says; deleting variant assets to tidy the plan.

## 10. Sources & neighbours

21 world/regions/density · 06 level/town · 46 navigation ·
95 sanctuary · 103 encounters · 107 map discovery · 111
navmesh · 20 save/streaming · 146 Unity/Addressables/URP ·
137 multi-Muse lanes · BOUNDARIES locks + single-source
budgets. Official Unity Addressables/URP sources live in 146
§10; re-verify versions before implementing (136).
