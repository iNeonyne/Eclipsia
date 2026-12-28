# 128 — HD-2D Fit Integration Proof (Sprite-in-Town)

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: sprite-in-town fit proof — integrated capture set, scale/anchor/lighting/sorting/palette conformance, pass-criteria proposal, Neonyne verdict packet. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 128 maker; unblock = body evidence.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D26 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

**Latest locks (2026-12-28, LEDGER D24–D28; BOUNDARIES PB-D1–PB-D15):** blue/navy allowed; Elyra — **no ear units, no chest/side core, blue segmented spine core back upper-back→waist (8 orbs as drawn), purple scarf + inside lining (<15%), gloves kept, 0 floating idle crystals, Dual short pure-crystal daggers separate combat layer, Sword/Scythe paused**; **512×768 master → 256×384 cell, masters never resident**; **D27 no hard RAM cap (~512 MiB sprite / ~1.5–2 GB game guides, 12 GB class first)**; **residency adoption EXECUTED cycle 18, audit FAIL/G6 NOT PASS** (CURRENT); **D28 no borders/open soft gating**; Elyra merged candidate validator PASS, look NOT RUN/not final. Gates below stay NOT RUN until evidence runs.

## 0. Verdict

121 proves a sprite is a valid cast member; 04 proves town and cast
*should* cohere (EF1–EF9, SL1–SL8); 54 proves a texture was painted
correctly; 06 proves the town layout reads; 43 proves roofs reveal.
None of them owns the **integrated proof**: Elyra (plus NPC/enemy)
actually standing, walking, occluded, lit and sorted inside Briarford,
captured reproducibly, measured against thresholds, and put to
Neonyne as one verdict packet. That proof — and only that proof — is
this file. It creates no new scale, palette, lighting or sorting rule;
it forces the existing owners' numbers to agree in one frame, and
exposes where they do not (§2 is the live example).

**Fit is a property of a frame, not of an asset.** A validator-PASS
sprite can still float, tower over doors, glow in shade, sort through
a roof, or vanish against a pale plaza. Every claim in this file is
therefore tied to a named capture (§8) at phone size, in motion where
motion is the failure mode. Editor close-ups, Blender previews and
isolated sprite sheets are inputs, never fit evidence.

Labels: [Lock] = BOUNDARIES PB-D; [Owner] = another playbook's rule,
pointed to, not restated as this file's; [Proposal] = this file's
threshold/method, unproven until the gates run; [Derived] = arithmetic
from locked numbers, checkable by hand.

## 1. Ownership boundaries

| Question | Owner | This file may only |
|---|---|---|
| 512×768 master → cell 256×384, pivot (128,368), directions, states, dual-dagger layer (no floating crystals), validator | 121 | Consume validated sprites; cite validator output |
| Density ratio, value/saturation/edge/scale bands (EF1–EF9), sprite lighting maps + clamped response (SL1–SL8) | 04 | Measure captures against EF/SL thresholds |
| Paint craft, clusters, trim/atlas sharing, flat-albedo discipline | 54 | Reject a capture whose town side breaks 54; route the fix back |
| Town layout, districts, occlusion-by-design, south-edge rule | 06 | Choose proof locations from real Briarford nodes |
| Roof/wall occlusion, interiors, reveal state machine (systems A/B/C) | 43 | Capture sprite behaviour across 43's states |
| HD-2D presentation mechanics, depth/sorting engine contract | 01 (§11/§12) | Verify behaviour in frame; never re-spec the mechanism |
| Lighting rig, presets, shadow rig | 24 | Capture under named presets; report mismatch |
| Palette/colour law | 30 + latest locks (normal palette, blue allowed) | Check reserved-colour read in frame; PB-D2/PB-D4 identity wording flagged |
| Renderer cost, draw calls, device budgets | 52 / BOUNDARIES | Record worst-view counts; budgets stay pointers |
| **Integrated fit proof: capture set, measurement method, pass proposal, verdict packet** | **128** | — |

