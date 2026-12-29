# 143 — Anime Face Mesh: Proportions, Loops, Eyes, Expressions & QC

> Locks: **3D detailed anime (user 2026-12-29; supersedes HD-2D/toon; BOUNDARIES PB-D1–PB-D15, PB-D1 amended 2026-12-29)**, RED telegraphs, Unity URP proof, Android-only. Data as of 2026-12-29, web-researched; re-verify tool claims before use (136).
> Owner: anime face mesh route/build/QC for 3D character candidates; image→3D = 138, part split = 140, texture = 141, hair = 142, Blender craft = 12, rig/bones = 144, portrait expressions = 122, art review = 126. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Status: **Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0. Face candidate FAIL vs art (long/round)** (below); texture/rig/expressions/integration NOT RUN; user's look verdict decides identity.

The face is identity. A body can be 90% right and still fail;
a face that reads as the wrong person, wrong age, or doll-like
fails the whole character. Build the face as its own reviewed
part (140), grey + wire, front/side/three-quarter, before any
texture (141) or rig (144) work. Done (100%) = named face checks no-FAIL (dims/landmarks,
symmetry, manifold/normals, tris/parts, interfaces, overlay
measurements; sprite validator N/A) + maker conformance packet
(126; no independent art-QC gate, PB-D14) + integrated + user's
look verdict (final); a face candidate is never shown as done.

## 1. Gates and lane rules (hard)

1. **Grey-wire first:** proportions, silhouette, and loops are
   judged on untextured grey mesh with wireframe, same renderer
   for every comparison. Colour/texture never rescues a wrong
   face shape; it only hides the evidence.
2. **User look verdict is the identity gate.** Review agents
   check conformance to locks/reference; they do not replace
   the user's verdict on whether it looks like her.
3. **Face before hair attach, texture, rig.** Hair (142) frames
   the face and changes apparent width/age, so judge the bare
   face first, then re-judge with hair on. Shape keys and
   weights built on a face that later changes are rework.
4. **One face owner.** Face skin is continuous deformation
   surface: never split cheeks/jaw/eye rings across parallel
   lanes (140). Eyes/brows/lashes may be separate parts with a
   frozen socket interface.
5. **M2 = meshes only** (user 2026-12-29): no textures, and no
   send/show below 90% QC/reviews = ≥90% applicable items +
   zero hard failures (wrong identity, child/doll read, eye
   placement, user rejection cannot be averaged away). 90% is
   a send threshold, not PASS/done; identity needs user verdict.

## 2. Elyra face locks

- Adult woman. Not child, not doll: if reviewers say young/
  doll-like, that is a FAIL, not a style choice.
- Crimson/red eyes; ring pattern is a portrait/close-up detail
  (texture/shader, 141), not geometry that must read at game
  size. Never purple eyes.
- Short white bob is hair (142), separate candidate framing
  the face. Paired bare/hair-on sheets, identical camera/scale/
  light: **hair cannot rescue a bare-face FAIL**; check fringe/
  side locks widening/rounding face, jaw visibility, clearance.
- No ear units. Ears, if modelled, are plain and mostly under
  hair; no mechanical ear pods.
- Robo element subtle: **no face seams/panel lines unless in
  locked art or explicitly approved**, never a mask face or
  exposed mechanics.
  Android read comes from expression arc + seams, not damage.
- Expression arc: early flat/neutral android, softening later
  as she becomes human (same arc as halo/idle). Basis shape
  is the flat neutral; softness arrives via shape keys (§7),
  not by modelling a smiling basis.
- Face carries no core/emblem. No weapons in current MC
  presentation (daggers parked): judge identity without props.

**Candidate state (2026-12-29):** Mint CC0 triangle base
remodelled (record exact source/licence/version, original +
head tri counts, remodel version in candidate README);
identity **FAIL long/round vs art**; hair candidate frames
face; user identity verdict pending. Named art reference
(ID/path/date, authoritative views, canon vs candidate-only)
must be recorded before next iteration; style-test images are
not face references.
## 3. Proportions — construction before detail

