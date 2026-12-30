# Independent re-QC — Lane 3 props + Lane 4 people, after fix (2026-12-30)

**Candidate only. Strictly-final art 0. Gate 1A 0/18. Chapter 1 NOT READY.
User look verdict NOT RUN (final over QC; Elyra keyframe NOT locked).
Device/FPS/touch/engine integration NOT RUN. No commit/push/spend by re-QC.
This file is the only file written by re-QC.**

Method: visual inspection of lane3 `proof_day/night_1280x720.png` +
`proof_occlusion.png`; lane4 `proof_insitu_day/night`, `proof_numbered`,
`proof_occlusion_1280x720`, `sheet_elyra/cast/townsfolk`, walk frames
day f000/f005 (SE 1/6, 6/6) and f012/f017 (E 1/6, 6/6), Elyra idle 8-dir at 4x;
both READMEs (incl. fix-pass sections) vs `qc/QC-lane3-4.md` blockers;
`anchors.json` both lanes checked numerically (38 lane3 entries; lane4
14-person collision table); lane4 `manifest.json` (200 entries, 196 usable,
4 REJECTED flagged, max 19 colours among usable — verified).
Pass bar: overall ≥75/100 **and** style-fit ≥75; style-fit failure or an
unresolved design-lock failure is a blocker regardless of average.
Prior scores not inherited.

## Verdicts

| Lane | Was (QC) | Overall | Style-fit | Verdict |
|---|---|---:|---:|---|
| 3 props/veg (38 sprites, 10 roles) | 74 / 77 FAIL | **78/100** | **77/100** | **PASS** (candidate; moves on to user verdict/integration) |
| 4 people (17 role groups) | 68 / 71 FAIL | **73/100** | **76/100** | **FAIL** (narrow; Elyra locks still not met — do not lock keyframe) |

Lane 3's blockers were mostly data, and the data is now right; its art was
already at bar. Lane 4 fixed walk, missing cells, palette and collision, and
its style now fits — but the hero still does not meet her own design locks,
and Elyra is on screen constantly, so the lane cannot pass on cast strength.

---

## Lane 3 — Props/Veg: 78/100 PASS (style-fit 77)

Subscores: Cainos style/palette 77 · iso perspective 75 · scale vs 48px Elyra
79 · anchors/collision/Y-sort 84 · occlusion spec/proof 72 · day/night 74 ·
coverage 80.

### Prior blockers — disposition

1. **Anchor/collision inconsistency — FIXED.** One convention now stated and
   held in the data: anchor = footprint south corner, collision diamond south
   vertex at (0,0), nothing (materially) south of anchor. Verified across all
   38 entries. Two nits: fence strips reach +2/+3px south of anchor (trivial),
   and `crystal_blue_mushroom` collision rx=17 exceeds its 27px-wide sprite
   (half-width 13.5) — a small invisible margin, fix in integration.
2. **Oversized collision — FIXED.** 128px 2×2 walls gone; stall rx=30,
   well rx=26, altar rx=24, hay-cart rx=30, pillar rx=20, small props
   rx=12–22, trunk rx=9–10, post rx=7 — all at or inside visual base width.
   Hay-cart/pillar arithmetic error gone. Rug/crater walkable; rug basket
   blockers noted in README (not yet separate polygons — integration detail).
3. **Fence strips — FIXED in data.** `fence_ne/nw` strips now run along the
   picket-feet line at ∓1/2 slope; corner = two strips to the south post.
   Picket density/gappiness unchanged visually (known, non-blocking).
4. **Occlusion — SPEC FIXED, PROOF FLAWED.** Fade 0.55 + ghost now only for
   tall props (stall/tree/well/lantern/signpost/pillar/hay-cart/dead-tree);
   flat/low = none. But `proof_occlusion.png` places Elyra *on* the stall
   counter and *on* the tree trunk, drawn over the faded prop — it proves
   alpha blending, not correct behind-prop Y-sort placement. Engine NOT RUN.
   Also `sanctuary_altar` (68px tall) is classed occlusion-none; a tall altar
   should fade like the pillar. Non-blocking for candidate, must fix at
   integration with a correctly placed proof.
5. **Coverage/art regens — MOSTLY FIXED.** Bench now exists and reads well
   iso beside Elyra. Dead tree is bare/gnarled, purple canopy smear gone.
   Crater is a feathered-alpha muted decal, blends far better (still a soft
   purple smear with little internal detail). Crystal muted to violet,
   mushroom muted to slate-blue (reads as crystal cluster, not mushroom —
   as README admits). Graves improved slightly (side thickness) but still
   read front-on grey slabs with weak iso turn — the weakest role.
   Signpost/lantern still single variants (owed, non-blocking).