Tie-break: if a capture fails, the fix belongs to the owner of the
failing number, not to whoever ran the proof. 128 records FAIL +
owner + cheapest-first fix order (§9); it never quietly retunes a
sprite, a texture or a preset inside the proof scene to make the
capture pass. A proof scene that diverges from production settings
proves nothing.

## 2. The scale decision the proof must force [Derived + Proposal]

Two owner statements cannot both be placed literally:

- 121 §1: cell height in world = 384/128 = **3.0 m**, body
  (300–364 px) ≈ **2.34–2.84 m** at 128 px/m.
- 04 EF6: lock character height **H = 1.7–1.8 m** first, derive the
  town from H (door 1.15–1.35H, ceiling 1.4–1.8H, step 0.08–0.12H…);
  EF1 cast:town authored-density ratio **1.25–1.75:1, upper proposal bound 2:1**,
  which only holds if the body is *drawn finer than town density*,
  i.e. body px ÷ H ≈ 167–214 px/m against town 128 px/m.

Placing the quad at 3.0 m makes Elyra a ~2.6 m figure against
H-derived doors; placing her at H makes one art pixel smaller than
one town texel. Both are coherent games; mixing them (H-sized doors,
3.0 m sprite) is the oversized-Elyra scale drift 04 already diagnosed
in the Briarford proof capture. **The proof must present this as an
explicit Neonyne/coordinator decision, not bury it in a quad scale
someone typed once:**

| Route | Quad height | Body in world | Art density | Consequence |
|---|---|---|---|---|
| **A. H-anchored [Proposal, recommended]** | H × 384 ÷ body_px (≈1.9–2.2 m, §3) | H = 1.7–1.8 m | 167–214 px/m, ratio 1.3–1.7:1 (inside EF1) | Town derived from H stands; sprite minifies on screen (§3) — cluster/selout discipline (04/120) carries the read |
| B. Cell-at-128 (dollhouse) | 3.0 m exactly | 2.34–2.84 m | 128 px/m, ratio 1:1 (below EF1 band) | Whole town rescales to the sprite: doors ≈2.9–3.7 m, storey, stalls, well, collision capsule, dash/telegraph radii all re-derived; EF1/EF6 rewritten by 04/coordinator |
| C. Ortho change only | either | either | unchanged ratio | **Not a scale fix** [Owner: 04 EF1] — magnifies both sides together; only changes screen share (§3) |

Until Neonyne/coordinator rules, every capture in the packet states
its route, H, body_px and quad height in the manifest (§8.3). A
capture without those four numbers is not evidence. If route B wins,
121 §1 stands as written and 04 EF1/EF6 are the defect to fix; if
route A wins, 121 §1's world-height sentence is the defect. 128 does
not edit either file — it delivers the captures that make the ruling
informed, and flags the losing sentence for its owner.

## 3. Scale maths — 256×384 vs 128 px/m [Derived]

Worked example, route A, body = 332 px (mid-band), H = 1.75 m:

```text
quad height   = 1.75 × 384/332        = 2.024 m
quad width    = 2.024 × 256/384       = 1.349 m
art density   = 332 / 1.75            = 190 px/m   (ratio vs town 128 = 1.48:1 ✓ EF1)
1 art px      = 1.75/332              = 5.3 mm of world
1 town texel  = 1/128                 = 7.8 mm of world
```

Sensitivity across the 121 body band (route A):

| Body px | H = 1.7 m → quad | H = 1.75 m → quad | H = 1.8 m → quad | Art density @1.75 |
|---:|---:|---:|---:|---:|
| 300 | 2.176 m | 2.240 m | 2.304 m | 171 px/m (1.34:1) |
| 332 | 1.966 m | 2.024 m | 2.082 m | 190 px/m (1.48:1) |
| 364 | 1.793 m | 1.846 m | 1.899 m | 208 px/m (1.63:1) |

Rules the proof enforces:

1. **Scale is set once per character from (H, body_px), never per
   frame.** Per-frame bounding-box normalisation is foot-slide/bob
   [Owner: 121 §1]. All directions/states of a character share quad
   size, pivot and baseline; a shorter NPC is drawn shorter *inside*
   the same cell/quad family [Owner: 121 §8], not given a smaller
   quad, unless its H genuinely differs and the manifest says so.
2. **Screen share is pitch-foreshortened.** Locked camera: ortho
   ~9 m, yaw 45°, pitch −35.264° [Lock PB-D7]. A Y-billboard sprite
   (upright, yaw-facing only [Owner: 121 §1]) has its vertical axis
   projected by cos(35.264°) = 0.816. Elyra at H = 1.75 m therefore
   occupies 1.75 × 0.816 / 9 = **15.9% of screen height**, not
   19.4% — doors and walls foreshorten identically, so relative
   scale is honest, but any "18–22% of screen" expectation (04 size
   discussion) must be judged against the foreshortened number or
   met by ortho/lean-back A/B, never by silently stretching the
   quad vertically. Vertical stretch ≠ scale: it breaks head ratio,
   door clearance read and dagger-reach geometry. Lean-back 10–15° is
   an 04 EF8 A/B variant; if used, it is a named variant in every
   capture, with feet-anchor re-verified (§4), because leaning moves
   the head's ground projection.
3. **Minification is expected and must be proven survivable.** At
   1080 px render height and ortho 9 m: 120 screen px/m; one town
   texel ≈ 0.94 screen px, one Elyra art px ≈ 0.63 screen px
   (worked example). The sprite is always downsampled at gameplay
   zoom. Consequences the capture set must show, not assume:
   selout survives (EF5: 2–3 authored px ≈ 1.3–1.9 screen px),
   face/eye read survives, 1-px detail does not carry identity,
   alpha edge does not fringe or erode under mipmaps (04 sampling,
   120 §8), and diagonal movement does not shimmer/crawl. Judging
   fit zoomed-in in an editor inverts every one of these.
4. **H-ratio line-up is the scale capture** [Owner: 04 EF6, PX3/PX8]:
   Elyra, named NPC, background NPC, standard enemy beside door,
   stall counter, well rim, fence, lamp, tree — one frame, true
   scale, greyscale + colour + phone thumbnail. Halo clears door
   top by ≈0.15–0.35H visually; nobody's head intersects a lintel
   they are meant to walk under; enemy mass reads against Elyra
   without either looking pasted at a different scale family.

## 4. Feet anchor and grounding in frame

Contract [Owner: 121 §1]: pivot (128, 368) sits on the ground point;
sole line y = 368 ±4 px; feet centre x = 128 ±16 px design target.
Integration checks this file adds:

- **Quad placement from pivot, not from quad centre.** Centre height
  above ground = (368−192)/384 × quad height = 0.458 × quad height
  (≈0.93 m in the worked example). The 16 px below the sole line is
  ≈0.08 m of transparent quad *below* ground: it must not clip into
  ground geometry, z-fight a plaza disc, or get depth-rejected so
  cloak hem/boots shear at the contact line. Capture on flat plaza,
  on a step edge, and on a slope/terrace riser (06 verticality):
  sole contact must read on the surface she stands on, every time.
- **No float, no sink, in motion.** Walk cycle foot-contact frames,
  direction turns, dash start/stop, stairs up/down: contact shadow
  stays glued to the pivot, head height variance stays within the
  121/120 registration band, and the sprite never bobs relative to
  its own shadow. A still frame cannot pass this; §8 requires the
  moving capture.
- **Contact ellipse always, cast shadow agreeing** [Owner: 04 EF7]:
  ellipse width 1.1–1.4× foot span, iso height 0.28–0.38× width
  (ground-plane foreshortening at −35.264° is sin = 0.577 along the
  camera ground axis — an ellipse drawn as a screen circle is
  wrong), core ΔL* 18–30, no gap >1 screen px under the sole,
  tinted to scene shadow hue, never baked into the sprite [Owner:
  121 §1]. Alpha-scissor cast shadow must agree in direction/length
  with building shadows in the same frame; blob-only, cast-only and
  blob+cast are named A/B variants, with blob+cast the EF7 default.
