# Ground overhaul — independent reviewer scoring sheet

Reviewer (must not be the ground maker/integrator): __________
Date: __________  Capture set revision/date: __________
Tree frozen during capture? Y/N   Water frozen t=0? Y/N
Before/after same-camera pairs available: briarford-market only /
others: __________ (legacy context ≠ pair)

Score each fixture/board 0–3 per row: **0** fail (grid/repetition/
broken transition visible at phone size), **1** weak (visible on
inspection), **2** pass (holds at 50% + grayscale), **3** strong
(holds at 100%, handcrafted read). Any **0** on a bold row rejects
the set regardless of averages. Evidence = fixture id + derivative
(colour/50%/gray) for every 0/1.

## Per-fixture scores

Fixtures: briarford-market, briarford-ford-stream, millow-yard,
millow-millrace, millow-fields, veywatch-parade,
battlefield-crater-approach, battlefield-clearing, sanctuary-court,
graves-pocket, aldenmere-shelf, banner-road, corruption-front,
wilds-spire-rocky, briar-marsh. Boards: S1–S5 (+S6 if built).

| Criterion | What to check | Score 0–3 | Evidence / notes |
|---|---|---|---|
| **Grid visibility** | Tile diamonds/rows readable as a lattice; axis-aligned material rectangles without built cause; checkerboard mixing | | |
| **Repetition** | Same tile/prop silhouette stamped; distinctive ≤1, major ≤2 per frame; variant interiors actually differ | | |
| Material definition | Grass/dirt/cobble/plaza/rock/marble read as different substances, not recolours; surface shading/grain per family | | |
| **Transitions** | Declared edge type per pair; intermediate chain (cobble→packed→grass, deep→shallow→silt→bank); convex/concave/pinch/T/three-material corners; width varies with cause | | |
| Depth / elevation | Cliff/skirt/stairs read as height; contact + cast shadows consistent; ground darker/quieter than actors; not flat | | |
| Pixel density | 256 PPU consistency vs props/characters; no upscaled-legacy softness; edge pixels match, no seams/fringe | | |
| Perspective | 2:1 diamond discipline; lighting direction consistent across neighbours; no flipped directional wear/flow | | |
| Composition / hierarchy | Dominant 60–75% / support 20–30% / accent ≤10%; one focal landmark; route readable without HUD | | |
| **Combat readability** | Quiet ground in arenas; telegraph/Elyra/enemy identifiable over every material at 50% + grayscale; no hazard-coloured decoration without a rule | | |
| Palette semantics | Purple = corruption/lining only; red = danger/heraldic; white crystals Elyra's; corruption has front/core/history, not scattered decals | | |
| Water agreement | One system: surface/bank/bed/flow/collision edge agree; crossings readable without signs; still vs moving water distinct | | |
| Believability | Streets connect naturally; buildings grounded with foundations/thresholds; open space justified; terrain shapes layout; handcrafted, not grid-generated | | |

## Derivative checks (tick per fixture set)

- [ ] 50% (1200×540): route, landmark, Elyra, telegraph still read
- [ ] Grayscale: road hierarchy ranks correctly; route/hazard/safe
      separate by value/shape; dominant material still dominant
- [ ] 100% colour: seams, fringe, corner junctions, repetition count
- [ ] Before pair (briarford-market): improvement is in the ground,
      not camera/props/lighting changes

## Verdict

- [ ] **Reject** — superficial improvement / decoration over flat
      grid / any bold-row 0. Exact failures: __________
- [ ] **Candidate pass** — ground system holds in editor captures;
      final still owed: independent playtest + device proof
      (ASTC/readability/thermal), S6 board, snow/sand scope note.
- [ ] **Final** — only with consistency + measured rubric +
      in-engine playtest + device proof where applicable all done.
      (Editor captures alone can never tick this box.)

Ranked fix list (fixture, criterion, exact change):
1. __________
2. __________
3. __________

Renderer/perf note from capture log (active/merged counts):
__________