Build head as cranium volume + jaw, features placed on a
wrapping cross (centre line + brow/eye line curving over the
surface), then style. Flat front-view tracing alone produces
faces that collapse in three-quarter view.

Starting ratios are **guesses only** (generic table can cause
the long-face FAIL; e.g. width 0.6×height is very narrow).
Measurement sheet required: art / Mint original / candidate /
target for crown–chin÷cheek, hairline–chin÷cheek, eye-line,
temple÷cheek, jaw÷cheek, mouth–chin÷nose–chin, eye width/gap,
brow height — with tolerances. Diagnose length, width and
curvature separately (long + round can coexist). Generic ratio
deviation alone is not FAIL if user says it is Elyra; perfect
ratios never override user identity rejection.

| Measure | Start point | Elyra note |
|---|---|---|
| Eye line | ~50–55% down head height (crown→chin) | Lower = younger; adult stays near midpoint |
| Eye gap | ~1 eye width between inner corners | Wider reads vacant; narrower reads intense |
| Eye width | ~0.22–0.25 head width each | Almond, not round; height ~0.55–0.65 of width |
| Nose base | ~halfway eye line → chin | Small wedge/mark; profile carries it |
| Mouth | ~1/3 nose base → chin | Small; width ~0.6–0.8 eye widths at rest |
| Face width at eyes | ~0.6 head height | Cheeks taper to a soft point chin |
| Jaw | Soft taper, defined angle under ear | Too round = child; too square = wrong character |

Checks that catch most failures:

- Three-quarter view: far eye narrows but must not shrink to a
  sliver or slide off the face. If it does, the face front is
  too round — flatten across the eyes, turn sharper at temples.
- Profile line: forehead → slight brow → small nose step →
  lips → chin, one clean curve family. A muzzle or flat mask
  profile is a FAIL.
- Game camera: eyes/brows/mouth must read at actual gameplay
  camera/phone footprint (measure on-screen head size in-engine;
  framing TBD/NOT RUN, not HD-2D cell). Define closest planned
  3D face view (gameplay/dialogue/menu/cutscene) before spending
  on iris/lash/nostril/teeth detail; portrait detail = 122.
- Symmetry: mirror-built, then check asymmetry is intentional
  only. Uneven eye height is the most visible defect there is.

## 4. Build routes

| Route | Use | Risk |
|---|---|---|
| A. Landmark poly-model (Blender) | Hero face from reference: trace outline/profile, eye + mouth rings first, bridge, skull/neck guides | Slow; best loops + identity control |
| B. Base-mesh remodel | CC0 base (e.g. Mint) reshaped to proportions | Base topology is triangles/no loops; retopo owed before expressions |
| C. Sculpt → retopo | Freeform identity search, then clean loops over sculpt | Sculpt without loops cannot blink/smile; retopo is mandatory, not optional |
| D. Image→3D (138) | Candidate/blockout only | Fused features, no loops, face usually longest to fix; never final face |

Default for Elyra: A or B→retopo. Whichever route, the mesh
that goes to texture/rig must have the loops in §5. A dense
triangle head (base-mesh/AI output) is a sculpt reference,
not a production face.

## 5. Topology — loops that deform

Concentric quad loops around the moving features; poles parked
where skin barely moves (cheekbone, temple, forehead side),
never at mouth corners or eyelid edges.

- **Eye rings:** 2–3 concentric loops per eye (lid edge, lid
  fold, socket spread into brow/cheek). Anime eyes are large,
  so orbit loops are denser than realistic faces. Inner loop
  rolls back into a socket cavity; eyeball/iris sits inside.
- **Mouth rings:** 2–3 loops around lips, innermost rolling
  into a mouth bag (interior cavity) so jaw-open never shows
  a hole through the head. Mouth carries speech + most
  expression: it gets the densest loops on the face.
- **Nasolabial flow:** loop from nose wing past mouth corner
  under lower lip to chin; defines lower face + smile crease.
- **Nose:** small structure grown between eye rings; nostril
  loops only if close-up needs them — a wedge + painted mark
  is enough at game size.
