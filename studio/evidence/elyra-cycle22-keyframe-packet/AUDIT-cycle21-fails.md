# Elyra cycle21 independent conformance audit — FAILs feeding cycle22 keyframe packet

Date: 2026-12-28. Auditor is NOT a maker of any audited set. Read-only audit;
this file is the only write. No art/git/game/workflow edits.

Audited: `studio/evidence/elyra-cycle21/` (176 composites idle/walk/attack/hurt),
`elyra-cycle21-a/` (160 idle/walk/hurt/death), `elyra-cycle21-b/` (48 attack +
portraits, portraits out of keyframe scope), `elyra-keyframe-south/` (1 south
idle keyframe). Method: previews viewed (8-dir dark, layers, grip/halo zooms,
walk/hurt/death sheets); Python/Pillow+numpy measurement of masters
(512×768) — colour-class pixel counts (purple/blue/gold-strict/red/white/skin),
connected components, bbox/band widths, mirror-pair silhouette XOR, layer
purity/emptiness, edge-luminance dark-separation, palette colour counts,
feet bottom. Colour classifiers are approximations; every FAIL below is
backed by a preview-visible defect plus a number, or by a hard numeric lock.

**Overall: FAIL** (all four sets) as a cycle22 keyframe source without fixes.
**Look/identity verdict: NOT RUN** (Neonyne/user) — nothing here substitutes
for it. Device/playtest/integration: NOT RUN. Maker validator PASSes are
real but do not cover most locks below (see §4).

Locks audited: white bob; crimson eyes; thin gold halo, transparent interior;
purple scarf + inside lining only, <15%; black dress, minimal gold, no centre
panel, black hems; bare upper arms; black gloves gold trim; thigh boots;
blue spine 8 orbs upper-back→waist, back only; no ear/chest/floating
crystals; short dual crystal daggers, glowing cracks, grip contact; true
layers incl. effects; feet 736 master / 368 cell; palette ≤128; dark
separation; diagonal pair consistency; scarf layer non-empty.

---

## 1. BLOCKING-KEYFRAME FAILs (must fix in the keyframe packet itself)

### B1. Diagonal directions are not a consistent turnaround (c21, c21b; c21a differently)
- `elyra-cycle21/idle/{se,sw,ne,nw}/elyra_idle_*_f0_512x768.png`: head-band
  width (y60–170) s=142, se=117, sw=132, ne=132, **nw=103 (−27% vs s)**;
  torso band (y240–360) s=234, se=185, sw=177, ne=202, **nw=166 (−29%)**.
  Mirror-pair silhouette XOR/union: se↔sw 24.5%, **ne↔nw 46.5%** (e↔w 3.7%
  for reference). Diagonals are squashed copies, pairs do not match.
- `elyra-cycle21-b/attack/{se,sw,ne,nw}/…f0…`: inherits it — head widths
  se=117, nw=103 vs s=142; ne↔nw mirror XOR 42.4%.
- `elyra-cycle21-a/idle/{se,sw,ne,nw}/…f0…`: widths forced equal (head 134
  all dirs) by warp, but se/sw still read as near-front and ne/nw as
  near-back (silhouette XOR vs s/n cardinal only 23.6%/28.1%; mirror pairs
  29.3%/45.7%, scarf tail does not mirror). Width-fixed ≠ diagonal-authored.
  Keyframe packet needs true diagonal keyframes, not warp/squash.

### B2. Spine core is not 8 countable orbs, upper-back→waist (all sets)
- `elyra-cycle21/idle/n/layers/elyra_idle_n_f0_core_512x768.png` and
  `elyra-cycle21-a/…` (identical core): blue = **1 connected component**,
  1,196px, bbox y180–295. Row profile never reaches 0 between segments —
  a merged blue column, orbs not countable as 8. Ends y295, ~65px above the
  waist/gold belt line (~y360): does not reach waist.
