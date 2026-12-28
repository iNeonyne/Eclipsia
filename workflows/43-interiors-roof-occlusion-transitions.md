# 43 — Interiors, Roof/Wall Occlusion & Transitions

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


> **Project lock `[Canon]`:** Eclipsia — story dark-fantasy action RPG,
> **3D isometric** (fixed orthographic camera), Blazium **0.9.149**
> (Godot 4.8 line) / GDScript, Blender GLB models, pixel-style textures,
> **mobile-only Android, no desktop**, Briarford (Chapter 1) first,
> Elyra crystal-shard combat. Free tools only; no paid add-ons — cited
> commercial patterns are reimplemented, never bought.
>
> **Companions:** `01-godot-3d-isometric.md` §7 (occlusion seed),
> `03-prop-modeling.md` (modular kit), `06-level-town-design.md`
> (Briarford districts, south-edge rule), `20-save-streaming.md`
> (cells, threaded loading, transition state machine),
> `21-world-design-open-world.md` (towns/streaming),
> `24-shader-lighting-3d-iso.md` §10 (dither fade, X-ray, gate G5),
> `08-mobile-performance-godot.md`, `29-mobile-only-android.md`.
> This file is the **decision + system** layer above 01 §7 / 24 §10:
> which buildings are enterable, how entering/leaving works end to end,
> and what the kit must therefore be split into. It does not replace
> their shader/camera detail.
>
> **Labels:** `[Sourced]` = documented/measured externally (Sources §16),
> `[Canon]` = Neonyne/canon/master-directive direction,
> `[Proposal]` = Eclipsia starting choice, not proven — validate in
> greybox and on device at gameplay zoom, `[Verify in Blazium]` =
> check in the actual 0.9.149 build, `[gate]` = pass/fail checkpoint.
> Canon + master directive win on any conflict. Numbers without a
> source are proposals, never quote them as facts.

> **Environment-fit pointer (2026-12-28):** 04 §"Making the 3D environment
> fit the detailed 2D cast" owns environment↔cast cohesion (gates EF1–EF9,
> all NOT RUN, proposals until A/B + Neonyne verdict). This file owns interiors/occlusion; interior value band, zone tint and sprite readability floor follow 04 EF3/EF8 per-map presets, same density inside and out (EF1).


## 0. The one-paragraph answer

Three different problems are routinely conflated; solve them separately
`[Proposal]`: **(A) Elyra walks *behind* a house/tree/stall** — a
visibility system (design-it-away → occluder dither-fade → X-ray safety
net, 01 §7 / 24 §10). **(B) Elyra walks *into* a building** — an
enterable-building system (roof + camera-side walls cut away in place,
interior revealed where it physically is). **(C) Elyra enters a space
that cannot fit inside its footprint** (large hall, dungeon, scripted
story room) — a separate interior scene behind a door warp with a
fade. Chapter 1 recommendation `[Proposal]`: **hybrid, mostly B-lite** —
a *small* number of hero enterable buildings done properly in place,
every other Briarford house an honest non-enterable facade, at most
one C-type interior if a story beat truly needs it, and system A
covering every tall mass regardless. Do not make every house enterable
in Ch1: interior cost is per-building art + collision + nav + lighting
+ NPC/quest state, and an empty enterable house is worse than a good
facade (affordance honesty cuts both ways — see §2).

## 1. Reference families (what shipped games do)

`[Sourced]` The classic split, well summarised in the Tycho study
notes (Sources): **separate interior maps** (Stardew Valley, most
JRPGs — door is a warp, no cutaway problem, inside need not match
outside) vs **in-place cutaway** (Ultima VII, Fallout 1/2, The Sims,
Project Zomboid, RimWorld — inside is under the roof, renderer hides
what is above/in front of the player). In-place sub-rules `[Sourced]`:

