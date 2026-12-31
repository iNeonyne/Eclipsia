# Pipeline Learning Log

Owner decision (2026-12-31): pipelines grow to fix mistakes and errors;
always update GitHub, do not leave lessons only in chat/memory.
Format: measured defect → root cause → fix step → validator/QC check.
Current decisions/lessons, not hard rules that block a better way.

## 2026-12-31 — Elyra concept generation drifts
- Defect: concept rounds 76/81, 78/66, 72/61; every-way lanes vector
  57/48, AI keys 54/58, 3D cleanup not viable. Proportions snap to
  ~2.7–2.9-head chibi or ~5.5-head adult vs 4-head target; halo/scarf/
  cape/blade-hand drift across views.
- Cause: generator has no shared landmark measurements across views.
- Fix: proportion guide first, signature anchors exaggerated, hybrid
  paint-over (generated rendering quality + grid discipline), adult face
  sheet with shared landmarks. Chibi trial: concept PASS 87/86 at ~3.9
  heads, but face looks weird and it is not sprite-ready.
- Check: measured heads/landmarks, halo air-gap + breaks, open-V back
  with 3 blue spine cores, blade hand per view, 128px read, independent
  QC at current bar before owner showing/build.

## 2026-12-31 — Concept→pixel conversion loses identity
- Defect: chibi pixel test best rd_mimic ext-outline 72/62 FAIL
  (Unfaker 63/58, Pixel Snapper 70/63). Face blank mask/red slit eyes,
  lavender hair reads near-black, halo closes into thin ellipse,
  scarf/cape/bodysuit merge, blade thin stick.
- Cause: conversion averages/quantizes colour clusters; features thinner
  than a cluster (face, halo breaks, trim) vanish; similar dark values
  merge; outline eats interior detail at 128px.
- Fix: concept simplification mandatory (hand-cleanup wording superseded by no-hand-drawn rule below; generated/script route);
  converter output is only a base. Repaint hair in lavender shades,
  redraw face (eyes with highlight, brows, mouth), rebuild halo bright
  gold with real breaks and air gap, widen blade, rim-light dark masses,
  hold hero colour budget.
- Check: face zoom, hair identity, halo breaks/gap, anchor read at
  128px, colour count, no fringe, independent QC. Converter alone never
  passes a character.

## 2026-12-31 — Tree: render tricks cannot fix silhouette
- Defect: in-engine tree 62/54 FAIL; render tricks improved to 68/63,
  still FAIL. Broccoli/blob canopy, pawn trunk, hidden branches,
  floating fruit, solid slab shadow, cold lamp, acid colours, repeated
  instances, unmerged draws.
- Cause: tricks (leaf cards, AO/outline, warm lamp pool, tint) decorated
  a bad base silhouette; geometry/scale/style-fit were wrong first.
- Fix: rebuild silhouette first — 5–7 irregular canopy clusters, visible
  forking branches, buried wide roots, dappled soft shadow — then apply
  render tricks, variants, MultiMesh/atlas merge. Judge in scene beside
  the character at 1080p, day/sunset/night, matching the Sunset Steps
  feel vision (own implementation).
- Check: character-in-scene scale, texel/palette discipline, warm lamp
  pool lighting subject, temporal wind/shadow proof, draw count,
  independent QC, POCO NOT RUN until device proof.

## 2026-12-31 — Stale centre docs mislead agents
- Defect: GITHUB-CENTER said collaborator branches/invite pending after
  owner chose option 2; TRUTH/CURRENT/HANDOFF bodies said Mue2 incl.
  Elyra after characters moved to Mue1. Mue2/Mue3 caught both by reading
  GitHub first.
- Cause: decision changed in chat, centre docs not updated same turn.
- Fix: always update GitHub when a decision changes; agents record base
  SHA and flag conflicts instead of working stale.
- Check: grep centre docs for superseded terms in the updating PR.

## 2026-12-31 — Netaart Sunset Steps sources checked, no hand-drawn
- Study: studio/research/netaart-sunset-steps-source-check.md. Licence
  verified at pinned commit: content CC BY 4.0, original src/tools code
  MIT, brand marks/third-party/hosted player excluded; retain notices
  and credit if ever adapted, no code copied in study.
- Techniques: analytic profile + quantized stairHeight (shared ground
  truth), concentric steps/parapets/bricks along treads, shader lamp
  pools + sunlight mask from world position with one cue uniform for
  panes+spill, aspect-preserving camera frame, shared geometry/
  materials, foreground/subject/background occlusion layers.
