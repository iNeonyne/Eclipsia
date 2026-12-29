# 06 — Vertical Slice Prep: Briarford Street → Plaza → Shrine

> **HISTORY / SUPERSEDED (stale-info-audit banner 2026-12-30):** This document is from the Unity / 3D / HD-2D era and is **history/variant only — do not follow where it conflicts** with current truth: final game **2D high top-down, Cainos style anchor, Blazium + GDScript, Unity stopped** (Unity APK stopped by user 2026-12-29), whole-sprite chibi no parts/layers, A-114 one crystal blade, Chapter 1 NOT READY / Gate 1A 0/18. Current authority: `studio/HANDOFF-NEW-MUSE.md` → `studio/WORKFLOW-2026-12-29.md` → `studio/CURRENT.md` truth block. Nothing deleted; kept as variant/history.


> **Status: PREP / PROPOSAL ONLY (2026-12-27).** No integration, no mass
> production, no publish/spend. Nothing here is final or in-game until its
> code passes independent QC (maker ≠ QC); art has no art-QC gate (maker checks + Neonyne look verdict). **HD-2D (direction lock 2026-12-28):** detailed 2D cast 256x384, 8-dir guaranteed / 16-dir stretch, isometric 3D town, mobile-only Android, Blazium 0.9.149/GDScript, 12 white shards as separate 2D sprites. Pixel Snapper banned; Unfaker allowed. QC: independent code QC, **no independent art-QC gate**, user (Neonyne) look verdict. Tool status: see `workflows/BOUNDARIES.md` Tool Status (single source; do not restate installed/not-installed lists here). Repo layout: `art/ docs/ game/ story/ studio/ tools/ workflows/`.
> still needs canon/master reconciliation before mass production.
> Playbooks: `workflows/` 01,02,03,04,05,06,07,24,25,29 plus
> 41 (asset pipeline), 42 (interaction), 43 (interiors/occlusion),
> 45 (vegetation), 50 (iso design), 52 (rendering), 53 (terrain/ground),
> 54 (texture craft), 55 (staging), 57 (CI), 58 (QC),
> 60 (controller/physics/collision), 61 (enemy roster), 21 (world scale) + `roles/`.
> Find via `find_playbook.py "<task>"` / `ROUTER.md` (160 routes).
> Numbers marked `[proposal]` are starting budgets to validate in-engine /
> on-device, never proven facts.

## 1. What the slice must prove (one question)

**What will finished Eclipsia feel like on a phone, and what does one street /
one character / one enemy really cost?** (roadmap draft P2)

Continuous few-minutes play: enter street → walk/dash past houses/stalls →
plaza dialogue beat (one of Nia/Maren/Alba) → shrine/sanctuary interaction →
combat encounter (≤6 enemies, ≤3 simultaneous telegraphs) → death→sanctuary
respawn loop closes. Cut content, not quality. If quality bar or unit cost
fails, shrink Chapter 1 — do not enter Ch1 production on hope.

Explicitly **out** of slice: orchard, ford, boss, full 5-region open world,
streaming, Sword/Scythe full kits (see §5 decision), day/night cycle beyond
one locked day look + one night capture check, Play Store release.

## 2. Bounds proposal `[proposal — lock at P0, workflow 06]`

Planning grid **2 m** (01): walls/floors 2×2 m, houses in 2 m multiples,
door clear ≥1.2 m, storey 3 m. 1 unit = 1 m, Elyra facing Blender −Y →
Godot +Z. Slice axis runs SW→NE so the shrine (landmark/"weenie", 06) is
visible over roofs from spawn; Briarford civic identity banners
(D14 heraldry stands, not reverted: warm ink-black field + gold trim; **blue/navy allowed per D21 — no-blue rule removed, no navy purge**) + small red cross; saturated corruption colour reserved for danger only;
corruption never in plaza centre (canon asset rule).

| Zone | Bounds `[proposal]` | Contents / verb |
|---|---|---|
| A. Entry street | 36 m long × 8 m clear width (6 m road + 1 m margins), houses both sides, 1 side alley (blocked, dressed) | Teach move + dash; lamp line + banner poles = leading lines to plaza |
| B. Plaza edge → plaza | 20×20 m, well off-centre (focal, not obstacle in door lanes), 2 market stalls, notice/banner pole | Dialogue beat; NPC idle/talk radius; combat arena pocket with 2 exit lanes, no prop in dash lanes |
| C. Shrine approach | 12 m ramp/stairs run, terrace +1.2 m (stairs module: 6×0.20 m rises, 0.40 m treads — matches stairs v3), shrine/sanctuary interact ring | Sanctuary rest/heal/save stub; Dawnbrand resonance beat stub; vista back over plaza |
| Hard bounds | Invisible collision at zone edges + dressed blockers (fences, carts, hedges); camera bounds clamp inside A–C | No falling/clipping out; occlusion fade tested on every roofline crossing the camera→Elyra ray |

