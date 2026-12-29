# 142 — Anime Hair Mesh: Sculpted Clumps, Cards, Curves & QC

> Locks: **3D detailed anime (user 2026-12-29; supersedes HD-2D/toon; BOUNDARIES PB-D1–PB-D15, PB-D1 amended 2026-12-29)**, RED telegraphs, Unity URP proof, Android-only. Data as of 2026-12-29, web-researched; re-verify tool/licence claims before use (136).
> Owner: anime hair mesh route/build/QC for 3D character candidates; image→3D = 138, part split = 140, texture = 141, face = 143, Blender craft = 12, rig/bones = 144, import = 41, art review = 126. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Status: **Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0. Hair candidate done, FAIL not 1-to-1** (below); attach/texture/rig/integration NOT RUN; user's look verdict decides.

Anime hair is **designed shapes, not fibres**. A candidate is
never done: done = named conformance checks no-FAIL + maker
conformance packet (126; no independent art-QC gate, PB-D14) +
integrated + user's look verdict (final). Grey mesh silhouette is judged
before colour, texture, rig or physics spend.

## 1. Route pick

| Route | Use | Cost / trap |
|---|---|---|
| A. Solid sculpted clumps (default Elyra) | Anime/toon hero, short bob, mobile | Opaque, no alpha sorting/overdraw; needs clean silhouette + painted shading (141) |
| B. Curve locks → mesh | Fast shaping in Blender, tapered locks, iterate | Convert + clean overlaps; bevel profile decides ribbon vs tube read |
| C. Hair cards (alpha ribbons) | Wispy tips, long/flowing hair, realistic-stylized | Alpha cutout only by default; blend = sorting/X-ray risk, overdraw on mobile |
| D. Particle / hair-curves groom | Reference/styling guide, bake source | Never ship strands; export disappears or explodes tris — convert to A/C |
| E. Generator/VRoid hair | Reference or candidate start (138) | Fused/dense, licence + cleanup; never identity proof |

Default: **A, shaped with B**. Cards only where solid tips read
too blunt at gameplay size, recorded per part. Marmor/Sculta are
not hair sculptors (139); Blender CLI is the hair tool. No
Blender MCP (user rule).

## 2. Elyra locks (current MC candidate)

- Short **white bob**: fringe, side locks, back bob volume;
  adult woman, hood down/off, no ear units.
- Separate parts (140): hair cap/base, fringe clumps, left/right
  side locks, back mass — never fused to face/body skin.
- Clearance, checked in grey wire front/side/back/iso:
  detailed broken segmented halo above crown (no clip, no
  touching), purple scarf cowl at neck/jaw (side locks end
  clear or tuck deliberately, never intersect), eyes/brows
  uncovered by fringe at gameplay size.
- **Candidate state (2026-12-29):** Blender solid clumps
  v1 53 parts / 8,248 tris; v2 fix 56 parts / 8,620 tris,
  grey + wire. **FAIL:** centre hairline gap, smooth back dome,
  blocky/sawtooth fringe, icicle-ish tips, not 1-to-1. Not
  attached/integrated/textured/rigged/final. Attach only after
  MC mesh merge locks, else fit work is redone.
- Robo subtle, crimson eyes, purple only scarf + dress lining
  (141): hair stays white/cool-shadow, no purple hair tint.

## 3. Build steps (Blender, solid clumps)

1. **Cap first:** duplicate/separate top head faces, scale out
   slightly, smooth; cap hides scalp gaps under clumps and is
   the root surface. Split cap along part line if flow differs.
2. **Big shapes first:** 10–30 main locks for a bob — back mass,
   side locks, fringe groups. Silhouette reads front + side
   before any small strand detail. Mirror for symmetry, then
   break symmetry deliberately (part, one longer side lock).
3. **Curve locks:** Bezier root→tip, bevel depth/profile for
   ribbon thickness, radius taper to a sharp-ish point; vary
   length/width/tilt per lock. Or extrude a leaf profile along
   the lock for direct mesh control. Keep roots buried in cap.