- **Brow/forehead flow** connects eye rings upward; **jaw/chin
  flow** connects mouth rings downward; jaw edge loop runs
  ear→chin→ear for jaw bone weighting.
- **Neck seam:** clean loop where head meets neck/collar so
  head can be a separate part (140) without a visible weld.
- Quads on the deforming face; triangles hidden at hairline/
  under jaw only. No n-gons on cheeks/lids/lips.

Budget: no fixed face tri range is proven for detailed anime
(former 1,500–4,000 was an unproven placeholder — do not use
as cap). Report head/face tris separately; set budget from
41 + total-MC allocation + device proof (NOT RUN). Identity/
silhouette first; decimate skull/cheek planes, never rings.

## 6. Eyes, brows, lashes

Separate parts with frozen interfaces (140) beat fused paint
for blink/gaze; painted-only eyes cannot blink.

- **Eyeball/iris:** flattened sphere or disc inside socket;
  iris = layered rings (rim, crimson field, pupil, highlight)
  as geometry rings or texture (141). Ring-pattern detail is
  close-up texture; geometry only needs rim/pupil read.
- **Lids:** upper lid is skin loop over eyeball; blink = lid
  loops travel down over the ball (shape key or bones, §7).
  Lashes must not poke through cheek at full close — test
  blink at 100%, back off strength if they clip.
- **Lashes/eyeline:** thin separate strip along upper lid
  edge, thicker at outer corner; lower lash line painted or
  minimal strip. This strip carries most of the anime read.
- **Brows:** separate thin mesh or painted; must move with
  expression keys. Brow height/shape is age/emotion: high
  soft arch = gentle, low straight = stern/flat android.
- **Gaze:** eyeball rotation or iris offset; keep iris inside
  lid opening at extremes, no white-gap horror at game size.
- Highlights: painted/shader, fixed position relative to iris;
  geometry sparkles read as defects.

## 7. Expressions — shape keys (NOT RUN until F2)

Gate split: **F1 identity** (grey proportions, bare + hair-on,
user verdict) → **F2 production topology** (quad loops,
retopo preserving F1 landmarks; repeat overlay/user check
after) → **F3 expressions/rig** (keys, blink/jaw, GLB proof).
F2/F3 NOT RUN until F1 passes. Chapter 1 key set tied to
actual scenes/camera distance; synchronise brows/lashes/lids/
eyeballs so keys do not tear the assembled read.

Relative shape keys (blendshapes/morphs) on a Basis neutral.
Small set, combinable; Elyra needs restraint, not a VTuber
52-key set.

Minimum set: blink L/R (+both), brow up, brow down/furrow,
mouth smile small, mouth open (jaw), mouth wide, mouth round,
mouth closed/pressed, eyes narrow, eyes wide. Add visemes
(A/E/I/O/U + closed) only if voiced dialogue close-ups ship.

Rules:

- Basis = flat neutral android. Soft/human expressions are
  keys blended in later chapters; do not remodel Basis.
- Keys combine additively: test smile+blink, brow+mouth
  combos for clipping (lashes, teeth, mouth bag).
- Mouth interior: simple dark bag + optional teeth strip;
  tongue only if close-up dialogue proves need.
- Corrective keys where combos clip; name keys by function
  (blink_L, brow_up), not by emotion, so animation can mix.
- Export check: shape keys survive GLB export/import into
  Blazium and are addressable from code — prove in-engine,
  do not assume (05 rig/animation owns the proof).

## 7A. Mouth making — mesh vs texture, interior, lip sync

Research 2026-12-29. Docs only; mouth production NOT RUN,
MC work timeboxed by user. Elyra default = **hybrid**:
small real mouth mesh (loops + bag) for open/speech shapes
+ painted mouth line/lip tint in texture (141) for the
closed/rest read. Neither pure route wins for 3D detailed
anime at phone distance.

### Route choice

