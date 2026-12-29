# 152 — Camera, Sorting, Performance & Proof Gate: Route B 2.5D, Route A Fallback, POCO Arena Slice

> Locks: user 2026-12-29 "100% this style" — high-angle three-quarter top-down (not pure overhead, not classic isometric diamond), 2D characters/mobs rigged sprites (149), pretty 2D environment no 3D buildings (150), fluid VFX (151), RED telegraphs, Android-only, POCO X6 Pro 5G 12 GB target class without using it all, no hard RAM cap (optimise/stream).
> Owner: camera route decision, depth sorting, performance budgets, arena proof gate / migrate-stay evidence. Unity/packages/Addressables/keystore = 146, world spine = 148, mobile = 08/29, QC verdict system = 58. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Status: **Candidate method + gate definition, slice NOT built/proven. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0.** Unity proof slice exists (grey 3D town candidate, APK build FAIL sdkmanager proxy, URP Lit black beta/Xvfb); it does not prove this style. Device/FPS/touch/thermal/playtest/user verdict NOT RUN.

Do not commit the full rewrite on screenshots. One arena slice on
the POCO proves look + feel + FPS, or the route changes. Editor
FPS proves nothing.

## 1. Camera & routes (pick in prototype)

High-angle three-quarter top-down: ground plane/paths/elliptical
rings seen from above at oblique angle, characters upright
readable sprites, no diamond-tile isometric grid. **Character
scale copy reference ~150 px at 720p; arena slice shows numbered
140/150/170, user picks readability (supersedes 170-190).**

### Route B — 2.5D ground plane + billboard sprites (recommended)

- Ground flat textured plane (painted chunks/tilemap texture,
  150) viewed by tilted orthographic camera ~50–60° pitch.
  Characters/trees/buildings/props upright flat sprites/quads on
  plane, **yaw-billboard only** (never pitch, or falling cards).
- Depth real: alpha-cutout materials with depth write for
  characters/props/buildings = per-pixel occlusion; only
  VFX/glow transparent and sorted (151).
- Fog, light pools, god-ray quads, parallax hills natural.
  Ground painted plan-view; tilt creates three-quarter look.
- Cons: pixel-perfect harder at glancing angles, transparent
  sorting care, sprite lighting needs custom lit-sprite material.
- Still zero 3D buildings: buildings are upright 2D cutouts (150).

### Route A — Pure 2D rig (fallback, same project/art/rig)

- Everything 2D sprites screen space, orthographic no tilt, art
  drawn three-quarter. Depth = Y-sort lower-on-screen in front.
  Unity Sorting Layers + Transparency Sort Mode Custom Axis
  (0,1,0); Blazium/Godot `y_sort_enabled`, parts sort as one unit
  at feet pivot, same `z_index`.
- Ground rings ellipse sprites ~0.45 Y scale; movement Y speed
  ~0.75× matching foreshortening.
- Pros pixel-crisp, predictable sorting, cheap. Cons no real
  parallax/fog depth, occlusion faked layers, camera tilt/zoom
  limited. Fallback if Route B sorting/lighting fights us.

### Route C — Sprite parts on true 3D skeleton (not base)

Reference author's claimed method. Real foreshortening/per-part
depth, but card look at extremes, pixel stretch, sorting pain,
no proven pipeline. Borrow only for weapons/VFX arcs in 3D
space. Not recommended as foundation without slice evidence.

### Engine note

Continue Unity proof (2D Animation, Shader Graph, particles,
Addressables fit), gate full rewrite on slice. Blazium/Godot is
honestly better at pure 2D (native Skeleton2D/Bone2D, y-sort,
autotiling, lighter runtime, ~65k lines GDScript existing) — if
Unity slice fails device/APK/look, Blazium pure-2D fallback is a
real option, not defeat. Decision = slice evidence + user verdict.

## 2. Sorting rules (hard)

- Depth stack 150 §5 is law: parallax → fog → ground → decals/
  rings/shadows → Y-sorted world → canopy/roof → foreground →
  VFX → UI. Character parts sort as one unit at feet pivot;
  halo/weapon/FX anchors defined in 149/151, never free-floating
  sort orders invented per asset.
- Walk-behind test mandatory: tree, building, stall, fence,
  cliff — player behind occluded/faded correctly, in front
  covers base, telegraph visible both cases.
- Transparent objects declare sort band + pivot; alpha-cutout
  depth-write preferred Route B. Sorting bug = FAIL, not polish.

## 3. Performance budgets (POCO X6 Pro, prove on device)

Starting budgets, chosen conventions not engine facts; stricter
wins interim, device proof replaces:

- 60 FPS aim / stable 30 floor; `Application.targetFrameRate=60`
  explicit (mobile defaults 30). Render scale 0.8–1.0 dynamic.
  Thermal test 15 min sustained, not 30 s burst.
- Draw calls ≤150 plaza/arena (atlases + instanced scatter +
  chunk tilemaps). Overdraw real budget: fog, additive VFX,
  transparent cloak/canopy fades — profile overdraw view.
- Textures ASTC (6×6 default, 4×4 hero/UI, 8×8 backgrounds),
  atlases per area, Addressables streaming chunks, no Read/Write
  textures. PSS ≤1.5 GB target, no hard RAM cap lock.
- Rig ~25–35 parts/character, GPU skinning cloth only; ≤12
  rigged characters on screen in slice, distant NPCs flipbook/
  simple rig. Dynamic lights ≤8 visible (150).