- **Grounding survives the ground**: pale plaza, dark street, grass/
  orchard, interior floor, RED telegraph under feet (§6). If she
  grounds on plaza but floats on grass, the ellipse value/hue is
  tuned to one surface — FAIL, fix is preset/ellipse (24/04), not a
  per-location sprite tweak.

## 5. Lighting and shadow match

The flat/pasted failure is primarily a lighting failure [Owner: 04
diagnosis]. Proof conditions, all under named per-area presets
[Owner: 04 EF8/SL presets, 24 rig]:

1. **Shared key direction.** Painted key (top, slightly camera-side,
   identical in every direction [Owner: 121 §2]) matches town sun
   within ≈15° in screen terms (EF8). Capture Elyra beside a house
   corner at Briarford day: her lit side, the wall's lit side and
   both cast shadows tell one sun story. Mirrored directions must
   not move the highlight (121 §2) — the turn capture (§8) is where
   this is caught.
2. **Clamped response, not unlit, not double-shaded.** She receives
   zone tint/ambient and building shadow, with the EF8/SL readability
   floor: never full daylight in shade, never silhouette-black.
   Variants unshaded / shaded-flat / full clamped stack are captured
   as labelled controls [Owner: 04 SL gates]; unshaded and
   shaded-flat are failure controls, never ship candidates.
3. **Shadow reception and casting both ways.** Building shadow falls
   *on* her (shaded street, roof shadow edge crossing her body);
   her shadow falls on ground/wall and agrees with props'. Interior:
   no directional key — lamp point light + blob carry her, preset
   lerps across the doorway without a snap (43 §9 lighting blend,
   04 doorway A/B). Dusk/night street: lamp pools model her; emissive
   accents (red eyes/gems, blue segmented spine core (back, 8 orbs as drawn) in back views only — no chest core/ear units — short dual crystal daggers in combat, 0 floating crystals in idle)
   read without blooming over the town or whitening a telegraph.
4. **Town side holds its half.** Albedo flat, light in engine, weak
   directionless AO only [Owner: 54 §0/§8]; a capture where the town
   looks baked-lit and Elyra looks engine-lit (or vice versa) fails
   even if each looks fine alone. Rotate-the-asset / day→night test
   (54 §8.2) applies to the *pair*: both must survive the same
   state change.

## 6. Sorting, roofs and telegraphs in frame

Rules [Owner: 121 §6, 01 §12, 43 systems A/B/C]; proof is the
occlusion matrix captured with sprites, not greybox capsules:

| Case | Must read |
|---|---|
| Elyra walks behind house / tree / stall (43 A) | Occluder dither-fades or X-ray net keeps her locatable; never fully lost; fade restores with hysteresis, no strobe on slow roof-edge pan |
| Elyra walks in front of house | Feet occlude wall base correctly by depth; no halo of background around selout |
| Elyra enters hero interior (43 B) | Roof + camera-side walls cut to stubs; she renders above floor, below remaining roof edge; neighbours keep roofs; interior NPC + Elyra sort by feet key inside the room |
| Two cast cross (NPC/NPC, Elyra/enemy) | Sort flips at feet-key crossing, not at sprite-centre/head crossing; no pop through each other; dagger front/behind classes flip only where 121 §5 says |
| Enemy behind house, telegraph live | Telegraph visible or enemy does not attack from full occlusion (43 §5 policy); RED shape+colour [Lock PB-D5] never buried under roof fade, shadow blob or fog |
| Telegraph under Elyra's feet | Ground-plane telegraph draws after ground+shadow, before cast bodies [Owner: 121 §6]; ellipse must not hide its edge; floating combat text never covers the edge |
| Weapon around body, all 8 directions | Idle: 0 floating crystals; combat: short dual crystal daggers countable, depth classes correct, never baked, never purple; spine core back only [latest lock; PB-D2 flagged] |
| Dash through doorway / stand in doorway 10 s | Exactly one reveal state, no flicker, sorting stable mid-fade (43 I2/I3 cases, sprite edition) |

