# Elyra cycle22 lane A — south ready-stance keyframe with dual daggers (2026-12-28)

ONE keyframe only: south ready stance f0, short dual crystal daggers held
blades down-outward. Candidate only, NOT final, NOT integrated.
User look/identity verdict: NOT RUN (pending Neonyne).

- Master `elyra_ready_s_f0_512x768.png`, cell `elyra_ready_s_f0_256x384.png`
  (nearest partition; cell recomposite == downscaled master, asserted in build).
- Base: body/scarf/halo/core layers byte-identical to
  `studio/evidence/elyra-keyframe-south/` (all identity locks inherited:
  white bob, crimson eyes, thin gold halo transparent interior, purple
  scarf+lining, black dress minimal gold, no centre panel, black hems,
  bare upper arms, thigh boots, no ear/chest core/floating crystals).
- Weapon layer: cycle21-b dagger design (`elyra_dual-dagger_reference_512x384.png`)
  mirrored outward-down at 0.95 scale — faceted grey crystal blade, glowing
  white cracks, gold guard+pommel, black grip — seated so each grip crosses
  the black glove fist, with three gloved finger-wraps painted over each grip
  (in weapon layer) for exact grip contact. Effects layer: pale glow pixels
  flanking the white cracks (115 px master).
- Layers master+cell: body/scarf/halo/core(empty, front)/weapon/effects.
  Composite order body→core→scarf→halo→weapon→effects; exact recomposite
  master and cell (0 diff px).
- Measurements (master): bbox (78,18,421,736), feet bottom 736 (cell 368);
  126 colours used (<=128), palette file exactly 128 incl. body underpaint;
  binary alpha {0,255}; purple 10,179 px = 9.11% of opaque (<15%);
  blue-core front 0 px; halo interior alpha 0 at (256,34); crimson 29 px;
  weapon 8,147 px, weapon∩body overlap 3,047 px (grip contact zone).
- Validator: `python3 tools/studio/sprite_validator.py <master> layers/*_512x768.png
  --tier elyra --master --no-directions --mc-ready --palette palette_ready.json`
  => PASS (7 files). Cell composite standalone `--tier elyra --no-directions
  --palette palette_ready.json` => PASS. (Cell layers individually are not
  character sprites and are not validator-passed standalone, same as prior packet.)
- Previews: dark/light/checker, grip left/right zooms, face zoom, layers sheet.
- Rebuild: `python3 build_south_daggers.py`. Pixel Snapper not used; Unfaker
  not needed (no fake-pixel cleanup; nearest partition only).
- Known limits: pose is the idle stance + held daggers (no arm re-pose);
  finger wraps are painted bands over the grip, original glove fingers partly
  covered; single direction/frame; eyes dark-red at cell size (inherited).
