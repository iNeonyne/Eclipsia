# Ground fix round 2 — Maker A integrator spec (pool / frame / repetition)

Candidate only, **0 final**. Maker A edited nothing in the Unity
project. This spec is the exact change set for the integrator
(builder / GroundField / integrate script owner). Function names
are given instead of line numbers — GroundField composition was
being edited concurrently (2026-12-27), so rebase-check names.

Skills used: `eclipsia_game_dev`, `level_design` +
`ground-terrain-design.md`. Palette law held: purple =
corruption only, no magenta (measured 0 magenta px in pool
decals), red untouched, white crystals untouched.

---

## 1. Corruption pools — kill the flat bright-purple rectangles

### Diagnosis (measured)
`GreyboxLevelBuilder.BuildProp`, `prop.Kind == "pool"` branch:
three flat `Diamond()` washes, colour `(0.30, 0.12, 0.42)`
alpha `0.42` (main, 86% inset rect) / `0.26` (two offset
satellite rects). In iso a ground rect is a parallelogram, so
the "lobes" read as offset bright-lavender slabs beside the HD
pool sprite (re-review P0-1; corruption-front / clearing /
marsh captures). The HD sprite itself is fine and stays.

### Art delivered (`pool/`)
`decal_pool_corruption_a.png`, `_b.png` (active pools),
`_c.png` (cleansed-sector variant: pale scar ring + young
growth on one bearing). 1280×1024, **ground-rect UV space**:
u = footprint x fraction, v = footprint y fraction (image top
= +y). Content: lobed dark body (mean RGB ≈ (40,33,55),
mean lum 35.6–36.3, p95 lum ≤ 51, mean saturation ≈ 0.40 —
darker and quieter than the corrupted field, mean lum 62),
broken near-black crust rim with ash flecks, scorched halo
fading out, sparse dim bubbles/sheen, and **broken crust
dashes on the footprint perimeter itself** (59–60% coverage).
Body covers ≈ 61% of the footprint; lobe boundary radius
0.59–0.97 of the half-extent, so lobes/tendrils reach the
hazard edge on several bearings while pinching between them.
Drawn == hazard read is preserved by the perimeter dashes +
lobe reach, not by a filled rectangle. Collision/footprint
data unchanged.

### Exact builder change
1. Copy the three PNGs to
   `Assets/Resources/Production/decal_pool_corruption_{a,b,c}.png`
   (**not** `Production256/Ground/` — `ProductionArt.Ground256`
   rejects non-512×256 and the folder atlas would pack them).
   Register names wherever the naming validator requires.
2. `ProductionArt`: add a cached loader
   `PoolDecalTexture(char variant)` →
   `Resources.Load<Texture2D>("Production/decal_pool_corruption_" + variant)`,
   `filterMode = Point`. Missing = `Debug.LogError` (loud, as
   with `prop_corruption_pool`), return null.
3. `GreyboxLevelBuilder.BuildProp` pool branch: **delete** the
   three wash `Diamond(...)` calls (`poolMain`, `_lobe_a`,
   `_lobe_b`) and the `poolMain` rect. Replace with one
   textured quad over the exact footprint:
   - corners SW/SE/NE/NW of `prop.Footprint` through
     `IsoMath.GroundToRender(corner, prop.Band)`, relative to
     footprint centre (same construction as `DiamondMesh`);
   - UVs SW `(0,0)`, SE `(1,0)`, NE `(1,1)`, NW `(0,1)`;
   - material: cached per variant, `Shader.Find("Sprites/Default")`,
     `mainTexture` = decal, colour white; vertex colours white;
   - `sortingOrder = order - 300` (unchanged), shadow
     casting/receiving off (as `Diamond` does);
   - variant: deterministic from `prop.Id` hash, `a`/`b` only
     for active pools; use `c` when the pool is in cleansed
     state (`WorldDeltaStore.Cleansed`) and then also hide the
     HD core sprite.
   - Fallback if texture null: one exact-footprint `Diamond`
     with colour `(0.16, 0.12, 0.24, 0.30)` — dark, never the
     old `0.42/0.26` lavender.
4. HD core sprite (`prop_corruption_pool`, same branch):
   multiply the existing `poolScale` by **0.78** and set
   `poolSr.color = new Color(0.78f, 0.76f, 0.84f, 1f)`
   (darkens/desaturates the bright bubble centre so the decal
   rim reads around it). `sortingOrder = order - 299`
   unchanged.
5. Do not touch `IsCleanWaterPool` early-return, collision, or
   pool prop data.

