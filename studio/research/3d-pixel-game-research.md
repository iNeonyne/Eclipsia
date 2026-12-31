> SUPERSEDED QC BAR (2026-12-31): any 75 lock bar below is superseded
> by independent QC >=85 visual AND >=85 style; 70-84 usable, <70 redo.
> Historical research, preserved not authority.

# What we need to make Eclipsia in 3D pixel art (t3ssel8r style)

Research 2026-12-30. Blazium (Godot fork) + GDScript, Android POCO X6 Pro 5G,
dark-fantasy action RPG, Chapter 1 slice. Pivot NOT adopted: v2 proof verdict
pending, iso Cainos preserved as variant. QC >=75, style-fit <75 blocker,
candidate != final, user look verdict final, device proof before scale-up.
No repo edits/commits/spend in this pass. Prices/versions verified or labelled.

## Short answer

We already own most of the toolbox. The missing pieces are not tools, they are
proofs: (1) v2 look verdict with Robert-K pipeline, (2) Elyra readable as
low-poly character at 640x360, (3) POCO Mobile-renderer FPS/thermal/touch,
(4) one integrated playable slice instead of parallel candidates. Everything
else is assembly with installed free tools.

## 1. Rendering pipeline

| Need | Have | Missing / decision |
|---|---|---|
| Low-res SubViewport + Nearest upscale | PASS v1 proof 640x360 + 480x270 | Lock internal res by verdict: 640 readable vs 480 chunkier. Integer scale to device res plan |
| Texel-snap camera + subpixel shift | Robert-K MIT installed, load PASS parse | Moving-camera shimmer proof NOT RUN (v2) |
| Ortho vs perspective | Ortho yaw45 pitch35.264 in proof | Pitch 35.264 true iso vs 30 dimetric: lock one in TRUTH.md. Perspective breaks texel snap (ortho only) |
| Mobile vs Forward+ | Skill + docs: Mobile default | Forward+ = desktop, mobile poorly optimized; normal buffer Forward+ only. Build Mobile day one |
| Outline without normal buffer | Inverted hull in v1; depth texture all renderers | Choose depth-only vs inverted-hull vs baked palette edges by Mobile proof. Robert-K/leopeltola outlines need Forward+ |
| Toon/cel | Flexible Toon bundled, load PASS | Tune bands/wrap for muted Cainos palette, not pastel; on-device GLSL compile NOT RUN |
| Godrays | Fake quads (Robert-K same method) | Real light-space shell sampling later; label fake until then |
| Day/night, static lights | Design locks, iso grades | Implement clock + emissive windows + small real-light budget; night proof NOT RUN |
| Weather rain/snow | Iso weather design/budgets | Re-prove particles at pixel size on device |
| Water/foliage/cloud shadow | Concepts in vfx skill | Toon water bands, stepped wind, scrolling cloud noise; overdraw budget |
| Palette/LUT/dither | Cainos muted palette law | LUT grade at upscale, Bayer dither world-anchored in shadow bands only |

Sources: Godot renderer docs (Mobile default mobile, Forward+ poorly optimized
on mobile, normal/roughness buffer Forward+ only, depth texture all)
https://docs.godotengine.org/en/latest/tutorials/rendering/renderers.html ;
David Holland 3D pixel rendering (outlines depth+normals, camera snap,
light-space godray planes) via search result
https://git.sr.ht/~denovodavid/davidhol.land/commit/035facaa762e9cd7df39515f5215827457b3cd12 ;
occlusion culling docs https://docs.godotengine.org/en/4.1/tutorials/3d/occlusion_culling.html

## 2. Models and animation

Method 1 careful low-poly (faceted, flat colour) — proven better than code
cubes in tree comparison (Marmor/Python PASS, code chunkier).

| Role | Tool | Status |
|---|---|---|
| Props single | Marmor pipe, strict eval, GLB | Installed, PASS |
| Prop families/variants | Python -> Marmor seeded | Installed, PASS, seed curation needed |
| Buildings/terrain/assembly | ArrayMesh GDScript modular | v1 proof PASS diorama |
| Voxel characters/props | vengi VoxEdit/voxconvert MIT | Installed, conversion PASS |
| Hero organic (halo/skirt/boss) | Blender CLI 5.2.4 + Rigify | Installed; no Blender MCP (user ban) |
| Reference models | Kenney CC0 | NOT downloaded (403); reference only |
| Animation source | Mixamo free w/ Adobe ID, royalty-free games, no raw redistribution/AI training | Account needed, NOT RUN; verify terms before ship |
| Rig | Parts-based procedural first; Rigify skeletal if needed | Stepped 10fps PASS v1 mini character |

