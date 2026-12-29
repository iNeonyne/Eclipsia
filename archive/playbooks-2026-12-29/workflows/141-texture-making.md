# 141 — Texture Making: UV, Paint, Bake, Atlas, Emissive & QC

> Locks: **3D detailed anime (user 2026-12-29; supersedes HD-2D sprite + 3D-toon options; BOUNDARIES PB-D1–PB-D15, PB-D1 amended 2026-12-29)**, RED telegraphs, Unity URP proof, Android-only. Data as of 2026-12-29, web-researched; re-verify licences/free tiers before use (136).
> Owner: texture making for 3D character/hero parts + texture-source choice; prop bake checklist = 134, Marmor packaging = 139, mesh routes = 138, part split = 140, hair mesh = 142, face mesh = 143, Blender craft = 12, import = 41, art review = 126. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Status: **Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0.** Texture production NOT RUN (user 2026-12-29: textures later, finish mesh first); prep only, no Gate/final credit.

Texture is **last**, never first. A texture on an unapproved mesh
is disposable candidate work. Done (100%) = named conformance checks no-FAIL + maker
conformance packet (126; no independent art-QC gate, PB-D14) +
integrated + user's look verdict (final); a painted candidate
is never shown as done.

## 1. Gates and lane rules (hard)

1. **Mesh-pass gate:** grey mesh approved + frozen by hash before
   UV/paint/bake polish (139 §2.3, 140). Approver: user look
   verdict for hero/identity (Elyra MC), coordinator vs kit spec
   for props. Mesh changes after UV = UV/paint rework; price it
   before approving the change.
2. **M2 = meshes only** (user 2026-12-29): M2 works only on 3D
   model meshes, **no textures**, and does not send/show a mesh
   unless it passes **90% of QC and reviews** — ≥90% of
   applicable checklist items and **zero hard-lock failures**
   (90% is a send threshold, not PASS/done). Lane A owns final
   UV/paint/bake, later, after the mesh gate, unless a ticket
   explicitly assigns provisional UVs to M2. Do not ask M2 for
   textured previews; grey + wire only.
3. **Textures later** (user 2026-12-29): until the user restarts
   texture production, this playbook is prep only — no painting,
   no downloads into the game tree, no integration.
4. One texture owner per asset/atlas. Parallel lanes split by
   part (140), never by splitting one UV sheet between painters.

## 2. Route pick — what kind of texture

| Route | Use | Maps shipped |
|---|---|---|
| A. Hand-painted detailed anime | Elyra MC, 3D detailed-anime hero parts | Albedo; emissive where glowing; roughness/metallic/normal only where material/detail justification is recorded per part; AO multiplied subtly or separate only if justified |
| B. Palette / trim sheet | Town kit, repeated trims, clutter | One shared sheet, many meshes |
| C. CC0 PBR set, restyled | Town surfaces: wood, stone, fabric, roof, ground | Albedo (+normal/roughness only if justified, 134) |
| D. High→low bake | Sculpt detail must survive on low-poly | 134 checklist owns this |

Default Eclipsia look is **3D detailed anime**, detailed/slick,
normal palette, blue allowed. Town surfaces must match that
material language: simplified detail, controlled palette,
readable material separation; raw photoreal PBR is never the look.

**Style/keyframe gate before full painting:** record material/
shader model (gl_compatibility PBR vs custom, outline yes/no,
rim/hair-highlight, roughness ranges skin/cloth/gold/crystal/
hair, painted vs lit shading), lock one Elyra keyframe/material
board, get user's look verdict, record palette swatches/hex +
material examples from it. Only then paint the full part set.
Baked shading must not double-darken under engine lighting. Photoreal CC0 sets are raw material, not the look:
recolour/paint over toward the palette, simplify noise, check at
gameplay size — raw photo texture on a stylized town reads wrong.
Normal/roughness maps must be justified per asset (134 §1);
albedo-only is the town default, extra maps embed in the GLB.

## 3. Elyra MC texture list (when production starts)

Separate parts stay separate (140); each gets its own UV/paint
pass, shared atlas only where §5 says so.

