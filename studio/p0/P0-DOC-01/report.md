# P0-DOC-01 — Canon/master reconciliation note (3D isometric + mobile-only)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


**Lead:** Docs/Continuity (role `workflows/roles/13-docs-continuity.md`)
**Ticket:** P0-DOC-01 (`studio/tickets/P0-P1-TICKETS.md:69-76`)
**Status of this note:** PROPOSAL ONLY. No governing doc was edited. Canon wins
until Neonyne/coordinator approve each replacement below. Zero silent edits.
**Honest state carried through:** Chapter 1 not ready; Gate 1A **0/2**, not
passed; device/FPS/touch/playtest/visual verdicts for the 3D direction
**NOT RUN**.

## 0. Locked direction used as the reconciliation target

Per Director Neonyne, 2026-12-27 (brief for this ticket; playbooks
`workflows/29-mobile-only-android.md` and
`workflows/50-isometric-game-design.md`;
`studio/03-ROADMAP-P0-P1.md` §2.1):

- **3D isometric** models (supersedes pure 2D / sprites), **pixel-art textures
  for now**, quality-first models.
- **Mobile-only Android, no desktop** target. Editor-on-VM is a build tool,
  never a target platform (playbook 29 header). No keyboard/mouse/gamepad
  player layout.
- **Blazium Engine 0.9.149 + GDScript** (already correct in governing docs;
  no conflict found on engine/language).
- Playbooks live in `workflows/` (`ROUTER.md` / `find_playbook.py`).
- **Camera vocabulary correction (playbook 50 §2):** 26.57° is the slope of
  the 2:1 ground line on screen, **not** a camera pitch. Never write
  "−26.57° camera". Candidate pitches are **−30°** (2:1 diamond) vs
  **−35.264°** (true isometric), yaw 45°, orthographic — final pitch is an
  A/B decision (D1 below), not yet locked. No governing doc was found
  stating "−26.57° pitch" literally (searched); the stale form in governing
  docs is "isometric dimetric" + 2:1 diamond / 256 PPU, which implies the
  old 2D projection and must be replaced with the 3D camera contract wording.

### Canonical replacement sentences (referenced as R1–R6 in the table)

- **R1 (game/platform line):** "Eclipsia is a story-driven dark-fantasy
  action RPG: **3D isometric** models with **pixel-art textures (for now)**,
  **mobile-only Android** (landscape, two-thumb touch; no desktop target),
  Blazium Engine 0.9.149 + GDScript. Chapter 1 first; Chapter 1 is not
  ready and Gate 1A is 0/2."
- **R2 (art production):** "World art is quality-first **3D models**
  (Blender modelling/rigging) with pixel-art textures at the texel-density
  rule locked by P0-TEX-01, imported into Blazium as 3D scenes. 2D sprites,
  sprite sheets, PPU tiers and ground diamonds are legacy/reference only,
  never a production source or status claim."
- **R3 (camera):** "Camera: locked isometric follow rig, orthographic,
  yaw 45°, pitch per the P0-CAM-01 A/B verdict (−30° vs −35.264°; 26.57°
  is a screen-line slope, never a camera pitch), size/zoom only in normal
  play, occlusion fade for tall geometry. Side camera stays parked: no
  tickets, scenes or art for it without Neonyne's explicit go."
- **R4 (input):** "Input is touch only for players: floating left joystick
  + right-thumb buttons (Attack, Dash, Skill 1–3, Ultimate, Form-swap,
  contextual Interact), 200 ms buffer into the fixed simulation. Keyboard
  bindings, if kept, are editor/dev-only, hidden from players, with no
  remap UI, prompts or acceptance criteria."
- **R5 (pipeline/apps):** "Pipeline: Blender (model/rig/animate) → pixel
  textures → Blazium 3D import (mesh/LOD/collision/material budgets per
  P0-KIT-01/P0-REN-01) → real-renderer capture. LibreSprite/Tiled/
  TileMapLayer/sprite-sheet routes are legacy reference only. Inkscape
  icons, LMMS music, Audacity clean, ffmpeg capture, PIL validator/packer
  only."
- **R6 (history label):** "[Historical — superseded 2026-12-27 by the 3D
  isometric, mobile-only direction; kept for provenance, not current
  instruction:] " + original text unchanged.

### Severity and disposition keys

- **S1** — governing contradiction: following the text builds the wrong game
  (2D/sprites/desktop/no-3D ban). Must be reconciled before production tickets cite it.
- **S2** — system/pipeline/status contradiction: wrong tools, nodes, sorting,
  counts or acceptance criteria; will misdirect a ticket or a gate verdict.
- **S3** — wording/history mislabel: misleading if quoted, low build risk once labelled.
- **SUP** = superseded-by-Neonyne (doc update ticketed; replacement text given).
- **DEC** = needs-Neonyne-decision (batched options in §5; do not edit until decided).
- Repeated identical blocks (shared handoff header/footer) are one row listing
  **every** location, so the count is of distinct conflicts, not raw grep hits.

## 1. Conflict table — master directive

File: `docs/ (historical master directive; see OPERATING-CONTRACT.md)` (360 lines)

