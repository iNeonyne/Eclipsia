# 03 — Prop Modelling Craft & Reuse Library System (Eclipsia)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 0. Verdict in one page; 1. Reference games & pipelines — take / adapt / reject; 2. Prop classes / taxonomy; 3. Silhouette-first craft & detail budget by screen size; 4. Form craft: bevels, weighted normals, topology (prop scale); 5. The reuse library system (core); 6. Variant production — the 3-variants rule; 7. Shared materials, trim & atlas (interface to 54); 8. LOD, collision, occlusion & ground contact per prop class; 9. Interactable & destructible props (meshes for 42's systems). Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Boundary header.** **Owns:** prop modelling craft (silhouette, form,
> bevel/normals at prop scale, detail-by-screen-size), the **parts /
> kitbash reuse library system and its governance** (find-before-make,
> naming/folders/manifest for parts, variant production), prop-class
> LOD/collision/occlusion *modelling* decisions, destructible/state
> prop *meshes*, production cost tiers, and the Chapter 1 prop bill.
> **Does not own:** buildings / modular building kit (**69**, new —
> walls, roofs, house shells, storey/grid contract for architecture);
> asset pipeline, import validation and per-asset/scene budgets
> (**41**, with `BOUNDARIES.md` as tie-breaker); deep Blender technique
> (**12**); texture painting craft, trim/atlas sheet layout (**54**,
> density numbers **04**); dressing, placement and storytelling (**32**);
> art direction / colour law (**30**); interiors and roof occlusion
> systems (**43**); vegetation construction (**45** — the tree in
> progress is 45's, this file only interfaces with it); terrain, ground,
> roads, water and the ground half of object contact (**53**);
> interaction verbs, prompts and state machines (**42**); controller /
> physics / collision layers law (**60**).
> Where this file summarises an owner's rule it is a summary + link;
> the owner's table wins on any conflict `[Canon — BOUNDARIES]`.

**Scope lock.** Eclipsia: 3D isometric dark-fantasy action RPG, **mobile-only Android, no desktop**,
Blazium/GDScript, Blender-made models with pixel textures, quality-first models, Chapter 1 Briarford first
`[Canon]`. Well, stairs, tree and house models are in progress; well + stairs are the current scale/texel/edge
reference pieces (candidate status — final status is independent QC, not the maker's word, and no gate in §12
has run yet). Neonyne has asked about **reusing parts**; §5 is the answer and is the core of this file: reuse is
a governed library system, not copy-pasting meshes between .blend files. Excluded topics (localization,
accessibility, marketing, monetization) are not re-proposed here `[Canon]`.

**Labels:** `[Canon]` Neonyne/canon/master-directive truth · `[Sourced]` stated by a cited source in §16
(verbatim URL) · `[Proposal]` Eclipsia rule/budget derived from sources — adopt, then validate in-engine/on
device · `[Verify]` must be checked in the installed Blazium build / on device before it is relied on. A number
with no label is a defect; fix the label, do not quote the number. Research method follows 44 (decision question
first, triangulation, take/adapt/reject, honest NOT RUN).

**Canonical numbers this file designs inside** (summary only; owners in brackets): draw calls worst view **design ≤120 / target ≤150 / ship-block >300** (BOUNDARIES single source); visible tris worst view **≤250k
pre-shadow** `[Canon — BOUNDARIES/41]`; texel density **64 px/m [superseded → 128 px/m town] candidate** (32/128 still in test, lock via
well/stairs/house capture) `[Proposal — 04/BOUNDARIES]`; GLB optimisation only `gltfpack -noq -kn -km` — no
Draco, no meshopt compression, no quantization, no KTX2/WebP until Blazium smoke proof `[Canon — 41]`. Per-asset
tri/material/texture rows live in 41 §5.1 and are **not** re-tabled here; §3 and §11 translate them into craft
and cost.

**Colour law at prop scale** `[Canon — 30 §4.1]`: white = Elyra / sanctuary / crystal only (never a large
scenery mass, never ordinary stone/cloth at full brightness); saturated purple = corruption + Elyra's
scarf/lining only; saturated red = danger / Elyra's eyes and gems / the **small** heraldic cross only; navy
cloth = Briarford heraldry, **maximum one navy banner element per prop**, always from the single shared heraldry
atlas cell (54 §12.3 — no agent redraws the cross); **corruption never appears in Briarford plaza**. A prop that
needs a reserved colour outside these meanings is redesigned, not recoloured by exception. Wear level for
Briarford props is level 1, maintained village (30 §5.3); level 2 frontier / level 3 ruin-corruption variants
are separate briefs, not dirtier defaults.

---

> **Environment-fit pointer (2026-12-28):** 04 §"Making the 3D environment
> fit the detailed 2D cast" owns environment↔cast cohesion (gates EF1–EF9,
> all NOT RUN, proposals until A/B + Neonyne verdict). This file owns prop modelling craft; prop density/detail and size-vs-Elyra follow 04 EF1/EF2/EF6 (128 px/m town proposal, H-ratio props), not a local texel table.


## 0. Verdict in one page

1. **A prop is a library citizen first, a model second** `[Proposal]`. Before any new mesh exists, the maker
   searches the parts library and prop manifest (§5.2 find-before-make). Most "new" props should resolve as:
   reuse as-is → texture/tint variant → kitbash assembly of library parts → one new part + assembly → genuinely
   new prop. New-from-scratch is the last resort and needs a written reason.
2. **Silhouette, then value, then colour, then detail** `[Sourced §16.1, §16.2; Canon 30 P1/P4]`. At isometric
   phone zoom a prop is its outline, its top face, and 1–3 identity features. Detail smaller than the readable
   screen floor (§3) is deleted or moved into texture, never modelled "because the budget allows it".
3. **Three variants or it is not a repeat family** `[Proposal, §6]`. Anything placed more than ~6 times in a
   screen or ~20 times in Briarford ships as A/B/C variants differing in at least two of: silhouette accent,
   surface/wear, attachment/dressing. Identical clones in a row and every-instance-unique both fail (32 §3.2).
4. **One material family, shared sheets** `[Proposal — 54 §10/§12]`. Props map to the shared trim sheet / prop
   atlas; a unique texture or unique material is a justified exception recorded in the brief, because draw calls
   (≤120 design) bind before triangles do.
5. **Collision, LOD, occlusion and ground contact are modelled, not patched** `[Proposal, §8]`. Every prop class
   has a decided route before modelling; "add collision later" means the prop is not done.
6. **State props are pairs, not singles** `[Proposal, §9]`. Interactable/destructible props ship intact +
   changed/broken states, shared pivot/footprint, so 42's state machines swap meshes without moving collision or
   prompts.
7. **Chapter 1 needs ~67 base unique meshes, not hundreds** `[Proposal, §11 counted bill]`: 11 hero/interactable
   + 14 standard + 14 clutter + 10 boundary/module + 12 library parts + 6 state meshes, plus ~24 variant meshes
   = **91 deliverable meshes** placing an estimated 350–500 instances. If the bill grows past ~110 deliverables,
   scope is leaking and the coordinator cuts families, not quality.
8. **Nothing here is proven yet.** Every QC gate in §12 is `NOT RUN`: no line-up capture, no density lock, no
   device proof, no reuse library audit. This file is a production system to validate on well/stairs/house, in
   that order — not a claim that it already works.

---

## 1. Reference games & pipelines — take / adapt / reject

Benchmark rule: ≥3 references for substantial work `[Canon]`. Each entry states the mechanism taken, never the
look copied (30 §8).

### 1.1 Hades (Supergiant) — reuse ratios and reserved colour

- `[Sourced]` A six-artist core team shipped 68 character models largely derived from **two base models**
  customised per character, alongside 1,400 environment textures; the pen-and-ink pivot was explicitly a
  production-speed decision on their largest project (§16.3, §16.4). Region palettes and god/accent palettes are
  kept in separate screen regions so reserved colours keep meaning (§16.3).
- `[Sourced]` Modular rooms were tried and **rejected**: making a room modular cost more than making more
  handcrafted rooms, so variety came from combat/enemies instead (§16.5).
- **Take:** aggressive base-plus-customisation reuse; reserved-colour discipline (already canon here); style
  chosen partly for production speed at volume.
- **Adapt:** our base unit is the **part** (post, beam, plank, bracket, finial — §5.4), not a whole
  character/room. Hero props (well, shrine, gate) stay handcrafted uniques like Hades rooms; repeat families
  (fence, crate, barrel, stall dressing) are where modularity pays. Hades' lesson cuts both ways: modularise
  only where repetition is real, or the kit costs more than the props.
