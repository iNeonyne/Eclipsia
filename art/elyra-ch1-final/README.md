# Elyra Chapter 1 — 8-dir 256x384 animation set (candidate)

> **Historical candidate description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Wording below (incl. any skin-hands mention) describes this older candidate, not the current lock.

Playbooks used: 05-rig-animation, 25-animation-combat-feel (via find_playbook.py).
Identity from approved elyra-8dir rig layers: white bob, red eyes, broken gold halo,
purple scarf/lining, black armour dress, tattered cloak, skin hands, no blue.
No 3D MC. Not integrated into town/quest scenes (disjoint folders only).

## Contents
- 12 actions x 8 dirs (s,se,e,ne,n,nw,w,sw) = 96 animations, 376 frames, cell 256x384, feet baseline y=368, pivot (128,368)
  - idle 4f, walk 4f, run 4f, dash 3f, hurt 3f, talk 4f
  - attack_dual 4f, attack_sword 4f, attack_scythe 4f, ultimate 6f, kneel 3f, death 4f
- atlas/elyra_<anim>_body.png — per-action body atlas (cols=frames, rows=8 dirs), rim light + AO baked
- shards/elyra_<anim>_shards.png — SEPARATE shard layer, exactly 12 white 2D crystals per frame,
  assembling orbit -> Dual Blades / Sword / Scythe crescent / ultimate ring; dash trail, hurt scatter, kneel low orbit, death ground scatter
- shards/crystal_shard_2d.png + elyra_shard_forms.json — 376 entries x 12 shard transforms (x,y,rot,scale) for runtime assembly
- emissive/ + shadow/ — per-action emissive (halo gold/red eyes/shards) and contact-shadow atlases (anti-flat)
- rig_layers/ — 8 dirs x halo/head/scarf_cloak/torso/legs/leg_l/leg_r/shards cutouts
- elyra_body_spriteframes.tres / elyra_shards_spriteframes.tres — 96 anims each, names <anim>_<dir>
- elyra_rig.json, manifest.json, build_elyra_ch1.py (reproducible builder)
- elyra_ch1_preview.png (SE all actions), frames_preview/*.gif, elyra_ch1_engine_capture.png (real Blazium)
- Project copy: ~/workspace/Eclipsia-Godot/assets/characters/elyra_ch1/ (+ elyra_ch1_capture.tscn/.gd proof scene)

## Proof
- Blazium 0.9.149 headless --import: PASS (exit 0)
- Capture scene run (xvfb, 2048x1536): PASS — ELYRA_CH1_MISSING_ANIMS=0, BODY_ANIMS=96, capture saved
- Shard data validation: 376 entries, all exactly 12 shards: PASS
- Device / in-town integration / Neonyne verdict: NOT RUN

## Honest limits
- Procedural rig-layer motion (bob/lean/cloak sway/leg L-R split/head/halo), NOT hand-redrawn
  limbs per frame; walk/run leg cycle is subtle, arms are not separately articulated.
- Purple cloak tails stronger than lining-only (inherited from source sheet).
- Scythe reads as shard crescent arc, not a solid scythe (by design: countable shards).
- Kneel/death are squash/fall transforms, not bespoke poses. 16-dir NOT done (stretch, QC-gated).
- Atlases are large PNGs (~45 MB project folder incl. emissive/shadow); compress/ASTC before APK.
- Candidate only — Neonyne look verdict pending; not final.