Proof: `proofs/pool-before-after.png` (offline sim at 50%,
old wash values vs new decal + 0.78 HD core on corrupted /
grass / cobble), `proofs/pool-grayscale.png`. Simulated
footprint mean lum old → new: corrupted 56.9 → 45.5, grass
78.8 → 56.8, cobble 88.0 → 62.1 (`metrics-proofs.json`).
In-engine recapture (corruption-front, clearing, marsh, S6)
is still owed by the integrator/QC — this pack does not claim
it.

---

## 2. Black inset frame line — root cause + removal

### Diagnosis (measured, not guessed)
The frame is **not** in base or transition tiles (inspected
individually). It is `decal_contact_ao_<dir>_a.png`: solid
RGB `(35,32,28)`, **alpha 255**, stipple band along the soft
cell's edge (4.6% of tile, ≈ 6,100 opaque px).
`GroundField.OverlayName` adds it when the centre is soft
(grass/dirt/packed/…) and a neighbour is built
(cobble/marble/road). Boundary ownership paints the built
material as a tongue **into** that soft cell, so the AO band
at the cell edge cuts straight across the tongue — a straight
black line inset from the material region (S1/S2 detail,
shelf). `proofs/frame-before-after.png` reproduces it exactly
on dirt/cobble, grass/marble, grass/cobble, packed/cobble.

### Fix, two halves (both required)
**A. Art transform (delivered).** `tools/frame_fix.py` operates
on copies; transformed decals in `frame/tiles/` (4 contact AO
+ 8 road-edge). Contact AO: recolour warm-neutral
`(46,40,34)`, alpha capped **64** at the edge decaying
`exp(-dist/0.05)` inward, stipple thinned with distance.
Road edge: colour kept, alpha capped **120**, same falloff.
Measured (`proofs/edge-continuity.json`): alpha max
255 → 62 (AO) / 117 (road), opaque px ≈ 6,100 → **0**, size
unchanged 512×256, **0 px** of alpha outside the original
mask (diamond silhouette/tessellation preserved).
Integrator: port the transform into
`Tools/ground_overhaul_integrate.py` (apply to
`decal_contact_ao_*` / `decal_road_edge_*` stems; the current
`fix_transition_image` softening does not touch decals), or
copy `frame/tiles/*.png` over the Ground decals and record
provenance in the manifest. Regeneration must reproduce them.

**B. GroundField suppression (code, integrator).** In
`GroundField.Resolve`, after `plan.Overlay256` is set: if it
starts with `decal_contact_ao` **and**
`IsBuilt(piece.DominantForeignMaterial)`, set
`plan.Overlay256 = null` — the transition tongue already
carries edge shading/gravel; AO over it is the frame. Keep AO
for soft cells whose boundary is owned by the other side /
base fallback (contact shading at a wall foot, now subtle).
Add a self-test: dirt cell with cobble neighbour and
transition foreign = cobble ⇒ `Overlay256` null; dirt cell
with cobble neighbour but interior/base piece ⇒ AO present.

---

## 3. Repetition — dirt / marble / rocky + tufts

### Tiles delivered (`repetition/tiles/`, copies, 512×256)
Transforms in `tools/build_pack.py:de_checker` — low-frequency
value compression (kills patch/slab checker), dark-motif
(spots/grout/cracks) and bright-motif pull toward local mean,
mean renormalised per variant, alpha untouched, strength
ramped at the diamond edge. Measured before → after
(`metrics-tiles.json`):

| tile | mean lum | quadrant spread | low-freq std | dark px % |
|---|---|---|---|---|
| dirt a/b/c | 83 (unchanged) | 4.4/5.0/6.6 → 1.5/2.3/3.1 | 5.8/7.5/4.9 → 3.0/3.9/2.7 | c: 8.6 → 0.0 |
| marble a–d | 144–145 → **122–125** | 2.8/0.8/–/– → 0.7–4.8 | 8.8/6.7 → 2.3–3.5 | bright>150: 45–53% → 0% |
| rock a/b/c | 86–87 (unchanged) | 16.4/3.4/7.2 → 10.6/2.3/4.4 | 9.9/6.8/6.8 → 6.2/4.2/4.2 | 12.9/25.4/11.6 → 0.5/0.0/1.2 |

Marble c/d were **exact mirrors** of a/b (flip diff 0.0);
rebuilt as ground-space half composites (a|b, b/a, seam under
the grout cross) + stronger vein fade + distinct stain —
mirror diff now 9.3/9.2. Marble value ×0.86 keeps it the
lightest ground (125 vs cobble 104, grass 92) but below
actors; device check still owed (R3/P1).

**Transition seam warning:** handmade pack transitions still
contain old-value marble/dirt/rock regions. Run
`tools/repetition_fix.py` (masked per-material transform,
feathered) over every `trans_*` stem containing
marble/dirt/rock during integration — sample outputs in
`repetition/transitions/` (7 pieces): marble-region mean lum
134–145 → 118–126, matching the new base 122–125
(`repetition/metrics-transitions.json`). Generated transitions
composited from base-a inherit automatically on regenerate.
Port both transforms into `ground_overhaul_integrate.py`
(`fix_base_image` parameter table + marble c/d composite
replacing the flip derivation + masked transition pass) so
regeneration is deterministic; do not hand-copy without
provenance.