- Owner decision: no hand-drawn stuff; generated/3D/script/render so
  variants are parameter/seed/palette changes. Supersedes hand-cleanup
  fix for props/env; character cleanup needs generated/script route.
- Check: in-engine character-in-scene proof, orbit/zoom framing test,
  pool tint on sprite, draw/triangle count, independent QC, POCO NOT RUN.

## 2026-12-31 — PR15 merge + pipeline improvements (lane A)
- Defect: PR15 stale vs main (8f909f34, PR16/17/18 landed); CI validate
  FAIL pre-existing (missing tools/studio/validate_studio.py); Elyra branch
  QC doc said hand redraw, conflicting no-hand-drawn owner rule.
- Fix: PR15 updated onto main, validator PASS, exclusions clean, merged
  e26259c3. Elyra QC-fail docs merged as text only (no art final). Added
  concept-simplification stage, parametric kits, combat/quest/save/audio/UI
  stage map, POCO non-blocking rule, lean CI validator+test.
- Check: env validator PASS, studio validator + unittest PASS locally,
  exclusion scan clean, independent QC 85+85 still gates art lock/show.

## 2026-12-31 — Online workflow research cherry-picks
- Study: studio/research/workflow-online-research-2026-12-31.md
  (games/tools/skills, free only, base 8f909f34, nothing installed).
- Adopt gaps: per-map look preset + sprite readability floor,
  parametric style-kit JSON, billboard/camera envelope contract,
  fake tilt-shift before DOF/glow on Mali, data/height separation,
  irritant pruning, defect-to-rule learning loop with blind A/B.
- Tools: gdlint, actionlint, glTF-Validator, glTF-Transform inspect,
  oxipng, SpritePacker no-trim characters, Material Maker; trials
  Sprite Normals, ProtonScatter, godot-stagehand. Stock Godot CI
  images wrong for Blazium pin, borrow shape only.
- Skills: pixel-pass checks and tscn_check audit-first script-bearing,
  localization parked until EN+AR, game-ai/tilemap only if triggered.
  No whole packs, generic Godot skills duplicate blazium-*.
- Check: licence re-verify + pin at install, audit scripts, POCO proof
  for render/scatter/stagehand trials, independent QC.

## 2026-12-31 — Lanes B/C/D integration (base 23cd0db4)
- Detail: studio/LANES-BCD-2026-12-31.md (text only; B/C below QC85,
  no pictures/GLB/PNG in repo, candidates local).
- Lane D combat/quest/save/audio-UI logic merged, tests 29/29 guard
  PASS + audio/UI 31 checks PASS re-run on merged base. Lesson: frame
  data must be checked for reachability — guard startup 0.05 made
  perfect parry unreachable vs 0.70s telegraph; test caught it, 0.02.
- Defect: gdUnit guard false-failed a 29/29 run — relative `-rd`
  report dir resolves inside the project dir (`game3d/game3d/...`), so
  results.xml check missed. Fix: absolutize REPORT_DIR in guard script.
  Check: guard PASS with results.xml present, not summary alone.
- Lane B parametric kits self 72/70 FAIL: validator PASS (draws/tris/
  palette/floating/path) does not imply look PASS. Day palette washed,
  canopy blob, smoke/roof/pine/plot defects listed in LANES-BCD doc.
  Fix order: palette/contrast + canopy breakup first, then independent
  QC, then owner. Judge day AND sunset, character-in-scene scale.
- Lane C Elyra anchor FAIL (best pixel v2 76/68, 3D-at-128 58/52):
  conversion loses sub-2px identity (eyes/halo/fringe); anchor sheet
  measurements (eyes 6px, halo bar 3px segmented gaps ≥4px, bob hem,
  scarf band/clasp, 3 back cores) are the simplification spec for any
  next concept/redraw/3D rebuild. Conversion REJECTED as production;
  do not spend on 320-frame repair.
- Check: QC ≥85+85 + owner verdict still gate art lock/show; POCO NOT
  RUN not blocking docs/logic; Chapter 1 NOT READY, Slice NOT PASSED.