| Rule | Example | Behaviour | Catch |
|---|---|---|---|
| Height cut | Ultima VII | Hide everything above the avatar's head level | Every roof/upper floor on screen vanishes at once |
| Region flood | Fallout 1/2 | Hide the connected roof region the player stands under | Roofs must be grouped by building |
| Wall modes | The Sims 4 | Walls up / cutaway (near-camera walls hidden, far walls up, half-walls stay) / walls down; only viewed floor cut | Player-managed mode; per-wall logic |
| Room cutaway + building hiding | Project Zomboid | Camera-side (S/E) walls of your room drop to stubs; walking behind a building collapses its upper floors/roof; peeking through door/window cuts the room beyond | Needs a real room/building model; a malformed room never cuts away |
| No roofs drawn | RimWorld | Roofs exist as overlay only | Loses the town-over-roofs silhouette Eclipsia wants `[Canon: landmark over roofs, 06]` |
| Egg / hole | Fallout 2, Diablo II | Translucent/dithered hole around the player in the occluder | Keeps building readable; more shader work |

Lessons to steal `[Proposal, from sourced patterns]`:

1. **Scope the cut to the building/room Elyra is in or behind**, never
   the whole screen (Fallout flood > Ultima height cut; Zomboid moved
   from wholesale screen cutaway to Sims-style per-room cutaway because
   buildings looked sliced most of the time `[Sourced]`).
2. **Front walls become stubs, they don't vanish** (Sims/Zomboid
   `[Sourced]`): a stub keeps the footprint, doorway and "this is a
   wall" reading, and still blocks movement/sight logically.
3. **Behind-building hiding and in-room cutaway are different rules**
   (Zomboid `[Sourced]`) — matching our A/B split in §0. A roof can
   correctly vanish while the wall in front of Elyra stays up.
4. **Fade by dither, not alpha**, to stay in palette and out of the
   transparent sort (Tycho notes recommend Bayer screen-door over
   alpha for a palette-locked look `[Sourced pattern]`; 24 §10 already
   adopts this for Eclipsia).
5. Separate interiors are not a failure mode — they are the right tool
   when inside ≠ footprint, when the interior is a combat arena, or
   when streaming/lighting must be fully controlled (§3).

## 2. The enterable decision (per building, recorded)

Every building in a town gets exactly one class in its data (§7),
decided at greybox, not after art `[Proposal]`:

| Class | Meaning | Player reading | Ch1 use `[Proposal]` |
|---|---|---|---|
| `facade` | Not enterable; exterior shell only (03 house recipe) | Door shut/no handle glow, windows dark or warm-lit, no prompt | Most Briarford houses |
| `enterable_inplace` | Real interior inside the footprint; roof/front-wall cutaway (system B) | Door prompt or walk-in threshold, lit interior visible on entry | 2–4 hero buildings (§14) |
| `enterable_scene` | Door warp to separate interior scene (system C) | Door prompt, fade transition | 0–1 in Ch1, only if story needs it |
| `open_structure` | No roof to hide: shrine terrace, market stall, porch, ruin, ford post | Walk under/through freely | Shrine, stalls — occlusion system A only |

Decision rules:

- **Affordance honesty `[canon-adjacent, 06]`:** if it looks enterable
  it must be; conversely a facade must not tease (no ajar door, no
  glowing handle, no quest marker inside a facade). A locked-but-real
  door is a story state, shown as locked, with a reason.
- **Enterable only if it earns it:** quest/dialogue staging, a service
  (healer, workshop, rest), a secret/loot beat, or a routine anchor an
  NPC visibly uses. "Realism" alone does not earn an interior on a
  phone budget `[Proposal]`.
- **Combat indoors is a separate decision** (open decision §15):
  shard forms + dash + telegraphs need floor area and camera headroom;
  default `[Proposal]` Ch1 interiors are safe/social, combat stays
  outdoors/arena. If combat indoors is ever allowed, the room is
  designed as an arena first (07) and classed `enterable_scene`.
- **One storey enterable in Ch1** `[Proposal]`: multi-storey cutaway
  (which floor is cut, stairs, upper-floor NPCs) is Zomboid-grade
  complexity. Two-storey *facades* are fine; their upper floor is
  never entered. Revisit only with a proven one-storey system.
- **Footprint honesty for in-place:** interior walls sit inside the
  exterior shell; a 4×6 m house holds a 4×6 m room. If design wants
  bigger, it is `enterable_scene` — do not quietly stretch in-place
  rooms past the shell, players read the lie from the roofline.

## 3. System C — separate interior scenes (door warp)

Use when: interior larger than footprint, dungeon/cave, scripted
set-piece, heavy unique lighting, or a combat arena `[Proposal]`.