- `elyra-cycle21-b/attack/n/layers/elyra_attack_n_f0_core_512x768.png`:
  worse — core layer bbox y39–717, **48 blue components ≥20px**, 4,341px;
  only 1,710px is the spine column, the rest is blue speckle down skirt,
  legs and boots (visible in `preview_grip_zoom_dark.png` n f4). Composite
  blue n=4,137px vs c21 n=2,085px. "Back only" also fails in spirit:
  blue edge speckle is visible in e/w side views in
  `elyra-cycle21-b/preview_attack_8dir_dark.png`.
- Front/side core proper: PASS in c21/c21a (blue=0px s/se/e/w/sw idle f0);
  keyframe south blue=147px in 1–6px specks (rim), no chest core — PASS
  with speckle note. No ear units / chest crystal / floating crystals in
  any composite (1 opaque component ≥30px; visual) — PASS.

### B3. Layers are not true layers (all sets, different failure each)
- **c21** `idle/n/layers/…_scarf_…`: scarf layer 20,591px but only **62%
  purple** (s: 10,828px, 68% purple) — a black underpaint silhouette rides
  in the scarf layer; body layer still carries purple 211–301px and, on
  back dirs, **blue 621–893px** (core duplicated in body). Maker's own
  `checks.json`: body underpaint under scarf/core = 1,268,710px total.
  No `effects` layer exists at all (body/scarf/halo/core/weapon only) —
  slash arcs are baked into `weapon` (see B6).
- **c21a** `idle/{s,n}/layers/…_scarf_…`: 74–85% purple, black underpaint
  remains; **no weapon layer and no effects layer** in any state.
- **c21b** `attack/s/layers/…_scarf_…f0`: scarf layer is 100% purple but
  only a 4,146px fragment — **body layer carries 3,886px purple (s) up to
  8,482px (n)**, i.e. most of the scarf is baked into body. Halo layer
  `attack/s/layers/…_halo_…f0`: bbox 105×88 (y14–101), only **61% gold**,
  2 components — contains head/hair fragment, not a ring only (preview
  `preview_layers_dark.png` s f4 halo = broken arc + speck). `effects`
  layer = glove-outline fragments only, not effects. Core layer = B2 speckle.
- **keyframe-south** `layers/elyra_idle_s_f0_{body,scarf}_512x768.png`:
  scarf 10,521px, 82% purple; body 103,210px contains the full black
  scarf-shape underpaint (visible in `preview_layers_dark.png`); body
  purple only 45px (good), core/weapon/effects correctly empty (front idle).
  Scarf layer non-empty: PASS everywhere (full sweep; smallest is c21b
  sw f4 at 1,974px — non-empty but only a fragment, not the scarf).

### B4. Purple budget / placement
- `elyra-cycle21-a/idle/nw/elyra_idle_nw_f0_512x768.png`: purple **15.89%**
  of opaque — over the <15% lock; full-set max **16.58%**
  (`elyra-cycle21-a/walk/nw/elyra_walk_nw_f2_512x768.png`). c21 full-set
  max 14.75% (`idle/nw/…f3…`, inside, no margin). c21b max 11.61%,
  keyframe south 8.15%, c21 s 7.49% — PASS. Purple placement (scarf +
  inside lining only) visually PASS in composites; layer placement FAILs
  per B3.

### B5. Halo: thickness, placement, interior
- Interior transparent: PASS c21/c21a/keyframe (halo px inside inner
  ellipse = 0 on s/n; no disc). c21b halo layer FAILs as a layer (B3) and
  its ring reads tilted/broken in se/sw/nw attack previews.
- Thin: keyframe ring 121×33px bbox, ≈4.0px thick — best. c21 ≈4.7px.
  **c21a ≈5.3px, bbox height 45px, saturated orange** — reads as a thick
  orange ring, not thin antique gold (`preview_idle_8dir_dark.png`).
- Placement consistency: c21a halo top y=21 (s/se/sw) vs **y=45–46
  (ne/n/nw)** — 24px vertical jump between direction rows; halo sinks
  toward hair on back dirs. c21 top y13–15 all dirs — PASS.