4. **Sculpt pass:** smooth/flatten clump faces, sharpen tips,
   carve 2–4 groove lines per large clump max — grooves are
   shading guides, not strand simulation. No icicle fringe,
   no helmet dome, no fin planes.
5. **Convert + clean:** curves → mesh, apply modifiers, remove
   internal overlap faces where cheap, weld cap seams, check
   normals outward, no non-manifold/boundary surprises in
   inspect. Keep clumps as separate objects/parts for rigging
   and edits; join only at export if draw calls demand it.
6. **Retopo/decimate to budget** (§5) preserving tip points and
   fringe edge; quad loops along lock length where bending is
   planned (§7), triangles fine on rigid cap/back mass.

## 4. Hair cards (only if route C approved)

- Card = curved ribbon strip, 1–3 width segments, length
  segments only where it bends; roots under solid cap/clumps,
  tips alpha-tapered. Layer: dense opaque base → mid volume →
  fringe/side wisps; no bald gaps at rim light.
- One shared atlas (141): clump strips root-at-top, tip-at-
  bottom, alpha + root-to-tip gradient; bake strand clumps
  orthogonally in Blender instead of hand-painting strands.
- Alpha **cutout**, two-sided, depth-write on; blend only with
  recorded sorting proof in-engine. Test against sky, dark
  interior and scarf purple for edge haloing.
- Cards never carry the whole bob silhouette on mobile;
  solid base + card wisps beats all-card overdraw.

## 5. Topology and mobile budgets (provisional)

Stricter budget wins until device proof (BOUNDARIES); numbers
are proposals, not facts. Device/FPS NOT RUN until run.

- Elyra hero hair provisional cap: **≤6,000 tris total** solid
  clumps **including** cards and outline hull if used (cards
  ≤2,000 of that total, one ≤512² atlas, 141). **Current v2
  8,620 tris breaches cap by 2,620 (+43.7%): FAIL.** Next pass
  must cut ≥2,620 tris (back-mass/interior/small-clump segments
  first) or get a formally amended cap with total-MC allocation;
  device proof NOT RUN either way. Outline hull on v2 ≈17,240
  tris: forbidden unless counted inside an amended cap.
  NPC hair ≤1,500 tris, palette/flat colour.
- One material, one draw-call target for hair. Distinguish
  locks vs objects vs exported surfaces/draw calls: candidate
  53→56 parts risks up to 56 draws if exported separate —
  per-part tri table + join/merge plan preserving rig groups
  required; part-count rise in a fix pass must be justified.
  Judge at actual 3D gameplay camera + close-up (framing
  TBD/NOT RUN, not HD-2D cell), not portrait zoom alone.
- No strand/particle export, no 50k-tri generator hair shipped
  raw (138 cleanup), no per-clump materials.
- LOD: drop wisps/small locks first, keep fringe + bob
  silhouette; single LOD + engine Generate LODs default (139).

## 6. UV, texture, shading (141 owns detail) — NOT RUN

Textures later: do not UV-freeze/paint/custom-normal/judge
highlight until grey-wire silhouette passes reference checks
and mesh locks. Freezing now would lock a failed mesh.

- UV per clump island, root→tip along V, straightened strips;
  mirrored locks share UV only if shading is symmetric.
  Padding + dilation per 141 §4; freeze UVs with mesh hash.
- Paint (detailed anime, not flat toon): white base, cool
  shadow shapes (hue-shifted, never grey/black fill), strand/
  groove detail, root shadow under fringe/cap edge, tip
  lightening, controlled gradients. Angel-ring highlight is a
  painted/ramp band that
  follows the skull, not specular — place it deliberately.
- Custom normals: project/blend clump normals toward a skull
  proxy sphere so the highlight band stays continuous across
  clumps instead of shattering per lock. Verify in-engine;
  Blender-only shader tricks that GLB cannot carry are FAIL.
