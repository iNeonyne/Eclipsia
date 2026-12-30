# Independent QC — Lane 3 props + Lane 4 people (2026-12-30)

**Candidate only. Strictly-final art 0. Gate 1A 0/18. Chapter 1 NOT READY.
User look verdict NOT RUN (final over QC). Device/FPS/touch/integration NOT RUN.
No commit/push/spend by QC.**

Method: visual inspection of lane3 `proof_day/night_1280x720.png`; lane4
`proof_insitu_day/night`, `proof_numbered`, `sheet_elyra/cast/townsfolk`, and
walk frames f000/f005/f012/f017 (SE f1/f6, E f1/f6) from
`walk_elyra_opposite_stride` sequence; READMEs + `anchors.json` both lanes +
lane4 `manifest.json` (196 entries, 0 missing files, 4 REJECTED flagged).
Pass bar: overall ≥75/100 **and** style-fit ≥75 (style-fit failure is a blocker).
Prior scores not inherited: lane3 README itself records QC78 (brief) vs QC76
(v4 README) discrepancy — unresolved, re-scored here from the proofs.

## Verdicts

| Lane | Overall | Style-fit | Verdict |
|---|---:|---:|---|
| 3 props/veg (37 sprites, 10 roles) | **74/100** | 77/100 | **FAIL** (narrow; data/perspective blockers, art close) |
| 4 people (17 role groups) | **68/100** | 71/100 | **FAIL** (Elyra locks + walk + missing cells are blockers) |

Neither lane moves on as-is. Lane 3 is one anchor/collision correction pass
plus small prop fixes from passing; lane 4 needs Elyra regen, not cleanup.

---

## Lane 3 — Props/Veg: 74/100 FAIL (style-fit 77)

Subscores: Cainos style/palette 77 · iso perspective 74 · scale vs 48px Elyra
78 · anchors/collision/Y-sort 62 · occlusion spec 68 · day/night 80 · coverage 76.

What works visually: noslab variants genuinely blend across grass/dirt/stone/
corruption zones in both proofs — the baked-slab problem is solved for stall,
well, trees, bushes, sacks. Stalls, well, lantern, altar read true 2:1 iso
(SE lit / SW dark, diamond bases, warm-brown outline, muted Cainos palette,
busy objects on flat ground). Night grade is blue-dark, never black; warm
lantern/altar pools and corruption/crystal glow sit at plausible anchors.
Scale vs centre Elyra is believable (stall/well/lantern tower correctly,
barrels/crates/bushes sit at waist height).

### Per-role (10)

| # | Role | Score | Notes |
|---|---|---:|---|
| 1 | stall | 80 | Best iso read in lane; noslab + small variant both sit well. Stripes slightly saturated vs Cainos anchor. |
| 2 | graves | 70 | Front-on grey slabs, weak iso turn; `grave_noslab` flat foot + residual grass diamond visible at 2x. |
| 3 | trees | 74 | Orchard tree good; large noslab shorter/wider, canopy symmetric/front-on; corruption dead tree canopy is a purple smear, trunk good. |
| 4 | bushes | 78 | Noslab blend clean; flower bush a touch bright. |
| 5 | fences | 72 | Iso edge direction correct, but pickets thin/sparse, isolated segments read gappy; collision strip wrong (below). |
| 6 | barrels/crates | 82 | Cleanest small props; muted, grounded, correct scale. |
| 7 | well | 80 | Strong iso, roof/posts/stone ring read at game size. |
| 8 | signposts | 74 | Chunky arrows, single variant only; base stone clump. |
| 9 | lantern-posts | 80 | Good height/glow anchor; single variant; diamond plinth still slightly slab-like. |
| 10 | market-clutter | 78 | Rug true-iso flat, pots/sacks/woodpile good; hay cart reads side-on, wheel/handle weak; bench still missing. |

Extras (corruption crater/crystal/thorn, rocks, sanctuary pillar/altar, blue
crystal mushroom) average ~70: crater is a hard-edged purple blob decal that
will not blend with autotile terrain; crystal/mushroom cyan is the most
saturated thing in the proof and pulls off Cainos; rocks blue-grey/cold;
altar itself is good (iso, candle anchor) but oversized collision (below).

### Blockers / defects

1. **Anchor/collision inconsistency (systemic, data-only fix).** README says
   anchor = bottom-centre = footprint south corner, Y-sort there; but the
   standard diamond polygon `[(0,-16),(32,0),(0,16),(-32,0)]` is centred
   16px above the anchor and extends 16px *south of the sprite base*. Either
   the anchor is tile-centre (then Y-sort/sprite placement is half a tile
   off) or the polygon is shifted half a tile south of the visual base.
   As shipped, blocked ground will not match seen ground.
