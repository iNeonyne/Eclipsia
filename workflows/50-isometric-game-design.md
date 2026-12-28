# 50 — Isometric Game Design

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 1. The one-sentence contract; 2. Terminology correction — read before touching any camera; 3. History in one page — why iso keeps returning; 4. Reference teardown — adopt / adapt / reject; 5. Camera contract — lock before asset production; 6. Movement, aim, and the depth ambiguity; 7. Level grammar for a locked iso camera; 8. Arenas and encounter space; 9. Telegraphs, AoE, projectiles, feedback; 10. Mobile iso: scale, thumbs, value, texels. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Project lock:** Eclipsia — story dark-fantasy action RPG, **3D isometric,
> orthographic, locked camera**, Blazium/Godot, Blender models with
> pixel-style textures, **mobile-only Android, no desktop**, Elyra
> crystal-shard combat (Dual Blades / Sword / Scythe, dash, soft auto-aim),
> Briarford town in Chapter 1. Canon and the master directive win on any
> conflict with this file; flag the conflict instead of silently following it.
>
> **Labels:** `[Sourced]` = supported by a cited source. `[derived]` =
> geometry/math consequence. `[Proposal]` = Eclipsia starting rule or number
> to validate in greybox / on device — never quote it to Neonyne as proven.
> Several iso-specific web sources are practitioner guides, not studies;
> their numeric bands are hypotheses until Eclipsia playtests confirm them.
>
> **Scope of this playbook:** the *design* of isometric play — what the view
> gives/takes, projection choice, camera contract, movement/aim feel, level
> and arena grammar, height, occlusion, secrets, mobile readability, art
> value rules, pitfalls, and QC gates. Engine implementation lives in
> `01-godot-3d-isometric.md` + `28-engine-blazium-godot-deep.md`; town layout
> in `06`/`21`; interiors in `43`; combat numbers in `07`/`48`; touch layout
> in `29`; art bible in `30`. This file is the spatial contract that binds
> them: **camera ↔ ground plane ↔ height ↔ combat readability**.

---

## 1. The one-sentence contract

Isometric is not a retro skin. It is a contract with the player:

> **The player will always understand the space — and in exchange the game
> must create mystery, height, and danger inside that understanding**
> (occlusion, darkness, knowledge, composition), not by withholding the camera.

Eclipsia wins if combat is about positioning / dash / shard-forms in a
readable arena and Briarford reads as a diorama you can navigate. It loses
if it tries to be a character-action game about aiming at bodies in 3D
space, or a town you admire but cannot read. Every reference game below
shows the same failure order: **iso failures are readability failures first,
content failures second.**

### What iso gives / takes

| Dimension | Gives | Takes / risk |
|---|---|---|
| Overview | Whole encounter, exits, hazards, formations readable with no camera control. Hades: iso "keeps even the busiest fights legible" as projectiles fill the room `[Sourced]` | Player sees more than Elyra should know — ambush/horror/discovery must be faked (fog, darkness, off-screen spawns, occlusion). Diablo I used light radius for this `[Sourced]` |
| Tactical readability | Positioning, AoE shapes, facing, cover, height legible at once | Diagonal distance is misread; screen-up ≠ world-north; depth cues ambiguous; tall objects hide characters `[Sourced]` |
| Diorama feel | Town/room as miniature stage; building faces visible; strong screenshot identity. Supergiant frames each room "as a composed illustration" `[Sourced]` | North/east façades privileged, south/west are backs; buildings become stage flats unless interiors/occlusion are solved (`43`) |
| Exploration | Landmarks, layered routes, see a reward before you can reach it — desire before access | Secrets can't hide *behind* the camera; they hide *in* occlusion, height, or knowledge. Seeing over an unclimbable wall = invisible-wall frustration |
| Combat space | 360° movement, surround threat, dash any direction, floor-plane telegraphs | No vertical aim; ranged aim is floor-plane aim. Flying shards at head height visually miss/hit confusingly without ground markers `[Proposal]` |
| Height | Elevation as vertical screen displacement; terraces, stairs, rooftops, multi-level towns. Death's Door devs chose iso for "detailed areas with verticality" `[Sourced]` | Same screen position can mean *farther* or *higher* — the core iso ambiguity (§6). CrossCode reviewers: "hard to tell how high or low platforms are" `[Sourced]` |
| Secrets | Occlusion secrets: rear lane, shrouded ladder, under-bridge route. Tunic's camera hides "secrets in plain sight" `[Sourced]` | Same occlusion causes unfair combat hiding and corner-sticking while enemies attack (also Tunic) `[Sourced]` |
| Character intimacy | Elyra always visible; outfit/shards read as silhouette; NPCs visible as a community | Faces/emotion are small. Story rides on dialogue UI/portraits, body language, staging — Supergiant compensates with large portraits `[Sourced]` |
| Mobile fit `[Proposal]` | No camera stick needed — huge touch win. One thumb move + buttons is viable | Thumbs occlude the bottom corners where iso threats enter; small screen + enemies + shard VFX collapses readability faster than PC references. Their enemy counts do **not** transfer untested |

---

## 2. Terminology correction — read before touching any camera

Almost no famous "isometric" game is mathematically true isometric. Diablo
I/II and Fallout are trimetric; most 2:1 tile games are dimetric `[Sourced]`.
Chase a readable locked angle, not mathematical purity. But get the words
right, because this exact confusion was already in Playbook 01 (fixed
2026-12-27 alongside this file):

| Camera yaw | Camera pitch | Ground-line angle on screen | Ground diamond W:H | Name |
|---:|---:|---:|---:|---|
| 45° | **−35.264°** | 30° | 1.732:1 | True isometric |
| 45° | **−30°** | **26.565°** | **2:1** | Dimetric — "isometric" in games |
| 45° | −26.565° | ≈24.09° | ≈2.236:1 | Neither — a mistake if chosen by accident |
| ≠45° | various | asymmetric | asymmetric | Trimetric / general axonometric |

- `[Sourced]` True isometric: three axes equally foreshortened, 120° apart,
  ground axes at 30°, camera yaw 45° / tilt ≈35.26°. The 2:1 game form has
  ground lines at ≈26.565° and camera tilt 30°.
- `[derived]` A square tile's diamond height = width × sin(pitch). Half-height
  (2:1) needs sin = 0.5 → pitch 30°. **26.57° is the slope of the resulting
  screen line, not a camera pitch.** Never write "−26.57° camera".
- `[Sourced]` Why 2:1 existed: a 30° line steps irregularly on square pixels;
  2:1 steps exactly 2px across / 1px down, giving clean 64×32 tiles.
- `[Proposal]` **Key consequence for Eclipsia:** with real 3D geometry, the
  pixel-tile reason for 2:1 largely evaporates. Choose pitch for character
  readability, combat readability, occlusion, and phone framing — not 1990s
  inheritance. 2:1 still matters only if billboard sprites / diamond ground
  art / texel snapping depend on it.

### Pitch trade-offs `[derived]` (yaw 45°, orthographic)

| Pitch | Diamond | Vertical kept cos(p) | Depth squeeze sin(p) | Ground hidden behind height h: h·cot(p) | Screen speed moving directly away* |
|---:|---:|---:|---:|---:|---:|
| 26.565° | 2.236:1 | 0.894 | 0.447 | 2.00h | 0.447v |
| **30°** | **2:1** | **0.866** | **0.500** | **1.73h** | **0.500v** |
| **35.264°** | **1.732:1** | **0.816** | **0.577** | **1.41h** | **0.577v** |
| 40° | 1.556:1 | 0.766 | 0.643 | 1.19h | 0.643v |
| 45° | 1.414:1 | 0.707 | 0.707 | 1.00h | 0.707v |

\* vs v moving screen-left/right at the same world speed.

- **−30° (2:1 dimetric):** characters taller/more heroic, façades/doors/
  banners/outfits read better — valuable for a story RPG town. Ground
  flatter, north–south distance heavily compressed, more vertical overlap
  (walls/trees hide more), northward movement looks slowest. A direct
  30°/35.3°/45° test found 30° best for character readability/personality,
  worst for occlusion, recommended where faces/outfits matter `[Sourced]`.
- **−35.264° (true iso):** more architectural/diorama/tactical; foot
  placement, ground position, AoE extent read cleaner; roofs/ground more
  prominent, façades less; south objects hide a shorter strip. Same test
  called 35.3° the balance point `[Sourced]`.
- **−45° (high iso):** cleanest ground/hitbox reading, minimal occlusion,
  but vertical height ≈71% and slim characters look stubby `[Sourced]`.
- **Trimetric (yaw ≠45°):** can favour a hero façade and break the "Diablo
  clone" diamond, but movement/aim/range become directionally asymmetric —
  identical world ranges look different by direction. `[Proposal]` Not for
  Eclipsia's main combat camera; symmetry is a gameplay feature in a fast
  shard ARPG. A small authored yaw offset for a cutscene vista is safer.
- `[Proposal]` **Decision procedure, not a coin flip:** A/B **−30° vs
  −35.264°** in one town screen + one combat arena + one boss-telegraph
  scene, same ortho size, on a phone. Judge Elyra identity, foot placement,
  north-movement feel, occlusion strip, façade-vs-roof emphasis. A custom
  −33° is legitimate in pure 3D only if nothing depends on either ratio —
  record it as deliberate custom dimetric. **Open decision until that test.**