## 2026-12-31 — Concept/character pipe fine-tune
- Defect: concept drift + conversion face/halo loss (72/62), v2 83/81.
- Cause: painted concept converted directly; anchors below 128px survival size.
- Fix: anchor sheet -> simplification sheet -> simplify-check -> sprite-check
  gates in studio/tools/concept-character/; variants by script; route
  (2D/3D/hybrid) decided by 7-frame blind experiment, gates lexicographic.
- Check: tool tests 4/4; v2 simplify FAIL colours 4100; old sprite FAIL baseline 160!=144.
- Doc: studio/CONCEPT-CHARACTER-FINETUNE.md. POCO not blocking, NOT RUN.

## 2026-12-31 — Parametric Sunset tree (props/env kit method)
- Method: gen_kits seed/param/palette, merged-per-material GLB, no hand-drawn.
  Variants hero/broadleaf/autumn/blossom/pine/young; validator ALL PASS,
  palette 50/64, 21-22 draws/tree. In-engine hero 105 draws (was 647).
- IQC FAIL 69 visual / 66 style (day 71/68, sunset 69/66, night 73/70,
  variants 65/62) vs current bar 85+85. Candidate only, owner asked to see.
- Defects: faceted ball clusters + stud cubes, few straight branches, root
  disc skirt, no visible dapple, hard rectangular lamp pools, figures not
  tinted per state, sunset wash, slab horizon/foreground void.
- Fix next: 18-30 smaller clusters r0.35-0.60 overlap+sky gaps, recursive
  curved branches, tapered radial roots <=1.6x trunk, radial gradient pools
  + dapple 18-28%, per-state figure tint, -40% sunset orange + sky gradient,
  layered tree-line horizon, recompose variants uncropped.
- Check: validator + in-engine day/sunset/night/variants + IQC; POCO NOT RUN.

## 2026-12-31 — Sunset style implemented into props/env pipeline
- Owner: style = Sunset Steps feel; "Implement into the pipeline".
- Defect: vision lived in chat/centre summary only; pipeline doc had
  no voxel module, timber spec, pool data model, fog/DOF order,
  density/depth rules, licence gate. House 70/64 + tree 69/66 passed
  old validator mechanics and failed look.
- Fix: PROPS-ENV-PIPELINE Sunset section (diorama module, depth/
  height, timber, radial lamp-pool data + sprite tint, fog/fake
  tilt-shift before real DOF, 5 detail layers, tiny-sprite floor,
  own-implementation licence), env_pipeline style gate + measured
  prop fields + tests, proof manifest style block, style bible and
  centre docs reconciled (licence verified, not unverified).
- Reporting: owner format prefs recorded in GITHUB-CENTER (headings/
  bullets/bold result, widget graphs where useful, emoji backup).
- Check: validator PASS on proof, unit tests PASS, independent QC
  85+85 + owner verdict still gate art; POCO NOT RUN not blocking.
- Addendum same lane: moving parts/pivots/weather ready -- every
  prop declares pivot, moving_parts as data (door/sign/lantern/
  crank/awning/canopy in proof), clear/rain/snow prepared with
  particle guardrails + wet/snow-cap/wind hooks + readability cap,
  live activation gated on POCO proof. Validator tests 24 PASS (incl. PR24 preset).

## 2026-12-31 — Sunset voxel diorama research (tricks/tools/water/lighting)
- Defect: house 70/64 + tree 69/66, sunset wash, ball canopy, slab horizon, hard pools, unmerged draws; validator PASS != look PASS.
- Research: Octopath/LAL system, Eastward split layers, Townscaper grammar, Crossy palette/AO, Touryst voxel, Short Hike calm/fog, CrossCode height; Mobile glow/DOF tile penalty, no volumetric/SSR.
- Fix implemented: studio/research/sunset-voxel-diorama-2026-12-31.md options A/B/C, fake-first lighting/water, free tools table; env validator Sunset checks (sprite floor, omni cap, DOF/glow ab-test, water streaks/temporal, voxel unit, draws<=30) + Briarford preset + tests PASS. Merged with style/weather/pivot gate in PR25.
- Check: smallest diorama corner A/B/C/D toggles, IQC85+85 on fake variant B, POCO NOT RUN not blocking.
- Validator tightening (audit): pivot origin required, axis
  required+unit for hinge/axle/hang/sway-root, socket name,
  moving phase_seed + strict collision bool + spin rpm + sway
  ambient cap, hero/modular weather hooks required. Remaining
  audit gaps queued: measured proof fields/proof matrix, weather
  state parameters, POCO proof object replacing booleans.

