# 149 — Rigged Sprite Character: Fluid Pixel Top-Down, Paper-Doll Parts & Elyra Locks

> Locks: user 2026-12-29 "100% this style" — high-angle three-quarter top-down, fluid pixel action, 2D characters/mobs, environment pretty (150), no 3D buildings. Elyra locked design supersedes older asymmetry/broken-halo/minimal-gold/spine-core locks: symmetric both hip cutouts + both pointed thigh boots + both arm bands/gloves, complete thin gold halo with small diamond top-centre, strong gold trim, purple major (scarf + vivid cloak lining ~1/3 front silhouette), long narrow black centre panel, open back no spine cores, no floating crystals idle, RED telegraphs only, Android-only. Reference sheet: `workspace/user/files/1000536770_21_pels.png` cell 1 front canonical.
> Owner: rigged sprite character method — part separation, painted-under, bones/springs, directions, animation set, tools. Camera/sorting/performance/proof gate = 152, environment = 150, VFX/combat feel = 151, concept/keyframe = 147, identity = 31, Unity = 146, combat design = 07/25. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Status: **Candidate method, nothing built/proven. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0.** No rig, parts, animation, device or user look/feel verdict yet for this style. Candidate ≠ done; 100% only validator + review + integration + user verdict.

This is **not a sprite-sheet game**. Fluidity comes from rigged
sprite parts (paper-doll / cutout skeleton) rotating smoothly +
procedural secondary motion + squash/lean/bob — not frame-by-frame
sheets, not 32 redrawn directions, not 3D character models.
The reference author credits 3D rigging with sprites placed on it;
exact implementation undisclosed. Eclipsia borrows the *look and
fluidity*, proven by our own arena slice (152), not their pipeline.

## 1. Elyra locks (canonical, cell 1 front)

- Symmetric: both hip cutouts, both black thigh-high pointed boots
  (gold diamond knee motif, X-straps, heeled ankle), both long black
  gloves with gold trim + upper-arm bands, bare shoulders/upper arms.
- Complete thin gold halo, small diamond at top centre. Not broken,
  not segmented (supersedes 2026-12-29 morning broken-halo candidate).
- Strong gold trim everywhere: bodice V-lines, waist gem frame,
  cloak edges, glove/arm bands, boot diamonds/X-straps/ankles.
  Minimal-gold lock superseded.
- Purple major: thick deep-purple scarf neck wrap, one long tail
  down the back; shoulder cape black outside / vivid violet lining
  inside, ankle-length flame/tatter points, lining ~1/3 of front
  silhouette. Purple-only-scarf/<15% lock superseded for Elyra;
  RED stays telegraph-only, never purple telegraphs.
- Black sleeveless fitted bodice/dress, purple diamond gem centre
  waist, gold V below; long narrow black centre panel between legs
  to knees/shins (centre-panel ban superseded by final design).
- Open back diamond/V to waist, plain skin, **no spine cores**
  (8-orb and 3-core locks both superseded), no chest core/emblem,
  no ear units, no floating crystals idle, no weapon in base design
  (dual crystal daggers parked separate layer, 70/123).
- Short white/silver bob jaw-length, centre fringe, side locks;
  pale skin, large crimson eyes, small mouth, adult but cute face.
  Hood down/off. Robo seams subtle only.
- Proportions: tall slender, long legs, narrow waist, moderate head,
  cloak-bell silhouette. Palette: near-black blue/purple cloth
  `#101020–#302040`, vivid violet lining/scarf, white hair
  `#e8e8f0`, pale skin, crimson eyes, antique gold. Pixel style:
  dark outline, clustered shading, dither/texture, gold 1px lines
  at master (chunkier at game size, §5).
- Known sheet flaws are not locks: duplicate front cells, cell 8
  shorter/wider/closed cloak, scarf tail wandering, cloak changing
  construction, halo/boot/glove drift, scale/baseline drift,
  black-on-black side/back. Redraw to locks, never copy flaws.