### Orthographic vs perspective

- `[Sourced]` Ortho keeps parallel lines parallel and size constant with
  distance; no vanishing point. Constant scale is why it suits iso RPGs —
  distant units don't shrink and break spatial judgement.
- Gains `[Proposal]`: enemy/telegraph/shard size identical top and bottom of
  screen; authored composition stable; texel density can stay constant
  (what makes 3D read as pixel art `[Sourced]`); culling footprint is a
  predictable rectangle.
- Costs `[Proposal]`: no size cue for distance (depth must ride on overlap,
  shadow, value, fog, ground contact, motion); no horizon drama; height vs
  north ambiguity (§6).
- `[Proposal]` Ortho is locked for Eclipsia. Do **not** fake perspective by
  scaling models by depth — that reintroduces the readability costs without
  parallax and breaks hitbox/telegraph trust.

---

## 3. History in one page — why iso keeps returning

1. **1980s, fake 3D:** Zaxxon (1982), Knight Lore — parallel projection
   revealed floor + two walls + height without 3D hardware `[Sourced]`. Iso
   was born as a *readability compromise*, never just a style.
2. **1990s, PC RPG/tactics/sim camera:** SimCity 2000, X-COM, Diablo,
   Civilization II, Fallout, Baldur's Gate; Japanese tactics (Front Mission,
   Tactics Ogre, Final Fantasy Tactics) made iso + grid + height a language
   `[Sourced]`.
3. **2000s decline:** successors went true-3D perspective (XCOM, Diablo III,
   SimCity, Civ VI) but kept the high angled framing `[Sourced]`. Lesson:
   modern "iso" success is usually **3D geometry + locked high camera** —
   exactly Eclipsia's plan. The camera contract survived; sprites didn't
   need to.
4. **2010s–now revival:** Shadowrun Returns, Pillars of Eternity, Tyranny,
   Supergiant's Bastion → Transistor → Hades — overview, composed scenes,
   controllable art cost `[Sourced]`.

Terminology honesty for benchmarks: CrossCode and Hyper Light Drifter are
3/4 top-down, not iso. Tunic / Death's Door are perspective 3D framed to
feel iso. Alabaster Dawn is officially "2.5D art style combining pixelart
with a subtle 3D perspective" `[Sourced]` (Radical Fish presskit). Eclipsia's
locked ortho iso is *more* constrained than its combat inspiration — design
for that constraint, don't wish it away.

---

## 4. Reference teardown — adopt / adapt / reject

### Diablo (1996) → Hades (2020): the action-iso lineage
Diablo: town hub → descent → loot; iso overview + light radius = dread
despite seeing the room; position-and-click combat `[Sourced]`. Hades:
direct movement/dash, authored arena rooms, build synergies, reserved-colour
readability (region palette vs god palette kept separate) `[Sourced]`.
- **Adopt:** arena legibility; reserved colour for Elyra/shards vs region
  palette; dash as primary defence; town/sanctuary as emotional reset.
- **Adapt:** Diablo darkness/light-radius for corrupted areas, sparingly —
  small screen + darkness = unreadable `[Proposal]`.
- **Reject:** click-to-move, loot-affix grind, roguelike run structure,
  Hades enemy density on touch without testing.

### Bastion (2011) / Transistor (2014): authored stage
Bastion's art direction explicitly fought the "distractingly angular"
iso-grid feeling with organic shapes `[Sourced]`; story delivered while
moving. Transistor tried other views, returned to iso; "we didn't want to
make Diablo" `[Sourced]`.
- **Adopt:** organic non-grid Briarford (curved streets, clustered
  buildings — the grid is the enemy); composed vista on entering
  plaza/shrine; story while moving, not only cutscenes.
- **Adapt:** world-assembling → shard world-repair as authored beats only
  `[Proposal]`.
- **Reject:** freeze-planning core loop; floating-void levels for a grounded
  connected town.

### CrossCode (3/4) → Alabaster Dawn: fluid combat + height
Combo depth, form/element switching mid-combo, enemies as mini-puzzles,
visible-but-unreachable chests, multi-height routes `[Sourced]`. Transfer
problem: their fluidity assumes free aim, precise height reading, many
simultaneous enemies. Locked iso + mobile makes height reading *harder* and
forces soft-aim + lower counts.
- **Adopt:** combo branching by hold/delay/timing on few touch inputs
  `[Proposal]`; mid-combo form switching (maps to shard forms); specific-form
  enemy puzzles; unreachable-until-route rewards.
- **Adapt:** ricochet aim → shard throw with soft lock + floor trajectory;
  auto-jump → auto-step/vault low ledges, no jump button `[Proposal]`.
- **Reject:** dungeon puzzle density in the Ch1 town; precision landing
  judgement in iso.

### Children of Morta (2019): home as heart
Family progression, no permadeath, home scenes between runs `[Sourced]`.
- **Adopt:** Briarford/sanctuary as a home that visibly changes after
  quests; progression shared across shard forms so switching never feels
  like starting over `[Proposal]`; corruption as domestic threat.
- **Reject:** procedural repetition, playable roster, grind pacing in Ch1.

### Tunic (2022) / Death's Door (2021): secrets & shortcuts
Occlusion secrets, interconnected shortcuts, melee-recharges-ranged,
compact structure `[Sourced]`.
- **Adopt:** shortcut loops (gate opened from far side, ladder from shrine
  hill); melee builds shard-throw resource (prevents kiting) `[Proposal]`;
  occlusion secrets for optional rewards only, never main path.
- **Adapt:** one Ch1 knowledge "aha" (a form reveals a crystal path that was
  always visible), not whole-game opacity `[Proposal]`.
- **Reject:** no-map purity for open-world mobile; punishment density.

### Hyper Light Drifter (2016): top-down contrast
Dash-chaining, sword recharges gun, region palettes, symbol-language secrets
`[Sourced]`.
- **Adopt:** dash as traversal + combat + expression; region palette
  identity; consistent secret glyph language (crystal glyph = secret near)
  `[Proposal]`.
- **Reject:** wordlessness (Eclipsia is dialogue story); few-hit death in
  Ch1; top-down flatness — iso must show faces/height HLD cannot.

### Baldur's Gate / Fallout / XCOM: world lessons, not combat
Party/RTwP, AP choice-RPG, grid/LoS/height tactics `[Sourced]`.
- **Adopt:** town as choice/dialogue space with visible consequences; height
  as sightline (archer on shrine steps sees over fence); cover breaking
  enemy line-of-sight; facing matters for tells.
- **Adapt:** slow-mo only on form-switch/ultimate `[Proposal]`; height bonus
  small and icon-shown, not hidden % `[Proposal]`.
- **Reject:** party control, AP/turn combat, grid movement, roof-peeling
  complexity, CRPG systems density on mobile.

**Best-fit lineage for Eclipsia:** Hades arena legibility + Bastion composed
organic stage + Death's Door shortcut/vertical town + Children of Morta
home-that-changes + CrossCode/Alabaster timing-combo and form-switching,
translated to soft-aim touch.

---

## 5. Camera contract — lock before asset production

`[Sourced]` Changing camera later can invalidate floor geometry, walls,
doors, roofs, shadows, and character proportions. Record the contract in the
area ticket; every asset obeys it. Implementation: `01` §2.

**Contract fields:** projection (ortho) · yaw 45° · pitch (−30° vs −35.264°,
§2 test) · ortho `size` in metres per zoom state · reference aspect ·
Elyra screen anchor · look-ahead/deadzone · occlusion policy · behaviour at
each aspect ratio · near/far.

### Framing is metres, not FOV
- `[Sourced]` Ortho has no FOV zoom; Godot zoom is Camera3D `size` (metres);
  moving the camera closer does not change framing. Specify **world metres
  visible**, never "FOV 45" or camera distance.
- `[derived]` With KEEP_HEIGHT, `size = S` = S metres vertical screen span;
  horizontal = S × aspect. Ground depth covered vertically ≈ S / sin(pitch)
  (2S at 30°, 1.73S at 35.264°) — tall objects eat part of that span.
- `[Proposal]` Frame by three simultaneous constraints, tested on a phone:
  1. **Character presence** — Elyra height as % of screen height (§10).
  2. **Reaction distance** — metres visible each direction, especially
     south/foreground (thumbs/HUD) and north (occlusion).
  3. **Encounter legibility** — largest normal AoE + escape margin fits
     without the rim leaving the screen.
- `[Sourced]` Fixed framing lets every system be crafted around exact
  parameters; Diablo IV's tighter zoom was criticised because awareness was
  designed around a narrow view. Hades keeps fixed pitch, no rotation/zoom
  state change; arenas fit the framing `[Sourced]`.

### Authored zoom states `[Proposal]`
Smoothly lerp `size`; never change pitch/yaw in normal play.
- Dialogue / sanctuary / town close: zoom in (faces, outfits, architecture).
- Exploration/combat: default.
- Boss / large AoE / fast travel: zoom out (telegraph + adds + escape).
- Interior: zoom in only if cutaway already solved occlusion (`43`).
- Vista arrival: brief zoom-out/offset, then return.
- Player pinch zoom: at most 2–3 clamped steps. Unbounded zoom = unfair
  scouting, aggro mismatch, unreadable enemies, pinch conflicts with
  twin-thumb combat. If it exists, design activation/readability for the
  widest setting; HUD never zooms with the world.