**Current MC state (2026-12-29): integrated mesh candidate only,
no weapons for now.** Not mesh-pass approval, not frozen by hash,
not final; UV/paint polish blocked until mesh-pass gate passes
and approved hash is recorded. Before painting, fill per part:
status (candidate/integrated candidate/parked/mesh-pass hash) +
geometry already present | texture must add | must not duplicate
(e.g. dress seams, halo glyphs, boot chevrons, scarf tatter:
geometry vs alpha vs both — decide, never double-detail).

| Part | Texture job | Notes |
|---|---|---|
| Skin/face | Hand-paint detailed skin (not flat fill), crimson almond eyes + ring detail (close-up), brows, nose/mouth marks; no face seams unless in locked art/approved (143) | Face is identity: highest texel share; no photo skin, no purple eyes |
| Hair | White bob: detailed base + painted clump shading/strand detail/gradient, fringe line | Hair candidate done 2026-12-29, separate candidate only (142), not texture-approved; solid sculpted clumps, alpha only if frozen mesh has card/tip geometry |
| Dress | Black fighting gown, minimal gold trim, purple **inside lining only**, diagonal wrap/princess seams painted or geometry | No centre front panel; black hems, no white/grey lining edge |
| Scarf | Purple mourning scarf, tattered tail edges (alpha cutout if needed) | Purple only here + dress lining; never purple outlines/trim elsewhere |
| Gloves | Black cloth + gold trim rings | Fingers must read at game size |
| Boots | Armoured thigh boots: dark plates, knee shield, chevron trim | Heel/toe silhouette is mesh, not paint |
| Halo | Muted antique gold, glyph blocks/rivets; slight emissive | Detailed broken segmented halo approved as candidate (user 2026-12-29); canon full→damaged→break unresolved |
| Daggers — **PARKED** | Pure-crystal blades, glowing white cracks = emissive map, wrapped grip | No weapons in current MC; no dagger UV/paint/bake/budget/QC until user unparks; separate, never fused to hands |
| Spine | **3 short blue cores, upper-back only, back view only** + gold bezels, emissive | Nothing blue front/side; robo feel subtle, not dominant |

Paint order per part: base colours → material separation →
large shading shapes → details/line work → emissive → AO
multiply (subtle) → game-camera check. Detailed-anime rule:
albedo carries base colour, material separation and controlled
painted detail/gradient; not flat toon banding, not a pre-lit
photograph; shadow colour shifts cool, never pure black fill.

## 4. UV unwrap rules

1. Seams where nobody looks: under jaw/hairline, behind ears,
   inside arms/legs, sole of foot, back/under eave/inside well,
   on hard edges and material borders. Sharp edge = split
   normals = split UVs; never a hard edge inside an island.
2. Manual seams + Angle Based unwrap for characters/organic;
   Smart UV Project only for hard-surface clutter. Straighten
   trim strips to clean rectangles (Follow Active Quads) so they
   tile along U.
3. **Texel density locked before painting** (§5). Average island
   scale, then pack; checker texture must show square, same-size
   squares across parts that share a sheet or sit side by side.
   Face/hero detail gets a written exception (bigger share),
   not silent drift.
4. Padding: ≥8 px at 1024, ≥16 px at 2048 between islands,
   **plus edge dilation** into the margin, so mips pull edge
   colour, not neighbour/background. Atlas cells same rule.
5. Mirrored/overlapping islands: bake with one side offset +1 U
   outside 0–1, move back after; asymmetric detail (writing,
   scars, left chassis reveal) forbids mirroring that part.
6. One UV set by default. UV2 only by recorded decision
   (lightmaps), never "just in case". Tiling material gets its
   own texture — never inside an atlas cell (repeat wraps the
   whole atlas); trim strips tile along U only.
7. UV before final sculpt detail where possible: sculpting after
   UV stretches islands, worst on cheeks/forehead and joints.
   Re-check stretch after any mesh fix pass; freeze UVs with the
   mesh hash at the gate.

## 5. Atlas, trim sheet, palette — budgets (mobile)

- **Atlas** = many unique islands on one image (props set, MC
  small parts): fewer materials/draw calls, cannot tile, padding
  rule §4.4. **Trim sheet** = horizontal tileable strips (bands
  of 64/128/256 px) reused at any length: architecture/kit.
  **Palette texture** = tiny flat-colour blocks UV islands park
  on: clutter, instant recolour. Real kits combine two.