Alpha-scissor bodies are what make depth resolve most of this
[Owner: 121 §6]; blended layers (glow, veil, sanctuary light) sort
after scissor cast in the same depth band and must never white-out
a RED telegraph. Any capture needing manual render-order nudges per
location is a sorting-contract defect for 01/121, recorded as FAIL
here, not patched in the proof scene.

## 7. Palette and contrast vs town

Thresholds [Owner: 04 EF3–EF5, 30 colour law, PB-D4/PB-D5]; this
file owns measuring them on the integrated frame:

- **Value:** town ordinary surfaces hold the mid band (5th–95th
  percentile L* ≈25–70, <2% extremes); black cloak separates against
  local L* ≈38–60, white hair/dagger crystal against ≤65; ≥70% of her
  perimeter ΔL* ≥15 vs adjacent background, median ≥18 (EF3).
  Measured per background in §8, not averaged across the town — she
  must separate at the pale plaza *and* the dark wall, which pull in
  opposite directions.
- **Saturation:** town median 15–35%, 90th ≤55%; her red/purple/
  dagger-crystal accents 55–85% on <15% of her area; reserved red/vivid
  purple <1–2% of town frame (EF4). **Normal palette, blue/navy
  allowed**; her blue segmented spine core (back, 8 orbs as drawn) (back views only) is a small
  blue accent, front views have no chest-core focal point, town blue
  must not compete with her identity read. Same hue-shift direction cast+town:
  shadows cool/plum, highlights warm.
- **Edge:** her selout (2–3 authored px, material-darkened, lit side
  lighter) vs town's no-uniform-outline edge language (bevel + AO +
  painted edge light, ΔL* ≈8–15, about half her step) (EF5). Actors
  outlined, scenery not — if a fence reads as outlined as Elyra, or
  Elyra reads as unoutlined as the fence, FAIL.
- **Medium match:** painted town route (04 route A, recommended) —
  town clusters larger and quieter than hers (EF2: her edge density
  1.5–2.5× immediate background; ≥60–70% of façade/ground quiet;
  play-lane ground quieter than borders). 54 cluster craft is the
  making side; the capture is where uniform-detail façades, flat
  pale discs and saturated flat green (04's diagnosed Briarford
  failures) are caught competing with her.
- **Colour-law read in frame:** white = Elyra/sanctuary/dagger crystal,
  purple = corruption + her **scarf + inside lining (<15%)** (never in Briarford plaza),
  red = danger/telegraph/eyes/gems + small heraldic cross on
  #14101C, blue segmented spine core (back only, 8 orbs as drawn) hers alone as a glow;
  no ear units, gloves kept, no borders in capture/presentation. A town asset borrowing
  any of these at her saturation is a 30/54 defect surfaced here.

Measurement method [Proposal]: scripted percentile/perimeter
sampling on the actual captures (Python+Pillow / ImageMagick; tool
status BOUNDARIES), script + inputs + outputs in the evidence pack,
independently code-QC'd before its numbers gate anything (PB-D14:
makers never self-QC code/proof claims). Greyscale + 50%/25% shrink
+ silhouette versions of every key capture accompany the numbers —
a metric PASS that fails the thumbnail is a FAIL with a wrong metric,
recorded as such.

## 8. Capture set — the proof itself

### 8.1 Conditions (every capture)

Real Blazium renderer, `gl_compatibility` only [Lock PB-D6], locked
camera (ortho ~9 m, yaw 45°, pitch −35.264°), phone aspect, gameplay
zoom. No DOF/tilt-shift/vignette rescue in gameplay captures [Owner:
04 reject list]. Each capture labelled editor/Xvfb vs device —
**editor/Xvfb is never device proof**; device leg is §10 HF8,
NOT RUN until run on hardware. Fixed poses are reproducible:
position, facing, state/frame, preset, build hash recorded so the
same frame can be re-shot after a fix (112 golden-capture discipline
applies to re-baselining).