## 2026-12-31 — Elyra 3D-first test: ease PASS, art FAIL 68/64
- Detail: studio/ELYRA-3D-FIRST-TEST.md (text only, base c65f1b63;
  below QC85, no pictures/GLB/binary art in repo, candidates local).
- Defect: independent QC FAIL 68 visual / 64 style vs bar 85+85;
  anchor floors all FAIL — face 64, halo 66, silhouette 69,
  palette 71 (floor >=80 each). Front 72/68, walk 63/60. Cape hard
  rainbow bands (orange 842px + magenta 417px front), face tall
  oval eyes/blank profile, halo side profile collapses to gold
  stick with breaks invisible, stiff scissor walk, colours 36/35
  over 34 gate. Cause: primitive geometry + pure render loses
  sub-128px identity (face/halo breaks/trim); consistency is
  geometric, look quality is not.
- Ease/variant PASS (strongest part): parametric Blender script,
  variant palette-only PARAMS edit, ~75s/7 frames + <5s pixelize,
  zero manual touch, variant alpha pixel-identical (QC-verified),
  new dir = 1 yaw, new pose = 1 joint dict, zero identity drift.
- Research: adopt-conditional 3D backbone (8 dirs/320 frames/
  variants/true normals as re-renders) + scripted anchor/mask
  layer (material-ID mask, ID/depth outline, bone-projected
  face/halo stamps); reject pure 2D conversion for full set and
  runtime puppet. Ease is marginal-cost only — pays after front
  gate passes, does not justify locking alone.
- Fix: one fix round only — cape tongues/gradient offsets, face/
  fringe/profile, halo-profile cheat (min ellipse height, gaps
  >=3px every view), walk knee/lean/lag/damped blade arm — then
  retest front+walk only, independent QC.
- Kill rule: if anchors <80 after that round, primitive 3D is
  consistency/blockout/variant base only; hybrid finish or owner
  design-density decision, not more primitive tweaking.
- Check: QC >=85+85 + anchors >=80 + owner verdict still gate art
  lock/show; Chapter 1 NOT READY, Slice NOT PASSED, final 0,
  POCO NOT RUN.

## 2026-12-31 — Camera: classic iso 35/45, not high top-down
- Defect: high ~55° top-down compare squashed the upright sprite,
  roofs/ground dominated, faces/doors/windows hid; low HD-2D
  perspective read faces best but town layout weaker.
- Cause: scene built for low camera; pitch past ~35° trades
  character/house-front readability for roof/ground area.
- Fix: owner "go with iso" = classic iso orthographic ~35°
  elevation, fixed yaw 45°, Fixed-Y billboards, iso-built layouts
  (readable door/window faces, foreground fade/cut, roof detail
  secondary). Demo constants CAM_PITCH_DEG=-35 / CAM_YAW_DEG=45.
- Check: every env/character proof framed 35/45 day/sunset/night,
  sprite + door readability at 1080p, occlusion of player/door/
  path, independent QC 85+85, POCO NOT RUN until owner tests.

## 2026-12-31 — Pipelines fine-tune: playable results, not tests
- Defect: tool-rich/integration-poor; outputs end as logic/kits/
  unwired assets (hook no enemy, boss logic-only, reward flags
  unconsumed, audio/UI unwired); stale buy list contradicted
  money-excluded; build order put tests/CI before playable proof.
- Cause: pipelines rewarded own proof, no segment integrator/WIP.
- Fix: STUDIO-PIPELINES playable-results rules — one segment WIP,
  done=enter/act/state/save/exit, freeze non-blockers, concept
  batch+minimum verbs, env=traversable route, one state-chain
  contract, proof budget 1/gate/SHA max 3 rounds. Buy list removed.
- Check: Hook completable wake->fight->exit flag at iso 35/45 =
  5 candidate minutes; LOCKED stays 0/45 until QC85+85+POCO+owner.
  Chapter 1 NOT READY, Slice NOT PASSED, final art 0.
## 2026-12-31 — Props taxonomy + catalogue (owner: categorize/organize)
- Defect: only tier classified props; generic ids (well/tree/crate),
  tier in name (stall_modular), effect-data as prop (lamp_pool),
  variants scattered, no status/QC/search. Sprawl risk in mass work.
