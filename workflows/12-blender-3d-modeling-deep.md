# 12 — Blender 3D Modeling Deep Reference (Eclipsia)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — Purpose and scope; The mental model (read this first); Pipeline stages and gates; Scale, proportions, pivots; Blockout craft; Topology deep dive; Hard surface vs soft surface; Bevels and normals (shading craft); Modifier catalogue (what to reach for); Sculpting. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


## Purpose and scope

A deep, practical reference for learning and doing 3D modeling in Blender for
**Eclipsia**: 3D isometric dark-fantasy action RPG, Godot/Blazium,
mobile-only Android (keyboard = dev input only), stylized low/mid-poly
models with pixel-style textures.

This file deliberately does **not** repeat the asset-specific workflows:

| Already covered elsewhere | File |
|---|---|
| Elyra/cast modelling, joint loops, hair, cloak, hero budgets | `02-blender-character.md` |
| Well/stairs/house props, Briarford modular kit list, prop budgets | `03-prop-modeling.md` |
| Pixel palette, texel-density decision test, Closest/Nearest sampling | `04-pixel-textures-3d.md` |
| Rigify, weights, animation set, deform-bone export | `05-rig-animation.md` |
| Iso camera, GLB pipeline, GridMap, occlusion in engine | `01-godot-3d-isometric.md` |
| Mobile renderer, frame budgets, device profiling | `08-mobile-performance-godot.md` |

File 12 is the layer underneath all of them: **how modeling itself works** —
form, silhouette, topology, bevels and normals, modifiers, sculpting,
retopology, UVs, baking, texture paint, modular/scatter systems,
optimization, export, and the headless-Python route agents actually use on
this machine. When 02–05 say "clean topology" or "bevel hero edges", this
file explains what that means, why, and how to measure it.

> **Number discipline (same as files 02–04):** values are labelled
> **Sourced** (from the guides/docs in *Sources*) or **Eclipsia proposal**
> (a starting value to validate at gameplay zoom on device, then lock).
> A proposal is never a measured result and never canon. Canon/master
> directive win on conflict.

## The mental model (read this first)

Modeling is not "pushing vertices until it looks right". It is a sequence of
decisions, each cheaper to fix than the next:

1. **Form** — the big masses and their proportions (primary forms).
2. **Silhouette** — the outline those masses make from the game camera.
3. **Planes** — which way each surface faces; value/light follows planes.
4. **Topology** — the edge network that holds the form, deforms, subdivides,
   and unwraps.
5. **Shading** — normals decide whether a surface reads flat, round, or
   broken, often more than the geometry does.
6. **UVs + texture** — surface detail that geometry should not carry.
7. **Engine reality** — triangles, split vertices, materials/draw calls,
   LOD, collision. The GPU never sees your quads.

Two consequences that explain most beginner pain:

- **Detail cannot rescue form.** If the black-silhouette shape is wrong,
  texture and small geometry only decorate the mistake. Stylized guides
  converge on the same order: shape first, then proportion, then light,
  then colour; an asset should be recognisable as a flat black shape before
  detail is added [S1][S2].
- **Every stage has a "lock point".** Proportions lock before topology,
  topology locks before UVs, UVs lock before painting/baking. Working past
  a lock point on an unlocked stage is how evenings get thrown away
  (painting before retopo, UVs before form is final, rigging before loops
  exist — see file 02).

### Primary / secondary / tertiary forms

| Level | What it is | Eclipsia examples | Carried by |
|---|---|---|---|
| Primary | Dominant mass(es); identity at 30 m | House body + roof mass; Elyra cloak cone + bob; well ring + roof | Geometry, silhouette |
| Secondary | Supporting masses that explain function | Chimney, porch, posts, crank; scarf tails, armour skirt; stair stringer | Geometry |
| Tertiary | Surface detail | Stone courses, plank gaps, nails, cracks, moss, trim lines | Texture first, geometry only if it breaks silhouette or catches light |

Rule of thumb (proposal): roughly **1 dominant mass + 1–2 secondary masses +
a few accents** per asset, detail concentrated where the player looks
(top/eye level from iso camera), the rest kept calm [S1]. Evenly spread
detail reads as noise on a phone.

### The isometric readability budget

An isometric camera is a *fixed, known* viewing condition — use that.
Before modeling detail, compute how big things will be on screen:

```text
screen_px_per_metre ≈ viewport_height_px / visible_world_height_m
minimum_readable_feature_m ≈ 3–4 px / screen_px_per_metre
```

Worked example (proposal numbers, replace with the locked camera from
file 01): if the gameplay view shows ~14 m of world height on a 1080 px-tall
phone render, that is ~77 px/m. A 3 px feature is ~4 cm; a 1 cm bevel is
sub-pixel as geometry but can still flash as a highlight line. A published
mobile low-poly method derives the same floor from camera FOV/distance and
treats detail under ~4 px as flicker/disappearing, and front-facing
triangles under ~10 px² as merge/delete candidates [S3].

Practical consequences:

- Nothing identity-critical may be thinner than the readable floor:
  thicken posts, blades, rails, ropes, roof overhangs beyond reality [S1][S2].
- Top faces matter more than in third-person games: roofs, shoulders, hair
  crowns, well rims, stair treads are the "front" of the asset. Spend
  silhouette and UV space there; undersides usually get deleted.
- Vertical exaggeration reads well (taller roofs, longer cloak); horizontal
  fine detail compresses under the camera pitch.
- Judge at **gameplay size**, shrunk, in flat black, and in scene lighting —
  in that order. A model that only works in a Blender close-up does not work.

## Pipeline stages and gates

One asset, end to end. Each stage ends with a gate; do not proceed on a
failed gate "to fix later" — later is where it costs 10×.

| # | Stage | Output | Gate (measurable where possible) |
|---|---|---|---|
| 0 | Brief | Class, dimensions (m), tri/material/texture budget, pivot, collision plan, 2–3 references, identity features | Budget numbers written down *before* modeling (file 03 §1) |
| 1 | Blockout | Primitives at final scale, identity masses present | Silhouette recognisable flat-black at gameplay size; footprint honest for collision |
| 2 | Primary/secondary forms | Shaped masses, exaggerated where needed | Proportions measured vs reference/character height; no tertiary detail yet |
| 3 | Topology pass | Clean edge network (or sculpt→retopo, §Sculpt) | §Topology rules; tri count in budget *triangulated* |
| 4 | Shading pass | Flat / smooth-by-angle / weighted normals decided per surface | No dark smears on flat panels; hard edges read hard, curves read round |
| 5 | UV pass | Seams, islands, density, packing | Checker squares square + same size; density within ±10% of lock (proposal; cf. file 03) |
| 6 | Texture/bake | Albedo (+ emissive/AO/normal only with a reason) | Palette-locked (file 04); value read at 25% shrink |
| 7 | Cleanup | Applied transforms, welded verts, outward normals, pivot set | §QC checklist numbers pass |
| 8 | Export | GLB, one file per asset/kit piece | Re-import check: size/pivot/facing correct, no stray maps |
| 9 | In-engine QC | Blazium scene, gameplay camera, day + night, phone resolution | Independent review; label blockout/candidate/final honestly |

Routes through stages 2–3 (choose per asset, record the choice):

| Route | Use for | Avoid for |
|---|---|---|
| **Direct low-poly modeling** (box/plane modeling, modifiers) | Most props, architecture, armour, stylized characters (file 02 Route A) | Flowing organic forms you keep fighting |
| **Subdivision modeling** (cage + Subsurf preview, apply or bake) | Smooth hard-surface, hero props needing clean curves | Anything that must stay faceted/low-poly in game unless you apply + reduce |
| **Sculpt → retopology** | Organic characters, creatures, rocks, gnarled trees, statues | Crisp architecture/props (slow, mushy edges) |
| **Boolean kitbash → cleanup** | Hard-surface props with cutouts, mechanical parts | Final mesh without cleanup: booleans leave n-gons/bad flow (§Boolean) |
| **Procedural (Geometry Nodes / Array / curves)** | Scatter, fences, stairs, roof tiles, repeated modules | One-off hero shapes (setup cost > modeling cost) |

## Scale, proportions, pivots

- **1 unit = 1 metre**, Metric, unit scale 1.0. Characters, doors, stairs,
  and props share one scale reference set: 1×1×1 m cube, character-height
  capsule, doorway block (file 03 §2). Rigify assumes metres (file 02).
- **Proportions are a style decision, made once per asset class.**
  Stylized characters run ~4–6 heads tall vs 8–9 heroic (file 02);
  architecture exaggerates roof mass, post thickness, and overhang [S1].
  Write the exaggeration down ("posts 0.18 m, not real 0.10 m") so the next
  asset matches.
- **Pivot = placement contract.** Base centre for props, hinge edge for
  doors/gates, inner corner for corner pieces, ground centre between feet
  for characters (files 02/03). A wrong pivot is not fixed by engine-side
  offsets; fix it in the source.
- **Apply transforms before UV/bake/export.** Unapplied non-uniform scale
  distorts unwraps, texel density, bevel width, and bake ray distances;
  negative scale flips normals [S4]. Check: scale = (1,1,1), rotation = 0
  on export meshes (armature rest pose is the exception, file 05).
- **Asymmetry is cheap charm:** 2–5° lean on posts, slight roof sag,
  offset clutter [S1] — but never on modular connection edges, pivots, or
  anything that must snap/tile.

## Blockout craft

1. Primitives only, at **final dimensions**. If a part will be 0.18 m thick
   in game, block it 0.18 m thick; "I'll thicken later" changes silhouette,
   collision, and UVs.
2. Use Mirror (X, clipping on) for symmetric halves; Array for repeats;
   keep blockout pieces as separate objects so masses can be nudged.
3. Check three views: iso gameplay camera, front, side. Then flat-black
   silhouette at gameplay pixel size. Then next to the scale references
   and the existing reference pieces (well/stairs).