## 2. Directions: 5 authored, 8 played — not 32

- Author **S, SE, E, NE, N** rigs; mirror for SW, W, NW. Symmetric
  design makes mirroring flawless — this is why symmetry matters.
- Movement angle continuous; animation direction quantizes to 8
  with hysteresis (no boundary flicker) + procedural lean into
  movement/turns + cloak/scarf lag. Reads as fluid many-direction
  motion without many rigs.
- Pushback held: 32 authored directions × idle/run/dash/attack/hurt
  is ~4× art for a difference invisible under VFX. If 8 feels
  steppy in slice, fix lean/lag/blending first, not direction count.
  User desire for 32 noted; scope change needs slice evidence.
- Direction sets share one rig template/skeleton naming so clips,
  springs and code are authored once and retargeted per direction.

## 3. Part separation & painted-under (the real art cost)

Per direction, back-to-front (~25–35 parts):

```text
back cloak panels L/R (purple lining) → scarf tail (2–3 segments)
→ rear arm (upper / forearm+glove) → rear leg (thigh / shin+boot)
→ pelvis/hips painted-under → torso bodice → centre panel
→ front leg → front arm → head (hair back mass, face, side locks,
fringe separate) → scarf wrap → halo (separate, always top)
→ weapon layer (parked daggers) → shadow blob → FX anchors
```

- **Painted-under rule (hard):** every part painted complete under
  its neighbours — torso under cloak, hips under centre panel,
  upper arm under glove, thigh under boot top, neck under scarf.
  AI sheets never provide this; it is manual cleanup/redraw and
  the main cost. A part set without painted-under FAILS review.
- **Rigid first, skinned only where soft:** limbs/head/torso are
  rigid bone-attached cutouts (rotation keeps pixel clusters
  crisp); skinned/deforming geometry only cloak panels, scarf
  tail, hair mass — stretch reads as cloth there, mush elsewhere.
- Pivots at anatomical joints (shoulder/elbow/hip/knee/ankle/neck),
  ground pivot at feet centre, fixed baseline every direction.
  Pivot manifest JSON per part; no eyeballing in engine.
- Cloak must split/flare in run to expose stride at extremes, or
  Elyra glides as a black bell (known flaw). Legs/arms visible at
  cycle extremes is a PASS criterion, not polish.
- Mobs/NPCs: same template, simpler — fewer parts, no cloak unless
  identity needs it, shared springs. Every cast member repeats a
  smaller version of this cost; budget cast size accordingly (61).

## 4. Rig & animation set

- Bones: root → pelvis → torso → head; arm chains ×2, leg chains
  ×2; spring chains cloak L/R, scarf tail, hair locks, halo bob.
  Secondary motion is **procedural spring bones**: author once,
  works every clip/direction. No hand-keyed cloth per clip.
- One direction proves all before multiplying: idle (breathing,
  cloak sway, halo bob/tilt), run (FK leg/arm cycle + root bob +
  forward lean + cloak flare), dash (pose snap + stretch +
  afterimages 151), 3-hit combo (keyframed poses + smear sprites
  + arc VFX, root-motion lunges), hurt, death.
- Timing is the fluidity: anticipation 60–90 ms, strike 1–2 frames
  with smear, recover; ease curves over frame count. Combat
  numbers/windows = 07/25, VFX construction = 151.
- Hurt/death/damage states keep locks readable; no spine cores or
  crystals appear as damage decoration (superseded locks stay dead).

## 5. Master size, filtering, game-size read

- Parts painted at ~512×768 character master, displayed
  **~150 px tall at 720p (user 2026-12-29 "Copy his" reference
  scale; numbered test 140/150/170 in arena slice, user picks
  readability)**. Earlier iso-mock 160/185/210 evidence is history;
  170-190 recommendation superseded. Transparent native masters, generous margin,
  fixed pivot/baseline, same height/proportions all directions.
  JPEG/white-background sheets are reference only, never masters.
