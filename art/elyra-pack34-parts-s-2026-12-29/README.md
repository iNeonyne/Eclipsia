# Elyra pack34 parts S — candidate 2026-12-29

Redo using ONLY user-sent pack34 parts (`Elyra_360_Modular_Art_Pack_34_io2x.zip`); reference image NOT used. Candidate only, not final/rig-ready, Gate 1A 0/18, user look verdict owed.

13 transparent parts in `parts/`, master 512x768, ground pivot (256,744), `manifest.json` with source part, bone, draw order, rect, pivot_master, pivot_in_part.
Selection: cape L/R = part_039 split halves, legs part_130/131, torso part_070, pelvis/centre part_133, upper arms/gloves = part_089/090 split top/bottom, scarf part_059, head part_006, halo part_003.
Alpha threshold-cleaned (fringe reduced, opaque cores), detached shards removed by largest-component filter on cape/pelvis, rounded joint discs added as painted-under approximation (median colour, not hand-painted). Regenerable via `make_parts.py` (expects pack34 extracted to /tmp/pack34).

Honest flaws / mismatches:
- Cape is pack34 large bell/panel purple-lined cape, NOT chained ribbon cape and NOT reference cape panels; split halves share centre seam.
- Bare upper arms not separate in pack34: arms are dark sleeve/glove pieces, merge with cape/torso, arms-visible only partial.
- Torso part_070 has extra chest gem (lock: one waist gem); halo diamond purple.
- Scale mismatch in source: chibi head vs slender torso/legs; assembly normalized by eye, proportions ~3 heads.
- Painted-under is disc approximation; neighbour slices / flat cuts remain at some joints; hand cleanup in Krita/Pixelorama still needed.
- S direction only; no SE/E/NE/N matched sets, no Unity 3D-rig/animation/device proof — NOT RUN.