4. Name what each mass *is* ("roof mass", "cloak cone"). If you cannot name
   it, it is probably tertiary detail arriving early.
5. Gate: someone who has never seen the asset can say what it is from the
   silhouette. If not, change masses/proportions — not detail.

Common blockout failures: realistic thin parts that vanish; perfect
symmetry everywhere (reads procedural); detail-first modeling (window
frames before the house mass reads); modeling at a beauty angle instead of
the iso angle; footprint smaller than collision needs, so the finished
prop feels like an invisible wall.

## Topology deep dive

Topology = how vertices/edges/faces connect. It decides whether a mesh
deforms, subdivides, shades, and unwraps predictably. The GPU renders
triangles; quads are for *your* control during modeling/animation — you
choose which way each quad splits instead of letting the exporter guess
[S5][S6].

### Face types

| Face | Verdict |
|---|---|
| Quad (4 sides) | Default. Subdivides predictably (1→4), forms edge loops, deforms cleanly [S5][S6] |
| Triangle (3) | Legal and sometimes optimal on flat, static, non-deforming areas (armour plate, boot sole, rock facet, cylinder cap fan). Breaks loop flow; pinches under subdivision/deformation [S5][S6] |
| N-gon (5+) | Blockout/boolean intermediate only. Shades and triangulates unpredictably; **zero n-gons in an exported mesh** (proposal gate) |

Context decides strictness: a deforming hero face needs near-perfect quads;
a static background rock does not [S6]. Eclipsia is low/mid-poly stylized,
so the standard is: **quad-dominant where it bends, subdivides, or is
closely seen; deliberate triangles where they save geometry on flat/static
surfaces; n-gons nowhere in the deliverable.**

### Edge loops, flow, poles

- An **edge loop** is a ring of edges flowing through quads; loops only flow
  through all-quad paths — one triangle terminates the loop [S5].
- **Flow** should follow form and motion: rings around eyes/mouth/joints,
  along limbs and cloak columns, around a well ring, along roof ridges.
  Loops that spiral or dead-end are a defect even if the mesh "looks fine"
  static [S6].
- A **pole** is a vertex where ≠4 edges meet (3-edge "N-pole", 5-edge
  "E-pole"). Poles are unavoidable — they are how flow redirects and
  density changes — the skill is placement: flat, static, hidden areas;
  never in a bend crease, on a cheek curve, or on a silhouette highlight,
  where they pinch/star under subdivision or deformation [S5][S6].
- **Density gradients:** polygon size should change gradually. A sudden
  jump from dense to sparse creates shading steps and UV stretch. Add
  detail where curvature/deformation/silhouette needs it; flat panels need
  almost none [S6]. Every loop must earn its place: silhouette,
  deformation, hard-edge support, or UV seam — otherwise delete it.
- **Joint loops** (characters): minimums in file 02 (≥3 at elbow/knee,
  4 shoulder, 2+1 ankle, 2/knuckle). The principle generalises: anything
  that bends — cloak grid, scarf ribbon, skirt panel, tree in wind shader —
  needs loops perpendicular to the bend, spaced so the bend distributes
  instead of collapsing at one edge.

### Cylinders, spheres, curves: segment counts

Segments buy silhouette smoothness; each extra side costs tris and splits
texels. Starting proposal (validate at gameplay size; file 03 agrees):

| Diameter / role | Sides |
|---|---|
| Small clutter, rope, crank, background posts | 6–8 |
| Standard barrel, well ring, tree trunk, limbs | 8–12 (limbs 8–12, file 02) |
| Large hero curve seen close (shrine arch, big bell) | 16, rarely 24 |
| Tiny accents (nail, knob) | 6 or a box; often texture instead |

Cap cylinders with an n-gon fan only if the cap is flat and static —
otherwise inset + quad ring. Delete caps/undersides the iso camera can
never see (but keep them if the asset can topple, be carried, or be seen
from below in a cutscene — decide in the brief).

### Support loops and creases (subdivision)

Subdivision smooths everything; hard edges survive via:

- **Support (holding) loops:** extra loops close to an edge keep it crisp
  under Subsurf. Closer loop = sharper edge. Two loops (one each side)
  for a clean hard edge; this is the classic subdivision hard-surface
  method.
- **Crease value** on edges (Shift+E): cheaper, less predictable across
  exporters; fine for sculpt/multires work, risky as the only thing
  holding a game mesh edge — prefer real loops or bevels for export.
- For Eclipsia's faceted look, subdivision is mostly a *preview/high-poly*
  tool (sculpt base, bake source), not the shipped mesh. If you ship a
  subdivided mesh, its applied tri count is the budget — level 2 quadruples
  twice (×16 faces), which almost never survives mobile budgets.

### Boolean topology

Booleans (Difference/Union/Intersect, Exact solver) are fast for cutouts,
door/window holes, mechanical shapes — and leave n-gons, sliver triangles,
and vertices very close to edges. Cleanup rules:

1. Apply scale on both objects first; keep cutter geometry simple and
   generously overlapping (coplanar faces are the classic failure).
2. Never land a cut exactly on an existing edge/corner if you can avoid it.
3. After applying: dissolve n-gon interiors into quads/tris deliberately,
   merge-by-distance, check for slivers (very long thin tris shade badly
   and waste the readable-feature budget).
4. Shading rescue stack: Bevel (angle-limited) → Weighted Normal
   (Keep Sharp) hides much boolean shading damage (§Bevel & normals) [S7].
5. A boolean result that will deform or subdivide needs real retopology,
   not just cleanup.

## Hard surface vs soft surface

| | Hard surface | Soft/organic surface |
|---|---|---|
| Examples | Armour plates, mech gloves/boots, gates, lamps, architecture, crystal shards | Body, face, hair masses, cloak/scarf, rocks, trees, terrain |
| Forms | Planes, cylinders, crisp intersections, repeated modules | Tapered, asymmetric, flowing masses |
| Topology | Quads + deliberate tris; n-gons cleaned; loops support edges | Quad flow follows anatomy/form; poles hidden |
| Edges | Bevelled (1–3 segments) + sharp marking | Smooth; silhouette loops matter more than edge loops |
| Shading | Smooth-by-angle / weighted normals; flat panels stay flat | Smooth shading; watch pole pinching |
| Detail | Panel lines, rivets: texture or small geometry | Wrinkles/folds: sculpt→bake or painted shading |
| Failure mode | Dark smears on flat panels, razor edges, boolean slivers | Mushy forms, pinching, melted silhouette |

Elyra is both at once (soft body/cloak/hair + hard armour/mech parts) —
model them as separate meshes with separate shading rules (file 02 §3),
never one compromise mesh.

## Bevels and normals (shading craft)

Shading is half the model. The same geometry can read as machined,
mushy, or broken purely from normals.

### Why bevel at all

A mathematically sharp 90° edge catches no highlight and reads as cheap/
card-like at game scale; a small bevel strip facing a third direction
draws a thin highlight line that sells solidity [S1]. Bevel width
proposal: **0.005–0.02 m** on props, up to ~0.03–0.08 m on architecture
[S1][S7]; at Eclipsia's pixel density, also check the bevel against texel
size — a bevel narrower than ~1 texel may shimmer; either widen it or
fake the highlight in texture (file 04 edge-highlight rule) and skip the
geometry on background pieces (file 03).

Segments: **1** = chamfer (stylized/faceted, cheapest, usually right for
Eclipsia), **2–3** = soft rounded edge for hero hard-surface [S7]. Every
bevel segment multiplies edge geometry — bevel hero edges, not every edge.

### The hard-surface stack (order matters)

```text
Shade Smooth (object) / Shade Auto Smooth
  → Bevel modifier (Limit: Angle ~30° or Weight; Harden Normals as needed)
    → Weighted Normal modifier (Face Area, Keep Sharp ON)   ← always last
```

- **Smooth by Angle** (added by *Shade Auto Smooth* in Blender 4.1+/5.x)
  marks edges sharper than the angle as sharp, smooths the rest [S8].
  Start ~30° for stylized props; lower (20°) for faceted rock/crystal,
  higher (45–60°) for soft organic.
- **Weighted Normal** biases vertex normals toward larger faces, so tiny
  bevel faces stop dragging dark streaks across big flat panels; Keep
  Sharp preserves marked-sharp edges [S7][S8]. It must sit **below**
  Bevel/Boolean in the stack, and the mesh must be smooth-shaded, or it
  appears to do nothing [S7].
- **Bevel Weight limit** = manual control (tag only hero edges);
  **Angle limit** = automatic but bevels boolean artefacts too. Weight
  for characters/hero props, Angle for architecture kits (proposal).
- **Clamp Overlap** silently caps bevel width when a nearby vertex is too
  close (classic after booleans) — if the bevel "won't get wider", that
  is why; fix the nearby geometry instead of forcing width [S7].
- Flipped normals break everything above: Face Orientation overlay
  (blue = out, red = in), Recalculate Outside before shading work [S7].

### Flat vs smooth vs faceted

- **Flat shading** (per-face normals): deliberate faceted style — crystal
  shards, rocks, low-poly foliage. Costs split vertices (§Optimization).
- **Smooth shading**: organic/round forms.
- **Smooth-by-angle**: the default for mixed props — round where curved,
  hard where designed hard.
- Mixing flat-shaded hero pieces beside smooth-by-angle kit pieces in one
  scene looks like two games; pick per asset class and record it.

### Custom/split normals and vertex cost

Sharp edges, UV seams, and flat shading all **split vertices** at export:
one Blender vertex becomes several GPU vertices. A mesh can double its
vertex count through splits while tri count stays flat [S4]. This is
normal and often worth it — but count it (§Optimization), and do not add
gratuitous seams/sharp edges on invisible undersides.

## Modifier catalogue (what to reach for)

Modifiers are non-destructive recipes; order in the stack is execution
order. Keep the master .blend un-applied; apply on the export copy or via
exporter Apply Modifiers (files 02/03).