- Fix: studio/PROPS-TAXONOMY.md + props/taxonomy.json (12 closed
  categories, axes never mix) + props/catalogue.json (10 families,
  variants inside, aliases for legacy ids) + generated CATALOGUE.md.
  Validator requires category/subcategory/tags/placement/contexts/
  interaction/status on every manifest prop, --catalogue mode,
  scatter + QC-gate honesty rules. Tests 32 PASS.
- Check: reuse-first from catalogue before new props; QC85+85+owner
  still lock art; final art 0, POCO NOT RUN.

## 2026-12-31 — Props catalogue v2 (inventory audit)
- Audit: 72 M2 packs / ~900 prop names collapse to families (prefix
  re-skins, 620 exact-copy reuses); 0 qc-pass/locked/final, maker
  75-78.3 claims are not QC scores, 7 packs indep FAIL.
- Fix: taxonomy v2 + terrain/workshop/farm/ruin, catalogue 33
  families (M2 families candidate/qc-fail, aliases, manifest-level),
  tree variants corrected to manifest, house name collision noted.
  Weather/fx + characters/mobs excluded from props catalogue.

## 2026-12-31 — Story/writing had no named stage
- Defect: owner asked twice whether story/writing pipeline exists;
  it was implied inside Game Design only, no doc/gate/handoffs.
- Cause: stage map named Combat/Quest stages, writing unnamed.
- Fix: Story/Writing stage inside Game Design (not a 9th pipeline),
  doc `studio/STORY-WRITING-PIPELINE.md`: canon → beat sheet →
  dialogue/flags → independent consistency QC → playable beat proof.
- Check: centre docs name the stage; validator PASS; progress counts
  locked playable minutes only, never pages/tests.

## 2026-12-31 — Roadmap proof gate: no false PLAYABLE
- Defect (validator audit): roadmap derive() trusted bare PASS
  strings, status LOCKED passthrough, no same-SHA/85/camera/evidence,
  hardcoded banner. Playable could be claimed unevidenced.
- Fix: proof object {maker,camera 35/45,qc score/style>=85 reviewer
  !=maker sha evidence, poco PASS device sha evidence, owner
  APPROVED sha}; status whitelist NOT_RUN/CANDIDATE/FAIL; derived
  banner; minutes validation; --check drift mode; self-test first
  incl. bypass/same-SHA/75-bar cases PASS.
- Queued next: pack_manifest identity binding, env proof booleans
  -> evidence paths/hashes, golden temporal sequence, glb_gate
  identity/rig, concept defaults 4 heads/64 colours.
- Check: LOCKED still 0/45, Chapter 1 NOT READY, POCO NOT RUN.

## 2026-12-31 — Combat hook wired; /tmp worktree + alpha decal lessons
- Playable: combat greybox + 1 enemy (shardling) + HUD wired into
  iso 35/45 demo; ATK combo/heavy, DODGE, RED telegraph, stagger/
  break, down flag, respawn. Tests 34/34, proof combat still
  (enemy_hp 84, telegraph+shards true), draws median 133.
  Candidate greybox, QC85/POCO/owner NOT RUN, LOCKED 0/45.
- Defect: uncommitted lane work in /tmp worktree wiped before
  commit; alpha ground decals (telegraph/slash) invisible under
  demo outline quad in gl_compatibility.
- Fix: worktrees under ~/workspace/.worktrees, commit+push branch
  before proof; telegraph/slash opaque, depth-write on.
- Check: proof still shows RED sector + slash; roadmap hook
  now/next updated, generator --check PASS.
## 2026-12-31 — Story writing: 3 writers + reviewers, no generic
- Owner: 3 writers, reviewer team rates aspects, include best, deep
  unique characters, no generic designs/story; start beginning story;
  merge PRs without owner; look at skills to inspire writers.
- Fix: STORY-WRITING-PIPELINE.md rewritten (W1 character/W2 playable/
  W3 world blind parallel, R1-R3 aspect reviewers, weights/floors,
  anti-generic gate + tests, one-spine max-3-transplant synthesis,
  skills character-design-narrative/story-structure-game/dialogue-
  systems/story-to-concept). First run CHAPTER1-BEGINNING-STORY.md:
  drafts A86/B68-S1/C84 character, C spine, composite QC 84/83/91/87
  FAIL gate, fixes applied, re-review + playable proof owed.
- Check: candidate only, locked 0/45, Ch1 NOT READY, POCO NOT RUN.