| ID | Location | Current text (abridged) | Sev | Disp | Exact proposed replacement |
|---|---|---|---|---|---|
| M-1 | :67-68 header | "Game: 2D isometric pixel-art action RPG / Targets: Android and desktop" | S1 | SUP | R1 |
| M-2 | §2 table :89-92; "Do not" list; :102 | "Rendering and art: Pure 2D"; "Art style: Detailed, high-resolution pixel art"; "Platforms: Android and desktop"; "Do not: Convert the game to 3D or a 2D/3D hybrid. Replace the established visual direction."; 256 PPU → "texture resolution, sprite scale, camera zoom…" | S1 | SUP | Rows become: "Rendering and art \| 3D isometric models, pixel-art textures (for now)"; "Art style \| Quality-first 3D models, detailed pixel textures, strong contrast"; "Platforms \| Android mobile-only (no desktop)". Do-not list becomes: "Do not: revert to pure 2D sprites or add a desktop target without a Neonyne decision ticket. Replace Elyra's approved identity." PPU paragraph becomes: "256 PPU is retired with the 2D direction. Its density intent is replaced by the texel-density rule locked in P0-TEX-01; do not cite PPU, sprite scale or ground diamonds as current standards." |
| M-3 | §1 :76; §3 :107; §5 :132-143; §20 :356 | "Pixel-art asset integration"; "detailed isometric pixel-art action RPG"; "detailed, high-resolution 2D isometric pixel art"; consistency in "sprite scale… Inconsistent sprite sizes"; "2D lighting and shadows"; "Preserve pixel-art readability" | S1 | SUP | §1: "3D model/texture integration and visual consistency". §3/§20: R1's first clause. §5 opening: "The game uses detailed 3D isometric models with pixel-art textures (for now); detail is modelled volume plus texture craft, not enlarged sprites." Consistency list: "model scale and texel density; isometric camera contract (R3); lighting/shadow logic; palette/material definition; outline/edge treatment; animation style." Lighting: "real 3D lighting, baked light + shadow budget per P0-REN-01, occlusion/fog/depth cues; preserve pixel-texture readability and test cost on Android." Reference-game list may stay as technique study, relabelled "2D references for composition/readability technique only, not production form." |
| M-4 | §8 :184 | "Investigate … TileMapLayer, TileSet, AnimatedSprite2D, AnimationPlayer, Area2D, navigation, particles, 2D lighting, shaders…" | S2 | SUP | "Investigate relevant 3D systems: MeshInstance3D/ArrayMesh, Skeleton3D/AnimationPlayer/AnimationTree, CharacterBody3D/Area3D, NavigationAgent3D, GPUParticles3D, 3D lighting/shadows, shaders, occlusion, LOD/visibility ranges, and custom Resources. 2D nodes (TileMapLayer, AnimatedSprite2D, Area2D) are legacy/reference only. Adopt only what fits the project and Blazium 0.9.149." |
| M-5 | §9 :202 | Specialist list: "Pixel-art and environment specialist" | S3 | SUP | "3D character/environment modeller (Blender) and pixel-texture artist" |
| M-6 | §12 :250,261; §18 :337 | "successful desktop test"; "distinguish desktop validation, emulator validation, and physical-device validation" | S3 | SUP | Replace "desktop" with "editor/VM" throughout: "A successful editor/VM test is not proof of Android compatibility. Clearly distinguish editor validation, emulator validation, and physical-device validation. The editor is a build tool, never a target platform." |
| M-7 | §13 :267 | "current aspiration is 120 FPS rendering with a 60 Hz simulation where practical… on modern Android devices" | S2 | DEC | No edit until D2. If D2 picks the playbook-29 tiers, exact text: "Design target 60 FPS (Balanced, default); 90 optional upper-mid/high; 120 opt-in Performance mode on strong devices at reduced resolution/effects — never design around sustained 120. Fixed 60 Hz simulation. Stability, frame pacing, responsiveness and thermals outrank headline FPS." |

## 2. Conflict table — canon

File: `story/gdd-canon.md` (3,466 lines; actual path confirmed)

| ID | Location | Current text (abridged) | Sev | Disp | Exact proposed replacement |
|---|---|---|---|---|---|
| C-1 | header :24 | "Visual production scale decision (2026-12-26): all newly authored world-space 2D pixel art uses 256 PPU; 2×1 ground diamond 512×256 px…" presented as current | S1 | SUP | Prefix R6 and append current rule: "Current (Neonyne, 2026-12-27): 3D isometric models with pixel-art textures for now, mobile-only Android. Texel density replaces PPU (P0-TEX-01). 48/128/256 PPU files are legacy reference only." |
| C-2 | header :49-50,66-67,77-85 | "isometric dimetric camera for now"; "256 PPU for all new world-space pixel art… 512×256 px"; "Isometric dimetric is the only current camera… 120 FPS render + 60 Hz" | S1 | SUP (+DEC D2/D7) | Camera/scale sentences → R3 + R2. The :49-50 instance sits inside an already-labelled superseded Unity block: leave verbatim, it is correctly historical (no edit). 120 FPS clause held for D2; side-camera-parked clause held for D7 (proposal: keep parked). |
| C-3 | §2.2 area :172-186; :1885 | Elyra "simplify tiny gold filigree for sprite"; "identity sheet… cardinal [turnaround]"; "hero body 48×72 px in 96×128 px cell, one PPU game-wide (48 PPU)"; foot-centre pivot scale restated :1885 | S2 | SUP | Identity facts (bob, red eyes/gems, halo, ear units, cloak, purple scarf/lining only, no blue) unchanged. Production sentences → "Elyra is a rigged 3D model at the height/scale locked by P0-ELY-01, pixel-textured, shards a separate flying layer. Sprite cell/PPU/pivot figures are legacy reference for proportions only." |
| C-4 | :1515 | "Existing Maren sprite/portrait assets may need a visual redo to read male" | S3 | SUP | "Maren's 3D model/portrait must read male (he/him); legacy sprite assets are reference only." Canon fact (Maren is a man) unchanged. |
| C-5 | §26 :2703,2711-2761 | Elyra identity applied to "concept, sprite, portrait"; production sprite v1/v2/v3 sheets, 8 dirs, 96×128, 48 PPU; "C production sheet is a production candidate pending independent QC… New production art is pure 2D at 256 PPU" | S1 | SUP (+DEC D3) | Keep v1–v3/C history verbatim under R6 label (identity provenance). Replace the closing status sentence with: "Current production form (2026-12-27): Elyra C hood-off identity translated to a rigged 3D model (P0-ELY-01); no sprite sheet is a production asset or status claim. Art status wording follows D3." |
| C-6 | §33 :3285 | "this is a 2D sprite game: the 120 FPS / 60 Hz budget is bound by rendering, sorting and residency" | S3 | SUP (label only) | No text change: §33 is already headed "SUPERSEDED by §34". Add one line under the §33 banner: "Its 2D-sprite performance premise is also superseded by the 2026-12-27 3D direction; the GDScript ruling itself is carried by §34." |
| C-7 | §33.4 :3292-3293; §34.7 :3394-3395 | "What carries over unchanged: pure 2D isometric pixel art at 256 PPU, 120 FPS render / 60 Hz sim target on most mobiles…" (twice; §34 is current) | S1 | SUP (+DEC D2) | §34.7 → "What carries over: §32 shard identity, agents-only development, local-first GitHub rules, free-assets-only, and every Neonyne gate. Superseded since: pure 2D/256 PPU (now 3D isometric, pixel textures, texel density per P0-TEX-01) and any desktop target (now mobile-only Android). FPS target per D2." §33.4 gets R6 prefix only. |
| C-8 | §35.1 :3416; §35.2 | "open-world isometric pixel-art action RPG (§30)"; "asset-final status is decided by independent QC (makers never self-QC)" | S2 | SUP / DEC | §35.1 phrase → "open-world 3D isometric action RPG with pixel-art textures, mobile-only Android (§30 world structure unchanged)". §35.2 asset-final sentence held for D3 (see §5); code/proof independent QC is not in dispute. |
| C-9 | §30/§31 (3053-3166) | Open world, streaming as core design system, Second Bowl — no 2D/desktop wording found | — | — | No conflict. Note for D4: §30 open-region scope vs studio-roadmap Briarford-only Chapter 1 is a scope question, not a wording error in canon. |