Day proof: natural ground + bent path, warm-brown contact shadows, no
checkerboard/black ellipses — clear improvement; noslab props sit cleanly.
Night proof is the weak proof: grade pushes stall/fences/bench saturated
orange and trees near-silhouette, and the claimed lantern/altar warm pools
are not visibly present as pools. Never black, but harsher and less Cainos
than the day proof or lane4's night. Engine night grade must not copy this
proof grade literally.

### Per-role (10)

| # | Role | Score | Notes |
|---|---|---:|---|
| 1 | stall | 81 | Best iso read; noslab + small variant sit well; stripes still slightly saturated. |
| 2 | graves | 72 | Still front-on grey slabs; weak iso turn at game size. Below bar alone. |
| 3 | trees | 76 | Orchard good; large noslab shorter/wider, canopy symmetric; dead tree now good. |
| 4 | bushes | 78 | Noslab blend clean; flower bush a touch bright. |
| 5 | fences | 74 | Collision now correct; pickets thin/sparse, segments read gappy. |
| 6 | barrels/crates | 82 | Cleanest small props; muted, grounded, correct scale/collision. |
| 7 | well | 81 | Strong iso; roof/posts/stone ring read at game size. |
| 8 | signposts | 74 | Chunky arrows, single variant; post collision correct. |
| 9 | lantern-posts | 79 | Good height; single variant; plinth still slightly slab-like; no visible night pool in proof. |
| 10 | market-clutter | 79 | Bench added and good; rug/pots/sacks/woodpile good; hay cart still side-on, wheel/handle weak. |

Extras (corruption crater/crystal/thorn, rocks, sanctuary pillar/altar,
crystal mushroom) average ~74: muted and grounded now, crater/mushroom
identity still soft; altar itself good iso with candle anchor.

**Lane 3 PASS as candidate.** Remaining: graves iso turn, night-grade/pool
proof, occlusion proof placement + altar fade class, mushroom collision rx,
signpost/lantern variants, fence density — integration/polish items, none
blocking user verdict. Final art still 0 until validator + integration +
user verdict.

---

## Lane 4 — People: 73/100 FAIL (style-fit 76)

Subscores: Cainos style/palette 76 · iso direction read 74 · 48px family/scale
72 · identity (cast/townsfolk) 80 · Elyra locks 66 · walk/opposite stride 77 ·
anchors/collision/occlusion 72 · day/night 76 · coverage 78.
Weighted toward Elyra (hero, on screen constantly).

### Prior blockers — disposition

- **Walk/opposite stride — FIXED.** SE f6 stays SE, no back-view/cape pop;
  E row is a true side profile incl. f6; legs scissor and black-gloved arms
  swing clear of the skirt in both rows; soft warm-brown shadow ellipse
  replaces the solid diamond. SE row still leans profile rather than strongly
  SE, and SE f5 face is hair-covered for one frame (README admits both).
- **Missing cells — FIXED.** Millow N present with correct identity
  (back view, tool belt), 8-dir complete; work A present for Maren/Alba/
  Millow; cast routine A+B for all 5. 4 rejected wrong-identity cells still
  correctly flagged, not shipped.
- **Palette — FIXED.** Verified from manifest: usable sprites ≤19 colours
  (was 18–57, 173/196 over 20). In-situ family now reads muted Cainos;
  Elyra's old saturated purple dress is gone.
- **Collision/occlusion data — FIXED on paper.** Per-person feet-diamond
  footprints for all 14 (radius 7 child – 11 smith/Ford), Y-sort at feet,
  occlusion rule stated (tall occluder fades 0.55, flat never fades).
  **But the occlusion proof fails visually:** in
  `proof_occlusion_1280x720.png` Elyra behind the house is a faint ghost
  *inside* the wall, barely readable — the fade reads as applied to Elyra,
  not the house. "Elyra never disappears" is not demonstrated. Engine NOT RUN.
- **Routine inset — PARTLY FIXED.** No more cropping/floating fragments, but
  smith/baker/keeper still shrink noticeably in work-B frames (f005/f017)
  vs work-A (f000/f012) — a visible scale pop in the loop.
- **Night — IMPROVED.** Blue-grey grade, never black, faces readable, warm
  pool at door/keeper; better than lane3's night proof.

### Elyra locks — STILL FAIL (blocker)

Checked on `sheet_elyra.png`, numbered proof, in-situ day, walk frames and
idle 8-dir at 4x:

| Lock | Evidence after fix |
|---|---|
| Adult woman | Improved: tall, long legs, head ~1/5. But very slim/slight (19–25px wide vs Alba 29) — reads frail beside cast in-situ, proportion verdict owed. |
| Short white bob | PASS, consistent all dirs. |
| Crimson eyes | PASS at 2x–4x (clear red dots S/SE/E); marginal at 1x game size. |
| Detailed broken segmented gold halo | PARTIAL/FAIL — now genuinely segmented arc segments, no solid ring/bead in idle/walk; but small and thin, sitting on the head like a tiara/crown, not a *detailed* halo. Combat halo drifts back toward ring + top cross. |
| Purple scarf / inner lining | **FAIL — no scarf is readable in any direction.** Neck is bare/dark; the whole dress is charcoal-plum, so "purple only as scarf + lining" (README claim) is not what the sprite shows: there is no distinct scarf shape or lining accent. |
| Petal skirt | PARTIAL — layered pointed petals, legs now visible; reads ragged/tattered more than petal. |
| Black gloves, gold trim | PARTIAL — black gloves clearly readable and swing well; gold trim not readable at any proof size. |
| Subtle robo cues | FAIL — not readable front/SE/E (at most a dark elbow dot at 4x). |
| Exactly 3 short blue spine cores, back-view only | PASS at 2x–4x — N view shows 3 separated blue segments with gaps, none front; at 1x it can still read as a stripe (README admits). |
| No centre cloth panel | PASS — cape/panel gone front and back. |
| No idle floating crystals | PASS. Combat honours A-114: one crystal blade, shards only in `slash_strike`. |

Keyframe remains correctly NOT locked and must not lock without the scarf,
a halo that reads as a detailed broken segmented halo (not a tiara), and
readable glove trim / robo cues — or an explicit user decision to change
those locks. Combat/breath/talk drift (bigger head, ring-like halo, shorter
dress) is admitted in README and visible on sheet; combat must regen from
the locked keyframe, not ship as-is beside idle/walk.

### Per-role (17)

| # | Role | Score | Notes |
|---|---|---:|---|
| 1 | Elyra keyframe + idle 8-dir | 70 | Locks table above; no scarf, tiara-halo, slim. Better than 64, not at bar. |
| 2 | Elyra walk 8-dir | 77 | Opposite stride + arm swing real, E profile true, no f6 pop; SE profile-leaning, f5 face covered, mirrors flip scarf/halo side. |
| 3 | Elyra combat | 71 | A-114 honoured; head/halo/dress drift from idle/walk identity. |
| 4 | Nia | 74 | Braid/rust dress/basket consistent; elf ear remains; small vs family. |
| 5 | Maren | 81 | Staff/scarf/coat hold; work A now present. |
| 6 | Alba | 81 | Bun/cream dress/basket hold; work A now present. |
| 7 | MillowRepairer | 78 | N filled, 8-dir complete, work A present; slimmer than cast peers. |
| 8 | FordTrader | 79 | Hood/pack/scales hold incl. back. |
| 9 | smith | 78 | Beard/apron/bulk good; work B bakes anvil, inset scale pop. |
| 10 | stall | 79 | Headscarf held all dirs incl. back. |
| 11 | farmer | 79 | Straw hat/braid/pitchfork held; work A apron gain remains. |
| 12 | elder | 80 | Hunched, beard/robe/cane consistent. |
| 13 | child | 74 | Scale right; toy sword still reads real metal. |
| 14 | keeper | 76 | Cloak/lantern pole good; N loses lantern; baked glow. |
| 15 | fisher | 76 | Hat/rod/fish string hold; work B smaller. |
| 16 | baker | 75 | Cap/apron/peel hold; work B floating dough, inset scale pop. |
| 17 | routine/work frames | 72 | Cast A+B complete now; inset B-frame shrink pop remains; baked scene props remain. |

Cast/townsfolk idle sets are at/above bar and should be kept as the style
reference — do not redo them. No townsfolk/cast walk cycles (coverage owed,
non-blocking for this candidate). Downscale softness remains; no
beside-Cainos proof; no Laigter normals.

Fix order: (a) Elyra keyframe pass for scarf + halo scale/detail + glove
trim + robo cues + slight width, then user look verdict before set
expansion; (b) regen combat from locked keyframe; (c) redo occlusion proof
with the *occluder* faded and Elyra fully readable behind it; (d) fix
work-B inset scale pop. Then re-QC Elyra roles only — cast/townsfolk need
no further QC pass at candidate level.

---

## Summary

- Lane 3 props: **78/100 PASS, style-fit 77 PASS** (was 74/77 FAIL) —
  anchor/collision/fence data verified fixed, bench/dead-tree/crater/crystal
  regens landed; graves, night proof and occlusion-proof placement are
  polish/integration items. Candidate moves on to user verdict + integration.
- Lane 4 people: **73/100 FAIL, style-fit 76 PASS** (was 68/71 FAIL) —
  walk, missing cells, palette, collision and night fixed; Elyra locks
  (scarf absent, halo reads as tiara, glove trim/robo cues unreadable),
  combat drift and a faint-ghost occlusion proof block it. Do not lock the
  keyframe; do not expand Elyra sets on this candidate.
- Candidate only, strictly-final art 0, Gate 1A 0/18, Chapter 1 NOT READY.
  User look verdict, device/FPS/touch and engine integration all NOT RUN/owed.
