# Elyra — Proportions Spec (from turnaround reference)

Source: `~/workspace/user/files/1000536375_7_lp0r.jpg`
(1344×756, FRONT / RIGHT / LEFT / BACK orthographic A-pose sheet)

## Measurement method & conventions

- Pixel landmarks read from the FRONT view, cross-checked against
  RIGHT/LEFT/BACK (all four figures share the same baseline and crown line).
- Crown (top of hair volume): y ≈ 102 px. Sole (bottom of heeled boots):
  y ≈ 702 px. **Total height H ≈ 600 px**, normalized to **1.000**.
- H therefore *includes* hair volume and boot heel. Anatomical skull top is
  slightly below the hair crown; barefoot height would be ~0.035 H less
  (heel height, see below).
- Fractions below are given two ways:
  - **Z/H** — height above ground as a fraction of H (use directly as
    normalized Z in Blender: Z = value × chosen character height).
  - **From crown** — distance below crown as a fraction of H (= 1 − Z/H).
- Occluded landmarks (neck/shoulder under scarf, crotch/hips under dress,
  chin inside hair bob) are estimated from silhouette + side views.
  Treat all values as **±0.01–0.02 H**; do not model to false precision.

## Total height in head units

- Head height (crown of hair → chin): chin y ≈ 190 px → ≈ 88 px ≈ **0.147 H**.
- **Total height ≈ 6.6–6.8 head units** (nominal **6.7 heads**).
  Classic stylized-anime proportion: large head, long legs, short torso.
- 1 head unit (HU) = 0.147 H. To convert any fraction below to head units,
  divide by 0.147.

## Vertical landmarks

| Landmark | Z/H (above ground) | From crown (H) | Head units from crown | Notes |
|---|---|---|---|---|
| Halo top edge | 1.040 | −0.040 | −0.27 | Ring floats above hair |
| Halo ring plane (center) | 1.020 | −0.020 | −0.14 | Tilted ellipse in all views |
| Halo lower/front edge | 1.000–1.010 | ≈0.000 | ≈0.00 | Nearly touches hair crown; gap ≈0–0.01 H |
| Crown (top of hair) | 1.000 | 0.000 | 0.00 | Reference top of H |
| Eye line | ≈0.875 | ≈0.125 | ≈0.85 | Low-set anime eyes, ~85% down the head |
| Chin | 0.850 | 0.150 | 1.00 | Hair bob tips end just below chin, ≈0.83 |
| Scarf top / neck base | 0.835 | 0.165 | 1.12 | Neck almost fully hidden by scarf |
| Shoulder joint / deltoid top | 0.795 | 0.205 | 1.40 | Under scarf edge; deltoids bare |
| Scarf bottom edge (front) | 0.775 | 0.225 | 1.53 | |
| Bust apex | 0.730 | 0.270 | 1.84 | Modest bust, high on torso |
| Elbow | ≈0.615 | ≈0.385 | ≈2.62 | Arms hang near-straight, slight A-pose |
| Waist (narrowest torso) | 0.620 | 0.380 | 2.59 | At elbow level |
| Hip max width / iliac level | 0.560 | 0.440 | 2.99 | Dress flares from here |
| Wrist (glove cuff) | ≈0.505 | ≈0.495 | ≈3.37 | |
| Crotch (anatomical, hidden) | 0.490–0.500 | 0.500–0.510 | ≈3.44 | ≈ half height — legs are half the figure |
| Fingertips | ≈0.445 | ≈0.555 | ≈3.78 | Reach mid-thigh |
| Dress front point tip | 0.445 | 0.555 | 3.78 | Triangular panel point, front center |
| Thigh-high boot/stocking top | 0.410 | 0.590 | 4.01 | Bare thigh band above it, 0.41–0.50 |
| Knee center (diamond ornament) | 0.325 | 0.675 | 4.59 | |
| Calf max | ≈0.240 | ≈0.760 | ≈5.17 | |
| Ankle joint | 0.090–0.100 | 0.900–0.910 | ≈6.16 | Raised by heel |
| Boot sole / heel bottom | 0.000 | 1.000 | 6.80* | *6.7 nominal; rounding |

## Segment lengths (fractions of H)