| Route | What it is | Use / fail |
|---|---|---|
| Painted only | Mouth line/open shapes drawn in face texture, swapped by UV offset/atlas or texture-transform | Cheapest, crisp anime line, no deformation. FAILS profile/three-quarter (flat, slides), cannot open with jaw, every expression = new drawing, resolution-bound. OK only if face never seen close/profile and mouth never opens |
| Decal patch | Separate transparent patch duplicated off face surface, mouth drawing opaque, rest alpha; swap atlas cells | Neptunia-style 2D expressions on 3D; sharp shapes, easy swap. Risks: alpha sorting/z-fight offset, patch edge in profile, flat in close-up, extra material/draw. Candidate for dialogue close-up accents, not sole mouth |
| Mesh only | Lip loops + mouth bag + teeth/tongue, shape keys/jaw bone | Real open/round/wide, profile correct, lip sync possible. FAILS anime read if lips modelled realistic/full: reads doll/realistic, heavy loops, interior cost. Keep lips minimal: thin lip roll, no full realistic lip volume |
| **Hybrid (Elyra)** | Minimal mesh mouth + painted line/tint; mesh carries open shapes, texture carries rest line | Best detailed-anime read + speech. Cost: line must track mesh corners in every key (paint in Basis UV, check keys do not stretch line into smear) |

Decision rule: closest planned camera decides (§3). Gameplay
only = hybrid minimal. Dialogue close-up = hybrid + teeth
strip. Portrait = 122, not this mesh. Painted-only is a
budget cut needing user look verdict, never silent.

### Rest mouth (Basis)

- Small, flat-neutral android (§2): short near-straight line,
  width ~0.6–0.8 eye widths (§3), corners level/slightly
  down, no smile in Basis. Softness = keys, later chapters.
- Upper lip almost no volume; lower lip tiny roll catching
  one highlight. Lip colour: muted, close to skin, detailed
  material (141) — saturated/red lips = wrong character
  unless locked art says so.
- Mouth sits ~1/3 nose-base→chin; too low = long chin/old,
  too high = child. Check with hair on: fringe/side locks
  change apparent mouth position.
- Corners are identity: sharp tiny corner ticks painted,
  mesh corners must not pinch to points when keys blend.

### Topology + interior

- 2–3 concentric loops (§5), innermost rolls into a closed
  **mouth bag**: extrude inner loop back, scale up to cavity,
  cap closed. Open jaw must never show through head/backfaces.
  Bag material dark desaturated red-brown, roughness high,
  no emissive; test darkest Chapter 1 light (glowing mouth
  interior = FAIL; shadow/light leak check in-engine).
- Teeth: one upper strip (curved band, slight individual
  separation painted, not modelled per tooth) rigid to head;
  lower strip only if close-up proves need, rigid to jaw.
  Relaxed open mouth shows a little upper teeth; teeth too
  high/big = grin/horror. Check profile: arches must not
  poke through lips.
- Tongue: low rounded form inside lower arch, only if
  dialogue close-up/open shapes expose empty bag. No tongue
  for gameplay-distance mouth; empty dark bag reads fine.
- Jaw: bone (144) carries big open; shape keys carry lip
  shape (wide/round/pressed). Do not force whole lower face
  down in a key if jaw bone exists — double-open chin leak.
  Lower teeth/tongue/bag-lower follow jaw; upper teeth/bag-
  upper follow head; bag seam must stretch, not tear.
- Separate parts allowed: teeth, tongue, decal patch.
  Lip skin stays one continuous surface, one face owner (§1).

### Shape keys + lip sync sets

Build in tiers; stop at tier the shipped scenes need.
Keys relative, named by function, model at full strength
(short sounds never reach full weight in a mix).

- **Tier 0 (Chapter 1 gameplay):** `mouth_open` (jaw),
  `mouth_smile_small`, `mouth_pressed`, `mouth_wide`,
  `mouth_round`. Plus blink/brow set §7. No visemes.
- **Tier 1 (voiced/close dialogue):** 5 anime vowels
  VRM-style `aa ih ou ee oh` (A/I/U/E/O). This is the anime
  standard (VRoid/VRM presets); consonants mixed from
  vowels + pressed: e.g. PP/B/M = pressed/closed, FF =
  ih+ee small, CH/SH = ou small + wide. Add a little `aa`
  to vowels to drop jaw. Cap each weight ≤1; extrapolating
  past 1 pushes jaw past chin in profile.