- **Transition = workflow 20's machine:** claim → load → verify →
  move → release, input locked, fade with real threaded-load progress
  (`ResourceLoader.load_threaded_request`, poll status, `get` only
  when loaded `[Sourced, 20]`). Exterior cell stays resident at
  proxy-or-better so exiting is instant `[Sourced pattern, 20]`.
- **Preload on approach:** start the threaded load when Elyra enters a
  radius around the door (or the quest pins it), so the fade is short;
  never start loading on the button press and show a spinner for a
  one-room interior `[Proposal]`. Small interiors should feel like a
  breath (fade out/in), not a loading screen.
- **Door contract:** stable string ID (`door.briarford.workshop`),
  spawn point + facing on both sides, return spawn never inside the
  door swing/trigger (no re-trigger loop), camera snap (no swoop
  across unloaded space) `[Proposal, extends 20]`.
- **State:** interior deltas (opened chest, quest stage, NPC present)
  in save keyed by stable IDs, applied on activation before input
  unlocks `[Sourced pattern, 20]`. Saving inside an interior must
  reload inside it (or at its door) — never at a sanctuary by accident.
- **Lighting/fog/audio are the interior's own** (§9); nothing leaks
  from the plaza through the warp.
- Anti-pattern: warp interiors for ordinary houses. It breaks the
  open-world promise (21: one connected continent, diegetic gating),
  hides NPC routines, and every warp is a loading/edge-case surface.

## 4. System B — in-place cutaway (the Briarford hero house)

### 4.1 What gets hidden, in what order

On Elyra crossing the threshold into an `enterable_inplace` building
`[Proposal]`:

1. **Roof group** (roof slabs, ridge, gable infill above wall plate,
   chimney above roofline stays or fades with roof — pick per kit,
   §11) dither-fades to fully hidden over ~0.25–0.4 s.
2. **Camera-side walls** (the two faces the fixed iso camera sees —
   south/east in Briarford's rig, confirm against the locked yaw in
   01) drop to **stubs**: swap full wall mesh → stub mesh (same
   footprint, ~0.3–0.5 m tall, capped top edge) or dither-fade the
   upper portion if the kit is built in two bands (§11). Stub swap
   reads better than a ghost wall `[Proposal, Sims/Zomboid pattern]`.
3. **Interior contents** (furniture, NPCs, interactables) were already
   there but dormant/hidden (§10); they become visible/active. No
   pop-in of furniture after the roof is gone — reveal order is
   contents-ready *then* roof fade, or contents fade in with the roof.
4. **Far walls stay up** (north/west): they are the backdrop, carry
   windows/shelves/storytelling, and keep the room reading as a room.
5. **Door leaf** opens (swing/slide) or is already open; a closed door
   mesh must never block the revealed interior view or the exit lane.

On exit, reverse with hysteresis (§6): roof returns only once Elyra is
clearly outside the footprint + margin, so standing in the doorway
does not strobe the roof.

### 4.2 Peeking

Standing at an open door/window looking in (Zomboid peek `[Sourced]`)
is `[Proposal]` **optional polish, not Ch1 core**: it needs
line-of-sight room detection and reveals interiors the player has not
entered (spoilers, NPC privacy beats). Ch1 rule: interior reveals on
entry only; windows are emissive/dark panes (03), not see-through.
Record peek as a later upgrade if playtests ask for it.

### 4.3 What the player must still read while cut away

- Footprint + doorway (stubs + floor edge), far-wall identity (whose
  house is this), Elyra + every NPC/interactable inside, exit route.
- Neighbouring buildings keep their roofs (region-flood scoping §1) —
  the town must not look bombed because Elyra entered one house.
- The cut building's **shadow stays solid** on the ground/street
  (24 §10: dithered shadow = checkerboard floor `[Sourced pattern]`).
  Interior floor receiving the roof's shadow is wrong once revealed —
  see §9 for the shadow/lighting hand-off.

## 5. System A — Elyra behind things (occlusion visibility)

Extends 01 §7 / 24 §10; this section adds the *policy* layer.

Layered, cheapest first `[Proposal]`:

1. **Design it away** `[canon-adjacent, 06]`: tall masses north/west/
   east of play space, low fences/stalls/hedges on the camera side,
   shallow eaves, streets that don't force walking behind houses.
   South-edge walk test for every tall mass (06 checklist).