### Aspect ratios (landscape phones)
- `[Sourced]` Android spans 19.5:9 / 20:9 / 21:9, tablets 16:10 / 4:3;
  world renders edge-to-edge, UI inside notch/gesture safe areas.
  Godot KEEP_HEIGHT (Hor+) is usually best for landscape `[Sourced]`.
- `[Proposal]` KEEP_HEIGHT start: vertical framing + character size constant,
  wider phones see more east/west. **Balance for the narrowest supported
  ratio** (decide 16:9 floor and tablet support explicitly). Extra width is
  bonus scenery/awareness, never required to see a telegraph/door/add. Cap
  the advantage if wide screens break staging (slight `size` increase past
  an aspect threshold). Test matrix: 16:9, 19.5:9, 20:9, 21:9 (+4:3 if
  tablets claimed) — same encounter, check character %, metres N/S/E/W,
  telegraph fit, HUD occlusion.

### Follow, look-ahead, deadzone
- `[Sourced]` Deadzone prevents micro-jitter; look-ahead anticipates travel;
  smoothing avoids jerky follow; generic starts ≈0.3–0.6 m deadzone,
  0.3–0.8 m look-ahead ramped 0.2–0.4 s, velocity-driven — general values,
  not ARPG measurements.
- `[Proposal]` Small deadzone (small combat adjustments don't slide the
  world; define in screen terms, playtest north movement — its screen speed
  is half of east/west at 30°). Capped velocity look-ahead (buys reaction
  time, costs behind-view — cap hard in combat). Boss/aim bias toward
  Elyra–boss midpoint. Dash: no edge-reaching lag, no telegraph-jumping
  snap. Bounds clamp at area edges/interiors, eased. Shake screen-space,
  small, never during precise telegraph escape. Rig translates on the
  ground plane and changes `size` only — no pitch/yaw drift.

### Rotation: fixed wins
| | Fixed | 4-way 90° snap | Free orbit |
|---|---|---|---|
| Composition | Fully authored | Four authored views | No authored view |
| Art cost | Camera-facing façades only | All sides/roofs/interiors | Full 3D everything |
| Controls | No camera thumb | Gesture + reorientation | Competes with move/aim |
| Navigation | Stable north/memory | North rotates, easy to lose | Easiest inspect, easiest lost |
| Occlusion | Solved by level rules/fade | Reveals one side, hides another | Best inspection |
| Combat | Aim reference never changes | Lock or remap instantly | Moving aim reference |

`[Sourced]` Fixed orientation gives predictable composition; rotation adds
directional art + input/navigation/aim complexity and reveals one side
while hiding another. `[Proposal]` **Fixed yaw/pitch for gameplay.** Solve
occlusion with §7, not rotation. Any future inspection mode = 90° snap
outside combat, costed for all four façades before approval.

---

## 6. Movement, aim, and the depth ambiguity

### Screen-relative input, always
- `[derived]` With yaw 45°, world axes run diagonally on screen. Mapping
  joystick-up to world −Z makes Elyra run up-right. Players expect stick
  direction = screen direction.
- `[Proposal]` Rotate stick vector by camera yaw into the ground plane,
  flatten Y. Same transform for dash, knockback readability, aim. Never
  rotate input to world axes (Q*bert's 45°-rotated stick confused players
  and developers `[Sourced]`). Facing/animation must cover screen diagonals
  smoothly (8 directions minimum) or movement reads as sliding.

### Diagonal speed — two different problems
1. **Input magnitude** `[Sourced]`: unnormalised (1,1) input is √2 ≈ 41%
   faster. Clamp magnitude >1, preserve analogue <1.
2. **Projection anisotropy** `[derived]`: even with perfect world-speed
   normalisation, screen speed at pitch 30° is 1.00v screen-left/right,
   ≈0.79v world-axis diagonals, 0.50v screen-up/down (0.577v at 35.264°).
- `[Proposal]` Do **not** "fix" feel with faster northward world speed —
  AoE escape, dash distance, and pursuit become direction-dependent hidden
  unfairness. Mitigate with pitch choice, stride tuning, dust/shard trails,
  look-ahead. Dash travels equal **world** distance every direction; teach
  ground position, not screen pixels. Southbound enemy charges look faster
  than northbound — judge wind-ups in play, not by screen velocity.

### Aim on a plane, display in 3D
- `[derived]` Screen aim angle ≠ world angle; a cone pointing north looks
  shorter/narrower than the same cone east. Convert aim through the inverse
  camera-ground transform; never aim by raw screen vector in world XZ.
- `[Sourced]` Ground telegraphs drawn flat on the floor, rim at exactly the
  hit radius; a world circle becomes a wide flat ellipse — that ellipse is
  the true tested area. Never draw a screen circle and test a world circle.
- `[Sourced]` Iso aim breaks when projectile spawn height differs from the
  ground aim point; project aim onto a horizontal plane at feet/pelvis
  height. Soft-aim selects by world angle/distance/LoS/height-band with
  target stickiness hysteresis; show selection by ground ring / shard
  orientation, not a tiny head icon `[Proposal]`.
- Test soft-aim tolerance north vs east (visual cone differs), in doorways,
  alleys, terrace edges, behind faded occluders. Never let it prefer a
  behind-wall target while a nearer enemy attacks `[Proposal]`.

### "North, or up?" — the core ambiguity
- `[derived]` Raising an object by h moves it up-screen h·cos(pitch);
  moving it away on the ground by h·cot(pitch) gives the same displacement.
  At 30°, a shard 1 m up looks like a ground object 1.73 m farther north.
- Highest-risk reads: projectiles, flying shards, leaping enemies, falling
  debris, raised platforms, cliff-edge vs north-of-cliff characters.
- `[Sourced]` Blob shadows communicate height: shadow stays on the ground,
  body rises, shadow shrinks/fades with height; hitbox can stay at ground
  position while art floats.
- **Readability kit (non-negotiable) `[Proposal]`:**
  - Ground-contact shadow under every actor/projectile that can leave the
    ground, at true XZ; size/opacity encodes height.
  - Landing/target ring for leaps, meteors, shard strikes; vertical tether
    where shadow alone is insufficient.
  - Distinct value for walkable tops vs vertical faces vs non-walkable
    roofs; consistent light direction so faces are learnable.
  - Selection/interact ring at feet/ground, never body centre.
  - Minimise precision jumping/height gameplay in Ch1; never judge a
    landing from body position alone.

---

## 7. Level grammar for a locked iso camera

Detail: `06` town, `21` world, `43` interiors. Iso-specific rules here.

### Three simultaneous readings `[Proposal]`
Every area must pass **plan** (routes/loops/districts/pockets), **camera**
(visible/hidden/framed/ambiguous from locked angle), and **combat** (Elyra +
6 enemies + telegraphs + projectiles + escapes on one phone screen). A
layout elegant top-down fails if its important spaces sit in occlusion
shadow. Design from the gameplay camera, never only plan view.

### Occlusion math — the formula designers need
`[derived]` Hidden ground depth behind height h ≈ **h·cot(pitch)**:
1 m fence hides 1.73 m (30°) / 1.41 m (35.264°); 3 m wall hides 5.20 / 4.24 m;
6 m house hides 10.39 / 8.49 m — an entire street or fight.
- `[Proposal]` Greybox includes an **occlusion-shadow overlay**: project
  each tall mass away from camera by h·cot(pitch). If that zone holds a
  required path, interactable, spawn, telegraph, secret entrance, or NPC
  staging point, layout fails unless a proven fade/cutaway covers it.
- `[Proposal]` **Mass on the far side, play on the near side:** tall
  buildings/cliffs/trees on the far/north edge of streets/arenas; camera-near
  edge low (fences, hedges, low stalls, carts, ditches). Tall camera-side
  mass needs no-required-gameplay behind it, a wide bypass, fade, cutaway,
  or x-ray. Never place first-time enemy/quest NPC/door prompt/secret
  entrance in unmarked occlusion shadow.
- Solve occlusion in order `[Proposal]`: design it away → scoped cutaway
  (building/room/tree group) → stub front walls (footprint still reads) →
  x-ray safety net → camera change last. Prefer scoped region cutaway
  (Fallout/Zomboid-style `[Sourced]`) over global height cut (Ultima VII) so
  neighbouring roofs keep town silhouette/landmarks.
- `[Sourced]` Godot alpha-scissor is faster than blending with no sorting
  issues; alpha-hash dithers and can cast shadows. `[Proposal]` Dither/
  alpha-hash for roofs/canopies/large occluders; smooth alpha only for small
  VFX. Fade by group, hysteresis on thresholds (no doorway flicker), test
  shadow behaviour separately (checkerboard roof shadow kills ground
  readability). Enemies that can damage Elyra must show telegraph +
  silhouette even when occluded; never spawn active enemies in occlusion
  shadow without ingress cue. Established patterns: Diablo II transparent
  front walls, Fallout translucent "egg", Sims stub walls, x-ray silhouette
  `[Sourced]`.
- Trees: split trunk/canopy/shadow fade groups; camera-near trees smaller
  canopy / higher clearance / canopy fade; orchard rows make lanes and
  sightline gaps, not a green wall `[Proposal]`.