- **Tier 2 (only if lip-sync tool demands):** 15-viseme
  MPEG-4/Oculus set `sil PP FF TH DD kk CH SS nn RR aa E
  ih oh ou`. More shapes, more mix testing; justified for
  close-up voiced cutscenes, waste for gameplay distance.
  Never ARKit 52 for Elyra: face-tracking set, wrong tool.
- Elyra restraint: `aa` smaller than VTuber norm (flat
  android delivery), smile small, no grin/laugh keys in
  Chapter 1 unless scene script demands. Expression arc:
  same keys, lower weights early, fuller later.
- Mix tests mandatory: smile+aa, pressed+brow_down,
  round+blink, wide+smile — check corner pinch, teeth
  clip, bag tear, painted line stretch.

### Driving it (Blazium, proof owed)

- Shape keys export as glTF morph targets; Blazium/Godot
  `MeshInstance3D.find_blend_shape_by_name()` +
  `set_blend_shape_value(idx, 0..1)`. Cache indices once,
  never name-lookup per frame. Prove names/weights survive
  GLB import in-engine (F3, §7) — do not assume.
- Lip-sync timing: offline cues from audio (viseme timeline
  or hand-keyed waveform) baked to animation/code data;
  runtime mic analysis is not a Chapter 1 need. Smooth
  weights (attack/release) so mouth does not pop per phoneme;
  silence returns to Basis/pressed, not frozen open.
- Dialogue system owns when mouth moves; combat/idle clips
  must not fight mouth keys (145 layering). Mouth keys are
  additive over body animation, brows/eyes separate layers.

### Mobile cost

- Cost drivers: morph count × face verts (each key stores
  per-vertex offsets; file + GPU blend cost), extra parts/
  materials (teeth/tongue/decal = draw calls), alpha patch
  overdraw. Keep face verts lean outside rings (§5), Tier 0
  keys first, one mouth material family, no per-tooth mesh.
- LOD: far LOD may drop teeth/tongue/decal and freeze mouth
  keys; never drop bag (open-mouth hole at any distance).
- Measure on device (NOT RUN): mouth keys at gameplay +
  dialogue framing, FPS with all keys blending, texture
  line sharpness on phone screen. Budget numbers unproven
  until then — report counts, do not invent caps.

### Mouth QC (add to §9)

- [ ] Rest line: small, level, muted; adult/flat read,
      bare + hair-on, front/three-quarter/profile
- [ ] Open/wide/round/pressed at 100% + mixes: no corner
      pinch, bag closed, teeth/tongue no clip, jaw no leak
- [ ] Painted line tracks mesh in every key, no smear/
      double line; decal (if used) no z-fight/sort error
- [ ] Interior dark in darkest scene light, no glow/hole
- [ ] Tier set matches shipped scenes; names/weights proven
      in Blazium from GLB, indices cached
- [ ] Reads at gameplay camera; close-up detail only where
      dialogue framing proves need

## 8. UV, texture, material/shading handoff to 141 (NOT RUN)

- Face gets the highest texel share on the character; UV
  island symmetric where possible, seams at hairline/under
  jaw/behind ears, never across cheeks.
- Painted marks (nose line, mouth line, brow if painted,
  subtle seams) live in texture; geometry carries silhouette
  and deformation only.
- Detailed-anime default: detailed skin/eye/lash material,
  normals, roughness/gloss, lighting proof in-engine. Raw
  light-dot-product can give ugly nose/cheek shadows; optional
  fixes only if proof justifies: shifted shade threshold /
  reduced shadow receive, smoothed/proxy normals, SDF face
  shadow. MToon/toon is not the chosen look. Outline must not
  thicken lashes/brows into blobs.
- Eyes often unshaded/emissive-leaning so crimson reads in
  shadow; test in darkest Chapter 1 lighting, not studio HDRI.

## 9. QC checklist (grey-wire gate)

PASS requires all; any FAIL = fix loop, not texture cover-up.