| Modifier | Job in Eclipsia | Watch out |
|---|---|---|
| Mirror | Symmetric halves (characters, props, buildings) | Clipping on; merge threshold; mirrored UVs share texture (file 02) |
| Array | Fence pickets, stairs steps, roof tiles, palisade | Offset must match kit grid exactly; UVs repeat per copy |
| Bevel | Edge highlights (§above) | Width vs texel size; clamp overlap |
| Boolean | Door/window cutouts, mechanical holes | Cleanup mandatory (§Boolean) |
| Solidify | Cloak/scarf/roof shell thickness | Rim faces + UVs; thickness vs collision |
| Subdivision Surface | Smooth preview, sculpt base, bake high-poly | ×4 faces per level; support loops for hard edges |
| Multiresolution | Sculpt detail on clean quad base (§Sculpt) | Base topology frozen once subdivided |
| Decimate | LODs, rock/terrain reduction, bake low-poly draft | Destroys deform flow; never the hero character mesh |
| Remesh (voxel) | Fuse sculpt blockout into one manifold volume | Needs enclosed volume; loses sharp edges/UVs |
| Shrinkwrap | Retopo onto sculpt; clothing over body | Apply scale first; offset prevents z-fight |
| Data Transfer | Copy weights/normals/UVs to accessories | Source must be final; check result per-vertex |
| Weighted Normal | Hard-surface shading fix | Last in stack; smooth shading required |
| Triangulate | Choose quad split direction before export | Keep quad master; triangulate export copy |
| Weld / Merge by Distance | Kill duplicate verts after mirror/boolean/import | Threshold too big collapses detail |
| Geometry Nodes | Scatter, procedural modules (§Scatter) | Instances must be realized or exported as data for Godot |
| Armature | Skinning (file 05) | Never applied; exporter must keep it as skin |
| Lattice / Simple Deform | Bend/taper a finished prop (bent tree, arched bridge) | Distorts UV density; re-check checker after |

**Canonical stack orders (proposal):**

```text
Prop:      Mirror → Boolean → Bevel → Weighted Normal → Triangulate (export)
Character: Mirror → Solidify (cloth) → Triangulate (export) → Armature
Scatter:   Geometry Nodes (scatter) → [Realize Instances only if baking to mesh]
LOD copy:  Decimate (ratio per LOD) → Triangulate
```


## Sculpting

Sculpting is for **form discovery on organic shapes**, not a substitute
for topology. The game mesh is still built afterwards (retopo) or the
sculpt is reduced/baked (rocks, statues).

### Choosing the sculpt system

| System | How it works | Use for | Limits |
|---|---|---|---|
| Voxel Remesh | Rebuilds mesh as even-density manifold volume at a voxel size; fuses overlapping blockout pieces [S9] | Early blockout fusion, rocks, creatures, statues | Needs enclosed volume (holes break it); softens sharp edges; destroys UVs/flow [S9] |
| Dyntopo | Adds/removes topology under the brush as you sculpt [S9] | Freeform exploration, gnarled organic detail | Uneven density, triangles; mutually exclusive with voxel remesh workflow [S9] |
| Multiresolution | Subdivision levels on a clean quad base; sculpt high, adjust proportions low [S9] | Character/creature detail after retopo; bake source | Base must be clean quads, no non-manifold; topology frozen once subdivided; >5 levels gets slow [S9] |

Eclipsia default: **voxel-remesh blockout → retopo → multires detail →
bake** for organic hero work; **direct modeling** for everything crisp.
Dyntopo only for throwaway exploration (its mesh is never the deliverable).

### Sculpt order (big to small, always)

1. **Silhouette/proportions** at lowest resolution: move/grab, clay strips,
   flatten. Check flat-black at gameplay size.
2. **Planes**: establish which way major surfaces face (brow, cheek, cloak
   folds, rock facets). Stylized sculpting is plane design, not noise.
3. **Secondary forms**: muscle/fold groups, hair lock masses, stone blocks.
4. **Tertiary detail last**: wrinkles, chips, pores — only what survives
   baking at the target texture size. Detail finer than ~2 texels at final
   density is wasted sculpting (proposal; cf. readable-feature floor).
5. **Symmetry** on for paired forms, off for final asymmetry pass
   (cloak tatters, rock damage, hair sweep) — asymmetry is identity.
6. **Masks and face sets** to isolate regions (protect the face while
   working the hair; sculpt cloak folds without moving the body).
   Voxel remesh re-projects masks/face sets/colour attributes [S9].

Brush vocabulary worth learning first: Clay Strips (build mass), Grab/Move
(proportions), Flatten/Scrape (planes), Crease (fold lines, stylized hair
separation), Smooth (only to fix, not as a default — over-smoothing is
the #1 cause of "melted" stylized sculpts), Snake Hook (horns, branches,
cloak points), Inflate (recover volume). Stroke spacing and falloff
matter more than brush count.

### Sculpt → game decisions

- **Deforms (character/creature)?** Manual retopo mandatory; auto-retopo
  is a draft at best (file 02).
- **Static organic (rock, statue, stump)?** Decimate/remesh to budget +
  bake normal/AO from sculpt; flow only needs to shade and unwrap cleanly.
- **Hard-surface detail (panel lines, rivets)?** Model or texture it;
  sculpting it is slower and softer.
- Keep sculpt in a `HIGH` collection, never exported; name pairs
  `thing_high` / `thing_low` so bake scripts can find them (§Headless).

## Retopology deep dive

Retopology = building the clean low/mid-poly cage over a sculpt (or
cleaning a boolean/AI/kitbash mesh into one). Setup and joint-loop rules
are in file 02 §5; this is the deeper craft.

### Method choice

| Method | Result quality | Use when |
|---|---|---|
| Manual (Poly Build / PolyQuilt, Shrinkwrap + face-project snap) | Full control of flow/poles/density | Anything that deforms; hero props; faces/hands |
| Quadriflow Remesh (built-in) | Decent quad flow on organic blobs; weak at joints/sharp edges | Draft cage for static organic; starting point to hand-fix |
| Voxel Remesh + Decimate | Even triangles, no flow | Rocks/terrain/statues that only need silhouette + bake |
| Decimate alone | Preserves silhouette, messy tris | LODs; background filler |

### Manual retopo craft rules

1. **Plan loops before placing verts.** Sketch flow lines on the sculpt
   (rings around openings/joints, highways along limbs) — retopo is
   drawing a net, not filling area.
2. **Density follows curvature + deformation**, not sculpt detail: tight
   curves and bend zones dense, flat spans sparse, with gradual gradients.
3. **Poles are placed, not suffered:** redirect flow on flat/hidden
   ground; keep 5-poles out of creases and highlight curves [S5][S6].
4. **Shrinkwrap offset** small positive (proposal 0.001–0.005 m at
   character scale) so the cage sits just proud of the sculpt; snap
   face-project on; source shown x-ray/contrasting.
5. **Mirror while retopologizing** symmetric forms; break symmetry only
   in a final pass if the design is asymmetric.
6. **Check deformation early:** pose/bend test the cage before finishing
   (file 02/05 pose tests). A cage that collapses at the elbow is wrong
   no matter how pretty the loops look static.
7. **UV-think while retopoing:** loops that will become seams should run
   where seams belong (hidden, hard-edge, material borders) — retopo and
   unwrap are one decision, not two.

## UV unwrapping deep dive

UVs map the 3D surface to the 2D texture. Two failure modes: **stretch**
(texels smeared in one direction) and **density mismatch** (texel size
differs between parts/assets). File 04 locks Eclipsia's pixel density and
palette; this section is the geometry side.

### Seam strategy

- Seams where nobody looks: undersides, backs, inner limbs, under
  cloak/armour/roof overhang, inside the well [S10].
- **Every hard/sharp edge is also a UV seam** (or normal-map shading
  artefacts appear at the edge) — sharp edge = split normals = split UVs
  is one consistent rule [S10] (file 02).
- Seams along real material borders (timber/plaster join, armour trim)
  hide in the design.
- Fewer, longer seams beat many small islands: each island costs padding
  area and mip-bleed risk. But one giant island on a curved form
  stretches — balance by checker test, not by seam count pride.
- Straighten/rectify ribbon UVs (scarf, belt, trim, planks) so stripes
  and pixel rows stay straight while bending (TexTools/Mio3 UV, §Addons).

### Unwrap methods

| Method | Behaviour | Use |
|---|---|---|
| Angle Based | Good balance on organic forms (default) | Characters, organic props |
| Minimum Stretch / Conformal | Least distortion on simple/organic shapes | Faces, cloth, curved shells |
| Smart UV Project | Automatic by angle; packs for space, ignores density/seams | Blockout, background debris, bake-only meshes — never final hero UVs (file 03) |
| Cube/Cylinder/Sphere projection | Matches primitive forms | Crates, barrels, columns before hand-tuning |
| Follow Active Quads | Grid UVs along quad flow | Ribbons, roads, cloak/scarf grids, trim strips |
| Project from View (iso camera) | UVs as seen from game camera | Flat-ish signs/banners/decals facing camera; distortion elsewhere |

### Texel density, measured

```text
texel_density_px_per_m = texture_size_px × sqrt(uv_area_fraction) / surface_area_m²  (per island, approx)
simpler per-island check: island_px_width / island_world_width_m
```

- Equalise with Average Islands Scale, then scale all islands together to
  the locked density, then pack [S10][S11]. Verify with a checker/colour
  grid: squares square, same size everywhere [S11].
- Density spread within an asset ≤ ~10–30% (sourced guidance ranges from
  ~10% "or it shows" to 1.3× spread; Eclipsia proposal: **±10%** for kit
  pieces sharing a sheet, documented exceptions for face/hands) [S10].
- Deliberate exceptions are fine (face +25–50%, soles/undersides −50%)
  if written in the brief [S10]; accidental drift is the defect.