- Town texel density is locked **128 px/m** (04/134). Hero/MC
  parts are judged at actual gameplay camera + defined close-up
  (exact framing TBD/NOT RUN — do not reuse HD-2D 256×384 cell),
  not by town density; give face/hair/halo the pixels, keep
  dress/scarf/boots efficient. Per-part table before painting:
  status, albedo/emissive/roughness/normal sizes (or none),
  shared/separate sheet, master vs ship size, justification;
  summed current-MC total excluding parked daggers.
- Sizes are power-of-two. Starting points, justify deviations:
  MC face/skin 1024², dress 1024², scarf 1024² (each, not
  shared, unless table says shared), hair 512–1024² by close-up
  coverage, gloves/boots 512² each, halo/spine 256–512²
  (emissive small; parked daggers excluded from current budget);
  town prop atlas 256²/atlas (139), trim sheet 1024² max until
  device proof says otherwise. Author at 2× only if a master is
  kept outside the game tree; ship size is the budget.
- Memory math before adding a map: RGBA + mips ≈ size² × 4 ×
  4/3 bytes uncompressed (1024² ≈ 5.3 MiB, 2048² ≈ 21 MiB);
  VRAM compression (ETC2/ASTC on Android) cuts this hard but is
  lossy — judge compressed, in-engine, not the PNG. No hard RAM
  cap (user rule): target 12 GB phone class, optimise/stream,
  prove on device. Device/FPS = NOT RUN until run.
- glTF channel packing: metallic-roughness G=roughness,
  B=metallic; AO in R if packed (ORM). Albedo/emissive sRGB;
  normal/roughness/metallic/AO Non-Color (linear). Wrong colour
  space = ruined map, check before bake/paint export.

## 6. Paint and bake steps

1. **Block colours first** in Blender Texture Paint (Fill per
   island/region) or Marmor painting for props; catch silhouette
   and lock conflicts (purple where it must not be, centre
   panel, gold overload) before detail. Active image node is
   the paint/bake target — wrong active node = strokes vanish.
2. **Bake AO** (Cycles) from the approved mesh; multiply subtly
   (≤~30%) into albedo or ship separate only if justified.
   Bake with neighbouring parts present for contact shading
   (scarf on dress, boots on ground contact) or exploded apart so parts
   don't project onto each other — decide per asset, record it.
3. **Normal bake only route D** (134): cage/extrusion ≈1–2% of
   object size to start; too small = missing patches, too large
   = smeared projection; tangent-space OpenGL (+Y) for
   glTF/Blazium, verify swizzle on a test cube first.
4. **Emissive separate small map**: spine cores, dagger cracks,
   halo glow, lamps/windows. Emissive judged at night/in-engine
   with bloom state recorded, and must read with bloom off/reduced
   too; flat emissive colour + strength beats a big map where
   detail is uniform.
5. Alpha: cutout preferred over blend (sorting/overdraw);
   scarf tatters (and hair tips only if card geometry exists)
   are cutout candidates, test edge
   haloing against sky and dark interiors.
6. Export GLB with embedded textures, self-contained (external
   texture paths = FAIL, well lesson 139). Audit: map list,
   sizes, colour spaces, material count, file size vs brief.

## 7. Free texture sources (verified 2026-12-29)

Raw material for route C and reference; MC stays hand-painted.
Re-verify licence on the official page before shipping use (136);
record source + licence + date in the asset README.

| Source | Licence (official page) | Use / caution |
|---|---|---|
| Poly Haven | CC0, commercial OK, no credit, redistribute OK | Photoscanned PBR, API, no account; restyle to palette |
| ambientCG | CC0 1.0, commercial OK, raw files in game OK | Largest PBR library; per-resolution zips |
| 3DTextures.me | CC0, commercial OK, no credit | Realistic + stylized; free tier resolution limits, check per asset |
| cgbookcase | CC0, free, no credit | Photo-based surfaces, decals |
| TextureCan | CC0, commercial OK, no credit | Decorative/tile/fabric patterns |
| ShareTextures | Custom CC0-style terms | Commercial OK but **no redistribution/hotlink/automated download** — download directly, keep proof |

