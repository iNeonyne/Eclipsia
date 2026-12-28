# Integrator wiring spec — ground fix round 2, Maker C (water + owed families)

Candidate only, **0 final**. No project code was edited by the maker;
integrator owns `GroundField.cs`, `Tools/ground_overhaul_integrate.py`,
builder, fixtures and atlas. All tiles 512×256, 256 PPU, centre pivot,
hard alpha (0/255), exact diamond mask (decals transparent inside it).
Palette law held: no near-white (max lum ≤ ~165, foam only), no purple,
no red, no navy. Maker QC: `qc-results.json` 0 fail / 0 warn,
tessellation holes 0 in 6 fields. That is file hygiene, not final QC.

## 1. Drop-in replacements (same contract names)

Copy over the same names in `Assets/Resources/Production256/Ground/`
(via the integrate script so GUIDs/manifest stay reproducible):

| Material (GroundField) | Files | Change vs current |
|---|---|---|
| `water_deep` (17) | `ground_water_deep_{a,b,c}` | Flow streaks replaced by broken short dashes (≤0.11 tile, gaps > dash, staggered rows, muted lum ~118 vs base ~76). No full-length lines in a channel (proofs/before-after-channel.png). |
| `water_shallow` (18) | `ground_water_shallow_{a,b,c}` | Mean lum 128.3 → ~106 (below actors); silt bed + pebbles show through; short flow marks only. |
| `marsh_pool` (19) | `ground_marsh_pool_{a,b,c}` | De-checkered: one shared irregular pool/mud moisture field across variants (pool ≈50% every variant, quantile-normalised), reed clumps by moisture, broken foam flecks + ripple arcs, no straight foam lines. |
| `silt` (11) | `ground_silt_{a,b,c}` | Mean lum 136.5 → 95–99; a dry / b damp / c wet (damp-patch fraction rises, mean held); broken ripple arcs, pebbles, sparse reeds in damp patches. Bank variation without value checker. |
| `field` (15) | `ground_field_{a,b,c}` | Real family, was lush-grass proxy: a = crop rows on furrow ridges, b = fallow bare furrows, c = stubble + weed reclaim. Furrows along **s** axis, 6 ridges/tile. Never flip (directional). |
| `graves` (16) | `ground_graves_{a,b,c}` | Real family, was moss proxy: mound + sunken rows along s, flush foot stones, worn paths between rows. Headstones remain props. |
| `ford_gravel` (20) | `ground_ford_gravel_{a,b,c}` | Wet sheen fraction rises a→c (mean held ~86–88), stepping stones with broken foam collars. |
| `cleansed` (9) | `ground_cleansed_{a,b,c}` | Pale scar soil, grey scar heart (fraction rises a→c), cracks, dead roots, young shoots reclaiming edges. No purple residue. |
| foam decal | `decal_foam_edge_{e,n,s,w}_{a,b}` | Broken clusters along the named neighbour's render edge (e=NE, n=NW, s=SE, w=SW, matching GroundField neighbour dirs), gaps ≥ cluster, muted (lum ~152, not white). **Verify orientation against current in-project foam** (current pieces sit as a central diagonal streak); if builder expects that placement, offset in builder, do not rotate art. |

Variant means are matched per material (≤3.4 lum spread) and base
fields are shared across a/b/c, so variant mixing cannot checker by
value or pool fraction. Keep existing weights a ≫ b > c and the
anti-checker rule. Transitions composited from old base textures in
the integrate script should be **regenerated from these bases** for
water/marsh/silt/field/graves/ford/cleansed pairs, or boundary cells
will keep the old streaks/proxy grass.

## 2. New names (append-only; do not renumber materials)

Placement/override pieces, not new field materials unless integrator
prefers: `ground_field_t_{a,b}` (furrows along t — plough direction
per field block), `ground_field_headland_a` (turning strip at field
ends, furrow mouths + cart wear), `ground_shrine_ground_{a,b}`
(slab ring + worn centre + ash/offering stones; suggest material
append `shrine_ground = 25` or graves-family override at shrine
cells), `ground_cleansed_scar_a` (scar heart for cleansed-core cells),
`piece_bridge_approach_{se,sw}_a` + `_se_b` (wear funnel + abutment
stones at named edge; bridge deck itself is a prop/structure),
`piece_ford_approach_{se,sw}_a` (gravel ramp + wet lip at named edge),
`piece_millrace_bank_{ne,nw,se,sw}_a` (stone revetment on named edge,
water beyond it, wet silt + grass top + maintenance path inside),
`piece_millrace_race_a` / `_intake_a` / `_outflow_a` (race surface,
flow along +s; intake above wheel, outflow below with foam fan —
mill wheel must contact race water, per re-review R12).