## 2026-12-31 — Game Design: playable translation layer
- Defect: story/combat/quest existed as docs+logic, not playable;
  fake choices (presence flags), quest without payoff/world change,
  El/meal/Dawnbrand conflicts, 7 mystery hooks in 5 min.
- Cause: no segment contract mapping beat->verb->flag->checkpoint->proof.
- Fix: GAME-DESIGN-PIPELINE.md + ch1-hook segment contract + validator
  (choice by value, quest payoff, exactly 2 rewards, RED telegraph
  >=0.60s, mystery <=2, iso 35/45, maker!=QC); tests 7 PASS.
- Check: validator PASS != playable; wiring lane next, LOCKED 0/45.

## 2026-12-31 — HUD too big/generic → immersive HUD
- Defect: permanent 196px dashboard panel + MENU/SAVE/UPDATE row ate
  top third; ATK/DODGE same lightning sprite; labels unreadable on
  bright ground; USE always drawn.
- Cause: greybox HUD wired for logic proof, never redesigned for iso.
- Fix: studio/IMMERSIVE-HUD.md — vitals cluster, fading objective
  whisper, contextual enemy plate + USE, status banner, one menu
  chip (Save/Update in pause), drawn< hit touch glyphs distinct
  parametric verb marks, joystick recedes idle.
- Check: tests 34/34, in-engine combat/market proof, IQC85 + owner
  verdict + POCO NOT RUN; candidate only, LOCKED 0/45.

## 2026-12-31 — Icons consistency pipeline + skill
- Owner: icons stay consistent; include a pipeline and skill. Route 3
  (AI -> simplify pixel) chosen earlier, still needs working; set v2
  FAIL 85/82.
- Defect measured: per-icon quantize palettes drift (14-18 colours,
  0/16 on one palette, GUARD/MAP/POTION >16) — set looks related but
  is not one system.
- Fix: ICONS-PIPELINE.md as UI/UX stage (no 9th pipeline), skill
  eclipsia-icons (studio + custom mirror), icon-spec.json shared
  16-colour master palette, icon_consistency.py validator + --remap
  (cell/padding/centre/alpha/colours/palette/duplicates/48px), tests.
- Check: remapped set validator 16/16 structural PASS; look QC 85+85,
  owner verdict, in-engine/POCO NOT RUN; candidate only, final 0.

## 2026-12-31 — Lamp/fog/sprite-tint shader (rock full-engine test)
- Owner: "Are we missing a shader or something? Make it."
- Defect: lamp pool + fog existed, sprite did not share the lamp
  field (flat character inside warm pool), rock/env never warmed.
- Fix: env_lamp_field.gdshaderinc (<=4 lamps, quantised rings,
  height falloff, stepped flicker) shared by env_lamp_pool,
  env_toon (rock/env warm-up) and new env_sprite_tint (warm in pool,
  cool ambient away, 0.35 floor, engine fog on, mist feet);
  EnvDayNight.set_lamps() pushes data. No OmniLight/screen buffers.
- Check: rock full-engine iso 35/45 day/sunset/night + sunset off
  before/after, draws 49 on / 51 off; pool rings target-like and
  moss colour shift remain; IQC85/owner/POCO NOT RUN, candidate.

## 2026-12-31 — Hybrid route adopted; Code vs Marmor routing (owner: "Sure adapt that")
- Evidence (independent QC, iso 35/45, all FAIL 85+85): 4-scene pixel
  compare Hybrid 71/72 > Marmor 68/70 > Code 63/65 > Robert-K
  57/61. Hybrid = Marmor house+tree, code rock, 72 draws.
- Decision (current, owner may change): Hybrid is the production
  route. Code parametric for mass making (rock, lamp, small props,
  paths, seed variants, sway pivots, palette consistency). Marmor
  for hero house/tree mass and silhouette where draws/shape matter.
  Hybrid finish: Marmor hero geometry + code generated
  textures/details/props dressing; port good Marmor shapes (e.g.
  lamp gooseneck) into code generators. Routing detail in
  `studio/PROPS-ENV-PIPELINE.md` (Environment pipeline, no new
  pipeline; still 8).
- Lamp Code vs Marmor: Code 75/74 wins mass making (548 tris, 6
  draws, 51KB, 0.007s/variant, exact sway pivot) vs Marmor 78/70
  (1,612 tris, best gooseneck silhouette but Victorian wrong-town).
  Fix: port Marmor gooseneck + ~0.35m lantern into code generator,
  retire Marmor for lamps; fake-light rig next (gradient pool,
  day-off intensity, emissive/halo), then re-QC.
