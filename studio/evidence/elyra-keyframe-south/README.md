# Elyra south idle keyframe candidate (2026-12-28)

ONE keyframe only: south idle f0. Candidate, NOT final, NOT integrated.
User look/identity verdict: NOT RUN (pending Neonyne).

- Master: `elyra_idle_s_f0_512x768.png`, cell: `elyra_idle_s_f0_256x384.png`
- Layers (master+cell): body / scarf / halo / core(empty, front) / weapon(empty, idle) / effects(empty)
- Fixes vs cycle20: halo redrawn as clean thin gold ring, transparent interior (no black disc);
  crimson irises repainted after palette quantize; neutral rim outline for dark-bg separation;
  true layer split with exact recomposite; feet bottom 736 master; 117 colours, palette file 128.
- Validator: `sprite_validator.py <master> layers/*_512x768.png --tier elyra --master
  --no-directions --mc-ready --palette palette_keyframe.json` => PASS (7 files).
- Source: image-gen edit from turnaround reference + cycle20 south idle, green-keyed,
  processed by `build_keyframe.py`. Raw gen kept in this folder.
- Known limits: single direction/frame only; eyes read dark-red at cell size; scarf layer is
  colour-separated (dark scarf shadow partly in body underpaint); no artist-review/integration yet.