### B6. Daggers: crystal/cracks/grip (c21 FAIL; c21b partial FAIL)
- **c21** `attack/s/layers/elyra_attack_s_f2_weapon_512x768.png`: weapon =
  4 components — 2 plain white triangular blades (white 2,300px, no facet
  or crack structure visible in `preview_grip_closeup_dark.png`), 2
  detached gold pommel discs (341–355px each), plus a **detached white
  slash arc** as part of the blade component (f2/f3 all dirs). Gloves carry
  huge gold discs (attack s gold-strict 7.14% of opaque, chest band
  2,438px) — not "minimal gold trim"; fist is a black rectangle, grip
  contact reads as disc-over-handle, not fingers wrapping grip.
- **c21b** daggers are faceted with white cracks (weapon white
  2,601px s f0, 2 components) — closer. But grip/arms FAIL visually:
  `preview_grip_zoom_dark.png` shows flat tan stick forearms, detached
  elbow discs, black oval fists, floating gold rings at wrists/elbows;
  bare-upper-arm lock is met by replacing the whole arm with unshaded
  sticks (skin px y190–330: 7,321 vs c21 4,060). Cross pose s f4 blades
  converge at crotch/centre panel. Blade length 128px master per maker —
  "short" is borderline, not failed here.

### B7. Centre panel / dress front (keyframe + all sets)
- `elyra-keyframe-south/elyra_idle_s_f0_512x768.png`: black pointed tongue
  hangs between the thighs to ~y460 — reads as a centre panel, against
  "no centre panel / no fabric tongue". Same tongue, shorter, in c21/c21a/
  c21b south (inherited base). Keyframe packet must redraw the front
  overskirt so the gap between thighs is skin/transparent, not a point.
- Gold minimal: gold-strict share keyframe 4.34%, c21 s 5.45%, c21a s
  5.93%, c21b attack s 6.38%, c21 attack s 7.14% — dress+boots+gloves+halo
  gold is not minimal in c21/c21b attack (discs/rings, B6); keyframe
  chest-band gold 1,030px incl. neck choker band (260px y150–205) — choker
  is not in the locks. Black hems: hem edges carry grey rim outline
  (light-grey px in y540–690 band: keyframe 3,028, c21 2,329) — hems read
  grey-outlined on dark, not clean black; purple inside lining itself PASS.

### B8. Face/eyes/bob (keyframe south specifically)
- `elyra-keyframe-south/elyra_idle_s_f0_512x768.png`: crimson present but
  eyes are oversized dark-red ovals (red components 189px + 170px,
  ~21px wide each) with a 190px red blush/mouth component below; eye
  midpoint x≈239 vs canvas/body centre 255 — face sits ~16px left of
  centre under a centred halo. Hair is a wide fluffy bob (white top
  5,130px) wider than c21's; skin upper-arm px only 1,287 (arms thin,
  seam-line tattoos prominent). As the south keyframe this locks in
  off-centre face + blush — fix before packet, or user verdict will be on
  the wrong face. c21/c21a eyes smaller (127–146px components), midpoint
  also off-centre (~x263) but less severe.
- White bob / bare upper arms / black gloves gold trim / thigh boots:
  present in all sets visually — PASS as presence, FAIL as drawn quality
  in c21b arms (B6) and keyframe proportions (above).

### B9. Dark separation
- c21b attack: silhouette-edge pixels with luminance <40 = **mean 42.2%,
  max 48.1%** over all 48 composites — black dress/boots merge into dark
  background (`preview_attack_8dir_dark.png`). FAIL.
- c21: mean 4.1%, max 11.0% over 176 — PASS. c21a: 0.0% over 160 but
  achieved by grey mottling over the
  whole dress (dress no longer reads black; `preview_walk_8dir_dark.png`)
  — separation PASS, black-dress lock FAIL in spirit. Keyframe: rim
  outline present, separation PASS visually, at cost of grey hems (B7).

---

## 2. LATER-ANIMATION FAILs (do not block keyframes; block animation sign-off)