2. **Collision far wider than visuals.** Stall/stall_noslab/market_stall_small/
   well/well_noslab/sanctuary_altar carry 128px-wide (2×2 tile) collision for
   50–70px-wide sprites — invisible walls a full tile into neighbouring
   tiles. Small props (crates 29px, barrels 36px, bushes, graves, pots) block
   their whole 64px tile. `market_hay_cart` and `sanctuary_broken_pillar`
   polygons are 128px wide against a declared 96px footprint — arithmetic
   error. Rug/crater walkable is right, but rug produce baskets should block.
3. **Fence edge strips don't match the fence line.** `fence_ne/nw` polygons run
   corner-to-corner across the tile diagonal (e.g. (-32,-16)→(32,13)), not
   along the NE/NW diamond edge the pickets stand on; walk-up-to-the-fence
   behaviour claimed in README will not happen with these coordinates.
4. **Occlusion specified, not proofed.** Alpha-0.55 fade is recorded for all
   37 sprites including flat rug/crater (meaningless there) and whole trees
   (canopy-only fade wanted); no proof frame shows Elyra behind a tall prop,
   and engine implementation is NOT RUN. Proof contact shadows are hard black
   ellipses, harsher than Cainos warm-brown shadow.
5. Coverage gaps: bench missing, signpost/lantern single variants, graves and
   dead-tree need a regen pass for iso turn (not cleanup).

Fix order: (a) re-derive all polygons from one stated anchor convention and
shrink 2×2 collisions to visual base diamonds; fix hay-cart/pillar/fence
coordinates; (b) occlusion proof frame (Elyra NW of stall/tree/well);
(c) regen graves/dead-tree/crater edge; mute crystal cyan. Then re-QC —
art itself is at/above bar.

---

## Lane 4 — People: 68/100 FAIL (style-fit 71)

Subscores: Cainos style/palette 71 · iso direction read 72 · 48px family/scale
70 · identity (cast/townsfolk) 79 · Elyra locks 58 · walk/opposite stride 60 ·
anchors/collision/occlusion 64 · day/night 70 · coverage 66.
Weighted toward Elyra (hero, on screen constantly); simple per-role average
would flatter the lane.

What works: cast + townsfolk are a coherent muted Cainos family — distinct
silhouettes/props/palettes readable at 2x in-situ beside the house, headscarf/
straw-hat/pitchfork/fisher-rod identities hold across authored dirs, back
views (Ford pack, baker cross-straps, keeper cloak) are genuinely authored.
Combat honours A-114: one crystal blade, shards only in `slash_strike`, no
idle crystals. Night proof never goes black.

### Elyra locks — FAIL (blocker)

| Lock | Proof evidence |
|---|---|
| Adult woman | Reads young/small: slim 23px-wide body, large head, childlike beside Alba/Maren in-situ. |
| Short white bob | PASS — consistent all dirs. |
| Crimson eyes | Not readable at 2x; face is pale/pink smudge in keyframe, sheets, in-situ. |
| Detailed broken segmented gold halo | FAIL — solid thin ring with centre bead in keyframe/idle/walk/combat; segmented version only in breath/talk cells whose dress differs. |
| Purple scarf / inner lining | Scarf present but whole dress is saturated purple — lining has swallowed the outfit; loudest colour in every proof, off Cainos mute. |
| Petal skirt | Narrow pointed skirt, petals barely read; legs mostly hidden, weakening walk. |
| Black gloves, gold trim | Not readable; hands read skin/brown. |
| Subtle robo cues | Absent in front/SE views. |
| Exactly 3 short blue spine cores, back-view only | FAIL — N view shows one bright blue full-length stripe (centre panel read), not 3 short cores. |
| No centre cloth panel | FAIL — brown cape/cloth panel in NE/N/NW idle and walk SE f6 / E f6. |
| No idle floating crystals | PASS. |

Keyframe is correctly labelled NOT locked — it must not lock in this state.

### Walk / opposite stride — FAIL (blocker)

Leg scissoring is real in SE f1–f5 (opposite phases visible), so the stride
mechanism exists. But: SE f6 snaps to back view with brown cape (frame-diff
14.09, visible pop in f005); E row is front-three-quarter, not profile, and
E f6 (f017) gains a trailing brown cape with diff 24.43; arm swing is
hidden by skirt/scarf in every frame; halo stays a solid ring; SW/W/NW are
mirrors (scarf/halo side flips). Walk-proof shadow is a huge solid dark-brown
diamond that reads as a hole and makes Elyra float above its top edge.
Routine inset in walk frames is broken: work-B smith shrinks, baker is
cropped with floating fragments at left (f005/f017) — work sprites clip or
mis-anchor on the 80×64 canvas.