- [ ] Orthographic front/side/both three-quarter grey + wire
      and no-wire, same renderer/camera/FOV/framing/light,
      numbered; reference overlay + measurement sheet;
      candidate version/hash, head-to-body scale, neck/scarf/
      halo relation, bare + hair-on paired sheets
- [ ] Adult read: not child/doll/mask; jaw/cheek/chin per §3
- [ ] Eyes level, almond, gap ~1 eye width, crimson identity
      noted for texture stage (grey stage: shape only)
- [ ] Far eye survives three-quarter; profile line clean
- [ ] Eye/mouth/nasolabial loops present, poles parked,
      quads on deforming areas, mouth bag closed
- [ ] Blink closes fully without lash clip; jaw opens without
      hole; smile/brow keys combine without clipping
- [ ] No ear units, robo seams subtle, no panel/mask face
- [ ] Reads at gameplay camera; close-up ring detail noted
      as texture job, not geometry debt
- [ ] Parts/interfaces frozen: socket, brow, lash, neck seam
      positions recorded for hair (142) + rig (144)
- [ ] Tris/parts/dims reported; retopo/decimate debt stated,
      not hidden
- [ ] F1 user identity verdict recorded before F2/F3/texture/
      rig spend; F2/F3 items above NOT RUN until then

## 10. Sources (summarised, own words)

- Anime face proportions/construction: Bio Rust face
  proportions guide — https://biorust.com/tutorials/face-proportions-anime/
  and Animefacelab head proportions —
  https://www.animefacelab.com/tutorials/how-to-draw-anime-head-proportions/
- Landmark poly-model route (eye/mouth rings, mouth sack,
  iris rings, flat-material eyes): Build an Anime Character
  wiki — https://www.build-an-anime-character.wiki/blender/Build-An-Anime-Character-make-anime-girl-in-blender
  and https://www.build-an-anime-character.wiki/blender/Build-An-Anime-Character-making-an-anime-character-in-3d
- Face topology loops/poles/budgets: CADA face topology guide —
  https://cada-edu.com/guides/face-topology-for-games-edge-loops-poles-and-low-poly-heads
  and VSQUAD face topology guide —
  https://vsquad.art/blog/articles/modeling-guide-to-achieving-good-face-topology/
- Shape keys/expressions/visemes: Blender shape-key facial
  animation guides — https://blenderdeluxe.com/en/3d-design/blender-52-shape-keys-and-facial-animation-step-by-step-1144
  and https://blender.megistestudio.com/blog/add-facial-expressions-and-lip-sync-to-a-character-in-blender/
- Separate face submeshes + blendshape structure (VRoid):
  https://ordinaryanimator.com/blog/copying-blendshapes-in-unity-with-a-script
  and https://ordinaryanimator.com/blog/changing-facial-expressions
- Mouth routes/visemes (§7A): VRM expression presets
  aa/ih/ou/ee/oh + expression-vs-blendshape indirection —
  https://vrm.layla-network.ai/guides/vrm-expressions and
  https://github.com/vrmxt/Extended-VRM-Specs/blob/main/references/face-expression-systems.md
  ; 15-viseme set + 5-vowel mixing weights —
  https://docs.inworld.ai/tts/capabilities/lipsync and
  https://docs.lokutor.com/guides/game-asset-pipeline
  ; shape-key lip sync workflow (topology first, jaw vs key) —
  https://blender.megistestudio.com/blog/add-facial-expressions-and-lip-sync-to-a-character-in-blender/
  ; mouth interior bag/teeth/tongue build —
  https://styly.cc/tips/make_in_to_the_mouse/
  ; decal-patch 2D mouth on 3D anime (Neptunia-style) —
  https://www.instagram.com/reel/DWCWP29kgrX/
  ; Godot blend-shape driving —
  https://docs.godotengine.org/en/4.0/classes/class_meshinstance3d.html
- Face shading options (threshold/SDF, MToon — optional only,
  toon look rejected 2026-12-29):
  https://neewteb.itch.io/faceshade-sdf-baker/devlog/1876853/why-raw-ndotl-looks-wrong-on-anime-faces-and-how-a-threshold-texture-fixes-it
  and https://dwango.github.io/en/vrm/univrm/shaders/mtoon/
