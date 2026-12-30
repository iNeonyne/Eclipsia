# Independent QC — Asset role-fit audit + EDIT-USE proof (2026-12-30)

QC ≠ maker. Candidate only: Chapter 1 NOT READY, Gate 1A 0/18,
strictly-final art 0, nothing 100% done. Device/FPS/touch/playtest and
user look verdict NOT RUN. No commit/push/delete in this QC lane.

**Score: 72/100 — PASS (≥70, move on), conditional.**
No audit blocker found. Two user decisions block production use (below),
and several conditional EDIT-USE verdicts remain proof-gated. PASS here
means the audit + proof are honest and usable to proceed; it does not
make any asset final, integrated, or user-approved.

| Axis | Score | Basis |
|---|---:|---|
| Coverage + counts (39 A/B rows + 15 height) | 15/20 | All 54 rows present, CSV↔README↔parts agree; deductions for USE mislabels and split/partial roles counted as whole wins (D1–D3) |
| Library evidence + licences/provenance | 18/20 | Spot-checks below all verified; 1 minor count error (D8) |
| Small vs not-small honesty, blockers | 14/20 | Scale/perspective/identity blockers correctly called; borderline combines (bridge/ramp/crater) are optimistic (D2, D4) |
| Natural Watabou slots, context-first | 7/10 | A/B slots natural; part C still carries grid coordinates, disclosed as measurements only (D5) |
| Proof in-situ at game size, edits visible | 10/20 | Pieces legible on contact sheet; scene is sparse, several placements flawed (P1–P7) |
| Docs decision tree + skill mirror | 8/10 | WORKFLOW §19 / HANDOFF §22 / CURRENT present; skill mirror byte-identical; stale blanket-custom line remains in CURRENT (D6) |
| **Total** | **72/100** | |

## Verified (spot-checks against `~/workspace/assets-library/`)

- **Counts:** partA.csv 26 (USE 0 / EDIT-USE 4 / CUSTOM 22),
  partB.csv 13 (2/7/4), partC.csv 15 (0/9/6) → **54 = USE 2 +
  EDIT-USE 20 + CUSTOM 32**. Every CSV row appears in the master
  README merged tables with matching verdict/fit-after; no EDIT-USE
  below fit 70, no CUSTOM at/above 70, no empty fields.
- **TX Struct:** viewed `TX Struct.png` (512×512) directly — 6 stone
  wall blocks (clean/moss/cracked, grass lip), 2 stone arches,
  4 diagonal stair flights. The correction to the height lane's
  filename search is real. Cainos Basic = 11 PNGs (9 Texture + 2 Extra).
- **NES villagers:** 8 villagers × 152 frames = 1,216 in the starter;
  innkeeper idle-down bbox height 30–31px in a 32×32 cell, ~25px wide.
  "~31px body, 2× = 62px overshoots 50px door" is accurate; scale
  blocker honestly called, not disguised as a recolour edit.
- **Cozy cottage:** `cottage_a_day.png` 176×176, content bbox
  114×145 exactly as claimed; shop_a content 135×146 as claimed.
  Licence file itself discloses PixelLab AI generation — provenance
  flag is correct and prominent in README, proof README, contact
  sheet, scene footer, and piece filename.
- **Licences:** Andbri LICENSE.txt requires credit ("Art by andbri"
  example) — correctly marked REQUIRED everywhere, and correctly
  noted as not used in the proof. Jstn LICENSE.txt explicitly bans
  raw art in a public repository — correctly flagged. NES licence
  (free personal/commercial, modify/recolor, no standalone
  redistribution, credit appreciated) matches. Cainos/Cozy terms
  match their NOTES/LICENSE. Raw-out-of-repo rule stated throughout;
  proof pieces are DO-NOT-COMMIT in `your_files/`, not in the repo.
- **Andbri sizes:** house_timbered 160×224 content 159×215,
  farm_gate 192×160 — as claimed.
- **Docs/skill:** decision tree present in WORKFLOW §19, HANDOFF §22,
  CURRENT "Asset role-check-first" (condensed). Skill
  `create-game-assets` role-check-first section present;
  `~/workspace/custom-skills/create-game-assets/SKILL.md` and
  `~/workspace/Eclipsia/studio/skills/create-game-assets/SKILL.md`
  are byte-identical (md5 `b2b40f0a…`). No new skill needed — covered.
- **Proof integrity:** scene 1280×720, pieces at 1× (script inspected:
  no non-integer scaling in scene; contact enlargements are integer
  nearest-neighbour; only transform is the disclosed 7° leaning-grave
  rotate). Edits are recolour/crop/combine only — no redraw disguised
  as edit. Not-done list (inn/sanctuary/gate/shrine/south stairs/
  cliff/waterfall/bowl+banner icons/smoke animation) is explicit.

## Defects — audit (fix in docs, do not block move-on)

- **D1. USE mislabelled:** `graves` (90) and `terrain_props` (92) are
  counted USE but list edits (crop/rotate/flowers; fence supplement,
  autotile setup). By the audit's own definitions they are EDIT-USE.
  Headline should read USE 0 / EDIT-USE 22, or define USE as
  "native, trivial crop only". Counts of no-custom (22) unaffected.
- **D2. Partial-custom wins counted whole:** `icons_ch1` contains 2
  custom draws (bowl, banner); `dash_afterimage` (85) derives from
  Elyra, who is CUSTOM and unlocked — it is not an independent
  no-custom win today. Both disclosed in text, but the "22 need no
  custom art" headline overstates by ~1–2 roles.