- Pixel-look twist: density is *low* (32/64/128 px/m candidates, file 04)
  and identical across the whole game. Hero assets get contrast, not
  extra density.

### Packing, padding, mirroring

- Packing efficiency target (proposal): ≥70% of the sheet used by islands
  for unique-texture assets; trim/atlas sheets are exempt by design.
- Padding between islands prevents mip bleed: sourced starting points
  8 px at 1024², 16 px at 2048² for painted textures [S10]; Eclipsia
  pixel atlases: ≥4 px at 256 + edge dilation (file 04). Padding is in
  *final texture pixels* — compute margin fraction = pad_px / size_px.
- Mirrored/stacked UVs halve texture cost for symmetric parts; costs:
  mirrored detail/text, and baked normal/AO on overlapping islands must
  be baked with one side offset +1 U out of 0–1, then moved back [S10].
- Tiling textures cannot live inside an atlas cell (repeat wraps the
  whole atlas) — own texture or cut geometry (files 03/04).
- One UV set by default. Add UV2 (non-overlapping) only if lightmap
  baking is adopted; retrofitting UV2 later means re-unwrapping.

## Baking deep dive

Baking transfers information into textures: high-poly detail → normal/AO
maps on the low-poly; procedural material → image (procedural nodes do
not survive glTF export); lighting/AO → texture for cheap shading.

### What to bake for Eclipsia (and what not to)

| Map | Bake? | Notes |
|---|---|---|
| Normal (tangent, OpenGL +Y) | Only when sculpt/high-poly detail must survive on low-poly (statue, hero rock, creature) | Default pixel look is albedo-only (file 04); normal maps fight flat texels and bloat GLB |
| AO | Often, multiplied into albedo or separate | Cloak folds, under eaves, well interior, contact grounding. Keep subtle; day/night lighting still runs |
| Base colour (procedural→image) | Yes, whenever material was procedural | Bake at final pixel size, palette-locked after |
| Roughness/metallic (ORM packed) | Only with real material variety | G=roughness, B=metallic packing (file 02); flat values usually enough |
| Emissive | Windows, lamps, crystal, eyes | Separate small map/atlas; tested at night |
| Curvature/position masks | As painting aids, not shipped | Edge wear masks for hand-painting |

### Bake setup that works (Cycles)

1. Low mesh UVs final, padding set; high mesh aligned in world space.
2. Target image created at final size (or 2× supersample then downscale
   with palette care); image node **active** in low mesh material —
   the active image node is the bake target [S11].
3. Selected-to-Active: high selected, low active. Cage or extrusion
   distance tuned: too small = missing detail/tears on thin parts; too
   large = nearby parts bleed into each other (eyelids, fingers, cloak
   over body). Start ~0.5–2% of asset height, adjust per asset [S10].
4. Margin/extrusion in the bake (dilation) so mip levels pull edge
   colour, not background [S11].
5. Colour space discipline: colour maps sRGB; normal/roughness/AO
   **Non-Color** linear data. A normal map saved as sRGB shades wrong
   everywhere [S10].
6. Normal space: tangent, +X/+Y/+Z swizzle (OpenGL convention Godot
   expects); verify on a test cube before baking a character [S4].
7. Inspect the bake at 100% and in engine: seams, skew/waviness on long
   triangles (add support loops or split long tris), black spots
   (ray misses), haloing (cage too big).

Skew note: normal-map detail skews where low-poly triangles are long and
thin relative to the detail. Fixes: more even triangulation, support
loops near detail, or accept and paint over — in that order.

## Texture painting (in Blender)

File 04 covers palette/procedural/hand-painted routes. Blender-specific
craft:

- **Texture Paint mode** paints across seams in 3D; the Image Editor
  paints exact texels in 2D. Pixel work: brush radius 1–2 px, strength 1,
  constant falloff, Closest interpolation preview (file 04 §D).
- **Save the image**, not just the .blend (or pack it) — the classic
  lost-work trap (file 04).
- Stencils/masks project detail (banner emblem, sign symbol) onto curved
  surfaces; symmetry painting for paired armour/boots, then break
  symmetry with damage/wear pass.
- Paint order: base ramp → shadow shapes → light shapes → 1-texel edge
  highlights → details. Value first, hue second; check at 25% shrink.
- Vertex colours as a free extra channel: base dirt gradient, tint
  variation between kit instances, fake AO in crevices — exported as
  COLOR_0, multiplied with texture in engine. Keep subtle so day/night
  still works (file 03).
- Gradient/vertical darkening painted into albedo simulates grounding;
  full painted light direction does not survive day/night (file 04).

## Materials for glTF/Godot

- **Principled BSDF + image textures only.** glTF exports Principled
  parameters and recognised image nodes; arbitrary node graphs are
  dropped — bake them [S12] (file 02).
- Channels: Base Color (sRGB), Metallic/Roughness (packed ORM),
  Normal (tangent +Y, Non-Color), Emissive, Alpha (cutout preferred over
  blend for pixel look; blend = sorting + overdraw).
- Roughness high (0.8–1.0) for stone/wood/cloth; metallic 0 except true
  metal/crystal accents (file 03).
- **Backface culling ON per material** in Blender, or Godot imports
  cull-disabled and renders backfaces everywhere; double-sided only
  where designed (cloak lining, foliage cards) [S12] (file 02).
- One material per logical surface; each material slot = draw call(s)
  per mesh in engine. Shared atlas/trim material across the kit is the
  single biggest mobile win (files 03/08).
- Remove unused/disconnected texture nodes — they can still embed in
  the GLB and bloat it (file 04).
- Engine-side overrides (halo glow, shard emissive, night windows) live
  on wrapper scenes in Godot so GLB re-import never wipes them (file 05).

## Modular kits deep dive

File 03 lists the Briarford kit and grid proposal (1 m / 0.5 m). The
craft rules that make any kit work:

1. **Connection contract:** every piece documents footprint, pivot,
   wall thickness, connection edge heights, and UV/trim assignment.
   Pieces that violate the contract are not kit pieces, however pretty.
2. **Tolerances:** snap dimensions are exact multiples of the grid;
   decorative overhang may break grid, connection geometry may not.
   Test-assemble a full building/street in engine with zero manual
   offsets before calling the kit done (file 03).
3. **Trim sheet discipline:** long thin faces map to horizontal trim
   strips, tiling along U, scaled by world length so density matches.
   New piece = UVs on existing strips, no new texture (file 03).
4. **Variants share footprint/pivot/UV layout** with the base piece
   (damaged/mossy/barred), so level layout never breaks when art swaps.
5. **Anti-repetition:** rotation/mirroring, 2–3 texture variants,
   vertex-colour tint, clutter dressing, silhouette variants (roof
   heights, chimney presence). Repetition reads as "kit" only when
   silhouette + colour + orientation are all identical (file 03).
6. **Assemble vs merge:** build from pieces during layout (instancing,
   fast iteration); merge static architecture per building only if
   profiling demands it, keeping pieces as source (file 03).
7. **Kit README** in the folder: grid, density, palette version, piece
   list with tri counts, pivot rules. A kit without its README decays
   into one-off props within a month.

## Geometry Nodes scatter

Scatter = distribute points on a surface, instance variants on points,
control density by masks. Core pair: **Distribute Points on Faces** →
**Instance on Points** [S13][S14].

### Recipe

1. Emitter mesh (terrain/ground/roof) with a Geometry Nodes modifier.
2. Distribute Points on Faces: density is **points per m²** (multiplied
   by surface area — not a total count) [S14]. Random method for grass/
   clutter (clumping OK); Poisson Disk (minimum distance) for rocks/
   trees that must not interpenetrate [S13][S14].
3. Masks steer density: slope (face normal Z vs cosine of max angle —
   grass on flat, rocks on steep [S13]), height, vertex-colour/attribute
   painting (paths clear, plaza clear), distance from buildings/paths.
4. Collection Info (Separate Children + Reset Children ON) feeds
   variants; Pick Instance + Random Value (Integer) chooses per point;
   naming variants `rock_01..03` keeps index order sane [S14].
5. Randomise rotation (Z-only for upright props; full surface-normal
   alignment for grass on slopes) and scale (proposal ±20–30%; more
   reads as different asset classes) [S13][S14].
6. Seed is a design control: reshuffle seed to hunt layouts without
   changing counts [S14]. Record the chosen seed in the scene/README —
   unrecorded seeds make layouts unreproducible.

### Getting scatter into Godot (the part tutorials skip)

Geometry Nodes do not export to glTF as nodes. Three honest routes:

| Route | How | Cost |
|---|---|---|
| Realize Instances → merged mesh | Apply/realize, export as static geometry, chunked by area | Tris = instances × variant tris; one draw call per chunk/material; no per-instance culling |
| Export transforms → Godot MultiMesh | Script extracts instance position/rotation/scale + variant index to JSON/CSV; Godot builds MultiMesh | Best perf; MultiMesh culls/LODs as a whole, so chunk scatters by district (file 03) |
| Hand-place hero instances | Scatter for layout reference, place final trees/rocks as scene instances | Slowest; full per-instance LOD/collision control |

Proposal for Eclipsia: MultiMesh route for grass/rocks/trees in chunks,
hand-placed for landmark trees and anything with gameplay collision.
Never realize a whole-map scatter into one mesh: culling and LOD die.

Scatter budgets (proposal, validate in file 08 profiling): variant
meshes tiny (grass clump 20–80 tris, rock 80–300, tree 300–900);
density set by *visible* area from iso camera, not map area; alpha-card
foliage counted as overdraw, not just tris.

## Optimization deep dive

Mobile cost order (usually): **draw calls/materials > overdraw (alpha,
transparent layers) > vertex processing (split verts, skinning) > raw
triangles > texture memory** (tiny at pixel sizes). Files 03/08 hold
budgets; this is how to hit them.

### Triangle economy