Character risk is the biggest art risk: Elyra identity (white bob, segmented
gold halo, purple scarf, petal skirt, gloves) must read at ~48-96px screen
height. Face detail dies. Townsfolk/cast/mobs same silhouette law. Skill:
low-poly-character-3d (new).

Modular buildings: both roof ridges, lit windows, timber, density clutter.
Terrain: authored terraces/cliffs/stairs/bridges (height lock), Watabou layout.
Interiors: roof-hide or separate scenes. Texture vs flat: flat + vertex colour
first, large pattern textures only.

## 3. World and gameplay

Carries over: story/canon, combat design A-114 (one blade, shards attack only),
progression 2 authored rewards, save/dialogue/telegraph engineering (per
rewrite brief, verify), QC discipline, Watabou/height/day-night locks.
Resets: art pipeline (82 iso roles become variant), map authoring (3D modular
vs Tiled iso), character animation, Y-sort (real depth replaces it),
occlusion (fade/cutaway spec carries, implementation new).

Needs: character controller + camera follow (texel-snapped), collision =
visible footprint, navigation bake stairs/bridges, interaction, NPC routines/
anchors, enemy AI (LimboAI staged), dialogue (Dialogue Manager staged),
save, UI native-res layer + pixel fonts, audio (LMMS/Audacity/rfxgen/ffmpeg
installed), telegraphs RED thick readable at 640x360.

## 4. Performance and Android

Have: adb/SDK/JDK17, export templates, RenderDoc CLI, AGI gapit CLI, astcenc,
KTX, gltfpack/glTF-Transform, occlusion culling built-in, MultiMesh/LOD.
Missing: every device number. FPS/thermal/touch/cold-start/memory NOT RUN.

