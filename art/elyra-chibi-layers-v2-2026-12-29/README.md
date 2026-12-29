# Elyra chibi layers v2 (2026-12-29) — review fixes

Candidate only, not final, Gate 1A 0/18, user look verdict owed.
Source v1 `elyra-chibi-scarf-cape-layers-2026-12-29/` kept untouched.
Cell 108x162, pivot (54,157), 1px outline, 8 dirs, no weapon/VFX,
no size variants. Authored S/SE/E/NE/N; SW/W/NW exact flips.
Regenerate: `python3 make_chibi_layers_v2.py` · check: `--verify`.

## Fixed (maker measurements, independent QC separate)
- NE detached 217px piece removed (duplicate of cape); body exactly
  1 component/dir (asserted).
- Feet: bbox bottom max 157 in every
  idle/walk/run frame (clamp <=158, contact y<=157).
- Resampling blur gone: integer offsets + NEAREST only; semi-transparent
  px max/frame idle 0, walk
  0, run 0
  (was 613-1426).
- Halo redrawn binary-alpha, 1px outline, diamond pinned at ring
  topmost point, tilt capped 8deg, 2-3px hair gap, anchors in manifest;
  centroid jump between adjacent dirs max
  0.639px (was 6.8px).
- Cape shoulder yoke joins front panels to shoulders; per-direction
  anchors on cape material; back centre strips removed (N/NE/NW);
  flame tongues up inner cape edges (S, SE).
- Scarf tail every direction (S stub over shoulder to hip, N down back
  to waist, NE ramped, E/SE narrowed); scarf mass
  439-460px/dir;
  tail-root underpaint E/SE. Scarf lighter/more saturated, cape lining
  deeper so they no longer merge.
- Mirrors exact: max abs diff 0 for body/scarf/cape/halo/composite.
- Manifest counts measured from final PNGs (incl. halo/composite/
  shadow/dash), anim layout, authored/mirror flags, anchors; `--verify`
  assertion mode in the script.
- Spring maxima hard-capped in manifest (cape run 2.2px, scarf 1.5px;
  walk 1.6/1.0) inside the painted-under band; outline removed from
  underpaint band edge.
- Shadow redrawn fully inside cell; dash afterimage is now a labelled
  body-only S placeholder, removed from the general draw order.
- Transparent RGB = 0 in cells and sheets; idle GIF regenerated
  12f @190ms (walk 6f @140ms, run 8f @80ms), durations verified.
- Back view: second purple gem below open back removed, stray hip skin
  patch painted centre-panel colour (N/NE, NW by mirror).
- Black-mass separation: bare upper-arm skin widened 1px, glove cuff
  band lightened, dress/cape values lifted, 1px rim inside arm/leg
  edges. Hair top whitened, pointed back-hair tips added. Debris
  components <10px dropped from scarf/cape.
- Animation: cos(phi) asymmetry + phase offset (all S frames unique,
  asserted); squash 1-0.012cos2phi walk / 1-0.020cos2phi run with
  paste-y round(158-158*squash); run bob capped -4; halo follows bob
  (dy=round(bob*0.9+lag*0.5), capped +-2 walk / +-3 run);
  direction-aware springs lag=-facing*0.6amp+flutter0.4 at reduced
  amplitudes; per-facing sway, rotation 0.8deg walk / 1.4deg run about
  hips (54,110), run shear total 3px across band y115-135; idle feet
  planted with upper-body breath; GIF shadow scale/alpha by bob;
  stride/move speed in manifest (walk 28px/cycle, run 48px/cycle).

## Remaining / not decided
- Walk/run are spring/transform **placeholders, not limb animation** —
  true limb redraw still owed.
- B1 halo diamond colour stays purple — user verdict, not decided.
- B2 proportions ~3 heads — user verdict, not decided.
- B3 gold simplification — user verdict, not decided.
- Painted-under remains procedural; engine spring NOT RUN; Unity
  import/arena/device/FPS/touch/listening/playtest NOT RUN.
- Composite reconstruction from layers: max abs diff
  0 (asserted).