Variant-selection spec (GroundField.VariantScore, optional
but recommended): patch scale 7.5 → **9.0** and local jitter
0.10 → **0.06** for Marble/Dirt only (material-conditional),
so variant patches grow and alternation drops further;
recalibrate thresholds if the 55/25/12/8 split shifts >3%.

Proof: `proofs/repetition-{dirt,marble,rock}.png`
(alternating-variant worst case, before/after).

### Tuft habitat rule (code spec, integrator)
**Diagnosis:** `GreyboxLevelBuilder.AddGrassLayers` gates on
`IsGrassTile(plan.LegacyKey)` (`tile_grass*`/`tile_field`).
Aldenmere shelf marble cells carry legacy `tile_grass`
(`GroundField.MaterialAtCell` shelf rule), so tufts spawn on
marble; likewise any grass-legacy cell whose resolved material
is paving/road, and transition cells where jitter lands the
tuft on the built tongue (sanctuary paving).

**Exact change** (both call sites: `BuildGroundColumns` and
the terrace-top loop; pass `plan` instead of `plan.LegacyKey`):
```csharp
private static bool TuftHabitat(GroundField.GroundCellPlan plan)
{
    int m = plan.Material;
    bool habitat = m == GroundField.Grass
        || m == GroundField.GrassDry || m == GroundField.Field
        || m == GroundField.Graves || m == GroundField.Cleansed;
    if (!habitat) return false;   // none on marble/paving/
    // cobble/road/water/corrupted/ash/rock/silt/mud/dirt/packed
    int f = plan.ForeignMaterial;
    if (f >= 0 && (f == GroundField.Cobble
        || f == GroundField.Marble || f == GroundField.MarbleCracked
        || f == GroundField.RoadRegional || f == GroundField.RoadLocal
        || f == GroundField.WaterDeep || f == GroundField.WaterShallow
        || f == GroundField.Corrupted)) return false;
    return true;
}
```
Density/spacing (inside `AddGrassLayers`, replacing current
moisture lines; keep zone base densities and stream/road
distance factors):
- moisture clumping: `density *= 0.12f + 1.55f * moisture * moisture;`
  plus clump field `float clump = VisualKeyMap.PatchNoise(gx+0.5f, gy+0.5f, 3.5f, 232);`
  `density *= 0.25f + 1.30f * clump * clump;` — real gaps and
  clumps instead of even stipple.
- clamp `Mathf.Clamp(density, 0f, 0.9f)` (remove the 0.02
  floor — habitat gaps must be able to be empty).
- material factors: Field ×0.55, Graves ×0.5 (dry file),
  Cleansed ×0.35, GrassDry ×0.45 (dry file).
- spacing/scale variance: jitter `0.55f → 0.8f` (both
  clusters), `scaleA = baseScale * (0.62f + rand * 0.76f)`,
  `scaleB = baseScale * (0.40f + rand * 0.55f)`, cluster B
  gate `(h2 & 0xffff)/65535f > moisture*moisture*0.9f`.
- contact shade alpha `0.28f → 0.18f`.
- Also gate `CalmGrassTint` on resolved material
  (Grass/Field) at both call sites, not the legacy key —
  shelf marble is currently grass-tinted.
Self-test: shelf cell (band 1, marble, legacy tile_grass)
⇒ no tuft; grass interior ⇒ tuft allowed; grass centre with
marble foreign ⇒ no tuft.

Proof: `proofs/tuft-habitat.png` (offline sim): marble shelf
tufts 26 → **0**; grass field 28 → 18 with nearest-neighbour
spacing CV 0.32 → **0.49** (clumped, varied), old shelf CV
0.23 (regular stipple) (`metrics-proofs.json`).

---

## Integrator checklist
1. Pool: copy 3 decals to `Resources/Production/`, loader,
   quad replaces wash, HD core ×0.78 + tint, fallback colour.
2. Frame: port `frame_fix` into integrate script (or copy +
   manifest), GroundField AO suppression + self-test.
3. Repetition: port `de_checker` + marble composite + masked
   `repetition_fix` transition pass into integrate script;
   regenerate; confirm counts/manifest, atlas still contract
   512×256 only (pool decals must not enter Ground folder).
4. Tufts: material gate + density/spacing values + tests.
5. Recapture S1/S2/shelf/sanctuary/corruption-front/clearing/
   marsh + grayscale/50%; independent QC decides. Candidate
   only until then; **0 final**, no Final Assets promotion.