Budgets (chosen starting limits): 640x360 internal, 1 directional shadow
<=2048 atlas, draw calls target <~150 town view, MultiMesh chunks for
repeats (single MultiMesh can't cull per-instance), shared materials,
ASTC/ETC2 atlases, small real-light budget, particles budgeted.
Proof plan: android-device-proof skill (new). AAB/signing/release path per
google-play-release skill; Play entity/country blockers unchanged.

## 5. Tools and skills audit (119 custom skills)

Installed free stack PASS: Blazium, Robert-K (MIT, user-approved after
security warning), vengi (MIT), Marmor/Sculta, Blender+Rigify, Python,
ProtonScatter 4.2.0 staged this pass (MIT @7198cc0, demo textures not
redistributable), pixel fonts Press Start 2P + Silkscreen (OFL) this pass,
Dialogue Manager/Phantom Camera/LimboAI staged, Tiled/LDtk/Azgaar, Krita/
Pixelorama/LibreSprite, LMMS/Audacity/rfxgen, RenderDoc/AGI, glTF optimizers,
ASTC/KTX, gdtoolkit, gitleaks/actionlint/shellcheck.

FAIL/NOT installed: Terrain3D clone timed out (partial removed) — modular
terraces first anyway; Kenney kits blocked download; Goxel/Blockbench/
MagicaVoxel skipped (vengi wins headless, MagicaVoxel Win/Mac only).

Paid, NOT bought: Pixel 3D shader $10 Forward+ only; AtSaturn starter $7.19
Forward+; juliusschmidt kit $4.79/Lite free Forward+; Aseprite $19.99 (ENV).
All Forward+ kits wrong default for POCO.

Skills map for pixel direction:
- KEEP core: 3d-pixel-art, sculta-marmor-3d, blazium-* (gdscript, shaders,
  camera, animation, navigation, performance, export, ui, input, audio,
  save, verify, visual-proof), blender-* (core, rigging, animation, export,
  optimization, stylized-npr), art-qc, independent-qc, combat-frame-data,
  game-feel, dialogue-systems, npc-routines-anchors, quest, level-design,
  settlement-design, world-map-generators, audio/music, android/google-play,
  fresh-player-playtest, skill-gap-audit, stale-info-audit.
- NEW this pass: low-poly-character-3d, 3d-pixel-world-building,
  3d-pixel-vfx-weather, 3d-pixel-ui, android-device-proof.
- ADAPT: isometric-game-art/cainos-style-copy (palette/mood law carries,
  sprite rules retire if adopted), particles-vfx, weather-ambience-2d,
  set-dressing-density, interior-scene-design, map-collision-y-sort
  (occlusion spec), procedural-gen, texture-gltf-optimization-tools.
- RETIRE-TO-VARIANT if adopted (keep files, stop operative use):
  sprite-animation-8dir, sprite-gen/cut/image-pipeline, generate2d*,
  autotile/tileset/blazium-tilemap/tiled, laigter-2d-lighting,
  pixel-cleanup/paint editors (UI icons only), spriterrific (dropped),
  meshy/tripo (credit tools, parked), game_sprite_production.
- Rewrite brief: prune operative set to ~15-25 in TRUTH.md; archive rest.
  Cherry-pick only, no whole packs (standing rule).

Two-Muse roles if adopted: Lane A pipeline/integration/device, M2 low-poly
prop/character candidates image-reference only (no raw Cainos), QC>=75,
maker never self-QCs, routine report 3h, blockers immediate. M2 must stop
iso candidate mass production if pivot adopted — integration bottleneck.

## 6. Cost, time, risk

Resets: art production, maps, animation, Gate art legs. Keeps: story, combat,
code systems (verify reuse), tools, QC, Android target.
Chapter 1 slice in this style: crater->sanctuary->gate->Remnant->west road->
Briarford (ford, Market Green, Alba) as one integrated 3D area set, hook in
first 5 minutes, 2 rewards, no later chapters/weapons.

Biggest risks + mitigations:
1. Elyra identity unreadable -> silhouette keyframe proof before cast scale.
2. Cute/pastel density gap vs Cainos -> muted palette, toon bands, outlines,
   clutter density, cloud shadows; v2 verdict is the test.
3. Mobile outline quality -> depth/inverted-hull proof early, no Forward+ debt.
4. Forward+ temptation (paid kits, normal outlines) -> Mobile-first rule,
   device proof gate.
5. Pivot churn (5 pivots/5 days per brief) -> freeze after verdict until
   POCO proof; TRUTH.md one page truth.
6. Integration debt (3 parallel games) -> one project, Slice Proof gate,
   candidates banned from exports, CI for game tests.

## 7. Decision matrix

| Option | Evidence for | Evidence against | Needed to choose |
|---|---|---|---|
| Adopt 3D pixel | Pipeline PASS, trees PASS, real depth/light/rotation, variants cheap | v1 felt wrong, character/density/device NOT RUN | v2 look PASS user verdict + Elyra keyframe + POCO FPS |
| Hybrid | Iso town art candidate-strong; 3D for crater/boss/interiors? | Two pipelines = double cost, style clash risk | Proof both read as one game; likely reject |
| Keep iso Cainos | Style approved 07:41, 82 roles candidates, QC passes | Sprite direction/identity drift, Y-sort/occlusion cost, integration still owed | Elyra keyframe lock + device proof on iso build |

Recommendation: decide on v2 + Elyra keyframe + device proof, in that order.
Do not mass-produce either direction before those three.

## Ordered build sequence (if adopted)

0. Verdict v2 -> TRUTH.md freeze (res, pitch, renderer Mobile, QC75, palette)
1. Pipeline lock: texel camera moving proof, outline choice, toon tune
2. Elyra keyframe low-poly + stepped walk/attack, user verdict
3. One project skeleton: controller, camera, collision, interaction, save/dialogue reuse audit
4. Briarford slice greybox Watabou + height, modular buildings, scatter density
5. Combat slice: husk/Remnant telegraph, blade/shards, dash, hit/death
6. Day/night + weather + water + godrays fake, night proof
7. UI native layer + fonts + touch controls
8. POCO device proof (FPS/thermal/touch) -> fix budgets
9. Slice Proof gate -> Gate 1A legs refresh -> playtest fresh player
10. CI, export cleanup, updater signing/rollback, skill prune (rewrite brief)

## Sources
- Godot renderers: https://docs.godotengine.org/en/latest/tutorials/rendering/renderers.html
- Occlusion culling: https://docs.godotengine.org/en/4.1/tutorials/3d/occlusion_culling.html
- Terrain3D MIT: https://github.com/TokisanGames/Terrain3D
- ProtonScatter MIT (search): https://project-awesome.org/r/HungryProton-scatter
- Pixel fonts OFL/CC0 survey: https://app.cinevva.com/guides/free-game-ui-kits-fonts
- Mixamo terms summary: https://starterloot.com/guides/is-mixamo-free-for-commercial-use/
- Local: 3d-pixel-art skill, t3ssel8r-test README, workflow-rewrite-brief, ENV.md