- **Walk** (c21, c21a): legs barely scissor in s/se/sw/ne/n/nw previews;
  both feet planted at 736 in sampled frames, glide risk. c21a e/w stride
  is a warp split of one boot. Sequence/no-duplicate checks pass per maker;
  gait readability FAIL.
- **Attack acting** (c21): torso/upper arms do not re-pose; only forearms
  + weapon move, slash arc detached (B6). c21b arms re-pose but as sticks
  (B6); front strike reads downward thrust.
- **Hurt** (c21): silver chassis slab protrudes like a shield on e/ne/n/nw
  (`preview_hurt_8dir_dark.png`), sits centre-front on s — not an integrated
  left-side reveal. c21a hurt subtler; acting is lean-warp only.
- **Death** (c21a): f1 sampled still standing in all dirs; maker admits
  kneel compressed, prone = rigid rotation. Halo drop/tilt present.
- **Idle**: c21/c21a 4 distinct frames, no duplicates (maker checks;
  consistent with previews) — PASS as sequence; breathing is warp/bob.
- **Halo float / scarf sway** revealing underpaint: guaranteed by B3 —
  any layer offset exposes black scarf-shape in body (keyframe/c21/c21a)
  or leaves scarf behind in body (c21b).

## 3. PASSes (measured, keep)

- Feet bottom = 736 master on **all** composites (c21 176/176, c21a
  160/160, c21b 48/48, keyframe). Cell bottom 368: c21a 160/160, c21b
  48/48 — PASS; **c21 cell FAIL: 11/176 cells bottom at 367**, 165 at 368.
  Palette per-frame max colours: c21 117 master/120 cell, c21a 117/116,
  c21b 60/115, keyframe 117 — all ≤128 PASS. Semi-transparent px = 0,
  duplicate composites = 0 in all three sets. Scarf layer never empty
  (min px: c21 5,575, c21a 2,046 death, c21b 1,974 — fragment, B3).
  Front/side blue non-attack max: c21 496px (`hurt/e/…f0…`, hurt seam —
  side core visibility, later-animation), c21a 58px hurt seam.
- Halo interior transparent (c21/c21a/keyframe); no ear/chest/floating
  crystals; front/side blue core = 0 (c21/c21a); purple <15% except B4;
  scarf layer never empty; white bob, crimson eyes, bare upper arms,
  black gloves, thigh boots present in composites.

## 4. Why maker PASS ≠ conformance

Validator/checks in each folder PASS, but they do not test: diagonal pair
consistency, orb countability/extent, layer purity (underpaint/fragment),
dagger crack/grip quality, centre panel, face centring, or dark-edge
fraction for c21b. c21a's own width criteria pass by warp while diagonals
remain cardinal copies. Treat validator PASS as format/palette/feet only.

## 5. Cycle22 keyframe packet — minimum fix list (from FAILs above)

1. True diagonal keyframes (se/sw/ne/nw) with matched pairs; no squash/warp.
2. Spine: 8 separated orbs, upper-back→waist, back only, zero speckle
   elsewhere; core layer = orbs only, body carries no blue.
3. True layers: scarf layer = whole scarf+lining, body = no scarf shape/
   purple/blue underpaint; halo layer = ring only; effects layer exists
   and holds effects (not gloves); weapon = daggers only, no arcs/discs.
4. Purple ≤~12% in every direction (margin under 15%), incl. nw.
5. One thin antique-gold halo spec (keyframe-south ring is closest:
   121×33, ~4px), same top-y all dirs, transparent interior.
6. Daggers: short faceted crystal, glowing cracks, fingers wrapping grip,
   no gold discs/rings, no crotch cross.
7. No centre tongue; black hems without grey outline; gold minimal, no choker.
8. Face centred under halo, crimson eyes at c21 scale, no blush slab.
9. Dark separation by rim only, dress stays black (not c21a grey mottle,
   not c21b merge).

**Verdicts: conformance FAIL (all four sets, blocking items §1);
look/identity NOT RUN (user); device/integration NOT RUN.**
