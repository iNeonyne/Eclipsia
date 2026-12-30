# 1 HUSK — candidate, final0 Gate0/18, QC+user verdict owed
KEEP (QC79, unchanged): idle 8-dir 48x64 anchor(24,59); walk S/SE/E/NE/SW/W/NW
6f each; attack SE 4f 76x64 anchor(38,59). 48px family, ~50px content, no red,
no crystals/weapon.
NEW image-gen (`new/`, same canvases/anchors): walk N 6f (completes 8-dir
walk), attack S 4f, attack N 3f (+idle_N_alt as recover), stagger 2, death
dissolve 2 (64x64 anchor 32,59). E/W/diagonal attack = mirror SE/S/N in
engine (untested). Timing: walk 6f@110ms, attack windup/active/recover per
combat canon enemy_swipe 0.65/0.18/0.70s with RED wedge snapshot at windup,
stagger 0.60s. Defects: attack S f2-4 near-identical, N stride subtle 1x,
idle mirrors palette drift (known QC79).