## 3. Conflict table — handoff docs 00–07

Base: `docs/`

### Shared blocks (every location listed)

| ID | Location | Current text (abridged) | Sev | Disp | Exact proposed replacement |
|---|---|---|---|---|---|
| H-1 | Header of all 8 docs, :31-32 each (00,01,02,03,04,05,06,07) | "256 PPU as a literal Unity setting (now: visual-density intent translated into Blazium texture resolution/sprite scale/camera zoom/pixel density)" in the superseded list | S2 | SUP | "256 PPU / sprite scale / ground diamonds (retired with pure 2D, 2026-12-27; now 3D isometric models, pixel-art textures, texel-density rule per P0-TEX-01); desktop/keyboard player target (now mobile-only Android, touch only)" — added to the same superseded list in all 8 headers. |
| H-2 | Header of all 8 docs, standing-gates sentence (~:36-38 each) | "asset-final = independent QC, makers never self-QC" | S2 | DEC | Held for D3. Code/proof half ("makers never self-QC" for code/proof claims) stays regardless. |
| H-3 | Apps-pipeline footer: 00:1092-1093, 01:657-658, 02:663-664, 03:331-332, 04:455-460, 05:868-871, 06:1444-1450, 07:529-531 | "LibreSprite sprites, pure-2D 256 PPU pixel art (Sculta/Blender not the production pipeline; Blender optional spatial reference only [never renders production sprites]), Blazium TileMapLayer maps (Tiled greybox/reference only, LDtk cut)…" | S1 | SUP | R5, verbatim, in all 8 footers. (Blender flips from banned/reference to the modelling/rigging tool; Sculta stays out unless a ticket reopens it.) |
| H-4 | Footer-adjacent lines: 00:1091, 03:330, 07:528 (and equivalents) | "foot-box collision + foot-Y sorting" as current contract | S2 | SUP | "3D capsule collision + real depth/occlusion handling (occlusion fade per P0-CAM-01); foot-Y sorting is legacy 2D reference only." |

### Doc 00 — MASTER_GDD

| ID | Location | Current text | Sev | Disp | Replacement |
|---|---|---|---|---|---|
| G0-1 | :64-78 | "Presentation: isometric dimetric pixel art for now"; "Platform/controls: Android… touch joystick + buttons, keyboard fallback"; "Performance target: 120 FPS… [Confirmed]" | S1 | SUP (+DEC D2) | R1 + R3 + R4; FPS sentence held for D2 (remove "[Confirmed]" until D2 records the target). |
| G0-2 | :144-165 | Elyra appearance for "concept, sprite, UI portrait"; "shared pixel scale/PPU, foot pivot"; "hero body 48×72 px in 96×128 px cell (48 PPU)"; "Directional pixel sprite parts on a rig, 16 directions for Elyra/major [characters]" | S2 | SUP | Identity unchanged; production text → C-3 replacement. "16 directions" → "continuous 3D facing; animation set per P0-ELY-01/rig tickets (no direction-sheet count is a status claim)." |
| G0-3 | :718,735 | "Maren sprite/portrait assets may need a visual redo"; "Maren sprite variant flagged" | S3 | SUP | C-4 replacement. |

### Doc 01 — LORE_WORLD_BIBLE

| ID | Location | Current text | Sev | Disp | Replacement |
|---|---|---|---|---|---|
| G1-1 | :55-57 | "POCO Android…, touch + keyboard"; "Camera: isometric dimetric only for now"; "Performance: 120 FPS render + 60 Hz" | S2 | SUP (+DEC D2) | "Platform: Android mobile-only (POCO X6 Pro 5G current test phone, not the minimum spec), touch only (R4)." + R3. FPS held for D2. Lore content: no other 2D/desktop conflict found. |

### Doc 02 — STORY_BIBLE

| ID | Location | Current text | Sev | Disp | Replacement |
|---|---|---|---|---|---|
| G2-1 | :55-56 | "POCO Android, touch + keyboard; isometric dimetric only for now"; "120 FPS render + 60 Hz… Gate 1A… 1A-Greybox then 1A-[Production]" | S2 | SUP (+DEC D2) | As G1-1. Gate wording itself is accurate (0/2 carried in header); mapping proposal in §7, no silent rename. Story content: no other conflict found. |
| G2-2 | :131 | "Existing Maren sprite/portrait assets may need a visual redo to read male" | S3 | SUP | C-4 replacement. |

### Doc 03 — GAMEPLAY_SPEC

| ID | Location | Current text | Sev | Disp | Replacement |
|---|---|---|---|---|---|
| G3-1 | :55-59,72,75 | "Camera/movement: isometric dimetric camera…"; "Performance target: 120 FPS…"; "Free isometric movement in the dimetric play space"; "Input: touch… and keyboard both drive the same actions" | S1 | SUP (+DEC D2) | R3; "free continuous movement on the 3D ground plane, camera-relative (stick vector rotated by camera yaw), no grid/tile-step movement"; R4. Combat numbers/telegraph/buffer rules unchanged. |
| G3-2 | :265 | "Remappable inputs: keyboard bindings remappable; touch button [layout adjustable]" | S2 | SUP | "Touch layout adjustable (size/opacity/left-handed mirror, buttons never relocate in play). No player keyboard bindings or remap UI (mobile-only); dev bindings hidden per R4." |
| G3-3 | :308,317 | Slice acceptance "on touch and keyboard"; "judged in play on the POCO target at 120 FPS render / 60 Hz" | S2 | SUP (+DEC D2) | "on touch (two thumbs, phone in hand)"; FPS clause per D2 outcome. |

### Doc 04 — ART_ASSET_BIBLE (largest stale surface)