### 8.2 The set [Proposal]

Locations from 06 Briarford nodes; backgrounds chosen to pull value/
saturation in opposite directions:

| # | Capture | Proves |
|---|---|---|
| C1 | Line-up: Elyra/NPCs/enemy vs door/stall/well/fence/lamp/tree, plaza | Scale route, H ratios, one scale family (§3) |
| C2 | Elyra idle+walk, 8 directions, pale plaza, day | Pivot/baseline, mirror highlight, selout vs pale ground, idle 0 floating crystals, spine core back only |
| C3 | Same pose set against dark wall/roof + shaded street | Cloak separation, shadow reception, floor term (§5/§7) |
| C4 | Busy market: Elyra + ≥4 NPCs + stalls/banners crossing | Sorting flips, anti-clone read, detail hierarchy, overdraw worst view |
| C5 | Behind-house / behind-tree / behind-stall walk (video) | 43 system A with sprite; locatable at all times |
| C6 | Hero interior enter → inside with NPC → exit (video) | 43 system B, doorway preset lerp, interior sorting/lighting |
| C7 | Combat pocket: Elyra + enemies + live RED telegraphs, day and dusk | Telegraph priority, enemy scale/value vs ground, glow not whitening telegraph |
| C8 | Diagonal pan + street traversal at 4.5 m/s (video) | Shimmer/crawl, foot contact in motion, direction-sector pops, hysteresis |
| C9 | Dusk + night street, lamp pools | Preset response, emissive discipline, night value separation |
| C10 | Orchard/green + east-edge approach (no corruption in plaza) | Grounding on grass, saturation competition, danger-language gradient |
| C11 | Controls, same frame as C2/C3: unshaded / shaded-flat / no-blob / wrong-scale (3.0 m quad if route A, H quad if route B) | Labelled failure controls — packet must show what FAIL looks like, blind-scored with the real variants |
| C12 | Greyscale + 50% + 25% + silhouette derivatives of C1–C4, C7 | Value read, thumbnail ID, first/second read after active threat |

### 8.3 Evidence manifest (per packet)

Build hash; sprite set IDs + `sprite_validator.py` output (121 §9);
scale route + H + body_px + quad dims per character; camera/ortho;
preset names/versions; town asset/sheet versions (54 manifest);
capture list with pose/facing/state; measurement script + raw
outputs; blind-score sheets; device/editor label per capture;
known-defect list with owners. Missing manifest field = capture is
illustration, not evidence.

## 9. Failure diagnosis — cheapest fix first

Order [Owner: 04 fix order]: light/grade → palette/value →
density/detail → geometry. Never remodel first.

| Symptom in frame | Likely cause | Owner / fix |
|---|---|---|
| Floats / pasted, stills fine | No/weak contact ellipse, shadow disagreement | 04 EF7 / 24 — grounding before any repaint |
| Glows in shade, ignores building shadow | Unshaded or floor too high | 04 SL presets / 24 — clamp, don't darken albedo |
| Muddy, double-dark in shadow | Painted shading × engine shadow, floor too low | 04 SL — normal depth/floor clamp; de-lit albedo is a Neonyne decision, not a silent repaint |
| Towers over doors / dollhouse town | Route A/B mixing (§2) | Coordinator ruling, then 121 or 04 sentence fix |
| Vanishes on pale plaza, fine on dark wall (or reverse) | Town outside EF3 mid band locally | 54/30 repaint of that surface family, not her outline |
| Town competes: busy façades, flat saturated green | EF2 detail/saturation hierarchy broken | 54 clusters/quiet fields; 06 dressing density |
| Shimmer/crawl in pan, stills crisp | Minification + 1-px detail, mip/alpha erosion | 04 sampling/cluster, 120 cleanup; check render-height assumption |
| Sorts through roof / pops at crossing | Centre-key sorting, blended body, fade-group error | 01/121 sorting contract, 43 groups — never per-location nudges |
| Telegraph hidden by blob/roof/glow | Draw-order or policy breach | 121 §6 order, 43 §5 policy — gameplay-information FAIL, blocks |
| Mirrored direction highlight jumps | Mirror without overlay/repaint | 121 §2 mechanism, 120 asymmetry log |