- Painterly-pixel, soft clusters — not hard 16-bit grid. Bilinear
  filtering + slight sharpening; point filtering shimmers under
  rotation. Pixel Perfect Camera likely OFF for characters
  (fights smooth rotation/scaling), possibly ON for UI. Slice
  tests both at game size on device (152).
- Simplify for game size: thicker halo, larger purple shapes,
  value/rim separation cloak vs dress vs boots, fewer/larger
  tatters, chunkier gold or it vanishes/shimmers. Crimson eyes and
  1px gold mostly vanish at 160 px — design knowing it.
- Numbered comparison sheets, same renderer/light, game-size proof
  beside master (user rules). MC updates inside hourly card only
  unless user directly asks.

## 6. Tools (free first; paid only with approval)

- **Unity 2D Animation package** (free, in-engine; **installed 18.0.1 + 2D Common 17.0.1 in EclipsiaProof 2026-12-29, batchmode resolve/compile PASS** — registry latest 17.0.4 targets 6000.7 and fails on 7000, do not downgrade): bone editor,
  geometry/weights, Sprite Skin, GPU deformation under URP.
  Import parts as individual PNGs + JSON pivot manifest from our
  exporter; avoid PSD/PSB importer dependency (Krita/GIMP PSB
  export unreliable).
- **Krita 5.3.5** (free, installed `bin/krita`): part painting/cleanup, painted-under work.
  **Pixelorama 1.2.5 / LibreSprite 1.3** (free, installed): pixel cleanup. Aseprite
  paid — skip unless needed. **Pixel Snapper BANNED** (PB-D13);
  Unfaker allowed.
- **Blender + COA Tools** (free, GPL): Spine-like cutout authoring
  aid if in-engine rigging is slow; bake to Unity rig, export is
  weak point. No Blender MCP (user ban) — CLI/manual only.
- **DragonBones**: MIT runtimes but editor legacy/web-SaaS
  successor — pipeline risk, not foundation.
- **Spine Professional** (~$379 one-time, meshes/IK/physics,
  official Unity+Godot runtimes): objectively best for this, but
  **paid — explicit user approval with exact price first**, only
  if free Unity rig proves too slow in slice. Essential tier lacks
  meshes/IK, not enough. No purchase assumed by this Playbook.
- Atlases: Unity Sprite Atlas per character/area set (152 budgets; `com.unity.modules.spriteatlas` 1.0.0 in manifest 2026-12-29).

## 7. Pipeline (brief → parts → rig → proof)

1. Lock sheet + numbered variants → user look verdict (147/126).
2. One direction (S) part separation + painted-under → review
   packet at master + game size.
3. Rig + springs + idle/run/dash/combo in arena slice (152 gate).
4. User look/feel verdict on device video/screenshots.
5. Only then SE/E/NE/N + mirror, mobs/NPC template, cast scale-up.
6. Integration + validator + review + user verdict = 100% done.
   Anything less is candidate, labelled candidate.

## 8. Risks

Part-separation cost ×5 directions × cast; pixel rotation
mush/shimmer; cloak hiding stride; black-on-black merging;
AI-sheet drift (generation = reference/first pass only, final
parts are cleanup/redraw); scope creep back to 32 directions or
frame sheets; Spine cost if free rig fails. Mitigations in
§2–§6; proof gate in 152 decides, not optimism.

## 9. Checklist

- [ ] Locks §1 checked cell-by-cell; superseded locks absent
- [ ] 5 authored / 8 played, hysteresis, lean/lag, no 32 creep
- [ ] Painted-under complete; rigid limbs, skinned cloth only
- [ ] Springs cloak/scarf/hair/halo; stride visible in run
- [ ] Master 512×768 transparent, pivot/baseline fixed, numbered
- [ ] Game-size ~150 px (140/150/170 numbered) read PASS on device, user verdict
- [ ] Free tools first; Spine only with approved exact price
- [ ] PASS/FAIL/NOT RUN honest; candidate ≠ final; Gate unchanged