### Per-role (17)

| # | Role | Score | Notes |
|---|---|---:|---|
| 1 | Elyra keyframe + idle 8-dir | 64 | Locks table above; S/SE near-duplicates. |
| 2 | Elyra walk 8-dir | 62 | Opposite stride present, f6 pops + E profile + cape fail it. |
| 3 | Elyra combat | 70 | A-114 honoured; dash≈hurt leans, guard≈idle, grip tiny, halo ring. |
| 4 | Nia | 74 | Braid/rust dress/basket consistent; pointed elf ear remains; 36–40px reads younger/smaller than family. |
| 5 | Maren | 80 | Staff/scarf/coat/pouches hold all dirs; work A missing (rejected Nia cell). |
| 6 | Alba | 80 | Bun/cream dress/basket hold; work A missing. |
| 7 | MillowRepairer | 66 | S/SE/E/NE good; **N missing** (rejected Maren back), work A missing — incomplete 8-dir. |
| 8 | FordTrader | 78 | Hood/pack/scales hold incl. back; reads hooded human. |
| 9 | smith | 78 | Beard/apron/bulk good; hammer tiny in S/SE; work B bakes anvil into sprite. |
| 10 | stall | 79 | Headscarf held in all dirs incl. back; basket flips under mirror. |
| 11 | farmer | 79 | Straw hat/braid/pitchfork held; work A gains apron not in idle. |
| 12 | elder | 80 | Hunched 44px, beard/robe/cane consistent. |
| 13 | child | 74 | 34px scale right; toy sword reads real metal; work B outfit drift. |
| 14 | keeper | 76 | Cloak/lantern pole good; N view loses lantern; glow baked in. |
| 15 | fisher | 76 | Hat/rod/fish string hold; work B figure smaller than family. |
| 16 | baker | 75 | Cap/apron/peel hold; work B kneads floating dough, no table. |
| 17 | routine/work frames | 62 | Townsfolk A/B exist; cast routine incomplete (3× work A missing); baked scene props; walk-proof inset clipping/fragments. |

### Systemic defects

- **48px family is nominal, not uniform:** Elyra bbox 57px incl. halo but
  narrow; cast 46–54, Nia 36–40, townsfolk 44–52, child 34. In-situ beside
  the ~70px door the family reads small and Elyra reads youngest — scale
  verdict still owed from user, but Elyra-vs-cast proportion is a QC fail
  regardless.
- **Palette/pixel quality:** 173/196 sprites exceed 20 colours (range 18–57,
  avg ~25); LANCZOS downscale softness visible at 2x, faces/eyes mushy —
  softer than Cainos Basic detail anchor. No beside-Cainos proof.
- **Anchors/collision/occlusion thin:** feet anchor (32,58) + Y-sort stated,
  but no per-person collision footprint/radius, no occlusion rule for people
  behind house/stall/tree (Elyra-never-disappears unaddressed in this lane),
  shadow diamond oversized/solid in walk proof, absent in-situ.
- **Coverage:** no townsfolk/cast walk cycles; Millow N + Maren/Alba/Millow
  work A owed; 4 rejected wrong-identity cells correctly flagged, not shipped.
- Night in-situ is a flat grey-blue wash; one big warm ellipse at door/keeper;
  Elyra's purple merges into grade, faces lost.

Fix order: (a) regen Elyra keyframe to locks (segmented halo, no cape/panel,
3 spine cores back-only, crimson eyes + gloves readable, adult proportion,
purple as scarf/lining accent) and get user look verdict before any set
expansion; (b) regen walk SE f6 + true-profile E row + arm swing from locked
keyframe; (c) Millow N, cast work A ×3, fix work-canvas clipping; (d) add
per-person collision + occlusion rule and a behind-house/stall proof frame;
(e) palette discipline pass. Townsfolk/cast idle sets are close to bar and
should be kept as the style reference for the Elyra regen, not redone.

---

## Summary

- Lane 3 props: **74/100 FAIL** (style-fit 77 PASS) — art near bar, anchor/
  collision data and a few front-on props block it. Cheapest fix in the set.
- Lane 4 people: **68/100 FAIL** (style-fit 71 FAIL) — cast/townsfolk strong,
  Elyra locks/walk/missing cells block it. Do not lock keyframe, do not build
  further Elyra sets on this candidate.
- Candidate only, final art 0, Gate 1A 0/18, user verdict + device proof owed.