- Toon ramp/outline must survive Blazium import (141 §8);
  judge day/night at gameplay size, same renderer for compares.

## 7. Rig and motion (after mesh lock only)

- Rig after mesh + hair fit lock; weights before that are
  disposable. Cap/fringe roots = head bone rigid; side/back
  lock tips get 2–3 bone chains only if motion needs it.
- Weight paint root→tip gradient: root 1.0 head, tip blends
  to hair bone; no vertex with >4 influences, normalize,
  bend test head turn/nod + dash stop.
- Spring/cloth bones (VRM-style) are a later decision with
  colliders vs scarf/shoulders/halo; short bob may need none.
  Physics that clips scarf cowl or halo = FAIL, disable first.
- Separate hair parts stay separate in rig (140); never weight
  hair to face skin, never fuse locks across the part line.

## 8. Known-fail repair order (v-next)

1. Hairline first: rebuild/extend cap contact ring, bury fringe/
   side roots; check front/iso/slightly-below, no scalp gap.
2. Back mass: break dome with tapered lower edge, plane change,
   2–3 large overlapping layers — not many small parts.
3. Fringe: vary widths/lengths, taper tips, bevel front faces,
   stagger depth; no uniform blocks/icicles.
4. Budget during repair: every added part names tris added/
   removed elsewhere; return to ≤6,000 or amended cap (§5).
5. Re-review grey + wire vs frozen reference views/overlay
   (front/side/back/iso/top + gameplay camera; landmarks:
   hairline ring, fringe tip variance, back taper, side/back
   length vs jaw/shoulder) before attach/UV/texture/rig.

## 9. QC checklist (hair pass)

- [ ] Grey + wire front/side/back/iso/top + head close +
      gameplay camera, reference overlay; short bob reads;
      script/version, source/GLB hash, pivot/scale/transforms,
      per-part tris/dims, v1→v2→v-next regression table.
- [ ] Isolated candidate vs attached-after-merge QC split:
      halo/scarf/eyes/brows/hairline clearance is NOT RUN until
      rechecked on merged MC with frozen head scale/pivot/hash.
- [ ] Separate parts listed with tris/dims; inspect watertight
      or boundary state honest; normals outward; no strand export.
- [ ] Budget §5 met or deviation justified; one material;
      alpha mode cutout if cards; overdraw considered.
- [ ] UV root→tip, padding/dilation, texture per 141; custom
      normals/highlight checked in-engine, not only Blender.
- [ ] Rig/bend test PASS or NOT RUN stated; spring bones only
      with collider proof vs scarf/halo/shoulders.
- [ ] Conformance packet (126) + **user look verdict** (final) before done;
      candidate never presented as final/integrated.

## 10. Sources (summarised, not copied)

- Anime locks from curves/mesh, cap + 10–30 tapered locks,
  toon bands/outline: https://www.omnikit3d.com/blog/how-to-make-anime-hair-in-blender
- Solid clumps vs cards vs strands, tri budgets, alpha traps,
  card atlas baking: https://docs.mint.gg/guides/3d-hair-cards-alpha-maps-anisotropic-shading-and-realtime-glb-characters-guide
- Cards vs particles, stylized solid clusters, engine export:
  https://bitsoulhosting.com/marketplace/blog/game-ready-hair-blender-particle-systems-hair-cards-engine-export
- HairMesh curves→quad locks in Blender (free add-on, verify
  version/licence before use): https://github.com/riel-gab/hairmesh
- Angel-ring highlight, proxy custom normals, three tones:
  https://3dxdev.com/how-to-make-anime-hair-material-in-blender-the-right-order/
- Spring bones/colliders, VRM hair physics model:
  https://arxiv.org/html/2610.40599 and
  https://docs.mint.gg/guides/vroid-studio-custom-anime-3d-avatars-vrm-blendshapes-and-glb-workflow-guide