2. **Occluder dither-fade:** camera→Elyra rays (feet/chest/head),
   2-of-3 blocked for ~0.2 s before fading, so lamp posts/eaves don't
   flicker it `[Sourced pattern, 01]`. Fade the *occluding group*
   (roof first, whole building only if needed), Bayer 4×4 screen-door
   discard via per-instance uniform, opaque pass, depth written, no
   sorting artefacts `[Proposal, 24 §10]`. Alpha-hash is the built-in
   cousin (dithered, can cast shadows `[Sourced]`); alpha *blend* on
   a house is banned `[Proposal]`: slow, sorted, can't cast shadows
   `[Sourced]`, and washes the pixel palette.
3. **X-ray safety net:** Elyra silhouette/outline visible through
   occluders (stencil X-ray `[Sourced, verify in Blazium]` or
   depth-disabled outline pass, 24 §10) — subtle, always on, so
   combat behind a tree never loses her even if fade logic misses.
4. **Hole/egg alternative:** a dithered circular hole around Elyra in
   the occluder keeps more building visible `[Sourced pattern]`.
   Prototype whole-roof fade first; hole only if whole-roof fade
   reads as "house deleted" in captures `[Proposal, 24 §10]`.

Policy rules:

- **Who gets revealed:** Elyra always. Enemies: telegraphs must be
  visible or the enemy may not attack from full occlusion — design
  rule, not shader rule `[Proposal, 24 §10 / 07]`. NPCs/interactables:
  fade occluder if a quest-critical NPC is hidden behind a house
  during dialogue/quest stage; ambient NPCs may stay hidden (they are
  not gameplay-critical) `[Proposal]`.
- **Trees/stalls/banners** are occluders too: canopy dither-fade or
  canopy raised above sightline (orchard test, 06). A tree that hides
  a telegraph is a level bug.
- **Multiple occluders in a row** (two houses, house+tree): fade all
  groups the rays hit, restore each independently with hysteresis.
- **Never fade gameplay information:** ground telegraphs, shard forms,
  interact prompts render/read above the fade (prompt UI is screen
  space; telegraph decals must not be depth-buried under a faded roof
  — test explicitly, §13).

## 6. Detection, state machine, hysteresis

One `Building` node/script owns its state; a single
`OcclusionService` (autoload or scene-level) owns raycasts and fade
targets so buildings don't each raycast `[Proposal]`.

```
States per building:  SOLID ──► REVEALING ──► REVEALED ──► RESTORING ──► SOLID
Triggers:             footprint Area3D enter/exit (system B)
                      camera-ray occlusion set membership (system A)
                      door warp claim/release (system C)
```

- **Footprint trigger (B):** `Area3D` matching the interior floor,
  slightly inset from walls so leaning on the outside wall doesn't
  reveal; door lane included so reveal starts as she crosses, not
  after she's inside a still-roofed box `[Proposal]`.
- **Ray trigger (A):** occlusion ray mask hits only the occluder
  physics layer (01 layer table: layer 7 camera-occlusion ray only).
  Occluder proxy shapes are simple boxes per building group, not
  trimesh `[Proposal]`.
- **Hysteresis everywhere:** enter threshold ≠ exit threshold
  (footprint + 0.5–1 m exit margin; ray fade-in ~0.2 s blocked,
  fade-out after ~0.3–0.5 s clear) `[Proposal]`. Roof-edge slow pan
  must not strobe (24 gate G5).
- **Fade curves:** roof 0.25–0.4 s, wall stub swap masked by the roof
  fade or a 0.15 s dither, restore 0.3–0.5 s `[Proposal]` — tune from
  captures, record final values in the building ticket.
