# Elyra cycle17 loader dry-run report

Verdict: **PASS** (manifest/loader-contract simulation; engine playback NOT RUN, nothing adopted)

- Animations: 41  Frames: 211  Checks: 47/47
- VRAM est. (RGBA8+mips): resident 1 idle pose+walk+static+halo 57.0 MiB; streamed attack 16.5 MiB; all pages 105.5 MiB

## Framing measured (runtime cell alpha bbox)

- idle: top>=6 bottoms=[374, 375]
- walk: top>=6 bottoms=[369, 370, 372, 373, 374, 375, 376, 377, 378]
- attack_dual: top>=55 bottoms=[367, 368, 369, 370]
- static: top>=8 bottoms=[368]
- halo_damage: top>=8 bottoms=[34, 35, 37, 38]

## Errors

- none

## Proposed atlas pages (do not exist; adoption-gated)

- `res://assets/characters/elyra_cycle17/atlas/elyra_attack_dual_body.png` 2816x384 (5.5 MiB w/mips) anims=1
- `res://assets/characters/elyra_cycle17/atlas/elyra_attack_dual_trail.png` 2816x384 (5.5 MiB w/mips) anims=1
- `res://assets/characters/elyra_cycle17/atlas/elyra_attack_dual_weapon.png` 2816x384 (5.5 MiB w/mips) anims=1
- `res://assets/characters/elyra_cycle17/atlas/elyra_halo_damage.png` 1280x1152 (7.5 MiB w/mips) anims=3
- `res://assets/characters/elyra_cycle17/atlas/elyra_idle_a_body.png` 1024x3072 (16.0 MiB w/mips) anims=8
- `res://assets/characters/elyra_cycle17/atlas/elyra_idle_b_body.png` 1024x3072 (16.0 MiB w/mips) anims=8
- `res://assets/characters/elyra_cycle17/atlas/elyra_idle_c_body.png` 1024x3072 (16.0 MiB w/mips) anims=8
- `res://assets/characters/elyra_cycle17/atlas/elyra_static_body.png` 256x1152 (1.5 MiB w/mips) anims=3
- `res://assets/characters/elyra_cycle17/atlas/elyra_walk_body.png` 2048x3072 (32.0 MiB w/mips) anims=8
