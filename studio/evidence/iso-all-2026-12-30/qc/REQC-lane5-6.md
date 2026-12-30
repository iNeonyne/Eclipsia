# Independent re-QC — Lane 5 + Lane 6 iso-all after fix (2026-12-30)

Independent re-QC only (reviewer made/fixed nothing), vs `qc/QC-lane5-6.md`
(Lane 5 **75 PASS**, Lane 6 **74 FAIL**). Inspected visually: lane5
`proof_day/night/numbered_1280x720.png`; lane6 `proof_all_daynight`,
hearth day+night, cottage/smithy/sanctuary day, 3 sprite-sheet proofs.
Read fix notes in both READMEs; spot-measured pixels/anchors (below).
**Candidate only · strictly-final 0 · Gate 1A 0/18 · Chapter 1 NOT READY.**
No commit/push/spend. PASS = candidate may move on; user look verdict,
validator, integration, device/in-engine still owed for both lanes.

## Verdicts (overall/style, PASS ≥ 75)

| Lane | Was | Now | Verdict |
|---|---|---|---|
| 5 — mobs/boss + VFX (9 roles) | 75 | **78/100** | **PASS** — Remnant/dash/slash/smoke fixes land; Dawnbrand still loud |
| 6 — interiors, separated layers (6 roles + sanctuary) | 74 | **76/100** | **PASS (borderline)** — scale/placement/native fixes land; maroon shadows + sheet/sanctuary fragments remain |

---

## Lane 5 — 78/100 PASS

### Fix verification vs QC75 list
- **Remnant rescale/brighten: FIXED.** P2 in day proof now towers at
  keep-sprite scale on its terrace, halo/arms read; night proof redraws it
  unshaded and it stays identifiable beyond its red ellipse. Measured:
  new phases 256×240, **0 near-black px** (was 596), 0 red px. Residual:
  still very dark/desaturated-grey vs Cainos warmth, legs swallowed by the
  ellipse fill; keep sprite still has baked plate + 1,077 near-black px,
  so phase-switch palette jump remains if keep is used.
- **Dash ghost: FIXED.** Proof now shows a white-hair/violet Elyra ghost,
  no longer a grey husk blob; distinct from husks beside it. Residual:
  overlaps husk silhouette in proof; maxRGB 255 (white hair hot at night).
- **Blade slash shrink/mute: PARTIAL.** Smaller than QC74/QC75 version and
  A-114 still honoured (one blade, shards attack-only, no idle crystals),
  but crescent is still pale, ~Elyra body-length, and blows out near-white
  at night — still the palest object in frame after Dawnbrand.
- **Dawnbrand mute/scale: PARTIAL, weakest fix.** Beam is narrower, but in
  both proofs it is still a tall saturated gold-white column clipped at
  top, dominating the muted ground. Measured beam maxRGB **255**, not the
  claimed white cap 222; glow/burst/ring 230–240. Needs another mute +
  height call (user taste call, not just cleanup).
- **Smoke: PARTIAL.** Smaller, warmer grey, less cartoon than before;
  still a soft puff blob vs pixel-cluster ground. Forge/hearth fires read
  well, flame-orange, no telegraph-red confusion.
- **Telegraphs: unchanged, still best in lane.** Wedge/lane/terrace ellipse
  instant-read day, stronger unshaded at night in rain; RED = danger only
  (0 red px measured on changed mob/VFX sprites). Baked alpha, single-facing
  wedge, in-engine render-order/pulse NOT RUN.
- **Anchors:** 144 sprites in `anchors.json`. Animation/mirror/timing,
  Laigter normals, Snapper/Unfaker lock NOT RUN/owed.

### Per-role (9)
1. **Husk — 78.** Unchanged: N-walk back view reads; attack S f2–4
   near-identical (numbered 8–12), attack N 3 poses, diagonal = untested
   engine mirror.
2. **Remnant boss — 76** (was 72). Scale/night fixed, near-black gone in
   new phases; still dark, keep-sprite mismatch/plate, no walk (design
   call owed), numbered sheet shows phases oddly small vs brute (sheet
   scale inconsistent with proof).
3. **Brute — 80.** Unchanged best mob; slam/claw read day+night, scale vs
   Elyra believable; walk near-identical, SE-only, no death.
4. **Dawnbrand — 72** (was 70). Narrower but still clipped, saturated,
   maxRGB 255; sheet glow/burst/ring fine, proof beam is the problem.
5. **Blade shards — 74** (was 68). Shrunk/muted, A-114-legal; still pale/
   oversized at night, one facing, flip/rotation untested.
6. **Dash afterimage — 76** (was 70). Now unmistakably Elyra-violet;
   engine spawn/fade + dash-pose smear still owed.
7. **Telegraphs — 92.** Exact 2:1 geometry, RED-only, day/night/rain
   readable, contains==damage documented; engine alpha/order NOT RUN.
8. **Smoke/forge/hearth — 75** (was 72). Fires good; smoke muted but
   still puffy, forge≈hearth fire, single frames.