| ID | Location | Current text | Sev | Disp | Replacement |
|---|---|---|---|---|---|
| G4-1 | :58-59 context | "isometric dimetric camera for now (side camera parked: no side/profile art…)" | S2 | SUP | R3 (side-camera clause per D7). |
| G4-2 | §2 :104-113 | "detailed, richly illustrated isometric pixel art"; "hand-crafted 2D isometric pixel art"; "basic low-detail game sprites enlarged"; "Dimensional 2D construction… remains pure 2D artwork; no 3D runtime assets, 3D renders, 3D bakes, or 3D-to-sprite production" | S1 | SUP | Heading → "Art direction — detailed 3D isometric models, pixel-art textures". Target paragraph → "Eclipsia uses quality-first 3D isometric models with detailed pixel-art textures. The supplied references set the craft/density/composition bar; they are references, not assets or production form. New work must not read as flat, low-detail or sprite-like at gameplay camera distance." Dimensional bullet → "**Modelled volume:** real top/front/side geometry, thickness, bevels and occlusion; pixel texture carries material craft. Flat facades and sprite stand-ins are defects." Remaining §2.1-2.4 craft rules (architecture, terrain, light, readability) carry over with "sprite"→"model" wording. |
| G4-3 | §2.5 :159-162 | "existing 256 PPU world-space standard in §6 remains binding"; "Author directly at the intended 256 PPU pixel grid" | S1 | SUP | "Texel density (P0-TEX-01) is binding once locked: texture resolution per metre of model surface, one rule per asset class. Author textures at final texel density; do not upscale low-resolution textures and call it detail. PPU is retired." |
| G4-4 | §2.7-2.10 :190-218 | Benchmarks judged incl. "sorting"; workflow "pixel scale… anchors"; "### 2.10 Pure 2D construction rule — All final visual assets are authored directly as 2D pixel artwork. No 3D runtime assets… Blender optional spatial-reference only; any render is reference-only and must never become a production sprite. Sculta not in pipeline"; sprite-sheet metadata pointer | S1 | SUP | §2.10 heading → "### 2.10 3D construction rule". Body → R2 + "Blender is the modelling/rigging tool; quality-first models, no placeholder-quality geometry shipped as final. Sculta stays out unless a ticket reopens it." Benchmark/workflow wording: "sorting"→"depth/occlusion at gameplay camera", "pixel scale/anchors"→"model scale (metres), origin/pivot, texel density". Format pointer → mesh/texture/manifest contract per P0-KIT-01 (sprite-sheet metadata legacy). |
| G4-5 | §3 :227-261; §5 :322-345 | Elyra sheet history; "New production art is pure 2D at 256 PPU (§6)"; "96×128 cell, 48 PPU"; consistency across "sprite"; "one sprite style family"; "Sprites must present well on white/light"; "16 directions… mirror 9→16… Minor enemies/NPCs may use 8 directions" | S1 | SUP | History under R6. Current rules → "New production art is 3D models with pixel textures (§6 texel density). One model/texture style family across cast and world: shared scale, proportions, palette, light logic, texel density. Models must present well on white/light/dark/battlefield at gameplay camera. Facing is continuous 3D; no direction-count or mirroring rules." Identity/consistency intent unchanged. |
| G4-6 | §6 :354-386 | Whole section: "New world-space production art: 256 PPU"; table (512×256 diamond; 48/128 legacy tiers); "No new 48/128 PPU tiers"; "Re-author from source at 256 PPU"; "declared world dimensions × 256"; "sprite import… sorting"; "All new pixel sprites use point filtering, no compression and no mipmaps" | S1 | SUP | Replace section with texel-density standard (values locked by P0-TEX-01, not invented here): texture resolution per asset class, filtering/compression/mipmap policy measured on device (ASTC route to prove), LOD/material budgets pointer to P0-KIT-01/P0-REN-01, legacy PPU assets = reference only, never blindly upscaled or converted into status claims. UI screen-space scaling sentence carries over. |
| G4-7 | §7 :397-429 | "never bare #FFFFFF behind sprites/portraits"; "Binary alpha for sprites"; sorting/occlusion acceptance by footprint; QA table "declared PPU (256…), alpha mode (binary for sprites), frame/direction count, foot-centre pivot" | S2 | SUP | Presentation/readability intent carries over for models/portraits. Technical row → "triangles/LOD, texture size + texel density, material count, origin/pivot, collision proxy, animation set; alpha policy per material class (cutout foliage etc. measured, not binary-alpha-by-default)". Sorting test → occlusion-fade + depth readability test at gameplay camera. |
| G4-8 | §8 :429-460 | Manifest technical fields (PPU/cell/directions); "LibreSprite for directly authored 2D sprites, TileMapLayer/TileSet for 2D maps… Blender optional spatial reference only and must not render production assets" | S2 | SUP | Manifest fields per G4-7; pipeline sentence → R5. Provenance/licence/manifest discipline unchanged. |
| G4-9 | §9 :486-490 | Status table: Elyra sheet "pure 2D, 256 PPU… pending independent QC"; "PPU-48 environment set"; "UI (113 sprites)… FAIL final" | S2 | SUP (+DEC D3) | Restamp as dated historical snapshot under R6; current status line → "Strictly-final 3D assets: 0. Elyra/well/stairs are prototypes (not 1:1, unrigged), candidate only. UI/audio candidates carry over as UI/audio, not as sprite counts." Final-status authority per D3. |
| G4-10 | §12 :586-589 | "What is not open: …pure 2D isometric dimetric pixel-art production, no 3D-rendered or hybrid assets, camera for now… pure 2D at 256 PPU (§6), point filtering with no compression…" | S1 | SUP | "What is not open: Blazium 0.9.149 + GDScript, 3D isometric models with pixel-art textures (for now), mobile-only Android touch, locked isometric camera contract (R3), Elyra C hood-off identity (§3), texel-density rule once P0-TEX-01 locks it, consistency/readability rules (§5/§7), no placeholders shipped, candidate-vs-final honesty (§1). Genuinely open: doc 07 items + D1/D2/D3/D5 in P0-DOC-01." |

### Doc 05 — TECHNICAL_DESIGN_UNITY (filename legacy, already labelled)