- Spend tris on silhouette curvature and deformation; flat panels,
  hidden faces, undersides, interiors of closed forms get deleted or
  never built [S2][S15].
- Cylinder/bevel segment discipline (§Topology, §Bevel) is the biggest
  silent multiplier.
- Count **triangulated, modifier-applied** tris (evaluated mesh), not
  base-mesh quads. Statistics overlay or headless audit (§Headless).
- Sourced calibration: mobile scatter props ~80–350 tris, hero props
  ~400–1,500, rigged characters ~1,500–4,500 in one low-poly guide,
  with 50k–150k visible tris / <50–100 draw calls as a mobile frame
  envelope [S15]. Eclipsia proposals in files 02/03 sit inside/near
  these ranges; device proof (file 08) arbitrates.

### Vertex splits

GPU vertices split at UV seams, sharp edges, flat-shaded faces, and
material borders. A "1,000-vert" Blender mesh can be 2,500 GPU verts.
Reduce by: fewer gratuitous seams, smooth-by-angle instead of full flat
shading where the look allows, one material, stacked UVs. Measure on
the exported GLB, not the .blend [S4].

### LOD design

- Ratios (sourced, files 02/03): LOD1 ≈ 40–50%, LOD2 ≈ 15–25% of LOD0.
- Godot can auto-generate LODs on import and switch by screen size
  (lod_bias, Threshold Pixels); visibility ranges swap whole nodes at
  exact distances with fade margins [S16][S17].
- Auto-LOD eats thin parts (railings, posts, faces): inspect generated
  LODs on houses/hero props; hand-make where silhouette breaks, or
  disable auto-LOD for that file [S16].
- Iso camera distance is near-constant: LOD value is mostly for
  zoom-out/map view and weaker phones. Small clutter gets a visibility
  range (hide) instead of LODs (file 03).
- LODs keep the same material/atlas — LOD saves vertex work, not draw
  calls [S16].

### Collision and occlusion (modeling side)

- Collision is simple shapes (box/cylinder/ramp/capsule), authored or
  derived separately, never the render mesh; stairs = ramp (file 03).
- Name collision intent in the brief; a beautiful prop with wrong
  collision fails QC.
- Chunk large merged/scatter meshes so frustum/occlusion culling has
  something to cull; one giant village mesh always draws.

## Export checklist (GLB → Godot/Blazium)

Mesh/rig settings tables live in files 02 §10 and 05 §8. The complete
pre-flight, in order:

- [ ] Brief budgets met: triangulated tris, materials, texture size recorded
- [ ] Transforms applied (scale 1, rotation 0); pivot per contract; facing -Y in Blender (→ +Z front in Godot) [S12]
- [ ] Merge by Distance done; no duplicate/loose verts; normals outward; 0 n-gons; non-manifold only where designed (cloth sheets)
- [ ] Modifier stack in canonical order; export copy triangulated deliberately
- [ ] UVs in 0–1 (tiling excepted), density = lock, padding + dilation, checker passed
- [ ] Principled + images only; no stray/disconnected maps; backface culling set per material; Closest interpolation on pixel textures
- [ ] Collections: only EXPORT content selected; REF/HIGH/sculpt/cutters excluded
- [ ] glTF Binary (.glb), +Y Up, Apply Modifiers ON, Materials Export, Draco compression OFF (files 02/05)
- [ ] Characters: deform bones only, leaf bones OFF, bone influences 4, rest pose (file 05)
- [ ] File named per convention; source .blend + textures + README kept beside GLB
- [ ] Re-import GLB into Blender or Godot: dimensions within 1 mm of source (proposal gate), pivot/facing correct, no missing textures, tri/material counts as recorded
- [ ] In-engine: Nearest sampling verified on material, collision tested, LOD/visibility set, day+night gameplay-camera screenshots, independent QC

What does **not** survive glTF (bake/convert first): procedural textures
and node graphs, Geometry Nodes, curves/text/metaballs as-is, physics,
drivers/constraints as-is, layered materials [S18].


## Agent workflow: headless Blender Python (this machine)

Agents on this VM do not click the Blender GUI. They write Python, run
Blender headless, and prove results with renders + numeric audits. This
section is the proven route; treat deviations as experiments to record.

### Environment (verified 2026-12-27)

```bash
BLENDER=$HOME/workspace/tools/blender/blender        # Blender 5.2.4 LTS
export BLENDER_USER_CONFIG=$HOME/workspace/tools/blender-config
export BLENDER_USER_SCRIPTS=$HOME/workspace/tools/blender-config/scripts
"$BLENDER" -b scene.blend --python-exit-code 1 --python script.py -- --out /path/result
```

- `-b/--background`: no UI. `--python script.py`: run script after loading
  the .blend. Arguments after `--` belong to the script (`sys.argv` slice)
  [S19][S20].
- **`--python-exit-code 1` is mandatory** in agent runs: without it Blender
  exits 0 even when the script raised, and shell chains/CI never notice
  [S19].
- `--factory-startup` ignores user preferences/add-ons for reproducibility
  [S20] — but then the project add-ons below are unavailable. Rule:
  factory-startup for pure-bpy build/audit/export scripts; **without** it
  (env vars above) when a script needs PolyQuilt/Mio3 UV/Print3D/TexTools,
  and enable add-ons explicitly in the script with an assertion.
- Blender add-ons (historical/research list — NOT INSTALLED locally beyond Blender itself; re-verify before use):
  `PolyQuilt_Fork`, `mio3_uv`, `print3d_toolbox`, `textools`; Rigify is
  bundled with Blender. Enable-check verified headless 2026-12-27 for the
  four project add-ons via `addon_utils.enable(...)`. A script that needs
  an add-on must fail loudly if enabling fails — never silently continue
  with a different method.
- Auto-run scripts inside .blend files: leave disabled (`-Y`) for
  untrusted files; agent scripts are passed explicitly with `--python`.

### Add-on roles

| Add-on | Use | Headless note |
|---|---|---|
| PolyQuilt (fork) | Fast manual retopo quad drawing | GUI-oriented; agents use it via saved topology, not simulated clicks |
| Mio3 UV | UV align/straighten, island tools | Operators need context override headless (below) |
| TexTools | Texel density get/apply, padding, rectify, bake helpers (file 02) | TexTools NOT INSTALLED locally — verify/re-install before scripting |
| Print3D Toolbox | Manifold/volume checks | Useful audit inspiration; agents usually audit via bmesh directly |
| Rigify (bundled) | Character rig generation (file 05) | Enable explicitly; metarig workflow in file 05 |

### Headless scripting rules

1. **Prefer `bpy.data` over `bpy.ops`.** Operators poll on context
   (window/area/selection) that may not exist headless; direct data
   access (create meshes, materials, modifiers via `bpy.data`) is
   deterministic [S20].
2. When an operator is unavoidable (unwrap, bake, export), set active
   object/selection explicitly and use `bpy.context.temp_override(...)`
   with the needed object/selection; test on one asset before batching.
3. **Build geometry with bmesh or `mesh.from_pydata`** for procedural
   props (crates, fences, stairs, kit pieces): vertices/faces computed
   from parameters (grid unit, dimensions, bevel width) — reproducible,
   diffable, seedable. Hand-placed vertex lists that only exist in a
   script nobody can re-derive are a liability; parameterise.
4. **Evaluated mesh for truth:** counts after modifiers come from the
   depsgraph — `obj.evaluated_get(depsgraph).to_mesh()` — not the base
   mesh. Audit tris/verts on the evaluated mesh, then free it.
5. **Deterministic:** seed every random (scatter, variation); record
   seed + parameters in the output JSON/README. Same script + same seed
   = same asset, byte-comparable GLB aside from timestamps.
6. **JSON report per run:** asset name, parameters, tri/vert/material
   counts, dimensions, pivot, UV/density checks, PASS/FAIL per gate,
   output paths. The report is the agent's evidence; "it ran" is not.
7. **Renders as proof:** headless Workbench/Eevee renders from the iso
   gameplay camera + front/side/top, flat-black silhouette version, and
   checker-UV version. Internal capture is mandatory for visual work;
   screenshots go to Neonyne only on ask (master directive).
8. **Fail fast, one asset first:** run the pipeline on a single prop,
   verify GLB re-import + render, then batch the kit. A batch script
   that fails on piece 23 of 30 wastes more than it saves.
9. **Never overwrite the only source:** scripts write new files
   (`asset_v2.blend`, `asset.glb`) or work on copies; deletion follows
   master-directive rules (hash/reference-verified, reported).

### Audit script skeleton (own code, adapt per asset)

```python
import bpy, bmesh, json, sys
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
report = {"objects": [], "gates": {}}
deps = bpy.context.evaluated_depsgraph_get()
for obj in bpy.context.scene.objects:
    if obj.type != "MESH":
        continue
    ev = obj.evaluated_get(deps)
    me = ev.to_mesh()
    tris = sum(len(p.vertices) - 2 for p in me.polygons)
    ngons = sum(1 for p in me.polygons if len(p.vertices) > 4)
    bm = bmesh.new(); bm.from_mesh(me)
    nonmanifold = sum(1 for e in bm.edges if len(e.link_faces) != 2)
    poles = sum(1 for v in bm.verts if len(v.link_edges) not in (4,))
    bm.free()
    report["objects"].append({
        "name": obj.name, "tris": tris, "verts": len(me.vertices),
        "ngons": ngons, "nonmanifold_edges": nonmanifold,
        "poles": poles, "materials": len(me.materials),
        "scale": list(obj.scale), "dims_m": list(obj.dimensions),
        "uv_layers": [uv.name for uv in me.uv_layers],
    })
    ev.to_mesh_clear()
report["gates"]["zero_ngons"] = all(o["ngons"] == 0 for o in report["objects"])
print("AUDIT_JSON", json.dumps(report))
```

