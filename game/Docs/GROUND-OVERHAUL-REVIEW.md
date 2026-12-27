# Eclipsia ground overhaul — independent review (2026-12-27)

Reviewer: independent (made none of the art/code). Skills read:
`eclipsia_game_dev`, `level_design` + `ground-terrain-design`,
`game_making_workflow`. No code/art edited; this doc only.
Status words per skill: candidate ≠ final. Final = independent
QC (1) consistency side-by-side, (2) measured rubric,
(3) in-engine playtest (sorting/collision/readability, real
screenshots), (4) device proof where applicable.

## Verdict

**FAIL — send back. Candidate only; 0 ground sets final.**
Direction is a real improvement (one material field, unified
palette, Briarford checkerboard/saturated-grass/teal-overlay
largely gone), but the judged evidence does not pass the
benchmark rubric R1–R12, and ground-alone quality (showcase
S1–S5) is well below the in-world captures because props/houses
mask repetition, grid and missing pieces. No set — not even
grass/cobble — can be promoted final: no sorting/collision
walk-test, no combat-telegraph board (S6 owed), no Android
atlas pack, no POCO/FPS/thermal proof, and visual P0s below.
Gate 1A remains not passed. This agrees with, and does not
upgrade, `Docs/GROUND-OVERHAUL.md` ("candidate, not final").

Evidence inspected visually (actual images, not filenames):
before/after Briarford, contact sheet/showcase, S1–S5
individually, Briarford, Millow yard/millrace, Aldenmere
shelf, battlefield crater/clearing, sanctuary, corruption
front, Briarford grayscale + 50%, art-pack
`proofs/contact_materials.png`. Paths:
`~/workspace/your_files/ground-overhaul-benchmark/after/`,
`~/workspace/your_files/ground-overhaul-art/proofs/`.

## What genuinely improved (credit, bounded)

- Briarford same-camera pair: flat saturated grass and bright
  teal water rectangles replaced by quieter grass, cobble with
  grain, water in pack palette with banks; market plaza reads
  as a place. Mean abs diff 29.94 / 55.04% px >16
  (`metrics/briarford-compare-after.json`, spot-checked) —
  a change signal, not a quality verdict.
- One field + atlas contract is coherent in code
  (`Assets/Data/GroundField.cs`, `ProductionArt.Ground256`
  atlas-first, 512×256 guard, alias fallbacks;
  `GreyboxLevelBuilder` merged ground). Spot-check:
  380 PNG + 380 meta in
  `Assets/Resources/Production256/Ground/`, all 512×256;
  manifest roles 71 base / 132 transition / 22 decal /
  2 derived-flip / 153 original-showcase = 380.
- Palette law mostly held in-world: purple = corruption,
  red = heraldic/danger, white crystals Elyra's; no magenta
  seen. Grayscale Briarford: route/plaza/water separate by
  value; Elyra (white hair) still finds the eye. 50% remains
  legible as a village, though ground grain turns to noise
  (see P1 perf/mip).

## Rubric R1–R12