- Marmor tool lesson: `pivot()` works (sway pivot exact);
  `add()` drops the 2nd material, so glow/emissive needs a separate
  node (2-3 nodes sharing the pivot).
- Tree/house Marmor candidates (IQC NOT RUN, maker estimates only):
  tree Marmor ~68/64 vs code IQC 69/66, Marmor wins cost (7 vs 22
  draws) not canopy look -> hybrid Marmor trunk + code canopy.
  House Marmor 21 draws/house vs code ~250-350, code wins variant
  speed + generated textures -> hybrid merged Marmor geometry +
  code textures. Candidate GLBs stay local/gitignored.
- Rock: code 74/78 beats Marmor 68/61 for style; code 0.08s/6
  variants 43KB vs Marmor 6-7s/rock 731KB. Marmor hero rock only
  after flat palette bands + grounding.
- Bake 3D->pixel: route D ramp-restricted palette wins (Elyra
  71/70, rock 74/72, both FAIL); naive quantize/palette-64-only
  rejected (speckle, hue drift). Bake does not fix silhouette --
  fix shape in 3D first, script anchor overlay after bake.
  Robert-K: steal texel-snap + depth outline only, reject toon
  crush. Characters always made in 3D so animation comes from the
  model, then rendered/baked to pixel sprites; no weapon in
  concept art (added later in game).
- Elyra concept from owner sheet: FAIL, 3-round breaker. v3 81/86
  adult but ~5.0 heads; v4 79/76 ~3.5 heads but childlike/doll
  face, centre cape tongue reads as centre panel. Next: merge v3
  adult identity + v4 proportion (longer jaw, smaller/higher
  eyes), exactly 3 cape tongues, smaller separated spine cores,
  re-check at 128px. No lock/build before QC 85+85 + owner verdict.
- Check: do NOT mass-make yet. Hybrid v2 fix round first (ground
  density, falloff shadows, amber light, rock warm remap + moss,
  Elyra outline/halo/readability), then IQC 85+85 + owner verdict
  + POCO (NOT RUN) before lock. Chapter 1 NOT READY, Slice Proof
  NOT PASSED, final art 0, LOCKED 0/45.

## 2026-12-31 12:44 Asia/Damascus — Elyra concept v4 ADOPTED by owner (supersedes v4 FAIL / merge-next note above)
- Owner verdict (final over QC scores): "Use this as concept art".
  Elyra concept v4 is ADOPTED as the Elyra concept art reference.
  Local file (text reference only, image not uploaded to repo):
  `workspace/your_files/elyra-concept-from-ref/elyra_concept_from_ref_v4.webp`
- Recorded QC history, not relitigated: independent QC FAIL
  79 visual / 76 style, ~3.5 heads, face childlike defect noted.
  Owner look verdict overrides that score for concept adoption.
- Concept art is reference only: extract identity anchors,
  redraw/simplify, never trace or use the image itself as the sprite.
- No weapon in concept art; blade is added later in game
  (easier 3D move).
- Characters are made 3D-first so animation comes from the model,
  then baked to pixel sprites (route D ramp-restricted palette).
- Identity anchors from v4: lavender-white bob, crimson eyes,
  broken segmented gold halo in every view, purple scarf+clasp,
  black bodysuit with gold trim, flame cape exactly 3 tongues with
  ember tips and no centre panel, gloves, thigh boots, back open-V
  with exactly 3 short blue spine cores.
- This adoption does NOT make art final/locked. Sprite/build still
  needs independent QC 85+85 + owner verdict on the built result.
  Chapter 1 NOT READY, Slice Proof NOT PASSED, final art 0,
  POCO NOT RUN, LOCKED 0/45.

## 2026-12-31 — Elyra v4 fix1 head+cape: silhouette up, face regressed
- Defect: prior IQC FAIL 74/76 face64 halo73 silhouette78 palette82.
  Fix1 (adult jaw/eyes, diagonal fringe, thicker halo/wider gaps/bigger
  shards, longer curved centre cape less red, side offsets, bigger
  clasp/cores) re-QC FAIL 76/78, face62 halo76 silhouette81 palette83.
  Eyes shrank to 2x3px red dots, hair ~50px vs face plane ~20px, fringe
  unreadable, skin yellow-tan blotches; halo front 28x7px flat gold bar,
  3px T-shard debris. Cape/clasp/cores improved, side width 40->46px.