- **D3. Split roles counted once, favourably:** crater rim is
  CUSTOM(cliff)/EDIT-USE(built) counted CUSTOM in C, while
  `crater_set` is EDIT-USE in B citing "Struct cliffs" — TX Struct
  has built walls, not natural cliffs. Crater read depends on the
  custom cliff family; B and C must not both be budgeted as solved.
  Similarly switchback stairs CUSTOM-for-ΔE=1 is correct but the
  9/6 height split hides that 5 of 9 EDIT-USE are secondary/
  conditional (palisade, bridge, ramp, gate threshold, Millow/Veywatch).
- **D4. Borderline combines optimistic:** stone `Bridge` 72 and
  `Ramp` 72 assemble a missing silhouette from parts (arch+deck+rails;
  dirt autotile+AO gradient). AO/slope shading is drawing, not crop.
  They pass only as conditional, proof-gated verdicts — the proof
  (P3) does not yet clear the bridge. `house_two_storey` 72 accepts
  roof ~33% vs the 55–65% bible as "scored, not blocker"; that is a
  judgement call the user verdict must confirm. `smithy` 71 /
  `ford_gate` 72 conditions are correctly named.
- **D5. Part C slots are grid coordinates** (y17 x3–39, x11–12 y7…)
  from the superseded skeleton. Disclosed as span/rise measurements
  with re-measure owed, but the master README presents them as slots.
  No height EDIT-USE may be fitted until re-measured on the natural
  Watabou layout.
- **D6. Stale conflict remains live:** CURRENT truth-update still says
  "Custom-fit exception only: houses, Elyra/cast keyframes,
  gate/shrine/sanctuary, transitions" above the narrowing section.
  Conflict note exists, but the stale line should be struck/annotated
  in place; same for WORKFLOW §17 category list.
- **D7. Minor:** `brute` counted CUSTOM though unconfirmed (inflates
  custom); `portraits_side` cites a repo licence for a non-existent
  asset; townsfolk flip fit-after (>70) never stated numerically.
- **D8. Minor:** partA says Cainos Icons 108× 32×32; library NOTES
  say 107 PNGs. Fix the count.

## Defects — proof (candidate demonstration, not final art)

- **P1. Scene too empty/sparse** to prove neighbour/terrace context:
  flat painted lane/river/square ellipse, two cottages, one stall.
  Disclosed as proof composition, but it repeats the user's earlier
  "town way too empty" verdict and weakens every in-situ claim.
- **P2. Identical cottages:** second plot is a flip/tint of the first,
  against the audit's own "neighbours varied, not identical row".
  Variety (two-storey/smithy/inn massing) is unproven in situ.
- **P3. Bridge reads as aqueduct slab:** flat grey deck, brown
  backing rectangle in arches, fence rail on one side only, 176px
  piece vs 128px slot span, abrupt ends. Conditional 72 not cleared
  by this proof; needs a second attempt (deck texture/edge, both
  rails, bank seats, under-shadow) or reclassify CUSTOM per audit rule.
- **P4. Retaining wall / plinth placement:** wall segments float as
  straight strips with gaps at jogs, no end caps/corners, ground
  barely changes level across them; fence strip floats above the
  wall line. Plinth overlaps cottage base and partly blocks the
  door; door step alignment unclear at game size. Scene also pastes
  the raw wall segment, not the outline-softened piece.
- **P5. Smoke nearly invisible** and offset from the chimney;
  single frame, animation unproven (disclosed). Stall keeper absent
  (slot requires keeper behind counter); stall goods are green blobs,
  goods swap not done (disclosed).
- **P6. Telegraph is a corner inset, not in-situ** arena proof;
  wedge variant unshown. Icons inset is fine as UI, but thread icon
  reads as scroll/bell at 32px.
- **P7. Contact sheet:** legible and honestly labelled; cell 11
  subtitle truncated ("vs door" cut). Townsfolk inset proportions
  (31 vs 48 vs ~53px door, integer 3×) are correct and persuasive.

What the proof does establish: retaining-wall/plinth/fence/graves/
stall/cottage-slate edits are visible at 1× game size, palette moves
toward Cainos muted, scale relationships (48px figure vs cottage
door vs stall) are sane, and no edit required redraw or non-integer
scale. That is enough to move on; it is not integration or final art.

## Blockers needing the user (production, not audit)

1. **Townsfolk scale — the big one.** Keep 48px cast family → Alba,
   Ford Trader + 7 town roles stay CUSTOM (NES = reference only).
   Accept ~31px NES townsfolk (Elyra taller/elegant above them) →
   those 9 flip to EDIT-USE immediately, family rule §2 breaks,
   `town_child` stays custom either way. Contact-sheet cell 11 is
   the decision visual. Production must not assume either side;
   in-situ proof at square/well beside Elyra owed either way.
2. **Cozy Village AI provenance.** Licence allows use; if the user
   rejects PixelLab-generated art on provenance, `house_cottage`
   and `smithy` fall back to CUSTOM (Andbri variants) and counts
   change. Cottage in the proof is Cozy — user verdict on the proof
   implicitly decides this; make it explicit.
3. **User look verdict on the proof itself** (candidate ≠ done),
   especially cottage slate colour, bridge read, and whether
   EDIT-USE houses are acceptable next to custom inn/sanctuary/gate.

## Recommendation

Move on (72 ≥ 70). Next, in order: (1) user calls townsfolk scale +
Cozy provenance; (2) fix D1/D6/D8 wording and strike stale CURRENT
line; (3) re-measure height slots on the natural Watabou layout
before fitting any height EDIT-USE; (4) bridge proof v2 or
reclassify; (5) in-situ proofs for the unproven EDIT-USE set
(two-storey, smithy, ford_gate, hearth_interior, ramp, palisade)
in named slots with neighbours — none is done without that +
user verdict.