Extend with: duplicate-vertex count (merge-by-distance dry run),
UV bounds/density estimate per island, texel-density vs lock, dimension
vs brief, material/texture inventory, GLB re-import comparison. Gates
that cannot be computed (silhouette read, palette feel) stay human/
independent-QC gates — the script must not fake them.

### Procedural prop pattern (parameterised kit piece)

```text
parameters (grid, dims, bevel, sides, seed)
  → bmesh construction (boxes/cylinders/prisms, bevel via bmesh.ops.bevel)
  → shade smooth-by-angle equivalent (mark sharp edges > angle, split normals)
  → UVs computed from world size × locked texel density (trim/atlas placement)
  → Principled material, Closest pixel texture, backface culling on
  → audit (above) → export GLB → re-import verify → iso render proof
```

This pattern built the reference well/stairs class of assets and is the
default for kit pieces: change a parameter, regenerate the family,
re-run gates. Hand-modeling is reserved for hero/organic shapes where
parameters cannot express the form.

## Layers in 3D models — deep dive (2026-12-27)

"Layer" is not one system. Name the namespace every time, or agents
talk past each other: **construction** (how the asset is built up),
**authoring** (Blender collections/modifiers), **surface data**
(UV/colour/attribute sets), **export primitive** (what GLB actually
contains), **render** (Godot visual layers/alpha), **physics**
(collision layer/mask — law in `60`, never this file). Texture-paint
layers are `54` §9.1; this section is the model-side stack those
paint layers land on. Ownership: `12` owns the layer model; `03`
prop/kit execution, `69` building kits, `41` budgets/validation,
`43` occlusion systems, `24` glow/lighting execution.

### The construction layer stack `[Proposal]`

Build in order; do not advance until the previous layer reads at
gameplay size. Primary masses define silhouette, secondary forms
explain construction, tertiary detail is surface marks — detail
before silhouette is the classic failure [S21].

| Layer | Contents | Eclipsia example (cottage) | Ships as |
|---|---|---|---|
| L0 proxies | collision, occluder, LOD/HLOD shells | 2–3 boxes, roof occluder | `-colonly`/`-occonly` nodes (41 §3.1), LOD meshes |
| L1 primary shell | dominant masses, silhouette | walls + roof mass | joined static mesh |
| L2 secondary construction | porch, chimney, dormer, beams, door/window frames | porch posts, chimney | joined, or separate if swapped/animated |
| L3 trim / edge framing | corner boards, eaves, thresholds, foundation band, ridge caps | corner boards, step | trim-sheet UVs on shared material |
| L4 surface detail | planks, stone courses, shingles, weave, painted pattern | shingle rows, plaster cracks | pixel texture (04/54), not geometry |
| L5 marks / state | decals, damage, moss, signage, story marks | crack decal, navy banner | texture variant first; decal node second (see below) |
| L6 dressing | removable clutter: barrels, crates, plants, lanterns, signs | barrel + herb pots | separate reusable props, instanced |
| L7 emissive / glow | window light, crystal, lantern core | warm window panes | emissive region/mask on shared material first |
| L8 variants | swaps of L2/L5/L6/L7 over one L1 | slate vs thatch roof, banner on/off | registry variant, never a duplicated shell |

Rules:

- **Variants swap upper layers, never duplicate L1.** A colour,
  banner, moss, damage, or clutter change that copies the whole
  asset is a duplicate model — banned (registry check first, 41).
  Damage order: decal/tint → swap an L2 part → new shell only when
  damage changes silhouette `[Proposal]`.
- **Geometry vs texture vs decal vs separate mesh:** geometry for
  anything changing silhouette, parallax, occlusion, shadow shape,
  traversal, or interaction; texture for flat repeating surface
  information; decals for localised cracks/stains/signage that
  break repetition; separate mesh only when a part needs
  independent reuse, animation, state swap, emissive control, LOD
  removal, or different collision `[Proposal]`. Godot decals
  project albedo/normal/ORM/emission in real time but create no
  geometric detail [S22].
- **Decals are not load-bearing.** Godot Mobile renderer supports
  at most 8 decals per mesh resource (more can flicker) and
  Compatibility does not support decals at all [S23]. Eclipsia's
  renderer is Mobile-primary/Compatibility-fallback, so every
  decal mark needs a fallback that still reads without it (texture
  variant or L3 geometry), and identity-critical marks (heraldry,
  corruption tells) never live only in a decal `[Proposal]`.
- **Kitbash/modular layering:** plan the fewest reusable parts
  first, merge parts with poor reuse value, share one trim sheet
  across buildings/props, then break repetition with decals and
  dressing [S24][S25]. One shared material/atlas family per region;
  variants come from shell proportions, roof/trim swaps, palette
  strips, dressing sets — in that cost order `[Proposal]`.
- **Layer budget = draw-call budget.** Each separate mesh ×
  material is a draw; joined static meshes and shared materials
  cut state changes [S26]. L6 dressing normally gets no collision
  and no occluder; repeated identical clutter uses shared
  mesh/material or MultiMesh. Collision approximates L1+L2 with
  1–5 boxes/capsules, never the render mesh; occluders only on
  large opaque shells (walls/buildings occlude best) [S27]
  `[Proposal counts]`.
- **Transparency is the expensive layer.** Transparent objects
  blend back-to-front; overlap means overdraw + sorting risk.
  Prefer opaque, then alpha-scissor/cutout (foliage, fences,
  tatters — hard pixel edges), reserve alpha-blend for glass,
  smoke, true glow [S28]. Emissive is a mask region on the shared
  material, not a transparent halo mesh, except animated focal
  points (sanctuary crystal) `[Proposal]`. glTF alpha modes:
  `OPAQUE` ignores alpha, `MASK` is binary vs cutoff, `BLEND`
  composites — record the mode per material in the registry [S29].
- **LOD strips layers top-down:** LOD1 drops L6 dressing and L5
  marks, simplifies L3 trim; LOD2 keeps L1 + roofline-defining L2
  only. An LOD that changes the roofline/silhouette pops — fail.
  Godot auto-LOD + visibility ranges/HLOD can merge groups into
  one proxy at distance [S30] `[Proposal order]`.

### Authoring layers (Blender) — what survives GLB

- **Collections** organise objects; excluding a collection from a
  View Layer hides it from viewport/render/Outliner, eye-hide is
  viewport-only per View Layer, camera-disable is render-wide
  [S31]. Eclipsia contract (03/41): `EXPORT / REF / HIGH / cutters`,
  export = EXPORT only. Extend inside EXPORT with subcollections
  per construction layer (`shell / trim / dress / glow / proxy`)
  so a layer can be toggled, audited, and variant-swapped without
  hunting objects `[Proposal]`. Collections are authoring state:
  they export only as optional empties, and an object in multiple
  collections exports once, under the first found [S32] — never
  encode gameplay meaning in collection membership alone.
- **Modifier stack** evaluates top-to-bottom, each consuming the
  previous result; order is the recipe (Mirror→Subdivision,
  Boolean→Bevel differ reversed) [S33]. The stack itself does not
  export — evaluated geometry does. `.blend` stays source of
  truth; a GLB can never be un-layered back into the recipe [S32].
- **Material slots do not blend or stack:** a face's
  `material_index` picks one slot [S34]. Each slot normally becomes
  a separate glTF primitive/surface ≈ a draw call, so slot count
  is a budget line (41), not free organisation [S35].
- **Surface-data layers:** UVs are face-corner data (seams split
  vertices); colour attributes may be per-vertex or per-face-corner
  with different seam behaviour; generic attributes carry
  type/name/domain [S34]. Convention `[Proposal]`: `uv0_atlas` =
  pixel-texture atlas (`TEXCOORD_0`), `uv1_lightmap` =
  non-overlapping AO/lightmap only when required (`TEXCOORD_1`);
  do not reserve UV1 for decals by default. Vertex colour exports
  as `COLOR_0`; second colour sets, arbitrary named attributes,
  and UVs beyond `TEXCOORD_1` are **at-risk until round-trip
  tested** in Blender 5.2 → Blazium 0.9.149 [S32][S35].
- **Shape keys** store alternative vertex positions → glTF morph
  targets: deformation data (damage dents, door flex), not object
  layers; drivers do not survive [S32]. Name `sk_<action>`,
  lowercase snake_case per 41 §3.1; ban `.001`, `Material`,
  `UVMap`, unnamed attributes in production assets `[Proposal]`.
- **Node naming by layer** `[Proposal, extends 41 §3.1]`:
  `<asset>_<part>` plus role suffix where needed —
  `prop_briar_cottage_a_shell`, `…_trim`, `…_dress_barrel`,
  `…_glow_window`, proxies keep Godot suffixes last
  (`…-colonly`, `…-occonly`). Registry fields per asset: layer
  list present, expected primitives/materials, UV/colour contract,
  alpha mode per material, render-layer mask, physics layer/mask
  (60), budgets, source `.blend` + GLB hash.

### Runtime layers (Godot/Blazium) — three different bitmasks

- **Render layers:** `VisualInstance3D.layers` is a 20-bit mask;
  a camera sees the instance only if it intersects
  `Camera3D.cull_mask`; the same mask scopes lights and decals.
  It does **not** set draw order [S36]. Use for camera/light/decal
  scoping (e.g. interior-only dressing), never as a sorting tool.
- **Draw order** comes from material pipeline (opaque /
  alpha-scissor / alpha-blend), `render_priority`, then depth;
  `sorting_offset` nudges instance sorting [S37]. Alpha-scissor
  avoids most sorting problems and casts shadows — the default
  for pixel cutouts.
- **Physics layers** (`collision_layer` = where a body exists,
  `collision_mask` = what it scans) are an independent namespace
  from render layers despite both being bitmasks [S38]. A ticket
  that says "fix the layer" without the namespace is incomplete.

### Audit + gates (all NOT RUN)