- **Interruptions:** dash through a doorway, death inside, dialogue
  starting mid-fade, app backgrounding, fast travel from inside —
  every path lands in exactly one state with input consistent
  (extends 20's transition honesty). Death → sanctuary respawn
  restores all buildings to SOLID.
- **Determinism:** fade state is presentation only; it never gates
  quest/combat/save outcomes (20 principle: streaming/timing must not
  change gameplay).

## 7. Building data contract

Authored per building, validated by a checker script before build
`[Proposal, extends 20 manifest idea]`:

```
building_id        "bld.briarford.workshop"   (stable, never reused)
class              facade | enterable_inplace | enterable_scene | open_structure
footprint          rect/polygon + floor height + door position/facing
groups             roof[], front_walls[], far_walls[], floor, interior[]
occluder_proxy     box(es) on occlusion layer, per fade group
collision          static shapes (walls/door lane/stubs still collide)
nav                region id / link ids (§10)
lighting_state     interior ambient/omni preset id (§9)
interior_scene     path (class C only) + preload radius
npc_anchors        routine posts inside/outside (§10)
quest_pins         stages that pin NPCs/props resident
budgets            tris / draw calls / lights, interior + exterior
```

- Groups are **node groups with per-instance fade uniforms**, never
  shared-material mutation (mutating a shared material fades the whole
  street — 01/24). Per-instance uniforms require `instance uniform`
  in the shader and `set_instance_shader_parameter` per
  `GeometryInstance3D` `[Sourced]`.
- **GridMap warning:** per-tile fade is not natural in GridMap
  (24 §10); hero/enterable buildings are free-placed scenes (01).
  GridMap remains for streets/floors/fences that never fade.
- **MultiMesh warning:** instanced copies share one fade state;
  anything that fades individually (roofs, canopies over play space)
  is not MultiMesh, or the whole set fades together `[Proposal]`.

## 8. Camera behaviour

- Fixed iso rig (01) does not rotate for interiors `[Proposal]`:
  rotating the camera indoors breaks the town mental map and every
  south-edge design decision. Interior readability comes from cutaway,
  not camera moves.
- **Bounds + zoom per space** (01): interior camera bounds clamp to
  the room + margin so the frame doesn't show void behind far walls;
  optional slight zoom-in indoors (test: zoom change during roof fade
  can feel like a lurch — ease over the fade duration or don't)
  `[Proposal]`.
- **Lookahead** reduces indoors (small room, walls near) and restores
  outdoors; doorway crossing must not whip the camera.
- Cutaway + camera bounds together guarantee: Elyra, exit door, and
  every interactable in the room are framable without the player
  fighting the rig. If a room needs camera wrestling, the room is
  wrong, not the camera.

## 9. Interior lighting & atmosphere

Extends 24 §3/§7. Interiors get a **separate lighting state** swapped/
blended on entry; plaza sun settings never leak indoors `[Proposal, 24]`.

- **State blend, not snap:** ambient colour/energy, fog (off or local
  indoors — never inherit plaza fog through a doorway, 24), and
  exposure/tonemap offsets ease over the roof-fade duration so entry
  reads as "stepping inside", not a filter pop `[Proposal]`.
- **Sun shadow hand-off:** outdoors the one shadowed directional
  (24) casts the roof shadow; once revealed, that shadow would darken
  the interior floor. Options `[Proposal]`: keep roof shadow-casting
  via a shadow-only proxy but exclude interior floor from receiving
  it (layer/material trick — verify), or fade sun contribution
  indoors via the lighting state and let warm omnis carry the room.
  Pick by capture; the checkerboard/dithered-shadow failure is banned.
- **Interior lights:** warm `OmniLight3D`, shadows off, small range,
  pooled (≤2–3 active near camera, 24/08); emissive + halo + decal
  light pools for the rest. A fireplace/forge is the hero light;
  candles are emissive sprites, not lights `[Proposal]`.
- **Windows:** emissive pane material variant (03) — warm at night,
  pale by day; window light shafts are fake (decal/quad), not volumetrics.
- **LightmapGI** only for fixed-time interiors, and only on the Mobile
  renderer: baked lightmaps are near-free at runtime and suit mobile
  `[Sourced]`, but baking needs Forward+/Mobile (not Compatibility),
  UV2 on every baked mesh, and re-bakes on layout change `[Sourced]`.
  Note 24's warning: project renderer state must be settled (gate G0)
  before any of this is tuned. Default Ch1 `[Proposal]`: no lightmaps;
  vertex-colour AO + ambient state + omnis. Add LightmapGI only if a
  hero interior capture proves it needs it.
- **Day/night:** an in-place interior follows world time (window
  colour, ambient blend); a scene interior may lock time for story.
  Record per building in the data contract.
- **Audio** (14): interior = thinned bed + room tone, door SFX on
  threshold, exterior ambience ducked; crossfade with the roof fade.

## 10. Collision, navigation, NPCs, streaming

- **Collision is state-independent:** stubs collide like walls, faded
  roofs still collide (Elyra can't jump/dash onto a revealed roof
  unless designed), door lane is the only opening. Invisible blockers
  only where visuals imply blocking (01). Door leaf collision must
  not trap Elyra/NPCs mid-swing — leaf is non-colliding or
  trigger-opened before contact `[Proposal]`.
- **Navmesh includes interiors** for `enterable_inplace`: bake with
  interior floor + door lane; agent radius/height match capsules;
  re-bake after layout change; debug-visible nav in QC (01).
  `NavigationLink3D` connects meshes over arbitrary distance
  (teleporters, gaps) but does not move agents by itself — movement
  handling is custom code `[Sourced]`. Use links for scene-interior
  doors and stairs; use real baked mesh for walk-in doors so NPC
  routines flow naturally `[Proposal]`.
- **NPC routines cross thresholds** (06: home → work → plaza):
  an NPC entering a facade despawns at the door (honest: they went
  inside); an NPC in an enterable building is present inside, with
  anchors. Quest-pinned NPCs are never despawned by distance/state
  (20). If Elyra is inside and the NPC's routine says leave, they
  walk out through the door — no teleporting in view `[Proposal]`.
- **Streaming/residency:** in-place interior contents are part of the
  town cell but dormant when SOLID (hidden, no AI ticks, no lights)
  and activated on reveal; scene interiors load on approach (§3).
  Exterior stays resident while inside so exit is instant (20).
  Interior contents of *neighbouring* houses are never all resident
  at full detail — that is the mobile memory trap (§12).
- **Save inside:** position + building ID + state; load restores
  REVEALED state, lighting state and camera bounds before input
  unlocks. Autosave triggers avoid mid-transition (20).

## 11. Building-kit implications (feeds 03)

The kit must be authored for cutaway from the first piece; retrofitting
a merged house shell into fade groups is a remodel `[Proposal]`:

- **Split every enterable/hero building into groups:** `roof`,
  `front_wall_full`, `front_wall_stub`, `far_walls`, `floor`,
  `interior_props`, `door`, `occluder_proxy`, `collision`. Facades
  may merge exterior-only (03) but still split `roof` from `walls`
  so system A can fade roof-only behind-house.
- **Wall banding:** front walls built as lower band (stub height) +
  upper band, same texture/trim, capped top edge on the lower band —
  stub swap then needs no extra mesh, just hiding the upper band.
  Window/door pieces need stub variants (sill remains, opening above
  stub height goes) `[Proposal]`.
- **Interior faces are real:** far walls need interior material/trim
  (plaster, shelves, hearth), floor is a dressed surface (boards/
  stone, rug, wear path door→hearth), ceiling underside is never seen
  in cutaway — don't model it. Backface culling intentional per piece
  (01): a wall seen from inside must not be invisible.
- **Grid contract holds:** 2 m planning grid, 3 m storey, door clear
  width ≥1.2 m, Elyra capsule ~0.35 m radius / 1.7 m `[Proposal, 01]`;
  1 m/0.5 m kit grid + locked roof pitch (03). Interior furniture
  keeps door lanes and NPC anchors clear by the same metrics.
- **Texel density/palette identical inside and out** (04): an interior
  at different density reads as a different game. Interior palette =
  warmer/darker ramp of the same family (30).
- **Naming:** `house_briarford_a_roof`, `..._wall_front_upper`,
  `..._wall_front_stub`, `..._interior` (extends 03 naming) so group
  assignment is mechanical, not detective work.
- **LOD/visibility:** interior props get visibility ranges tied to
  reveal state, not just distance; roof LOD must keep silhouette
  (03 auto-LOD warning) since roofs are the town skyline.

## 12. Mobile performance

- **The fade itself is cheap; the contents are not.** Dither discard
  can hurt tile-GPU early-z/hidden-surface removal `[Sourced pattern,
  24/08]` — only occluder-group materials carry the discard shader,
  and only while fading if variant switching proves feasible.
  Alpha-blend houses would be worse: sorted, overdraw, no shadows
  `[Sourced]`.
- **Occlusion culling** (`OccluderInstance3D`, CPU-rasterised buffer,
  occludee AABB must be fully hidden `[Sourced]`): most effective in
  indoor scenes with many small rooms, benefits the Mobile renderer
  (no depth prepass) `[Sourced]` — but an elevated iso camera sees
  over most walls, so outdoor benefit is limited (20), it costs CPU
  every frame, and **a baked occluder for a roof that fades will cull
  things that should now be visible** `[Proposal warning]`. Rule:
  no occluders baked from fade groups; test occlusion culling only
  inside scene interiors/dungeons, keep only on measured win.
- **Budgets** `[Proposal, validate vs 08/29]`: per enterable building
  interior ≤ ~15 draw calls, ≤2 real lights, interior tris within the
  03 house-shell envelope (1,500–4,000 exterior) plus a similar
  interior allowance; town worst-view (plaza + revealed interior +
  combat) is the device-proof shot, not an empty street.
- **No per-frame allocations** in detection: raycasts on a fixed
  cadence (e.g. every physics frame for 3 rays is fine; per-building
  `_process` polling is not), fade updates only for transitioning
  buildings `[Proposal, 40]`.
- **Thermal/frame proof** on the target phone class (29): enter/exit
  loop + behind-house combat + night interior, sustained, not a
  10-second capture.

## 13. QA gates

Makers never self-QC `[Canon]`; PASS/FAIL/BLOCKED/NOT RUN honest.
Extends 24 gate G5.

- **[gate I0] Decision recorded:** every Briarford building classed
  (§2) in data; no unclassed building reaches art.
- **[gate I1] One-house proof:** single hero house, full loop —
  approach, behind-house fade, enter, roof+stub reveal, interior
  lighting blend, NPC inside, exit, restore — captured in real
  Blazium renderer at phone aspect before kit batch production.
- **[gate I2] Occlusion matrix:** behind house / inside house /
  behind tree / behind stall / two buildings in a row / enemy behind
  house (telegraph rule) / slow roof-edge pan (no strobe/swim) /
  dash through doorway / stand in doorway 10 s (no flicker).
- **[gate I3] State abuse:** death inside, save+load inside, fast
  travel from inside, dialogue mid-fade, app background mid-transition,
  door spam enter/exit ×20 — exactly one consistent state each time.
- **[gate I4] Nav/collision:** NPC routine home→work crosses door;
  Elyra capsule through every door/stair; no stub/roof collision
  leaks; nav debug view clean.
- **[gate I5] Lighting:** day + night entry/exit captures; no plaza
  fog/sun leak; shadow solid, interior floor not roof-shadowed;
  Elyra readable against every interior floor/wall.
- **[gate I6] Device:** worst-view FPS/thermal on target phone (08/29
  method), enter/exit loop sustained; numbers recorded, not vibes.

## 14. Recommendation for Chapter 1 `[Proposal]`

1. **Briarford enterable (in-place, one storey): 3 hero buildings** —
   the healer/workshop-type service building (quest + service anchor),
   one named-NPC home (routine + storytelling), and one story-staging
   interior tied to the Ch1 beats (06 districts: plaza/market, shrine
   terrace, orchard, ford, east edge, residential lanes). Exact
   buildings are a writing/level decision (§15), not this file's.
2. **Shrine = `open_structure`** (terrace, sanctuary `[Canon]`): no
   roof cutaway needed; occlusion system A + landmark silhouette.
3. **All other houses `facade`**, roof/wall split retained for
   behind-house fade; market stalls `open_structure` with canopy fade.
4. **`enterable_scene`: zero in Ch1** unless a story beat cannot fit a
   footprint — then exactly one, built on workflow 20's machine, and
   it doubles as the dungeon-interior prototype for later chapters.
5. **Build order:** I1 one-house proof → occlusion service (A) →
   kit split rules into 03 production → remaining hero interiors →
   I2–I6 gates → only then consider peek (§4.2) or a 4th interior.
6. Later regions reuse the *system* (classes, state machine, kit
   split) with culture-specific kits (21/03) — capitals may raise the
   enterable count only after Briarford device proof.

## 15. Open decisions (for Neonyne / studio, not assumed)

- Which Briarford buildings are the 3 hero interiors, and what happens
  in each (writing + level, one by one)?
- Combat allowed indoors in Ch1, or interiors always safe? (§2)
- Walk-in threshold vs door prompt/tap to enter (touch UX, 16)?
- Peek-through-door/window reveal later, or never? (§4.2)
- Multi-storey enterable ever, or one-storey rule permanent? (§2)
- Interior zoom-in on entry: yes/no after I1 capture? (§8)

## 16. Checklists

### Per building (ticket items)
- [ ] Class recorded (§2) + data contract complete (§7)
- [ ] Groups split: roof / front upper / front stub / far walls /
      floor / interior / door / occluder proxy / collision
- [ ] South-edge + behind-house walk passed (06 + §5)
- [ ] Enter/exit/doorway-stand/dash-through tested, hysteresis tuned
- [ ] Interior lighting state day+night, shadow hand-off checked
- [ ] Nav baked, NPC anchors + routine crossing tested
- [ ] Save/load/death/fast-travel from inside tested
- [ ] Budgets recorded; worst-view device capture attached
- [ ] Independent QC sign-off (maker ≠ checker)

### Per system change
- [ ] Shared-material safety: fade affects one building only
- [ ] No alpha-blend building materials introduced
- [ ] No occluder baked from a fade group
- [ ] GridMap/MultiMesh not used for individually-fading pieces
- [ ] Fade state never gates quest/combat/save outcomes

## 17. Anti-patterns

- Every house enterable, most empty — cost without content.
- Whole-screen height cut — town looks sliced (Ultima/Zomboid lesson).
- Alpha-blend ghost houses — sorting, overdraw, lost shadows, washed palette.
- Shared material fade — whole street ghosts together.
- Merged house shell retrofitted for cutaway — remodel, not a tweak.
- Interior bigger than footprint in-place — roofline lie.
- Warp doors on ordinary houses — breaks open-world continuity.
- Faded roof still baked as occluder — invisible-but-culled interior.
- Camera rotation indoors — breaks iso contract + mental map.
- Plaza fog/sun leaking indoors; dithered checkerboard shadows.
- NPC teleporting in view at thresholds; quest NPC despawned by state.
- Telegraph/enemy hidden behind unfaded occluder during combat.
- Reveal pop-in: furniture/NPCs appearing after roof already gone.
- Doorway strobe: no hysteresis, roof flickers as Elyra stands in door.

## 18. Sources

External (accessed 2026-12-27):

- Buildings/interiors/seeing-behind in iso view — families, height cut
  vs region flood, Sims wall modes, Zomboid cutaway, Bayer fade:
  https://doctorallen.github.io/tycho/docs/study/notes/buildings_interiors_sorting.html
  and https://doctorallen.github.io/tycho/docs/study/buildings.html
- Project Zomboid cutaway behaviour (room stubs, building hiding, peek):
  https://pzfans.com/project-zomboid-walls-not-disappearing/
  and https://www.codewizardry.org/games/project-zomboid/articles/drawing-the-isometric-world/
- Godot StandardMaterial3D transparency modes (alpha vs scissor vs
  hash/dither, shadow casting):
  https://docs.godotengine.org/en/4.3/tutorials/3d/standard_material_3d.html
- Godot occlusion culling (CPU buffer, AABB rule, indoor strength,
  Mobile-renderer benefit):
  https://docs.godotengine.org/en/4.1/tutorials/3d/occlusion_culling.html
  and https://docs.godotengine.org/en/4.0/classes/class_occluderinstance3d.html
- Godot LightmapGI (runtime cost, Mobile/Forward+ only, UV2, static):
  https://docs.godotengine.org/en/4.2/tutorials/3d/global_illumination/using_lightmap_gi.html
  and https://docs.godotengine.org/en/4.1/classes/class_lightmapgi.html
- Godot NavigationLink3D (links route, don't move agents):
  https://docs.godotengine.org/en/4.1/tutorials/navigation/navigation_using_navigationlinks.html
  and https://docs.godotengine.org/en/4.0/classes/class_navigationlink3d.html
- Godot per-instance shader uniforms:
  https://docs.godotengine.org/en/4.1/classes/class_geometryinstance3d.html

Internal: workflows 01 §7, 03, 06, 08, 20, 21, 24 §10 (gate G5), 29;
canon/master directive for project lock, Briarford, sanctuary,
affordance/consistency rules. Where this file extends 01/24, the
extension is labelled `[Proposal]`.