## 10. Gates and pass-criteria proposal — all NOT RUN

Gate prefix `HF` (HD-2D fit), unique to this file; cite qualified
(`128 HF1`). Status 2026-12-28: **NOT RUN**; owner = 128 maker;
checker = independent code QC for measurement/proof claims, Neonyne
look verdict for art (PB-D14 — no independent art-QC gate). A gate
passes only on §8 evidence; thresholds below are [Proposal] until
Neonyne/coordinator ratifies them, borrowing owner numbers where
they exist rather than inventing parallel ones.

- **HF1 Scale ruling + line-up.** Route A/B/C decided and recorded
  (§2); C1 line-up at true scale; H ratios inside EF6 bands; feet
  pivot variance ≤2 px across cast (04 PX8); losing owner sentence
  flagged for correction. PASS: ruling recorded + C1 metrics met.
- **HF2 Anchor + grounding.** C2/C8/C10: sole contact no float/sink
  in stills and motion, ellipse inside EF7 bands on ≥3 ground
  types, cast/blob shadow direction agrees with buildings.
  PASS: 0 float/sink frames in C8; ellipse metrics in band.
- **HF3 Lighting match.** C2/C3/C6/C9 + C11 controls: shared key
  ≈15°, shadow reception with floor (never daylight-in-shade, never
  silhouette-black), doorway lerp without snap, blind "pasted vs
  belongs" ≥4/5 and ≥+1 over shaded-flat control (04 SL1 method).
- **HF4 Sorting/roofs/telegraphs.** §6 matrix captured complete
  (C4–C7): 0 lost-Elyra frames, 0 telegraph-hidden frames, sort
  flips at feet key, doorway stand/dash stable. Any
  gameplay-information occlusion = FAIL regardless of other scores.
- **HF5 Palette/contrast.** §7 metrics measured on C1–C4/C7/C9/C10:
  EF3 perimeter/value, EF4 saturation, EF5 edge asymmetry met per
  background (not averaged); greyscale/thumbnail/silhouette pass
  (C12); colour-law read clean incl. normal palette/blue allowed, purple scarf + inside lining (<15%), spine core back only, dual daggers white-family, no floating crystals.
- **HF6 Motion integrity.** C5/C6/C8 video: 8/8 directions, 0 sector
  pops in 360° turn, 0 shimmer/crawl edges in 10 s diagonal pan at
  phone size (04 PX2 bar), mirror asymmetry log signed (121 §2).
- **HF7 Worst-view cost recorded.** C4/C7 profiler capture: draw
  calls vs BOUNDARIES tiers (pointer, not restated), cast overdraw
  vs 121 §7 proposal, atlas residency (**adoption EXECUTED cycle 18**) vs 41
  budgets; 12 GB optimize target/no hard cap (124) is recorded, not
  a fit hard-fail. PASS =
  recorded and inside owner budgets, or FAIL routed to 52/41 —
  fit that only works over budget is not fit.
- **HF8 Device.** Full set re-shot or spot-verified on POCO-class
  Android hardware, `gl_compatibility`, sustained frame/thermal per
  08/52 protocol (p95 ≤16.7 ms, BOUNDARIES). **NOT RUN** — no device
  evidence exists at writing; editor/Xvfb captures explicitly do
  not satisfy HF8, and HF1–HF7 PASSes remain provisional until it
  runs. Owner: 128 maker + 08 method; unblock: hardware session.

Dependent claims stay blocked while gates are NOT RUN: no "HD-2D
fit proven", no cast-production scale lock, no town-kit mass
production justified by fit, until HF1 + HF3 + HF5 pass and Neonyne
rules (§11). Elyra direction approved / fix cast art authorized do not pass HF gates. Aging/escalation per BOUNDARIES tie-break rule 7.

## 11. Neonyne verdict packet