## 10. Guides researched 2026-12-29 — concrete steps & gaps filled

### Reddit reference: evidence vs inference (do not overclaim)
- Current post (u/Kuuki0318, r/aigamedev, "opus 5.6 with some
  fluid? pixel styled action"):
  https://www.reddit.com/r/aigamedev/comments/1yvn102/opus_56_with_some_fluid_pixel_styled_action/
  Evidence: author credits "opus 5.6", says current version uses
  **3D rigging with sprites placed on it**, advises a game visual
  reference + iterating until satisfied; some VFX admitted rough.
  Comments: excessive zipping/spell effects, Sword of Mana/Golden
  Sun + 3D comparison, "mostly VFX showcase" — density caution
  already in 151. No engine named in visible post/comments.
- Earlier author workflow post (22 Dec):
  https://www.reddit.com/r/aigamedev/comments/1yqygqp/i_was_just_vibecoding_all_day_and_it_ended_up/
  Evidence: Claude Code + Gemini CLI; Gemini/Nano Banana image
  generation (reportedly Google Cloud API key) for
  sprites/backgrounds; a "master prompt" (concept, art direction,
  animation, movesets, skill trees); separate action-reference
  images; repeated prompting/adjustment; Alabaster Dawn confirmed
  as reference; sprite map + skeleton/rig confirmed in comments.
  Author profile mentions Godot for a *different* project — never
  assume it is this game's engine. $100 Claude subscription
  mentioned — paid tooling, not our free-first route.
- Inference only: current clip is likely a later iteration of the
  earlier project; paper-doll/billboard parts on a 3D skeleton
  animated by rig transforms would explain fluidity. Exact rig,
  shader, camera, sorting undisclosed; hidden comment replies
  (logged-out) may hold more. Borrow look/fluidity + reference-led
  iteration; prove our pipeline in slice (152), copy no assets.
- Alabaster Dawn lesson: top-down 2.5D, detailed pixel sprites in
  a world with height/depth/lighting; fluidity from more
  animation resolution (reportedly double CrossCode's direction
  frames) + dash as leaping strides, not just faster run. Our
  equivalent without frame explosion: 8 played directions +
  lean/lag/springs + dash pose/afterimages (151).

### Art prep checklist (before any bone)
- Animation list decides the cut: idle/run/dash/combo/hurt/death
  listed first; anything that bends/swings = own layer/part,
  split at joints, front/back limbs separate even if alike.
- Paint hidden areas (painted-under §3) + **round joint ends**
  (shoulder/elbow/knee) so rotation overlaps cleanly any angle.
- **Outline on each part** where it meets neighbours; outline only
  on merged image breaks when pieces move.
- Neutral pose, arms slightly away from body; transparent bg,
  normal blending, no merged glow/VFX in body layers; clear
  names (`f_arm_upper`, `b_arm_upper`...), layers ordered
  back-to-front = draw order.
- AI generation = anchor/reference + action references only
  (master-prompt method above); final parts cleanup/redraw.
  **Pixel Snapper remains BANNED even though AI-sprite guides
  recommend pixel-snapping tools — use Unfaker/manual cleanup.**

### Unity Skinning Editor order (official workflow)
1. Import parts (PNG + pivot manifest our route; PSB route below).
2. Sprite Editor → Skinning Editor → **Create Bone**: root at
   pelvis/hips, chain spine→head, branch arms/legs; bone depth
   = draw order front/back within rig.
3. **Auto Geometry** per sprite; refine vertices at joints
   (enough geometry at elbow/knee/shoulder or bends pinch).
4. **Auto Weights** (only works where bones intersect mesh),
   then Weight Brush/Slider fix; **Bone Influence** prune —
   remove bones that should not influence a part.
5. **Preview Pose** test every joint extreme; Reset Pose.
   Bad weights = melting: bending drags neighbouring limb pixels
   (weight bleed) — heat-map check is a review item.
6. Scene: Sprite Skin per part, Create Bones, animate bone
   Transforms in Animation window, Animator drives clips.
- PSB alternative: PSD Importer, Texture Type Sprite, Mode
  Multiple, Mosaic + Character Rig + Use Layer Group ON →
  prefab reassembled at painted positions; re-import preserves
  weights if part IDs unchanged. Our PNG+manifest route stands
  until a Krita→PSB round-trip is proven on a copy; do not
  switch pipeline on guide authority alone.
- Package samples are free guides: import 2D Animation samples
  (Sprite Swap part/full-skin/animated/flipbook) into a scratch
  copy, never into production scene blind.

### Sprite Swap / Library (directions & variants)
- Category per part, Label per variant in Sprite Library Asset;
  Sprite Resolver per part swaps one sprite; swapping whole
  Library Asset swaps full set (same categories/labels = same
  clips reused). Use for: weapon on/off, hurt/damage variants,
  mob skins, direction part sets IF skeleton identical.
- Pivot warning: skinned sprite pivot overridden by bone;
  **unskinned swapped sprites misalign unless pivots match**
  relative position — pivot manifest (§3) must cover swaps.

### IK & springs (execution order trap)
- 2D IK: IK Manager 2D on root bone; solvers **Limb** (two-bone
  arm/leg), **Chain CCD / FABRIK** (cloak/scarf/hair chains);
  Effector + Target, solver list order = evaluation order.
  Use Limb for planted feet/weapon reach, Chain for cloth lag
  targets; FK remains base for run/combo authored poses.
- **Animator overwrites springs**: Animator evaluates after
  Update, before LateUpdate. Spring writing an animated bone in
  Update is erased; in LateUpdate it replaces, not adds.
  Correct: spring on empty **parent** above Animator (whole-body
  hit/knockback squash/tilt) or empty **child** under a bone at
  hang point (scarf/cloak/halo prop pivot), or spring bones
  never keyed by any clip. This is a hard implementation rule;
  "springs don't move" bug = check this first.
- Spine guide lessons (paid tool, free lessons): root bone at
  ground level helps footplant; 20–40 bones humanoid mobile;
  meshes cut transparent fill-rate; physics constraints =
  pendulum/spring inertia from root motion (our spring chains);
  skins = attachment sets (our Sprite Library). Spine Pro price
  reports vary (~$369–449) — exact price + approval before any
  purchase, Essential lacks meshes/IK/physics.

### Guide links (re-verify versions before use)
- Unity actor rigging/weighting workflow (official):
  https://docs.unity.cn/Packages/com.unity.2d.animation%4016.0/manual/CharacterRig.html
- Unity preparing/importing artwork + PSD Importer (official):
  https://docs.unity3d.com/Packages/com.unity.2d.animation@16.0//manual/PreparingArtwork.html
- Unity 2D IK (official):
  https://docs.unity3d.com/Packages/com.unity.2d.animation@10.0/manual/2DIK.html
- Unity Sprite Swap parts (official):
  https://docs.unity.cn/Packages/com.unity.2d.animation@17.0/manual/CharacterParts.html
- Unity Learn how to animate 2D characters (Happy Harvest):
  https://learn.unity.com/article/how-to-animate-2d-characters
- Prepare 2D character art for rigging (painted-under checklist):
  https://digiclawstudio.com/blog/prepare-character-art-for-2d-animation/
- Springs on animated character / Animator order:
  https://docs.seasidegamestudios.com/springs-toolkit/guides/springs-with-animator/
- Spine in depth / demos (paid, lessons only):
  https://esotericsoftware.com/spine-in-depth
  https://esotericsoftware.com/spine-demos