### Streets, loops, negative space `[Proposal]`
- Main street bends/offsets so each screen reveals one new node (plaza,
  shrine terrace, ford, workshop), not one repetitive corridor. Alleys
  shorter/narrower but Elyra+NPC clear. Every junction a different
  silhouette (well, banner, orchard gate, shrine steps, canopy, ford
  stones). Chamfer collision corners on routes — diagonal movement snags.
- **Loop with spurs, not a tree of branches:** gate → main street → plaza →
  shrine terrace, returning via orchard/workshop/ford lane. Supports NPC
  routines, return trips, chase/escape, reorientation. Spurs hold secrets/
  houses/gardens/staging. Combat pockets ≥2 exits unless deliberately
  locked. Shortcuts open from the far side onto a known landmark.
- Empty ground is a gameplay material (telegraph legibility, dash landing,
  separation, visual rest). The failure is *meaningless* empty space. Dead
  ends must pay rent (secret/lore/NPC/shortcut/resource/view) or be removed.
- Diagonal corridors: apparent width compresses, south walls occlude the
  floor strip, south-wall doorways are edge-on/hidden while north-wall ones
  are fully visible `[derived]`. Minimum clear width in Elyra-height units
  (§10); south interior walls stub/fade; doorways get threshold + light
  spill + prompt readable from the south approach; favour wide chambers
  joined by short diagonals over long diagonal tunnels. Test every doorway
  approached from the south.

### Height bands, stairs, bridges
- `[Proposal]` Ch1: **three playable height bands** per area (low ford/ditch,
  main street/plaza/arena, raised terrace/porch/bridge). Each extra band
  multiplies aim/telegraph/nav/camera/occlusion questions. Exactly-3-tier
  Briarford (street/terrace/shrine) with distinct ground + edge trim per
  tier, stairs visible from below; never require judging a half-tier.
- `[Sourced]` Elevation must live in world data (level/height/collision),
  with visible side faces/supports, consistent vertical lighting, distinct
  walkable surfaces and transitions. `[Proposal]` A height change reads
  only when ≥3 cues agree: riser, top edge/trim, transition, contact cue,
  supporting material change. Colour alone never proves height.
- **Combat height rule (decide before arenas) `[Proposal]`:** fight on one
  band at a time; raised edges = entry/escape/perch, not half-height
  fighting; telegraphs never silently jump bands (indicator on target band
  + visible arc/beam from source); soft-aim doesn't target other bands
  unless LoS/height explicitly allowed; dash doesn't cross height breaks
  unless taught. Avoids "hit by a circle drawn on the floor behind me?"
- Stairs: model visible steps, smooth invisible ramp collider (no capsule
  catching/camera bob/nav fragmentation) `[Proposal]`. Godot nav defaults
  (max climb 0.25, max slope 45° `[Sourced]`) are not design targets —
  starting test range town ramps 15–25°, short terrace ramps ≤~30° wide and
  framed `[Proposal]`. Stairs toward/away show treads but hide landing;
  across-screen show profile but entrance can read as wall base. Landing at
  top where NPC/combat/door happens; no telegraph fight half on stairs.
  Curbs flush, clearly stepped, or blocked — never an accidental lip.
- One-way drops read only if landing visible before committing, riser
  clearly unclimbable, reconnection known — else trap/bug feel. Bridges are
  high-risk (deck/supports/underpass/far bank overlap): under-route absent/
  blocked/intentional secret, both ends visible/signposted, no simultaneous
  deck+underneath combat, strong deck silhouette, blob shadows disambiguate.
  Briarford ford: stepping stones / low causeway usually beat a tall bridge
  in Ch1 `[Proposal]`.
- Elevation language, one everywhere `[Proposal]`: cliff face + edge
  highlight = cannot walk; ramp/stair texture + rails = can walk; bridge
  deck + underside shadow = over/under. Stacked walkable levels in Ch1
  combat spaces: avoid unless explicitly tested.

### Depth layers and feet-truth `[Proposal]`
Compose each screen in three layers: **background/far** (cliffs, roofs,
shrine, treeline — silhouette/landmark, little interaction), **play**
(Elyra/enemies/NPCs/doors/telegraphs — highest clarity), **foreground/near**
(low fences, tufts, stones, canopy corners — frame the shot, never hide
feet/telegraphs/prompts). Foreground decoration stops the diorama feeling
flat; it harms when it covers the ground-contact point.
**Feet are the truth:** position is judged from feet/blob shadow/ground
ring, not head/weapon. Never hide Elyra's feet in combat; enemy feet +
rings visible while telegraphing; grass/banners/particles/props never cover
contact points; knockback/dash/landing resolve around feet; occluded body
still shows silhouette + feet marker. Logical position = feet/shadow centre
for every actor/prop/telegraph; QC overlay vs rendered feet in every
animation/direction.

### Landmarks and wayfinding
- `[Sourced]` Lynch paths/edges/districts/nodes/landmarks transfer to game
  wayfinding. Briarford: paths (main street, ford/orchard lanes — distinct
  ground, visible continuation at bends), edges (ford, fence, terrace wall,
  palisade — crisp, no invisible wall in open-looking space), districts
  (plaza/market, shrine terrace, orchard, workshop/ford, housing — ground/
  prop/roof/NPC differences), nodes (well, gate, shrine steps, ford — room
  to stop/orient/talk/fight), landmarks (shrine/banner tower, orchard tree,
  ford posts — unique silhouette over roofs).
- `[Sourced]` Every large space needs a landmark visible from most of it,
  mutually distinguishable. `[Proposal]` Rank primary (shrine — visible
  from gate/plaza/ford), secondary (well/banner, ford marker, chimney),
  tertiary (stall, arch, old tree, coloured door). Must work on the return
  trip. Ordinary buildings stay a lower quieter field or height stops
  meaning anything.
- `[Proposal]` Layer ≥3 guidance cues at important turns: light, motion
  (banner/water/NPC/leaves), leading lines, framing arch, ground wear,
  sound (ford water, market, shrine bell). One cue is missable on a phone;
  three agreeing rarely are. Briarford-scale spaces navigable without a
  minimap (`46` for map UX); map north = stated world direction, markers to
  nodes/doors not through roofs, secrets vague/player-placed if marked.

### Secrets `[Proposal]`
Hide the reward, hint the route. `[Sourced]` Secrets work as clue →
curiosity → investigation → payoff; no clue = arbitrary, no payoff =
players ignore anomalies. Good tells: fence gap + worn path, roofline
implying rear yard, reward edge over low wall with entrance around the side,
steps vanishing behind a building with light/sound beyond, broken railing +
landing below, missing orchard tree + fruit trail, passage mouth in base
shadow. Bad: walking into every façade, fully hidden path with no tell,
dashing through apparent solid, unreachable reward from untaught height
rules. Behind-building secrets only with visible entrance tell; once inside,
fade occluder/x-ray — never blind navigation. Loop back / drop to known
node / open shortcut; no long blind backtrack; no required story items in
optional secrets. Ability-gated secrets shown early (cracked crystal seal,
high ledge + reward, too-wide gap, consistent corruption barrier) so the
player remembers "return here", not "decoration". One cue family: small
navy/gold glyph = secret/route near (white crystal stays Elyra/sanctuary only, canon); corrupted
glyph = danger; teach once in Ch1, reuse forever.

---

## 8. Arenas and encounter space

Size arenas from verbs, not realism `[Proposal]`. Lock first: run speed,
dash distance/duration/cooldown, capsule radius, melee reach per form,
skill radii/cones, enemy radius/separation, largest telegraph, projectile
speed, camera visible ground footprint on narrowest aspect. Express arena
size in **dash lengths and telegraph diameters**:
```text
minimum clear width  ≥ largest telegraph diameter + 2 dash lengths
minimum clear depth  ≥ largest telegraph diameter + 1.5 dash lengths
safe pocket          ≥ 1 dash length from telegraph edge to wall/edge
cover spacing        ≈ 1 dash length for mobile fights
```
`[Sourced]` Engagement distance, cover density/type/spacing are encounter
geometry variables; cover ~one dash apart supports movement over static play.

| Shape | Best use | Iso risk → fix |
|---|---|---|
| Circle/oval plaza | Boss, duel, shrine defence | Predictable circling; edge telegraphs camera-clipped → central focal obstacle, broken edge, radial landmarks |
| Rectangle street | Ambush, escort, market fight | Enemies line up; near stalls hide feet → offset stalls, side pockets, low near edge |
| L-shape | Reveal + flank, cover teaching | Hidden leg = blind spawns → show second leg early, ingress cues |
| Ring around obstacle | Well/shrine/tree/cart | Centrepiece occlusion → low centrepiece or fade, wide ring |
| Figure-eight | Two linked pockets, wave movement | Junction camping → alternate spawn sides, junction hazard |
| Terrace + lower yard | Ranged perch, defence, drop shortcut | Height/aim/telegraph ambiguity → phase by band, clear stairs |
| Ford/causeway | Chokepoint, crossing defence | Narrow + projectiles = unavoidable hits → widen middle, escape banks |
| Orchard lanes | Flankers, reveal, secrets | Tree occlusion, repeated rows → lane landmarks, canopy fade, row breaks |
| Courtyard | Town fight, doors/NPCs | Façade doors imply fake exits → honest doors, visible gates, NPC clear-out |

