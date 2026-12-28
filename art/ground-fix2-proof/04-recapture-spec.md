# Same-camera before/after recapture spec (R1)

## Canonical camera (unchanged from benchmark fixtures.json)

- 2400×1080, ortho half-height 6.0, iso camera rule
  `GroundToRender(focus, band) + (0,+1.2)`, z=-10.
- Elyra at focus + (-1.2,-1.6) unless fixture overrides; same
  facing/idle frame both sides; day stage, no dialogue/night.
- Animated water frozen at t=0 (pin harness time; note in sidecar).
- Derivatives per capture: colour + grayscale + 50% nearest
  (1200×540). Sidecar JSON per capture.

## Before/after definitions (honesty)

- **fix2 after**: new captures on frozen round-2 revision.
- **fix1 before**: existing `ground-overhaul-benchmark/after/*`
  captures (fix round 1). Pair label: `fix1 → fix2`.
- **Original before**: only Briarford market has a true
  pre-overhaul same-camera pair. 13 fixtures have no canonical
  original — retired, never fabricated or substituted with
  legacy screenshots at different ortho/focus.
- Never overwrite a before file. New outputs to a fresh folder
  (suggest `ground-overhaul-benchmark/fix2/`), naming:
  `<fixture-id>__fix2__candidate.png`,
  `before-after-<fixture-id>__fix1-fix2__candidate.png`.

## Fixture list (15 + showcase, focus/band from fixtures.json)

briarford-market (42,-32), briarford-ford-stream (50.7,-31.5),
millow-yard (-42,-30), millow-millrace (-51.9,-24),
millow-fields (-36,-36), veywatch-parade (44,29.5),
battlefield-crater-approach (7,1), battlefield-clearing (0,27) b2,
sanctuary-court (16,13) b1, graves-pocket (6,-37.5),
aldenmere-shelf (12,56) b1, banner-road (42,-16),
corruption-front (-44,40), wilds-spire-rocky (-31,8.5) b1,
briar-marsh (50.6,-51); showcase S1–S6 + S2/S6 detail shots.

## Restaging fixes required this round (re-review defects)

- Elyra out of the water channel in millrace + marsh fixtures.
- Millow yard: Elyra on ground, not stall/wagon (regression).
- S5 rebuilt in production art (slope/cliff/stairs/foundations);
  grey slabs = fail, do not recapture slabs as proof.
- S3 roads: bent ribbons, flared junction/apron, continuous
  desire/service routes — capture must show junction as a place.
- S4: no straight white foam lines, no marsh checker rectangle.
- S1: dirt/marble/rocky fields at ortho 6.0 **and** close 3.5;
  tuft habitat visible (none on marble/paving).

## Sidecar fields (per capture)

Fixture id, focus, band, ortho, Elyra ground pos/facing, freeze
stamp, magenta px, per-view renderer + ground-group counts,
materials present, staged/unstaged, before-pair reference.
Session-cumulative counts are not acceptable (re-review residual).

## Verification before reviewer handoff

- [ ] Count: captures = fixtures+showcase+details; derivatives
      = 2×; sidecars = 1×. No missing/extra.
- [ ] Contact sheets regenerated last; mtime check vs captures.
- [ ] Briarford pair diff metrics recomputed (change signal only,
      not a quality verdict — say so wherever quoted).
- [ ] Spot-open 5 captures visually vs their fix1 counterparts;
      framing identical (focus/ortho/Elyra) or pair is invalid.
