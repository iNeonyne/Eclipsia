# 69 — Modular Architecture & Building Kit (Eclipsia)

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, 120). QC:
> independent code QC; no independent art-QC gate — Neonyne's look
> verdict decides art. Draw tiers are single-source in
> [BOUNDARIES.md](BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this file.
> Topics own rules/numbers; roles own RACI/handoffs. Older numbers,
> directions and snapshots below are superseded/historical where
> they conflict with this header. NOT RUN gates: owner is this
> topic's owner (BOUNDARIES) with the companion role; unblock =
> named evidence (in-engine capture / device run / Neonyne verdict
> as the gate states), never intention.
> **Overlap-cluster boundary:** renderer cost/budgets → 52 (+41 asset budgets, 08 device proof, 29 tiers; draw tiers in BOUNDARIES).
> **Summary card:** Modular building-kit system: grid/sockets/recipes, culture kit parameters for the isometric 3D town at 128 px/m.
> **NOT RUN owner:** roles/03 + roles/06. **Unblock:** house/kit test built, snapped and captured in Blazium; device worst-view proof.

> **Boundary header — read first.** **Owns:** the modular building-kit *system* — footprint/grid law,
> wall/roof/door/window/stair/chimney module contracts, socket/pivot/snap rules, variant and culture-variant rules,
> kitbash/reuse governance, how kit pieces are assembled into shippable buildings (merge/instancing strategy), the
> Briarford Chapter 1 kit bill of materials, and per-building production cost. **Does not own (summarise + link only):**
> prop/kit modelling craft (silhouette, bevels, clean topology) → `03-prop-modeling.md`; town layout, districts,
> circulation, which building stands where → `06-level-town-design.md`; interiors, enterable classes, roof/wall cutaway
> and occlusion-fade behaviour → `43-interiors-roof-occlusion-transitions.md`; asset pipeline, import validation,
> per-asset budgets, GLB rules → `41-asset-pipeline-import-validation.md`; hand-painted pixel-texture making craft,
> trim/atlas painting → `54-hand-painted-pixel-texture-production.md`; texel-density numbers →
> `04-pixel-textures-3d.md`; palette/colour law and material families → `30-art-direction-bible.md`; environment
> storytelling/dressing meaning → `32-environment-storytelling.md`; isometric design contract/camera pitch →
> `50-isometric-game-design.md`; terrain/ground contact → `53-terrain-ground-roads-water.md`; lore/culture generation
> and continuity → `59-lore-worldbuilding-canon-continuity.md`; research method → `44-how-to-research-game-dev.md`. If
> this file and an owner disagree, the owner wins (`BOUNDARIES.md`). **Supersedes:** nothing. It is the system layer
> 03's starter kit list and 41 §9.2's house example point at but do not specify. BOUNDARIES ownership row present; router/index sync is integrator-owned — verify there. **Status:** research + production proposal,
> 2026-12-27. The house model test is running; no kit piece has been built, snapped, merged, or device-proven under this
> playbook. Every gate in §17 is **NOT RUN** unless a later dated entry says otherwise.

**Project lock [Canon]:** Eclipsia — story dark-fantasy action RPG, **3D isometric, mobile-only Android (no desktop)**,
Blazium **0.9.149** (Godot 4.8-line fork) + GDScript, Blender models, pixel-texture style, quality-first models, Chapter
1 (Briarford, West region) first. Canon + master directive + Neonyne's latest direction win on conflict.
Publish/spend/identity/device/listening gates need Neonyne's go. Excluded from research, never re-propose: localization,
accessibility, marketing, monetization [Canon].

**Labels (per 44):** `[Canon]` Neonyne/canon/master-directive lock · `[Sourced]` external source in §19 · `[Proposal]`
Eclipsia starting rule, unproven until a real Blazium capture at gameplay zoom on a phone-sized frame (and device proof
where stated) · `[Verify]` open check, status `NOT RUN` until run. **Every number is a proposal unless tagged [Canon] or
[Sourced].** A number with no label is a defect.

**Budgets that bind this file [Canon, provisional via BOUNDARIES.md — it wins over 41's older scene table]:** draw calls
**≤120 design target / target ≤150 (BOUNDARIES tiers) / >300 ship-block** in the worst view; **≤250k visible tris** pre-shadow; texel
density **128 px/m current town lock** (64 px/m [superseded] was the earlier candidate; owner 04); GLB optimisation only `gltfpack -noq -kn -km` — **no Draco, no
meshopt, no quantization, no KTX2** until Blazium smoke proof (owner 41). Camera pitch −30° vs −35.264° is **UNDECIDED**
[Canon, owner 50]; kit pieces must read at both (§5.4).

---
> **Environment-fit pointer (2026-12-28):** 04 §"Making the 3D environment
> fit the detailed 2D cast" owns environment↔cast cohesion (gates EF1–EF9,
> all NOT RUN, proposals until A/B + Neonyne verdict). This file owns building-kit construction; kit texel density and door/storey proportions follow 04 EF1/EF6 (128 px/m + H-ratios proposal), sheet layout must be re-cut if EF9 locks otherwise.

## 0. Verdict in one page

**Decision question (44, decision-first):** *How do we produce the many buildings Briarford needs — and later five
cultures' worth — from a modular kit, so that (a) no two neighbouring houses read as the same house, (b) no house reads
as a different game, (c) the worst plaza view stays inside ≤120 draw calls / ≤250k tris [Canon] on Android, and (d) the
3 hero interiors and behind-house fade of 43 keep working — without modelling every building from scratch?*

**Verdict [Proposal]: author modular, ship merged.** Pieces are modelled once on a strict grid with socket contracts
(§3–§6), assembled into a building *recipe* (piece + transform list), then baked/merged per building into a small number
of fade-group meshes sharing one trim/atlas material family (§11). The recipe is the source of truth for layout; the
merged GLB is a generated output. A house placed piece-by-piece as live nodes is a layout tool, never the shipped form:
at ~15–30 pieces per house [Proposal estimate], ten visible houses would spend 150–300 draw calls on walls alone and
break the budget before characters, ground, or UI draw anything.

The seven rules that follow from the verdict:

1. **The kit is a contract, not a pile of parts.** Grid, pivot, socket, wall thickness, storey height, and roof pitch
   are signed before the first production piece; changing one later invalidates every piece already made [Sourced §19.4,
   practitioner consensus; Proposal for Eclipsia values].
2. **Openings are pieces, never booleans.** A door/window is a wall variant with the hole modelled in, sharing
   footprint/pivot/UV layout with the plain wall, so layout never breaks when art improves [Sourced §19.1–19.2;
   Proposal].
3. **Same street, not same house, not different style** (§8): neighbours share grid, proportions, palette family, and
   trim sheet; they differ in silhouette first, surface second, dressing third. Repetition is fought cheapest-first, and
   identical adjacent silhouettes are a defect, not a saving.
4. **Culture is a parameter set, not a reskin and not a hat** (§9): regions share gameplay metrics (grid, door clear
   width, stair rise, socket positions) and differ in massing, roof form, material, opening shape, and motif — with
   sub-families and trade imports inside each region so no culture is one building repeated.
5. **Fade groups are architecture, not an afterthought.** Every building ships split as `roof / front_wall_upper /
   front_wall_stub / far_walls / floor / interior / door` per 43 §11 [Canon-adjacent via 43]; merging across a fade
   boundary is banned even when it would save a draw call (§11.3).
6. **Facades are honest, heroes are real** [Canon via 43/BOUNDARIES]: Chapter 1 = 3 hero in-place interiors, shrine
   open, every other house an honest facade. The kit must make a facade cheap and a hero possible from the same pieces
   (§10).
7. **Nothing is final from Blender.** Final = snapped test assembly + merged building in Blazium at gameplay zoom, day +
   night, beside the proof sheet (54 §13), independent QC. Makers never self-QC proof claims [Canon process].

**What would change this verdict:** (a) a measured Blazium test showing live piece instancing (GridMap octants or
MultiMesh) holding the draw-call budget *with* per-building fade — then merging becomes optional optimisation, not law
[Verify, gate K9]; (b) the house test proving the 2 m bay cannot make Briarford's proportions read at phone zoom — then
the module changes *before* mass production, which is exactly what the test is for; (c) device proof showing draw calls
are not the binding constraint at our counts — budgets are proposals until then [Canon, BOUNDARIES precedence rule 5].

---
## 1. Scope, inputs, canon constraints

**Use for:** every building in Briarford and later towns — houses, workshops, stalls with structure, gates, shrine
architecture, ruins that were once buildings — and every decision of the form "new piece, variant, kitbash, or unique
hero mesh?".

**Not for:** single props with no architectural interface (03), ground/roads (53), vegetation (45), character-scale
furniture placement inside hero interiors (43 + 03), or deciding *where* buildings go (06). A market stall's counter is
a prop; its posts, canopy frame, and snap-to-plaza footprint are kit (§6.7).

Canon constraints the kit must encode physically, not remember politely [all Canon]:

- **White crystal = Elyra/sanctuary only.** No white-crystal trim, finials, or window glass on ordinary buildings.
  Sanctuary/shrine pieces are a separate, named sub-kit (§6.8) so the material cannot leak into houses by kitbash.
- **Purple = corruption + Elyra's scarf.** No purple roofs, doors, shutters, or banners in the West kit. Corruption
  variants of kit pieces exist only as a labelled overlay set (§8.4) and **never in Briarford plaza**.
- **Red = eyes/gems/danger/small heraldic cross.** The only red on a Briarford building is the small cross inside the
  navy heraldry cell (54 §12.3), at most **one small-red-cross banner per prop/building** [Canon, brief]. No red
  roofs/doors as "variety".
- **Navy banners** are Briarford civic identity (06); every banner maps to the same atlas heraldry cell — consistency
  made physical (54 §12.3). The kit provides banner *mounts*; it never provides a second cross.
- **Distinct culture architecture per region** — West humans/battlefield, South beastfolk, East dwarves/dragons, North
  elves, Center mixed/ruined capital — with species concentrations **non-exclusive** [Canon]. §9 turns this into
  parameters; a building must not require a species to make sense.
- **No placeholders shipped as final; quality and consistency are hard rules** [Canon]. A kit piece is blockout /
  candidate / production (41 vocabulary); "snaps together" is not "finished".

Inputs that must exist before production pieces (not blockouts): house test verdict on proportions/pitch at phone zoom
[Verify]; texel-density lock or explicit candidate acceptance (04); trim/atlas sheet revision frozen for the batch (54
§13.4); Briarford building count/footprint envelope from 06 (this file's §15 is a planning envelope until 06 confirms);
the 3 hero buildings named by writing/level (43 §15, open).

---
## 2. Reference games — take / adapt / reject

Method per 44: references answer a named question; production assumptions (team size, platform, camera) do not transfer.
Certainty is **moderate** for kit mechanics (primary dev accounts + docs), **low** for any numeric transfer to mobile
iso.

### 2.1 Bethesda kits — Skyrim / Fallout 3–4 (architectural kit system)

`[Sourced §19.1]` Burgess & Purkeypile (GDC 2013): a kit is a *system* of grid-snapping pieces whose value is
configurations far beyond the piece count; two full-time kit artists supplied seven kits from which level designers
built 400+ dungeon interiors. Repetition causes "art fatigue"; players notice repeated *detail/clutter* before repeated
architecture; copy-paste "warehouse" rooms (Oblivion) were abolished for granular pieces; kitbashing — mixing kits
(Dwarven hall + ice cave) — and divorcing a kit's architectural identity from the inhabitants/identity of a specific
space delays fatigue.

- **Take:** kit-as-system; granular pieces over room chunks; kit artist ↔ level designer feedback loop (our maker ↔ 06
  owner); art-fatigue ordering — vary dressing/detail before architecture.
- **Adapt:** their kits serve first-person interiors at desktop fidelity; ours serve an exterior iso diorama on a phone.
  Our "rooms" are facades + 3 hero interiors, so the kit's centre of gravity is silhouette/roof/street wall, not
  corridor junctions. Their piece counts (dozens per kit) are calibration, not target.
- **Reject:** warehouse/copy-paste buildings (the exact flat/grid failure Neonyne rejected [Canon]); kit identity =
  inhabitant identity (planet-of-hats by another name, §9).

### 2.2 Townscaper (irregular grid, corner pieces, solver)

`[Sourced §19.2]` Stålberg's town toy: pieces sit on an irregular (relaxed quad) grid so streets look grown, not ruled;
art lives on the *dual grid* — corner pieces around the player's cells — so transitions (wall/air, land/water) fall
mid-piece where there is room to draw them; a wave-function-collapse-style solver keeps neighbours agreeing; piece
priorities make large shapes predictable (enclosed ring → garden) while small details vary.

- **Take:** corner-piece thinking — our corner/transition pieces (§6.2) exist so seams land where trim can hide them;
  priority thinking — large shapes (roofline, footprint) are authored and predictable, small variation is delegated to
  variant/dressing rules; grown-not-ruled as the street test (§8.3).
- **Adapt:** irregular *placement* (rotation offsets, setback jitter, non-90° street angles from 06) on a regular
  *piece* grid. Pieces stay exact; streets break the grid, pieces never do.
- **Reject:** runtime solver/WFC generation of Briarford (26 owns procedural scatter; a story town is authored, and a
  solver's silent failures are unacceptable in a quest space); skewed/deformed pieces (breaks texel density, collision,
  and sockets); stencil-faked windows (our windows are real recessed pieces, §6.4, because night emissive + cutaway need
  real geometry).

### 2.3 Valheim (snap points as authored data)

`[Sourced §19.3]` Player-built structures from pieces carrying authored snap points (corner/edge/centre transforms);
placement matches closest snap-point pairs. Community evidence is instructive in reverse: pieces *without* snap points
(chests, fences, banners) frustrate precisely because everything else snaps — snap coverage is an all-or-nothing
expectation once established.

- **Take:** sockets as explicit authored data with names/types (§4), not implied by bounding boxes; every architectural
  piece declares its sockets, including dressing mounts (banner, sign, lamp) so dressing lands flush without eyeballing.
- **Adapt:** Valheim snaps for a player builder at runtime; we snap for agents at authoring time. Our sockets therefore
  live in the recipe/manifest and are validated by script (§12), not by a placement ghost. No structural-integrity
  simulation — Briarford buildings are authored standing; ruin is a variant, not physics.
- **Reject:** free rotation of structural pieces (5° increments destroy street coherence and collision honesty);
  snap-or-collapse gameplay. Structural pieces rotate in 90° steps only [Proposal]; dressing may rotate freely within
  its mount rules (§8.2).

### 2.4 Practitioner kit workflow (grid/pivot/texel lock, greybox-from-kit)

`[Sourced §19.4]` Independent environment-art guides converge: lock module, pivot convention, and texel density before
modelling; greybox from the kit's own proxy pieces so layout is never rebuilt; fight repetition cheapest-first — trim
sheets, vertex paint, decals/dressing, then hero pieces. Numbers in those guides (4 m modules, 512 px/m) are
first-person/desktop values: **contrast, not targets** — Eclipsia's are 2 m / 64 px/m [superseded — current town density 128 px/m; owner 04/BOUNDARIES] candidate [Proposal/ Canon via
03/04/BOUNDARIES].

- **Take:** the three-lock rule; proxy-greybox (our blockout pieces share final footprints/pivots, §13.2);
  cheapest-first repetition ladder (§8.2).
- **Reject:** corner-pivot absolutism as imported dogma — pivot choice is justified per piece class in §4.2 against
  *our* assembly/merge/fade needs, then locked. What is non-negotiable is one convention per class, written down,
  validator-checked.

---
## 3. Footprint & grid law

All values [Proposal] reconciling 03 (1 m grid, 2 m wall, 3 m storey) and 41 §3.2 (2 m planning module, 1 m/0.5 m
sub-snaps, door clear ≥1.2 m). Where they differ in wording, this section is the kit's single statement; 41 remains
pipeline/budget owner.

### 3.1 The three grids (do not confuse them)

| Grid | Size | Governs | Rule |
|---|---|---|---|
| Planning module | **2 m** | wall bays, roof bays, footprint increments | Footprints and bay counts are counted in 2 m modules |
| Placement snap | **0.5 m** | building position/rotation origin in town, porch/stair attachment | Buildings may sit on half-module offsets; pieces inside a building may not |
| Micro snap | **0.25 m** | trim, dressing mounts, clutter clusters (32) | Never structural. A wall needing 0.25 m is the wrong wall |

- **1 unit = 1 metre** in Blender and Blazium; root scale 1.0; no per-instance scale fudges — fix in source
  [Canon-adjacent via 41].
- Structural pieces rotate in **90° steps** [Proposal]. The town breaks the grid (street angles, setbacks, terrain
  terraces — 06/53); pieces do not. A building rotated 17° to follow a street is one recipe transform; its internal
  pieces stay snapped.
- Terrain contact: buildings sit on a plinth/foundation piece (§6.1) that absorbs ≤0.5 m of ground fall [Proposal];
  deeper falls are terrace/retaining work (53), never a stretched wall.

### 3.2 Footprints

- Footprint width/depth are **even metres** (multiples of the 2 m module) for houses [Proposal]: 4×4, 4×6, 6×6, 6×8, 8×8
  m are the Briarford envelope; 1 m half-bay filler walls (§6.2) allow odd metres (5×6, 6×7) as a *variant* move, not
  the default — odd footprints are one of the cheapest silhouette differences (§8).
- Minimum house footprint **4×4 m** [Proposal]: below that, door bay + window bay + corner pieces cannot compose a
  readable facade at phone zoom, and a hero interior cannot fit furniture + capsule circulation (43). Sheds/stalls may
  be 2×2/2×4 as open structures.
- Maximum single-mass footprint **8×10 m** [Proposal] before the building must read as joined masses (main block +
  wing/lean-to with its own roof) — one giant gable is the warehouse failure. Capitals/landmarks exceed this by hero
  design, not by kit default.
- Footprint is measured to the **outer wall face**. Wall thickness **0.30 m** [Proposal, lock with house test]: thick
  enough to read at iso zoom, hold a recessed window, and give the cutaway stub a believable section; thin enough that a
  4×6 interior stays usable. One thickness for the whole West kit; other cultures may lock a different thickness *per
  kit* (§9) but sockets stay compatible.
- Every footprint declares: bay count per side, door bay index, class (`facade/enterable_inplace/open_structure`, 43
  §2), and plinth height. These live in the recipe (§12.2), not in a chat.

### 3.3 Heights

- Storey height **3.0 m** floor-to-floor [Proposal via 03/41]; wall plate at 3.0 m, door head 2.2 m, window sill 1.0 m /
  head 2.2 m (aligned heads are a street-coherence device, §8.1).
- Two-storey facades are allowed and encouraged for skyline variety; enterable space is **one storey in Ch1** [Canon via
  43]. Upper floor of a hero building is facade mass above the cutaway line — it must still split as roof/front-upper
  for fade (§10).
- Roof pitch: **one locked pitch per culture kit** [Proposal]; West starting candidate **40°** [Proposal — house test
  decides; steep enough to shed the iso view into readable roof planes, shallow enough that gable ends do not dominate].
  Pitch variants within a street are banned; roof *form* variants (gable/hip/lean-to/cross-gable) provide the variety
  (§6.3). A second pitch is a new kit decision, not a variant.
- Ridge height is therefore derived, never authored per house: plate 3.0/6.0 m + (half-span × tan pitch). Recipes that
  hand-tune ridge height break every roof piece that touches it.

### 3.4 What the grid must never do

- Produce a street of identical boxes on a visible lattice — the rejected flat/grid look [Canon]. Grid discipline is
  internal; the *street* must pass the grown-not-ruled test (§8.3): varied setbacks (0.5 m snap), rotations following
  street geometry, footprint/roof variation, and dressing. If the grid is visible from the gameplay camera, layout (06)
  or variants (§8) failed — never fix it by breaking piece dimensions.
- Force combat arenas into building-sized cells. Arena readability is 50/06; buildings border arenas, they do not tile
  them.

---
## 4. Socket, pivot & snap contracts

### 4.1 Sockets are data

Every kit piece declares named sockets in its manifest entry (§12.3) [Proposal]. A socket is: name, local position,
facing, type, and what may attach. Types:

| Socket type | Meaning | Examples |
|---|---|---|
| `bay_left/right` | Wall/roof bay continuation | wall→wall, roof→roof |
| `corner` | 90° turn, inner/outer | wall→corner piece |
| `plate` | Top of wall, roof bearing | wall→roof, wall→upper wall |
| `opening` | Door/window insert into a bay | frame, shutter, door leaf |
| `mount` | Dressing attachment | banner pole, sign, lamp, awning |
| `stack` | Vertical continuation | chimney sections, stair flight→landing |
| `ground` | Plinth/terrain contact | foundation→wall, stair→ground |

Rules [Proposal]:

- Sockets sit **on** grid lines (bay edges, plate height, footprint corners), never at eyeballed offsets. Validator
  tolerance **±1 mm** in source units; a piece outside tolerance fails intake (§17, K1) — gaps compound across a street.
- A socket pair either matches exactly (same type, opposite facing, coincident position after transform) or the assembly
  is invalid. "Close enough, nudged in editor" is how streets drift; nudges are recipe defects.
- Dressing mounts are sockets too (Valheim lesson, §2.3): banner, sign, lamp, and awning pieces declare the mount they
  fit, so dressing variation (§8) never requires free placement against a wall. Free-placed clutter remains 32's domain,
  on the ground, not glued to facades.
- Socket names are API (41 naming discipline): renaming a socket after recipes exist is a breaking change, versioned in
  the kit manifest (§12.4).

### 4.2 Pivots — one convention per class, locked

Practitioner sources split corner-vs-centre [Sourced §19.4]; 03 proposes centre-base for props, hinge for doors,
inner-corner for corners. Kit law [Proposal], chosen for merge/fade assembly:

| Piece class | Pivot | Facing (authored) |
|---|---|---|
| Wall bay (plain/window/door) | Bottom-centre of bay, on outer wall face plane, ground/plate line | Outward normal +Z (Godot front after export; author −Y in Blender per 41) |
| Corner piece | Outer corner, ground line | Diagonal outward; L/R variants named, not mirrored at runtime |
| Roof bay | Bottom-centre of eave edge, plate line | Slope rising away from viewer side; ridge pieces pivot on ridge line |
| Gable end | Bottom-centre of wall line, plate line | Outward +Z |
| Floor/plinth slab | Centre of footprint cell, top face at y=0 of storey | — |
| Door leaf / gate | Hinge edge, ground line | Closed position authored |
| Stair flight | Bottom-centre of first riser, ground line | Ascending away from pivot |
| Chimney section | Centre of flue footprint, base of section | — |
| Mount dressing (banner/sign/lamp) | Mount point itself | Hanging/standing as authored |

- Why centre-of-bay for walls, not corner: recipes place bays by bay index along a side; centre pivots make odd/even bay
  counts and door-bay indexing arithmetic trivial, and merged-group transforms stay symmetric for fade. Corner pivots
  win for designer-dragged dungeon kits [Sourced]; we assemble by recipe, so the advantage reverses [Proposal reasoning
  — revisit if a visual assembly tool is built].
- Mirroring: negative-scale mirroring of structural pieces is **banned** [Proposal] (flips normals/winding, reverses
  heraldry/signage UVs, breaks socket handedness). Need the other hand? Author the L/R variant; it shares UV layout
  (§8.1).
- Rotation is authored at 0° and applied by recipe in 90° steps. A piece exported pre-rotated is an intake failure.

### 4.3 Snap test assembly (the contract proof)

Before any piece is production, the kit maintains a **snap test yard**: one scene assembling every piece against every
socket type it claims — straight run, both corners, T-junction (wing), plate+ roof+gables, door+leaf+step,
stair+landing+rail, chimney through roof — captured at gameplay zoom [Proposal]. Gaps, overlaps, z-fighting coplanar
faces, and trim-strip misalignment are visible here or they are visible in Briarford. Gate K2 (§17), NOT RUN.

Coplanar-face rule [Proposal]: where two pieces meet, exactly one owns the visible face; the other stops 0.01–0.02 m
short or is covered by trim. Two coplanar outer faces z-fight at phone resolution and read as damage. Trim pieces (§6.6)
exist largely to own these junctions.

---
## 5. Reading at isometric phone zoom (kit consequences)

Owner 50 owns the camera contract; this section is only what the kit must therefore do [Proposal throughout].

### 5.1 Two facades are the product

At locked iso yaw, two elevations + roof carry the building; the other two are backs. Kit consequences: door/window bay
*detail* (shutters, lintel, step, sign mount) is authored for street-facing sides; back sides use plain/small-window
bays and cheaper dressing — but backs are still modelled, collided, and textured honestly, because streets loop (06) and
today's back is tomorrow's approach. Stage-flat buildings (detailed front, hollow back) are banned.

### 5.2 Silhouette budget

A building reads by: footprint mass, roof form, ridge direction, chimney/porch/lean-to breaks, and one identity feature
(sign, banner mount, stall, workshop opening). Tertiary detail is texture (03/54). If two neighbours share mass + roof
form + ridge direction, no texture variant saves them (§8.2 ordering).

### 5.3 Occlusion mass

Tall masses hide Elyra/enemies/telegraphs (50/43). Kit law: buildings bordering combat-capable space keep street-wall
height and roof mass inside the envelope 06/50 set for that space; the kit provides the fade split (§10) but does not
decide where tall is allowed. Chimneys, banner poles, and sign brackets are occluders too — they belong to the
roof/front fade group of their building, never to a non-fading dressing group.

### 5.4 Both pitches

Pitch −30° vs −35.264° is UNDECIDED [Canon]. Roof planes, gable triangles, eave overhang, and window recess depth must
be captured at **both** pitches in the house test; a piece that only reads at one pitch is not production until the
pitch locks. Eave overhang starting candidate **0.4 m** [Proposal]: enough to cast a readable shadow line and protect
the wall plate reading, not so much that the roof hides the upper windows at the shallower pitch.

---
## 6. Module catalogue — what a kit contains

Counts are the Briarford proposal (§15); this section defines the *classes* every culture kit must fill or explicitly
waive.

### 6.1 Ground & floor

- **Plinth/foundation bay** (2 m + corner): stone base course lifting timber/plaster off wet ground; absorbs terrain
  fall (§3.1); owns object–ground contact shadow line (53 interface).
- **Floor slab** (2×2 m cell + edge trim): hero interiors and porches; facade houses need slab only where the door step/
  threshold reads. Slab top = storey y=0 datum.
- **Threshold/step**: door step piece (mounts to door bay), ramp variant for workshop/cart entry. Step collision is a
  ramp, never per-step (03/41).

### 6.2 Walls

- **Plain bay** 2 m; **half bay** 1 m (odd footprints, window spacing correction); **corner** outer + inner (wing
  junctions); **T-junction** infill where a lean-to/wing meets a main wall.
- **Window bay**, **door bay**, **arch/opening bay** (workshop, stable, market loggia), **shuttered/blank bay**
  (closed-up building state) — all same footprint/pivot/plate sockets as plain (§8.1 variant law).
- **Gable bay**: triangular infill above plate, plain + window variants; owns the roof/wall junction trim.
- **Upper-storey bays** reuse ground bays on the plate socket; a distinct upper variant (jettied/overhanging timber
  front) is a West identity option [Proposal], not a default.
- Wall banding for cutaway: front walls are authored as **lower band (stub height) + upper band** so the stub swap needs
  no extra mesh (43 §11). Stub height starting candidate **1.0 m** [Proposal via 43 — sill line, so window bays stub
  cleanly].

### 6.3 Roofs

- **Roof bay** (2 m along eave, slope length derived from span + pitch + overhang), **ridge** piece, **hip** corner,
  **valley** (cross-gable junction), **eave trim/fascia**, **barge trim** (gable edge), **lean-to roof** (single slope,
  mounts to wall plate socket at lower height), **porch roof**.
- Roof pieces are span-specific: a 4 m-span roof bay and a 6 m-span roof bay are different pieces sharing eave/ridge
  sockets. Span set for Briarford: 4, 5, 6, 8 m [Proposal, §15]. Inventing a 7 m span mid-production is a kit change
  (§14), not a variant.
- Roof material variants (shingle/thatch/tile ramps) are texture/trim variants on the same geometry (§8); geometry
  variants are form (gable/hip/lean-to/cross-gable/dormer).
- **Dormer** piece (window bay for roofs): mounts through roof bay, owns its flashing trim; max one per roof slope per
  building [Proposal] — dormer rows read as a different culture/era.

### 6.4 Doors & windows

- **Door bay** = wall bay with modelled opening (clear width **≥1.2 m** [Proposal via 41], head 2.2 m), frame/lintel
  trim, threshold socket. **Door leaf** variants: plain, braced, workshop double, gate — hinge pivot (§4.2), closed
  authored, open state is animation/rotation of the leaf node in hero buildings; facade leaves are merged shut and
  honest (43: no ajar tease, no glowing handle).
- **Window bay** = recessed opening (recess depth = wall thickness), frame, sill, shutter variants (open/closed/none),
  pane material: dark by day, warm emissive at night (54 §11.1; emissive is a reserved signal, window warmth allowed,
  nothing out-glows crystal [Canon]). No modelled room behind facade glass; hero interiors have real openings with
  interior-side frame trim.
- Small window (back/stair/attic), barred window (store/workshop), round/arched window only where culture parameter says
  so (§9) — opening *shape* is a culture signal, spend it deliberately.

### 6.5 Stairs, porches, balconies

- **Stair flight** (repeatable segment + landing + top/bottom caps, 03 recipe): rise/run locked kit-wide, starting
  candidate rise **0.20 m** / run **0.30 m** [Proposal — validate against capsule step-up + animation, 41/60]; ramp
  collision; railing as mount pieces (open/closed side is placement choice).
- Exterior stairs serve shrine terrace, raised plinths, upper doors (facade), ford post. Interior stairs are **out of
  Ch1 scope** (one-storey enterable [Canon via 43]); the flight piece must still compose a future interior stair without
  redesign.
- **Porch set**: posts, porch roof, side rail, step — mounts to door bay; porch is the cheapest identity feature a
  facade can gain (§8.2) and a rain/sun story device (32).
- Balcony/gallery: culture parameter (§9), not West default.

### 6.6 Trim & junction pieces

Corner boards, plate beam, sill band, barge/fascia, chimney flashing, arch trim, sign bracket, banner pole mount, lamp
bracket. Trim owns junctions (§4.3), carries the trim-sheet strips (54 §12), and is where culture motif lives at small
scale (§9). Trim pieces share the kit material; a trim piece needing its own material is a design error until proven
otherwise (§11).

### 6.7 Open structures

Market stall (posts, counter, canopy frame + cloth variants), well surround interface (hero prop, 03 — kit provides
plaza socket/plinth only), gate/arch across street, fence/wall runs (segment + corner + gate, instanced/merged per run),
shrine terrace steps/rail interface (53/06 own layout), ford post, notice board mount. Canopies belong to a fade group
(43: stall canopy fade).

### 6.8 Sanctuary sub-kit (sealed)

Shrine/sanctuary architecture pieces that may carry white crystal [Canon]: crystal finial/socket, sanctuary arch,
offering plinth. These pieces live in a named sub-kit with its own manifest section; recipes for ordinary buildings may
not reference them, and the validator fails a house recipe that does (§17, K7). The seal is the point: canon colour law
enforced by file structure, not memory.

### 6.9 Chimneys & roof furniture

Chimney base (through-roof, owns flashing), stack section (stack socket), cap variants (plain, pot, hooded), smoke
emitter socket (VFX, 15 — socket only, no baked smoke). Chimney position is a silhouette variant (§8); a chimney that
intersects a valley/dormer is a recipe error the snap yard must catch. Weather vane/finial mounts: culture motif, max
one per building [Proposal], never crystal outside §6.8.

---
## 7. Assembly model — recipe → merged building

### 7.1 Recipe is truth

A building = **recipe** [Proposal]: ordered list of `{piece_id, bay/side or transform, variant, material_ramp}` +
building class + fade-group assignment + dressing mounts used. Recipes are data (56 owns schemas/IDs; this file owns
what a recipe must contain). Layout iteration edits recipes; art iteration edits pieces; neither edits merged output by
hand.

### 7.2 Merge bake

Bake step [Proposal] merges recipe pieces into per-building meshes grouped by **(fade group × material)**:

```text
house_briar_a (facade)          house_briar_hero (enterable)
  roof            [kit mat]       roof            [kit mat]
  walls           [kit mat]       front_upper     [kit mat]
  emissive_panes  [emissive]      front_stub      [kit mat]
  door_leaf       [kit mat]*      far_walls       [kit mat]
                                  floor           [kit mat]
                                  interior        [kit mat/atlas]
                                  door_leaf       [kit mat]
                                  emissive_panes  [emissive]
  * merged into walls if shut     collision proxies (invisible)
```

- Expected shipped draws: facade **2–3**, hero **6–8** [Proposal estimate, gate K9 measures]. Ten visible facades ≈ 25
  draws; the same street unmerged ≈ 200+. This arithmetic is the verdict.
- Merge preserves: socket-derived transforms exactly, UVs (trim/atlas mapping untouched), vertex colour variation
  (§8.2), collision proxies as separate invisible shapes (41 §6.2 routes), occluder proxy per fade group (43 §7).
- Merge must not: weld across fade groups, weld emissive into albedo material, weld door leaf of a hero building, or
  weld anything animated/moving. Joining the whole house into one mesh breaks fade — 41 §9.2 already bans it; this file
  makes the group list the law.
- Where the bake runs (Blender script vs Blazium build step) is [Verify] — decide by which preserves
  names/groups/collision suffixes through GLB round-trip in 0.9.149 (gate K8). Either way it is scripted, versioned, and
  rerun from recipe; hand-merged buildings are unrepeatable and banned.

### 7.3 Instancing vs merging vs unique — decision table

| Case | Route [Proposal] | Why |
|---|---|---|
| Pieces inside one building | Merge per fade group × material | Fade + draw budget |
| Identical whole building repeated (background hamlet) | Shared merged mesh, instanced nodes; vary by dressing/tint only | One geometry, few draws; repetition controlled by §8 street rules |
| Fence posts, stall posts, crates, roof tiles as geometry, banner poles across town | Chunked MultiMesh per area [Sourced §19.5: MultiMesh = one draw, one LOD, whole-node culling — chunk spatially] | Count high, identity low, no fade per instance |
| Hero/landmark building (shrine, gate, named workshop) | Unique massing from kit pieces + hero pieces; merged groups as above | Identity spend where story looks |
| Anything that fades individually | Own fade-group mesh, never MultiMesh | MultiMesh cannot fade one instance [Sourced §19.5] |
| Anything animated (door leaf, gate, banner cloth) | Own node/mesh | Merge would freeze it |

Automatic instancing of identical MeshInstance3D is Forward+-only; on Mobile/`gl_compatibility` (verify-current renderer) do not assume batching [Sourced via 41
§5.2]. Shared material alone does not collapse draws — merging/instancing does.

### 7.4 GridMap verdict

Godot GridMap places MeshLibrary tiles on a uniform grid with per-tile collision/navigation, split into octants for
rendering/physics [Sourced §19.5]. **Not the building route** [Proposal]: one item per cell forces layer-per-part maps,
per-building fade groups and recipe variants fight the cell model, and town rotations/setbacks (§3.4) fight the uniform
grid. Permitted uses: snap test yard (§4.3), background ruin/filler masses with no fade and no identity, editor
blockout. Any GridMap shipping in a town needs a gate-K9 measurement showing it beats merged recipes on draws *and* fade
— burden of proof on GridMap.

Blender linked duplicates / collection instances and glTF `EXT_mesh_gpu_instancing` [Sourced §19.6: instances must be
meshes without children, same parent, no material variation] are authoring conveniences inside the .blend; whether
Blazium 0.9.149 imports the extension as instancing is [Verify] and must not be load-bearing for the draw budget until
proven (gate K8). The merge bake is the budget guarantee; instancing extensions are bonus if they work.

---
## 8. Variant rules — same street, not same house, not different style

### 8.1 Variant law (mechanical)

- A variant shares **footprint, pivot, sockets, plate height, and UV layout** with its base piece [Proposal via 03/41].
  Swapping plain→window→damaged bay never moves a neighbour, a collision proxy, or a trim strip.
- Variant axes, in the order they must be spent:
  1. **Silhouette** — footprint (odd metres, wing, lean-to), storeys, roof form/ridge direction, porch, chimney
     position.
  2. **Surface** — wall ramp (plaster/stone/timber ratio), roof ramp, wear state, vertex-colour tint, shutter state.
  3. **Dressing** — sign, banner mount use, awning, clutter cluster, planting (32 owns meaning; kit owns mounts).
- Texture-only variation on identical silhouettes is the known failure ("all look the same" [Canon history]). Surface
  variants are necessary and insufficient.

### 8.2 Street rules [Proposal]

- **No adjacent twins:** neighbouring buildings on a street may not share (footprint + roof form + ridge direction). At
  least one silhouette axis differs; two is the target on the main street.
- **No street of strangers:** all buildings on a street share plate heights, opening head/sill lines, palette family,
  trim sheet, and roof pitch. Difference lives inside the family.
- **Repetition ladder, cheapest first** [Sourced §19.4 pattern]: recipe variation (bay order, door bay index) → surface
  ramp/tint → dressing mounts → variant pieces (porch, dormer, lean-to) → hero piece. Climbing the ladder before
  exhausting a rung wastes the kit's economics.
- **Vertex-colour tint** per building (warm/cool, fresh/weathered) is baked at merge time from recipe values, subtle
  enough that day/night lighting still owns the scene (54 §8 discipline). Tint is not a palette: hues stay inside the
  family ramp (30).
- **Wear states** (sound / weathered / damaged / ruined) are variant sets with story placement rules (32): damage
  clusters where story says (east edge, battlefield memory), never uniform grime, never corruption in the plaza [Canon].
  A ruined variant that changes collision/footprint is a new piece, not a variant.
- Door bay position and porch presence are the two cheapest identity moves; a street where every door is bay 1 has
  failed recipe variation even if roofs differ.

### 8.3 The street test

Capture the street at gameplay zoom, phone size, day + night [Proposal gate K5]: (1) squint test — houses
distinguishable by mass/roof alone; (2) family test — one screenshot reads as one town, one culture, one era; (3) grid
test — no visible lattice, no identical adjacent rhythm; (4) canon test — colour law scan (no stray
purple/red/white-crystal, ≤1 cross banner per building). Failing (1) = spend silhouette; failing (2) = pull variants
back into family; failing (3) = layout/setback (06) before new pieces.

### 8.4 Corruption overlay set (sealed like §6.8)

Corrupted variants (purple growth, cracked crystal — never white, never plaza [Canon]) are an overlay piece set with its
own manifest section and placement whitelist by district (06/32). Ordinary recipes cannot reference them; validator
enforces (K7). Corruption reads as *violation of* the kit — same sockets, wrong growth — which is why it must share the
grid it corrupts.

---
## 9. Culture variant system — five regions, no planet-of-hats

Canon: distinct architecture per region; species concentrations non-exclusive [Canon]. Lore generation/continuity is 59;
palette law is 30; this section is the kit parameterisation [Proposal throughout — culture specifics are proposals for
writers/continuity to adopt or replace, not canon].

### 9.1 Shared skeleton, different parameters

All culture kits share: 2 m module, socket types/positions, door clear width, stair rise/run, storey datum, fade groups,
merge route. Gameplay metrics are universal so Elyra's capsule, dash, and camera never relearn a region. Cultures differ
in parameters:

| Parameter | West (Briarford) | South beastfolk | East dwarves/dragons | North elves | Center mixed/ruined |
|---|---|---|---|---|---|
| Massing | Compact 1–2 storey, joined wings | Raised floor, wide veranda mass | Low, wide, buttressed | Tall, narrow, vertical emphasis | Layered: divine shell + mortal infill |
| Roof | Steep gable/hip, shingle | Broad low slope, deep eaves | Shallow stone/tile, parapet options | Very steep, tall gable/dormer | Broken vaults, patched slopes |
| Wall | Stone plinth + plaster/timber | Timber/woven screen + clay | Dressed stone, metal trim | Pale timber/stone, tall openings | Marble ruin + brick/timber repair |
| Openings | Rect., shuttered, aligned heads | Wide, screened, low sill | Small, deep-set, arched | Tall, narrow, pointed option | Grand ruined + small domestic |
| Motif/trim | Navy heraldry, beam ends | Carved post, woven band | Geometric stone/metal band | Leaf/branch carve, finial | Divine geometry, re-cut by hand |
| Identity risk | Generic medieval | "Tribal hut" cliché | "Dwarf fortress" cliché | "Elf spire" cliché | Ruin = empty set |

The right column is the point: each parameter set names its own cliché failure so QC can reject it. A parameter is
derived from climate/material/livelihood/history (59/32 method) or it is a hat.

### 9.2 Anti-hat rules [Proposal]

- **Three sub-families per region:** capital/formal, village vernacular, frontier/repair. Briarford is West vernacular
  with battlefield memory (plinth, banner, gate), not West formal. A region shown in only one sub-family reads as a
  theme park.
- **Status/age variation inside a culture exceeds variation between neighbouring cultures' vernaculars:** rich/poor,
  old/new, repaired/damaged houses differ more than a West cottage vs a South cottage at the border. Borders blend;
  capitals diverge.
- **Trade imports:** 10–20% of dressing/trim pieces in a town may be foreign (a South woven screen in Briarford market,
  East metal hinges on the workshop) with a story reason (32). Imports are dressing-scale, never whole foreign houses
  dropped in — except where story names a migrant household, which is then a hero.
- **Species non-exclusive [Canon] made physical:** door heights, stair rises, and counter heights are
  humanoid-universal; no "beastfolk door" or "dwarf ceiling" as kit law. Culture is what people *build*, not what bodies
  *require* — households of any species live in any region's houses without architectural comment.
- **Recolour is not a culture.** Same geometry + new ramp = reskin (54 §12.4). A new region needs new
  massing/roof/opening pieces reusing sockets/trim layout; budget §15.3 estimates the delta.
- **Motif budget:** one motif family per culture at trim scale, repeated exactly (banner rule generalised). Five motifs
  per building is noise; zero is generic.

### 9.3 Kit inheritance

New culture kit = fork the parameter table + author delta pieces; shared pieces (stairs, plinth, trim mechanics) inherit
until a parameter forces a variant. Forking the whole kit per region multiplies maintenance by five and is banned
[Proposal]; inheriting everything and recolouring is the reskin failure. The manifest records per piece: `shared /
culture-variant / culture-unique`.

---
## 10. Interior split — what the kit owes 43

Owner 43 decides classes and cutaway behaviour; BOUNDARIES locks Ch1: **3 hero in-place interiors, shrine open, other
houses honest facades, one-storey enterable** [Canon]. Kit obligations [Proposal implementing 43 §11]:

- Every building recipe declares class; facade recipes still split `roof` from `walls` (behind-house fade), hero recipes
  split the full group list (§7.2). A facade merged as one mesh is a defect even if it never fades in the current layout
  — layouts change.
- Front-wall banding (§6.2) is authored in the piece, so hero and facade use the same wall bays; the stub is the lower
  band, not a second modelling pass. Window/door bays stub at sill/threshold line; door bay stub keeps the threshold
  reading (43 §4.3).
- Interior face of hero walls: same bay geometry, interior trim variant (plaster, skirting, fireplace socket). Interior
  props are 03/43; kit provides floor slab, hearth socket, stair socket (future), and window interior frames.
- Facade honesty pieces: shut door leaf, dark/warm panes, no prompt affordance geometry (no ajar leaf variant in facade
  recipes — validator checks recipe, K7). Locked-but-real doors are story state with a named variant, not a facade
  accident.
- Occluder proxy per fade group + collision state-independent (stubs collide, faded roofs collide) per 43 §7/§10;
  proxies are recipe outputs, checked in K6.
- Peek-through-window/door reveal is **not** built in Ch1 (43 build order); window bays must not preclude it (real
  opening + frame), but no piece is authored *for* peek.

---
## 11. Materials, trim & atlas discipline (kit side)

Painting craft is 54, density numbers 04, budgets 41. Kit-side law [Proposal]:

- **One shared kit material** for all structural pieces of a culture kit (trim sheet + tiling fields per 54 §12), plus
  one emissive pane/lamp material, plus atlas material for dressing. A building exceeding 3 materials needs a written
  reason in its recipe; a piece exceeding 1 structural material is redesigned.
- New piece = UVs onto existing trim strips/atlas cells. New strip/cell = sheet revision proposal with proof capture
  (54 §13.4), versioned; mid-batch sheet changes invalidate mappings.
- Same strip layout across culture kits (54 §12.2) so materials swap without UV changes; culture identity changes
  pattern/ramp inside identical bands + geometry parameters (§9).
- Tiling fields never inside atlas cells (repeat wraps the atlas, 03/41); roof/wall fields are tiling textures or
  trim-mapped geometry, decided per surface in the sheet plan, not per piece.
- Heraldry cell is the only cross source; banner mounts (§6.6) + atlas cell + ≤1 cross banner per building [Canon] are
  checked together in K7 — geometry, texture, and count.
- Normal/emissive maps: emissive panes/lamps only by default; normal maps by recorded exception (54 §11). A kit piece
  that needs a normal map to read has a silhouette problem first.

Draw-call accounting [Proposal, gate K9 measures worst view]: buildings 2–3 draws facade / 6–8 hero (§7.2); ground
chunks, props/MultiMesh, characters, VFX, UI share the remainder of the ≤120 target [Canon]. If the plaza view cannot
fit, cut in order: dressing draws → prop clusters merged → facade material merge → building count in view (06 layout) —
never fade groups, never canon signals.

---
## 12. Authoring workflow — Blender → recipe → GLB → Blazium

Pipeline contract is 41; this is the kit-specific route [Proposal].

### 12.1 Piece authoring (per piece)

1. Brief: class, sockets, dimensions, variant-of (if any), tri budget row (41 §5.1: modular piece 100–500 tris [Proposal
   via 41]), trim strips used, collision/LOD route.
2. Model on grid in the kit .blend (one file per culture kit, collections per piece class; reference capsule + Elyra
   height + proof pieces in non-exported collection, 03 scene setup).
3. UV to frozen sheet revision; checker/density proof (54).
4. Sockets declared in manifest; pivot/facing per §4.2; transforms applied; names per §12.3.
5. Export piece GLB (41 preset; gltfpack only `-noq -kn -km` if used at all — no Draco/meshopt/quantize/KTX2 [Canon]).
6. Intake validation (§17 K1) + snap yard update (K2). Piece is candidate until independent QC; production after street
   test.

### 12.2 Building authoring (per building)

1. Recipe from 06 footprint/class + §8 variant choices + dressing mounts (32). Greybox recipe first with proxy pieces
   sharing final footprints (layout proof before art, §2.4).
2. Merge bake (§7.2) → building GLB + collision/occluder proxies.
3. Import to Blazium (41 presets), place at recipe transform, capture gameplay zoom day/night, both camera pitches until
   pitch locks (§5.4).
4. Street test with neighbours (K5); device/worst-view count (K9) at street completion, not per house.

### 12.3 Naming & manifest

41 §3.1 form: `kit_<culture>_<piece>[_<variant>][_<size>]`, e.g. `kit_briar_wall_window_2m`, `kit_briar_roof_gable_6m`,
`kit_briar_chimney_cap_hooded`; buildings `prop_briar_house_a` (merged output) + recipe `recipe_briar_house_a`.
Sanctuary/corruption pieces carry `kit_briar_sanctuary_…` / `kit_briar_corrupt_…` prefixes so the seal (§6.8/§8.4) is
greppable. Manifest per piece extends 41 §10 with: sockets[], variant_of, culture scope (shared/variant/unique), sheet
revision, fade group default, collision route, LOD route, gates. Manifest ↔ files validated both ways (41); orphan piece
or unmanifested recipe = FAIL.

### 12.4 Versioning & change control

Kit version bumps on: socket move/rename, dimension change, sheet revision, pitch/thickness change. Recipes record kit
version; bake refuses mixed-version recipes [Proposal]. Piece improvement that keeps sockets/dimensions/UV layout is a
patch — every building using it rebakes and re-captures; that is the kit dividend, and the reason variant law (§8.1) is
strict.

---
## 13. LOD, collision, occlusion-fade pieces

### 13.1 LOD

- Import-generated mesh LOD for kit/house meshes [Sourced §19.5: Godot generates LOD on glTF import via meshoptimizer,
  screen-space metric, `lod_bias` per node; manual LOD via visibility ranges]. Iso distance is near-constant: LOD is for
  town-edge/vista buildings and background masses, not street houses.
- Roof silhouette is skyline (43 §11): roof groups get `lod_bias` keeping detail longer, or LOD generation disabled
  per-mesh if simplification eats ridge/barge [Verify in capture, K9]. Auto-LOD breakage is inspected, never assumed
  away (03).
- Distant hamlet/background buildings: merged low variant (mass + roof form + ramp, no dressing) via visibility range
  HLOD [Proposal]; fade mode Disabled (alpha fade = transparent cost, 41). Clutter/dressing: visibility range hide, no
  LOD mesh.
- MultiMesh chunks carry one LOD for all instances [Sourced §19.5]; chunk by area so LOD/culling stay local (§7.3).

### 13.2 Collision

Routes per 41 §6.2 [Proposal applying]: walls/floors = `-colonly` proxy boxes per bay run (merged per building, door
lane open); stairs = ramp; porch posts/fence = convex proxies or none where dressing honesty allows; roof = collision
only where dash/jump could land (43: faded roof still collides); no trimesh render-mesh collision; no invisible blockers
beyond visual implication. Doorway tested with Elyra capsule (~0.35 m radius, ~1.7 m [Proposal via 41]); navmesh rebaked
after layout change (06/17 interface).

### 13.3 Occlusion & fade pieces

- Occluder proxy box(es) per fade group (43 §7); **no occluder baked from a fade group** (43 §12: baked occluder for a
  fading roof culls what the fade revealed). Godot occlusion culling rasterises baked occluders on CPU and culls only
  fully-covered AABBs; MultiMesh is excluded from bakes [Sourced §19.5] — town-scale benefit is [Verify] by measurement,
  not assumed.
- Fade material: dither/screen-door discard, palette-true, only on occluder-group materials (24/43 own
  shader/behaviour). Kit obligation: group split + proxy + no transparent sorting surprises (emissive panes in their own
  group so a fading wall does not take window glow with it incorrectly — decide per building class in recipe, capture in
  K6).

---
## 14. Kitbash & reuse governance

Kitbashing = combining pieces/kits in unplanned ways [Sourced §19.1]. It is encouraged inside guardrails [Proposal]:

- **Green (no approval):** any recipe composition of same-kit pieces honouring sockets; dressing mounts used as
  declared; wear/tint variation inside family; lean-to/porch/wing additions.
- **Amber (kit owner review + snap-yard proof):** cross-culture dressing import (§9.2); piece used at non-authored
  height (stacked plinths, double-height arch); new variant of existing piece; hero piece built from kit pieces + unique
  mesh.
- **Red (kit change decision, §12.4 version bump):** new span/pitch/thickness; socket move; piece scaled non-uniformly;
  structural piece rotated off 90°; sanctuary/corruption piece in ordinary recipe; material added to kit.
- **Reuse accounting:** manifest tracks recipe usage count per piece. A piece used once is a hero piece wearing kit
  clothes — reclassify and cost it honestly (§16). A piece used everywhere with no variants is an art-fatigue risk —
  variant or dressing plan required. Quarterly/milestone audit (Scout cadence, BOUNDARIES) lists unused pieces (delete
  candidates, hash/reference-verified per master ruling) and overused pieces.
- **No silent forks:** copying a piece to tweak it creates a variant with `variant_of` recorded, or it does not enter
  the kit. `.001` files and `wall_final2` names are intake failures.
- Kitbash discoveries that work (a junction, a massing trick) are promoted: snap-yard entry + recipe example + manifest
  note. Undocumented cleverness dies with the agent session.

---
## 15. Briarford Chapter 1 kit — bill of materials [Proposal]

Planning envelope until 06 confirms layout: **16 buildings** (3 hero in-place [Canon count], 11 facade houses/workshops,
shrine open structure, gate) + 6 market stalls + plaza dressing mounts. Counts below are unique pieces to author, not
placements. All counts [Proposal]; tri budgets per 41 §5.1 rows.

### 15.1 Piece BOM (West/Briarford kit v1)

| Class | Pieces | Count |
|---|---|---:|
| Ground/floor | plinth bay, plinth corner, floor slab, slab edge, threshold step, ramp threshold | 6 |
| Walls | plain 2 m, plain 1 m, corner outer, corner inner, T-infill, window bay, small-window bay, door bay, arch bay, blank/shuttered bay, gable plain, gable window | 12 |
| Roofs | roof bay 4 m span, 5 m, 6 m, 8 m, ridge, hip corner, valley, eave trim, barge trim, lean-to roof, porch roof, dormer | 12 |
| Doors/windows | door leaf plain, braced, double workshop, gate leaf, shutters open, shutters closed, barred insert | 7 |
| Stairs/porch | stair flight, landing, rail straight, rail corner, porch post, porch side rail | 6 |
| Chimney | base/flashing, stack section, cap plain, cap pot, cap hooded | 5 |
| Trim/mounts | corner board, plate beam, sill band, sign bracket, banner pole mount, lamp bracket, awning frame | 7 |
| Open structures | stall post set, stall counter, stall canopy frame, canopy cloth ×2 ramps, fence segment, fence corner, fence gate, notice board | 9 |
| Sanctuary (sealed) | sanctuary arch, crystal socket/finial, offering plinth | 3 |
| Corruption overlay (sealed) | growth wall overlay, growth roof overlay, cracked arch overlay | 3 |
| **Total unique pieces** | | **70** |

- Of these, **structural core** (ground+walls+roofs+doors/windows+ stairs/porch+chimney = 48) must exist before street
  production; trim/mounts/open/sealed sets may trail by one batch [Proposal].
- Variants inside the count: wear states are texture/ramp variants (§8), not extra geometry, except damaged/ruined
  geometry variants deferred until story placement demands them — budget +6 pieces contingency, unspent until 32/06 name
  the buildings [Proposal].
- Hero interior delta (3 buildings): interior trim set (skirting, hearth, interior door frame, fireplace socket) +4
  pieces, shared across heroes; furniture is 03 props, not kit [Proposal].
- Textures: 1 trim sheet 256² + 1 prop/dressing atlas 256² + tiling fields (plaster, stone, roof) at 64 px/m [superseded — current town density 128 px/m; owner 04/BOUNDARIES] candidate
  [Proposal via 54 §12.1/04]; emissive pane/lamp cells in atlas.

### 15.2 Placement estimate (what the BOM buys)

16 buildings × ~18 piece placements ≈ 290 placements from 70 pieces (≈4× reuse) [Proposal arithmetic]; shipped as ~16
merged buildings ≈ 40–50 draws worst-case if all visible, ~25 in a typical plaza view [Proposal estimate, K9 measures].
If 06's layout doubles building count, piece BOM barely moves; recipe/dressing labour is the scaling cost (§16).

### 15.3 Later cultures (delta estimate)

Per new culture kit: 25–40 new/variant pieces (massing, roof, openings, motif trim) inheriting stairs/plinth/mechanics
(§9.3) [Proposal]. Capital formal sub-family +10–15 pieces. Five regions ≈ 70 + 4×35 ≈ 210 pieces total programme
[Proposal] — the reason socket inheritance matters more than any single kit's beauty.

---
## 16. Production cost model [Proposal — calibrate on house test]

Costs are relative agent-effort units until timed; the house test must return actuals (piece time, recipe time,
bake/capture time) and this table gets replaced with measured ranges. Quality-first means cost is spent on
silhouette/texture proof, not piece count.

| Unit | Relative cost | Notes |
|---|---:|---|
| Structural piece (model+UV+socket+intake) | 1.0 | Baseline; roof/valley/dormer 1.5–2.0 |
| Variant piece (shared UV/layout) | 0.3–0.5 | Geometry tweak + ramp |
| Texture sheet revision | 3–5 | Invalidates mappings; batch it |
| Facade building recipe + bake + capture | 0.5–1.0 | After kit exists; dressing incl. |
| Hero building (recipe + interior + fade proof) | 3–5 | Interior props extra (03) |
| Unique hero/landmark massing | 4–8 | Shrine/gate class |
| Street test + fixes (per street) | 2–3 | §8.3; cheapest place to fail |
| New culture kit delta | 30–45 | §15.3 pieces + sheet + proof street |

- Kit-first economics: Briarford kit ≈ 70 pieces ≈ 75–90 units before buildings; each facade then costs <1 unit.
  Modelling 16 unique houses ≈ 16 × 6–10 units with no reuse dividend and five cultures still to pay. The kit pays back
  inside Chapter 1 *if* variant/street rules hold; a kit that produces twins pays back never, because rework replaces
  reuse.
- Cost traps: sheet revisions mid-batch, span/pitch changes after recipes exist, hero interiors creeping past 3, unique
  piece per building disguised as variant. Each is a §14 red/amber decision with cost stated before approval.
- Schedule honesty: no date/percent claims from this model. Report pieces production / recipes baked / gates passed with
  PASS/FAIL/NOT RUN; Chapter 1 readiness is Neonyne's call on playtest + device proof, never internal counts [Canon].

---
## 17. QC gates — all NOT RUN

Independent QC reruns proof claims; makers never self-QC [Canon]. Each gate: PASS / FAIL / NOT RUN / BLOCKED with
evidence link.

| Gate | Check | Status |
|---|---|---|
| K1 Piece intake | Dimensions/sockets ±1 mm, pivot/facing, naming regex, tri/material budget, sheet revision, manifest complete | NOT RUN |
| K2 Snap yard | Every socket pairing assembled; no gaps/overlaps/z-fight; trim alignment; both camera pitches captured | NOT RUN |
| K3 House proof | One facade + one hero from recipes: merge groups, fade split, door capsule test, day/night phone-zoom capture beside proof sheet | NOT RUN |
| K4 Variant swap | Plain↔window↔door↔wear swap on placed building: neighbours/collision/nav unchanged | NOT RUN |
| K5 Street test | §8.3 squint/family/grid/canon tests on a full street, day + night | NOT RUN |
| K6 Fade/occlusion | Behind-house fade, hero enter/exit reveal, stub collision, no baked occluder on fade groups, telegraph visibility behind buildings | NOT RUN |
| K7 Canon seal | No sanctuary/corruption pieces in ordinary recipes; colour-law scan; ≤1 cross banner/building; facade honesty (no ajar/glow tease) | NOT RUN |
| K8 Pipeline round-trip | Blender→GLB→Blazium 0.9.149: groups/names/collision suffixes survive; gltfpack `-noq -kn -km` only; EXT_mesh_gpu_instancing behaviour recorded either way | NOT RUN |
| K9 Worst-view budget | Plaza combat view on device: draw calls vs ≤120/target ≤150 / ship-block >300 (BOUNDARIES tiers), visible tris vs ≤250k, LOD pop, thermal soak (08 owns proof method) | NOT RUN |
| K10 Culture delta proof | First non-West kit: parameter table honoured, anti-hat rules, shared sockets, proof street reads distinct-not-reskin | NOT RUN |

Gate order [Proposal]: K1→K2→K3 before mass production; K4–K7 per street; K8 with first bake; K9 at first full street on
device; K10 before second region production. A FAIL stops the batch it covers, not the studio: fix the shared artefact
(piece/sheet/recipe rule) before fixing instances (54 §13.3 mechanism).

---
## 18. Anti-patterns & open decisions

### 18.1 Anti-patterns (instant review flags)

- Piece-per-node shipped buildings (draw-call blowout, §0).
- Whole-house single mesh (fade dead, 41 §9.2).
- GridMap town / visible lattice street / adjacent twins.
- Boolean-cut openings; openings as texture only on hero walls.
- Negative-scale mirroring; non-uniform piece scaling; off-90° structural rotation; per-instance scale fudges.
- Unique material/texture per building; new trim strip per piece; sheet revision mid-batch without rebake plan.
- Recolour-as-culture; motif soup; species-locked dimensions.
- Sanctuary/corruption pieces in ordinary recipes; red/purple "variety" accents; second cross banner.
- Facade tease (ajar door, glowing handle, interior hint) or hero interior bigger than its footprint (43 honesty).
- Warehouse copy-paste buildings; hero piece per house; variant that moves sockets; `.001`/final2 forks.
- Declaring final from Blender viewport; quoting proposal numbers as measured; merging before K3 proof.

### 18.2 Open decisions [Verify — owner named, not assumed]

1. Roof pitch value + wall thickness lock — house test (03/54 + Neonyne look verdict). Blocks: roof piece production.
2. Camera pitch −30° vs −35.264° [Canon UNDECIDED, 50] — kit captures both until locked.
3. Texel density lock (04 EF1/EF9): 128 px/m town proposal vs 64/96 A/B NOT RUN — sheet layout assuming 64 is superseded; EF9 verdict = sheet revision (§12.4).
4. Merge bake location (Blender script vs Blazium step) + group/suffix survival (41/K8).
5. GridMap/MultiMesh/EXT instancing measured behaviour in Blazium 0.9.149 (K8/K9) — merging stays law until beaten.
6. Briarford building count/footprints/classes + which 3 heroes (06/writing, 43 §15) — §15 envelope updates to match.
7. Jettied upper-storey West variant: identity or noise? — street test decides (K5).
8. Interior stair / multi-storey enterable ever (43) — kit keeps socket compatibility either way.
9. Occlusion culling on/off at town scale — measured (K9), CPU cost vs overdraw saved on Mobile renderer.
10. Culture parameter tables (§9.1) adoption/replacement by writers/continuity (59) before non-West production.

---
## 19. Sources (verbatim URLs only, from search/open results)

### 19.1 Bethesda modular kits / kitbashing / art fatigue

- https://www.gamedeveloper.com/design/skyrim-s-modular-approach-to-level-design
- https://www.pcgamesn.com/fallout-4/bethesda-open-world-design

### 19.2 Townscaper (irregular grid, dual-grid corners, solver)

- https://www.gamedeveloper.com/game-platforms/how-townscaper-works-a-story-four-games-in-the-making
- https://gamedevsuperpowers.com/case-studies/how-townscaper-works-a-story-four-games-in-the-making/

### 19.3 Valheim snap points (authored sockets; missing-snap frustration)

- https://thunderstore.io/c/valheim/p/Ezomic/Sinka/
- https://www.nexusmods.com/valheim/mods/4370

### 19.4 Practitioner modular-kit workflow (grid/pivot/texel lock, repetition ladder)

- https://www.strayspark.studio/blog/modular-kit-workflow-greybox-to-final-ue5
- https://gamedesignerx.com/blog/build-the-kit-not-the-room-planning-modular-level-art-that-snaps-together
- https://bitsoulhosting.com/marketplace/blog/modular-prop-kit-design-blender-game-environment-assets
- https://80.lv/articles/creating-a-stylized-barcelona-environment-using-a-modular-architecture-kit

### 19.5 Godot primary docs (GridMap, mesh LOD, visibility ranges)

- https://docs.godotengine.org/en/4.4/classes/class_gridmap.html#description
- https://docs.godotengine.org/en/4.3/tutorials/3d/mesh_lod.html
- https://docs.godotengine.org/en/4.0/tutorials/3d/visibility_ranges.html

### 19.6 Blender primary docs (glTF exporter, GPU instances)

- https://docs.blender.org/manual/en/5.2/addons/scene_gltf2.html

### 19.7 Local playbooks (owners linked, not duplicated)

`03-prop-modeling.md` · `06-level-town-design.md` · `32-environment-storytelling.md` ·
`41-asset-pipeline-import-validation.md` · `43-interiors-roof-occlusion-transitions.md` · `50-isometric-game-design.md`
· `53-terrain-ground-roads-water.md` · `54-hand-painted-pixel-texture-production.md` · `44-how-to-research-game-dev.md`
· `BOUNDARIES.md`

---
## 20. Checklists (copy into tickets)

### 20.1 Maker — per piece

- [ ] Brief: class, sockets, dimensions, variant_of, budget row
- [ ] Grid/pivot/facing per §3–§4; transforms applied; no mirror
- [ ] UVs on frozen sheet revision; density/checker proof (54)
- [ ] Collision + LOD route decided; fade group declared
- [ ] Name + manifest entry complete; GLB exported per 41 preset
- [ ] Snap yard updated; capture at gameplay zoom, both pitches

### 20.2 Maker — per building

- [ ] Recipe: class, footprint, bays, variants, dressing mounts
- [ ] Street rules checked against neighbours (§8.2)
- [ ] Merge bake per fade group × material; proxies generated
- [ ] Canon scan: colour law, cross count, sealed-set check
- [ ] Blazium capture day/night phone zoom beside proof sheet

### 20.3 Independent QC — per batch/street

- [ ] K1–K7 evidence rerun, not maker screenshots trusted
- [ ] Adjacent-twin / family / grid / canon street tests (K5)
- [ ] Usage audit: unused + overused pieces reported (§14)
- [ ] Worst-view counts recorded vs BOUNDARIES budgets (K9)
- [ ] Verdict PASS/FAIL/NOT RUN/BLOCKED per gate, defects named