- Profile Development Build + Profiler + Android GPU Inspector
  (installed, 146 §6I) from day one.

## 4. Proof arena gate (the decision slice)

One arena, Unity, Route B (fallback A), grey-to-pretty one scene:

1. **Elyra rig** S/SE/E/NE/N + mirror (149), idle/run/dash/
   3-hit combo/hurt, spring cloak/scarf/halo, daggers separate.
2. **Arena**: painted ground chunk field+path+flowers/grass
   scatter, 3 trees + 1 building cutout roof fade, fence/stall
   props, fog + parallax hills + foreground framing, lamp pool
   (150). No 3D buildings anywhere in slice.
3. **Combat dummy mob** simple rig, slash arcs, RED ground-ring
   telegraph, dash afterimages, hitstop/shake/flash, damage
   numbers (151).
4. **Camera** follow + lookahead, ortho, sorting walk-behind
   tree/building test, markers-off landmark read.
5. **Device proof**: APK installs POCO, 60/30 FPS measured,
   touch joystick+buttons, 15-min thermal, screenshot/video
   game size for user verdict. Addressables catalog before first
   build + durable keystore vault/backups/fingerprint (146) —
   slice APK still needs signing discipline, no publish without
   explicit approval, no force-push.
6. **Independent QC** (maker ≠ QC) + user look/feel verdict =
   migrate/stay + Route A/B decision. Gate 1A stays 0/18 until
   legs actually pass; slice is candidate proof, not Chapter 1.

FAIL conditions: APK cannot build/install, FPS floor missed,
sorting/telegraph unreadable, rig mush/cloak glide at game size,
user look/feel verdict no. FAIL → fix or Route A/Blazium
fallback decision with evidence, never silent scope shrink.

## 5. Risks

Unity beta + sdkmanager APK failure unresolved; keystore vault/
backups owed; sorting tax; pixel rotation shimmer; overdraw;
part-art cost (149); AI consistency drift; 32-direction creep.
Each risk has owner Playbook; this file owns gate evidence.

## 6. Checklist

- [ ] Route B slice built, Route A fallback kept same art/rig
- [ ] Camera three-quarter top-down 50-60°, yaw-billboard only, scale 140/150/170 numbered user pick
- [ ] Sorting walk-behind PASS tree/building/stall/cliff
- [ ] Budgets §3 measured POCO, thermal 15 min, overdraw viewed
- [ ] APK/keystore/Addressables per 146, no publish w/o approval
- [ ] Independent QC + user look/feel verdict recorded
- [ ] PASS/FAIL/NOT RUN honest; candidate ≠ final; Gate 0/18
      until legs pass

## Sources (research 2026-12-29, re-verify before use)

Unity 2D Animation/Sprite Skin, sprite sorting Custom Axis
top-down, Renderer 2D transparency sort, Pixel Perfect Camera,
Rule Tiles, Sprite Atlas, mobile rendering optimization, URP
performance configuration (docs.unity.com); Godot Skeleton2D
(docs.godotengine.org); COA Tools (github.com/Aodaruma/coa_tools2);
DragonBones Unity runtime MIT (github.com/dragonbones).
Reference post: reddit r/aigamedev fluid pixel action — style
reference only, implementation claims unverified, no assets copied.

## 7. Guides researched 2026-12-29 — sorting specifics

- **Route A exact setup:** Renderer 2D asset Transparency Sort
  Mode = Custom Axis, axis (0,1,0) — higher on screen drawn
  first/behind, lower in front. Every sorted Sprite Renderer:
  **Sprite Sort Point = Pivot** (default Center is the classic
  bug), pivot at feet for characters, base for props/trees.
  Sorted objects share Sorting Layer + Order in Layer or
  Y-sort never gets to decide. Tilemap Individual mode only
  where tiles interleave; Chunk elsewhere (150 §10).
- **Sorting Group = character unit:** rig parts (149) under one
  Sorting Group sort against world at feet pivot while part
  order stays internal — implements §2 "parts sort as one unit".
  Halo/weapon/FX anchors inside group with fixed internal order.
- **Priority order reminder:** Sorting Layer → Order in Layer →
  render queue → distance/custom axis → Sorting Group → material.
  Debugging wrong draw order walks this list top-down; do not
  randomly bump Order in Layer per asset.
- Route B equivalent: alpha-cutout depth-write (§1) replaces
  Y-sort for opaque-ish cutouts; transparent VFX/glow/fades keep
  declared sort bands. Walk-behind test (§4) proves both routes.
- Reddit evidence/inference for camera/world: high-angle
  three-quarter top-down observed, 2.5D hybrid depth, author
  3D-rig claim, engine undisclosed — full record 149 §10.
  Alabaster Dawn (author's stated reference) is 2.5D pixel
  sprites + 3D depth/lighting — supports Route B shape, not
  proof of author's implementation.
- Links: Unity sorting sprites (official)
  https://docs.unity.com/en-us/engine/6000.7/manual/unity2d/sprite/sort-sprites/2d-renderer-sorting
  Unity Learn decorative sprites Y-sort tutorial
  https://learn.unity.com/course/2D-adventure-robot-repair/unit/game-environment-and-physics/tutorial/create-decorative-objects-using-sprites?version=6.7
  Unity Learn 2D tech art essentials
  https://learn.unity.com/article/2d-in-unity-tech-art-essentials