| ID | Location | Current text | Sev | Disp | Replacement |
|---|---|---|---|---|---|
| G5-1 | :64-65 | "Camera is isometric dimetric for now; side camera parked… no side scenes/transitions/profile art" | S2 | SUP | R3. |
| G5-2 | :100-114 | GDScript conventions "`CharacterBody2D`… foot-Y sorting (`y_sort_enabled`/`z_index`)"; "Maps/sprites/audio native: TileMapLayer + TileSet (isometric shape… Y-sort)… LibreSprite sheet PNG → SpriteFrames/AnimatedSprite2D… pixel art lossless+nearest" | S1 | SUP | "`CharacterBody3D` + velocity + move_and_slide(); real 3D depth/occlusion, no Y-sort contract." + "World/characters native 3D: Blender mesh/rig → Blazium 3D scenes (MeshInstance3D, Skeleton3D, AnimationPlayer/Tree, collision proxies, LOD); ground/terrain per level kit, not TileMapLayer. Texture import policy per P0-TEX-01/P0-REN-01 (measured compression/filtering), not lossless-by-default." Audio sentences unchanged. |
| G5-3 | :171,188 | "Keyboard is also supported for development/desktop play"; "each gameplay action has touch + keyboard bindings" | S2 | SUP | R4. Binding-audit section retargeted to touch actions + hidden dev bindings; "prompts follow last-used device" deleted for players (touch prompts only). |
| G5-4 | :207-256 | "Frame model: 120 FPS render + 60 Hz… Render target 120 FPS (8.33 ms)… combat and exploration target 120… If 120 FPS cannot be sustained… that is a gate failure… not a silent retarget"; budgets "draw calls ≤100/≤120… overdraw is main GPU risk: opaque/alpha-clipped pixel sprites" | S2 | DEC (+SUP) | FPS/frame-model held for D2 — note this section explicitly forbids the silent retarget D2 would record, so D2 must amend it by name. Budget sentences → draft 3D budgets (triangles/draw calls/materials/lights/overdraw) locked at P0, validated P1/P2, reported in studio-roadmap §2.3 format; 2D sprite overdraw premise retired. 60 Hz sim/interpolation/buffer mechanics unchanged. |
| G5-5 | :226-230 | "Camera follow (isometric dimetric)… no 3D orbit/first-person rig… Blazium Camera2D follow rig only… Integer scaling/nearest filtering/no shimmer at 256 PPU still apply"; deadzone/look-ahead in px | S1 | SUP | "Camera follow (locked 3D isometric) [HISTORICAL wording — superseded 2026-12-28: HD-2D cast, iso 3D town]: orthographic Camera3D follow rig, yaw 45°, pitch per P0-CAM-01 (R3), size-only zoom, occlusion fade, bounds clamp in world units. Smoothing frame-rate-independent; deadzone/look-ahead specified in metres/screen fraction at gameplay size, tuned on device. No orbit/first-person in normal play; side camera parked (D7)." |
| G5-6 | :268-279 | "Pixel-art rendering and sorting: New world-space production art is pure 2D at 256 PPU… no 3D renders or 3D-to-sprite pipeline… point filtering, no compression, integer scaling… Binary alpha… Isometric sorting via canvas layers/z_index/Y-sort… Facing quantized to 16 directions" | S1 | SUP | Heading → "3D rendering, depth and occlusion". Body → R2 + renderer/light/shadow/LOD/occlusion contract per P0-REN-01; texture policy per G4-6; "Facing is continuous; animation blends by movement/aim state." |
| G5-7 | :608-610 | "Input lifecycle: touch and keyboard feed the same semantic actions… Device switching (touch ↔ keyboard)…" | S3 | SUP | "Touch feeds semantic actions through the 200 ms buffer; pause/focus-loss clears all touch state and zeroes the stick. Dev keyboard, if present, never reaches player builds' prompts or acceptance." Lifecycle/pause rules unchanged. |
| G5-8 | :623-705 | "Locked presentation values: 2D isometric dimetric, 256 PPU… foot-centre pivot… 120 FPS… These are settled"; collision table by sprite footprint/foot row; "deterministic 2D/isometric shapes"; sorting/occlusion tests by foot row, "order flips at the foot row, never mid-sprite"; "pixel stability… 256 PPU new art" | S1 | SUP (+DEC D2) | Locked values → R1+R3 (FPS per D2). Collision → 3D proxies/capsule, height/elevation behaviour, navmesh validation separate from colliders. Sorting tests → occlusion-fade/depth/telegraph-readability tests at gameplay camera on device. Traversal-route list carries over in 3D terms. |
| G5-9 | :748-774 | Resume-audit + packages: "sprite import settings (256 PPU…), canvas layers/Y-sort, TileMapLayer cell setup, foot pivots"; "Blazium built-ins first (TileMapLayer, SpriteFrames, AnimationPlayer, audio buses, InputMap)"; "pixel-perfect presentation preserves integer scaling at each asset's tracked PPU (256 new art)" | S2 | SUP | Audit → "camera contract, mesh/texture import settings, LOD/collision proxies, rig/animation state". Packages → "(3D scene/mesh/animation built-ins, audio buses, InputMap)"; presentation → "texel-density + filtering policy per P0-TEX-01". |
| G5-10 | :780-782 (production state) | "strictly-final = 10 HD props… Elyra/cast/enemies/boss/environment/UI/audio candidates pending independent QC… (asset final is QC-decided, not Neonyne verdict)" | S2 | SUP (+DEC D3) | Restamp: art-reset/3D pivot makes HD-10 deleted history; "strictly-final 3D assets: 0; prototypes candidate only; Gate 1A 0/2; device NOT RUN." Authority sentence per D3. (Doc 06 STATE already records strictly-final = 0; doc 05/§5-queue contradict it — see G6-4.) |

### Doc 06 — ROADMAP_AND_ACCEPTANCE (canonical roadmap)