Total footprint ≈ **68 m axis, ~1,400 m² walkable** `[proposal]`. Greybox
first (spatial identity, circulation, focal point before dressing — never
prefab-on-flat-grid); ground macro/medium/micro with real material
transitions (road→plaza paving→terrace stone), object-ground contact.
Arena sized from dash distance + telegraph radii in the metrics block (06),
not eyeballed.

## 3. Camera lock — internal decision needed (01, 24, 29)

**Undecided. This blocks all art scale/readability verdicts.** Options:

| Option | Pitch/yaw | Trade |
|---|---|---|
| A. Classic 3/4 | **−30° / 45°** | More vertical faces visible; doors/faces/shrine front read better; common ARPG feel |
| B. Strict iso | **−26.57°** (`atan(0.5)`, 2:1 tiles) | True isometric; flatter, roofs dominate, faces compress |

Proposal: bake-off both in the same greybox street (ticket P0-CAM-01),
ortho `CameraRig(Node3D)→Camera3D`, zoom = camera `size` (start 10–14
vertical units `[proposal]`), **never** zoom by moving the camera. Judge at
phone aspect (16:9, 19.5:9, 20:9) on: Elyra silhouette, telegraph radius
read, door/NPC face read, roof occlusion frequency. Coordinator records
the lock; changing it later invalidates telegraph/occlusion/art checks.
Movement input must be camera-relative (yaw 45° — #1 iso bug if skipped, 01).
Occlusion: raycast camera→Elyra (feet/chest/head), 2-of-3 blocked ~0.2 s →
whole-building fade or dither hole (01/24); lamp posts must not trigger it.

## 4. Texel + renderer bake-off (04, 24, 29)

### 4.1 Texel density
Pixel look = same-size texels everywhere + limited palette + Nearest
sampling chain (Blender Closest → PNG → engine Nearest). Candidates:
**32 / 64 (primary) / 128 px/m** (04). At 64 px/m a 256² texture covers
4 m, 128² covers 2 m; stone course 0.25 m = 16 texels. Test: existing
well/stairs v3 textures re-applied at all three densities, captured in real
Blazium renderer at gameplay zoom, day + night, phone resolution. Pick
where stone/wood courses read without shimmer. Also decide in same ticket:
Nearest vs Nearest-with-mipmaps, lossless vs VRAM compression, palette
(~32 colours, ramps 3–5 hue-shifted steps `[proposal]`). Albedo stays
mostly flat; engine lighting does day/night — no baked sunset/shadow.

### 4.2 Renderer
**Current project state (verified 2026-12-27):** `game/ (historical name Eclipsia-Godot)`
exists, `project.godot` = `gl_compatibility` (historical renderer note; target is mobile-only Android, no desktop),
1280×720, `canvas_items`/`expand`. Workflow 24 is written for the **Mobile**
renderer and warns: GPUParticles3D silently absent on Compatibility, glow/
colour precision differ, LightmapGI baking needs RenderingDevice.
**Gate G0 (24): record renderer decision before any look work; do not tune
on Compatibility and ship Mobile.** Bake-off ticket P0-REN-01 compares
Compatibility vs Mobile on the same greybox+well/stairs scene: look
(hybrid toon-pixel recommended, 24 §1), shadow quality under ortho camera,
emissive crystal glow, draw calls/tris, and — only with device gate —
sustained FPS/thermals. Flipping `project.godot` is an integration change:
prep proposes, coordinator approves, ticket executes; this doc changes
nothing. Forward+ is not a mobile candidate; no Forward+-only features.

### 4.3 Mobile budget envelope `[proposal, 29]`
**60 FPS design target** (16.67 ms); 90 optional, 120 opt-in Performance
mode on strong devices at reduced res/effects — never design around
sustained 120, never "120+Ultra". Mid tier starting caps: ≤120 draw calls,
350–700k tris; low: ≤80 draws, 120–250k tris. Physics 60 Hz regardless of
render rate. Touch: floating joystick (left ~40%×65%), Attack 76–84 dp,
Dash 64–72 dp adjacent, skills inner arc, Ultimate outer arc (self-damage
— not in mash arc, red HP-cost ring), ≥48 dp floor, ≥8 dp gaps, safe-area
insets, contextual dimming in town/dialogue (29). Device proof **NOT RUN**.

## 5. Elyra — model, rig, animation list (02, 05, 25)

Identity locked (canon): C Battlefield Wanderer, hood off/down — short
white bob, red eyes/gems, thin gold halo, ear unit PENDING (disc/fin/none, D21), small glowing BLUE chest core (D21), dress gold reduced, tattered black
cloak, purple scarf/lining only, fighting outfit variant C direction
(combat gown, high-slit layered skirt, thigh boots, light armour,
less arm armour), black cloth gloves with gold trim kept (replaces
skin-hands lock; 2026-12-28, LEDGER D15), white crystals (never
purple) as **separate layer**; blue allowed (D21 — former no-blue-outfit wording removed). Candidate reference
only, not integrated/final; earlier pixel sprite candidate rejected. Android cues (Neonyne, 2026-12-28, LEDGER D16 as amended by D21; options 1+2 combined): at full health subtle seams, ring irises, small glowing BLUE chest core; dress gold reduced; ear-unit choice PENDING (disc/fin/none); final palette still PENDING; when hurt, left chassis damage reveal. Ceramic doll option 3 NOT chosen. CAST8-03 mapping: tier 0 / full health = subtle seams, ring irises, small glowing blue chest core, ear unit per pending pick; D1 (≤50% HP) = left chassis reveal begins; D2 (≤25% HP) = left chassis reveal progressed / further exposed. No D1/D2 art exists yet; selection falls back to base honestly.
Existing `art/ (historical your_files/elyra-blender/` is a **candidate
prototype**: procedural, not 1:1, no rig/animation, no hand-painted UV
texture (its own README). It is a measuring reference, not the slice model.

Budgets `[proposal]`: LOD0 8,000–12,000 tris total (body+outfit+hair+
cloak); one 2048² atlas start, test 1024² at gameplay distance, keep
winner; height decision needed (e.g. 1.65 m — lock before blockout, 02);
≤4 bone influences/vertex; Rigify metarig → generated rig → **export
skeleton: single hierarchy, one root, deform bones only, B-Bones off**
(~40 DEF bones + cloak/scarf/hair chains: cloak 4×4=16, scarf 2×4,
hair 0–6). Cloak roots parented to chest/spine, **zero** arm influence;
lining copies outer weights. Shards: separate meshes, not skinned to body.

**Slice animation list (counted: 18 clips + 1 system):**

| # | Clip | Notes |
|---|---|---|
| 1–4 | idle, walk, run, dash | Stride-speed matched (`speed = stride × cycles/s`), no foot-slide; dash lean + cloak follow-through |
| 5–7 | Dual Blades attack 1/2/3 | Shards visibly assemble; frame data in ms (25), 200 ms input buffer (canon) |
| 8–10 | Dual Blades skill 1/2/3 | 3 skills per form (canon); soft auto-aim assists orientation only |
| 11 | Dual Blades ultimate | Enhances form + damages Elyra; telegraphed in UI before activation |
| 12 | form-swap (shard re-assembly) | Shared transition; Sword/Scythe basic attack only if P0 locks them as slice Must — else deferred to Ch1 production, explicitly |
| 13–15 | hurt, death, respawn-at-sanctuary | Death→sanctuary loop must close in slice |
| 16–17 | talk/idle-dialogue, interact (shrine) | Dialogue is text only |
| 18 | hitstop/cancel test clip set | Feel gates F1–F7 (25): hitstop, trauma shake, cancel windows proven, not argued |
| — | Shard hover/assembly system | Procedural shard layer (hover, assemble, trail) — a system, not a baked clip |

## 6. Enemy + telegraph (07, 25)

Slice: **1 enemy type** (corrupted remnant — existing 2D-era logic:
chase → telegraph → strike → recovery; current code uses 0.6 s) + optional
second type only if P0 locks it. Hard laws: **telegraph floor 0.45 s,
≤6 enemies alive, ≤3 simultaneous telegraphs** (attack-token director
enforces), boss phases 66%/33% (boss itself out of slice). Telegraph =
≥2 channels, never colour alone (ground shape circle/cone/line/ring +
windup pose + audio/UI). Data-first: `telegraph_shape, radius/length/
angle, damage, knockback, interruptible, token_cost`; EnemyData: hp,
speed, archetype, attacks[], aggro/leash, stagger, token priority (07).
Verify by recording at 60 fps and counting frames first-tell→hit.
Encounter: plaza pocket, 3–4 remnants first wave (teach), ≤6 cap wave
second; safe pocket + exit lanes obstacle-free; no pillar in door lane.

## 7. Asset list — counted (slice only)

Candidate prototypes on disk (not final, not integrated): well v3
(237 meshes, 30,916 tris, 1.5 MB GLB) + stairs v3 (164 meshes, 17,296
tris) in `art/ (historical your_files/blender-practice-v3/` — bevel-heavy,
many separate meshes; need join/atlas/LOD/collision + in-engine import
test before game use. Elyra prototype above. Everything else: to make.

| Category | Items | Count |
|---|---|---|
| Characters | Elyra (model+rig+18 clips), 1 NPC (dialogue), 2 ambient NPC variants, 1 enemy type (+rig/anims: idle/move/windup/strike/hurt/death = 6 clips) | **5 models, 24 clips** |
| Shards/VFX | shard set (hover/assemble), telegraph marker family (circle/cone/line/ring), hit/dash/ultimate VFX, sanctuary glow | **4 sets** |
| Buildings (modular kit) | cottage shell, workshop shell, roof variants ×2, door, window (lit/unlit), chimney, shrine/sanctuary, gate/arch | **9 kit pieces** |
| Props | well (v3 candidate), stairs (v3 candidate), market stall, lamp, fence, banner pole + banner (ink-black/red/gold, D14), crate, barrel, cart, notice board, orchard tree (1, street dressing), shrine offerings | **12 props** |
| Ground/materials | road, plaza paving, terrace stone, grass/dirt transition, wall plaster, timber, roof slate, stone (shared atlas) | **8 materials** |
| UI | HUD (HP/cooldowns/form), dialogue box, pause, touch controls set, objective marker | **5 screens/sets** |
| Audio | street/plaza music loop, shrine sting, combat SFX set, UI SFX, dialogue blip (text only) | **5 sets** |
| **Total** | | **48 deliverables** (5 models + 24 clips counted in models row; 4+9+12+8+5+5 = 43 + 5 models) |

Unit-cost measurement is a slice deliverable: actual agent-time incl.
rework/QC for 1 building module, 1 prop, 1 NPC, 1 enemy, 1 street segment,
1 animation. Ch1 forecast rebuilt from those numbers before production.

## 8. Risks (top, honest)

| Risk | Impact | Mitigation / gate |
|---|---|---|
| Camera pitch undecided → all scale/read verdicts invalid | Rework of kit, telegraphs, occlusion | P0-CAM-01 bake-off before art production |
| Renderer Compatibility vs Mobile undecided (G0) | Look tuned on wrong renderer; particles/glow silently differ | P0-REN-01 before look work |
| Elyra prototype not 1:1, no rig; cloak/shard motion unproven | Slice hero fails identity/readability | Rig prototype ticket first; identity/look verdict = Neonyne; no art-QC gate |
| Well/stairs tri/mesh counts bevel-heavy (31k/17k, 237/164 meshes) | Draw-call/tris budget blown if kit copies pattern | Join/atlas/LOD/collision ticket; per-prop budget in 03 |
| Texel density unproven at phone zoom | Shimmer or mush; repaint of everything | P0-TEX-01 three-density capture test |
| 2D-era code reuse assumed (dialogue/UI/audio/combat) | Hidden rewrite cost mid-slice | P0 audit Keep/Adapt/Rewrite/Drop with run evidence |
| Device/FPS/touch/thermal NOT RUN | Slice "done" on desktop, fails on phone | Early Android smoke in P1; full proof is its own gate, Neonyne device verdict |
| Canon/master still describe 2D-era rules vs 3D/mobile-only lock | Agents build to conflicting rules | Reconciliation ticket P0; canon wins until updated |
| Scope creep (orchard/ford/boss/all forms) | Slice never finishes | Out-list §1; cuts applied at P2 gate, not after |

## 9. Slice exit gate (all PASS; NOT RUN = not passed)

Fresh tester (not maker) finishes street→plaza→shrine→fight→respawn
unaided · telegraphs readable at gameplay zoom, 0.45 s floor in data ·
no camera/character clipping in capture · rig+import pipeline repeatable
by second agent from written steps · independent visual QC in real
Blazium renderer · Android smoke boots/runs (full device proof separate)
· unit costs measured, Ch1 forecast rebuilt · post-mortem Keep/Rework/
Defer/Cut. Decision then: proceed / proceed-with-rework / one constrained
iteration / pivot-shelve. Identity/look = Neonyne; final-asset = QC.