- Cause: shrinking eye height for adult read crossed the >=2px feature
  floor; thicker halo segments lost ellipse perspective; hair mass, not
  jaw, controls face plane width at 128px.
- Fix next round: rebuild face plane +4-6px (reduce side-hair intrusion),
  eyes 3x5px crimson + dark lid + 1px highlight, 3 clean skin tones max;
  halo tilted ellipse 3-4px arc, even 4-6px gaps, tapered segments on one
  ring; cape fold bands, saturated red -20%; rim separation gloves/boots;
  side eye/nose/chin proof. Research facts: eyes low/close read young,
  high/wide older; silhouette first, features >=2px, 1px gaps or parts fuse.
- Check: independent QC 85+85 anchor floors >=80, maker never self-QC,
  one optimised QC pass, below-bar text only. Candidate, not done.
  Chapter 1 NOT READY, LOCKED 0/45, final art 0, POCO NOT RUN.

## 2026-12-31 — Rigging/animation research: contradictions resolved in writing, not by README override
- Defect: lanes contradicted each other (Rigify adopted in C vs rejected
  in A; exact-size default in B vs 4x supersample+hysteresis prototype;
  Mixamo priority-2 in C vs reference-only in A/B; Quaternius CC0 in B vs
  HOLD in C; holds stated as fact though unratified) and the README
  silently sided with A/B. Anyone reading one lane alone builds the
  rejected route. Research IQC FAIL 81/100 vs 85 bar; prototype visual
  48 / style 38 FAIL; hysteresis PASS mean-only; foot contact FAIL.
- Cause: parallel lanes optimised locally; synthesis picked winners
  without naming losers as superseded.
- Fix: `studio/research/rigging-animation-2026-12-31.md` is the
  resolution record and wins over lane files: custom 40-bone skeleton
  primary, Rigify NOT default (Lane C steps 1-2 superseded),
  supersample-vs-exact-size A/B owed as critical path, hysteresis
  mean-only, Mixamo/CMU baked derivatives = public-repo risk with
  provenance ledger before any download, Quaternius HOLD, holds =
  unratified candidate.
- Check: build lane must cite the resolution doc, not a lane file;
  exact-size vs 4xSS A/B + flicker gate pin before production bake;
  rig/in-engine/POCO/owner verdict NOT RUN. Chapter 1 NOT READY,
  Slice Proof NOT PASSED, final art 0, LOCKED 0/45.

## 2026-12-31 — Chapter 1 Hook integrated playable candidate (final integrator, lanes A–E)
- One playable Hook proof enter->exit: chapel wake -> name
  (repeated|claimed_prior|silent) -> Maren (allowed|refused) ->
  husk-hound -> palm (shown|hidden) -> carry bucket -> ford bell
  gate (open|vouched, bell_debt_vouch on vouched) -> Briarford entry.
  Lane C flag superset adopted into Lane A flow; Lane B route
  coordinates are environment truth (SPAWN -27,1.2,2 / ARENA -16,0.6,3 /
  EXIT 23,0.48,-3), Lane A zones remapped to B markers.
- Lane E gaps fixed provisionally: telegraph ONE number 0.80s
  (measured 0.8s), drawn sector == hit test
  (r2.21m/55deg; behind/beyond = no hit), touch+keyboard GUARD,
  slow-time enemy-only (0.35 vs player 1.0), autosave per beat flag,
  save/load round-trip checkpoint hook_chapel, choices consumed by
  value (24/24 combos distinct readers, decline-safe).
- HUD/audio Lane D wired incl. bell call site play_event("hook_bell")
  at ford; bell stub listening NOT RUN. Elyra pixel sprite is a
  labelled PLACEHOLDER, hound placeholder; final art 0.
- Proof: scripted playthrough route all segments reached, draws
  median 140 / max 166 (guardrail 150/200), tests
  308/308 integration + Lane C 95/95. Candidate only: LOCKED 0/45,
  Chapter 1 NOT READY, Slice NOT PASSED, POCO NOT RUN,
  fresh-player NOT RUN, independent QC owed (maker != QC).
- Next: Town playable after Hook candidate proof passes independent QC.