| ID | Location | Current text | Sev | Disp | Replacement |
|---|---|---|---|---|---|
| G6-1 | STATE :186-190 | "Pure 2D isometric pixel art, 256 PPU visual-density intent… translated into Blazium texture resolution/sprite scale/camera zoom/pixel density; …120 FPS render / 60 Hz sim target on most mobiles" | S1 | SUP (+DEC D2) | R1 + R3; FPS per D2. Open-world/streaming sentences unchanged. |
| G6-2 | STATE :166-167 | Integrator snapshot: "Elyra 16-dir body + separate shard AnimatedSprite2D now in-game… enemy/boss candidate sprites, Nia/Maren/Alba static candidate bodies" | S3 | SUP (label) | Keep as dated snapshot; prefix "2D-era snapshot (2026-12-27, pre-3D-pivot; not current build state or proof):". |
| G6-3 | §5 queue Q-2–Q-13, esp. :591-597 | Queue denominators in 2D terms: ground packs, telegraph sheets, cast256/PPU canvas caps, VFX sheets, UI PNGs, texture-residency MiB, ASTC-for-pixel-pages, streaming cells | S2 | SUP | Do not rewrite history rows; add queue banner: "Q-2–Q-13 denominators are 2D-era snapshots. Under the 3D direction each item is re-derived (mesh/texture/rig/LOD/residency/streaming in 3D terms) before it can gate anything; NOT RUN/FAIL status carries over, no pass inherited. P0 reuse audit + counted list (§6 of this report) supersede these counts as denominators once approved." |
| G6-4 | §5 head :582 vs STATE :256 | "Strictly-final = 10 HD props" (§5) contradicting STATE "strictly-final assets: 0 (post art-reset)" | S2 | SUP | §5 head → "Strictly-final = 0 (art reset deleted the HD-10; 3D prototypes are candidates). Gate 1A 0/2, Chapter 1 not done, no current APK published or sent, device NOT RUN." |
| G6-5 | Gate 1A :649-738 | G1A-G criteria incl. "foot-box collision + foot-Y sorting walk-tested"; "touch layout… left-handed mirror"; G1A-P "production art fitted… every shipped set final by independent QC"; "sustained 120 FPS render / 60 Hz sim" device proof | S2 | SUP (+DEC D2/D3/D4) | Criteria mechanics → 3D collision/occlusion/camera contract (R3), touch-only (R4). Scope of G1A-G/P (whole West vs Briarford) held for D4; final-authority for D3; FPS for D2. Mapping to P1/P2 in §7 of this report — no silent redefinition. |
| G6-6 | §6.1 :804; §6.2 :849 | POI budget rationale "currency at 256 PPU"; asset-cap allocation "cast/enemy/boss sets 12, env prop/tile/ground families 12, VFX 4, UI 20, audio 13, dressing 25, portraits/icon/splash/misc 14 = 100" | S3 | SUP | Rationale → "authored nodes, not map area, are the currency at quality-first 3D model cost (unit cost measured at P2)". Cap allocation kept as proposal denominator (§6 below) with "tile families"→"environment kit families", entries = authored 3D deliverables. |
| G6-7 | §8 :1145,1149 | Acceptance: Art row "Blazium import settings (256 PPU density intent, filter/mipmaps/compression per Q-10, foot pivot)"; UI row "touch + keyboard routes" | S2 | SUP | Art row → "mesh/LOD/collision/material + texture import settings per P0-TEX-01/P0-REN-01, origin/pivot, in-camera capture". UI row → "touch routes only (R4), safe-area/punch-hole, accessibility, empty/error states". |
| G6-8 | :1441-1451 | Changelog/apps: "256 PPU restated as visual-density intent"; apps footer (H-3); "48/128 PPU assets are legacy migration inputs" | S3 | SUP | Changelog stays as history. Apps footer → R5. Legacy sentence → "2D/PPU assets are legacy reference only, never production inputs or status claims." Mirror `docs/ roadmap mirror (historical ruinlight-design)` updated second, same text. |

### Doc 07 — DECISIONS_NEEDED

| ID | Location | Current text | Sev | Disp | Replacement |
|---|---|---|---|---|---|
| G7-1 | :308-311 settled summary | "…parked; POCO X6 Pro 5G touch + keyboard, safe-area/punch-hole; 120 FPS… pure 2D at 256 PPU for new world-space art (legacy 48×72 hero… 128 PPU HD props are migration inputs only), foot pivot, point filtering/no compression; Elyra C hood-off…" | S1 | SUP (+DEC D2) | R1 + R3 + R4; delete PPU/foot-pivot/filtering clause → "texel density + texture policy per P0-TEX-01"; FPS per D2; identity clause unchanged. |
| G7-2 | :291 | Maren sprite/portrait redo flag | S3 | SUP | C-4 replacement. |
| G7-3 | whole doc | No entry recording the 3D/mobile-only pivot or D1–D7 below | S2 | SUP | Add decision records (template already cited :50-55): pivot recorded as Neonyne decision 2026-12-27 superseding pure-2D/desktop; D1–D7 as open batched items with options (§5). |

## 4. Conflict table — MEMORY.md and AGENTS.md

Proposal only; memory/standing files are not edited by this ticket. The
coordinator applies approved text through the normal memory/AGENTS route.

| ID | Location | Current text (abridged) | Sev | Disp | Exact proposed replacement |
|---|---|---|---|---|---|
| A-1 | `~/MEMORY.md:8` | "action RPG for Android and desktop in Blazium 0.9.149 + GDScript… pure 2D isometric detailed pixel art (no 3D models in game; 256 PPU is visual-density intent… sprite/camera settings)… 120 FPS support targeted at most mobiles" | S1 | SUP (+DEC D2) | "…action RPG, **3D isometric models with pixel-art textures (for now), mobile-only Android (no desktop)**, Blazium 0.9.149 + GDScript (project `game/ (historical name Eclipsia-Godot)`, legacy name), open world (canon §30)… FPS target per D2 (playbook 29 tiers proposed). Pure-2D/256-PPU/desktop wording superseded 2026-12-27." Rest of entry (package id, Botobia scrapped) unchanged. |
| A-2 | `~/MEMORY.md:10,14` | "strictly-final art is 0… Elyra made ready with 16 directions"; art rules: "each object its own separate transparent PNG, no baked light/shadow… pixfix chroma-key + despill/choke… normal map + emissive mask per asset… PixelLight 2D… Elyra… not ready (16-direction test only)… 116-entry asset list… first batch of 10 test assets (day+normal+emissive, fringe 0) candidates" | S2 | SUP | Status facts (Ch1 not ready, Gate 1A 0/2, NOT RUN verdicts) unchanged. Art-rules entry → "3D modular kit assets (parts assembled in-game), quality-first models with pixel textures, consistent style/scale, neutral lighting look with runtime light/shadow budget (P0-REN-01); manifest per asset (mesh/LOD/collision/material/texture). PNG/pixfix/normal+emissive/16-direction rules are 2D-era history. Elyra C hood-off identity unchanged; her 3D model/rig not ready. 116-entry 2D asset list is a reference inventory, not the Chapter 1 denominator (see P0-DOC-01 §6)." |
| A-3 | `~/MEMORY.md:15` + Preferences/Commitments | Tools list incl. "Sculta 0.5.1 (Blender deleted; Sculta tree route rejected)… Pixelorama, Krita, LibreSprite, Tiled… pixfix, spritefusion normals, PixelLight 2D"; "sprites must present well on white/light"; "asset-final is independent QC" commitments | S2 | SUP (+DEC D3) | Tools → "Blender (modelling/rigging) + Blazium 3D pipeline; Inkscape/LMMS/Audacity/ffmpeg/PIL-validator as before; LibreSprite/Tiled/Pixelorama/pixfix/spritefusion/PixelLight 2D legacy reference; Sculta out unless reopened." Preference → "models must present well on white/light as well as in scene." QC commitment per D3. |
| A-4 | `~/AGENTS.md:21-22` | "Eclipsia art is pure 2D isometric pixel art at 256 PPU… [density intent]"; "Apps pipeline: LibreSprite sprites (pure 2D, 256 PPU…), Tiled maps (LDtk cut), Inkscape, LMMS, Audacity, ffmpeg, PIL validator/packer only" | S1 | SUP | "Eclipsia art is 3D isometric quality-first models with pixel-art textures for now (Neonyne, 2026-12-27, superseding pure 2D/256 PPU); texel density per P0-TEX-01." + R5 for apps pipeline. |
| A-5 | `~/AGENTS.md` master-directive + studio entries (:14,27 area) | Master directive cited as process authority (its 2D/desktop text not yet reconciled — M-1/M-2); studio roles incl. pixel-art; "asset-final = independent QC, makers never self-QC"; Final Assets Space for final/production assets | S2 | SUP (+DEC D3) | Add pointer: "Master directive 2D/desktop wording is superseded by the 2026-12-27 3D/mobile-only lock pending P0-DOC-01 approval; do not cite it for art form or platform." Role wording → 3D modelling/texture. QC/Final-Assets wording per D3. Gates (publish/spend/identity/device/listening) unchanged. |