- **Reject:** 2D-painted environment textures and portrait-first character pipeline — Eclipsia is real 3D
  geometry with pixel textures at a fixed iso camera; copying the surface would break occlusion, collision
  honesty and day/night lighting.

### 1.2 TUNIC (Andrew Shouldice) — chunky iso readability

- `[Sourced]` Fixed oblique isometric camera, low-poly geometry with enough loops to read rounded rather than
  faceted, warm-dominant / cool-shadow palette, lighting + baked AO doing the work normal maps and texture
  detail do elsewhere; miniature-diorama proportions — fat trees, chunky grass, architecture with figurine
  weight, nothing at naturalistic scale (§16.6). Visual noise was deliberately tuned down so compositions stay
  legible (§16.7).
- **Take:** exaggerated thickness and top-face emphasis (§3, §4); detail rationing as a feature; one warm/cool
  light logic across every prop.
- **Adapt:** Eclipsia keeps pixel-cluster texture detail (54) where TUNIC uses near-flat colour, so our noise
  budget is spent in texture clusters, and geometry stays chunkier than texture detail suggests. Baked AO
  becomes subtle vertex-colour / texture contact darkening only — never baked directional light (day/night, 30
  §4.5).
- **Reject:** smooth ceramic shading as the family look and vertex-colour-only surfaces; both would dissolve the
  pixel-texel identity and the well/stairs reference standard.

### 1.3 Death's Door (Acid Nerve) — district identity, clean lushness

- `[Sourced]` Isometric adventure whose districts each carry a distinct palette and identity, lush yet clean,
  with secrets hidden by isometric geometry (§16.8, §16.9).
- **Take:** per-district prop vocabulary (Briarford plaza vs outskirts vs battlefield edge must differ in prop
  families, not just tint — 32 §4.3, 30 §4.3); clean silhouettes under dense dressing.
- **Adapt:** district identity via **family selection + wear level + accent rationing** from the same library,
  so a battlefield fence is the Briarford fence family at wear 2 with barricade attachments, not a second fence
  system.
- **Reject:** bespoke-everything production as a model for us. The sources give no reuse-library evidence for
  Death's Door, and an agent studio without a library drifts into collage (30 §1.1); also reject
  hidden-by-geometry secrets that fight touch readability and occlusion fairness (43/50 own that call).

### 1.4 Modular-kit pipeline (UE5/general environment art) — the contract

- `[Sourced]` A modular kit is a contract signed before modelling: grid module, pivot convention, texel-density
  target — changing any one later invalidates every piece; greyboxing from the kit's own proxy pieces avoids
  building the level twice; trim sheets put many meshes on one material/texture, cutting memory and draw calls;
  repetition ("sameness"), not gaps, is the kit failure mode (§16.10, §16.11).
- `[Sourced]` Kitbashing from parts: generate/model a small set of reusable parts instead of finished objects
  when shapes repeat; 8–12 well-chosen parts can carry an environment; pivots at joining faces; one
  scale/orientation/material language; name parts by function so the kit stays searchable; two or three variants
  per part usually read as variety (§16.12).
- **Take:** contract-first (grid/pivot/density locked before volume production), proxy greybox = library
  blockouts at final dimensions, trim/atlas sharing, variant counts, functional naming.
- **Adapt:** densities in those guides (512–1024 px/m) are painted- style numbers and are **superseded** here by
  the 64 px/m [superseded → 128 px/m town] pixel candidate `[Canon — BOUNDARIES]`; pivot convention follows 41 §3.2 (ground-contact centre
  for props, hinge for doors/gates, inner corner for corners), not the corner-pivot convention of UE kits — one
  convention per family, recorded, never mixed.
- **Reject:** UE-specific tooling, Megascans/photogrammetry surfaces, decal-heavy breakup (alpha cost on tile
  GPUs, 52), and any kit piece whose only justification is "kits have one".

### 1.5 Blender Asset Browser — catalog mechanics

- `[Sourced]` Blender's Asset Browser organises reusable data-blocks into libraries and nested catalogs
  independent of folder structure; **Link** keeps an asset read-only and propagates source edits, **Append**
  copies it and its dependencies for independent editing (§16.13).
- **Take:** catalog taxonomy (§5.3) and the link-vs-append distinction as the mental model for "reference a
  part" vs "fork a part".
- **Adapt:** agents work headless (12 §headless); the **manifest** (§5.5), not a GUI browser, is the searchable
  truth. Asset Browser catalogs may mirror the manifest for human browsing `[Verify]` — if they disagree,
  manifest wins and the catalog is regenerated.
- **Reject:** append-forking as a default. A forked part that drifts from its source is exactly the "every
  banner different" failure in geometry form.

### 1.6 What no reference gives us