Headless `bpy` audit `[Proposal]`: walk
`view_layer.layer_collection` exclude/hide state; per object —
collection membership, modifier type/order/visibility; per mesh —
`uv_layers`, `color_attributes`, attributes, material slots +
per-face `material_index`, shape keys; evaluate via depsgraph and
record triangles, bounds, split-vertex growth, empty slots,
duplicate names, unexpected `BLEND`/`doubleSided`. Then parse the
GLB JSON and compare nodes/primitives/attributes/materials/morph
targets against the registry, import into Blazium, and assert
surfaces, UV2/colour availability, render/physics masks, alpha
mode. A Blender-side pass alone does not prove survival.

- **LY1 Layer-stack read:** L1 alone identifiable flat-black at
  gameplay size; each added layer changes the read or is cut.
- **LY2 Variant economy:** variant = L2/L5/L6/L7 swap over shared
  L1; zero duplicated shells in registry for colour/dressing.
- **LY3 Decal fallback:** asset reads correctly with decals off
  (Compatibility) and ≤8 decals/mesh on Mobile.
- **LY4 Export survival:** registry contract (primitives, UV/colour
  sets, alpha modes, masks) matches GLB + Blazium import exactly.
- **LY5 Layer cost:** per-asset draws/materials/transparent area
  within 41 budget at gameplay view; LOD strips top-down, no
  silhouette pop.

Anti-patterns: tertiary detail before silhouette; evenly detailed
surfaces; separate mesh per nail/plank; baked-in clutter blocking
reuse; transparent glow stacks; decals as primary construction;
collision/occluder copied from detailed geometry; "variants" that
are full duplicates; gameplay meaning hidden in Blender-only
organisation that GLB drops.

## Common mistakes (field guide)

| Mistake | Symptom | Fix |
|---|---|---|
| Detail before silhouette | Pretty close-up, unreadable in game | Flat-black gameplay-size test at blockout gate |
| Realistic thin parts | Posts/rails/blades vanish or flicker | Thicken past readable-feature floor |
| N-gons shipped | Random triangulation, shading cracks | Triangulate deliberately; zero-n-gon gate |
| Poles in bend zones | Pinching/star artefacts when posing | Move poles to flat/hidden ground |
| Bevel everything, 3 segments | Tri count explodes | 1-segment chamfer, hero edges only |
| Weighted Normal above Bevel / flat shading | "Modifier does nothing", smears remain | Stack order + smooth shading (§Bevel) |
| Boolean without cleanup | Slivers, n-gons, clamp-overlap bevel cap | Dissolve/merge/check; keep cuts off edges |
| UVs before form lock | Stretch after every form tweak | Lock form → unwrap → paint |
| Density drift | One sharp prop among blurry walls | Checker + density audit vs lock |
| Padding too small | Neighbour colours fringe at distance (mips) | Pad + dilate; test at distance |
| Normal map as sRGB | Wrong shading everywhere | Non-Color data; test cube first |
| Procedural material exported | Grey/untextured in Godot | Bake to images; Principled only |
| Backface culling off | Double-sided everything, perf cost | Set per material in Blender |
| Unique material per prop | Draw calls explode across village | Shared atlas/trim material |
| Alpha for hair/tatters/foliage everywhere | Sorting bugs, overdraw | Solid geometry; cutout only where needed |
| Sculpt detail before retopo | Detail thrown away | Rough → retopo → detail → bake |
| Auto-retopo hero character | Deformation collapse | Manual retopo for anything that bends |
| Scatter realized as one mesh | No culling/LOD, huge draw | Chunk; MultiMesh route |
| Unapplied scale | UV/bevel/bake all subtly wrong | Apply transforms; audit scale = 1 |
| Judging in Blender only | Fails in engine lighting/camera | Blazium gameplay-camera QC is the verdict |
| Script exits 0 on exception | Broken asset ships silently | `--python-exit-code 1` + JSON gates |

## Practice exercises (learning path)

Each exercise ends with a measurable pass, not "looks done". Order is
the learning order; later exercises assume earlier gates.

1. **Silhouette crate/barrel/lamp:** blockout from primitives, flat-black
   render at gameplay size. Pass: identifiable silhouette; dims exact;
   ≤300 tris (barrel ≤500).
2. **Bevel + normals box:** hard-surface crate with boolean cutout,
   bevel stack. Pass: no smears on flat panels under rotating light;
   0 n-gons after cleanup.
3. **Cylinder economy:** same barrel at 8/12/16/24 sides, iso renders.
   Pass: written choice justified by pixel size; density matched.
4. **UV + checker well:** unwrap a well-like ring+posts+roof; checker
   texture. Pass: squares square, density ±10% of chosen lock, seams
   hidden/hard-edge, padding ≥4 px at 256.
5. **Trim-sheet wall set:** plain/window/door/corner walls on 1 m grid,
   one trim texture. Pass: test assembly snaps with zero offsets in
   engine; 1 material for the set.
6. **Sculpt rock → game rock:** voxel blockout, sculpt planes/detail,
   decimate/retopo, bake normal+AO. Pass: ≤800 tris, bake seams
   invisible at gameplay size, silhouette preserved vs sculpt.
7. **Organic retopo:** sculpt a simple creature head; manual retopo.
   Pass: quad-dominant, poles placed deliberately, bend/pose test
   without collapse, unwrap stretch acceptable on checker.
8. **Scatter a clearing:** Geometry Nodes grass/rocks/trees with slope
   mask; export via MultiMesh-data route or chunked realize. Pass:
   recorded seed, density per m² stated, paths clear, draw calls
   counted in engine.
9. **LOD house:** house shell LOD0/1/2 (auto + hand-fixed). Pass:
   ratios ≈100/50/25%, silhouette holds at swap distance, no popping
   at gameplay zoom.
10. **Headless kit piece:** parameterised fence/stairs script →
    GLB + JSON audit + iso render, no GUI. Pass: re-running the script
    reproduces the asset; all computed gates PASS; re-import dims
    within 1 mm.

## QC checklist with measurable gates