### Checked, no conflict

- Engine/language (Blazium 0.9.149/GDScript), package id, GitHub mirror rules,
  screenshot rules, MCP-off rule, shard identity law (§32), story/lore canon,
  open-world structure (§30): consistent with the lock; not listed above.
- Literal "−26.57° camera/pitch": **not found** in any governing doc searched
  (master, canon, handoff 00–07, MEMORY, AGENTS). The correction still applies
  prospectively via R3; playbook 50 §2 already bans the wording.
- Desktop *validation* vs desktop *target* are different claims; M-6/G5-3 keep
  editor validation, remove the player target.

## 5. Batched decisions for Neonyne (DEC items)

One ask, options + "you decide" route. Nothing below is edited until decided;
canon/current text wins meanwhile. Internal A/B evidence (D1/D5) is studio
work; Neonyne decides look/identity/scope items.

- **D1 — Camera pitch: −30° vs −35.264°** (yaw 45°, orthographic; playbook 50
  §2/ISO-1). Affects C-2, G0-1, G3-1, G4-1, G5-1/G5-5, G6-1, G7-1.
  Options: (a) studio A/B same scene/size, coordinator records verdict,
  Neonyne sees captures only if he asks; (b) Neonyne picks from captures;
  (c) you decide. *Recommendation: (a).* Until then R3 keeps both candidates.
- **D2 — FPS target.** Governing docs: 120 FPS render "on most mobiles",
  gate failure if unsustained (canon C-7, doc 05 G5-4, doc 06 G6-5).
  Playbook 29/studio roadmap proposal: 60 design target, 90 optional,
  120 opt-in Performance mode, never design around sustained 120.
  Options: (a) adopt tiers (amends doc 05 frame model by name);
  (b) keep 120-as-target and accept gate risk on mid/low devices;
  (c) you decide. *Recommendation: (a)* — 3D + thermals make sustained-120
  design the riskiest reading; 120 stays available where hardware allows.
- **D3 — Who decides art is final?** Canon §35.2/master/handoff/MEMORY:
  independent QC, "strictly-final". Role 13 + studio roadmap §2.4/P2:
  no art-QC gate; maker checks + Neonyne look verdict; code/proof QC stays
  independent. Affects C-5/C-8, H-2, G4-9, G5-10, G6-5, A-3/A-5.
  Options: (a) no art-QC gate (Neonyne look + maker checks; status words
  candidate/usable/rejected-by-Neonyne); (b) keep independent art QC;
  (c) you decide. *Recommendation: (a), as already directed for the studio;
  record it in canon so docs stop contradicting the working rule.*
- **D4 — Chapter 1 scope denominator.** Doc 06/canon §30: West opening
  subregion, 17 POIs, Briarford + Millow + Veywatch + Aldenmere gate vista,
  free exploration. Studio roadmap: Briarford (plaza/shrine/orchard/ford),
  Nia/Maren/Alba, boss. Affects G6-5 and §6 below.
  Options: (a) Briarford-centred Chapter 1, Millow/Veywatch/Aldenmere-gate
  as authored POIs/outposts without settlement depth (doc 06 §6.2 demotion);
  (b) full West subregion as Chapter 1; (c) you decide.
  *Recommendation: (a)* — matches cap ledger and P2 slice; canon names and
  §30 open-world structure unchanged.
- **D5 — Pixel textures "for now": permanence + texel density.** No number is
  invented here; P0-TEX-01 locks texel density/filtering/compression from
  benchmark captures. Neonyne decision needed only on look: keep pixel
  textures as identity vs allow smoother textures later.
  Options: (a) pixel textures are the identity until Neonyne reopens;
  (b) revisit at P2 slice verdict; (c) you decide. *Recommendation: (b).*
- **D6 — Keyboard in dev builds.** Mobile-only is locked; only question is
  hidden editor/dev bindings. Options: (a) keep hidden dev-only (R4);
  (b) remove entirely. *Recommendation: (a)* — faster agent testing, zero
  player surface. Coordinator can decide if Neonyne delegates.
- **D7 — Side camera parked.** Canon/doc 03/doc 04 park it as future option.
  3D makes it technically easier and therefore a scope temptation.
  Options: (a) keep parked, no tickets/art; (b) delete the option;
  (c) you decide. *Recommendation: (a).*

## 6. PROPOSAL — counted Chapter 1 content list (denominator)

Labelled proposal, assembled only from doc 06 §6/§6.1/§6.2, studio roadmap
§2.5/§5 and canon beats. **No denominator, no percentage** (roadmap §2.5).
Counts marked TBD do not exist yet; inventing them would be false precision.
Freeze rule proposed: coordinator freezes this table at P0 exit (after D4);
every later progress fraction cites the frozen row; changes need a recorded
cut/swap of equal units (doc 06 §6 rule).

