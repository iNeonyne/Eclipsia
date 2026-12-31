# Research: what Chapter 1 needs / what we can do better (2026-12-31)

Owner order: "Keep researching what we need" + "Or what we can do better".
Base main `84d42d38429b7bafcc3695d339f278d9f515aeb0` (PR #45), verified remote-only, no open PRs at start.
Research **PASS** · Implementation **NOT RUN** · POCO/fresh-player/owner verdict **NOT RUN** · Candidate, not done. Money excluded, free/open/ours only.

## Top pushbacks (current worse → better)

1. **Map:** top-down-only planning → camera-aware validator. At 35°, a 5m ridge hides ~7.1m ground behind it (1.43×height); N/W doors are invisible, not "less readable".
2. **Character bake:** native single-sample render + mesh/texture anchors (Dead Cells ~50px copied to 128px) → 4× supersample majority-vote + 5 passes + anchor stamps. Route D 71/70 FAIL stands.
3. **Normal map plan broken:** Godot CanvasTexture cannot display on Sprite3D/billboard. Needs custom billboard shader, 4 lamp uniforms, 4-step light. Prototype before more Elyra rounds.
4. **Scene look order wrong:** pixel shader / more houses / orange fog → value tiers, ground layers, baked shadows, lamp data, sky+directional fog, fake tilt-shift last. Ground is 55-65% of frame = hero asset.
5. **Combat:** no soft lock-on + RED≥0.60s alone + 6 verbs/3 buttons ad-hoc → scored soft lock, shape+fill+audio telegraphs, explicit verb map, vitals fade to 25% never 0 in combat.

## A. Iso town layout readability
Adopt Eastward (adjust world so player never unintentionally obscured; roof/wall fade layers), Sea of Stars compact multitier legibility, HLD warm accents for doors/junctions. Reject CrossCode height ambiguity in town, Octopath gameplay DOF, Chained Echoes scale-without-life, cryptic navigation.
Validator gate before props (planner emits footprint, ridge height, door normal, route polylines+width, terrace, connectors, fade ID):
- V1 sample route segments every 0.25m, 0 inside footprint+0.45m. Node-only FAIL.
- V2 main corridor ≥2.4m, side ≥1.6m, junction disc r≥1.2m, door apron ≥1.6×1.6m clear.
- V3 A* 0.25m grid: ford→Market Green→Alba's Hearth + 100% doors, detour ratio ≤1.6.
- V4 0 enterable doors on hidden N/W facades; projected door ≥0.30× sprite height wide, ≥0.80× tall.
- V5 main route 0% occluded unless fade-registered; all walkable ≤5% occluded, all fade-mapped.
- V6 south-row: gap ≥1.43×ridge+1.0m OR fade roof+upper wall OR no route/door behind.
- V7 height ≤0.18m step or ≥0.75m terrace; stairs ≥1.4m main/1.0m side; riser value differs.
- V8 0 prop colliders in corridor/apron; canopy fade or underside >2.2m, player ≥70% visible.
- V9 route vs ground luminance Δ≥0.12 grayscale or continuous edge; junction marker within 3m.
- V10 fade alpha 0.18-0.30, 0.15-0.25s, ≤3 buildings, ≤6 draws, footprint outline retained. Verify Blazium transparency (Compatibility may ignore GeometryInstance3D.transparency).
Cost: validator 0.5-1d, metadata 0.5d, fade 1-2d, south-row replan 0.5d before props.
Sources: gamedeveloper.com Eastward insights; dsogaming/rpgamer/nichegamer CrossCode reviews; mobilesyrup Sea of Stars level design; nintendolife Chained Echoes; paintpoolstudio iso pipeline; gamecrew Godot wall-fade.

## B. 3D→pixel bake character
Anchor minimums final sprite: eyes 4×6px crimson+1px lash+highlight, 6px gap, mouth 4×1 or none; skin window ≥20×18px; halo camera-facing Ø44-48px, band 4px, gaps 5-7px, ≥3px air; cape tongues ≥9px base, ≥4px gaps, count=3 silhouette; cores 4×6px, spacing ≥4px, back-only count=3; scarf ≥10px band + tail ≥8px silhouette break; limbs ≥5px, hands ≥7×7px. Bake-model exaggeration: head 1.15×, hands 1.3×, halo 1.3×, scarf +30%, cape +20% as 3 separated fins.
Pipeline: 5 aligned passes (albedo flat, normal view-space, part-ID, depth, anchor points), render 4× (640 cell), majority-vote downsample (alpha ≥4/16, halo/cores ≥2/16), ramp shading normal·key 3 bands/material in 64 palette, anchor stamps (8 face templates, halo ring sprite, cores) clipped by part-ID, selective per-part outline + depth/part-ID internal breaks, steady-pixel hysteresis, flicker <2% idle gate, orphan pixels 0. Validator counts eyes/halo segments/tongues/cores/palette/baseline.
Normal/lamp: custom spatial shader on billboard quad, reconstruct world normal, ≤4 nearest lamps uniforms, light quantized 4 steps (0.55/0.75/0.90/1.05), outline mask rim, normals tilt-clamped ~35°, stamps flat forward.
Tools: Godot Pixel Renderer MIT = reference/comparator only (8-colour remap, Blazium NOT RUN); Pixettle GPL-3.0 = A/B comparator + steady-pixel idea, output usable, code stays out, Linux untested, no normals; Laigter reject for characters (true 3D normals better); paid converters reject.
Cost: prototype still ~0.5d, 8dir×8frame+flicker 1-2d, lamp shader 0.5d first/parallel.
Sources: Dead Cells 3D pipeline case studies; pixeli.pebbly.space readability; docs.blender.org passes; docs.godotengine.org CanvasTexture; github bukkbeek/GodotPixelRenderer; kettlefen.itch.io/pixettle; github azagaya/laigter; pixel-editor/neverknights outlines.

## C. Hybrid scene look (Mali fake-first)
Value tiers luminance: lamp core .95-1, sky horizon .78-.88, lit roof/path .55-.68, ground .38-.50, shadow face .24-.34, contact .14-.22 never black. Shadows slate-teal/plum, sun warm peach, lamps saturated amber small area, olive desat 15-25% darken 8-12%, orange <12% frame outside sky/lamps. Grayscale thumbnail gate.
Ground 3 scales: macro 8-16m ±5-7% value; meso authored mask paths/aprons/terraces/beds, edge irregularity .15-.35m, contact band .25-.5m; micro clustered per 10×10m: 25-45 tufts, 8-16 pebble/leaf, 4-8 flowers max, 70% near edges, cluster r .6-1.4m. Shader ≤3 samples, no triplanar/stochastic. Flat empty ground target 55-65%→<25%.
Shadows: baked contact AO .3-.7m 25-40% cool; fake long shadows 1.6-2.4×height opacity .22-.34→.05-.10 merged 1 draw/chunk; dynamic ellipse blob .55-.75× sprite width, opacity .28-.38, 1 instanced draw. Reject per-lamp shadow lights, default shadow map, large alpha-test foliage; transparent <15% screen, overdraw ≤1.3×.
Lamp pools as data {pos,height,radius,colour,intensity,seed,shape}: bake ground mask r2.2-3.5m street /1.4-2.2m window, core 35% radius, lift +18-30%; sprite tint ≤8 lamps or CPU, warm mix cap 25-40%; halo Ø.6-1m alpha .18-.35 flicker ±3%, 1 draw. Lamp reads with glow off; glow POCO A/B only.
Fog ortho: world diagonal+height, not camera depth. Centre 0-.05, mid .10-.18, far .25-.35 max, hollows +.05-.10, peach-lavender. Sky gradient 3 bands + 2 silhouette layers. Reject depth-texture/volumetric fog.
Tilt-shift: no blur first; vignette corners -12-18%, far fog/desat, centre lift +4-6%. Blur A/B only: sharp band 55-65% height, radius ≤2-3px1080p, HUD never.
Water: opaque, 3 value bands, baked shore foam .12-.30m, lamp streak 1.5-3m dashes, sparkle <2%, 1 draw ≤2 samples. Reject refraction/Gerstner/caustics.
Budget added ≤10-12 draws/chunk, no fullscreen pass, no real point lights/shadow map/depth texture. A/B sequence A value, B +ground, C +shadow/lamp, D +atmosphere.
Sources: designbycurio Crossy Road; gamedeveloper Eastward; seasidegamestudios hide tiling; gamedevsuperpowers anti-tiling; gamocean Townscaper; ferravex vertex AO; Unity-Planar-Shadows; threejsresources mobile shadows; Arm discards/HSR; furkan.baytekin fake lights; godot PR110077 mobile glow; HD-2D research notes; stylized water Godot devlogs.

## D. Touch action combat iso
Adopt CrossCode dash-cancel, HLD i-frames, Soul Knight assist softened, WuWa/PGR perfect-dodge slow + parry-on-ATK gold flash, Sekiro deflect spam decay, God of War aggression tokens + knockback bend, Genshin layout editor. Reject zero auto-aim, hard lock, Souls 200ms parry, Witch Time 5s, 7 buttons one thumb, double-tap/swipe verbs.
Soft lock: radius 3.2m cone ±35°, score angle60/distance30/telegraphing10, correction ≤35° over 80ms, lunge .6-1.0m stop .9m, stickiness .35s switch ≥20% better or flick >60°, shards homing ±25° 240°/s, knockback bend ≤18°.
Verb map: ATK tap combo queue1; ATK hold ≥280ms heavy; ATK on gold flash parry; DODGE tap stick/facing; USE combat Shard Dash-Strike after reward else greyed; USE out interact.
Frame data ms: combo1/2 90/70/180, combo3 130/90/300, heavy 220/110/420; dodge 400 total i-frames 30-280, cooldown150, steer ±20° first100; parry window240 perfect100 whiff350 spam -60ms floor120; buffer140; dodge cancels last35% recovery; priority dodge/parry>heavy>combo.
Telegraphs tiered: light 600-700/80-100/≥500, heavy 850-1000/130/≥650, AoE 1000-1300/170/≥800. Decal rim=exact hitbox, fill centre→rim time, dark outline+bright rim, cone/lane/circle shapes, gold diamond parryable vs red chevrons dodge-only, tracking stops 60% windup, peak hold 70-100ms, audio transient start, aggression tokens max1 Ch1 (2 later ≥500ms stagger).
Hitstop light35 combo3 55 heavy80 parry90 kill100, time_scale ~0.05 input/audio exempt; perfect dodge/parry enemies 0.35× 0.9-1.2s cooldown4s; shake2-4px1080p; haptic parry/heavy only.
Touch: floating joystick left45%×lower70%, base120-132dp nub52 deadzone.08 full42dp, screen-relative; buttons visual/hit ATK80/96 DODGE68/84 USE56/72dp gaps≥12 inset18-24, opacity55→85%, layout editor scale.85-1.25+mirror, dp never px.
HUD: vitals dark plate fade25% after4s fullHP out combat, 100% damage, never hide <30%HP; objective 6s; enemy plate locked/damaged combat only fade2s; centre60% clear max3 clusters.
Cost: frame-data+validator S, soft lock S-M, decal M, hitstop S, layout editor M, metrics tuning M fresh player. Biggest lever soft lock+buffer+dodge-cancel.
Sources: spottis CrossCode controls; kotaku HLD i-frames; keymap Genshin; bullethaven Soul Knight; primagames WuWa; SekiroNotes deflect; parryeverything; 5head telegraphs; particlefx AoE decals; sharik hitstop; ragequit touch controls; gamedesignerx input buffer; gamedesign HUD; gamedevsuperpowers God of War combat.

## Next proof owed (not owner asks)
A validator on Briarford plan; B 1-dir bake prototype + billboard lamp shader greybox; C Hybrid v2 A/B captures; D greybox whiff/parry/dodge metrics. All NOT RUN. Chapter 1 NOT READY, LOCKED 0/45, final art 0.
