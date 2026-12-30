# Independent QC — Lane 5 mobs/VFX + Lane 6 interiors (2026-12-30)

Independent QC only (maker did not self-QC; this reviewer made nothing).
Inspected visually: lane5 `proof_day/night/numbered_1280x720.png`; lane6
`proof_all_daynight`, hearth/cottage/smithy/sanctuary day proofs, hearth night,
3 sprite-sheet proofs. Read both lane READMEs + all 9 lane5 per-role READMEs,
`lane5/anchors.json` (144 sprites, 0 missing files), `lane6/anchors_collision.json`
(4 rooms × 8 anchors + 8×6 collision grid). Spot-measured pixels (below).
**Candidate only · strictly-final 0 · Gate 1A 0/18 · Chapter 1 NOT READY.**
No commit/push/spend. User look verdict + device/in-engine still owed for both.

## Verdicts (style-fit, PASS ≥ 75)

| Lane | Score | Verdict |
|---|---|---|
| 5 — mobs/boss + VFX (9 roles) | **75/100** | **PASS (borderline)** — telegraphs + mobs carry it; VFX brightness/scale defects owed |
| 6 — interiors, separated layers (6 roles + sanctuary variant) | **74/100** | **FAIL (borderline)** — art style fits, but proof scale, pink contact shadows and placement-vs-collision mismatch block ≥75 |

Neither score makes anything final: validator/integration/user verdict/device
all still owed. A PASS here = "candidate may move on", nothing more.

---

## Lane 5 — 75/100 PASS (borderline)

