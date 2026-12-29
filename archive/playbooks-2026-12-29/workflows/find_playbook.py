#!/usr/bin/env python3
"""Find the Eclipsia Studio Playbook(s) for a task — run BEFORE starting work.

Usage:
  python3 workflows/find_playbook.py "make a house model"
  python3 workflows/find_playbook.py boss fight telegraphs
  python3 workflows/find_playbook.py --grep "texel density"   # search inside playbooks
  python3 workflows/find_playbook.py --list                    # all routes
  python3 workflows/find_playbook.py --write-router            # regenerate ROUTER.md

Output: primary playbook(s) to read first, supporting ones, owning role(s).
Precedence: studio/OPERATING-CONTRACT.md §1 (7-step order) — exact
pointer, variants are defects. Locked decisions PB-D1–PB-D15 amended 2026-12-29 (3D detailed anime, Unity proof) + tool
status: workflows/BOUNDARIES.md (single source). Excluded topics
(localization, marketing, monetization) and dead scope (desktop/WASD/
keyboard/gamepad — mobile-only Android) are fenced, never routed.
Accessibility is IN SCOPE (baseline, owner role 09). Pixel Snapper BANNED.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent  # workflows/
REPO_ROOT = ROOT.parent  # repo root; printed paths are repo-relative

# (task label, keywords, primary, also, roles)
ROUTES = [
 ("Make a house / building / prop / well / stairs model",
  "house building prop well stairs cottage workshop shrine stall lamp fence gate banner tree rock model models modelling modeling blender mesh sculpt bevel layers layered construction shell trim dressing decal decals collections modifier stack uv layers vertex color shape keys kitbash professional workflow professional tricks studio pipeline asset pipeline stages review gates high poly low poly bake masks trim sheets",
  ["03-prop-modeling.md", "12-blender-3d-modeling-deep.md"],
  ["41-asset-pipeline-import-validation.md", "04-pixel-textures-3d.md", "30-art-direction-bible.md", "43-interiors-roof-occlusion-transitions.md"],
  ["roles/06-prop-environment-art.md"]),
 ("Make / fix Elyra MC 3D detailed anime character mesh hair face (146 Unity + 138/142/143; 31 look; MC hourly only)",
  "elyra character sprite sprites hd-2d hd2d hero cast npc townsfolk villager design identity card want verb motif voice modular kit clone diversity registry naming model body face hair cloak outfit silhouette proportions human anatomy proportions head units base mesh body variants morph shape keys outfit layering clipping black cloth gloves gold trim hands feet image-to-3d image to 3d prompt making turnaround character sheet concept prompt blender workflow reference study benchmark rough model value masses velvet cloth dress flare hem panels cloak panels hair locks hairstyle fringe bangs side locks bob ponytail braid beard scalp cap solid locks hair cards flyaway ahoge parting hair colour highlight band vroid hair spring hair normal editing semi-realistic anime heroine vroid vrm avatar sample base female male hair sample mtoon springbone godot-vrm licence cc0 template cast archetype volumetric clothing clothes clothing volume flat clothing folds fold geometry ease thickness rim hem cuff collar drape garment sculpt cloth brush layer separation 2d-character-design hd2d-cast bigger-characters eight-direction-sheet turnaround anti-clone cast-matrix proportion-bands mirror-asymmetry design-for-rig damage-state robotic-damage injured-elyra hp-stage portrait-damage",
  ["146-unity-unity7.md", "138-image-to-3d-mesh.md", "142-anime-hair-mesh.md", "143-anime-face-mesh.md", "31-character-design.md"],
  ["144-character-rigs-bones.md", "145-3d-animation.md", "30-art-direction-bible.md", "41-asset-pipeline-import-validation.md"],
  ["roles/05-character-art.md", "roles/08-rig-animation.md"]),
 ("Rig / animate a 3D character Humanoid, walk run dash attack animation, bones weights retarget (144/145; 05 historical 2D)",
  "rig rigify animate character sprite hd-2d animation walk run dash idle attack hurt weights bones skeleton cloak locomotion blend additive ik look-at procedural mocap keyframe principles silhouette damage-state injured limp transition oneshot control-rig ik-fk pole space-switching twist corrective blendshape morph deformation creature quadruped prop-rig pivot rigify-versioning migration springbone jiggle secondary-motion squash stretch twoboneik fabrik ccdik playable-character player-character control-return cancel-window input-buffer foot-skate dialogue-swap density-swap deformation-extremes skeleton2d bone2d polygon2d 2d-rig cutout mesh-deform hd2d sprite-rig layered-parts hidden-caps subviewport-sprite3d directions-16 frame-by-frame cel-animation smear-frame contact-pose part-swap redrawn-poses 2d-animation hd2d-animation spriteframes animatedsprite3d uneven-holds on-twos attack-poses ultimate-pose",
  ["144-character-rigs-bones.md", "145-3d-animation.md", "25-animation-combat-feel.md", "05-rig-animation.md"],
  ["146-unity-unity7.md", "07-combat-design.md", "41-asset-pipeline-import-validation.md"],
  ["roles/08-rig-animation.md"]),
 ("Texture / material look on 3D detailed anime, colours, palette, UV (141; Chapter 1 grey/no textures until user restarts)",
  "texture material pixel palette colour color ramp oklch swatch governance skin hair clothing dye day night fog ui tokens delta uv texel paint closest nearest emissive normal map atlas pixelart 3d style valheim eastward hd2d octopath alabaster texel snapping camera snap subviewport shimmer mipmap bias posterize toon outline alpha scissor pixel design bigger characters pixeldesign sprite design character sprite hd-2d canvas size cluster selout palette ramp eight direction hd2d character sprite lighting normal map specular mask emissive mask rim ao clamped lighting maps",
  ["141-texture-making.md", "30-art-direction-bible.md", "04-pixel-textures-3d.md"],
  ["54-hand-painted-pixel-texture-production.md", "12-blender-3d-modeling-deep.md", "24-shader-lighting-3d-iso.md", "41-asset-pipeline-import-validation.md"],
  ["roles/06-prop-environment-art.md"]),
 ("Environment fit: 3D detailed anime town/character cohesion, scale lighting grounding (146/06; EF historical)",
  "environment fit env cohesion flat pasted belongs detailed cast sprite town elyra density ratio texel value saturation selout edge scale grounding contact shadow shared light preset briarford hd2d octopath diorama mismatch painterly deform",
  ["146-unity-unity7.md", "06-level-town-design.md"],
  ["24-shader-lighting-3d-iso.md", "30-art-direction-bible.md", "31-character-design.md", "04-pixel-textures-3d.md"],
  ["roles/06-prop-environment-art.md", "roles/03-level-town-design.md"]),
 ("Import an asset into Unity glTFast GLB / Blazium fallback, validate asset, model QC",
  "import export glb gltf validate validation pipeline lod collision pivot scale naming manifest optimise optimize gltfpack model qc mesh topology non-manifold degenerate normals uv stretch texel bleed defect catalogue capture matrix seeded tris triangle budget wireframe topology decimate retopology polycount primitives overdraw polygon distribution density allocation shares gradient 256x384 character-atlas sprite-atlas astc etc2 texture-memory atlas-packing streaming-packs frame-economy",
  ["146-unity-unity7.md", "41-asset-pipeline-import-validation.md"],
  ["22-tools-needed-3d-iso.md", "08-mobile-performance-godot.md", "01-godot-3d-isometric.md"],
  ["roles/06-prop-environment-art.md", "roles/12-performance-release.md"]),
 ("Make a game map / build a town / level / dungeon / arena / street / plaza",
  "map maps mapmaking making town village city level dungeon arena street plaza briarford layout greybox blockout district landmark alley market orchard topology graph bubble plan field ruin secret vista gate circulation morphology blocks plots frontage burgage skyline growth services sightlines loops pacing heatmap navigation",
  ["06-level-town-design.md", "21-world-design-open-world.md"],
  ["53-terrain-ground-roads-water.md", "50-isometric-game-design.md", "69-modular-architecture-building-kit.md", "60-character-controller-physics-collision.md", "32-environment-storytelling.md", "43-interiors-roof-occlusion-transitions.md", "47-ambient-npc-town-life-companion.md"],
  ["roles/03-level-town-design.md"]),
 ("World / regions / open world / biomes / streaming areas",
  "world region open world biome continent streaming chunk gating exploration travel minutes density map size km2 traversable variety natural organic repetition verticality elevation terraces cliffs",
  ["21-world-design-open-world.md"],
  ["06-level-town-design.md", "20-save-streaming.md", "26-procedural-generation.md", "46-map-navigation-fast-travel-quest-tracking.md", "61-enemy-creature-roster-design.md", "59-lore-worldbuilding-canon-continuity.md"],
  ["roles/03-level-town-design.md", "roles/02-design-roadmap.md"]),
 ("Interiors, enter buildings, roofs hiding the player, occlusion",
  "interior inside enter door roof occlusion fade cutaway behind house visible xray x-ray hd2d-sorting depth-sorting sprite-sorting render-priority alpha-scissor transparency-sorting bridge-over-under crystal-sorting",
  ["43-interiors-roof-occlusion-transitions.md"],
  ["01-godot-3d-isometric.md", "06-level-town-design.md", "42-interaction-system-interactables.md"],
  ["roles/03-level-town-design.md", "roles/06-prop-environment-art.md"]),
 ("Vegetation / trees / grass / foliage / nature",
  "vegetation tree grass foliage nature plant forest leaves sway wind performance scatter tuft blade meadow lawn wheat dry wet corrupted sanctuary grass bend trample meadow ecology community drift ecotone seed head mown grazed neglected battlefield grass recipe",
  ["45-vegetation-nature-foliage-performance.md"],
  ["26-procedural-generation.md", "08-mobile-performance-godot.md", "04-pixel-textures-3d.md"],
  ["roles/06-prop-environment-art.md", "roles/12-performance-release.md"]),
 ("Environment storytelling / decay / lore in places / clutter",
  "environment storytelling decay ruins clutter lore props placement story place story to prop narrative prop hero prop vignette beat prop inspect prop worldbuilding asset placement composition landmark weenie scatter bake ground contact",
  ["32-environment-storytelling.md"],
  ["59-lore-worldbuilding-canon-continuity.md", "13-game-writing-story-dialogue-lore-quests.md", "06-level-town-design.md", "30-art-direction-bible.md"],
  ["roles/03-level-town-design.md", "roles/13-docs-continuity.md"]),
 ("Combat: attacks, dash, Dual daggers, skills, encounters",
  "combat attack dash shard form skill ultimate encounter telegraph dodge hitbox damage fight",
  ["07-combat-design.md", "25-animation-combat-feel.md"],
  ["15-vfx.md", "17-enemy-ai.md", "48-game-balance.md", "34-difficulty-balancing.md"],
  ["roles/04-gameplay-combat.md"]),
 ("Enemy AI / behaviour / navigation / steering",
  "enemy ai behaviour behavior perception nav navigation steering fsm state machine archetype monster",
  ["17-enemy-ai.md"],
  ["07-combat-design.md", "18-boss-design.md", "61-enemy-creature-roster-design.md", "60-character-controller-physics-collision.md"],
  ["roles/04-gameplay-combat.md"]),
 ("Character controller / physics / collision / movement / dash collision / hitbox",
  "controller physics collision capsule layers masks stairs slope dash tunnelling tunneling hitbox hurtbox move_and_slide characterbody clipping blocked separation",
  ["60-character-controller-physics-collision.md"],
  ["01-godot-3d-isometric.md", "07-combat-design.md", "25-animation-combat-feel.md", "53-terrain-ground-roads-water.md", "40-coding-gdscript-architecture-testing-optimization.md"],
  ["roles/04-gameplay-combat.md"]),
 ("Enemy roster / creature types / encounter composition",
  "roster enemy types creature composition swarm shield caster rusher bruiser elite variant which enemies chapter",
  ["61-enemy-creature-roster-design.md"],
  ["17-enemy-ai.md", "07-combat-design.md", "18-boss-design.md", "31-character-design.md", "48-game-balance.md"],
  ["roles/04-gameplay-combat.md", "roles/05-character-art.md"]),
 ("Boss design / boss fight / phases",
  "boss phases arena moveset fairness exam",
  ["18-boss-design.md"],
  ["07-combat-design.md", "17-enemy-ai.md", "25-animation-combat-feel.md", "34-difficulty-balancing.md"],
  ["roles/04-gameplay-combat.md"]),
 ("Game balance / numbers / TTK / difficulty / progression tuning",
  "balance balancing numbers ttk difficulty tuning curve damage health xp progression economy rewards grind scaling",
  ["48-game-balance.md", "34-difficulty-balancing.md"],
  ["19-economy-progression.md", "07-combat-design.md", "18-boss-design.md"],
  ["roles/18-balance-designer.md", "roles/04-gameplay-combat.md"]),
 ("Economy / XP / crystal / coins / skill tree",
  "economy xp crystal coin skill tree rewards loot shop currency",
  ["19-economy-progression.md"],
  ["49-skills-and-skill-trees.md", "48-game-balance.md", "34-difficulty-balancing.md"],
  ["roles/02-design-roadmap.md"]),
 ("Skills / skill tree / builds / talents / respec / capstones",
  "skill skills tree talent talents build builds node nodes fork mutation capstone keystone respec passive ultimate ability abilities",
  ["49-skills-and-skill-trees.md"],
  ["07-combat-design.md", "19-economy-progression.md", "48-game-balance.md", "25-animation-combat-feel.md"],
  ["roles/04-gameplay-combat.md", "roles/18-balance-designer.md"]),
 ("Interaction: talk, doors, pickup, prompts",
  "interact interaction talk door pickup prompt button touch target npc quest object",
  ["42-interaction-system-interactables.md"],
  ["16-ui-ux.md", "29-mobile-only-android.md", "13-game-writing-story-dialogue-lore-quests.md"],
  ["roles/04-gameplay-combat.md", "roles/09-ui-ux.md"]),
 ("NPC town life / ambient people / companion follower",
  "ambient npc town life companion follower villager townsfolk schedule wander crowd daily identity kit clone",
  ["47-ambient-npc-town-life-companion.md"],
  ["42-interaction-system-interactables.md", "17-enemy-ai.md", "13-game-writing-story-dialogue-lore-quests.md"],
  ["roles/03-level-town-design.md", "roles/04-gameplay-combat.md"]),
 ("Map / minimap / navigation UX / fast travel / quest tracking",
  "map minimap navigation fast travel quest tracking marker objective compass journal warp teleport quick travel return sanctuary",
  ["46-map-navigation-fast-travel-quest-tracking.md"],
  ["16-ui-ux.md", "21-world-design-open-world.md", "20-save-streaming.md"],
  ["roles/09-ui-ux.md", "roles/03-level-town-design.md"]),
 ("Lore / worldbuilding / canon continuity / cultures / factions / religion",
  "lore worldbuilding world-building canon continuity culture cultures faction factions species gods religion myth mythology timeline history codex bible heraldry exodus church pantheon naming",
  ["59-lore-worldbuilding-canon-continuity.md"],
  ["13-game-writing-story-dialogue-lore-quests.md", "21-world-design-open-world.md", "32-environment-storytelling.md", "30-art-direction-bible.md"],
  ["roles/13-docs-continuity.md", "roles/02-design-roadmap.md"]),
 ("Story / dialogue / quests / lore / writing",
  "story dialogue conversation talk conversations quest quests sidequest sidequests substory substories optional lore writing writer character voice barks journal canon chapter scene press present evidence learned topics lying lie knowledge beliefs walkaway interrupt resume agency verbs foreshadowing foreshadow setup payoff plant twist reveal herring dramatic irony chekhov",
  ["13-game-writing-story-dialogue-lore-quests.md"],
  ["62-chapter-arc-structure-pacing.md", "63-character-arcs-antagonist-design.md", "64-scene-writing-craft-dialogue.md", "65-branching-consequence-endings.md", "66-narrative-systems-integration.md", "59-lore-worldbuilding-canon-continuity.md", "55-cutscene-dialogue-staging.md"],
  ["roles/13-docs-continuity.md", "roles/02-design-roadmap.md"]),
 ("Tutorial / onboarding / first minutes / teaching",
  "tutorial onboarding teaching first minutes prompts learn controls introduction",
  ["33-tutorial-onboarding.md"],
  ["16-ui-ux.md", "29-mobile-only-android.md", "13-game-writing-story-dialogue-lore-quests.md"],
  ["roles/09-ui-ux.md", "roles/02-design-roadmap.md"]),
 ("UI / HUD / menus / touch controls",
  "ui hud menu touch joystick button dialogue box journal inventory screen layout font",
  ["16-ui-ux.md", "29-mobile-only-android.md"],
  ["42-interaction-system-interactables.md", "46-map-navigation-fast-travel-quest-tracking.md", "51-icon-making-game-ui.md"],
  ["roles/09-ui-ux.md"]),
 ("Icons / glyphs / skill icons / launcher icon",
  "icon icons glyph skill icon status icon item icon launcher app icon adaptive icon atlas inkscape symbol marker",
  ["51-icon-making-game-ui.md"],
  ["16-ui-ux.md", "30-art-direction-bible.md", "49-skills-and-skill-trees.md"],
  ["roles/09-ui-ux.md"]),
 ("Audio / music / SFX / soundtrack / sound",
  "audio music sfx soundtrack sound song ambience voice buses loudness",
  ["14-audio-music.md"],
  ["15-vfx.md", "29-mobile-only-android.md"],
  ["roles/10-audio.md"]),
 ("VFX / particles / shaders effects",
  "vfx particles effects glow bloom emissive halo trails shader effect",
  ["15-vfx.md", "24-shader-lighting-3d-iso.md"],
  ["25-animation-combat-feel.md", "08-mobile-performance-godot.md"],
  ["roles/04-gameplay-combat.md", "roles/06-prop-environment-art.md"]),
 ("Lighting / shader / day night / shadows / look",
  "lighting shader day night shadow sun lamp glow fog outline toon look renderer practical focal value pools interior region card",
  ["24-shader-lighting-3d-iso.md"],
  ["52-rendering-godot-mobile.md", "30-art-direction-bible.md", "28-engine-blazium-godot-deep.md", "08-mobile-performance-godot.md"],
  ["roles/06-prop-environment-art.md", "roles/12-performance-release.md"]),
 ("Rendering / renderer / Vulkan / resolution scale / MSAA / draw calls / overdraw / presets",
  "rendering renderer vulkan compatibility forward mobile resolution scale dynamic msaa smaa fxaa draw calls overdraw instancing multimesh culling lod hlod impostor backdrop card atlas trim vertex colour baked ao occlusion pooling streaming shader mask trick stack presets graphics settings bake-off profiling gpu frame pacing thermal",
  ["52-rendering-godot-mobile.md"],
  ["24-shader-lighting-3d-iso.md", "08-mobile-performance-godot.md", "28-engine-blazium-godot-deep.md", "29-mobile-only-android.md"],
  ["roles/12-performance-release.md", "roles/06-prop-environment-art.md"]),
 ("Art direction / concept art / style consistency / reference board",
  "art direction concept art concepting thumbnail silhouette variants turnaround model sheet callout selection handoff ai generation prompt reference board style consistency look visual identity colour law navy blue allowed chest core removal audit concept for 3d model easy to model orthographic front side back construction parts breakdown exploded material callouts blockout",
  ["30-art-direction-bible.md"],
  ["BOUNDARIES.md", "31-character-design.md", "04-pixel-textures-3d.md", "32-environment-storytelling.md"],
  ["roles/05-character-art.md", "roles/06-prop-environment-art.md"]),
 ("Isometric game design / iso view / pitch dimetric / arena readability",
  "isometric iso design pitch dimetric trimetric ortho orthographic camera angle arena readability height occlusion telegraph ground plane diorama",
  ["50-isometric-game-design.md"],
  ["01-godot-3d-isometric.md", "06-level-town-design.md", "43-interiors-roof-occlusion-transitions.md", "07-combat-design.md"],
  ["roles/02-design-roadmap.md", "roles/03-level-town-design.md", "roles/04-gameplay-combat.md"]),
 ("Camera / isometric view / movement / Godot 3D scene setup",
  "camera isometric iso ortho orthographic movement scene godot gridmap occlusion sorting hd-2d hd2d sprite3d animatedsprite3d billboard 2d sprite characters 3d world octopath",
  ["01-godot-3d-isometric.md", "50-isometric-game-design.md", "28-engine-blazium-godot-deep.md"],
  ["43-interiors-roof-occlusion-transitions.md", "29-mobile-only-android.md"],
  ["roles/04-gameplay-combat.md", "roles/12-performance-release.md"]),
 ("Engine choice / Unity vs Blazium / engine limits (146 first)",
  "engine blazium godot unity fork renderer vulkan compatibility version upgrade",
  ["146-unity-unity7.md", "28-engine-blazium-godot-deep.md"],
  ["22-tools-needed-3d-iso.md", "29-mobile-only-android.md"],
  ["roles/12-performance-release.md", "roles/01-coordinator-producer.md"]),
 ("Code / GDScript / architecture / bug fix / refactor",
  "code coding gdscript script bug fix refactor architecture signals autoload fsm testable",
  ["40-coding-gdscript-architecture-testing-optimization.md"],
  ["56-content-authoring-tools-data-design.md", "57-ci-headless-build-test-automation.md", "28-engine-blazium-godot-deep.md", "27-qa-playtest.md"],
  ["roles/04-gameplay-combat.md", "roles/11-test-qc.md"]),
 ("Performance / FPS / optimization / device / thermal / APK size",
  "performance fps optimization optimise optimize device thermal battery draw calls triangles profiling lag stutter mobile android",
  ["08-mobile-performance-godot.md", "29-mobile-only-android.md"],
  ["52-rendering-godot-mobile.md", "40-coding-gdscript-architecture-testing-optimization.md", "41-asset-pipeline-import-validation.md", "45-vegetation-nature-foliage-performance.md"],
  ["roles/12-performance-release.md"]),
 ("Save / load / streaming / sanctuary respawn",
  "save load streaming respawn sanctuary checkpoint slots migration persistence corruption corrupt recovery",
  ["20-save-streaming.md"],
  ["42-interaction-system-interactables.md", "21-world-design-open-world.md", "38-security-privacy.md"],
  ["roles/04-gameplay-combat.md", "roles/12-performance-release.md"]),
 ("Procedural generation / scatter / seeds / generated dressing",
  "procedural generation pcg scatter seed generated dressing poi random placement",
  ["26-procedural-generation.md"],
  ["21-world-design-open-world.md", "45-vegetation-nature-foliage-performance.md", "06-level-town-design.md"],
  ["roles/03-level-town-design.md"]),
 ("QA / testing / playtest / proof",
  "qa test testing playtest proof verify verification bug report device test",
  ["27-qa-playtest.md"],
  ["58-qc-quality-control.md", "40-coding-gdscript-architecture-testing-optimization.md"],
  ["roles/11-test-qc.md"]),
 ("QC / quality control / independent review / acceptance gate / verdict",
  "qc quality control independent review inspection acceptance gate verdict pass fail blocked defect triage severity escape golden bvt maker checker art qc art quality asset review look verdict gold standard calibration evidence pack",
  ["58-qc-quality-control.md"],
  ["27-qa-playtest.md", "41-asset-pipeline-import-validation.md", "30-art-direction-bible.md", "40-coding-gdscript-architecture-testing-optimization.md"],
  ["roles/11-test-qc.md"]),
 ("Game design / pillars / GDD / vertical slice / feature design",
  "game design pillars gdd vertical slice feature mechanic core loop design review arpg jrpg genre action rpg storytelling position promise",
  ["09-game-design-studio-process.md"],
  ["10-roadmap-studio-process.md", "07-combat-design.md", "33-tutorial-onboarding.md"],
  ["roles/02-design-roadmap.md", "roles/01-coordinator-producer.md"]),
 ("Roadmap / milestones / planning / estimation / scope cut",
  "roadmap milestone planning estimate estimation scope cut priority schedule gate chapter plan",
  ["10-roadmap-studio-process.md"],
  ["09-game-design-studio-process.md", "39-agents-parallel-work.md"],
  ["roles/02-design-roadmap.md", "roles/01-coordinator-producer.md"]),
 ("Team / agents in parallel / leading / spawning subagents",
  "team agents parallel subagents leading coordinator leads spawn tickets workflow studio org token tokens cost context brief lean budget expensive autonomous autonomy loop cycles checkpoint resume reserve simulated playtest bots self-play vibe vibecoding vibe-coding spike production promotion gate wip frozen senses harness decision packet precedence touch-map touchmap behavioural behavioral giantwaffle changelog playable turnaround not-run aging",
  ["39-agents-parallel-work.md"],
  ["09-game-design-studio-process.md", "10-roadmap-studio-process.md"],
  ["roles/14-team-making.md", "roles/16-agents-game-making.md", "roles/01-coordinator-producer.md"]),
 ("Puzzle / environmental puzzle / shard puzzle / hint",
  "puzzle puzzles environmental shard sever pressure plate brazier hint aha teach test twist mechanism switch",
  ["75-puzzle-design-shard-environment.md"],
  ["06-level-town-design.md","70-elyra-shard-forms-production.md","42-interaction-system-interactables.md","80-secrets-collectibles-discovery.md"],
  ["roles/03-level-town-design.md","roles/04-gameplay-combat.md"]),
 ("Status effects / elements / reactions / poise / stagger",
  "status effect effects elemental element reaction reactions poise stagger interrupt hyper armour armor burn bleed slow exposed buff debuff buildup",
  ["76-status-effects-elements-poise.md"],
  ["07-combat-design.md","48-game-balance.md","49-skills-and-skill-trees.md","15-vfx.md"],
  ["roles/04-gameplay-combat.md","roles/18-balance-designer.md"]),
 ("Targeting / soft lock / lock-on / aim assist / auto-aim",
  "targeting target soft lock lock-on aim assist auto-aim magnetism manual aim reticle haptics wrong target",
  ["77-targeting-soft-lock-aim.md"],
  ["07-combat-design.md","29-mobile-only-android.md","60-character-controller-physics-collision.md","42-interaction-system-interactables.md"],
  ["roles/04-gameplay-combat.md","roles/09-ui-ux.md"]),
 ("Cooking / food / meals / recipes / rest / inn",
  "cooking cook food meal meals recipe recipes hearth soup eat eating rest inn campfire buff alba",
  ["78-cooking-food-rest.md"],
  ["71-inventory-items-consumables-key-items.md","13-game-writing-story-dialogue-lore-quests.md","82-vendors-shops-services.md","72-weather-day-night-gameplay.md"],
  ["roles/02-design-roadmap.md","roles/04-gameplay-combat.md"]),
 ("Town restoration / rebuilding / repair projects / town state",
  "restoration rebuilding rebuild repair project projects town state well bridge market stall scaffolding mend mending",
  ["79-town-restoration-rebuilding.md"],
  ["47-ambient-npc-town-life-companion.md","69-modular-architecture-building-kit.md","13-game-writing-story-dialogue-lore-quests.md","82-vendors-shops-services.md"],
  ["roles/03-level-town-design.md","roles/02-design-roadmap.md"]),
 ("Secrets / collectibles / hidden areas / discovery rewards",
  "secret secrets collectible collectibles hidden discovery cache cracked wall vista reward exploration find",
  ["80-secrets-collectibles-discovery.md"],
  ["06-level-town-design.md","21-world-design-open-world.md","46-map-navigation-fast-travel-quest-tracking.md","75-puzzle-design-shard-environment.md"],
  ["roles/03-level-town-design.md","roles/02-design-roadmap.md"]),
 ("Factions / reputation / standing / church split / hostility",
  "faction factions reputation standing church selene hardliner loyalists hostile hostility deeds trust honoured",
  ["81-factions-reputation-standing.md"],
  ["59-lore-worldbuilding-canon-continuity.md","13-game-writing-story-dialogue-lore-quests.md","65-branching-consequence-endings.md","82-vendors-shops-services.md"],
  ["roles/13-docs-continuity.md","roles/02-design-roadmap.md"]),
 ("Vendor / shop / buy sell / services / trader / repairer",
  "vendor vendors shop shops buy sell buying selling trader merchant stall repairer inn service services stock price",
  ["82-vendors-shops-services.md"],
  ["19-economy-progression.md","71-inventory-items-consumables-key-items.md","16-ui-ux.md","81-factions-reputation-standing.md"],
  ["roles/02-design-roadmap.md","roles/09-ui-ux.md"]),
 ("Title screen / pause menu / settings / credits / save slots / front-end",
  "title screen pause menu settings credits save slots front-end frontend boot continue new game options flow",
  ["83-front-end-game-flow-screens.md"],
  ["16-ui-ux.md","20-save-streaming.md","52-rendering-godot-mobile.md","29-mobile-only-android.md"],
  ["roles/09-ui-ux.md","roles/12-performance-release.md"]),
 ("Dev tools / debug menu / cheats / test gym / console",
  "dev tools debug menu cheats cheat test gym gyms console overlay teleport spawn god mode tester build",
  ["84-dev-tools-debug-gyms.md"],
  ["57-ci-headless-build-test-automation.md","40-coding-gdscript-architecture-testing-optimization.md","27-qa-playtest.md","38-security-privacy.md"],
  ["roles/11-test-qc.md","roles/12-performance-release.md"]),

 ("Traversal / climbing / swimming / movement verbs / vault / wading",
  "traversal climbing climb swimming swim vault ladder wading ford ledge mount gliding movement verbs crossing",
  ["85-traversal-movement-verbs.md"],
  ["60-character-controller-physics-collision.md","06-level-town-design.md","21-world-design-open-world.md"],
  ["roles/03-level-town-design.md","roles/04-gameplay-combat.md"]),
 ("Wildlife / animals / birds / ecology / ambient creatures",
  "wildlife animal animals bird birds crow cat hen fish ecology ambient creature creatures",
  ["86-wildlife-ambient-animals.md"],
  ["61-enemy-creature-roster-design.md","47-ambient-npc-town-life-companion.md","45-vegetation-nature-foliage-performance.md"],
  ["roles/03-level-town-design.md","roles/13-docs-continuity.md"]),
 ("Dynamic events / ambush / world events / event director",
  "dynamic event events ambush ambushes world event director traveller caravan random encounter",
  ["87-dynamic-world-events.md"],
  ["07-combat-design.md","61-enemy-creature-roster-design.md","21-world-design-open-world.md"],
  ["roles/04-gameplay-combat.md","roles/03-level-town-design.md"]),
 ("Minigames / challenge trials / boss rush / fishing",
  "minigame minigames challenge trial trials boss rush fishing arena rematch score",
  ["88-minigames-challenge-trials.md"],
  ["07-combat-design.md","18-boss-design.md","80-secrets-collectibles-discovery.md"],
  ["roles/02-design-roadmap.md","roles/04-gameplay-combat.md"]),
 ("Festivals / market day / calendar events / celebration",
  "festival festivals market day calendar celebration feast holiday town event annual",
  ["89-festivals-calendar-events.md"],
  ["72-weather-day-night-gameplay.md","47-ambient-npc-town-life-companion.md","79-town-restoration-rebuilding.md"],
  ["roles/13-docs-continuity.md","roles/03-level-town-design.md"]),

 ("Traps / hazards / environmental danger / spikes",
  "trap traps hazard hazards danger spikes pit collapse debris zone damage floor",
  ["90-traps-hazards-environmental-dangers.md"],
  ["07-combat-design.md","06-level-town-design.md","60-character-controller-physics-collision.md"],
  ["roles/03-level-town-design.md","roles/04-gameplay-combat.md"]),
 ("Breakables / destruction / physics props / smash crates",
  "breakable breakables destruction destructible smash crates pots physics props debris fracture",
  ["91-breakables-destruction-physics-props.md"],
  ["03-prop-modeling.md","60-character-controller-physics-collision.md","41-asset-pipeline-import-validation.md"],
  ["roles/03-level-town-design.md","roles/04-gameplay-combat.md"]),
 ("Death / respawn / failure / sanctuary return / retry",
  "death respawn failure recovery sanctuary return retry wake game over corpse",
  ["92-death-respawn-failure-recovery.md"],
  ["34-difficulty-balancing.md","20-save-streaming.md","46-map-navigation-fast-travel-quest-tracking.md"],
  ["roles/04-gameplay-combat.md","roles/02-design-roadmap.md"]),
 ("Crafting / alchemy / repair / recipes / poultice",
  "crafting craft alchemy repair recipes poultice tonic ingredients make items",
  ["93-crafting-alchemy-repair.md"],
  ["78-cooking-food-rest.md","71-inventory-items-consumables-key-items.md","82-vendors-shops-services.md"],
  ["roles/02-design-roadmap.md","roles/04-gameplay-combat.md"]),
 ("Replay / new game plus / chapter select / achievements",
  "replay new game plus ng+ chapter select achievements completion carry over",
  ["94-replay-new-game-plus-chapter-select.md"],
  ["65-branching-consequence-endings.md","62-chapter-arc-structure-pacing.md","83-front-end-game-flow-screens.md"],
  ["roles/02-design-roadmap.md","roles/13-docs-continuity.md"]),
 ("Sanctuary / shrine / safe point / cleanse ledger / respawn anchor",
  "sanctuary shrine safe point cleanse ledger activation activate activating resonance anchor services safety radius",
  ["95-sanctuary-system-services.md"],
  ["92-death-respawn-failure-recovery.md","46-map-navigation-fast-travel-quest-tracking.md","78-cooking-food-rest.md","21-world-design-open-world.md"],
  ["roles/03-level-town-design.md","roles/02-design-roadmap.md"]),
 ("Healing / recovery / heal sources / consumable model / low HP",
  "healing heal recovery consumable potion low hp restore health sources cadence flask draught charge charges refill alba",
  ["96-healing-recovery-loop.md"],
  ["48-game-balance.md","71-inventory-items-consumables-key-items.md","78-cooking-food-rest.md","92-death-respawn-failure-recovery.md"],
  ["roles/04-gameplay-combat.md","roles/18-balance-designer.md"]),
 ("Locked door / key / sealed gate / shortcut / barred door",
  "locked door key sealed gate shortcut barred unlock gating mechanism",
  ["97-locks-keys-doors-shortcuts.md"],
  ["21-world-design-open-world.md","71-inventory-items-consumables-key-items.md","42-interaction-system-interactables.md","80-secrets-collectibles-discovery.md"],
  ["roles/03-level-town-design.md","roles/04-gameplay-combat.md"]),
 ("Quest objective types / protect / defend / escort / objective failure",
  "objective objectives protect defend escort survive objective failure retry quest type",
  ["98-quest-objective-types-failure.md"],
  ["13-game-writing-story-dialogue-lore-quests.md","66-narrative-systems-integration.md","87-dynamic-world-events.md","92-death-respawn-failure-recovery.md"],
  ["roles/04-gameplay-combat.md","roles/13-docs-continuity.md"]),
 ("Surface / ground material response / footsteps / splash / dust / friction",
  "surface material response footstep footsteps splash dust rustle friction ground tag",
  ["99-surface-material-response.md"],
  ["53-terrain-ground-roads-water.md","14-audio-music.md","15-vfx.md","45-vegetation-nature-foliage-performance.md"],
  ["roles/03-level-town-design.md","roles/10-audio.md"]),
 ("Projectiles / ranged attacks / area attacks / zones / rings",
  "projectile projectiles ranged area attack zone ring lobbed shot homing",
  ["100-projectiles-area-attacks.md"],
  ["07-combat-design.md","60-character-controller-physics-collision.md","15-vfx.md","77-targeting-soft-lock-aim.md"],
  ["roles/04-gameplay-combat.md"]),
 ("Drops / loot / pickups / reward delivery / anti-farm",
  "drop drops loot pickup pickups reward rewards magnet anti farm table",
  ["101-drops-pickups-reward-delivery.md"],
  ["19-economy-progression.md","71-inventory-items-consumables-key-items.md","91-breakables-destruction-physics-props.md","80-secrets-collectibles-discovery.md"],
  ["roles/04-gameplay-combat.md","roles/18-balance-designer.md"]),
 ("Sky / horizon / fog / atmosphere / backdrop",
  "sky skybox horizon fog atmosphere backdrop clouds vista background",
  ["102-sky-horizon-atmosphere.md"],
  ["24-shader-lighting-3d-iso.md","72-weather-day-night-gameplay.md","21-world-design-open-world.md","52-rendering-godot-mobile.md"],
  ["roles/03-level-town-design.md"]),
 ("Encounter spawning / aggro / leash / reset / waves",
  "encounter spawning spawn aggro leash reset waves dormant alert lifecycle",
  ["103-encounter-spawning-aggro-reset.md"],
  ["17-enemy-ai.md","07-combat-design.md","87-dynamic-world-events.md","95-sanctuary-system-services.md"],
  ["roles/04-gameplay-combat.md"]),
 ("Fault recovery / crash / corrupt save / safe fallback / stuck",
  "fault recovery crash corrupt corrupted corruption save fix fallback stuck watchdog error safe state",
  ["104-fault-recovery-safe-fallback.md"],
  ["20-save-streaming.md","27-qa-playtest.md","83-front-end-game-flow-screens.md","84-dev-tools-debug-gyms.md"],
  ["roles/13-docs-continuity.md"]),
 ("Screen transitions / loading screen / chapter card / fade",
  "transition transitions loading screen chapter card fade dissolve travel presentation",
  ["105-screen-transitions-loading-presentation.md"],
  ["83-front-end-game-flow-screens.md", "20-save-streaming.md", "55-cutscene-dialogue-staging.md"],
  ["roles/09-ui-ux.md"]),
 ("Floating combat text / damage numbers / combo readout",
  "floating combat text damage numbers combo popup heal numbers status popup",
  ["106-floating-combat-feedback.md"],
  ["07-combat-design.md", "15-vfx.md", "16-ui-ux.md"],
  ["roles/04-gameplay-combat.md", "roles/09-ui-ux.md"]),
 ("Map discovery / fog of war / revealed areas",
  "map discovery fog war revealed areas landmark discovery marker memory unexplored",
  ["107-map-discovery-fog-of-war.md"],
  ["46-map-navigation-fast-travel-quest-tracking.md", "21-world-design-open-world.md", "80-secrets-collectibles-discovery.md"],
  ["roles/03-level-town-design.md", "roles/09-ui-ux.md"]),
 ("Celestial cycle / eclipse / moon phase / stars",
  "celestial eclipse moon phase stars constellations night sky omen",
  ["108-celestial-cycle-eclipse-moon-stars.md"],
  ["102-sky-horizon-atmosphere.md", "72-weather-day-night-gameplay.md", "24-shader-lighting-3d-iso.md"],
  ["roles/03-level-town-design.md"]),
 ("Audio spaces / reverb zones / audio occlusion / ambience",
  "audio spaces reverb occlusion ambience layers interior exterior sound zones",
  ["109-audio-spaces-reverb-occlusion.md"],
  ["14-audio-music.md", "43-interiors-roof-occlusion-transitions.md", "99-surface-material-response.md"],
  ["roles/10-audio.md"]),
 ("Enemy variants / elite modifiers / rare enemies",
  "enemy variants elite modifiers rare treatment palette swap variant",
  ["110-enemy-variants-elite-modifiers.md"],
  ["61-enemy-creature-roster-design.md", "17-enemy-ai.md", "48-game-balance.md", "103-encounter-spawning-aggro-reset.md"],
  ["roles/04-gameplay-combat.md"]),
 ("Navmesh / pathfinding authoring / stuck NPC",
  "navmesh pathfinding bake clearance off mesh links stuck recovery navigation mesh",
  ["111-navmesh-pathfinding-authoring.md"],
  ["17-enemy-ai.md", "60-character-controller-physics-collision.md", "53-terrain-ground-roads-water.md"],
  ["roles/03-level-town-design.md", "roles/04-gameplay-combat.md"]),
 ("Visual regression / golden captures / screenshot diff",
  "visual regression golden captures screenshot diff re baseline approved screenshots",
  ["112-visual-regression-golden-captures.md"],
  ["27-qa-playtest.md", "52-rendering-godot-mobile.md", "58-qc-quality-control.md"],
  ["roles/11-test-qc.md"]),
 ("Memory / shader compile stutter / hitch / residency",
  "memory shader compile stutter hitch residency resident vram evict eviction pipeline cache warm up allocation pooling",
  ["113-memory-shader-compile-stutter.md"],
  ["08-mobile-performance-godot.md", "52-rendering-godot-mobile.md", "20-save-streaming.md"],
  ["roles/12-performance-release.md"]),
 ("Content lint / data validation / broken references",
  "content lint data validation schema broken reference dead flag quest dialogue validation",
  ["114-content-lint-data-validation.md"],
  ["56-content-authoring-tools-data-design.md", "66-narrative-systems-integration.md", "40-coding-gdscript-architecture-testing-optimization.md"],
  ["roles/13-docs-continuity.md", "roles/11-test-qc.md"]),
 ("Update staggering / tick budgets / time slicing",
  "update staggering tick budget time slicing budgeted update tick rate distance ring ambient update",
  ["115-update-staggering-tick-budgets.md"],
  ["08-mobile-performance-godot.md", "17-enemy-ai.md", "47-ambient-npc-town-life-companion.md"],
  ["roles/12-performance-release.md"]),
 ("Event bus / decoupled messaging / signals spaghetti",
  "event bus decoupled messaging message queue signals catalogue ordering subscribe unsubscribe",
  ["116-event-bus-decoupled-messaging.md"],
  ["40-coding-gdscript-architecture-testing-optimization.md", "66-narrative-systems-integration.md"],
  ["roles/04-gameplay-combat.md"]),
 ("Spatial partitioning / broadphase / proximity query",
  "spatial partitioning broadphase spatial hash grid proximity query nearest what's near",
  ["117-spatial-partitioning-query-layer.md"],
  ["08-mobile-performance-godot.md", "77-targeting-soft-lock-aim.md", "42-interaction-system-interactables.md"],
  ["roles/12-performance-release.md"]),
 ("Pooling / allocation discipline / object pool",
  "pooling object pool allocation discipline warm up reset contract zero alloc pooled",
  ["118-pooling-allocation-discipline.md"],
  ["15-vfx.md", "113-memory-shader-compile-stutter.md", "40-coding-gdscript-architecture-testing-optimization.md"],
  ["roles/12-performance-release.md", "roles/04-gameplay-combat.md"]),
 ("Deterministic fixed tick / input replay / golden replay",
  "deterministic fixed tick timestep input replay golden replay seed reproduce simulation",
  ["119-deterministic-fixed-tick-replay.md"],
  ["27-qa-playtest.md", "57-ci-headless-build-test-automation.md", "40-coding-gdscript-architecture-testing-optimization.md"],
  ["roles/11-test-qc.md", "roles/12-performance-release.md"]),
 ("Historical HD-2D sprite cast contract / Elyra NPC enemy sprite spec / 256x384 8-dir cast",
  "elyra sprite sprites npc enemy cast contract spec specification 256x384 8-dir eight direction 16-dir hd-2d hd2d detailed cast sheet atlas shard layer damage state stage overlay dmg identity robotic black cloth gloves gold trim hands portrait keyframe approval idle",
  ["121-hd2d-sprite-cast-contract.md"],
  ["120-ai-2d-sprite-cleanup-consistency.md","31-character-design.md","04-pixel-textures-3d.md","05-rig-animation.md"],
  ["roles/05-character-art.md", "roles/08-rig-animation.md"]),
 ("Historical Make HD-2D character sprite / sprite-cast production (02) / AI 2D sprite cleanup / consistency / Unfaker (Track B only)",
  "make hd-2d hd2d character sprite sprites 256x384 eight-direction 8-dir ai cleanup clean generated consistency unfaker unfake palette-lock alpha-cleanup identity-drift direction-consistency batch naming rejection fake-pixel grid-snap despill matte",
  ["120-ai-2d-sprite-cleanup-consistency.md", "02-blender-character.md"],
  ["121-hd2d-sprite-cast-contract.md","tools/unfaker.md","04-pixel-textures-3d.md","31-character-design.md","41-asset-pipeline-import-validation.md","30-art-direction-bible.md"],
  ["roles/05-character-art.md","roles/06-prop-environment-art.md"]),
 ("Token cost / lean briefs / context budget / cheaper agents",
  "token tokens cost context brief lean budget expensive optimize optimisation optimization fork cache compaction handoff return size",
  ["74-token-economy-lean-briefs.md"],
  ["39-agents-parallel-work.md", "44-how-to-research-game-dev.md"],
  ["roles/01-coordinator-producer.md", "roles/14-team-making.md"]),
 ("Research a topic / find guides / benchmark games",
  "research guides benchmark reference games study learn investigate compare options playbook making write playbook authoring template lifecycle prune fresh executor",
  ["44-how-to-research-game-dev.md"],
  ["roles/17-playbook-scout.md"],
  ["roles/17-playbook-scout.md"]),
 ("Missing playbook? / playbook hygiene: summary cards, README index, finder routes, role coverage",
  "missing playbook gap scout useful research next knowledge hygiene summary card cards index readme router finder route routes coverage matrix usability header headers counts reconcile overlap duplicate",
  ["roles/17-playbook-scout.md", "44-how-to-research-game-dev.md"],
  ["BOUNDARIES.md", "README.md", "roles/README.md"],
  ["roles/17-playbook-scout.md"]),
 ("Tools: what to install / free tools / addons",
  "tools install addon plugin software free blender krita material maker pipeline tool sculta tiled pixfix spright spritefusion spriteterrain laigter libresprite unfaker",
  ["22-tools-needed-3d-iso.md"],
  ["41-asset-pipeline-import-validation.md", "38-security-privacy.md"],
  ["roles/12-performance-release.md", "roles/17-playbook-scout.md"]),
 ("Release / Google Play / APK AAB / store listing / testers",
  "release google play apk aab store listing testers publish signing rollout",
  ["35-release-google-play.md", "29-mobile-only-android.md"],
  ["38-security-privacy.md", "27-qa-playtest.md"],
  ["roles/12-performance-release.md"]),
 ("Playtester feedback triage / patch notes (topic 36 cut 2026-12-28)",
  "community feedback playtesters discord patch notes testers triage",
  ["27-qa-playtest.md"],
  ["35-release-google-play.md"],
  ["roles/11-test-qc.md", "roles/13-docs-continuity.md"]),
 ("Git LFS / large files / LFS pointers / asset storage in git",
  "git-lfs lfs large file files pointer pointers smudge clean filter asset storage",
  ["tools/git-lfs.md", "37-version-control-backup.md"],
  ["38-security-privacy.md", "41-asset-pipeline-import-validation.md"],
  ["roles/12-performance-release.md"]),
 ("Accessibility baseline / text scale / reduce flash shake / touch zone size / telegraph shape",
  "accessibility a11y text scale font size reduce flash shake screenshake touch zone target size colourblind colorblind contrast readable telegraph shape",
  ["16-ui-ux.md"],
  ["29-mobile-only-android.md", "07-combat-design.md", "83-front-end-game-flow-screens.md"],
  ["roles/09-ui-ux.md"]),
 ("Version control / Git / backup / GitHub",
  "git github version control backup restore lfs branch mirror",
  ["37-version-control-backup.md"],
  ["38-security-privacy.md"],
  ["roles/12-performance-release.md", "roles/13-docs-continuity.md"]),
 ("Security / privacy / secrets / keystore / permissions",
  "security privacy secrets keystore permissions sdk analytics privacy policy",
  ["38-security-privacy.md"],
  ["23-analytics-telemetry.md", "35-release-google-play.md"],
  ["roles/12-performance-release.md"]),
 ("Analytics / telemetry / metrics",
  "analytics telemetry metrics events funnel tracking data",
  ["23-analytics-telemetry.md"],
  ["38-security-privacy.md", "27-qa-playtest.md"],
  ["roles/11-test-qc.md", "roles/12-performance-release.md"]),
 ("Tool: Blender + addons (commands, gotchas)",
  "blender sculta material maker bpy headless addon rigify polyquilt texeltools mio3 ucupaint paws bakery",
  ["tools/blender.md", "tools/blender-addons.md"],
  ["12-blender-3d-modeling-deep.md", "03-prop-modeling.md"],
  ["roles/06-prop-environment-art.md"]),
 ("Tool: audio/video CLI (ffmpeg jsfxr rfxgen)",
  "lmms audacity sox jsfxr ffmpeg render stem loop loudness encode capture",
  ["tools/ffmpeg.md", "14-audio-music.md"],
  ["tools/jsfxr.md", "tools/ktx-rfxgen-ci-linters.md"],
  ["roles/10-audio.md"]),
 ("Tool: gitleaks secret scan / credential leak audit before push",
  "gitleaks secret scan credential leak leaked redacted report pre-push mirror push allowlist baseline",
  ["tools/gitleaks.md"],
  ["38-security-privacy.md", "37-version-control-backup.md", "35-release-google-play.md"],
  ["roles/12-performance-release.md"]),
 ("Tool: engine/device/release CLI (Blazium scrcpy adb uv inklecate)",
  "blazium scrcpy adb uv inklecate android toolchain keystore aab apk device install",
  ["tools/blazium.md", "tools/android-toolchain.md"],
  ["tools/gitleaks.md", "tools/scrcpy-adb.md", "tools/uv.md", "tools/inklecate.md", "35-release-google-play.md"],
  ["roles/12-performance-release.md"]),
 ("Tool: HD-2D sprite tools + texture/icon/optimize CLI (Unfaker LibreSprite Krita Inkscape gltfpack gltf-transform oxipng astcenc pil fonttools spritepacker imagemagick gdtoolkit)",
  "libresprite laigter unfaker krita inkscape gltfpack gltf-transform oxipng pngquant astcenc pil pillow fonttools svgo shellcheck gdtoolkit gdlint ruff lefthook pixfix tiled spright spritefusion spriteterrain sprite-terrain pixellight pixelorama",
  ["tools/unfaker.md"],
  ["tools/libresprite.md", "tools/gltfpack.md", "tools/gltf-transform.md", "tools/krita.md", "tools/inkscape.md", "tools/oxipng-pngquant.md", "tools/astcenc.md", "tools/pil-fonttools.md", "tools/spritepacker.md", "tools/imagemagick.md", "tools/gdtoolkit.md", "tools/ripgrep-node-python.md", "tools/ktx-rfxgen-ci-linters.md", "41-asset-pipeline-import-validation.md"],
  ["roles/12-performance-release.md", "roles/06-prop-environment-art.md"]),
 ("Terrain / ground / roads / paths / cliffs / water / river / water physics",
  "terrain ground road roads path paths cliff cliffs elevation height slope aspect landform erosion drainage valley ridge saddle terrace talus biome ecotone water river ford bridge splat vertex colour color diorama chunk navmesh buoyancy floating current wading splash waterfall depth swim swimming physics",
  ["53-terrain-ground-roads-water.md"],
  ["06-level-town-design.md", "45-vegetation-nature-foliage-performance.md", "26-procedural-generation.md", "50-isometric-game-design.md", "85-traversal-movement-verbs.md", "60-character-controller-physics-collision.md"],
  ["roles/03-level-town-design.md", "roles/06-prop-environment-art.md"]),
 ("Paint / texture a model by hand, Ucupaint, bake AO, trim sheet",
  "paint painting hand painted ucupaint paws bakery bake ao trim sheet atlas cluster grime edge wear krita wall house texture craft",
  ["54-hand-painted-pixel-texture-production.md"],
  ["04-pixel-textures-3d.md", "30-art-direction-bible.md", "41-asset-pipeline-import-validation.md"],
  ["roles/06-prop-environment-art.md"]),
 ("Cutscene / cinematic / dialogue staging / scene blocking / skip",
  "cutscene cinematic staging dialogue scene blocking marks letterbox skip replay setpiece boss intro director talk scene",
  ["55-cutscene-dialogue-staging.md"],
  ["13-game-writing-story-dialogue-lore-quests.md", "42-interaction-system-interactables.md", "16-ui-ux.md", "47-ambient-npc-town-life-companion.md"],
  ["roles/13-docs-continuity.md", "roles/09-ui-ux.md"]),
 ("Content data / schemas / stable IDs / authoring tools / addon integration",
  "content authoring data schema schemas validation stable ids tres json csv tables encounters quests poi routines editor tooling addon integration dialogue manager state charts protonscatter beehave",
  ["56-content-authoring-tools-data-design.md"],
  ["40-coding-gdscript-architecture-testing-optimization.md", "48-game-balance.md", "41-asset-pipeline-import-validation.md"],
  ["roles/02-design-roadmap.md", "roles/11-test-qc.md"]),
 ("CI / verify pipeline / headless build / test automation",
  "ci verify pipeline headless build automation autowork lint gdlint lefthook apk debug build test automation report sabotage",
  ["57-ci-headless-build-test-automation.md"],
  ["40-coding-gdscript-architecture-testing-optimization.md", "27-qa-playtest.md", "58-qc-quality-control.md", "41-asset-pipeline-import-validation.md"],
  ["roles/11-test-qc.md", "roles/12-performance-release.md"]),
 ("Modular building kit / house pieces / sockets / street variants / culture architecture",
  "modular kit building house wall roof door window socket grid recipe merge bake street variant culture architecture briarford buildings",
  ["69-modular-architecture-building-kit.md"],
  ["03-prop-modeling.md", "43-interiors-roof-occlusion-transitions.md", "41-asset-pipeline-import-validation.md", "06-level-town-design.md"],
  ["roles/06-prop-environment-art.md", "roles/03-level-town-design.md"]),
 ("Elyra weapon forms / Dual crystal daggers (Sword/Scythe + 12-shard paused)",
  "shard shards form forms assemble assembly orbit dual blades sword scythe ultimate presentation choreography count transformation transform formchange switch staging",
  ["70-elyra-shard-forms-production.md"],
  ["07-combat-design.md", "25-animation-combat-feel.md", "15-vfx.md", "48-game-balance.md"],
  ["roles/04-gameplay-combat.md", "roles/08-rig-animation.md"]),
 ("Inventory / items / consumables / key items / healing item / satchel",
  "inventory item items consumable consumables key quest lore keepsake satchel pickup loot healing potion ration food carry flask draught charge charges refill",
  ["71-inventory-items-consumables-key-items.md"],
  ["19-economy-progression.md", "42-interaction-system-interactables.md", "16-ui-ux.md", "48-game-balance.md"],
  ["roles/04-gameplay-combat.md", "roles/09-ui-ux.md"]),
 ("Weather / rain / fog / day night clock / phases / sanctuary rest time",
  "weather rain fog storm day night clock phase phases dawn dusk rest time npc schedule wet",
  ["72-weather-day-night-gameplay.md"],
  ["24-shader-lighting-3d-iso.md", "47-ambient-npc-town-life-companion.md", "15-vfx.md", "53-terrain-ground-roads-water.md"],
  ["roles/03-level-town-design.md", "roles/06-prop-environment-art.md"]),
 ("Corruption system / stages / cleanse sever absorb / purple spread",
  "corruption corrupted cleanse cleansing sever absorb spread stage stages purple blight entity overwritten consumed trace touched",
  ["73-corruption-system-design-production.md"],
  ["59-lore-worldbuilding-canon-continuity.md", "45-vegetation-nature-foliage-performance.md", "61-enemy-creature-roster-design.md", "30-art-direction-bible.md"],
  ["roles/04-gameplay-combat.md", "roles/13-docs-continuity.md"]),
 ("Dialogue portraits / expression faces / bust art / speaker face",
  "portrait portraits expression expressions face faces bust speaker dialogue art pixel painted render",
  ["67-dialogue-portraits-expression-art.md"],
  ["31-character-design.md", "13-game-writing-story-dialogue-lore-quests.md", "55-cutscene-dialogue-staging.md", "16-ui-ux.md"],
  ["roles/09-ui-ux.md", "roles/05-character-art.md"]),
 ("Post-launch chapter update / content patch / save compatibility / asset delivery",
  "post launch chapter update patch content delivery asset pack pck save compatibility migration returning player hotfix rollback",
  ["68-post-launch-chapter-content-update-pipeline.md"],
  ["35-release-google-play.md", "20-save-streaming.md", "57-ci-headless-build-test-automation.md", "10-roadmap-studio-process.md"],
  ["roles/12-performance-release.md", "roles/11-test-qc.md"]),
 ("Chapter / arc structure / pacing / hooks / cliffhanger / chapter load",
  "chapter arc structure pacing hook hooks cliffhanger act midpoint load balance recap reentry ending hook tantalise",
  ["62-chapter-arc-structure-pacing.md"],
  ["13-game-writing-story-dialogue-lore-quests.md", "59-lore-worldbuilding-canon-continuity.md", "55-cutscene-dialogue-staging.md"],
  ["roles/13-docs-continuity.md", "roles/02-design-roadmap.md"]),
 ("Character arcs / antagonist / villain presence / companion arc / grief",
  "character arc arcs antagonist villain entity gods companion mentor sister grief death epilogue closure ritual ordinary scenes",
  ["63-character-arcs-antagonist-design.md"],
  ["13-game-writing-story-dialogue-lore-quests.md", "59-lore-worldbuilding-canon-continuity.md", "18-boss-design.md", "47-ambient-npc-town-life-companion.md"],
  ["roles/13-docs-continuity.md", "roles/02-design-roadmap.md"]),
 ("Scene writing craft / subtext / dialogue lines / silence / emotional beats",
  "scene writing craft subtext dialogue lines silence beats grief comedy exposition voice editing taps boxes phone dialogue",
  ["64-scene-writing-craft-dialogue.md"],
  ["13-game-writing-story-dialogue-lore-quests.md", "55-cutscene-dialogue-staging.md", "59-lore-worldbuilding-canon-continuity.md"],
  ["roles/13-docs-continuity.md"]),
 ("Branching / choices consequence / payoff ledger / endings / epilogue",
  "branching branch choices consequence consequences payoff ledger endings ending epilogue fake choice refusal new game plus replay",
  ["65-branching-consequence-endings.md"],
  ["13-game-writing-story-dialogue-lore-quests.md", "59-lore-worldbuilding-canon-continuity.md", "20-save-streaming.md", "56-content-authoring-tools-data-design.md"],
  ["roles/13-docs-continuity.md", "roles/02-design-roadmap.md"]),
 ("Narrative systems / story flags / state matrix / reachability / order protection",
  "narrative systems flags flag state matrix reachability validator order protection early visit journal witness bark selector integrator dialogue walk",
  ["66-narrative-systems-integration.md"],
  ["13-game-writing-story-dialogue-lore-quests.md", "56-content-authoring-tools-data-design.md", "42-interaction-system-interactables.md", "46-map-navigation-fast-travel-quest-tracking.md"],
  ["roles/13-docs-continuity.md", "roles/11-test-qc.md"]),
 ("Tool: oxipng / pngquant PNG optimisation",
  "oxipng pngquant png optimisation optimization compress lossless lossy palette quantize image size shrink",
  ["tools/oxipng-pngquant.md"],
  ["41-asset-pipeline-import-validation.md", "tools/imagemagick.md"],
  ["roles/12-performance-release.md"]),
 ("Tool: gdtoolkit gdlint gdformat GDScript lint format",
  "gdtoolkit gdlint gdformat gdparse gdradon lint format gdscript style",
  ["tools/gdtoolkit.md"],
  ["40-coding-gdscript-architecture-testing-optimization.md", "57-ci-headless-build-test-automation.md"],
  ["roles/11-test-qc.md", "roles/04-gameplay-combat.md"]),
 ("Tool: Tiled map editor greybox reference",
  "tiled tile map editor tmx greybox reference isometric map export",
  ["tools/tiled.md"],
  ["06-level-town-design.md", "01-godot-3d-isometric.md"],
  ["roles/03-level-town-design.md"]),
 ("Tool: Android export templates / build-tools / APK export proof",
  "android export template templates build-tools sdk licences licenses apk export gradle aab signing apksigner aapt2 zipalign",
  ["tools/android-toolchain.md", "tools/blazium.md"],
  ["35-release-google-play.md", "29-mobile-only-android.md", "57-ci-headless-build-test-automation.md"],
  ["roles/12-performance-release.md"]),
 ("Tool: inklecate Ink dialogue compiler (NOT INSTALLED)",
  "inklecate ink dialogue compiler compile story script",
  ["tools/inklecate.md"],
  ["13-game-writing-story-dialogue-lore-quests.md", "56-content-authoring-tools-data-design.md"],
  ["roles/13-docs-continuity.md", "roles/12-performance-release.md"]),
 ("Tool: jsfxr retro SFX synth (NOT INSTALLED; rfxgen installed)",
  "jsfxr sfxr retro sfx synth generate sound effect preset rfxgen",
  ["tools/jsfxr.md", "tools/ktx-rfxgen-ci-linters.md"],
  ["14-audio-music.md", "tools/ffmpeg.md"],
  ["roles/10-audio.md"]),
 ("Tool: uv / uvx Python runner (NOT INSTALLED)",
  "uv uvx python runner venv virtualenv packages pip",
  ["tools/uv.md"],
  ["tools/ripgrep-node-python.md", "57-ci-headless-build-test-automation.md"],
  ["roles/12-performance-release.md"]),
 ("Studio operations: operating contract / tickets / ledger / digest / gates / counts sync (studio/OPERATING-CONTRACT.md)",
  "studio operations ops operating contract ticket tickets ledger digest gate gates status current roadmap sync counts validator validate studio workflow cycle coordinator producer",
  ["39-agents-parallel-work.md", "10-roadmap-studio-process.md"],
  ["09-game-design-studio-process.md", "58-qc-quality-control.md", "44-how-to-research-game-dev.md"],
  ["roles/01-coordinator-producer.md", "roles/13-docs-continuity.md"]),
 ("Sprite validator: validate sprite PNG conformance (tools/studio/sprite_validator.py)",
  "sprite validator validate validation conformance png cell alpha feet pivot colour check blue core direction completeness shard count",
  ["121-hd2d-sprite-cast-contract.md", "120-ai-2d-sprite-cleanup-consistency.md"],
  ["02-blender-character.md", "41-asset-pipeline-import-validation.md", "tools/spritepacker.md"],
  ["roles/05-character-art.md", "roles/08-rig-animation.md", "roles/11-test-qc.md"]),
 ("Portrait dialogue expression production / expression atlas blink",
  "portrait portraits dialogue expression expressions face bust blink atlas manifest speaker",
  ["122-portrait-dialogue-expression-production.md"],
  ["67-dialogue-portraits-expression-art.md","16-ui-ux.md","64-scene-writing-craft-dialogue.md"],
  ["roles/05-character-art.md","roles/09-ui-ux.md"]),
 ("Weapon layer production / Dual crystal daggers layer z-order",
  "weapon shard shards crystal layer assembly dual sword scythe dawnbrand z-order anchor trail idle grip held floating",
  ["123-weapon-shard-layer-production.md"],
  ["70-elyra-shard-forms-production.md","121-hd2d-sprite-cast-contract.md","15-vfx.md"],
  ["roles/05-character-art.md","roles/04-gameplay-combat.md"]),
 ("Total size budget 12GB / download installed size allocation play packs",
  "size budget 12gb 12 gb download installed allocation play asset pack growth aab",
  ["124-total-size-budget-12gb.md"],
  ["68-post-launch-chapter-content-update-pipeline.md","41-asset-pipeline-import-validation.md","29-mobile-only-android.md"],
  ["roles/12-performance-release.md"]),
 ("Chapter estimation ETA / forecast velocity remaining work",
  "chapter estimation estimate eta forecast velocity remaining schedule range confidence",
  ["125-chapter-estimation-eta.md"],
  ["62-chapter-arc-structure-pacing.md","68-post-launch-chapter-content-update-pipeline.md"],
  ["roles/01-coordinator-producer.md"]),
 ("Art agent review protocol / maker conformance look verdict packet",
  "art review agent visual defect contact sheet look verdict conformance packet critique keyframe approval blocker note severity waiver escalation tier",
  ["126-art-agent-review-protocol.md"],
  ["31-character-design.md","120-ai-2d-sprite-cleanup-consistency.md","121-hd2d-sprite-cast-contract.md"],
  ["roles/05-character-art.md"]),
 ("Sprite sheet making Pixelorama / pxo export atlas packing",
  "sprite sheet spritesheet pixelorama pxo export atlas packing frames tags sheet making",
  ["127-sprite-sheet-making-pixelorama.md"],
  ["tools/pixelorama.md","121-hd2d-sprite-cast-contract.md","120-ai-2d-sprite-cleanup-consistency.md"],
  ["roles/05-character-art.md","roles/08-rig-animation.md"]),
 ("Historical HD-2D fit integration proof / sprite in town scale lighting sorting",
  "hd-2d fit integration proof sprite town scale lighting shadow sorting grounding capture",
  ["128-hd2d-fit-integration-proof.md"],
  ["121-hd2d-sprite-cast-contract.md","04-pixel-textures-3d.md","06-level-town-design.md"],
  ["roles/05-character-art.md","roles/06-prop-environment-art.md"]),
 ("Studio knowledge / handoff files / asset SHA manifest / portable skills / context knowledge processes index",
  "studio knowledge handoff handoffs file files asset assets sha sha256 manifest manifests portable skill skills context processes process index mr mak checksum hash continuity successor",
  ["129-studio-knowledge-handoffs-portable-skills.md"],
  ["39-agents-parallel-work.md","74-token-economy-lean-briefs.md","41-asset-pipeline-import-validation.md","44-how-to-research-game-dev.md"],
  ["roles/13-docs-continuity.md","roles/17-playbook-scout.md","roles/01-coordinator-producer.md"]),
 ("Video watch / frame sampling motion playtest device video review",
  "video watch frame sampling motion playtest device recording ffmpeg contact sheet timestamp review",
  ["130-video-watch.md"],
  ["05-rig-animation.md","25-animation-combat-feel.md","112-visual-regression-golden-captures.md","126-art-agent-review-protocol.md"],
  ["roles/08-rig-animation.md","roles/11-test-qc.md"]),
 ("Image reference ledger / prompts model choice accepted rejected references",
  "image reference ledger prompt prompts model choice seed accepted rejected faithful edit provenance",
  ["131-image-reference-ledger.md"],
  ["31-character-design.md","120-ai-2d-sprite-cleanup-consistency.md","129-studio-knowledge-handoffs-portable-skills.md"],
  ["roles/05-character-art.md","roles/13-docs-continuity.md"]),
 ("Workspace authoring / roadmap cards hourly on-the-hour pretty card update report format",
  "workspace authoring roadmap card cards hourly on the hour pretty card update report format stale editable space",
  ["132-workspace-authoring.md"],
  ["10-roadmap-studio-process.md","74-token-economy-lean-briefs.md","125-chapter-estimation-eta.md","129-studio-knowledge-handoffs-portable-skills.md"],
  ["roles/01-coordinator-producer.md","roles/13-docs-continuity.md"]),
 ("Historical HD-2D production routing / 2D cast vs 3D town billboard decision",
  "hd-2d production routing route decision 2d cast 3d town props billboard hybrid concept mesh",
  ["133-hd2d-production-routing.md"],
  ["01-godot-3d-isometric.md","121-hd2d-sprite-cast-contract.md","123-weapon-shard-layer-production.md"],
  ["roles/05-character-art.md","roles/06-prop-environment-art.md"]),
 ("Materials bake checklist / high low bake UV channels glTF town props",
  "materials bake checklist high low uv channel padding ao normal roughness gltf export props",
  ["134-materials-bake-checklist.md"],
  ["04-pixel-textures-3d.md","12-blender-3d-modeling-deep.md","41-asset-pipeline-import-validation.md"],
  ["roles/06-prop-environment-art.md"]),
 ("Motion take ledger / walk attack hurt reference takes timing",
  "motion take ledger walk attack hurt reference takes timing frames animation accept reject",
  ["135-motion-take-ledger.md"],
  ["05-rig-animation.md","121-hd2d-sprite-cast-contract.md","123-weapon-shard-layer-production.md","130-video-watch.md"],
  ["roles/08-rig-animation.md","roles/05-character-art.md"]),
 ("Freshness single source truth / stale check sync CURRENT STATUS LEDGER BOUNDARIES",
  "freshness fresh stale check single source truth sync current status ledger boundaries re-read outdated",
  ["136-freshness-single-source-truth.md"],
  ["129-studio-knowledge-handoffs-portable-skills.md","39-agents-parallel-work.md","74-token-economy-lean-briefs.md","137-two-muse-studio.md"],
  ["roles/13-docs-continuity.md","roles/17-playbook-scout.md","roles/01-coordinator-producer.md"]),
 ("Two-Muse studio / lane split claim board cross-Muse handoff QC",
  "two muse muses two-muse multi-muse three muses more muses cross-muse claim board lane split integrator rotation maker qc assignment handoff pipeline parallel subagents each m2 code lane unity coding parallel branch worktree file ownership interface contracts onboarding future muse",
  ["137-two-muse-studio.md"],
  ["39-agents-parallel-work.md","136-freshness-single-source-truth.md","129-studio-knowledge-handoffs-portable-skills.md","58-qc-quality-control.md"],
  ["roles/01-coordinator-producer.md","roles/11-test-qc.md","roles/13-docs-continuity.md","roles/16-agents-game-making.md"]),

 ("Image-to-3D mesh / Tripo Meshy TRELLIS Sculta Blender generation cleanup rig",
  "image to 3d image-to-3d mesh tripo meshy trellis sculta rodin depth3d hi3d generation credits free download export glb cleanup retopo decimate rig elyra model",
  ["138-image-to-3d-mesh.md"],
  ["12-blender-3d-modeling-deep.md","05-rig-animation.md","41-asset-pipeline-import-validation.md","126-art-agent-review-protocol.md"],
  ["roles/05-character-art.md","roles/06-prop-environment-art.md","roles/08-rig-animation.md"]),

 ("Marmor workflow / Sculta fork props game_ready LOD collision textures",
  "marmor sculta props town pieces game_ready lod collision bake pbr materials halo dagger fast mesh",
  ["139-marmor-workflow.md"],
  ["138-image-to-3d-mesh.md","12-blender-3d-modeling-deep.md","41-asset-pipeline-import-validation.md","134-materials-bake-checklist.md"],
  ["roles/06-prop-environment-art.md","roles/05-character-art.md"]),

 ("Parallel 3D modelling / split parts vs single mesh lanes",
  "parallel 3d modelling modeling split parts separate meshes single mesh fused body skin joints lanes agents halo scarf weapons props assembly integrator",
  ["140-parallel-3d-modelling.md"],
  ["138-image-to-3d-mesh.md","139-marmor-workflow.md","39-agents-parallel-work.md","05-rig-animation.md"],
  ["roles/05-character-art.md","roles/06-prop-environment-art.md","roles/08-rig-animation.md"]),

 ("Texture making / UV paint bake atlas trim emissive CC0 sources",
  "texture textures uv unwrap painting paint bake ao normal atlas trim sheet palette emissive hand-painted anime toon pbr cc0 poly haven ambientcg texel density mipmap padding dilation",
  ["141-texture-making.md"],
  ["134-materials-bake-checklist.md","139-marmor-workflow.md","138-image-to-3d-mesh.md","12-blender-3d-modeling-deep.md"],
  ["roles/05-character-art.md","roles/06-prop-environment-art.md"]),

 ("Anime hair mesh / sculpted clumps cards curves bob fringe",
  "anime hair mesh sculpted clumps hair cards curves bob fringe side locks halo clearance scarf cowl blender retopo spring bones elyra white bob",
  ["142-anime-hair-mesh.md"],
  ["138-image-to-3d-mesh.md","140-parallel-3d-modelling.md","141-texture-making.md","12-blender-3d-modeling-deep.md"],
  ["roles/05-character-art.md","roles/08-rig-animation.md"]),

 ("Anime face mesh / proportions eye loops expressions shape keys",
  "anime face mesh head proportions eye sockets eyelids brows lashes nose mouth jaw cheeks topology loops retopo shape keys blendshapes blink visemes toon face shading elyra crimson eyes",
  ["143-anime-face-mesh.md"],
  ["138-image-to-3d-mesh.md","140-parallel-3d-modelling.md","141-texture-making.md","142-anime-hair-mesh.md","12-blender-3d-modeling-deep.md"],
  ["roles/05-character-art.md","roles/08-rig-animation.md"]),

 ("Character rigs bones / skeleton weights cloth hair chains retarget",
  "character rig rigs bones bone skeleton armature rigify weights weight painting skinning joints hierarchy bone naming bone count placement cloth hair chains spring bones jiggle scarf skirt secondary motion mixamo retarget bend test sockets elyra",
  ["144-character-rigs-bones.md"],
  ["138-image-to-3d-mesh.md","140-parallel-3d-modelling.md","141-texture-making.md","142-anime-hair-mesh.md","143-anime-face-mesh.md","05-rig-animation.md","12-blender-3d-modeling-deep.md"],
  ["roles/08-rig-animation.md","roles/05-character-art.md"]),
 ("3D animation clips / locomotion combat secondary root motion",
  "3d animation 3d-animation animation3d animate clips idle walk run dash combat attack hurt death locomotion root motion in-place foot skate loop blend space animationtree oneshot mixamo retarget secondary motion hair scarf skirt spring follow-through blazium import elyra",
  ["145-3d-animation.md"],
  ["144-character-rigs-bones.md","25-animation-combat-feel.md","07-combat-design.md","135-motion-take-ledger.md","12-blender-3d-modeling-deep.md"],
  ["roles/08-rig-animation.md","roles/05-character-art.md"]),
 ("Unity Unity7 / C# URP Addressables glTFast GLB Humanoid bridge guard MCP migration",
  "unity unity7 unity 7 unity6.7 6.7 lts beta coreclr urp universal render pipeline mobile isometric humanoid avatar mixamo vrm vroid univrm mtoon addressables content update android aab il2cpp arm64 mcp unity cli pipeline migration godot blazium migrate csharp c# gltfast glb import bridge get_state screenshot guard unity_guard engine_slot process cap cinemachine input system yarn dotween proof slice",
  ["146-unity-unity7.md"],
  ["144-character-rigs-bones.md","145-3d-animation.md","08-mobile-performance-godot.md","20-save-streaming.md","29-mobile-only-android.md"],
  ["roles/08-rig-animation.md","roles/05-character-art.md","roles/04-gameplay-combat.md","roles/11-test-qc.md"]),

 ("Concept art / character + world keyframes detailed anime NieR-adjacent consistency handoff",
  "concept art concept-art world concept place sheet keyframe key frame variants numbered options detailed anime nier adjacent vroid clean turnaround same sides sheet style lock look approval game size proof consistency review image generation prompt elyra concept environment concept briarford crater sanctuary gate remnant resonance landmark fog lighting atmosphere colour direction grey to colour handoff mesh texture m2 unity urp",
  ["147-concept-art.md"],
  ["30-art-direction-bible.md","31-character-design.md","126-art-agent-review-protocol.md","131-image-reference-ledger.md","138-image-to-3d-mesh.md","141-texture-making.md"],
  ["roles/05-character-art.md","roles/06-prop-environment-art.md"]),
 ("World planning / open isometric Ch1 spine soft gating landmarks streaming Unity grey rebuild",
  "world planning world plan open world isometric chapter 1 ch1 spine crater sanctuary gate remnant resonance briarford simple layout soft gating no borders landmarks streaming addressables cells grey rebuild unity map rebuild fresh assets kept quest npc enemy placement bubble graph route proof markers off",
  ["148-world-planning.md"],
  ["21-world-design-open-world.md","06-level-town-design.md","146-unity-unity7.md","20-save-streaming.md","147-concept-art.md"],
  ["roles/03-level-town-design.md","roles/02-design-roadmap.md"]),
 ("Rigged sprite character / fluid pixel top-down paper-doll parts Elyra locks",
  "rigged sprite character fluid pixel top-down topdown paper doll paper-doll cutout parts painted-under painted under bones spring bones cloak scarf halo directions 5 authored 8 played mirror symmetric complete halo gold trim purple lining centre panel elyra sprite rig unity 2d animation sprite skin spine dragonbones coa",
  ["149-rigged-sprite-character.md"],
  ["150-pretty-2d-environment-depth.md","151-fluid-combat-vfx.md","152-camera-sorting-performance-proof.md","147-concept-art.md","31-character-design.md"],
  ["roles/05-character-art.md","roles/08-rig-animation.md"]),

 ("Pretty 2D environment depth / painted ground scatter layered town no 3D buildings",
  "pretty environment 2d depth painted ground chunks autotile rule tile paths ribbons scatter flowers grass trees buildings props layered sprites roof fade canopy fog parallax foreground no 3d buildings painterly pixel fields town depth layers",
  ["150-pretty-2d-environment-depth.md"],
  ["149-rigged-sprite-character.md","152-camera-sorting-performance-proof.md","148-world-planning.md","06-level-town-design.md","45-vegetation-nature-foliage-performance.md"],
  ["roles/06-prop-environment-art.md","roles/03-level-town-design.md"]),

 ("Fluid combat VFX / slash arcs ground rings dash afterimages hit feel",
  "fluid combat vfx slash arcs ground rings telegraph ellipse dash afterimages ghosts particles shuriken hitstop screenshake hit flash smear overdraw readability red telegraph",
  ["151-fluid-combat-vfx.md"],
  ["149-rigged-sprite-character.md","152-camera-sorting-performance-proof.md","07-combat-design.md","25-animation-combat-feel.md","15-vfx.md"],
  ["roles/04-gameplay-combat.md","roles/06-prop-environment-art.md"]),

 ("Camera sorting performance proof gate / Route B 2.5D billboard Route A fallback POCO arena",
  "camera sorting performance proof gate route b 2.5d ground plane billboard route a pure 2d fallback three-quarter top-down y-sort depth write occlusion walk behind poco arena slice fps thermal draw calls overdraw migrate stay decision",
  ["152-camera-sorting-performance-proof.md"],
  ["149-rigged-sprite-character.md","150-pretty-2d-environment-depth.md","151-fluid-combat-vfx.md","146-unity-unity7.md","148-world-planning.md"],
  ["roles/12-performance-release.md","roles/04-gameplay-combat.md","roles/11-test-qc.md"]),
 ("Rig sprite part making / reference vs source parts selection alpha pivots painted-under",
  "part making make parts rig sprite parts reference vs source source parts modular pack fragments selection alpha cleanup dirty alpha pivots manifest painted-under painted under rounded joints joint discs directions consistency qc contact sheet rotation extremes game size",
  ["153-rig-sprite-part-making.md"],
  ["149-rigged-sprite-character.md","120-ai-2d-sprite-cleanup-consistency.md","126-art-agent-review-protocol.md","147-concept-art.md","152-camera-sorting-performance-proof.md"],
  ["roles/05-character-art.md","roles/08-rig-animation.md"]),

 ("Chibi pixel character / whole sprite sheet 8 directions animation consistency game size",
  "chibi pixel character sprite sheet spritesheet whole sprite no parts directions 8 dir eight directions front sides back idle run dash attack animation rows consistency transparent cells pivots baseline game size 150px proportions simplification cape scarf halo",
  ["154-chibi-pixel-character.md"],
  ["149-rigged-sprite-character.md","127-sprite-sheet-making-pixelorama.md","120-ai-2d-sprite-cleanup-consistency.md","151-fluid-combat-vfx.md","152-camera-sorting-performance-proof.md"],
  ["roles/05-character-art.md","roles/08-rig-animation.md"]),

]


# --- negative routing fences (2026-12-28 lock) ---------------------------
EXCLUDED = {  # accessibility is IN SCOPE baseline (2026-12-28, role 09)
    "localization", "localisation", "l10n", "i18n", "translate",
    "translation", "translator", "marketing", "monetization",
    "monetisation", "iap", "in app purchase", "in app purchases",
    "ads", "advertising", "adverts",
}
DEAD_SCOPE = {"desktop", "wasd", "keyboard", "gamepad", "ultrawide",
              "mouse", "mouse controls", "mouse support", "mouse input",
              "arrow keys", "trackpad", "pc port", "steam deck", "steam",
              "windows", "pc", "xbox controller", "ps5 controller",
              "playstation controller", "dualshock", "joycon",
              "controller support", "controller input",
              "ios", "iphone", "ipad"}
# Tools whose playbooks are historical records: NOT INSTALLED locally.
# Installed truth = BOUNDARIES.md Tool Status table (2026-12-28 verified):
# Blazium, Blender+addons/config, Git LFS, JDK17, Android SDK+adb,
# ImageMagick, gitleaks, Unfaker, Tiled, Python+Pillow/fontTools, ffmpeg,
# ripgrep, Node, ~/workspace/tools/bin (gdtoolkit, spritepacker, oxipng,
# pngquant, gltfpack, glTF-Transform, KTX/toktx, rfxgen, actionlint,
# shellcheck, pre-commit). Only the below remain NOT INSTALLED.
NOT_INSTALLED = {
    "sculta": "BOUNDARIES.md", "material maker": "BOUNDARIES.md",
    "material-maker": "BOUNDARIES.md", "krita": "tools/krita.md",
    "libresprite": "tools/libresprite.md", "inkscape": "tools/inkscape.md",
"pixfix": "tools/pixfix.md",
    "spritefusion": "BOUNDARIES.md",
    "laigter": "BOUNDARIES.md", "pixellight": "BOUNDARIES.md",
    "spriteterrain": "BOUNDARIES.md",
    "sprite terrain": "BOUNDARIES.md",
    "spright": "BOUNDARIES.md",
"astcenc": "tools/astcenc.md",
    "lmms": "BOUNDARIES.md", "audacity": "BOUNDARIES.md",
    "sox": "BOUNDARIES.md", "jsfxr": "tools/jsfxr.md",
    "inklecate": "tools/inklecate.md", "uv": "tools/uv.md",
"scrcpy": "tools/scrcpy-adb.md",
    "aseprite": "BOUNDARIES.md",
}
BANNED = ("pixel snapper", "pixel-snapper", "pixelsnapper",
          "spritefusion-pixel-snapper", "snapper")

def _singular(w):
    if len(w) > 4 and w.endswith("ies"):
        return w[:-3] + "y"          # enemies -> enemy
    if w.endswith("sses"):
        return w[:-2]                # bosses -> boss
    if re.search(r"(ches|shes|xes|zes)$", w):
        return w[:-2]
    if len(w) > 3 and w.endswith("s") and not w.endswith("ss"):
        return w[:-1]                # sprites -> sprite
    return w

def _norm(text):
    """Lowercase, punctuation to spaces, singularise each token."""
    return " ".join(_singular(t) for t in re.findall(r"[a-z0-9]+", text.lower()))

def _fence(query):
    """Return (kind, message) if the query hits a negative-routing fence."""
    q = " " + query.lower().replace("-", " ") + " "
    qn = " " + _norm(query) + " "
    if any(b.replace("-", " ") in q for b in BANNED):
        return ("banned",
                "⛔ FENCE — Pixel Snapper is BANNED by the user (2026-12-28). "
                "Do not install, build or run it, and do not route work to it.\n"
                "  Allowed alternative (Track B fake-pixel cleanup only): "
                "Unfaker — workflows/tools/unfaker.md + "
                "workflows/120-ai-2d-sprite-cleanup-consistency.md")
    # Removal/audit intent routes instead of fencing (purple-telegraph
    # fix work). Navy/blue use is NOT fenced: blue allowed (PB-D4,
    # 2026-12-28); navy-removal queries still route via the boosts
    # below with an informational warning (see _warnings).
    fix = _fix_intent(q)
    if (" purple " in qn or " violet " in qn) and " telegraph" in q and not fix:
        return ("violation",
                "⛔ FENCE — purple telegraphs are a violation (PB-D5): "
                "telegraphs are RED, shape+colour, never purple fill. "
                "Route the fix to workflows/07-combat-design.md + "
                "workflows/15-vfx.md (role 04/06). NOT routed as asked.")
    if " controller " in q and " character controller " not in q \
            and "controller support" not in q and "controller input" not in q:
        return ("excluded",
                "⛔ FENCE — dead scope: controller. Eclipsia is "
                "mobile-only Android (PB-D12): no gamepad/controller, "
                "desktop, WASD/keyboard or ultrawide work, and NOT routed "
                "to Playbook Scout. (Character-controller mechanics: "
                "workflows/60-character-controller-physics-collision.md.) "
                "Touch controls: workflows/29-mobile-only-android.md + "
                "workflows/16-ui-ux.md (role 09).")
    hit = sorted(t for t in EXCLUDED if f" {_singular(t)} " in qn)
    if hit:
        return ("excluded",
                f"⛔ FENCE — excluded topic(s): {', '.join(hit)}. Localization/"
                "translation, marketing and monetization (incl. IAP/ads) "
                "are excluded by the user: no "
                "dedicated research, no playbook, and NOT routed to Playbook "
                "Scout. Drop the topic or get explicit user go. "
                "(Accessibility is IN SCOPE baseline — owner role 09.)")
    dead = sorted(t for t in DEAD_SCOPE if f" {t} " in q)
    if dead:
        return ("excluded",
                f"⛔ FENCE — dead scope: {', '.join(dead)}. Eclipsia is "
                "mobile-only Android (PB-D12): no desktop, WASD/"
                "keyboard/mouse, gamepad, ultrawide or iOS work, and NOT routed to "
                "Playbook Scout. Touch controls: workflows/29-mobile-only-"
                "android.md + workflows/16-ui-ux.md (role 09).")
    return None

def _fix_intent(q):
    """Removal/audit/fix phrasing in a padded lowercase query."""
    return bool(re.search(
        r"\b(remov\w*|strip\w*|purg\w*|eliminat\w*|scrub\w*|banish\w*|"
        r"eras\w*|fix\w*|replac\w*|reject\w*|delet\w*|audit\w*|check\w*|"
        r"violation\w*|ban|banned|forbid\w*|never)\b|"
        r"\b(get rid of|rid of|no navy|no blue|without navy|without blue|"
        r"navy free|blue free)\b", q))

def _warnings(query):
    """Non-blocking warnings: query is routable but touches a lock."""
    q = " " + query.lower().replace("-", " ") + " "
    out = []
    if (" navy " in q or " blue " in q) and _fix_intent(q):
        out.append("⚠️ WARNING — blue/navy is allowed (PB-D4, "
                   "2026-12-28; Elyra's blue spine core is back-only, no chest core), so "
                   "removal is a palette choice, not lock compliance. "
                   "Routing to colour law (30); dark UI token stays "
                   "purple-black #14101C family by choice.")
    if (" purple " in q or " violet " in q) and " telegraph" in q:
        out.append("⚠️ WARNING — purple telegraphs violate PB-D5; "
                   "telegraphs are RED shape+colour. Routing the fix.")
    if (" blue " in q or " navy " in q) and " telegraph" in q:
        # Blue/navy is allowed generally (PB-D4) and never fenced, but
        # telegraph colour is still locked RED (PB-D5).
        out.append("⚠️ WARNING — blue/navy is allowed (PB-D4), but "
                   "telegraphs are RED shape+colour (PB-D5), never "
                   "blue/navy fill. Routing to combat/telegraph rules.")
    if (" purple " in q or " violet " in q) and (
            " crystal" in q or " shard" in q):
        out.append("⚠️ WARNING — Elyra's crystals/shards stay WHITE, "
                   "never purple (PB-D2/PB-D3); purple is corruption "
                   "+ scarf/lining (PB-D5). Routing the fix/check.")
    if "elyra" in q and (" 3d " in q or "3 d" in q or "model" in q
                         and "sprite" not in q):
        out.append("⚠️ NOTE — 3D Elyra is current direction (PB-D1 amended "
                   "2026-12-29): 3D detailed anime candidate, MC updates "
                   "hourly only, no weapon now, user look verdict final. "
                   "Routing to 146/138/142/143/144/145.")
    return out

# Graphics nouns that make "uv" the texture coordinate, not the
# Python runner (shared by _uv_is_graphics, the uv-runner intent
# boost, and the UV-graphics routing boost in score(); normalised
# queries singularise plurals, raw queries take the s?).
_UV_GRAPHICS_NOUN = (
    r"(?:map|mapping|layer|unwrap|unwrapping|bake|baking|"
    r"texture|texel|island|seam|stretch|stretching|coordinate|space|"
    r"editor|pack|packing|packer|channel|set)")

def _uv_is_graphics(query):
    """'UV' the texture coordinate (map/layer/unwrap/bake), not the
    uv Python tool — cycle 32: 'blender UV baking' must not warn
    that the uv runner is NOT INSTALLED. Explicit Python-tool
    phrasing (uvx, uv python/pip/run/..., install uv) wins, but a
    graphics noun right after uv wins over use/using phrasing:
    'use uv map' / 'using uv layers' / 'how to use uv unwrapping'
    are texture work, while bare 'use uv' is the runner."""
    q = " " + query.lower().replace("-", " ") + " "
    if re.search(r"\buvx\b|\buv (python|pip|run|sync|add|lock|venv|"
                 r"tool|init|version)\b|\binstall uv\b", q):
        return False
    if re.search(r"\b(?:use|using) uv " + _UV_GRAPHICS_NOUN + r"s?\b", q):
        return True
    if re.search(r"\b(?:using|use) uv\b", q):
        return False
    return bool(re.search(
        r"\buv " + _UV_GRAPHICS_NOUN + r"s?\b|"
        r"\b(blender|mesh|texture|texel|"
        r"bake|baking|unwrap|unwrapping)\b[^.]*\buv\b|"
        r"\buv\b[^.]*\b(blender|mesh|texture|texel|bake|baking|"
        r"unwrap|unwrapping)\b", q))

def _not_installed_notes(query):
    q = " " + query.lower().replace("-", " ") + " "
    notes = []
    seen_paths = set()
    for name, path in sorted(NOT_INSTALLED.items()):
        if name == "uv" and _uv_is_graphics(query):
            continue  # UV coordinates, not the uv Python runner
        if path in seen_paths:
            continue  # duplicate note for same file: print once
        # uvx is the uv runner's tool-invocation alias (e.g.
        # "uvx ruff"): it routes to tools/uv.md, so it must carry
        # the same NOT INSTALLED note as bare "uv".
        if f" {name.replace('-', ' ')} " in q or f" {name} " in q \
                or (name == "uv" and " uvx " in q):
            seen_paths.add(path)
            notes.append(
                f"⚠️ NOT INSTALLED (2026-12-28, BOUNDARIES Tool Status): "
                f"{name} is not on this machine and has no runnable "
                f"route here. See workflows/{path} (deleted per-tool "
                f"files point at BOUNDARIES.md) — do not run its "
                f"commands or assume its paths exist; reinstall only "
                f"via an approved ticket.")
    return notes

# MC-ready Elyra gate: must surface current 3D chain first —
# Make/fix Elyra (146/138/142/143), 126 review, 144 rigs,
# 145 animation, 146 Unity. Bare "ready" (release/boss/chapter
# ready) is not this intent: an MC/Elyra subject must sit next to it.
_MC_READY_RE = (
    r"\bmc ?ready\b|\bready mc\b|\bmcready\b|"
    r"\bmain character ready\b|\bready main character\b|"
    r"\belyra(?: \w+){0,3} (?:ready|readiness)\b|"
    r"\b(?:ready|readiness)(?: \w+){0,3} elyra\b")

# Intent boosts: (regex on normalised query, {route-label prefix: boost}).
# Keeps known golden/misrouted queries on their owning playbooks.
INTENT_BOOSTS = [
    # Fluid rigged sprite style (149, user 2026-12-29 100% style)
    # beats historical HD-2D sprite routes on explicit rigged/
    # paper-doll/fluid-pixel phrasing.
    (r"\b(part making|make parts|source parts|reference vs source|modular pack|rounded joints?)\b",
     {"Rig sprite part making": 90}),
    (r"\b(chibi|whole sprite|8 dir|eight directions?)\b",
     {"Chibi pixel character": 90}),
    (r"\b(rigged sprite|paper doll|fluid pixel|painted under)\b",
     {"Rigged sprite character": 80}),
    (r"\b(pretty environment|no 3d building)\b",
     {"Pretty 2D environment": 80}),
    (r"\b(slash arc|dash afterimage)\b",
     {"Fluid combat VFX": 80}),
    (r"\b(route b|route a fallback|billboard sorting)\b",
     {"Camera sorting performance": 80}),
    # 3D animation (145) beats the HD-2D rig/animation route (05)
    # when the query says 3D explicitly (2026-12-29 detailed anime).
    (r"\b3d animation\b", {"3D animation clips": 50}),
    # Descending boosts pin the five MC-ready routes in chain order
    # above the generic Elyra routes (Make / fix Elyra, environment
    # fit) that otherwise tie/win on the bare "elyra" keyword, and
    # give "mc ready" a route at all (it matched nothing before).
    (_MC_READY_RE,
     {"Make / fix Elyra": 110,
      "Art agent review protocol": 98,
      "Character rigs bones": 86,
      "3D animation clips": 74,
      "Unity Unity7": 62}),
    # Keyframe Approval is the Tier 1 look lock, not animation
    # keyframing (05): canonical contract 121 §0A first, review
    # protocol 126 (§3/packet) second, production steps 120 §1A
    # third. Requires an approval/lock/Elyra context so bare
    # "animation keyframe" / "keyframe principles" stay on 05.
    (r"\bkeyframe\b.*\b(approval|approve|approved|packet|replacement|"
     r"lock|locked|freeze|frozen|verdict|tier|elyra|idle)\b|"
     r"\b(approval|approve|approved|locked|lock|replacement|tier)\b"
     r".*\bkeyframe\b|\belyra\b.*\bkeyframe\b",
     {"Historical HD-2D sprite cast contract": 60,
      "Art agent review protocol": 52,
      "Historical Make HD-2D character sprite": 44}),
    # Idle B daggers: Idle B is the combat-ready stance, both
    # daggers held/gripped on the weapon layer (123 owns the
    # Idle-B exception; Idle A/C weapon hidden/empty, 0 floating
    # crystals in idle A/B/C) — not rig/animation idle (05) or
    # combat design (07). Bare "idle b" is the keyframe/ready
    # stance itself, so the 121 contract leads there; a dagger/
    # weapon/grip context flips 123 ahead (boosts sum).
    (r"\bidle b\b",
     {"Historical HD-2D sprite cast contract": 40,
      "Weapon layer production": 32,
      "Historical Make HD-2D character sprite": 24}),
    (r"\bidle [abc]\b.*\b(dagger|weapon|grip|held|floating|crystal)\b|"
     r"\b(dagger|weapon|grip|held|floating|crystal)\b.*\bidle [abc]\b|"
     r"\bidle\b.*\b(floating|crystal)\b|"
     r"\bfloating crystal\b.*\bidle\b|\bready stance\b",
     {"Weapon layer production": 60,
      "Historical HD-2D sprite cast contract": 20,
      "Historical Make HD-2D character sprite": 12}),
    # BLOCKER vs NOTE is the art-review severity pair (126 §5:
    # validator FAIL = BLOCKER, WARN = NOTE; 1 fix round, then
    # escalation, only the user waives a named BLOCKER) — not
    # patch notes (27). Bare "note"/"patch notes" stay on 27;
    # the pair or a severity/escalation/waiver context is required.
    (r"\bblocker\b.*\bnote\b|\bnote\b.*\bblocker\b|"
     r"\bblocker\b.*\b(severity|escalat\w*|waiv\w*|standing|zero|"
     r"tier|validator|fix round)\b|"
     r"\b(severity|escalat\w*|waiv\w*|standing|zero|tier|validator)\b"
     r".*\bblocker\b|"
     r"\bnote\b.*\bseverity\b|\bseverity\b.*\bnote\b|"
     r"\bvalidator warn\b.*\bnote\b|\bwarn\b.*\brecorded as note\b",
     {"Art agent review protocol": 60,
      "Historical HD-2D sprite cast contract": 44,
      "Historical Make HD-2D character sprite": 36}),
    # Tier 1/Tier 2 art conformance (126 §3–§5) in derivative/
    # done/review phrasing; sprite-validator tiers are excluded
    # by requiring an art-conformance context word.
    (r"\btier [12]\b.*\b(conformance|derivative|blocker|note|"
     r"keyframe|done|review)\b|"
     r"\b(conformance|derivative)\b.*\btier [12]\b",
     {"Art agent review protocol": 32,
      "Historical HD-2D sprite cast contract": 28,
      "Historical Make HD-2D character sprite": 20}),
    (r"\bsave\b.*\bcorrupt|\bcorrupt\w*\b.*\bsave\b",
     {"Fault recovery": 48, "Save / load": 40}),
    (r"\belyra\b.*\bsprite\b|\bsprite\b.*\belyra\b|\b(hd 2d|hd2d)\b.*\bsprite\b|\bsprite\b.*\b(hd 2d|hd2d)\b|\bcharacter sprite\b",
     {"Historical HD-2D sprite cast contract": 90, "Historical Make HD-2D character sprite": 80,
      "Rig / animate": 30, "Texture / material": 26}),
    # Cleanup/consistency intent beats the contract for the same sprite.
    (r"\bsprite\b.*\b(cleanup|clean|consistency|unfaker)\b|\b(cleanup|clean)\b.*\bsprite\b",
     {"Historical Make HD-2D character sprite": 48}),
    # Gloves are Elyra identity (PB-D3): contract + 31 look, not NPC/art.
    (r"\bglove",
     {"Historical HD-2D sprite cast contract": 36, "Make / fix Elyra": 30}),
    (r"\bgit lfs\b|\blfs\b", {"Git LFS": 40}),
    (r"\baccessibility\b|\ba11y\b", {"Accessibility baseline": 40}),
    (r"^weather\b|\bweather\b(?!.*\b(vfx|effect|particle))",
     {"Weather / rain": 24}),
    (r"^corruption$|\bcorruption system\b|\bcleanse\b.*\bcorruption\b",
     {"Corruption system": 24}),
    # Sanctuary (95) owns the system in any phrasing, not just bare/
    # system/service: activate/safety-radius/Ch1 sanctuary must not
    # land on save (20) or death (92) by tie-break. Specific intents
    # below still win: spacing=21, healing=96, respawn=92, save=20,
    # fast travel=46 and cooking=78 via their own boosts/scores.
    (r"\bsanctuary\b|\bsanctuaries\b",
     {"Sanctuary / shrine": 18}),
    (r"\bsanctuary\b.*\b(spacing|travel time|travel minutes|metres?|meters?)\b|\b(spacing|poi spacing)\b.*\bsanctuary\b|\bpoi spacing\b",
     {"World / regions": 30}),
    (r"\bheal\w*\b.*\bsanctuary\b|\bsanctuary\b.*\bheal\w*\b",
     {"Healing / recovery": 30}),
    (r"\bsanctuary\b.*\brespawn\b|\brespawn\b.*\bsanctuary\b",
     {"Death / respawn": 24}),
    (r"\b(save|checkpoint)\b.*\bsanctuary\b|\bsanctuary\b.*\b(save|checkpoint)\b",
     {"Save / load": 24}),
    (r"\btelegraph", {"Combat:": 40, "Accessibility baseline": 10}),
    (r"\banimat|\bwalk cycle\b|\bframe by frame\b",
     {"Rig / animate": 40}),
    (r"\boxipng\b|\bpngquant\b", {"Tool: oxipng": 60}),
    (r"\bgdtoolkit\b|\bgdlint\b|\bgdformat\b", {"Tool: gdtoolkit": 60}),
    (r"\btiled\b", {"Tool: Tiled": 60}),
    (r"\bandroid (export )?templates?\b|\bbuild tools\b|\bapk export\b",
     {"Tool: Android export": 60}),
    (r"\binklecate\b", {"Tool: inklecate": 60}),
    (r"\bjsfxr\b", {"Tool: jsfxr": 60}),
    # uv the Python runner only — leading "uv" + graphics words is
    # UV texture coordinates (uv map/layers/baking, cycle 32), but
    # bare "uv" alone is the tool name: boost it past the engine-CLI
    # route it otherwise ties 5-5 (and loses on ROUTES order). A
    # graphics noun after use/using uv ("use uv map", "using uv
    # layers") is texture work and must not boost the runner;
    # bare "use uv" (no graphics noun) still does.
    (r"^\s*uv\s*$|"
     r"^\s*uv (python|pip|run|sync|add|lock|venv|tool|init|version)\b|"
     r"\buvx\b|\binstall uv\b|"
     r"\b(?:using|use) uv\b(?!\s+" + _UV_GRAPHICS_NOUN + r"s?\b)",
     {"Tool: uv": 60}),
    (r"\bstudio (ops|operations|operating contract)\b|\boperating contract\b|\bticket\b.*\bledger\b",
     {"Studio operations": 60}),
    (r"\bsprite validator\b|\bvalidate sprite\b",
     {"Sprite validator": 60}),
    # Flask/draught: 96 owns healing sources/cadence, 71 the item,
    # 48 the cap/amount numbers (96 owner line).
    (r"\b(flask|draught)\b",
     {"Healing / recovery": 36, "Inventory / items": 24}),
    (r"\b(flask|draught|heal\w*)\b.*\b(tuning|amount|cap)\b|\btuning\b.*\b(flask|draught|heal\w*)\b",
     {"Game balance": 30}),
    # Fast-travel synonyms (46 owns sanctuary-to-sanctuary travel);
    # bare "teleport" stays dev-tools cheat scope, "teleport to" routes.
    (r"\bfast travel\b|\bquick travel\b|\bwarp\b|\bteleport to\b|\btravel quickly\b|\breturn\b.*\bquickly\b",
     {"Map / minimap": 36}),
    # Navy/blue colour queries (use allowed PB-D4; removal/audit still
    # routes): 30 owns colour law; UI context -> 16, sprite -> 121.
    (r"\b(navy|blue)\b",
     {"Art direction": 28, "Texture / material": 16}),
    (r"\b(navy|blue)\b.*\bui\b|\bui\b.*\b(navy|blue)\b",
     {"UI / HUD": 36}),
    (r"\b(navy|blue)\b.*\bsprite\b|\bsprite\b.*\b(navy|blue)\b",
     {"Sprite validator": 36, "Historical HD-2D sprite cast contract": 28}),
    # DMG<n> is Elyra's damage-stage namespace (121/31), not damage
    # numbers; numeric DMG (hit/formula/dps) is balance, displayed
    # damage numbers are floating combat text (106).
    (r"\bdmg[0-9]\b|\bdmg (stage|state|overlay|tier|glove\w*)\b|\bdamage (stage|state|overlay|tier)\b|\bdmg damage\b(?!.*\b(number|hit|formula|dps)\b)|^dmg$",
     {"Historical HD-2D sprite cast contract": 44, "Make / fix Elyra": 36}),
    (r"\b(damage|dmg) numbers?\b",
     {"Floating combat text": 36, "Game balance": 16}),
    (r"\bhow much dmg\b|\bdmg\b.*\b(hit|formula|dps)\b|\b(hit|formula|dps)\b.*\bdmg\b|\bdps\b",
     {"Game balance": 44, "Combat:": 24, "Floating combat text": 16}),
    # Residency is 113's contract even when phrased via streaming/assets;
    # "resident" needs a memory/texture/asset context (town residents!).
    (r"\bresidency\b|\bevict\w*\b|\bresident\b.*\b(memory|texture|asset|vram|stream\w*)\b|\b(memory|texture|asset|vram)\b.*\bresident\b",
     {"Memory / shader": 40}),
    # Playbook-meta work (cards/index/routes/coverage) is Scout hygiene,
    # not the in-game subjects those words also name (105 card, 66 matrix).
    (r"\bsummary cards?\b|\breadme index\b|\bindex (hygiene|counts?)\b|"
     r"\brole coverage\b|\bcoverage matrix\b|\bfinder routes?\b|"
     r"\brouter routes?\b|\bplaybook (hygiene|usability|index)\b",
     {"Missing playbook?": 48}),
    # Cooking verbs own 78; bare "recipe" stays shared with crafting 93.
    (r"\b(cooking|cook|hearth)\b",
     {"Cooking / food": 20}),
    # Ch1/town building kit is the modular kit (69) + prop craft (03),
    # not chapter-select (94) or NPC town life (47). Character/identity
    # kits are deliberately excluded (121/47 own those).
    (r"\b(chapter 1|chapter one|ch1|town|building|house|briarford|modular|architecture|street)\b.*\bkit\b|\bkit\b.*\b(town|building|house|briarford)\b",
     {"Modular building kit": 24, "Make a house": 8}),
    (r"\b(chapter 1|chapter one|ch1)\b.*\b(town|briarford|greybox)\b",
     {"Make a game map": 12}),
    # PB-D4/PB-D5 colour locks: 30 owns colour law, BOUNDARIES is the
    # lock source (in 30's ALSO). Bare D<n> is the studio LEDGER
    # namespace, never a playbook lock (BOUNDARIES namespace note).
    (r"\bpb d[45]\b",
     {"Art direction": 36, "Texture / material": 12}),
    (r"\bstudio ledger\b|\bledger (decision|queue|entry|d[0-9]+)\b",
     {"Studio operations": 40}),
    # Credential-secrets intent is gitleaks/38, never 80's in-game
    # secrets/collectibles ("secret scan" alone used to land on 80;
    # cycle 29: "secret committed git history" and "pre-commit staged
    # secret check" also landed on 80; cycle 30 seed 30: "leaked API
    # key"/"private key committed" landed on 97 locks/keys, "exposed
    # secret in repo"/"secret scanning" on 80, "token leak" on 74
    # token economy, "hardcoded password"/"betterleaks" unrouted;
    # cycle 31 seed 31: "secret in env file"/"env file committed"
    # landed on git-lfs, "service account json committed" on 82
    # vendors, "password in code"/"detect secrets in code" on 40,
    # "signing/ssh key leaked" + "check repo for leaked keys" on 97,
    # "check for secrets"/"secret detection" on 80, and
    # "gitleaksignore fingerprint" was unrouted).
    # Require a credential noun plus a scan/history/commit/leak
    # context (api/private/access key are credential nouns alone;
    # bare "key"/"secret key door" stays in-game 97) so in-game
    # secret/collectible queries ("hidden secret area") still
    # route to 80 and "token economy" still routes to 74.
    (r"\bgitleaks?\b|\bgitleaksignore\b|\bbetterleaks?\b|"
     r"\bsecret (scann?\w*|detection)\b|"
     r"\b(secret|credential|token|password) leak\w*\b|"
     r"\b(leaked|exposed|hardcoded|hard coded)\b.*"
     r"\b(secret|credential|token|password|api key|private key|access key|signing key|ssh key|key)\b|"
     r"\b(secret|credential|token|password|api key|private key|access key|signing key|ssh key)\b.*"
     r"\b(leaked|exposed)\b|"
     r"\b(api|private|access|signing|ssh) key\b|"
     r"\bservice account\b.*\b(json|key|credential|committed|secret|leak\w*)\b|"
     r"\b(scan\w*|detect\w*|audit\w*)\b.*\b(secret|credential)\b|"
     r"\bcheck\w* for (leaked |exposed )?secret\b|"
     r"\b(secret|credential)\b.*\b(scan\w*|detection)\b|"
     r"\b(secret|credential|token|password|keystore|api key|private key)\b.*"
     r"\b(committed|commit|git history|history|pre commit|staged|rotate|revoke|repo|repository|git|code|env)\b|"
     r"\b(pre commit|staged|committed|git history)\b.*"
     r"\b(secret|credential|token|password)\b|"
     r"\benv file\b.*\b(committed|commit|git|repo|secret|credential)\b|"
     r"\b(rotate|revoke)\b.*\b(secret|credential|token|password)\b",
     {"Tool: gitleaks": 60, "Security / privacy": 24}),
    # Role 02's own title phrasing ("design roadmap role/owner",
    # sampled cycle 31 seed 31) is roadmap/design ownership, not
    # pixel/texture "design" (04) — bare "design" inflates 04.
    (r"\bdesign roadmap\b|\broadmap (role|owner)\b|\brole 02\b",
     {"Roadmap / milestones": 48, "Game design": 24}),
    # Role 16's own title phrasing ("AI agents making games",
    # "agents game making orchestration") is 39/role-16 orchestration,
    # not research (44, "benchmark games") or map-making (06, "making").
    # Normalised: agents->agent, games->game.
    (r"\bagent\b.*\b(game making|making game|orchestrat\w*)\b|"
     r"\borchestrat\w*\b.*\bagent\b",
     {"Team / agents": 40}),
    # Cycle 37 (seed 37, 51 sampled): 51's own title phrasing
    # ("icon making game ui") landed on research 44 ("game" label)
    # + map 06 ("making"), icons route only tied 4th at 5. Icon
    # nouns are 51's subject in any phrasing; UI route second.
    (r"\bicons?\b|\bglyphs?\b",
     {"Icons / glyphs": 36, "UI / HUD": 12}),
    # Cycle 37 (seed 37, role 06 sampled): role 06's title phrasing
    # ("prop environment art") landed on 32 environment
    # storytelling (roles 03/13); prop route (role 06) must win.
    (r"\bprop environment art\b|\benvironment art (role|owner)\b|"
     r"\brole 06\b",
     {"Make a house": 36, "Environment fit": 12}),
]

def score(route, query):
    q = " " + _norm(query) + " "
    s = 0
    seen = set()
    for kw in route[1].split():
        # Normalise keywords like the query (hyphens, plurals) and dedupe:
        # repeated keywords must score once, not inflate rank.
        kw = _norm(kw)
        if kw and kw not in seen and f" {kw} " in q:
            seen.add(kw)
            s += 3
    label_words = set(_norm(route[0]).split())
    s += len(label_words & set(q.split())) * 2
    for pattern, boosts in INTENT_BOOSTS:
        if re.search(pattern, q.strip()):
            for prefix, boost in boosts.items():
                if route[0].startswith(prefix):
                    s += boost
    # UV-graphics intent ("how to use uv unwrapping", "uv stretching",
    # "uv packer"): the bare "uv" keyword alone scored the engine-CLI
    # route (label + keyword) and the uv-runner route above the
    # prop/texture routes, so texture-coordinate work top-routed to
    # Blazium/Android. Boost the 03/04/12 family (prop 03+12,
    # texture 04) equally so existing keyword scores still pick
    # between them. Keyed to _uv_is_graphics so routing and the
    # NOT INSTALLED note can never disagree: explicit Python-tool
    # phrasing (uv python/install uv/bare uv/uvx) is not graphics
    # and keeps tools/uv.md on top via its own boost above.
    if _uv_is_graphics(query) and route[0].startswith(
            ("Make a house", "Texture / material")):
        s += 24
    return s

def ranked_routes(query):
    """[(score, route)] best first; ties keep ROUTES order (deterministic)."""
    scored = [(score(r, query), i, r) for i, r in enumerate(ROUTES)]
    scored = [x for x in scored if x[0] > 0]
    scored.sort(key=lambda x: (-x[0], x[1]))
    return [(s, r) for s, _, r in scored]

def show(route):
    label, _, primary, also, roles = route
    primary = list(dict.fromkeys(primary))
    also = [f for f in dict.fromkeys(also) if f not in primary]
    roles = list(dict.fromkeys(roles))
    print(f"\n▶ {label}")
    print("  READ FIRST:")
    for f in primary: print(f"    workflows/{f}")
    if also:
        print("  ALSO:")
        for f in also: print(f"    workflows/{f}")
    if roles:
        print("  ROLE(S):")
        for f in roles: print(f"    workflows/{f}")
    print("  Then: name these in the ticket/brief; turn checklists into ticket items.")

def grep(term):
    fence = _fence(term)
    if fence and fence[0] != "violation":
        # banned/excluded/dead-scope terms return the fence only,
        print(fence[1])  # never command lines from historical mentions
        return 0
    if fence:  # colour violation: warn, then search so audits can find it
        print(fence[1])
        print("  (--grep audit mode: hits below are defects to fix)")
    term_l = term.lower(); hits = []; total = 0
    for p in sorted(ROOT.rglob("*.md")):
        if p.name in ("ROUTER.md",): continue
        for i, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
            low = line.lower()
            if ("snapper" in low or any(
                    b.replace("-", " ") in low.replace("-", " ")
                    for b in BANNED)) and not re.search(
                       r"banned|do not|never|not use|strike|delete", low):
                continue  # never surface Pixel Snapper command lines
            if term_l in low:
                total += 1
                if len(hits) < 40:
                    s = line.strip()
                    if len(s) > 160:
                        s = s[:160] + " …[line truncated]"
                    hits.append((p, i, s))
    if not hits:
        print(f"No hits for {term!r}"); return 1
    for p, i, line in hits:
        print(f"workflows/{p.relative_to(ROOT)}:{i}: {line}")
    if total > len(hits):
        print(f"… truncated: showing {len(hits)} of {total} hits "
              f"(narrow the --grep term to see the rest)")
    return 0

APPENDIX_MARKER = "## Studio operating contract"
DEFAULT_APPENDIX = (
    f"{APPENDIX_MARKER} (2026-12-28)\n\n"
    "Read `../studio/OPERATING-CONTRACT.md` before routing. This router "
    "selects specialist domain references; it does not define studio "
    "authority, lifecycle or approval rules. Finder targets are checked by "
    "`python3 tools/studio/validate_studio.py`.\n")

def render_router(existing=""):
    """ROUTER.md text generated from ROUTES, preserving any appendix
    (from APPENDIX_MARKER to EOF) already present in `existing`."""
    out = ["# Playbook Router — task → playbooks (read this FIRST)\n",
     "Before any Eclipsia task: find your task below, read **READ FIRST**,",
     "skim **ALSO**, name them + role(s) in the ticket/brief, turn checklists",
     "into ticket items. Faster: `python3 workflows/find_playbook.py \"<task>\"`",
     "Search inside playbooks: `python3 workflows/find_playbook.py --grep \"<term>\"`\n",
     "**Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order).**\n",
     "**Locked decisions + tool status: `BOUNDARIES.md` (single source,",
     "amended 2026-12-29). Fences: excluded topics (localization, marketing,",
     "monetization) and dead scope (desktop/WASD/keyboard/gamepad) are never",
     "routed — not even to Playbook Scout. Accessibility is IN SCOPE",
     "baseline (owner role 09). Pixel Snapper is BANNED (mention only as",
     "banned; Unfaker allowed). Blue/navy allowed (PB-D4; Elyra's blue spine core is back-only, no chest core); telegraphs are RED, never purple (PB-D5). **LEDGER D24–D28 (detail BOUNDARIES/LEDGER): idle 0 floating crystals; D25 locked Elyra refs (no ear units, purple scarf + lining <15%); no weapon now, daggers parked separate; 3 blue spine cores; no hard RAM cap (guides); no borders/open soft gating.** Historical sprite conformance only: `python3 tools/studio/sprite_validator.py <png-or-dir> --tier elyra`. Unity first: 146, Addressables before first build, glTFast GLB, Humanoid, bridge proof; M2 meshes only; MC hourly only.**\n",
     "No match? Playbook Scout",
     "(`roles/17-playbook-scout.md`) + `44-how-to-research-game-dev.md`.\n",
     "| If your task is… | Read first | Also | Role |",
     "|---|---|---|---|"]
    for label, _, primary, also, roles in ROUTES:
        fmt = lambda fs: "<br>".join(f"`{f}`" for f in fs) or "—"
        out.append(f"| {label} | {fmt(primary)} | {fmt(also)} | {fmt(roles)} |")
    out += ["", "_Generated by `find_playbook.py --write-router`; edit ROUTES there, not this file._"]
    appendix = DEFAULT_APPENDIX
    if existing and APPENDIX_MARKER in existing:
        appendix = existing[existing.index(APPENDIX_MARKER):].rstrip() + "\n"
    return "\n".join(out) + "\n\n" + appendix

def write_router():
    target = ROOT / "ROUTER.md"
    existing = target.read_text(encoding="utf-8") if target.is_file() else ""
    target.write_text(render_router(existing), encoding="utf-8")
    print(f"Wrote workflows/ROUTER.md ({len(ROUTES)} routes, appendix preserved)")
    return 0

def main(argv):
    args = argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__); return 0
    if args[0] == "--list":
        if len(args) > 1:
            print("usage: --list takes no arguments", file=sys.stderr); return 2
        for r in ROUTES: print("•", r[0])
        return 0
    if args[0] == "--grep":
        term = " ".join(args[1:]).strip()
        if not term:
            print('usage: find_playbook.py --grep "<term>"', file=sys.stderr)
            return 2
        return grep(term)
    if args[0] == "--write-router":
        if len(args) > 1:
            print("usage: --write-router takes no arguments", file=sys.stderr)
            return 2
        return write_router()
    if any(a.startswith("-") for a in args):
        print(f"unknown flag: {next(a for a in args if a.startswith('-'))}\n"
              "usage: find_playbook.py \"<task>\" | --grep \"<term>\" | "
              "--list | --write-router", file=sys.stderr)
        return 2
    query = " ".join(args).strip()
    if not query:
        print('usage: find_playbook.py "<task>" (empty query)', file=sys.stderr)
        return 2
    fence = _fence(query)
    if fence:
        print(fence[1]); return 0
    for note in _warnings(query) + _not_installed_notes(query):
        print(note)
    ranked = ranked_routes(query)
    if not ranked:
        print("No route matched. Try --grep, or Playbook Scout:")
        print("  workflows/roles/17-playbook-scout.md")
        print("  workflows/44-how-to-research-game-dev.md")
        print("\nClosest by content search:")
        grep(query.split()[0])
        return 1
    # MC-ready is a five-playbook gate chain (121/120/126/127/123):
    # show all five READ FIRST blocks, not just the usual top three,
    # so the whole chain surfaces in order in the CLI output too.
    shown = 5 if re.search(_MC_READY_RE, _norm(query)) else 3
    for s, r in ranked[:shown]: show(r)
    if len(ranked) > shown:
        print("\nOther possible routes:")
        for s, r in ranked[shown:shown + 5]: print("  •", r[0])
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