Encounter rules (≤6 enemies canon) `[Proposal]`:
- Active **telegraph** count matters more than roster: start ≤3 simultaneous
  major telegraphs in normal encounters (canon cap); boss/add exceptions
  explicitly tested. Ch1 start 3–5 simultaneous active attackers on mobile;
  more only if ranged/passive. Compare Hades density only after touch test.
- Visible ingress or spawn telegraphs; never materialise behind roof/tree in
  striking range; staging buffer on entry to read shape/types/exits.
- ≥1 safe pocket that isn't spawn/door-trigger/NPC spot. No far-ranged +
  near-melee sandwich hiding telegraphs; stagger depth bands so silhouettes
  don't merge. `[Sourced]` Enemies visible from entrance, deliberate clump
  vs spacing, placement related to gaps/ledges/cover.
- Spawn points are design objects (facing, height band, ingress path,
  first-attack delay). Waves rotate ingress with cues (gate, rift, sound,
  silhouette); never spawn on the likely dash-landing spot. Arena locks are
  visible (gate/barrier/corruption wall) — invisible walls in an open town
  break trust.
- Every fight space is a readable floor "stage" (plaza, bridge, shrine
  steps, orchard clearing) with 2+ dash exits, no tall occluder inside,
  occluders at edges. Test: name every enemy position from a screenshot in
  2 seconds.

### Cover is not shooter cover `[Proposal]`
Cover breaks projectile lines, interrupts charges, creates dash-around
decisions, separates groups, protects NPC/objective, buys a heal/skill
moment. It must not become crate-hiding. Classify every arena prop and make
the visual match the class:

| Class | Blocks movement | Blocks projectiles | Blocks view | Example |
|---|---:|---:|---:|---|
| Low solid | Yes | By height rule | No | Well rim, cart, stone block |
| Tall solid | Yes | Yes | Yes | House corner, shrine pillar |
| Soft visual | No | No | Slight | Grass, banner, market cloth |
| Hazard | Maybe | Maybe | No | Corruption pool, fire, ford current |
| Destructible | Until broken | Until broken | Low only | Barrels, fence section |

Waist-high crate silently blocking a high shard, or a banner blocking
movement, both feel broken. Decide which prop heights block shards before
building arenas (open decision §12).

### Enemy placement by screen depth `[Proposal]`
Far-side enemies read easily but projectiles travel toward camera and appear
to accelerate; near-side enemies hide Elyra/telegraphs and are hardest to
judge; side enemies make readable crossing lines. Prefer initial far/side
placement, movement brings them near visibly. Ranged need firing lane + LoS
break; chargers need straight uncluttered lane matching their telegraph
(prop in lane only if collision taught); large enemies need bigger ground
rings, never doorways/narrow alleys unless the street is their arena.

---

## 9. Telegraphs, AoE, projectiles, feedback