### Cross-cutting checks
- **A-114:** honoured in proof — one crystal blade, shards only inside the
  attack slash, no idle crystals on Elyra/mobs. BUT the kept slash crescent is
  pale and oversized (blade ≈ Elyra's whole body length in day proof), the
  known QC74 defect, still the loudest style break in the scene.
- **RED telegraph day/night:** strongest part of the lane. Wedge, lane and
  terrace ellipse read instantly in day (translucent red fill + bright red
  edge over grass/dirt/stone) and even stronger unshaded at night, rain
  included. Measured: new masks are exact code geometry, fill `#E30000`
  alpha 110 + `#FF253E` edge; mob sprites contain **0 red px** (verified),
  so red = danger only. Contains==damage geometry, grid-space rotation and
  elevation-plane rules are documented in `07-telegraphs/README.md`;
  engine pulse/alpha + in-engine render order NOT RUN.
- **Night readability:** telegraph/VFX unshaded = correct, but the Remnant on
  its terrace and the husks left of Elyra sink to near-silhouette at night;
  the boss is identifiable mainly by its red ellipse. Night light pools in
  proof are flat tan ellipses (annotation) that wash out the crystal glow —
  proof-only, must not ship as-is.
- **Outline/palette:** husks (keep+new) have 0 near-black px — #4F2913 law
  holds. Remnant new (596 near-black px), Remnant keep (313) and brute (303)
  do contain near-black; visually reads as deep shadow rather than black
  outline, but it is not palette-locked. No Snapper/Unfaker lock, no Laigter
  normals (declared).
- **Anchors:** 144/144 files present; canvases consistent per family
  (husk 48×64 anchor 24,59; brute 96×96 anchor 48,91; Remnant phases
  192×176). Telegraph masks carry anchor + rule text. Animation playback,
  mirroring and timing NOT RUN.

### Per-role (9)
1. **Husk — 78.** 8-dir idle/walk now complete on paper; N-walk back view
   reads in proof. Attack S f2–4 near-identical (numbered 8–12 lean/repeat),
   attack N only 3 poses, diagonal attacks = untested engine mirror,
   N stride subtle at 1×.
2. **Remnant boss — 72.** New P1/P2 phases are markedly smaller and darker
   than the QC78 keep sprite (240×281 vs ~140px content) — phase switch will
   visibly shrink the boss. P2 purple still saturated, halo stones merge at
   1×, night silhouette problem above, keep sprite's baked ground plate,
   no walk (stationary+leap is an unmade design call).
3. **Brute — 80.** Best new mob: hulking silhouette, dragging claw and slam
   poses read at game size day and night, scale vs Elyra believable.
   Walk frames near-identical, SE-only walk/attack, no death pose.
4. **Dawnbrand — 70.** Glow/burst/ring fine on sheet; beam in proof is a
   huge saturated gold-white column, clipped at top, far brighter than the
   muted Cainos ground — dominates every frame it is in. Gold-only/no-red
   honoured. Needs mute + scale call from user.
5. **Blade shards — 68.** A-114-legal (attack-only) but pale/oversized
   crescent vs Elyra, one facing, flip/rotation mush untested. Weakest
   style-fit in lane; known QC74 defect not yet fixed.
6. **Dash afterimage — 70.** Ghosts in proof read as grey husk-like blobs
   left of Elyra — confusable with enemies at game size. Engine-spawn/fade
   timing untested; dash-pose smear still owed.
7. **Telegraphs — 92.** Exact 2:1 ellipse/diamond/lane + ±55° wedge,
   RED-only, day/night/weather readable, contains==damage + elevation +
   grid-space rotation rules written down. Only deductions: baked 110/255
   fill (engine should own alpha), wedge is single-facing, in-engine
   render-order/pulse NOT RUN.
8. **Smoke/forge/hearth — 72.** Fires read well and stay flame-orange (no
   telegraph-red confusion), but forge vs hearth fire are near-identical,
   single frame each, smoke is cartoon-puffy grey blobs off-style.
9. **Hit/death/crystal/weather — 74.** Impact/corruption/heal keeps are
   serviceable; new hit burst has a bright white generic-starburst core,
   crystal dim/glow is saturated blue-purple vs muted palette (ring frame
   nearly invisible on sheet), death dissolve/ash read as grey debris piles.
   Rain streaks in proof don't dim telegraphs — correct priority.

**Lane 5 fix list before final:** shrink/mute slash; mute+scale Dawnbrand
beam; brighten/rescale Remnant phases to match keep sprite (or retire keep);
dash ghost distinct from husk; smoke redraw/mute; palette-lock pass;
in-engine telegraph render-order + animation/mirror test; user verdict.

---

## Lane 6 — 74/100 FAIL (borderline)

### Cross-cutting checks
- **Separated layers: achieved structurally** — the old QC77 baked-inseparable
  defect is fixed at file level: 4 empty room shells (`sprites_rooms/`),
  10 features, 19 furniture, 24 floor/wall sprites, NPCs not baked.
  Separation is imperfect inside features: `counter_inn` bakes its stools,
  `forge` bakes anvil+barrel+bellows (so smithy proof shows two anvils),
  shells bake fireplace/stairs/doors (declared fixed — acceptable if canon).
- **Scale: FAIL in proof.** Elyra is doll-sized in every room — chair seat,
  table top and stool height ≈ her whole body; doors/windows are giant.
  README admits 1.3–2× and claims 96px Elyra in proof; visually she is
  smaller than that claim and the mismatch looks ≥2×. Sprites sit at
  generation resolution (furniture ~150–330px, features ~320–470px, shells
  ~580×490), not native 64×32/48px family, so the owed downscale to native
  footprints is unproven — dense detail (kitchen shelf, counter) may mush.
- **Pink contact shadows:** most furniture/feature sprites carry a
  pink/maroon ground-shadow strip (clearly visible on furniture + features
  sheets and under bed, spinning wheel, weapon rack, pews in rooms).
  Not warm-brown shadow law; looks like magenta-key residue. Must be
  cleaned/replaced at native size with binary alpha.
- **Collision/anchors vs proof placement: mismatch.** On paper every room's
  8×6 grid keeps E→A→P aisle clear and 8 anchors/room exist with
  unlifted-anchor-y Y-sort declared. But proof pixels contradict the grids:
  sanctuary offering table sits on the entrance with Elyra standing on it;
  cottage spinning wheel, smithy crate and hearth barrel are placed outside
  the floor on the void; hearth notice board floats mid-room. Grids are
  near-identical templates across four different rooms. Engine walk-loop,
  Y-sort and aisle test NOT RUN — collision is intent, not proof.
- **Day/night:** night grade + warm pools read well in all-day/night sheet;
  cottage/smithy/sanctuary pools have lit sources. Hearth night pool glows
  from the shell's *unlit* fireplace (black hole by day) plus a sourceless
  glow at the barrel — source/pool mismatch.
- **Style:** warm brown, muted, dense Cainos-adjacent detail is genuinely
  close in palette/detail; walls cream-blank in cottage, sanctuary is cold
  grey (plausible stone, but least Cainos-warm) with cross/candle altar
  iconography — canon check owed (declared). Outline is brown-family, not
  pixel-exact #4F2913; no Unfaker lock (declared).

### Per-role (6 + variant)
1. **Hearth room — 72.** Rich inn read (counter, mugs, stools, long table),
   but unlit fireplace vs night glow, floating notice board + stray candle
   stand mid-room, barrel outside floor, scale worst here.
2. **Cottage room — 74.** Lit hearth + kitchen shelf are lovely; room centre
   empty, bed/table/chair oversized, spinning wheel outside the floor,
   pink shadow strips, blank cream walls.
3. **Smithy room — 76.** Best room: stone/forge/weapon-rack read instantly,
   muted palette fits. Duplicate anvil (baked in forge + separate sprite),
   odd bellows lump behind forge, crate outside floor, giant doors.
4. **Floor/wall set — 76.** 24 sprites, walls/window/door pairs and stairs
   clean and iso-consistent. Floor diamonds look squarer than true 2:1,
   platform blocks near-duplicate ×7, low corner reads as a V trough,
   skirting = plain stone bars. Native 64×32 tiling/seam test NOT RUN.
5. **Furniture set — 74.** 19 coherent warm-wood pieces, good silhouettes.
   Pink contact shadows on nearly every piece; generation-res detail
   unproven at native size; no per-sprite anchors in JSON (room anchors only).
6. **Fireplace/counter/shelves (features) — 78.** Densest, most Cainos-like
   detail in the lane (lit fireplaces, shop counter, shelves_jars, notice
   board). Baked sub-props (stools/anvil) weaken separation; altar cross
   canon owed; same pink-shadow + scale issues.
   - *Sanctuary variant (extra):* arched-window shell + altar/pews read as a
     chapel, but cold grey, clipped table fragments behind both pews,
     offering table blocking entrance/aisle in proof.

**Lane 6 fix list before re-QC:** rescale all sprites to native footprints
and re-proof with true 48px Elyra (96px at 2×) standing *in* each room;
strip pink shadows → warm brown, binary alpha; fix proof placements
(nothing outside floor, aisle physically clear, Elyra not on furniture);
light or remove hearth fireplace + match night pools to sources; decide
forge/counter baked sub-props; altar iconography canon call; per-sprite
anchors; engine Y-sort/collision walk test; user verdict.

---

## Bottom line
Lane 5 **75 PASS** (candidate moves on; slash/Dawnbrand/Remnant fixes owed).
Lane 6 **74 FAIL** (one point under: scale + pink shadows + placement/
collision mismatch; art itself is close and fixable without regeneration
of most pieces). Both: **candidate only, strictly-final 0, Gate 1A 0/18,
Chapter 1 NOT READY**, user look verdict + device/in-engine NOT RUN.