Avoid for shipping: FreePBR free tier (non-commercial),
textures.com/Poliigon free assets (own licence, redistribution
bans) unless a recorded licence check approves the exact use.
Sample sheets already shown to user 2026-12-29:
`art/texture-samples/`, `art/texture-samples-others/`
(preview only, not integrated, not approved palette, not Gate 1A progress, not strictly-final art).

## 8. In-engine proof (Blazium)

1. Import GLB, check materials/textures survived: albedo,
   emissive, alpha mode, normal swizzle, texture compression
   (VRAM/ETC2-ASTC for 3D, mipmaps on), LOD generation state.
   Stacked LOD0+LOD1 in one GLB renders overlapping (139) —
   default single LOD + engine Generate LODs unless proven.
2. Screenshot at gameplay camera + close-up, day + night, same
   renderer for comparisons (user rule), in idle/walk/combat
   poses front/side/back. Judge: palette, purple scope, emissive
   strength (bloom on/off), seam lines, mip bleed, anisotropy at
   grazing angles, checker density beside neighbours, UV stretch/
   seam opening/face distortion/texture swimming in motion, blue
   spine cores unreadable from front/side in normal cameras.
3. Count draw calls/materials in-engine; texture memory from
   the import, not the source PNG. Device install/FPS/touch
   remain NOT RUN until actually run on the phone.

## 9. QC checklist (texture pass)

- [ ] Mesh gate hash cited; UVs frozen with it; no post-gate
      mesh change without rework price recorded.
- [ ] Texel density/size per part matches brief; checker square
      and even; padding + dilation present; no island overlap
      except recorded mirrors.
- [ ] Locks: purple only scarf + dress lining; crimson eyes;
      3 blue spine cores back-only; no centre panel; minimal
      gold; black hems; weapons absent (parked daggers separate
      if unparked); robo subtle.
- [ ] Colour spaces correct; channel packing correct; emissive
      separate and night-checked; alpha cutout edges clean.
- [ ] GLB self-contained, embedded maps audited, size/material
      count in budget; source licences recorded (route C).
- [ ] In-engine day/night screenshots at game size; seams,
      mip bleed, compression artefacts checked; draw calls
      counted. Device verdict separate, NOT RUN until run.
- [ ] Conformance packet (126) + user look verdict (final)
      before "done"; candidate never presented as final.
- [ ] Layered paint masters/bake sources kept outside shipped
      tree, named asset/part/version; source, mesh hash, UV
      version, export date, licence/provenance in asset README.

## 10. Sources (summarised, not copied)

- Stylized/hand-painted character texturing, AO multiply
  (toon-gradient parts = historical technique only, toon look
  rejected 2026-12-29): https://bitsoulhosting.com/marketplace/blog/stylized-texturing-game-characters-blender-substance-painter
- Anime character order (face→hair→clothes, UV before sculpt,
  base colours→features): https://www.build-an-anime-character.wiki/blender/Build-An-Anime-Character-make-anime-girl-in-blender
- UV seams/texel density/packing/ORM packing:
  https://github.com/roble3/cc-blender-skill/blob/HEAD/knowledge/06-uv-texturing/00-overview.md
- Blender texture paint setup/brushes:
  https://bitsoulhosting.com/marketplace/blog/blender-texture-painting-game-artist-workflow
- Trim sheet vs atlas vs palette, padding, texel density:
  https://3dtexel.com/trim-sheets-texture-atlases-the-game-environment-workflow/
  and https://savedpixel.com/blog/trim-sheets-vs-texture-atlases-vs-palette-textures/
- Bake prep, cage/extrusion, margins, map colour spaces:
  https://www.skillopedia.ai/skills/blender-texture-baking
  and https://skillmd.com/skills/anthonyhanba-boop/blender-texturing-baking.md
- Godot texture import/compression (ETC2/ASTC, VRAM, mipmaps):
  https://docs.godotengine.org/en/4.2/classes/class_resourceimportertexture.html
- Licences: https://polyhaven.com/license and
  https://docs.ambientcg.com/license/ (official); 3DTextures.me,
  cgbookcase, TextureCan, ShareTextures terms as §7 — re-verify
  on official pages before shipping use.