9. **Hit/death/crystal/weather — 74.** Unchanged: serviceable keeps,
   white starburst core, saturated blue-purple crystal, death = grey
   debris; rain correctly does not dim telegraphs.

---

## Lane 6 — 76/100 PASS (borderline)

### Fix verification vs QC74 list
- **Scale/native: FIXED in proof.** Elyra (125px proof = 48 native ×2.6)
  now stands believably in every room: chair seat ≈ knee, table/counter
  top ≈ waist, stools ≈ knee, bed/doors proportionate (doors tall, as
  doors should be). `sprites_native/` = 58 PNGs (57 anchored in JSON +
  hearth overlay), per-sprite native anchors now present. Residual:
  detail at native size is dense-but-readable in proof; true 1× in-engine
  legibility NOT RUN.
- **Placements/aisle: MOSTLY FIXED.** Spinning wheel, crate, barrel now
  inside the floor; duplicate anvil gone (forge bakes it, declared);
  Elyra in entrance/aisle, not on furniture. Residuals: sanctuary
  offering table still sits centre-aisle between pews (walk-around, not
  clear); hearth notice board reads as a tiny post mid-room, not a board
  at a wall; cottage spinning wheel hugs the floor edge.
- **Pink shadows: PARTIAL.** Bright pink is gone, but contact shadows are
  now maroon/burgundy, not warm brown — measured dominant shadow colour
  ≈ (92,42,44) (blue ≈ green), e.g. 296 such px in native `bench.png`,
  clearly visible as wine-red patches under bench/pews/long table/bed in
  rooms and sheets. Reads as rug, not shadow. One recolour pass owed
  (warm brown = blue ≪ green).
- **Hearth fireplace/night sources: PARTIAL.** Lit overlay now burns in
  the firebox day+night. But hearth night still has a large warm pool
  bottom-right around barrel/Elyra whose source (counter lantern) is
  small/unlit-looking and offset from the pool centre — source/pool
  mismatch reduced, not solved. Other rooms' pools match sources.
- **Collision/anchors: improved on paper.** Distinct 8×6 grid per room,
  placements + sort_y recorded, E→A→P aisle in grids. Still intent, not
  proof: engine walk-loop/Y-sort NOT RUN, and sanctuary grid aisle vs
  offering-table placement still disagree in pixels.
- **Sheet/proof defects (new/remaining):** sprite sheets clip/fragment
  several sprites — pew top cropped, `skirting_a/a2` shown as fragments,
  notice_board and weapon_rack duplicated as partial fragments,
  fireplace_inn top clipped; sanctuary proof still shows clipped red
  table fragments behind both pews. Whether sprite or sheet assembly,
  these must not reach integration as-is.
- **Style/canon:** warm, muted, dense Cainos-adjacent detail holds at
  native scale; cottage walls still cream-blank, sanctuary cold grey
  with cross/candle altar (canon call still owed), counter still bakes
  stools, outline brown-family not pixel-exact #4F2913, no Unfaker lock.

### Per-role (6 + variant)
1. **Hearth room — 75** (was 72). Scale + lit fireplace + inside-floor
   placements fixed; notice-board post, night pool mismatch, maroon
   bench shadow remain.
2. **Cottage room — 77** (was 74). Best scale read (bed/table/chair vs
   Elyra), lit hearth, wheel inside; blank walls, maroon shadows,
   centre still sparse.
3. **Smithy room — 78** (was 76). Duplicate anvil + outside crate fixed;
   forge/rack/grindstone read instantly; bellows lump + maroon rack
   shadow remain.
4. **Floor/wall set — 75** (was 76). Native sizes/anchors now exist, but
   sheet shows skirting fragments and near-duplicate platform blocks;
   floor diamonds still squarer than true 2:1; tiling/seam test NOT RUN.
5. **Furniture set — 76** (was 74). Coherent warm-wood set at native
   footprints with anchors; maroon contact shadows on nearly every piece
   are the main deduction.
6. **Fireplace/counter/shelves (features) — 78.** Densest Cainos-like
   detail; baked stools/anvil weaken separation, altar canon owed,
   sheet clipping on fireplace/notice/weapon-rack.
   - *Sanctuary variant:* entrance clear and Elyra grounded now, but
     offering table in aisle + clipped fragments behind pews + cold
     grey keep it the weakest room.

---

## Bottom line
Lane 5 **75 → 78 PASS**; Lane 6 **74 → 76 PASS (borderline)**. Both move
on as candidates only. Remaining before final (either lane): Dawnbrand
beam mute/height + slash night blow-out (L5); maroon→warm-brown shadow
recolour, sheet/sanctuary fragments, offering-table/notice-board
placement, hearth night pool source (L6); plus user look verdict,
validator, in-engine animation/Y-sort/collision/telegraph order, and
device proof — all NOT RUN. **Strictly-final 0 · Gate 1A 0/18 ·
Chapter 1 NOT READY.**