| Segment | Length |
|---|---|
| Head (crown → chin) | 0.147 |
| Chin → shoulder | 0.055 |
| Shoulder → waist | 0.175 |
| Waist → crotch | 0.125 |
| Torso total (shoulder → crotch) | 0.305 |
| Crotch → knee | 0.170 |
| Knee → ankle | 0.230 |
| Ankle → sole (foot + heel) | 0.095 |
| Leg total (crotch → sole) | 0.495 |
| Upper arm (shoulder → elbow) | ≈0.180 |
| Forearm (elbow → wrist) | ≈0.110 |
| Hand (wrist → fingertip) | ≈0.060 |
| Heel height (boot) | ≈0.035 |

Key reads: legs ≈ 0.50 H, torso (shoulder→crotch) only ≈ 0.31 H,
shin (knee→ankle) notably longer than thigh (crotch→knee).

## Widths — front/back view (fractions of H)

Measured on FRONT, checked on BACK; arms/scarf tail excluded unless noted.

| Feature | Width / H | In head units | Notes |
|---|---|---|---|
| Halo outer diameter | 0.165 | 1.12 | Slightly narrower than hair |
| Hair (max, bob silhouette) | 0.190 | 1.29 | Widest at cheek/jaw level, Z/H ≈0.87 |
| Face (cheek to cheek) | ≈0.100 | 0.68 | Narrow, pointed chin |
| Neck | ≈0.045 | 0.31 | Mostly under scarf |
| Shoulder joints (separation) | ≈0.160 | 1.09 | |
| Deltoids outer-to-outer | 0.200 | 1.36 | Widest torso point |
| Bust (torso only) | 0.115–0.125 | ≈0.82 | |
| Waist (torso only) | 0.105–0.115 | ≈0.75 | Very slight taper from bust |
| Hips (dress at hip level) | 0.130–0.140 | ≈0.92 | |
| Dress skirt max (incl. side panels) | ≈0.200 | 1.36 | At Z/H ≈0.45, panels flare out |
| Upper arm (each) | ≈0.035 | 0.24 | Slim |
| Forearm + glove (each) | ≈0.032 | 0.22 | |
| Hand (each) | ≈0.030 wide | 0.20 | Length ≈0.060 H |
| Thigh (each, bare band) | ≈0.050 | 0.34 | |
| Knee (each) | ≈0.043 | 0.29 | |
| Calf (each) | ≈0.047 | 0.32 | |
| Ankle (each) | ≈0.033 | 0.22 | |
| Foot (each, front view) | ≈0.040 | 0.27 | |
| Stance, outer edge to outer edge | 0.105 | 0.71 | Feet close together, parallel |
| Stance, foot-center separation | 0.067 | 0.46 | |

Torso width ratios — bust : waist : hips ≈ **1.10 : 1.00 : 1.25**;
deltoid span : waist ≈ **1.8 : 1**. Slim, lightly-built figure; the
silhouette width comes from hair, deltoids, and dress panels, not the torso.

## Depths — side view (fractions of H)

Measured on RIGHT/LEFT (near-identical; scarf tail excluded).

| Feature | Depth / H | Notes |
|---|---|---|
| Halo apparent length (front-to-back) | 0.155 | Tilted ring; thin torus, tube ≈0.006 H |
| Hair (front-to-back) | 0.160 | Bob volume, back fuller than front |
| Head/face (forehead to back of skull) | ≈0.120 | Under hair |
| Bust depth (chest front to back) | ≈0.075 | |
| Waist depth | ≈0.060 | |
| Hip depth | ≈0.075 | |
| Thigh depth | ≈0.058 | |
| Calf depth | ≈0.050 | |
| Foot length (toe to heel back) | ≈0.110 | Heeled boot, toe slightly pointed |
| Heel height | ≈0.035 | Slim stiletto/block heel |

## Pose notes for modeling

- A-pose: arms hang ~10–15° away from torso, elbows nearly straight,
  palms facing thighs. Legs straight, parallel, feet together.
- Scarf wraps neck and trails down the back-left (her left / viewer right
  in FRONT) to about Z/H ≈0.42 at the tip.
- Dress side/back panels hang to Z/H ≈0.30–0.35 at their lowest points,
  well below the front point (0.445).
- All four views are consistent in height: same crown, chin, waist, knee,
  and sole lines (±0.005 H) — safe to use as orthographic reference planes
  scaled so crown→sole spans the model's full height.