### Ground-truth shapes `[Proposal]`
Every damaging area has a world-space ground shape: circle/ring (radius),
cone (angle+length from enemy feet), line/charge (rectangle matching hit
test), donut (both radii drawn; safe centre visibly safe, not less-red),
delayed blast (fixed marker + timing ring), moving hazard (footprint +
direction trail). Enemy animation sells the attack; ground shape states the
rule; neither alone suffices on mobile. `[Sourced]` Diablo IV animated
target areas/payloads so damage areas line up with VFX, including expanding
AoEs and melee swings matching weapon motion.
Visual stack: **edge** (strongest contrast, exact boundary) → **fill**
(translucent/dithered, feet visible) → **timing** (grow/contract/segment/
pulse) → **source link** (windup pose, glow, beam, shadow, arc) →
**activation flash** (brief, bounded, doesn't cover next telegraph) →
**lingering hazard** (different pattern from pre-hit). `[Sourced]` Separate
threat/impact/status/ambient into lanes that don't compete for one contrast
peak; threat telegraphs get strongest edge + clean shape language.
Overlap: separable by edge/pattern/timing; exact overlap = union is danger;
player vs enemy AoE differ by hue + edge style + motion, not hue alone;
healing/sanctuary never resembles delayed-blast; telegraphs render above
ground clutter, below feet markers, never hidden by grass/rugs/cloth/props.
`[Sourced]` A Hades readability study proposes ≥500 ms telegraph windows,
≥3:1 bullet/background contrast, limited HUD/VFX occlusion, and flags
overlapping telegraphs + celebratory VFX masking hazards — useful audit
start, not proof for Eclipsia dash/input latency (canon floor 0.45 s, `07`).

### AoE vocabulary — small and consistent `[Proposal]`
Circle (dash out/in), ring/donut (positioning), cone (circle behind), line
(divides arena), cross/X (diagonal safe lanes, boss), expanding wave
(timing/dash-through), persistent pool (area denial), targeted marker
(anti-camp). Introduce safely, then combine; shape novelty is a difficulty
lever separate from damage. Melee arcs match actual ground hit sector —
especially Scythe's wide sweep. Shard assembly shows a readable pose before
the strike; returning shards trail/ring so return-damage rule is legible;
enemy projectiles differ from shards by shape/motion/sound/shadow, not
colour alone. Form-switch = distinct silhouette + sound + floor-ring shape
per form, not colour alone.
- `[Sourced]` Flat AoE projectors clip on ramps/stairs/uneven terrain; Godot
  Decal projects in an AABB (Mobile/Forward+, not Compatibility) and suits
  blob shadows. `[Proposal]` World-space decal/mesh conforming to target
  floor, cull layers so telegraphs don't paint characters/roofs/props. AoE
  crossing a height edge: clip visibly at edge + damage that band only, or
  project both bands with connecting edge. Never draw one band, damage
  another.
- **Hitbox honesty `[Proposal]`:** telegraph edge = damage edge within a
  small player-favouring margin. `[Sourced]` Deliberate indicator skew for
  rewarding near-misses is a fairness choice, not a mismatch excuse. Test
  capsule centre, feet point, dash i-frames, height edge, cover edge.

### Projectiles and shards `[Proposal]`
Consistent height per enemy type; blob shadow directly below; ground target
marker for lobbed/delayed; trail connecting source → projectile → predicted
impact where needed; clear rule for low cover / tall cover / stairs /
height-edge collision. Shard orbit formation silhouette readable; individual
shards never resemble enemy projectiles; orbit height consistent with floor
shadow dots showing true position.

### Hit feedback and depth cues `[Proposal]`
Stack short cues: flash/material pulse, impact spark at contact, world-
direction knockback/stagger, heavy-hit hitstop, distinct sound, ground
scuff/dust at feet; damage numbers only if they don't cover telegraphs.
`[Sourced]` Feedback stacks (sound/particles/shake/hitstop/flash/knockback)
must not change outcomes or destroy readability. Mobile/iso cautions: shake
small/fast-decay (it moves ground truth), hitstop freezes simulation
consistently or not at all, flash colour ≠ telegraph colour, knockback never
slides through props/height edges without a rule, numbers fade before
covering the next marker.
**Shadows are gameplay UI:** contact/blob shadow + ground ring for Elyra/
targeted enemy, projectile shadow, landing marker for leaps/lobbed/falling.
Real directional shadows sell the town; blob shadows state position — use
both, tuned so they don't create two competing "feet". In combat, blob/ring
wins. Other depth cues: play-layer value/saturation above background, rim/
outline only where needed, far background desaturated / foreground cooler
(art choice in ortho, not physics). No fake layer-sliding parallax — it
breaks ground truth. Dust/leaves/banners show wind, never imitate projectiles.

### Sorting (true 3D) `[Proposal]`
Opaque sorting is depth-buffer first, not 2D y-sort. Problems come from
transparency: telegraph fills, fades, particles, water/glass, trails,
numbers, x-ray, decals. `[Sourced]` Alpha blending sorts poorly and costs;
alpha-scissor avoids sorting; alpha-hash dithers. Document a render order
(opaque world → ground decals/contact shadows → telegraph fills → edges →
characters → projectile shadows → projectiles/shards → impact VFX → x-ray →
numbers/prompts → UI) via materials/render priority/depth settings/decal
cull masks. Requirements: telegraph edge over clutter, feet/shadow over
fill, body not hidden by transparent banner/particle, x-ray through
occluder not UI, faded roof sorts vs trees/banners/VFX. Permanent sorting
test scene (§11), captured real-renderer at phone aspect.

### Props and clutter `[Proposal]`
Budgets by zone: arena centre near-zero tall clutter (classified cover/
hazards only); arena edge functional, low near / taller far; street props
against façades, clear lane; plaza clustered at stalls/edges, open centre;
alley sparse tells; interior furniture to walls, clear door/NPC paths;
background dense silhouette if it borrows no gameplay colours. Cluster by
function (barrels/workshop, crates/market, baskets/orchard); no random
single props across walkable ground; every prop has collision class +
footprint-honest collision (forgiving round, no invisible square corners);
props never hide telegraph edges; repeated props vary rotation/grouping/
colour/damage/context (identical grid props read as placeholders); ground
contact via shadow/dirt ring/worn patch/grass exclusion/base trim. A cluster
answers one question (who works here / what happened / where people gather /
what's dangerous / what changed) or it's noise. Story state changes layout
and routes (shutters, torn banners, barricade, offerings), not only dialogue.
Reserved language: danger colour = telegraph/damage only; crystal/white glow
= Elyra/sanctuary only per canon (major interactables use gold/navy, not white); navy/red = Briarford civic
identity; background never borrows enemy/telegraph saturation+value.
`[Sourced]` Diablo IV VFX philosophy weighs player skills, telegraphs,
traps, damage areas, character states together across areas/lighting.

### Navigation and staging `[Proposal]`
Navmesh is a design artifact baked from the same collision truth Elyra uses
(`[Sourced]` Godot agent radius/height/climb/slope define walkability).
Inspect visually after every layout change: disconnected plaza/terrace/ford,
doorway nav bridges, leaks behind façades, arena pockets enemies can't
enter/leave, secret lanes becoming enemy shortcuts. Open-arena enemies:
steering + separation; town/chase: navmesh + door/alley rules; separation
never pushes enemies into telegraphs/hazards/occlusion stupidly; ranged get
range bands + reposition points; chargers lane-check before committing;
large enemies wider turning/separation, no narrow streets unless designed.
NPC routines use the player loop/node structure; plaza NPCs at edges/stalls;
combat start → flee/shelter points crossing no telegraphs/dash lanes; quest
NPCs staged where silhouette separates (doorway light, plaza edge, shrine
steps, banner backdrop); no key dialogue where roof/tree fade toggles.

### Interiors (summary; `43` governs) `[Proposal]`
Facade (most houses, honest no-entry) / in-place cutaway (hero shop/healer/
workshop) / separate scene (hall/dungeon/indoor arena). Ch1: one storey
enterable, roof + camera-side walls cut/fade, front wall stub, interior
floor value distinct from street, flush/clear threshold, furniture to far/
side walls, windows promise no fake exit, exit spawn never retriggers door
or lands in faded wall. Default Ch1 interiors safe/social; indoor combat =
arena-first room or separate scene, no tall centre furniture, no spawns
behind cutaway walls. Door honesty: enterable (handle/light/prompt/porch/
worn threshold, consistent), façade (shut, no prompt/glow/marker), locked
(visibly locked + reason/state change), open structure (obviously
walk-through, collision-free where it looks open).

---

## 10. Mobile iso: scale, thumbs, value, texels

### Character size is the master scale decision
- `[Sourced]` Character-to-camera fraction is gameplay: large fraction =
  small visible world, less warning, slower/more-telegraphed combat; small
  fraction = more warning, detail stops reading. Rough bands 8–15% screen
  height top-down action, 4–8% tactics tokens. Specify smallest on-screen
  size first; silhouette + dominant value + signature accent must survive.
- `[Proposal]` **Elyra 10–14% of landscape screen height** (feet-to-head,
  excluding shards/FX) as starting band; normal enemies 8–13%, elites
  14–20%, bosses larger with feet/shadow always on screen during attacks.
  (Track B suggested testing 12–18%; reconcile in the pitch/framing test —
  the band is a hypothesis, reaction distance arbitrates.) Express
  everything as ratios to Elyra height H (door ≈1.3H, normal enemy
  0.9–1.1H, corridor clear ≥2.2H) and never re-derive scale per asset
  `[Sourced principle]`.
- `[Proposal]` Reaction-distance check: enemy entering at screen edge
  (especially bottom, under thumbs) gives ≥~1.0–1.5 s before contact, or
  spawns/telegraphs off-screen with edge indicator. If framing fails, slow
  approach / add telegraphs / zoom out — never shrink Elyra below
  readability to fix pacing.

### Thumbs are a second occlusion system
- `[Sourced]` Touch aiming blocks the thing pressed; no hover preview.
  Android 48dp minimum target is a floor, not a goal; primary actions
  deserve visibly more; hit area larger than icon; keep information out
  from under thumbs; floating joystick + recentering + dead zone beats
  fixed (thumbs drift). Detail in `29`.
- `[Proposal]` **Bottom corners are blind zones.** No spawn, telegraph
  origin, interactable, loot, or doorway decision readable *only* there.
  Elyra anchored slightly above vertical centre (feet ≈42–46% screen height)
  + movement look-ahead, so dangerous foreground shows above thumbs.
  Telegraphs extending under buttons readable by visible portion + edge
  glow; never require reading the exact boundary under a thumb. Mirror
  critical state (ultimate ready) off-button (edge flash / ring on Elyra).
  No critical telegraph/spawn exclusively in bottom corners; spawns cued by
  sound + edge indicator before entering.
- `[Sourced]` Android edge-to-edge draws under bars/cutouts; use live window
  insets. `[Proposal]` Three nested frames: **render** (full display),
  **safe UI** (insets/cutout/gestures/corners; landscape punch-hole sits on a
  short edge where thumbs want to be), **safe gameplay** (minus thumbs/HUD —
  threats/telegraphs/prompts/player readable here). Validate design against
  the gameplay frame, not the render frame. Top = read-only info, bottom
  corners = inputs, top-centre nothing interactive `[Sourced pattern]`.
- Interaction is joystick-first `[Proposal]`: proximity + context button
  (`42`), target highlighted by ground ring + outline. No required tapping
  of world objects for core actions. Optional tap: pick volume > visual,
  priority to nearest valid interactable to Elyra among overlaps, ground
  marker before committing. `[Sourced]` Picking hard cases: behind tree,
  beside wall, tall-prop top edge, higher level, empty cell before occupied.

### Value budget — highest-leverage art rule
- `[Sourced]` Shared brightness/outlines across grass/cobble/walls/characters
  = visual static; walkable tiles, hazards, hitboxes lost in motion. Strict
  bands: **walkable ground 35–60% value, low–moderate saturation, no dark
  internal outlines; elevation/walls 20–70% with consistent darker shadow
  face; interactive props 20–85%, medium–high saturation, selective outline;
  characters/projectiles 10–95% full range, high accent, clean dark outline
  + contact shadow.** Flatten ground to 3–4 close values (calm surface, not
  checkerboard). Grayscale test: if ground/walls/characters don't separate
  in grayscale, colour won't save it.
- `[Sourced]` One light, whole scene, three values (upper-left; top lightest,
  one face middle, other darkest; never flip per object; warm top, cool dark
  face). Stable directional key; too much ambient fill kills form; group
  masses dark/middle/light before detail.
- `[Proposal]` Eclipsia contract: ground quietest layer in every biome
  (cap pale ground value, separate by saturation/temperature instead);
  darkest darks + brightest brights reserved for actors/telegraphs/
  interactables; corruption/enemy reserved hue+value never in Briarford
  ground/props; day/night/weather preserve band *ordering*, re-run grayscale
  per lighting state; ground detail frequency clearly larger or smaller than
  character features, never same frequency (noise swallows feet/shadows).
- Colour separation `[Proposal]`: per-biome palette audit — ground hues
  listed, actor/telegraph hues outside that set or clearly more saturated.
  Elyra (white/black/purple/red) separates standing still on every Ch1
  ground (field, dirt, plaza stone, wood interior, dark battlefield) at
  phone size; motion hides failures that dialogue/exploration exposes.
  Hierarchy from brightness + saturation + outline + contrast + scale +
  motion together, never hue alone `[Sourced]`.

### Silhouette and outline
- `[Sourced]` Size for smallest feature that must read; clear silhouette,
  one main + one contrasting sub-colour, no tangents; test 1×, blurred, on
  real background, uninformed viewer; iso unit silhouette alone identifies
  class/role.
- `[Proposal]` Enemy roles get distinct phone-size outlines (low/wide
  rusher, tall/thin caster, bulky brute, winged flyer). Black-fill sort test:
  Elyra + all Ch1 enemies at final size, fresh tester sorts by threat; shared
  silhouette → change proportions/props, not just colour. Elyra read = white
  hair mass + dark cloak triangle + purple accent + bright shard halo,
  protected every direction/animation; shards never merge with hair into a
  white blob on pale ground.
- `[Sourced]` Outline last and selective (convex outer edges lighter inside
  line, concave darker; units black/shaded contour, no black internal lines
  on small units). `[Proposal]` 3D outline is a shader cost (inverted hull =
  extra draw/overdraw; post edge-detect = fullscreen pass): full outline
  Elyra + enemies + interactables, none on ground/large architecture;
  thickness in screen pixels at reference resolution, constant across
  aspects; dark tinted local colour, not pure black everywhere.

### Pixel textures and texel density
- `[Sourced]` Ortho keeps texel density constant; perspective texels change
  size and shimmer ("pixel crawl"). One iso-pixel reference ≈32 px/m
  (16–64 range), nearest filtering; general non-pixel mobile guidance
  256–512 px/m with consistency at same camera distance. These describe
  different looks — reconcile via `04`.
- `[Proposal]` Governing metric: **screen pixels per texel at reference
  framing** (≈2–3 screen px per texel at 1080p-class landscape), identical
  on ground/walls/props/characters — no "mixels". Derive px/m from Elyra
  height. Character texture at 4× ground density looks pasted; ground at
  character density becomes noise.
- `[Sourced]` Sub-pixel positions shimmer even with nearest filtering;
  integer snapping fixes most wobble; non-integer scaling = uneven pixels;
  pad atlases ~2px extrusion against neighbour bleed in camera movement.
- `[Proposal]` 3D nuance: grazing-angle surfaces minify, so 2D "no mipmaps"
  advice doesn't transfer — no mipmaps = shimmer/alias in motion, mipmaps +
  linear = blur. Test on device: nearest magnification + mipmapped
  minification, anisotropic ground filtering, camera snapping to texel
  increments. Judge in diagonal pan at combat speed, not stills.

### Ortho performance costs `[Proposal]`
Ortho isn't cheaper per-pixel than perspective. Iso's real mobile costs: no
distance shrinkage = no free LOD/fill saving (everything in the box full
size; culling/streaming radius tuned to ortho frustum + tall-object
overhang); shadow-map dilution over the whole visible slab + long shadows
confusing tile boundaries (`[Sourced]` test direction/length/opacity/contact
darkness) — prefer baked static + blob/contact shadows, tight shadow camera,
capped casters if dynamic; transparency overdraw is the main fill risk
(`[Sourced]` no early depth rejection, back-to-front blending, cost scales
with screen area; keep average overdraw ~<2–3, hot spots <8; alpha-test/
cutout over blending where acceptable; tile-based GPUs are fill-limited).
Occlusion fades: alpha-scissor/dither or cut-to-stub over true blending for
large walls/roofs. Profile worst cases (dense town + combat + rain/fog) on
hardware, never an empty level. Budgets: `08`/`29`.

---

## 11. Pitfalls catalogue

| Pitfall | Mechanism | Mitigation |
|---|---|---|
| North-or-up depth misjudgement | `[Sourced]` Iso depth up-screen looks like altitude; classic platforming/height confusion, items hidden behind trees/walls (Landstalker) | §6 kit: contact shadows, landing rings, side faces, sparing height gameplay |
| Hidden enemies/player | `[Sourced]` Tall objects/roofs hide units; visual order ≠ interpreted order | §7 fade/stub/x-ray; no occluded attacks without telegraph/indicator; invisible damage is a bug, ambush is a choice |
| Confusing elevation | `[Sourced]` Height added vertically, no horizon; bridges/stairs/multi-level ambiguous without rules | §7 bands, riser+edge+transition cues, one elevation language |
| Diagonal corridors/doorways | `[derived]` Axis corridors run diagonal, width compresses, south doorways edge-on | §7 width in H, stub south walls, threshold/light/prompt, south-approach test |
| Diagonal movement mapping | `[Sourced]` Rotated input confused Q*bert players | Screen-relative stick always (§6) |
| North movement feels slow | `[derived]` 0.50v screen speed at 30° | Pitch test, stride/trails/look-ahead; never world-speed cheat (§6) |
| Tap precision | `[Sourced]` Decorative geometry vs gameplay boundaries; overlapping picks | Joystick-first + context button; enlarged pick + ground marker if tap exists (§10) |
| Foot/pivot drift, floating | `[Sourced]` Tall art extends behind logical cell; feet/tile mismatch floats/slides | Feet = logical position; QC overlay all directions (§7) |
| Shadow/telegraph confusion | `[Sourced]` Decorative shadows resembling gameplay, low-contrast selection on busy floors, fades revealing behind closed walls | Reserved languages: soft ellipse shadow / saturated hard-edge telegraph / ring selection; nothing decorative borrows them |
| Static mockup trap | `[Sourced]` Pretty still, broken collisions/hidden characters/unreadable elevation in play | No area/asset final from a still; in-motion in-combat on-device proof (§12) |
| Grid town | Iso diamond invites repetitive grid layout; Neonyne already rejected flat/grid/random | Organic streets, clustered varied buildings, Bastion lesson (§4, `06`) |
| Facade backs / stage flats | Locked camera privileges two façades | North-side hero architecture, honest facades, interiors policy (`43`) |
| Invisible-wall frustration | Player sees over walls Elyra can't climb; open-looking space blocked | Crisp explainable edges; geometry promises match traversal (§7) |
| VFX masking hazards | `[Sourced]` Overlapping telegraphs + celebratory VFX hide danger | Contrast lanes, bounded activation flash, telegraph caps (§9) |
| Zoom scouting / cramped camera | `[Sourced]` Diablo IV narrow-view criticism; unbounded zoom breaks staging | Authored zoom states, narrow player range, balance narrowest aspect (§5) |
| Pitch-word corruption | 26.57° screen slope copied as camera pitch | §2 vocabulary lock; ban "−26.57° camera" |

---

## 12. Briarford reference application `[Proposal]`

```text
                         [Shrine terrace — raised]
                                  |
                           wide stairs
                                  |
[Orchard lanes] — [Plaza / well / banners] — [Workshop]
        |                    |                     |
   secret rear lane     main street           ford lane
        |                    |                     |
[Housing spurs] ——— [Gate / entry node] ——— [Ford / causeway]
```
- Shrine terrace = primary landmark + raised band, ceremonial wide stairs.
  Plaza = main node + potential town arena; well low centrepiece, stalls
  far/side edges, near edge low. Main street bends: gate → plaza → shrine
  reveals in stages; first entry frames plaza + shrine + gate + orchard in
  one composed vista so layout is learned from a single shot, landmarks
  repeat at street level.
- Orchard = lanes/flankers/secrets, canopy fade, row breaks. Ford = low
  band/chokepoint, widened middle. Workshop/healer hero interiors, most
  houses honest facades. Secret rear lane: fence-gap/path tell, loops to
  orchard/plaza. Corruption pressure at one edge first, reserved danger
  colour + visible boundary, never scattered through plaza (canon).
- Height: street/terrace/shrine tiers only, distinct ground + trim, stairs
  visible from below. Combat stages: plaza, shrine steps (ingress, flat
  arena), orchard clearing, ford widening — 2+ dash exits, occluders at
  edges, ≤3 major telegraphs, spawns cued, no bottom-corner-only threats.

**Validation questions for Ch1:** (a) readable shard combat on a phone?
(b) town reads as diorama *and* navigates without grid/minimap? (c) height/
secrets feel discovered, not unfairly hidden? Any failure → fix pitch/
occlusion/enemy density before adding content.

---

## 13. QC gates and playtest metrics

Method `[Sourced]`: staged density prototype (flat grid + character → walls/
corners/stairs/passages → overlapping silhouettes/heights → lighting/
particles/UI/animation → max entities), fresh testers doing specific tasks
without design explanations (find Elyra, select object, locate exit,
distinguish interactables, explain reachable surfaces); observed behaviour
beats "looks good"; success criteria declared before watching; ~5
participants expose repeated confusion early; metrics say where, observation
says why. Automated tests validate projection/snapping/bounds, never
readability — pair with captures + tasks.

### Metric table `[Proposal]` thresholds, revise after first round
| Metric | Measure | Proposed pass |
|---|---|---|
| Find Elyra after chaos | Freeze/look-away → point; after dash/ult VFX | `[Sourced]` find character within 2 s benchmark; median ≤0.5 s, p90 ≤2 s |
| Enemy identification | Each role among props/grounds, phone size in motion | ≥90% correct ≤1 s |
| Telegraph read | "Where is safe?" incl. partly under thumb/buttons | ≥90% reach genuinely safe ground; zero unreadable-boundary deaths |
| Elevation reading | "Can you walk there? How up?" cliffs/ramps/bridges/doors | ≥90% correct first attempt; no wall-humping >3 s |
| Path/exit legibility | Enter area, reach exit/NPC unprompted | ≥4/5 no hint; none stuck >30 s |
| Occlusion fairness | Scripted fights behind trees/south walls/roofs; log occluded damage | Zero unavoidable occluded hits; Elyra never fully invisible >0.5 s |
| Interaction accuracy | Talk/open/loot in cluttered market | ≥95% intended target; wrong-skill <2% presses |
| Touch occlusion cost | Errors/deaths bottom blind zones vs centre | No significant excess; excess = layout/camera fix |
| Diagonal movement | Slalom diagonal corridor/doorways; collisions/reversals | No systematic confusion after 60 s |
| Grayscale/value | Each biome/lighting state → grayscale, blur, phone size | Ground/walls/actors/telegraphs separable without colour |
| Performance | Worst-case scene, target Android: frame time, overdraw, draw calls, texture memory | `[Sourced]` avg overdraw ~<2–3, hot spots <8; stable target FPS dense combat, no thermal cliff 15 min (`08`/`29`) |

### Gates — record PASS / FAIL / NOT RUN / BLOCKED honestly
- **ISO-1 Camera contract:** pitch A/B (−30° vs −35.264°) same scene/size/
  encounter on phone, verdict recorded; contract fields (§5) written in
  ticket; reference captures at 16:9 / 19.5:9 / 20:9 / 21:9, cutout both
  sides, HUD in live insets. NOT RUN until device test exists.
- **ISO-2 Scale/framing:** Elyra % screen height in agreed band; reaction
  distance ≥ proposal or spawn cueing proven; threats readable in safe
  gameplay frame.
- **ISO-3 Occlusion:** walk behind every tree/wall/roof/stall type — fade/
  dither/stub/x-ray triggers + restores, reveals nothing meant hidden;
  occlusion-shadow overlay clean; every doorway from south; no occluded
  attacks without telegraph/indicator; projectile ground shadows present.
- **ISO-4 Height:** every change riser+edge+transition+contact; stairs/ramps
  by Elyra/NPC/small+large enemy/dash; no telegraph crosses bands silently;
  bridge/terrace/underpass unambiguous to fresh tester.
- **ISO-5 Combat space:** 6-enemy worst case + telegraphs + projectiles +
  safe pocket visible; telegraph cap honoured; ingress cued; cover classes
  match visuals/projectile rules; aim tested doorway/alley/plaza/terrace/
  faded occluder; AoE boundary at capsule/stairs/ramp/cover/height edge.
- **ISO-6 Wayfinding/secrets:** districts named, shrine/plaza/ford/gate
  pointed to without minimap, return trip tested; every secret has visible
  tell; dead ends pay rent; door language consistent.
- **ISO-7 Value/silhouette/texel:** grayscale+blur+phone-size per biome and
  lighting state; ground in band, no dark internal ground outlines; one
  light direction; contact shadows everywhere; silhouette sort test;
  outline actors-only constant screen thickness; texel density consistent,
  diagonal pan no shimmer/crawl/seams, atlas padding verified.
- **ISO-8 Sorting/feedback:** permanent sorting scene (behind tree/stall/
  house/banner/fence; low-wall enemy telegraphing; overlapping telegraphs +
  healing; projectile over stairs; faded roof + particles + numbers;
  interior cutaway + NPC + prompt + shard VFX) captured real renderer phone
  aspect; flash/hitstop/shake/knockback don't mask next telegraph.
- **ISO-9 Touch:** floating joystick spawn/recentre/dead zone; primary
  buttons sized per `29` with enlarged hit areas; no critical info under
  thumbs; context interaction picks intended target in clutter; wrong-button
  + blind-zone rates logged.
- **ISO-10 Performance:** worst-case representative scene on real Android
  (frame time, overdraw, transparent layers, shadow casters, dynamic
  lights, texture memory) — editor/empty-room numbers are NOT RUN.

Makers never self-QC substantial work; visual proof is real Blazium renderer
captures (sent to Neonyne only when asked), device proof is a phone, and a
still image never proves readability.

---

## 14. Open decisions (record, don't bury in prose)

1. Pitch −30° (2:1) vs −35.264° (true iso) — §2 A/B verdict. *(Supersedes
   the old "−30° vs −26.57°" wording, which was geometrically wrong.)*
2. Default ortho `size` (metres) + zoom-state sizes; Elyra % band final
   (10–14% vs 12–18% test range).
3. Narrowest supported aspect; tablet support yes/no; aspect-cap policy.
4. Any player-controlled zoom; range/steps.
5. Combat across height bands: aim/telegraph rule exact wording.
6. Max simultaneous major telegraphs at 6 enemies (canon cap 3 to confirm
   in mobile test); Ch1 active-attacker start count.
7. Dash across gaps/drops/ford water/height edges — allowed where, taught how.
8. Cover heights blocking shards/projectiles; destructible policy.
9. South-wall height limit + fade rules per biome/interior; x-ray scope
   (Elyra only / + active enemies / all NPCs).
10. Interior count in Briarford; any indoor combat (`43`).
11. Secret marker policy (exact / vague area / none) with `46`.
12. Telegraph colour/pattern language + non-hue alternatives with `15`/`07`.
13. Arena lock language (gate/barrier/corruption wall — visible only).
14. Look-ahead/deadzone/anchor values after phone playtest — no sourced
    ARPG numbers exist; these come from Eclipsia testing, not citation.

---

## Sources

Projection/camera/design:
- https://en.wikipedia.org/wiki/Isometric_graphics_in_video_games
- https://en.wikipedia.org/wiki/Isometric_graphics_in_video_games_and_pixel_art
- https://isometriccities.com/blog/isometric-vs-axonometric/
- https://gridwright.store/blog/isometric-vs-dimetric-pixel-art
- https://gridwright.store/blog/isometric-pixel-art-games-getting-started
- https://gridwright.store/blog/shadows-under-pixel-art-characters
- https://medium.com/@gridwright/the-graphics-tool-behind-games-like-clash-of-clans-is-a-camera-angle-ab36eeffa2d5
- https://itch.io/devlog/1808132/tested-3-isometric-angles-on-the-same-pixel-grid-heres-what-changed.amp
- https://deepshallow.itch.io/isometric-8dir-character-base-chibi-anthro/devlog/1808132/tested-3-isometric-angles-on-the-same-pixel-grid-heres-what-changed
- https://zeravoxstudios.com/isometric-video-game-graphics/
- https://zeravoxstudios.com/isometric-game-meaning/
- https://arkenyxgames.com/isometric-game-design/
- https://nexvoriagames.com/what-is-isometric-perspective/
- https://korvexagames.com/isometric-perspective-game/
- https://www.observer.games/2026/12/09/isometric-graphics/
- https://nyrvexstudios.com/isometric-viewpoint/
- https://bandurart.com/what-is-an-isometric-game/
- https://significant-bits.com/a-laymans-guide-to-projection-in-videogames/
- https://docs.godotengine.org/en/4.4/classes/class_camera3d.html
- https://docs.godotengine.org/en/latest/classes/class_navigationmesh.html
- https://docs.godotengine.org/en/4.3/tutorials/3d/standard_material_3d.html
- https://docs.godotengine.org/en/4.2/classes/class_decal.html
- https://sokolinski.com/skille/en/s/godot-orthographic-follow-camera-b8e4b6

Reference games:
- https://www.radicalfishgames.com/presskit/sheet.php?p=alabaster_dawn
- https://www.g-rev.com/reviews/hades-review
- https://mastersofsight.com/masters/supergiant-games/
- https://teemo.dev/game-design/hades/systems/art-direction-and-visual-language/
- https://teemo.dev/game-design/hades/systems/game-feel-and-juice/
- https://www.gamedeveloper.com/game-platforms/road-to-the-igf-supergiant-games-dynamically-narrated-i-bastion-i-
- https://www.shacknews.com/article/80993/transistor-didnt-always-have-bastions-isometric-viewpoint
- https://press-start.com.au/features/2021/03/27/we-spoke-to-the-team-at-acid-nerve-about-the-stylish-looking-deaths-door/
- https://checkpointgaming.net/reviews/2022/03/tunic-review-a-true-hidden-gem
- https://irrationalpassions.com/crosscode-the-modern-psone-classic/
- https://www.gamesurf.it/en/previews/game/alabaster-dawn-a-preview-of-crosscode-s-successor
- https://www.oldgames.sk/en/game/diablo
- https://33rdsquare.com/is-diablo-4-isometric/
- https://xander51.medium.com/diablo-ivs-cramped-camera-zoom-is-a-terrible-design-choice-c872f35dafcb
- https://devtrackers.gg/diablo3/p/1301496b-diablo-iv-quarterly-update-december-2021
- https://www.theseus.fi/bitstreams/e011aaf2-4b1d-4698-8ba7-956babfde381/download

Level/combat/readability:
- https://gamedesign.gg/articles/level-design-principles/?utm_source=share&utm_medium=social&utm_campaign=article-share&utm_content=level-design-principles
- https://crafting-play.vercel.app/game-design/level-and-encounter-design/wayfinding-and-environmental-communication/
- https://www.nextleveldesign.org/index.php?/content/articles/when-i%E2%80%99m-designing-a-level-r51/
- https://www.vfxapprentice.com/blog/area-of-effect-aoe-in-games
- https://particlefx.studio/guides/aoe-telegraph-ground-markers
- https://gamineai.com/blog/top-down-combat-vfx-readability-2026-color-timing-system-busy-screens
- https://forums.unrealengine.com/t/isometric-mouse-aim-how-to-make-it-precise/76601
- https://phaser.io/packs/blob-shadows-3d
- https://doctorallen.github.io/tycho/docs/study/buildings.html
- https://doctorallen.github.io/tycho/docs/study/notes/buildings_interiors_sorting.html
- https://pzfans.com/project-zomboid-walls-not-disappearing/
- https://www.itechguides.com/how-open-world-games-hide-secrets-and-reward-exploration/
- https://www.framesprite.com/guides/eight-way-sprite-diagonal-speed-normalization
- https://www.gdquest.com/tutorial/godot/2d/top-down-movement/

Mobile/art/QC:
- https://blog.makko.ai/character-scale-relationships/
- https://nextmars.com/post/mobile-rpg-character-art-spec-checklist
- https://jream.com/blog/designing-readable-isometric-pixel-art-tilesets
- https://pixeli.pebbly.space/knowledge/rules/71-isometric
- https://skillmd.com/skills/alexgalhardo/pixel-logic
- https://appliedmanifold.com/learn/texel-density/
- https://ilovesprites.com/blog/godot-sprite-nuances-best-practices
- https://egmatic.com/blog/mobile-game-touch-controls-design-for-thumbs
- https://paxl.co/blog/mobile-touch-controls-design
- https://ragequit-arcade.com/blog/mobile-game-touch-controls
- https://developer.android.com/develop/ui/compose/system/insets
- https://gdcs.coody.app/performance/gpu/overdraw
- https://egmatic.com/blog/optimize-2d-games-mobile-performance
- https://playableplan.com/blog/run-indie-game-playtest-before-you-feel-ready
- https://playtestquest.com/blog/qualitative-vs-quantitative-playtest-data?utm_source=social
- https://game-design-cards.pages.dev/
- https://www.spritecook.ai/blog/2d-camera-follow-dead-zone-look-ahead

*Researched 2026-12-27 in four parallel tracks (reference/history,
camera/projection, level/combat, mobile/art/QC), single-writer synthesis.
Candidate status: no independent verifier pass on citations yet, no device
proof run — gates ISO-1…ISO-10 are NOT RUN until Briarford greybox + phone
playtest exist. Excluded topics (localization, accessibility, marketing,
monetization) not researched per Neonyne direction.*