| Category | Proposed denominator | Source / status |
|---|---|---|
| Areas / POIs | 17 West POIs = 4 anchor (First Sanctuary, Briarford, Remnant Clearing, Aldenmere Gate Vista) + 4 major (Millow, Veywatch Post, Banner Road Shrine, Corruption Front) + 3 minor (Awakening Crater, Battlefield Graves, West Wilds Ruin) + 6 micro (road signposts); meaningful = 11. Briarford sub-areas: plaza/shrine/orchard/ford (4) | Doc 06 §6.1 counted; roadmap §5. Scope per D4 |
| Settlements | 1 full (Briarford); Millow/Veywatch = major POI/outpost, Aldenmere gate only | Doc 06 §6.2 demotion (D4) |
| Sanctuaries | 1 (First Sanctuary); Banner Road = shrine POI, no respawn/fast-travel node | Doc 06 §6.2 default cut |
| Speaking cast | Core Elyra/Nia/Maren/Alba + 2 newly speaking (Millow Repairer, ford Trader, Second-Bowl scene only) = cap 2/2 full; Tomas/Vey do not speak in Ch.1 | Doc 06 §6.2, canon §31 |
| Enemy families | **BLOCKED as counted:** ≥6 named roles (swarm, front-line, rusher, shield, caster, bruiser) vs cap ≤2 new base families; role→family/variant mapping owed before any count is quoted | Doc 06 §6.2 |
| Boss | 1 main (corrupted battlefield Remnant, incl. Signature telegraph), 0 optional | Doc 06 §6.2, Q-9 |
| Side quests | 1 (`sq_west_second_bowl`) | Canon §31 / doc 06 |
| Forms/skills | 3 forms (Dual Blades/Sword/Scythe) × (3 skills + ultimate) by Alpha; P2 slice subset per roadmap §4 | Canon §27/§32, roadmap §5 |
| VFX sets | 4 (V-01..V-04), at cap; Signature drawn from telegraph set, not a 5th | Doc 06 §6.2 |
| Production asset entries | ≤100 manifest entries (region debut), proposed allocation: cast/enemy/boss sets 12, environment kit families 12, VFX 4, UI elements 20, audio 13 (1 music + 12 SFX), settlement/prop dressing 25, portraits/icon/splash/misc 14 = 100. Entry = 1 authored 3D deliverable (model+textures+LOD+collision), variants don't multiply | Doc 06 §6/§6.2, reworded for 3D |
| Dialogue | 9 triggers (candidate, validator 14/14 in 2D-era snapshot); line/sequence count TBD at freeze | Doc 06 Q-6 |
| Audio | Cap 1 music + 12 SFX in denominator; 123-clip pool is not the denominator | Doc 06 §6.2 |
| UI screens | TBD count at freeze (HUD, dialogue, journal, pause/settings, sanctuary, bestiary minimum from roadmap §5 Musts); 114-PNG pool is not the denominator | Roadmap §5 |
| Animations per character | TBD per character at P0 (Elyra core set first: idle/move/dash/attack×forms/skills/ultimate/hurt/death minimum to enumerate) | Roadmap §2.5 — count owed |
| Buildings/modules, props, streets | TBD counted from Briarford kit list (P0-KIT-01 budgets); 116-entry 2D list and 427-PNG snapshot are reference inventories, not denominators | Roadmap §2.5, doc 06 STATE |
| Gates/proof | Gate 1A 0/2; device/playtest/listening/visual NOT RUN | Canon §34, doc 06 |

## 7. PROPOSAL — Gate 1A ↔ P1/P2 mapping

Studio roadmap §1 proposes Gate 1A's two items map onto P1 and P2 exit gates.
Criterion-by-criterion check against doc 06 G1A-G/G1A-P shows that mapping is
**not equivalent**: G1A-G is a full West playthrough, P1 is a greybox street
fragment; G1A-P is full Chapter 1 production + device verdict, P2 is a
near-final slice. Proposal: keep both vocabularies, report Gate 1A as-is
(0/2) alongside P-phase status, and record the subset relation explicitly.
Redefining Gate 1A itself needs Neonyne/coordinator approval (D4-adjacent).

| Gate 1A criterion (doc 06) | P1 exit | P2 exit | Remainder |
|---|---|---|---|
| Move/dash/fight/kill readable, telegraphs 0.45 s, ≤6/≤3 | **Proves** (greybox street, fresh tester, touch) | Re-proves at final quality | — |
| Camera follow/occlusion, no clipping | **Proves** in fragment | Re-proves in slice | Full-West bounds/arenas: P3/P4 |
| Shards assemble (Dual Blades), no solid weapon | **Proves** | + ultimate demonstrated | Sword/Scythe full sets: P3 (unless slice Must) |
| Rig/import pipeline repeatable | **Proves** | Unit costs measured | Full cast/enemy/boss rigs: P3 |
| Fresh-save full West playthrough, boss, meal/close, no soft-locks | No (fragment only) | No (slice route only) | P4 Alpha / P5 Beta playthrough |
| Open-region proof, POI cadence p90 ≤45 s, border register, Q-8 | No | No | P3/P4 (scope per D4) |
| Save/sanctuary/fast-travel/death-return, Q-14 corpus | Partial (respawn in slice shape at P2) | Partial | Full corpus + network: P4/P5 |
| Production art zero-placeholder, readability, audio listened | No | Slice only, near-final | Whole Chapter 1: P5 |
| Device proof: thermal soak, sustained FPS, residency, streaming seams, touch/HUD + Neonyne playtest verdict | Smoke boot only; sustained/thermal **NOT RUN** | Sustained warm session on mid-tier phone, slice only | Full matrix/soak/verdict: P6 |
| Q-9/Q-10/Q-11/Q-12/Q-13 legs | No | Partial evidence (budgets/unit costs) | Gate legs re-derived in 3D, P5/P6 |

**Proposed recording text** (for doc 06 + studio roadmap, on approval):
"Gate 1A (0/2) is not redefined by the P-phases. P1 exit proves the
greybox-loop subset of 1A-Greybox; P2 exit proves the near-final-slice
subset of 1A-Production and measures unit costs. 1A-Greybox passes only on
the full Chapter 1 greybox playthrough; 1A-Production only on full
Chapter 1 production + device proof + Neonyne verdict (P5/P6 equivalent).
Report both: 'Gate 1A 0/2; P-phase: …'. NOT RUN/BLOCKED on a required
criterion = not passed, in either vocabulary."

## 8. Verdict

- **Conflict count:** 64 distinct conflicts (shared header/footer blocks counted once, all locations listed) — **S1: 24, S2: 29, S3: 11**; disposition 61 superseded-by-Neonyne (doc update ticketed, several with a DEC sub-clause) and 3 primarily needs-Neonyne-decision (M-7, H-2, G5-4), batched as D1–D7 in §5. Plus 1 checked-no-conflict row (C-9).
- **Reconciliation list:** PASS (complete against the searched governing set:
  master, canon, handoff 00–07, MEMORY, AGENTS; every 2D/sprite/desktop/
  256-PPU-literal/dimetric-camera location found is in a row above, shared
  blocks listing all locations).
- **Governing docs edited:** none — PASS (proposal only, zero silent edits).
- **Canon/master agreement with the 3D/mobile-only lock today:** FAIL —
  they still direct pure 2D/desktop until the SUP replacements are approved
  and applied; canon wins meanwhile, so production tickets must cite this
  note + the lock, not the stale sentences.
- **Chapter 1 / Gate 1A:** not ready / **0/2** — unchanged, NOT RUN verdicts
  intact. Nothing in this note upgrades any gate, asset or proof claim.
- **Counted denominator + gate mapping:** proposal only (§6–§7), pending
  D4 + coordinator freeze; enemy-family count BLOCKED until role mapping.
- **Publish/spend:** none. No APK, push, or external send.