No reference settles: pixel-texel density at phone iso zoom (04's capture test), Blazium-specific LOD/occlusion
behaviour `[Verify]`, touch-first prop readability, or agent-parallel library governance. Those are Eclipsia
proposals below, gated in §12, not borrowed facts.

---

## 2. Prop classes / taxonomy

Two axes, both recorded in the brief and manifest. **Production class** (this file) decides modelling craft,
budget tier, LOD, collision and variant duty. **Gameplay/story class** (32 §3.1, 42 §2) decides placement
meaning and interaction. A prop with only one axis filled is not briefed.

### 2.1 Production classes `[Proposal]`

| Class | Definition | Briarford examples | Craft consequences |
|---|---|---|---|
| **P0 Library part** | Sub-assembly, never placed alone; exists to be kitbashed | post, beam, plank, bracket, wheel, finial, hinge set | Strictest pivot/join contract (§5.4); bevelled; atlas/trim mapped; variant duty by family |
| **P1 Hero / landmark** | Unique, named, navigation or story focus | well, shrine, village gate, banner pole, memorial stone | Handcrafted silhouette; 1–2 materials max (41); hand-checked LOD; never duplicated nearby (32) |
| **P2 Interactable / state** | Has a verb or state change (42) | door leaf, chest, notice board, lever, sanctuary fittings | Intact+changed pair (§9); hinge/state pivots; accent/value separation; prompt-clear silhouette |
| **P3 Standard repeat** | Placed many times, mid size | barrel, crate, lamp post, stall frame, bench, cart, fence run | 3-variant rule (§6); shared atlas/trim; instancing/MultiMesh candidate; simple collision |
| **P4 Clutter / dressing** | Small, clustered by use (32) | bucket, sack, mug, herb bundle, rope coil, basket | Silhouette + palette only; no/minimal collision; visibility-range hide, no LOD meshes; merged/instanced in clusters |
| **P5 Boundary / module** | Snaps in runs, defines edges and level change | fence segment/corner/gate, stairs flight/landing, railing, palisade | Grid/pivot contract (§5.4, interface 69/53); exact connection edges; ramp collision for stairs; A/B/C + damaged variant |
| **P6 Interior furniture** | Seen in cutaway interiors (43) | table, stool, shelf, workbench, bed frame, hearth set | Lower clutter density (32 §5.4); value separation from Elyra's black cloak; visibility tied to reveal state |
| **P7 Backdrop / filler** | Distant, never approached | distant roof chunk, ruin silhouette, far palisade | Lowest detail; silhouette + value only; aggressive LOD/visibility; no collision |

Boundary rules:

- Buildings and their wall/roof/floor pieces are **69's**, even when they look like "big props". This file
  supplies 69 with P0 parts (beams, brackets, finials) and P2 door leaves, and consumes 69's grid/storey
  contract — it does not re-decide it.
- Trees, bushes, grass and crops are **45's**; rocks/terrain chunks are **53's**. A planter box is a prop; the
  plant in it is not.
- Elyra's shards, weapons forms and character gear are not props. Shards assemble into forms, never solid
  standalone weapons `[Canon]`; no prop may borrow white-crystal language to look important.
- If a prop fits two classes, the **stricter** class governs (interactable fence gate = P2+P5: state pair *and*
  snap contract).

### 2.2 Gameplay/story overlay (summary + link)

Landmark / functional / story cluster / lived-in dressing / ground story / boundary-warning per 32 §3.1; talk /
door / pickup / sanctuary / examine / quest object / container / sign per 42 §2. The overlay adds duties, e.g. a
P4 bucket in a story cluster gets a brief and a removal test (32 §2.1), while the same bucket as dressing only
needs the use test (32 §5.1). Placement, clustering and framing are 32's; this file guarantees the meshes make
those placements possible (pivots, footprints, variants, contact skirts).

### 2.3 Class assignment checklist (in every brief)

- [ ] Production class P0–P7 + gameplay/story class named.
- [ ] Expected placement count in Briarford (drives variant duty §6 and instancing §8). "A few" is not a count;
      estimate a range.
- [ ] Wear level (30 §5.3) and district(s) it may appear in.
- [ ] Reserved-colour use, if any, with canon authority (§header).
- [ ] State pair needed? Collision needed? Occluder risk (tall prop on a path, 32 §3.2/43 §5)?

---

## 3. Silhouette-first craft & detail budget by screen size

### 3.1 The order of decisions `[Proposal, after 12/30]`

1. **Primary mass** — one dominant shape readable flat-black at gameplay size (well = ring + roof; stall =
   counter + canopy; lamp = post + lantern head). If a stranger cannot name it from the silhouette, change
   masses, not detail.
2. **Secondary masses** — 1–2 supporting forms that explain function (crank + bucket, stall shelves, gate
   crossbar). Geometry.
3. **Tertiary detail** — stone courses, plank gaps, nails, cracks, moss. Texture first (54); geometry only if it
   breaks silhouette or catches a highlight line.
4. **Value split** — lit top vs darker side under the one key light (30 §6); touching surfaces never share
   value. Checked in greyscale, not by hue.
5. **Colour/accent** — palette family (30 §4.3), at most one saturated accent per prop, reserved colours only
   per canon.

Top faces are the "front" of an iso prop `[Sourced via 12]`: roofs, rims, treads, counter tops and canopy tops
get silhouette and UV priority; undersides are deleted unless a cutaway/interior view (43) can see them.
Vertical exaggeration (taller roof, longer post) reads; horizontal fine detail compresses under camera pitch.

### 3.2 Screen-size detail floor

`[Sourced method, 12]` screen px per metre ≈ viewport height px / visible world height m; minimum readable
feature ≈ 3–4 px / screen-px-per-metre. Worked example from 12 (proposal numbers until camera pitch/zoom lock —
pitch is still undecided between −30°/45° dimetric and −35.264°/45° true iso `[Canon — BOUNDARIES]`, phone A/B
owed): ~14 m visible height on a 1080 px render ≈ 77 px/m, so a 3 px feature ≈ 4 cm. `[Verify]` recompute with
the locked camera and render scale (52: Medium 0.67 preset) before locking any minimum-thickness number; design
scale is the *rendered* phone frame, not the Blender viewport.

Detail allocation by on-screen size `[Proposal]`:

| Feature size at gameplay zoom | Treatment |
|---|---|
| ≥ ~8 px and on silhouette | Model it; bevel/chamfer hero edges (§4) |
| ~3–8 px | Model only if identity/function; else texture cluster + value contrast |
| < ~3 px | Delete or merge into a bigger shape; texture noise at this scale is shimmer, not detail |
| Identity-critical at any size (cross, crank, handle, hinge) | Thicken beyond reality until it clears the floor; record the exaggeration so the family matches |

Consequences that are rules, not taste:

- Posts, rails, ropes, handles, rungs and roof overhangs are **thicker than real** (starting proposals: posts
  0.15–0.20 m, rails/handles ≥0.06 m, rope as a tapered box ≥0.05 m — validate against well/stairs capture
  `[Verify]`).
- Cylinder sides: 8 small/background, 12 standard (barrel, well ring), 16 only for large hero curves seen close
  `[Proposal — 41]`. More sides than the silhouette needs wastes tris and shrinks texels per face.
- Flat panels get almost no triangles; spend where the outline curves or breaks. Remove never-seen faces
  (undersides, inside closed boxes) — but never a face a cutaway, doorway or dash-under view can reach (43).
- Judge in this order: flat-black silhouette at gameplay size → greyscale value → colour → night state →
  phone-width shrink. Blender close-up approval is an anti-pattern (§13).

### 3.3 Proportion language (Briarford family) `[Proposal]`

Invariant across the family (30 §9.1 form): chunky posts/beams, steep pitched caps on well/stall/shrine, stone
base course on anything masonry, timber framing rhythm shared with 69's buildings, desaturated slate/thatch caps
(never red, never white, never saturated purple `[Canon]`), warm-grey stone, mid-brown timber darker than
stone's lit face and lighter than Elyra's cloak. Variable: height within class range, cap pitch within the
locked family angle, dressing attachments, wear marks. Exceptional: the well and shrine may exceed height/accent
norms as landmarks — named in brief, not by drift. Prohibited: photographic texture, baked sunset,
red/purple/white scenery masses, navy cloth beyond one banner element, corruption in the plaza `[Canon]`.

---

## 4. Form craft: bevels, weighted normals, topology (prop scale)

Deep technique is 12's; this section is the prop-scale application and the per-class settings a maker copies
without re-deriving them.

### 4.1 Bevel policy `[Proposal, after 12 §Bevels]`

A mathematically sharp 90° edge catches no highlight and reads card-like; a small chamfer draws the highlight
line that sells solidity `[Sourced via 12]`. But bevels multiply faces, and at 64 px/m [superseded → 128 px/m town] candidate density one
texel ≈ 1.6 cm — a bevel narrower than ~1 texel may shimmer.

| Class | Bevel | Width proposal |
|---|---|---|
| P1 hero / P2 interactable | 1-segment chamfer on silhouette + touch edges | ~1–2 cm, checked against texel size in capture |
| P0 library part | 1-segment chamfer on exposed edges; **never on join/mating faces** | ~1 cm; join faces stay flat and exact |
| P3 standard repeat | Chamfer top/silhouette edges only | ~1 cm |
| P5 boundary/module | Chamfer top edge (fence rail, stair nosing); connection edges exact | ~1 cm |
| P4 clutter / P7 backdrop | No geometry bevel; painted edge highlight in texture (54) | — |

Bevel by **weight** (tag hero edges) for P1/P2, by **angle** (~30°) for kits/modules; weighted-normal modifier
last in stack, face-area weighting, keep-sharp on `[Sourced via 12]`. If clamp overlap silently caps the bevel,
fix the nearby geometry — do not force width. A bevel that only exists in the .blend modifier stack but was not
applied/exported does not exist.

### 4.2 Normals & shading family `[Proposal]`

- Default: smooth-by-angle (~30°) + weighted normals — round where curved (well ring, barrel), hard where
  designed hard (crate, beam). Sharp edge = UV seam (54 §4.1).
- Flat shading only where faceting *is* the identity (crystal, broken stone, P7 ruin chunks). Mixing flat-shaded
  heroes beside smooth-by-angle kit pieces reads as two games; record the choice per family in the manifest.
- Split vertices (seams, sharp edges, flat faces, material borders) are real GPU cost even when tri count is
  flat `[Sourced via 12]`; count exported GLB verts, not .blend verts (validator, 41 §8).
- Flipped/non-manifold geometry fails before shading is discussed: face orientation outward, merge-by-distance,
  0 n-gons in export copy, deliberate triangulation `[Proposal — 41 §4.2]`.

### 4.3 Topology & construction routes `[Proposal, after 12]`

- Direct low-poly modelling is the default for props. Boolean kitbash is allowed for cutouts/holes **with
  mandatory cleanup** (n-gons/bad flow never ship). Subdivision is a preview/bake tool, not a shipping density.
  Sculpt→retopo only for organic hero pieces (memorial stone, gnarled stump) — never crisp architecture.
- **Sculta is blockout/reference only** `[Canon — task lock]`: anything originating there ends as a clean
  low-poly mesh + UVs in Blender before GLB; sculpt-density meshes never ship. Blender + its addons are the
  production route; addon-specific craft (paint, bake) is 54's, deep modelling 12's.
- Asymmetry is cheap charm (2–5° lean, slight sag) on placed props `[Sourced via 12]` — **never** on P0 join
  faces, P5 connection edges, pivots, or anything that must snap/tile.
- Mirror/array for symmetric/repeated structure; array offset must match the grid exactly or the run drifts
  (fence, stairs, palisade).

### 4.4 Pivots, scale, facing (summary + link)

1 unit = 1 m, root scale 1.0, transforms applied, no per-instance scale fudges in scenes — fix in Blender
`[Proposal — 41 §3.2]`. Pivots: ground-contact centre of footprint (most props), hinge edge (doors/gates), join
face (P0 parts, §5.4), inner corner at ground (corner modules), bottom-centre of opening (frames). Elyra
reference capsule ~0.35 m radius / ~1.7 m height `[Proposal — 41]` is in every prop scene (REF collection with 1
m cube + well/stairs references); doorways, stairs, counters and handles are tested against her, not by eye.
Naming follows 41 §3.1 (`prop_briar_well`, `kit_briar_stairs_flight_4step`); older `mod_…`/`house_briarford_…`
examples migrate on next touch, not by mass rename.

---

## 5. The reuse library system (core)

Neonyne's question — can parts be reused? — answered as a system: **yes, and reuse is the default production
route.** What makes reuse safe instead of sloppy is governance: a searchable library, a find-before-make rule,
join contracts, and a ban on silent forks. Without governance, reuse produces the two failures Neonyne has
already rejected: every banner different (forks drifting) and everything identical (clones without variants).

### 5.1 Reuse ladder — cheapest sufficient route wins `[Proposal]`

Every prop ticket resolves at the highest rung that satisfies the brief. Descending a rung needs the reason
written in the ticket.

| Rung | Route | Cost tier (§11) | Example |
|---|---|---|---|
| R0 | **Reuse as-is** — place existing prop/part, new transform only | T0 | fence segment runs the garden edge |
| R1 | **Variant** — existing mesh, new texture cell / tint / wear / attachment swap | T1 | barrel_b: mossy base + rope coil attachment |
| R2 | **Kitbash assembly** — new prop assembled from P0 parts (+ ≤1 small new piece) | T2 | market stall = posts + beams + counter planks + canopy cap part |
| R3 | **New part + assembly** — one new P0 part enters the library, prop assembled from parts | T2–T3 | well crank handle becomes `part_briar_handle_crank`, reused on gate winch |
| R4 | **New prop** — genuinely new silhouette/function | T3–T4 | shrine, memorial stone, notice board |
| R5 | **New system prop** — state pair / animated / destructible | T5 | chest open/closed, breakable crate pair |

Rules of the ladder:

- R4/R5 tickets must cite the library search (§5.2) that failed: what was found, why it could not serve. "I
  didn't look" and "making it fresh was faster" are both rejects — fresh is only faster until the second agent
  makes the same thing differently.
- A part used by **≥2 props or ≥3 placements** is promoted to P0 library status with full contract (§5.4); a
  one-off sub-piece stays inside its prop's .blend and is not library clutter.
- Reuse never crosses canon lines: a corruption part never kitbashes into a plaza prop; a sanctuary-white part
  never becomes village furniture; heraldry parts carry the one-banner rule with them wherever they land
  `[Canon]`.
- Reuse across regions reuses the **system** (parts, contracts, sheet layout), not Briarford's identity:
  South/East/North/Center families differ in at least two of material, silhouette, palette family, light
  temperature (30 §4.3). Recoloured Briarford props in another region are a reskin, not a region.

### 5.2 Find-before-make rule (for agents) `[Proposal]`

Mandatory, in order, before modelling anything:

1. **Search the manifest** (§5.5) by function tags and synonyms (bucket/pail, crate/box, lamp/lantern — tags
   carry synonyms so search does not depend on guessing the maker's noun).
2. **Search the parts catalog** (§5.3) and the proof-sheet scene (54 §13.2): look at the contact sheet, not just
   names. A part you cannot picture you will not reuse.
3. **Check in-progress tickets** for the same family — two agents modelling the same barrel in parallel is a
   coordinator defect; the second ticket becomes variant/assembly work instead.
4. **Decide the rung** (R0–R5) and record it in the ticket with manifest IDs considered. R4+ records why each
   candidate failed (silhouette, footprint, class, canon, wear level).
5. Only then model — and whatever is modelled is **admitted to the library** (§5.6) or explicitly recorded as a
   one-off with reason.

Search evidence is part of QC (§12, gate G03-2): a prop delivered without a recorded search is returned, however
good it looks.

### 5.3 Library organisation: folders & catalog `[Proposal]`

Folder layout follows 41 §2 (owner); the prop/parts slice is:

```text
assets/
  props/briar/            prop_briar_<name>[_<variant>].glb (+ wrapper)
  parts/briar/            part_briar_<name>[_<variant>].glb   (P0)
  kit/briar/              kit_briar_<piece>_<size>.glb        (P5; buildings = 69)
  materials/              shared mat_* + trim/atlas sheets (54)
docs/assets/
  manifest.json           single searchable truth (41 §10 + §5.5 fields)
  prop-library.md         human index: families, contact-sheet link, rulings
```

- Source `.blend` shares the GLB basename and lives beside/mirrored to it (41 §2); a part whose source only
  exists on one agent's scratch path does not exist.
- Catalog taxonomy (mirrored in Blender Asset Browser if adopted `[Verify]`, §1.5): `Parts/Structure` (post,
  beam, plank, bracket), `Parts/Furniture` (leg, top, shelf), `Parts/Fittings` (handle, hinge, hook, wheel,
  finial), `Props/Hero`, `Props/Standard`, `Props/Clutter`, `Props/State`, `Modules/Boundary`, `Modules/Stairs`.
  One catalog per asset (Blender constraint `[Sourced §16.13]`); cross-cutting discovery is the manifest's tags,
  not duplicate catalog entries.
- `part_` is a proposed class prefix extending 41 §3.1's list; coordinator/41 owner confirms it in the same
  change that creates the first P0 part, and the validator regex is updated then — not silently assumed here
  `[Verify]`.
- Thumbnails/contact sheet: every admitted part/prop gets a gameplay-zoom thumbnail in the proof scene (54
  §13.2). A library without pictures is a list agents will not search.

### 5.4 Part join contract (what makes kitbash snap) `[Proposal]`

Every P0 part documents, in manifest + kit README:

- **Footprint & join faces:** exact dimensions (multiples of 0.05 m proposal, grid multiples for P5), which
  faces mate, mating faces flat, unbevelled, with matching edge spacing where pieces connect.
- **Pivot at the join** for parts that attach (bracket, handle, finial: pivot on the mating face so
  rotation/snapping is predictable `[Sourced §16.12]`); ground-contact centre for parts that stand (post, leg).
  One rule per part family, recorded.
- **Orientation:** front direction and up axis stated; mirrored use allowed/forbidden (mirroring doubles a kit
  `[Sourced §16.12]` but mirrors heraldry/text — forbidden for banner/sign parts).
- **Material/UV assignment:** trim strip or atlas cell IDs (54); a part never brings its own texture.
- **Scale band:** allowed instance scale range (proposal 0.9–1.1 for props, 1.0 exact for P5 modules; beyond
  that, texel density and thickness language break — make a variant instead).
- **Collision contribution:** none / included in assembly proxy / own primitive. Assemblies get one simple proxy
  (§8), not a pile of part colliders.

Assembly rules: parts butt with no visible gaps and no interpenetration beyond a recorded sink allowance; joins
are **legible** — a bracket, collar, strap or beam-end explains the connection (transition pieces are the ones
kits forget `[Sourced §16.12]`-adjacent craft); an assembly that reads as "parts store" fails silhouette review
(§3) even if every part is correct.

### 5.5 Manifest fields for props/parts `[Proposal, extends 41 §10]`

```json
{
  "id": "part_briar_post_oak",
  "class": "P0", "story_class": "lived-in",
  "tags": ["post", "timber", "support", "stall", "fence"],
  "synonyms": ["pole", "upright"],
  "status": "candidate | final | deprecated",
  "rung": "R3", "source_blend": "…", "glb": "…",
  "dims_m": [0.18, 2.4, 0.18], "pivot": "ground-centre",
  "join_faces": ["top", "sides"], "mirror_ok": true,
  "scale_band": [0.9, 1.1],
  "material": "mat_briar_trim", "uv": "trim:beam",
  "tris_lod0": 0, "collision": "assembly-proxy",
  "variants": ["part_briar_post_oak_b"],
  "used_by": ["prop_briar_stall", "kit_briar_fence_segment"],
  "wear_levels": [1, 2], "reserved_colour": "none",
  "provenance": "original | cc0:<source+licence>",
  "qc": {"lineup": "NOT RUN", "device": "NOT RUN"}
}
```

`used_by` is maintained on admission and on every new assembly — it is the impact list when a part changes
(§5.7). Counts in §11 are generated from the manifest once it exists; until then the bill is a proposal, not a
measurement.

### 5.6 Library admission (how a part/prop enters) `[Proposal]`

1. Brief + search record (§5.2) + rung decision.
2. Model to class craft (§3/§4), UV to shared sheet (54), pivot/ join contract (§5.4), naming (41).
3. Thumbnail in proof scene beside well/stairs + Elyra reference.
4. Manifest entry complete (§5.5), `status: candidate`.
5. Independent code/proof QC (§12); art look/final = user's verdict, no independent art-QC gate `[Canon]`. Candidate parts may be kitbashed,
   but assemblies inheriting a candidate part are candidate too.
6. CC0/external bases only with licence + provenance recorded and recolour/rework to family (41 §10); "free
   download" is not a licence `[Sourced method, 44]`. No paid assets/APIs `[Canon]`.

### 5.7 Change, fork and deprecation governance `[Proposal]`

- **Fix at the source.** A defect in a part is fixed in the part; every `used_by` assembly is re-exported and
  spot-captured. Fixing one instance by editing an assembly copy is a silent fork — the exact mechanism behind
  inconsistent banners.
- **Link, don't append** (§1.5): assemblies reference library parts; append-forking requires a ticket stating
  why the fork must diverge forever, and the fork gets a new ID + family ruling (30 §9.1).
- **Breaking changes** (footprint, pivot, join face, UV strip, material) bump the part to a new variant ID; old
  ID is deprecated, placements migrate deliberately, then the old mesh is deleted (non-needed material is
  deleted, not archived `[Canon]` — licence/canon-history records excepted, labelled historical).
- **Deprecation:** `status: deprecated` + replacement ID + reason in manifest; deprecated parts fail
  find-before-make for new work but existing placements are migrated, not broken overnight.
- **Library audit** each milestone (with 44/BOUNDARIES audit): duplicate-silhouette scan, orphan parts (used_by
  empty), fork detection (same dims/tags, different IDs), status honesty (candidate masquerading as final).
  Owner: coordinator assigns; findings are tickets, not chat complaints.

---

## 6. Variant production — the 3-variants rule

### 6.1 The rule `[Proposal]`

Any P3/P5 family placed **>~6 times in one screen or >~20 times in Briarford** ships **three variants A/B/C**
before mass placement. P4 clutter families placed in clusters ship three **cluster recipes** (arrangements) and
at least two mesh/texture variants. P1 heroes have no variants (uniqueness is their job); P2 state props have
states instead (§9). Thresholds are proposals to tune from the first street capture — repetition is judged on
screen, not in the manifest.

Variants must differ in **at least two** of these levers, visibly at gameplay zoom:

| Lever | Examples | Cost |
|---|---|---|
| Silhouette accent | barrel with/without lid stack; fence with taller corner post; crate with diagonal brace | small geometry |
| Surface / wear | mossy base, patched plank, scuffed rim, faded cloth (wear level held) | texture cell / vertex tint |
| Attachment / dressing | rope coil on top, herb bundle hung, bucket beside, banner plain vs cross (one per prop `[Canon]`) | R1 assembly |
| Orientation / arrangement | rotation, mirror (where allowed), cluster recipe, lean within §4.3 | free at placement |

Rotation alone is not a variant. Tint alone is not a variant. A/B/C that read identical in the line-up capture
are one variant with three filenames — fail.

### 6.2 What may vary / what may never vary `[Proposal]`

May vary: silhouette accent, surface/wear marks, attachments, cloth cell choice (plain navy / navy+cross /
weathered navy+cross, 54 §12.3), height within class band, dressing cluster. May **never** vary within a family:
footprint and collision proxy, pivot, join/connection edges, texel density, material/sheet, palette family,
heraldry drawing, reserved-colour meaning, wear level (a wear-3 "variant" in Briarford is a different brief),
interaction language (same look = same verb, 32/42).

Naming: `<id>_a/_b/_c` for variants; state suffixes are semantic (`_broken`, `_open`, `_mossy` only when moss is
the state, not decoration) per 41 §3.1 variant token. Variant meshes share UV layout with the base wherever
possible so texture variants and geometry variants compose (3 geometry × 2 surface = 6 reads).

### 6.3 Anti-repetition at placement (interface to 32/26)

Variants only work if placement mixes them: no two identical variants adjacent in a run/cluster; A/B/C
distribution roughly even, hero-adjacent placements get the cleanest variant; dressing clusters break runs at
irregular intervals. Scatter/distribution systems are 26's, placement meaning 32's — this file's duty is that
the library *contains* enough difference to place.

---

## 7. Shared materials, trim & atlas (interface to 54)

Texture craft, sheet layout and painting are **54's**; density numbers **04's**; material families **30 §5**.
Prop-side duties:

- Decision order per prop (54 §10): share a trim strip → tiling field → atlas cell → unique texture (justified
  exception only). Unique-by-default is the draw-call and inconsistency failure.
- Briarford starting sheets (54 §12.1 proposal): one 256² trim sheet + one 256² prop atlas at the 64 px/m [superseded → 128 px/m town]
  candidate; strip heights snap to texel grid; heraldry lives in **one atlas cell** (navy + one small red cross)
  — every banner maps there.
- One shared material per sheet (`mat_briar_trim`, `mat_briar_props`); per-prop material copies are future
  inconsistency with a delay (30 §5.2). Emissive only for reserved signals: lamp/window warmth, sanctuary white,
  corruption purple (never plaza), danger telegraph `[Canon]`.
- No normal/roughness maps by default in the pixel look; exception route with recorded reason + before/after
  capture (41/54 §11.2). No baked directional light/shadow in albedo; subtle contact darkening only, day/night
  is engine light (30 §4.5).
- Vertex colour: tint variation, base dirt, fake AO — exported as `COLOR_0`, subtle enough that night still
  works. It is a variant lever (§6), not a second texture system.
- Backface culling on unless whitelisted (cloth/banner sheets, foliage cards — 45); alpha-scissor/hash preferred
  over blend on mobile (41). A double-sided banner is a recorded exception with its cost counted, not a default.
- Tiling textures never live inside an atlas cell (repeat wrap repeats the whole atlas) `[Proposal — 41 §4.3]`.

---

## 8. LOD, collision, occlusion & ground contact per prop class

Budgets and import routes are 41's; collision layers law is 60's; occlusion systems 43's; ground half of contact
53 §8. This section is the modelling-side route per class so no prop is built without its answers.

### 8.1 LOD / visibility `[Proposal, after 41 §6.1]`

Godot/Blazium generates automatic mesh LODs on glTF import (meshoptimizer, screen-coverage threshold); hand-made
`_LOD1` meshes inside a GLB arrive as extra stacked nodes, so artist LODs use visibility ranges `[Sourced via
41]`. Iso distance is near-constant, so LOD value is mostly zoom-out, weaker phones and streaming edges —
popping at gameplay zoom means the threshold is wrong, not the model `[Verify]` in Blazium build.

| Class | Route |
|---|---|
| P0 part | No own LOD; inherits assembly route. Never simplify join faces |
| P1 hero | Import auto-LOD on + inspect; hand LOD via visibility range if silhouette breaks (roof ridge, crank, finial are first casualties) |
| P2 state | Same as P1/P3 by size; both states share LOD route so swaps don't pop |
| P3 standard repeat | Auto-LOD on; instanced/MultiMesh in chunks where counts are high (chunking §8.4) |
| P4 clutter | No LOD meshes; visibility-range hide beyond gameplay relevance, hard switch (fade off — alpha fade forces transparent cost) |
| P5 module | Auto-LOD on for runs; connection edges and top silhouette protected; stairs keep tread read |
| P6 interior | Visibility tied to 43 reveal state first, distance second |
| P7 backdrop | Aggressive LOD/visibility; silhouette + value only; first to cull |

LOD ratios where hand-made: LOD1 ≈40–50%, LOD2 ≈15–25% of LOD0 `[Sourced via 41]`. LODs keep the same
material/atlas — LOD saves vertex work, not draw calls.

### 8.2 Collision `[Proposal, after 41 §6.2 / 60]`

Simple authored shapes, never the render mesh for anything Elyra or enemies touch repeatedly; invisible blockers
only where visuals already imply blocking (gameplay honesty, 32 §2.5).

| Class | Route |
|---|---|
| P0 part | None alone; assembly proxy covers it |
| P1 hero | Convex proxy (`…-convcolonly`) or primitive set in wrapper; well ring blocks, interior disc does not invite falling in |
| P2 state | Wrapper shapes on the moving/state part; hinge pivot; navmesh/obstacle updates on open/close (42 §9.2) |
| P3 standard | One box/cylinder proxy per prop; stacks get one proxy for the stack |
| P4 clutter | **No collision** (cheapest correct answer) unless it blocks a path — then it is reclassed and proxied |
| P5 module | Fence/palisade: box per segment run (merged where static); **stairs: smooth ramp box, never per-step**, climb-tested with Elyra capsule + floor snap |
| P6 interior | Furniture proxies keep door lanes/NPC anchors clear (43 §11 metrics) |
| P7 backdrop | None |

Suffix mechanics (`-col`, `-convcolonly`, `-occ`, …) are exact and case-sensitive per 41 §6.2; validator checks
import toggles stay on `[Verify]`. Dynamic/rigid props only if physics gameplay is briefed; dynamic trimesh is
banned (41).

### 8.3 Occlusion (prop side) `[Proposal, after 43]`

- Tall props (banner pole, lamp, stall canopy, gate) never stand where they hide Elyra/enemies on paths at iso
  zoom (32 §3.2); if a landmark must, its occluder treatment is recorded in scene notes and it joins 43's
  fade-group system — props do not invent private fade shaders.
- No occluders baked from fade groups (a faded roof must not cull what it now reveals, 43 §12). Occlusion
  culling (`OccluderInstance3D`) is tested only where profiled useful (dense interiors), kept only on measured
  win `[Verify]`.
- Chunk merged/scatter geometry so frustum culling has something to cull; one giant village mesh always draws
  `[Sourced via 12]`.

### 8.4 Instancing & draw-call discipline `[Proposal]`

Shared mesh + shared material for repeats; MultiMesh for many copies, **chunked spatially** — MultiMesh draws
all instances at one LOD and culls as a whole `[Sourced §16.14]`, so chunk size ≈ LOD0 distance band, per-chunk
visibility range, tight AABB. Automatic instancing of identical MeshInstance3D is not assumed on Mobile renderer
(41 §5.2). Every prop brief states its expected worst-view draw-call contribution; the plaza-combat worst view
must hold ≤120 design `[Canon — BOUNDARIES]`, counted with shadow, UI and VFX, not props alone.

### 8.5 Ground contact (prop half; ground half is 53 §8)

Floating props are a named past failure; contact is a system `[Proposal — 53 §8]`. Prop-side duties:

1. **Skirt/base built in:** foundation stones, post collar, gravel apron lip, root-flare equivalent for stumps,
   threshold apron — modelled as part of the prop or as a P0 skirt part, sunk slightly (proposal 0.02–0.05 m) so
   slope/uneven ground never opens a gap.
2. **Pivot honesty:** ground-contact centre at the skirt's bearing plane; placement at y=0 on flat ground needs
   no offset. Slope placements use recorded tilt/sink allowances, not per-instance floating fixes.
3. **Contact stain request:** brief states the stain cause (drip line, traffic scuff, damp base) for 53's baked
   ground stain; transparent blob decals per prop are banned (overdraw/sorting).
4. **Shadow/AO:** real directional shadow + subtle baked contact darkening at bases; blob shadows are for
   actors, not static props (53 §8).
5. QC: pick any placed prop in capture — if you cannot see *why* it stays there (skirt, stain, shadow,
   deformation), it floats and fails (§12).

---

## 9. Interactable & destructible props (meshes for 42's systems)

Verbs, prompts, priority, persistence and soft-lock matrix are **42's**; balance/HP numbers are 48/07's. This
file delivers the meshes and state pairs those systems swap.

### 9.1 Interactable prop modelling `[Proposal]`

- Classify first (42 §2): door/gate, container, examine/sign, quest object, sanctuary fitting, pickup
  presentation. Class decides press/hold, combat legality and persistence — modelling before classification
  produces props with no verb.
- **Same look = same verb** (32): all examine props share accent/ value language; sanctuary fittings may use
  crystal-white/gold, generic pickups must not borrow it `[Canon — 42 §2]`.
- State pair shares footprint, pivot and collision envelope: door closed/open (hinge pivot, swing arc clear of
  props/NPC anchors), chest closed/open (lid arc, contents glow only if briefed), lever up/down, seal
  intact/broken. Prompt anchor point recorded in manifest so 42's label never floats inside geometry.
- Locked/sealed states are **readable meshes**, not just prompts: bar, chain, corruption seal (purple only where
  canon allows, never plaza) — the player sees why before reading why.
- Signs/notice boards: unique UVs (mirrored text reads backwards), face angled to iso camera read, text itself
  is texture/writers' (13/32), never modelled letters at this scale.

### 9.2 Destructible props `[Proposal]`

Destructibles are a costed system, not a checkbox. Reference practice: pre-authored break states swapped in at
impact are deterministic and cheap; live fracture simulation is a fidelity/ budget trade Eclipsia does not need
`[Sourced §16.15]`; pooled low-poly shard chunks recycled after a few seconds give the read at a fraction of
runtime cost `[Sourced §16.16]` (adapted — VR numbers do not transfer, the pooling mechanism does).

Eclipsia route, if/when destructibles are briefed for Ch1 (open decision §14 — not assumed):

- **Whitelist only:** breakable crate, pot, barrel (non-explosive in Briarford), fence section at battlefield
  edge. Homes, stalls, well, shrine, banners and anything heraldic are never destructible in the maintained
  village — destroying home is a story beat, not ambient juice `[Proposal, after 32 §4]`.
- **Pair + debris:** intact mesh, broken-state mesh (same footprint/pivot, lowered silhouette, readable as "was
  a crate"), plus a shared pooled debris set (planks/shards from P0 parts) with lifetime and cap counted in
  worst-view budget.
- **Collision/nav swap:** broken state removes or lowers the proxy and updates navmesh/obstacle in the same
  transaction (42 §11 soft-lock matrix applies: death, fast-travel, reload, stream-out mid-break all land in a
  named state).
- **Persistence/respawn** is a design decision recorded per class (once / rest-reset / timed) — modelling
  assumes nothing; the broken mesh must exist either way. A world where every crate is gone forever and a world
  where crates magically return both need the decision written before placement `[Proposal]`.
- **Combat readability:** breakables in combat spaces must not read as enemies/telegraphs; red is danger
  language `[Canon]` — no red explosive barrels in Briarford; if explosive props ever exist elsewhere, red
  banding is their danger signal and 07/48 own the numbers.
- Drops/loot presentation follows 42 §9.3 (no conventional gear `[Canon]`); the prop file supplies
  container/pickup meshes only.

### 9.3 Animated props

Crank turning, banner sway, lamp flicker, laundry: ambient motion is rationed (32 §8.2) and cheap — shader sway
or single-bone/ transform animation, never a full rig for a banner. Motion must survive the moving-camera
capture without shimmer, and stop mattering in combat focus. Animation craft is 05's; prop duty is pivot
placement that makes the motion possible (banner pivot at pole, laundry pivot at line).

---

## 10. Production workflow (single prop / assembly)

Stages and gates after 12; pipeline/import/validation detail 41. Do not proceed past a failed gate "to fix
later".

### 10.1 Brief (written, before search results expire)

- [ ] Name (41 form), production class P0–P7, gameplay/story class, district, wear level, placement-count
      estimate.
- [ ] Find-before-make record (§5.2) + rung R0–R5 with reasons.
- [ ] Real dimensions (m), footprint, pivot, join faces if P0/P5.
- [ ] Identity features that must read at gameplay zoom (1–3).
- [ ] Budget row from 41 §5.1 cited (not re-invented); material/ sheet assignment (54); texel density = locked
      candidate.
- [ ] Collision route, LOD route, occlusion risk, ground-contact skirt/stain (§8) — decided now.
- [ ] Variants/states planned (§6/§9); reserved-colour authority.
- [ ] References captioned: mechanism taken, exclusion noted (30 §8).

### 10.2 Scene setup (once per .blend/kit, reused)

Metric units, scale 1.0, grid snap = kit grid (1 m primary, 0.5/0.25 m sub-snaps proposal; architecture grid is
69's contract); REF collection (1 m cube, Elyra capsule, well/stairs references); saved iso preview camera at
game angle/zoom; collections EXPORT / REF / HIGH / cutters — export is EXPORT only (41 §4.1).

### 10.3 Blockout → forms → clean mesh

Primitives at final dimensions, exaggerated thickness (§3.2); flat-black silhouette + line-up check before
secondary forms; tertiary detail to texture. Then clean low-poly: quads where practical, tris where they save
geometry, 0 n-gons in export copy, applied transforms, outward normals, bevel/normals per §4, triangulated count
recorded against budget. Over budget cut order: unseen faces → cylinder sides → bevel segments → secondary forms
texture can fake. Under budget is fine; never add detail to spend tris.

**Well recipe (P1 hero, reference piece):** 12-sided stone ring (outer/inner wall, rim annulus, unseen bottom
deleted), two posts, crossbar/crank (8-sided), pitched cap from two slabs + ridge, rope as tapered box, bucket
tapered 8-sided; stone courses from texture + a few protruding rim stones for silhouette breakup; interior
darkness as dark disc/gradient, not modelled depth; skirt of foundation stones + trough/bucket cluster dressing
(32). Crank, posts and cap slabs are P0 candidates for stall/shrine reuse.

**Stairs recipe (P5 module):** repeatable flight segment (e.g. 4 steps) + landing + top/bottom caps; rise/run
locked game-wide (proposal rise 0.18–0.25 m stylised — validate against character step-up, ramp collision and
navmesh cell multiples, 53 §10.3 `[Verify]`); merged boxes, chamfered nosings on hero stairs; **ramp collision,
never per-step**; railing as separate P0/P5 pieces so open/closed sides are a placement choice. Terrain-
integrated stairs are 53 §5.4's; this module is the built-stair piece that must agree with it.

**House interface (69 owns):** this file does not model house shells. It supplies P0 beams/brackets/finials, P2
door leaves and P6 furniture to 69's kit, and consumes 69's grid/storey/roof-pitch contract plus 43's cutaway
grouping (roof / front-wall bands / interior props split from the first piece). The house in progress is the
proving asset for density + trim sheet (54 §15); its prop fittings follow this file, its architecture follows
69.

**Tree interface (45 owns):** trunk/canopy construction, cards vs geometry, wind and instancing are 45's.
Prop-side: planter, fence ring, bench-under-tree and orchard props must not fight canopy occlusion (43/45
sight-lane rules) and share ground-contact treatment (root flare is 45/53's joint, §8.5).

### 10.4 UV, material, export, engine QC (summary + link)

Seams on hard edges/hidden sides/real joins; checker test (squares square, same size); islands scaled together
to locked density (±10% validator tolerance proposal, 41); padding + dilation; stack/mirror identical parts
(signs/heraldry never mirrored); trim faces map to strips tiling along U (54 §12.2). Principled BSDF + image
textures only, Closest in Blender → Nearest family in engine (one standard, 04), roughness high for
stone/wood/cloth, metallic 0 except true metal, no stray/disconnected maps embedded in GLB. Export GLB (glTF 2.0
binary, Y-up, apply modifiers, selected/EXPORT only, one file per prop/part/module); optimisation only `gltfpack
-noq -kn -km` `[Canon — 41]`. In-engine: scale/ pivot/facing, sampling, collision walk test, LOD/visibility, day
+ night + phone-resolution captures beside references, worst-view draw-call/tri delta recorded. Independent QC
before "final" (§12).

---

## 11. Production cost tiers & Chapter 1 prop bill (counted proposal)

### 11.1 Cost tiers `[Proposal]`

Relative cost units for planning parallel agent work — **not** measured hours. One unit ≈ one small,
well-briefed agent task (model or variant + UV to existing sheet + capture + manifest). Calibrate after the
first 10 admitted props and record actuals; until then any schedule built on these is a proposal.

| Tier | Work | Units | Includes |
|---|---|---:|---|
| T0 | Reuse as-is placement | 0.1 | transform, cluster recipe, capture spot-check |
| T1 | Variant (texture/tint/attachment) | 0.5 | cell/tint/attachment, line-up capture |
| T2 | Kitbash assembly from P0 parts | 1 | assembly, proxy collision, manifest, capture |
| T3 | New standard prop / new P0 part | 2 | brief+search, model, UV, sheet mapping, QC pack |
| T4 | Hero/landmark prop | 4 | concept/silhouette iterations, unique detail, hand LOD check, day/night pack |
| T5 | State/destructible/animated system prop | 5 | pair meshes, debris/state integration with 42, soft-lock test pack |

Texture painting of new sheet cells is 54's cost, counted there; this table assumes mapping to existing sheets.
A prop needing a new sheet strip/cell adds a 54 ticket — sheet changes are batched and versioned (54 §13.4),
never drive-by.

### 11.2 Chapter 1 (Briarford) prop bill `[Proposal — counted]`

Base unique meshes by family. Buildings (69), vegetation (45), terrain (53) and characters are excluded;
interior furniture (P6) is included as props. Counts are deliverable meshes, not placements.

| Group | Families (count) | Base meshes |
|---|---|---:|
| P1/P2 hero & interactable | well, shrine, banner pole, notice board, stall frame, village gate, lamp post, signpost, memorial stone, chest, door leaf | 11 |
| P3 standard repeat | barrel, crate large, crate small, sack, bucket, trough, cart, firewood stack, chopping stump, workbench, bench, table, stool, shelf | 14 |
| P4 clutter | mug, bowl, pot, herb bundle, candle cluster, book stack, tool set, rope coil, hand lantern, basket, bread board, laundry line set, spear rack, grain measure | 14 |
| P5 boundary/module | fence segment, fence corner, fence gate, stairs flight, stairs landing, railing set, retaining curb, stepping-stone set, plank bridge set, palisade segment | 10 |
| P0 library parts | post, beam, plank, bracket, hinge set, handle, wheel, small pitched cap, stone block, finial, hook, chain segment | 12 |
| P2/P5 state meshes | chest open, door leaf open-state fittings, broken crate, broken barrel, broken pot, torn banner | 6 |
| **Base total** |  | **67** |

Variant meshes (3-variants rule, §6): P3 families above threshold (barrel, crates, sack, bucket, bench,
firewood) + P5 runs (fence, palisade, railing) + P4 cluster anchors ≈ 12 families × 2 extra variants (B/C beyond
base A) = **24 variant meshes**. **Deliverable total: 67 + 24 = 91 meshes**, placing an estimated **350–500
instances** across Briarford (fence/clutter heavy). Estimated planning cost, per-ticket tiers summed roughly
(heroes split T3/T4, state meshes T5, variants T1, assemblies T2): bill total ≈ **150–190 units** `[Proposal]`.
If manifest counts exceed ~110 deliverables or placements exceed ~600, coordinator reviews scope before more
modelling: cut families or districts, never variant duty or QC.

Bill rules: every line needs a brief + search record before it is scheduled; lines are deleted when a kitbash
covers them (stall frame may resolve R2 from parts, saving a T3); new lines enter only with a district/story
justification (32) and a cut or budget note. The bill is regenerated from the manifest at each milestone.

---

## 12. QC gates — PASS / FAIL / NOT RUN / BLOCKED

Makers never self-QC `[Canon]`; PASS needs evidence attached. Internal PASS is never "Chapter 1 ready" — Neonyne
look verdict, device and playtest gates remain separate. **All gates below are currently `NOT RUN`** (no line-up
capture, density lock, library audit or device proof exists yet for this system).

| Gate | Check | PASS evidence | Status |
|---|---|---|---|
| G03-1 Reference standard | Well/stairs line-up: silhouette, texel, palette, value vs Elyra capsule, day+night, phone frame | Capture set + independent review | `NOT RUN` |
| G03-2 Find-before-make | Every delivered prop has search record + rung; R4+ justified | Ticket audit sample | `NOT RUN` |
| G03-3 Library integrity | Manifest complete, used_by current, no orphans/forks/duplicates, statuses honest | Audit report (§5.7) | `NOT RUN` |
| G03-4 Variant duty | Repeat families ship A/B/C differing in ≥2 levers, read at zoom | Family line-up captures | `NOT RUN` |
| G03-5 Colour law | Sampled captures: white/purple/red/navy only per canon, ≤1 banner/prop, no corruption in plaza | Sample report + captures | `NOT RUN` |
| G03-6 Density & sheets | All props at locked density (±10%), shared sheets/materials, no unique-by-default | Density/material report (04/41/54) | `NOT RUN` |
| G03-7 Collision/LOD/occlusion | Walk tests, stair ramp climb, LOD pop check, tall-prop sight lanes | Test record + captures | `NOT RUN` |
| G03-8 Ground contact | No floating props in street/plaza captures (skirt/stain/shadow read) | Capture review (with 53) | `NOT RUN` |
| G03-9 State pairs | Door/chest/breakable swaps keep footprint/collision/prompt; soft-lock cells pass | Test pack with 42 | `NOT RUN` |
| G03-10 Worst-view budget | Plaza combat view ≤120 draw calls design, ≤250k tris, on device | Profiler capture (08/29/52) | `NOT RUN` |
| G03-11 Bill discipline | Manifest counts vs §11 bill; growth explained or cut | Milestone count diff | `NOT RUN` |

---

## 13. Anti-patterns (instant review flags)

1. **Model-first, search-never.** New barrel beside three library barrels. Fix: §5.2 record or return the
   ticket.
2. **Silent fork.** Assembly copy edited instead of source part; banners drift. Fix: fix at source, re-export
   `used_by` (§5.7).
3. **Clone rows.** Identical fence/crate/barrel repeated because variants were "later". Fix: 3-variants rule
   before placement (§6).
4. **Variant theatre.** A/B/C differing only by rotation/tint. Fix: ≥2 levers, line-up proof (§6.1).
5. **Beauty-angle modelling.** Detail that vanishes at iso phone zoom; thin realistic parts. Fix: §3 screen
   floor, thicken.
6. **Detail as rescue.** Noisy texture over a blob silhouette. Fix: silhouette → value → colour → detail (30).
7. **Bevel/cylinder inflation.** Every edge bevelled, 24-sided bucket. Fix: §4.1 class policy, 8/12/16 sides.
8. **Unique material/texture per prop.** Draw calls explode across a village. Fix: shared sheets (§7), exception
   recorded.
9. **Reserved-colour leakage.** White fence, purple flowers, red awning, navy dresses, second banner on one
   prop, corruption creep in plaza. Fix: colour-law sample gate G03-5 `[Canon]`.
10. **Pivot/scale sloppiness.** Per-instance offsets compensating for a wrong origin. Fix: source fix, §4.4/§5.4
    contracts.
11. **Floating / intersecting props.** No skirt, no stain, grid- snapped rows. Fix: §8.5 + 32 clustering.
12. **Render-mesh / per-step collision.** Snagging and cost. Fix: §8.2 proxies and ramp.
13. **Destructible everything.** Village as loot piñata; heraldry breakable. Fix: whitelist + story authority
    (§9.2).
14. **Kit for kit's sake.** Modularising a one-off hero (Hades lesson §1.1) or parts with no second use. Fix:
    promotion rule §5.1, handcraft heroes.
15. **Declaring final from Blender.** No engine capture, no independent QC, candidate called final. Fix: §12
    evidence.

---

## 14. Open decisions (studio/Neonyne, not assumed)

1. **Texel density lock** 04 EF1 128 px/m town proposal, A/B 64/96/128/160-hero (EF9 NOT RUN; blocks sheet freeze and mass UV
   work).
2. **Camera pitch** −30°/45° vs −35.264°/45° phone A/B (50/01; blocks §3.2 minimum-thickness lock).
3. **`part_` prefix + folders** adoption in 41 naming/validator (§5.3) — coordinator/41 owner, same change as
   first P0 part.
4. **Destructibles in Ch1 at all?** Whitelist, persistence/respawn, drops (§9.2) — design decision before any
   broken mesh is made.
5. **Plaza landmark composition** — well vs shrine vs banner as centre (32 §11.2); decides which P1 gets T4
   budget first.
6. **Variant thresholds** (~6/screen, ~20/Briarford) and placement counts — tune from first street capture
   (§6.1).
7. **Asset Browser mirroring** of manifest catalogs `[Verify]` headless workflow cost vs human browsing value
   (§1.5).
8. **Stair rise/run lock** vs controller/navmesh cell (53/60) `[Verify]`; blocks P5 stairs mass production.
9. **Banner cloth** — rigid shaped mesh vs sway shader vs bone; double-sided cost acceptance (§7/§9.3).
10. **Cost-unit calibration** after first 10 admitted props; replace §11 estimates with actuals or keep as
    planning units.

Decided items move into the relevant section with date/evidence and leave this list. Assumption by repetition is
drift.

---

## 15. Checklists

### 15.1 Find-before-make (per ticket)

- [ ] Manifest searched by tags + synonyms; catalog/contact sheet viewed
- [ ] In-progress family tickets checked; rung R0–R5 recorded with reasons
- [ ] R4+ only: candidates considered and why each failed, written down

### 15.2 Per-prop done

- [ ] Brief complete (§10.1): classes, dims, pivot, identity, budget row cited
- [ ] Silhouette flat-black + greyscale + colour read at gameplay zoom
- [ ] Bevel/normals per class (§4); clean mesh, applied transforms, count recorded
- [ ] UV to shared sheet, density locked value, checker passed (54)
- [ ] Colour law clean; ≤1 navy banner; no plaza corruption `[Canon]`
- [ ] Collision/LOD/occlusion/ground-contact routes implemented (§8)
- [ ] Variants/states per §6/§9; naming per 41; GLB + source + manifest entry
- [ ] Engine captures day/night/phone beside references; independent QC

### 15.3 Library admission (per part/prop)

- [ ] Join/pivot/scale-band/mirror contract documented (§5.4)
- [ ] Thumbnail in proof scene; tags + synonyms; used_by updated
- [ ] Status candidate until independent QC; provenance/licence recorded

### 15.4 Batch / street release

- [ ] Family line-ups (all banners, all crates, all fence variants together)
- [ ] Worst-view draw calls/tris measured; instancing/chunking applied
- [ ] No clone rows, no floating props, paths/sight lanes clear
- [ ] Bill diff vs §11 explained; gates §12 statuses updated honestly

---

## 16. Sources

Verbatim URLs as returned by web search during research (2026-12-27), plus preserved sources from the previous
revision of this file. General guides are calibration; Eclipsia proposals still require in-engine/device
validation. Local Playbooks cited by number (04, 12, 30, 32, 41, 42, 43, 45, 53, 54, 69) and `BOUNDARIES.md`
govern their owned subjects.

- §16.1 Silhouette/detail order, iso readability (via 12's sources):
  https://bitsoulhosting.com/marketplace/blog/modular-prop-kit-design-blender-game-environment-assets
- §16.2 Pixel textures, palettes, Closest preview: https://learn.sharebox.app/3d-modelling/2-2/
- §16.3 Hades art systems, base-model reuse, reserved colour:
  https://teemo.dev/game-design/hades/systems/art-direction-and-visual-language/
- §16.4 Hades art direction interview (Jen Zee, asset counts):
  https://mcvuk.com/business-news/behind-the-art-of-hades-we-value-artistic-integrity-and-excellence-in-artistic-craft-at-supergiant-however-were-first-and-foremost-a-game-design-lead-team/
- §16.5 Hades modular rooms rejected (DigiPen):
  https://www.digipen.edu/showcase/news/eduardo-gorinstein-delivers-challenge-and-fun-hades
- §16.6 TUNIC art style, iso readability:
  https://retrostyle-games1.artstation.com/blog/rD22V/tunic-art-style-isometric-charm-and-readability
- §16.7 TUNIC design evolution / visual noise: https://yousumm.com/c96a9474-0672-4935-b379-1a70e400ac43
- §16.8 Death's Door preview, iso geometry/districts:
  https://press-start.com.au/previews/2021/06/30/deaths-door-preview-fight-like-a-crow/
- §16.9 Death's Door district palettes:
  https://www.shacknews.com/article/128138/shacknews-indie-game-of-the-year-2021-deaths-door?amphtml=1
- §16.10 Modular kit contract (grid/pivot/texel, greybox-from-kit):
  https://www.strayspark.studio/blog/modular-kit-workflow-greybox-to-final-ue5
- §16.11 Environment art, modularity and trim sheets: https://tomstrzal.com/game-environment-art/
- §16.12 Kitbashing from parts (part counts, join pivots, variants):
  https://assethub.io/blog/ai-3d-kitbashing-modular-assets
- §16.13 Blender Asset Browser (catalogs, link vs append):
  http://docs.blender.org/manual/fi/3.6/editors/asset_browser.html
- §16.14 Godot MultiMesh/LOD/visibility ranges in practice: https://folimesh.com/blog/godot-forest-performance
- §16.15 Fracture/destructibles pipeline (pre-fracture vs runtime):
  https://scixa.com/en/article/fracture-and-debris-simulation-for-destructible-scenes-the-expert-view
- §16.16 Pooled breakable-prop chunks (mechanism adapted):
  https://gamecrew.ai/techniques/unity/vr-superhero-powers-and-destruction
- Preserved: game-asset budgets/texel/LOD calibration:
  https://www.skillsdirectory.com/skills/omerfaruk-aydn-blender-game-assets
- Preserved: mobile low-poly budgets: https://triverse.ai/blog/how-to-create-low-poly-models-for-mobile-games
- Preserved: mobile triangle/draw-call/LOD budgets: https://gen3dly.com/blogs/mobile-game-asset-optimization
- Preserved: trim sheets / modular UV / GLB workflow:
  https://docs.mint.gg/guides/game-art-trim-sheets-modular-environments-uv-mapping-and-glb-workflow-guide
- Preserved: UV seams, checker, texel math, stacking: https://learn.sharebox.app/3d-modelling/2-1/
- Preserved: pixel style bible (32 px/m example, Nearest, pivots):
  https://sprixen.com/blog/how-to-make-3d-game-assets-with-ai
- Preserved: UV workflow / texel targets by tier:
  https://github.com/roble3/cc-blender-skill/blob/HEAD/knowledge/06-uv-texturing/00-overview.md
- Preserved: Godot importing 3D scenes (glTF recommended):
  https://docs.godotengine.org/en/4.0/tutorials/assets_pipeline/importing_scenes.html
- Preserved: Godot visibility ranges (HLOD):
  https://docs.godotengine.org/en/4.0/tutorials/3d/visibility_ranges.html
- Kitbashing in Blender, parts library/catalogs:
  https://cgiacademyhub.com/blog/kitbashing-blender-escenarios-piezas-reutilizables
- Modular sets and breakup logic (variant levers, tiers):
  https://sarahclaritystudios.com/chapter-1-modular-sets-and-breakup-logic/