One packet, not a drip of screenshots. Contents: C1–C12 (phone-size
first, zoomed crops second), control variants labelled *after*
blind scoring, §7 metrics one page, manifest (§8.3), defect list
with owners and cheapest-first fix order. Questions put explicitly:

1. **Scale route** (§2): A H-anchored (recommended), B cell-at-128
   dollhouse rescale, or C ortho change — knowing C alone fixes
   nothing about ratio?
2. **Belonging:** does she belong in Briarford in every background,
   or only some — and is the failing background a town fix or a
   sprite fix in Neonyne's judgement?
3. **Identity at gameplay size:** face, halo, gloves kept, no ear
   units, no chest core, blue segmented spine core (back only, 8 orbs as drawn), purple scarf + inside lining (<15%), no floating crystals, short dual crystal
   daggers — what reads, what is lost to minification,
   what must be redrawn bigger rather than tuned?
4. **Town medium:** painted-town route A confirmed against her, or
   does the packet argue for literal pixel town (04 route B)?

Verdict recorded verbatim with date, packet ID and build hash.
Metrics PASS + Neonyne FAIL = FAIL (look is hers, PB-D14).
Neonyne PASS + metric FAIL = defect recorded against the metric or
the asset, coordinator decides which — never silently waived.
Re-proof after fixes re-shoots the same poses (§8.1) and diffs
against this packet; a new packet supersedes, never edits, the old.

## 12. Anti-patterns

- Proving fit from a sprite sheet, Blender preview or editor zoom.
- Tuning the proof scene away from production presets/scales to pass.
- Stretching the quad vertically to hit a screen-share number.
- Per-frame/per-location scale, outline or brightness nudges.
- Averaging contrast metrics across backgrounds to hide a local fail.
- Controls omitted, so "better" has no visible failure baseline.
- Device claims from editor/Xvfb; thermal/FPS vibes without 08/52.
- Fixing a town value problem by thickening her outline (or reverse).
- Treating validator PASS (121) or texture PASS (54) as fit PASS.
- Asking Neonyne to verdict unlabelled screenshots without route,
  H, preset and build hash.

## 13. Checklist (copy into ticket)

- [ ] Inputs frozen: validated sprites (121 output attached), town
      sheet/palette versions, presets, build hash
- [ ] Scale route + H + body_px + quad dims recorded per character
- [ ] C1–C12 captured at phone size, locked camera, named presets
- [ ] Controls (C11) captured and blind-scored with real variants
- [ ] §7 metrics scripted, independently code-QC'd, raw outputs kept
- [ ] §6 sorting/roof/telegraph matrix complete, 0 info-occlusions
- [ ] Motion captures reviewed frame-stepped (contact, pops, shimmer)
- [ ] Worst-view cost recorded vs BOUNDARIES/41/121 pointers
- [ ] Device leg run or explicitly NOT RUN (HF8) — never implied
- [ ] Verdict packet assembled; Neonyne questions §11 put verbatim
- [ ] Defects routed to owners with cheapest-first fix order (§9)
- [ ] BOUNDARIES ownership/counts + ROUTER/finder sync requested from
      coordinator (this file alone does not sync the index)

## 14. Sources

Internal owners (read for this file): `121-hd2d-sprite-cast-contract.md`
(cell/pivot/directions/sorting/validator), `04-pixel-textures-3d.md`
(EF1–EF9 cohesion, SL1–SL8 lighting maps, PX gates, sampling/screen
maths), `54-hand-painted-pixel-texture-production.md` (paint craft,
flat albedo, cluster/trim discipline), `06-level-town-design.md`
(Briarford nodes, occlusion-by-design, metrics),
`43-interiors-roof-occlusion-transitions.md` (systems A/B/C, reveal
states, I-gates), `BOUNDARIES.md` (PB-D1–PB-D15, header spec, budgets/tool-status
pointers). External HD-2D evidence (flat-sheet problem, sprite
lighting/shadow integration, per-map presets) is sourced in 04's
Sources and not re-cited here.