| # | Verdict | Evidence |
|---|---|---|
| R1 Same-camera honesty | **FAIL (bold)** | Only Briarford is a true same-camera before/after. Gate 0 (15 canonical befores) was not met — audit itself warns transitional/race captures; after set has no canonical befores for Millow/shelf/battlefield/sanctuary. `after/contact-showcase__candidate.png` is stale: mtime 01:12:39Z, predating S1–S5 captures 01:15:22–24Z; its S1 marble shows grey checker patches and S3 is near-empty grass, neither matching the individual S1/S3 files. A stale contact sheet in the evidence pack is exactly what R1 forbids. |
| R2 Material field | **FAIL (bold)** | In-world dominant/support improved, but rectangular zone bands persist everywhere: Briarford/Millow dirt and marble patches are axis-aligned rectangles with stair-step edges; sanctuary grass insets are rectangles inside marble; shelf is marble/grass stripes; battlefield dirt/ash bands are straight ribbons. No after grid-metrics dump exists (doc admits tile-grid metrics measure legacy field, "not re-dumped"), so dominant 60–75%, transition <8%, checkerboard <1.5%, singleton <6%, straight-run gates are **unproven**, not passed. |
| R3 Value hierarchy | Partial | Grayscale Briarford passes route/hazard/safe separation. But marble/plaza is the brightest ground in Briarford, sanctuary and shelf — brighter than actors' bodies; Elyra reads by white hair, not by ground being quieter. Shelf/sanctuary marble luminance was the audit's complaint and remains pale (doc: "marble pale", a/b repeated as c/d). No grayscale/50% for showcase, battlefield or sanctuary — only Briarford derivatives exist. |
| R4 Transitions/corners | **FAIL (bold)** | Single-sided pairs only; reverse cells fall back to base by design, concave served by convex alias, `_b→_a` and multi-dir decal fallbacks — i.e. corners are approximated, not authored. S2 proves only cobble/dirt/packed rectangles on grass; no water bank chain, marble-cracked, corruption-cleansed, T-junction or three-material junction as spec'd. S1 corruption edge is disconnected brown decal islands around a flat purple rectangle — not a front. Peninsula/opposite/island, reverse pairs, cleansed↔corrupted and grass↔ash corners owed (doc). |
| R5 Roads | **FAIL (bold)** | S3 is four straight constant-width ribbons, no bend, no flared junction, no apron/landmark; regional cobble has green intrusions/missing-looking notches, desire line is near-invisible worn grass with stray rut glyphs, service mud reads as dirt field. Hierarchy is rankable by surface, but "junction is a place" and "width breathes" are unproven. In-world banner/Briarford roads inherit straight zone edges. Directional road pieces are showcase-only; field roads are base-material ribbons. |
| R6 Water | Partial/**FAIL** | One system now, no purple under clean water in Briarford — real fix. But millrace/Briarford water is a straight channel with two bright white flow streaks running its full length (reads as road markings), banks are uniform silt bands with wavy repeat, ford/bridge/millrace pieces owed, animated water/foam owed, S4 is straight bands + checkerboard marsh rectangle with white straight foam lines. Collision=edge walk lane not evidenced. |
| R7 Height/foundations/sorting | **FAIL (bold)** | S5 does not show slope/cliff/stairs/foundations at all: flat grass/dirt/cobble with tiny floating trim decals and two black AO blobs. Skirt/trim hooks unfilled (doc). In-world: buildings sit on rectangular purple-grey AO/shadow patches (Millow mill/tower, Briarford houses) rather than foundation/threshold wear; contact shadow is a purple blob under Elyra/props; shelf has no readable cliff/skirt in frame; Millow capture shows Elyra standing on the market-stall roof — teleport/sorting artefact that invalidates that fixture as sorting proof. No behind/in-front walk-test recorded. |
| R8 Repetition | **FAIL (bold)** | Ground-alone S1 exposes it: dirt variant checkerboard, ash black-spot grid, rocky repeated triangle motif, marble diamond checker, cobble framed by a dark border line (picture-frame edge), grass fine-noise carpet. Tufts are identical stipple at near-regular spacing in every fixture incl. shelf marble and sanctuary — habitat logic not visible. Metrics gates unmeasured after (R2). Maker QC "0 fail/0 warn, ≤51 colours/tile" is a file check, not repetition/believability QC. |
| R9 Combat quiet | **FAIL (bold)** | S6 not built. Battlefield clearing ash is spotty high-frequency noise; corruption-front is saturated purple field + flat bright-purple pool-footprint rectangles (pre-existing diamond, still in frame and now the loudest element) with dark enemies losing silhouette on purple/ash; no telegraph shown over any material at 50%/grayscale. Purple blob shadows under actors compete with corruption meaning. |
| R10 Performance | Partial | Atlas-first design is right; PlayMode claim 380 sprites/1 texture is plausible but not re-run here. Risks: single 8192×8192 page, point filter + **no mipmaps** (shimmer/noise at phone scale, visible at 50%), ASTC 6×6 Android pack unproven (`PackAtlases(Android)` crashes batchmode; no build run), edit captures bind unpacked textures (313 Briarford ground renderers is an editor artefact — doc correctly warns, so runtime renderer budget ≤2,000/≤2 groups per chunk is unproven in capture sidecars, which don't exist). 153/380 files are original-showcase placement art inside Resources+atlas — shipped memory/atlas area for non-field art. |
| R11 Regression | Partial | Claimed: self-tests 30/30, validators 81/81, PlayMode atlas PASS, naming 11/11. Not re-run blindly here. Spot-checks that held: counts/sizes/manifest, Briarford compare metrics. Route/soft-lock/streaming-seam/collision-footstep walk evidence on judged revision: not in pack. |
| R12 Believability | Partial | Briarford/sanctuary read as handcrafted villages at a glance. Millow/shelf/battlefield/corruption read as material rectangles with props on top; streets don't visibly connect service backs (mill wheel has no water contact in yard shot; millrace is a canal beside, not driving, the mill). Lore in ground: corruption has no front/history, cleansed scars absent, field/graves are proxies (lush grass/moss) with no field/graves family. |

## Cross-cutting: texture, density, perspective, depth

- Texture quality per tile is decent (cobble, packed earth,
  water deep) and one palette family (pack 146 colours) fixes
  the 11-vs-9,213 clash. But several materials are
  noise/spots rather than material: ash, corrupted, marsh,
  gravel/scree at field scale; snow/marble near-white with
  blue-grey cast (contact sheet) risks actor washout, untested
  on device.
- Pixel density is consistent 256 PPU / 512×256 (verified),
  perspective is correct 2:1 diamond, edges tessellate
  (maker tessellation 0 holes). Continuity breaks are
  semantic, not geometric: variant checker (dirt/marble),
  border-frame cobble, straight foam/flow lines, decal islands.
- Surface depth/contact shadow is the weakest in-world read
  after rectangles: flat plane + rectangular AO patches +
  purple blobs; no foundation, threshold wear, wall-foot
  darkening tied to buildings, or cast direction. Ground
  alone (S1–S5) has no depth cue at all.

## Claims rejected / downgraded

1. "317/317 represented" — true as file provenance, false as
   coverage: 153 are showcase/original-name, directional road,
   slope/cliff/steps and trim pieces are not field-wired;
   reverse transitions, field/graves, animated water owed.
2. "Transitions oriented correctly" — for the single-sided
   subset in Briarford; corners/junctions/reverse unproven (S2).
3. "No checkerboard field" — Briarford field yes; S1 dirt/
   marble, S4 marsh, shelf/sanctuary patchwork no.
4. Renderer/atlas perf — design + PlayMode texture-sharing
   only; no runtime sidecar counts, no Android pack, no device.
5. Maker QC 0/0 and validator passes — necessary file hygiene,
   not visual QC, playtest or final promotion.

## Known external breaks (not ground's fault, still blocking)

- `Assets/Editor/AndroidBuild.cs` in-flight break: file present,
  md5 `e716ae39c7ebbed7c2d861beda05c424` — byte-identical to
  the doc's "temporarily moved aside and restored" hash, so
  the other team's missing-methods break is presumably still
  live; Editor compile proof therefore still depends on moving
  it aside. Not re-compiled here (would disturb in-flight work).
- `validate_ch1_art256` FAIL 21 pre-existing cast/VFX (doc;
  0 ground entries). A spot re-run here timed out at 60 s with
  no output, so neither confirmed nor refuted — do not quote
  this review as re-verifying it.

## P0 fixes (send-back blockers, ranked)

1. **Evidence honesty:** regenerate contact sheets from the
   judged captures; capture canonical Gate-0 befores from
   pre-overhaul revision or explicitly retire R1 for fixtures
   without them; ship capture sidecars (renderer/ground-group/
   magenta counts) and after grid-metrics vs §5 gates.
2. **Rectangular fields:** break zone-threshold rectangles
   (dirt/marble/grass insets, shelf stripes, battlefield
   bands) with causal bays/tongues/intermediate materials;
   re-measure straight runs. Art alone cannot fix layout —
   this is GroundField/zone data work.
3. **Corners/transitions:** wire or author reverse pairs,
   concave/peninsula/island, T/three-material junctions;
   rebuild S2 to spec (water chain, marble-cracked,
   corruption-cleansed) and pass it visually.
4. **S5/S6 + sorting/combat proof:** real slope/skirt/stairs/
   foundations board, behind/in-front walk-test, S6 telegraph
   over grass/dirt/cobble/corruption at 50% + grayscale;
   fix Millow stall-roof capture; remove/replace purple blob
   shadows and rectangular AO patches with foundation/contact
   treatment; corruption-pool footprint must stop reading as
   flat bright-purple rectangle.
5. **Repetition pass:** dirt/marble variant checker, ash spot
   grid, rocky motif, cobble frame border, tuft stipple
   habitat/spacing; prove with S1 + metrics, not maker QC.

## P1 fixes

1. Marble value down / actor separation; snow/marble device
   check; water flow streaks and foam lines broken up,
   animated water/foam, ford/bridge/millrace pieces.
2. Roads: bent ribbons, flared junctions/aprons, desire-line
   read, service-route backs; field/graves families instead
   of proxies; cleansed-scar state.
3. Atlas/perf: prove Android ASTC pack in a build, runtime
   renderer counts, mip/shimmer decision at phone scale,
   consider excluding 153 showcase files from shipped
   Resources/atlas or justify their memory; POCO FPS/thermal
   at Gate 1A-Production.
4. Grayscale + 50% derivatives for all fixtures/showcase,
   not Briarford only.

## Final-promotion statement

No ground set is final. Promotion requires, per set:
consistency side-by-side at game scale, measured rubric pass
(R1–R12 incl. metrics gates), in-engine playtest with
sorting/collision/telegraph evidence, and device proof where
applicable (light-ground readability, atlas/ASTC, FPS/thermal
for the scene gate). Until P0s close and that evidence exists,
all 380 files remain **production candidate**, and the Final
Assets Space must not gain ground entries from this overhaul.

---

# Independent re-review — fix round (2026-12-27)

Reviewer: independent (made none of the art/code/fix round).
Skills read: `eclipsia_game_dev`, `level_design` +
`ground-terrain-design`, `game_making_workflow`. Only this
append written; no edits/APK/publish/delete/GitHub.
Evidence visually inspected: Briarford before/after pair +
after, `contact-showcase` + `contact-sheet`, S1–S6
individually + S2/S6 details, Millow yard/millrace,
Aldenmere shelf, battlefield clearing, sanctuary,
corruption front, banner road, Briar marsh, Briarford /
S6 grayscale, Briarford / S1 50%. Metrics spot-checked
against `metrics/rendered-metrics-after.json` +
before-fix-round file and sidecars.

## Verdict

**FAIL — send back again. Candidate only; 0 ground sets
final; no Final Assets promotion.** The fix round is a
real, creditable improvement in evidence, transitions,
S5/S6 existence and several repetition items, and its
honesty about remaining gates is good. But judged against
R1–R12 it does not pass: rectangular/striped fields,
S1 repetition + inset frame, marble slab checker/value,
water lane-lines, and flat bright-purple pool rectangles
remain visible at a glance, spec §5 gates fail in most
fixture windows, and there is still no sorting/collision
walk-test, Android atlas pack, or POCO/device proof.
Gate 1A remains not passed. This agrees with
`Docs/GROUND-OVERHAUL.md` fix-round status ("candidate
only; 0 final") and does not upgrade it.

## Prior P0s — fixed or not

1. **Evidence honesty: largely FIXED.** Contact sheets
   regenerated after the captures they contain (spot-check
   mtimes: S1–S6 01:47:35–38Z, contact-showcase
   01:47:41Z — no longer stale); 23 sidecars, 46
   grayscale/50% derivatives (23×2), rendered-field
   metrics before/after from the actual sampler, befores
   labelled honestly (only Briarford true same-camera;
   13 fixtures have no canonical before — retired, not
   fabricated). Residual: sidecar renderer counts are
   session-cumulative, not per-view budgets (doc admits).
2. **Rectangular fields: NOT fixed (improved).** Domain
   warp broke some edges (Briarford dirt, corruption rim,
   marsh banks read less axis-locked), but Briarford still
   has isolated marble slab rectangles in grass and dirt
   rectangles; Millow yard is zigzag dirt/grass stripes
   over a marble rectangle; shelf is a vast marble field
   with black-bordered grass rectangles/stripes;
   sanctuary grass insets are rectangles; banner road /
   millrace are straight ribbons. Metrics confirm:
   dominant 60–75% PASS in only 2/15 fixture windows
   (Briarford 23.83%, Millow yard 19.92%, shelf 46.48%),
   boundary-in-runs-≥10 FAIL 9/15, max straight run
   FAIL 7/15 (whole-map max 32, runs≥10 17.5%).
3. **Corners/transitions: mostly FIXED functionally,
   visual partial.** Reverse ownership + 274 generated
   pieces + S2 rebuilt spec-true (water chain,
   marble-cracked, corruption-cleansed, three-material
   junction, pinch/T) and S2 detail shot show tongues
   instead of base fallback; base_a fallback 363→73
   cells, missing pairs now small (top 37/33/31 cells).
   But S2 water is still a rectangular pool with straight
   white foam lines, cobble/marble carry a black inset
   frame line (clearest in S2 detail), and marble slab
   checker persists — corners render, they do not yet
   read handcrafted.
4. **S5/S6 + sorting/combat: PARTIAL.** S5 and S6 now
   exist; S6 circle/cone/line/ring telegraphs read over
   grass/ash/cobble/corruption in colour and (paler) in
   grayscale; Millow-yard Elyra no longer stands on the
   stall/wagon; shadows are neutral, not purple. Not
   fixed: S5 cliff/stairs/foundations are flat grey
   untextured slabs/rectangles and the sorting lane is
   silhouettes, not a behind/in-front walk-test; Elyra's
   contact shadow reads as a detached black hole below
   her feet in fixture after fixture; and the corruption
   pool wash is **still flat bright-purple offset
   rectangles** — the loudest element in corruption-front,
   battlefield-clearing and Briar marsh. The claimed
   "inset lobed wash" does not read lobed in captures.
5. **Repetition: PARTIAL.** Ash centred spot-grid gone
   (S1 ash + battlefield clearing are quieter), material
   checkerboard 0.136→0.062% whole-map and PASS 15/15
   windows, singleton PASS 15/15, adjacent-identical
   rendered 44.14→51.47%. Still visible in S1 at 100%
   and 50%: dirt variant checker, marble slab checker,
   rocky repeated motif, cobble/marble inset frame,
   grass fine-noise carpet; tufts remain near-identical
   stipple at regular spacing, including on shelf marble
   and sanctuary paving where habitat logic fails.

## Rubric R1–R12 (re-review)

| # | Verdict | Evidence |
|---|---|---|
| R1 Same-camera honesty | Partial (was FAIL) | Fresh contact sheets matching S1–S6, sidecars, derivatives, honest before labelling. Only Briarford is a true pair; 13 fixtures have no canonical before. |
| R2 Material field | **FAIL** | Rectangles/stripes above; dominant PASS 2/15, transition-rendered <8% PASS 0/15 (whole-map 23.77%; reverse tongues raised it 19.7→23.77% — a real tradeoff, but the gate as written fails everywhere; redefining it needs a spec decision, not silent pass), straight-run gates fail in 7–9/15. Checkerboard/singleton gates pass. |
| R3 Value hierarchy | Partial | Grayscale Briarford: route/plaza/water separate, Elyra finds eye. Marble/plaza remains brightest ground (Briarford, sanctuary, shelf) — brighter than actor bodies; shelf has no visible actor separation proof. S6 grayscale telegraph rims read but fills wash out over cobble. |
| R4 Transitions/corners | Partial (was FAIL) | Reverse/concave/peninsula/island/T/three-material now render (S2 + detail). Frame line, rectangular water pool, marble checker keep it from pass. |
| R5 Roads | **FAIL** | S3: stepped cobble diagonal with detached edge strips; service/desire lines are fragmented glyph patches, not continuous routes; no flared junction/apron/landmark, no bend with cause. Banner road is a straight constant-width ribbon; hierarchy rankable by surface only. |
| R6 Water | Partial/**FAIL** | One system, banks/fringe wobble improved (marsh). But two bright white flow lines run the full channel in Briarford/millrace/banner/marsh — still read as road markings; channel straight; silt banks uniform wavy repeat; S4 marsh is a checker rectangle with straight foam lines; Elyra staged standing in/at water edge in millrace and marsh fixtures; ford/bridge/millrace pieces + animated water still owed; collision=edge not evidenced. |
| R7 Height/foundations/sorting | **FAIL** (improved) | S5 exists but grey slabs ≠ slope/cliff/stairs/foundations in production art; no walk-test; detached black-hole contact shadows; shelf terrace reads as black frame lines over empty marble; buildings still sit on flat ground without foundation/threshold wear in-world. |
| R8 Repetition | **FAIL** (improved) | Ash/checkerboard metrics fixed; S1 dirt/marble/rocky checker + frame + tuft stipple (incl. on marble) remain. |
| R9 Combat quiet | Partial (was FAIL) | S6 board + quieter ash are real. Pool rectangles, dark enemies losing silhouette on saturated purple, grayscale telegraph wash over cobble, and no in-world combat/telegraph proof keep it partial. |
| R10 Performance | Partial | Contract-only atlas is right direction, but now 2 pages (8192+4096) with page budget owed; Android ASTC pack, per-view renderer budget, mip/shimmer at phone scale, POCO FPS/thermal all unproven; 153 original-showcase files still in Resources. Sidecars prove magenta 0, not budgets. |
| R11 Regression | Partial | Claimed self-tests 30/30, west/tiled/level_walk/collision_sorting/greybox PASS; not re-run here. Spot-checks held: 686 PNG + 686 meta, all 512×256; metrics files match doc numbers; 27 after PNG / 23 sidecars / 46 derivatives. Other-team validator failures (audio, naming 9/11, cast/VFX) noted, 0 ground entries claimed. |
| R12 Believability | Partial | Briarford/sanctuary read as places at a glance; Millow (dry mill wheel beside a canal), shelf (empty marble + tufts), corruption (pool rectangles), marsh (cobble slab rectangle in grass) read as material patches with props. Field/graves still proxies; cleansed scar absent. |

## Credit where due

Evidence pack is now honest and reproducible; boundary
ownership is a genuine systems fix; S2/S5/S6 boards,
neutral shadows, ash/repetition transforms, domain warp
and variant anti-checker all moved the right way, and
the fix-round doc's "still owed" list matches what the
captures show. Nothing here suggests starting over —
the remaining work is field composition + a short list
of visual defects, not another overhaul.

## Remaining P0 (ranked)

1. **Pool rectangles + frame line:** corruption-pool wash
   must stop reading as flat bright-purple rectangles in
   every fixture it touches; cobble/marble black inset
   frame removed (S1/S2/shelf), not softened.
2. **Field composition in settlements:** dominant-material
   and straight-run gates, or an explicit spec revision
   with reasoning — Briarford/Millow/shelf/sanctuary
   rectangles, stripes and isolated slabs are layout/data
   work; warp alone did not close it.
3. **S1 repetition:** dirt/marble slab checker, rocky
   motif, tuft habitat/spacing (none on marble/paving).
4. **Water read:** break/remove full-length white flow
   lines, marsh checker rectangle; restage Elyra out of
   the channel in millrace/marsh fixtures.
5. **Sorting/combat proof:** behind/in-front walk-test in
   production art (not S5 grey slabs), foundation/
   threshold treatment in-world, contact shadow attached
   to feet; telegraphs in a real arena at 50%/grayscale.

## Remaining P1

Roads as places (bend/flare/apron, continuous desire/
service routes in S3); marble value vs actors on device;
S5 production-art slope/stairs; atlas 2-page budget +
Android ASTC pack + per-view renderer counts + mip
decision; field/graves families, cleansed scar, animated
water/foam, ford/bridge/millrace pieces; POCO FPS/
thermal + light-ground device check at Gate
1A-Production; canonical befores if a pre-overhaul
revision ever becomes available.

## Final-promotion statement

**0 ground sets final.** Promotion still requires, per
set: consistency side-by-side at game scale, measured
rubric pass (R1–R12 incl. §5 gates or a recorded spec
revision), in-engine playtest with sorting/collision/
telegraph evidence, and device proof where applicable.
Until the P0s above close with that evidence, all 686
files remain **production candidate** and the Final
Assets Space must not gain ground entries from this
overhaul. Candidate verdict: **FAIL (send back)**.