## 3. Animated water/foam hook (owed item)

Flipbooks, 4 frames, hard alpha, same contract geometry:

- `anim_water_deep_a_f{0..3}`, `anim_water_shallow_a_f{0..3}`,
  `anim_marsh_pool_a_f{0..3}`, `anim_millrace_a_f{0..3}` (base tiles)
- `decal_foam_edge_{e,n,s,w}_f{0..3}` (transparent decals)

Hook spec for builder/integrator:

1. **Where:** merged-ground builder, at sprite-name resolution for
   cells whose material is WaterDeep/WaterShallow/MarshPool (and
   millrace piece cells), and in `OverlayName` foam branch. Static
   fallback stays the `_a` base / `decal_foam_edge_<dirs>_a` when
   animation is off or frames missing — never magenta.
2. **Timing:** 160 ms/frame (≈6.25 fps), loop f0→f3. Flow marks
   advance +s each frame; marsh ripples expand; foam clusters drift
   along edge. Do not interpolate (point filter, pixel art).
3. **Phase:** per-cell offset `hash(gx,gy) % 4` so a channel does not
   pulse in unison; foam on a cell uses the same phase as its water.
   Flow direction must match authored course: +s art assumes channel
   runs along s; for t-running reaches integrator needs a t-axis set
   (not in this pack — flag, do not flip/rotate directional flow).
4. **Cost:** 32 extra 512×256 sprites in atlas. Recommend animating
   only a-variant cells (b/c stay static) to bound atlas pages
   (already 2 pages, budget owed) and merged-group churn: frame swap
   must not rebuild merged meshes per frame — swap sprite/UV on the
   water group only, or accept 4 water groups per chunk. Integrator
   measures renderer groups + POCO cost; maker claims neither.
5. **Sorting/collision unchanged:** animation is surface only;
   collision edge = readable bank edge, footstep = water/marsh.

## 4. GroundField recipe points (suggested, integrator decides)

- **Water chain:** deep centre → shallow margin → silt (wet c nearest
  water) → bank grass; foam decal only where water meets non-water;
  marsh where course widens/slows (moisture field, not rectangles).
- **Field blocks:** one plough axis per block (`field` s-set or
  `field_t` t-set), headland strip on the two ends the furrows point
  to, crop/fallow/stubble by block (not per-cell noise), gate where
  headland meets lane. Replaces lush-grass proxy in Millow fields.
- **Graves:** `graves` inside churchyard/battlefield grave rows
  (rows along s; rotate block, not tile), `shrine_ground` at shrine
  apron cells only, paths already in art between rows.
- **Ford/bridge:** approach piece on each bank cell facing the
  crossing (se/sw as authored), `ford_gravel` in the channel cells,
  road material resumes beyond; crossing readable without signage.
- **Millrace:** bank pieces along both race edges (revetment facing
  water), race/intake/outflow in channel, intake upstream of wheel,
  outflow downstream; service path in bank art connects mill yard.
- **Cleansed scar:** `cleansed_scar_a` core → `cleansed` c/b/a
  gradient outward → grass; graves inside scar stay graves (recovery
  keeps history). Pair with existing cleansed↔corrupted transitions
  regenerated from new bases.
- **Fixture staging (re-review R6):** restage Elyra out of the
  channel in millrace/marsh fixtures (bank/path cell, feet on land)
  before recapture; art cannot fix staging.

## 5. Honest limits

Procedural candidate art, not hand-polished hero tiles; deep-water
base blotch repeats per tile (marks vary); marsh/ford shapes repeat
at large fields; no t-axis flow/foam set; no bridge deck, headstone,
shrine prop or mill wheel (props, other makers); transitions not
included (regenerate in integrate script from new bases); not
integrated, not playtested, no device proof. **0 final.**