Per asset. **Computed** gates run in the audit script; **judged** gates
need eyes (independent code/proof QC; art look/final = user's verdict, no independent art-QC gate).

### Computed gates

- [ ] Triangulated, modifier-applied tris ≤ brief budget (record actual)
- [ ] Materials ≤ brief (kit pieces: 1 shared); textures power-of-two, size per brief
- [ ] Scale = (1,1,1), rotation = 0 on export meshes; dimensions within 1 mm of brief (proposal)
- [ ] Pivot at contracted location (base centre/hinge/corner) within 1 mm (proposal)
- [ ] 0 n-gons; 0 loose verts/edges; duplicate verts 0 at 0.0001 m merge distance
- [ ] Non-manifold edges = 0 for closed props (cloth sheets: documented exception)
- [ ] Normals outward (face-orientation check / signed volume > 0 for closed meshes)
- [ ] UVs inside 0–1 (tiling excepted); texel density within ±10% of lock (proposal), exceptions documented
- [ ] Island padding ≥ brief px at final texture size; dilation present
- [ ] Bevel width ≥ ~1 texel or highlight faked in texture (background pieces)
- [ ] GLB re-import: dims/pivot/facing match, tri/material counts match report, no stray embedded maps
- [ ] LOD ratios ≈100/50/25% where LODs exist; visibility range set for clutter
- [ ] Script runs deterministic: same seed/params → same report numbers

### Judged gates

- [ ] Flat-black silhouette identifiable at gameplay pixel size
- [ ] Reads beside reference pieces (well/stairs/Elyra scale) — same game, same texel size, same value family
- [ ] Day + night, gameplay camera, phone resolution screenshots reviewed
- [ ] No shading smears/pinching; hard edges hard, curves round, facets deliberate
- [ ] Palette-locked; value read at 25% shrink; accents rare and saturated (file 04)
- [ ] Collision walked/tested; stairs ramp climbable; no invisible walls
- [ ] Animation/deformation pose tests pass (characters/cloth, files 02/05)
- [ ] Status labelled blockout / candidate / final; final only via independent QC

## Professional workflow + tricks (2026-12-28)

How studios actually ship a model: a chain of cheap-to-fix stages, each
with an owner, a defined output, and a review gate before detail locks
[S39][S40]. Detail never rescues a wrong earlier stage; a rig that
cannot hold a pose sends work back to retopology, so test early [S40].

### The chain (gate = do not proceed until true)

| Stage | Output | Gate / common failure |
|---|---|---|
| 1 Brief+reference | Concept/turnaround, scale, budgets (tris/materials/texture), naming, where seen (iso/dialogue/far) | No budget/scale = every later stage guesses [S39] |
| 2 Blockout | Primitives at true scale in greybox beside Elyra/door reference | Silhouette + footprint read flat-black at gameplay size; reviewed only in isolation = wrong size in level |
| 3 High-poly/sculpt | Form source, polycount free; primary→secondary→tertiary only | Forms approved before retopo; detail finer than bake/texture can carry is wasted |
| 4 Retopo/low-poly | Game mesh in budget, loops where it bends | Silhouette match, edge flow at joints; polys on flats while outline facets = fail |
| 5 UV | Seams hidden/hard-edge/material borders, one texel density | Density ±10% of lock; stretch check; padding/dilation for mips |
| 6 Bake | Normal/AO/curvature high→low with cage, matched scale/names | No skew/waviness; mirrored shells offset; sRGB albedo vs linear data maps |
| 7 Texture/lookdev | Material zones, palette law, value hierarchy | Reads at 25% shrink + gameplay camera, day/night; paint never fixes flat form |
| 8 Rig/weights (if moves) | Bones, weights, acceptance poses | Extreme poses tested before animation/detail locks; volume loss fixed by loops/correctives |
| 9 LOD/collision | LOD1 ~50%, LOD2 ~25%, simple collision, visibility range | Silhouette holds at swap distance; weights rechecked per LOD |
| 10 Engine proof | GLB in Blazium, gameplay camera, phone res, draw/tris audit | Candidate until Neonyne look verdict; device/FPS separate gate, never claimed from desktop |

Routes differ by asset: crate = blockout→tiling texture; hero character
= full chain; Elyra = one source, dialogue/gameplay/far densities
(file 52 trick stack), concept sheet is the goal, shape before textures.

### Professional tricks worth stealing

- **Greybox from the kit itself:** lock grid module, pivot convention,
  texel density first; block out with kit proxies so final pieces swap
  in without rebuilding the level [S41]. Eclipsia: 64 px/m [superseded → 128 px/m town] lock.
- **Trim sheets + tiling + decals + vertex paint:** one shared sheet
  mapped by UV bands gives dozens of objects one material/draw call;
  tiling carries large flats, decals/vertex colour break repetition
  (dirt, moss, wear) without new textures [S42]. Cheapest variation
  order: vertex colour → decal → material variant → new geometry.
- **Sculpt big-to-small, asymmetry last:** mirror while building,
  break symmetry only in final detail; keep a clean low base
  (multires) so proportions stay editable and baking stays clean.
- **Bake masks, paint smart:** curvature/AO/position masks drive edge
  wear, grime in cavities, dust on up-faces procedurally instead of
  hand-painting every prop; masks also feed shader damage/corruption.
- **Reference discipline:** anatomy/garment/material photos + scale
  figure in scene always; resolve what concept hides (back, fastenings)
  in blockout, not in texture.
- **Non-destructive stack:** modifiers/collections per layer (above),
  high/low named pairs, versioned files (`_v4`, never overwrite the
  approved pass), deterministic scripts with audit numbers printed.
- **Review like a lead:** turntable + flat-black + wireframe +
  gameplay-distance capture, one contact sheet per pass; critique
  ranked P0 identity/silhouette → P1 form → P2 detail; maker checks +
  Neonyne look verdict (no art-QC gate), code QC unchanged.
- **Budget by screen, not ego:** spend tris where outline/deformation/
  focal time demand (file 41 §5.7 shares); delete covered/hidden
  geometry; interior detail is texture territory at iso distance.
- **Early engine test:** import the blockout, not the finished model —
  scale, pivot, facing, material count and draw calls fail cheap there.

Gates PW1–PW3 NOT RUN: one asset taken brief→engine proof through all
10 gates with numbers recorded; trim-sheet kit piece sharing one
material across ≥10 props; Elyra dialogue↔gameplay density swap capture.

## Sources

Own wording throughout; sources are calibration and method references.
Eclipsia proposals above require in-engine/device validation.

- [S1] Silhouette-first stylized modeling (black-shape test, bevel widths, exaggeration, asymmetry): https://www.quaternionstudios.com/blog/silhouette-first
- [S2] Stylized low-poly modeling (silhouette, proportion exaggeration, hidden faces, cylinder economy): https://gameassets.cloud/en/blog/stylized-3d-low-poly-modeling-from-creation-to-game-engine
- [S3] Mobile stylized low-poly readability (px-per-metre, ~4 px feature floor, tri area): https://t1k.the1studio.org/skills/t1k-art-mobile-stylized-lowpoly/
- [S4] Game-ready model in Blender (transforms, weld, padding, bake, split vertices): https://blender.megistestudio.com/blog/make-a-model-game-ready-in-blender/
- [S5] Topology best practices (quads, loops, poles/valence, joint loops): https://www.varsitytutors.com/learner/subjects/blender/slides/understand-quads-vs-triangles-and-basic-topology-best-practices-conceptual/deck
- [S6] Good vs bad topology (flow, pole placement, density, context): https://www.blendertutoring.com/blog/good-vs-bad-topology
- [S7] Hard-surface bevel + weighted normals (stack order, widths, clamp overlap): https://www.varsitytutors.com/learner/subjects/blender/slides/use-weighted-normal-and-bevel-workflows-for-hard-surface-shading-intro/deck
- [S8] Hard-surface modeling guide (Smooth by Angle, Weighted Normal, bevel limits; follows Blender 5.2 LTS manual): https://blenderlaunchpad.app/blog/blender-hard-surface-modeling/
- [S9] Blender Manual — Adaptive Resolution sculpting (voxel remesh, Dyntopo, multiresolution): https://docs.blender.org/manual/it/latest/sculpt_paint/sculpting/introduction/adaptive.html
- [S10] UV/texturing/baking overview (seams, texel density targets, padding, mirrored-bake offset, cage): https://github.com/roble3/cc-blender-skill/blob/HEAD/knowledge/06-uv-texturing/00-overview.md
- [S11] UV + texel density + baking workflow (average islands scale, pack, active image node, margin): https://skillmd.com/skills/anthonyhanba-boop/blender-texturing-baking.md
- [S12] Blender 5.2 LTS Manual — glTF 2.0 exporter (Principled materials, triangulation, influences): https://docs.blender.org/manual/en/5.2/addons/scene_gltf2.html
- [S13] Geometry Nodes scatter (slope mask, Poisson vs Random, density per m²): https://mekaigames.com/devlog/blender-geometry-nodes-scatter-props
- [S14] Scatter grass/rocks with Geometry Nodes (Distribute/Instance pair, collection variants, seed): https://quickpoly.com/blog/how-to-scatter-grass-and-rocks-in-blender-with-geometry-nodes
- [S15] Low-poly budgets/shading/export (mobile tri ranges, draw calls, atlas): https://docs.mint.gg/guides/low-poly-3d-modeling-style-budgets-shading-and-game-export-guide
- [S16] Godot import LODs and visibility ranges (Generate LODs, lod_bias, fade swaps): https://appliedmanifold.com/mesh/lod-godot/
- [S17] Optimizing 3D assets for Godot (import profile, auto LOD, tangents, verification): https://www.messypoly.com/learn/optimize-3d-assets-godot
- [S18] Blender→Godot glTF export reference (what does not export, bake-first list): https://github.com/buckster123/hermes-vr-devkit/blob/HEAD/skills/blender-godot-pipeline/references/gltf-export.md
- [S19] Blender scripting headless (background mode, `--` args, `--python-exit-code`): https://github.com/TerminalSkills/skills/blob/main/skills/blender-scripting/SKILL.md
- [S20] Headless batch scripting (factory-startup, bpy.data over bpy.ops, context limits): https://github.com/tmhsdigital/blender-developer-tools/blob/HEAD/skills/headless-batch-scripting/SKILL.md
- [S21] Primary/secondary/tertiary forms (silhouette → construction → surface marks, in order): https://nhance-school.com/tools/glossary/primary-secondary-tertiary-forms
- [S22] Godot decals (real-time projection, albedo/normal/ORM/emission, no geometric detail): https://docs.godotengine.org/en/4.2/tutorials/3d/using_decals.html
- [S23] Godot Decal class limits (Mobile ≤8 decals/mesh, Compatibility unsupported): https://docs.godotengine.org/en/4.2/classes/class_decal.html
- [S24] Modular environment + trim sheets + decals breakdown: https://80.lv/articles/005cg-001agt-sanxia-street-1940-modular-approach-trim-sheets-decals
- [S25] Stylized medieval building (modular pieces, one trim sheet, variation): https://80.lv/articles/creating-a-stylized-medieval-building-in-3ds-max-UE5-substance-3D
- [S26] Godot GPU optimization (materials/draw calls, joining static meshes, atlases): https://trinovantes.github.io/godot-docs/tutorials/performance/gpu_optimization.html
- [S27] Godot occlusion culling (large occluders, Mobile renderer benefit): https://docs.godotengine.org/pt-br/4.5/_sources/tutorials/3d/occlusion_culling.rst.txt
- [S28] Optimizing 3D performance (transparency sorting/overdraw, cutout preference): https://docs.godotengine.org/en/3.2/tutorials/optimization/optimizing_3d_performance.html
- [S29] glTF material schema (OPAQUE/MASK/BLEND alpha modes): https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/schema/material.schema.json
- [S30] Godot mesh LOD + visibility ranges/HLOD: https://docs.godotengine.org/en/4.3/tutorials/3d/mesh_lod.html · https://docs.godotengine.org/en/4.0/tutorials/3d/visibility_ranges.html
- [S31] Blender Outliner (collections, View Layer exclude/hide semantics): https://docs.blender.org/manual/nb/4.3/editors/outliner/interface.html
- [S32] Blender glTF exporter (what survives: evaluated geometry, UV/colour sets, morph targets, extras; collections as empties): https://docs.blender.org/manual/de/4.2/addons/import_export/scene_gltf2.html
- [S33] Blender modifier stack order (top-to-bottom evaluation): https://3dai.in/guides/blender-modifiers-explained
- [S34] Blender attributes reference (domains, face-corner UV/colour, material_index): https://docs.blender.org/manual/de/4.0/modeling/geometry_nodes/attributes_reference.html
- [S35] glTF attributes/primitives (one topology+attribute set+material per primitive): https://fileformats.org/3d/scene/gltf/attributes/
- [S36] Godot VisualInstance3D (20-bit layers mask, cull_mask, light/decal scoping): https://docs.godotengine.org/en/4.1/classes/class_visualinstance3d.html
- [S37] Godot StandardMaterial3D (alpha pipelines, render_priority, sorting): https://docs.godotengine.org/en/4.3/tutorials/3d/standard_material_3d.html
- [S38] Godot physics layers vs masks (independent namespace): https://docs.godotengine.org/en/4.0/getting_started/first_3d_game/06.jump_and_squash.html
- [S39] Game asset pipeline stages/gates/failures: https://3dmodelingservice.com/game-asset-creation-pipeline/
- [S40] Character pipeline chain, retopo/bake/rig/LOD dependencies: https://blog.pixelstudiosinc.com/game-animation-pipeline
- [S41] Modular kit contract: grid/pivot/texel lock, greybox from kit proxies: https://www.strayspark.studio/blog/modular-kit-workflow-greybox-to-final-ue5
- [S42] Trim sheets/tiling/decals/vertex blending in environment art: https://tomstrzal.com/game-environment-art/
