# Elyra HD-2D 8-direction rig — Briarford proof

> **Historical candidate description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Wording below (incl. any skin-hands mention) describes this older candidate, not the current lock.

Candidate, not final, not integrated into gameplay. Neonyne direction
2026-12-28: HD-2D style liked, better/bigger 2D characters, start with
8 directions (more can be added later), crystals 2D not 3D, 3D MC model
stopped. Playbooks: 01 §11 (HD-2D), 05 §16D (2D rig), 30/31 (concept
identity), 25 (timing).

## What was built

- New concept-led 8-direction sheet (S/SE/E/NE/N/NW/W/SW), full health,
  white bob, red eyes, broken gold halo, purple scarf, bone panel,
  skin hands, no crystals baked into poses:
  `elyra_8dir_sheet_alpha.png`, contact sheet
  `elyra_8dir_contact_sheet.png`.
- Sliced into cutout rig parts per direction (cloak / leg_l / leg_r /
  torso / head) in `parts/` and copied to the game project at
  `Eclipsia-Godot/assets/characters/elyra_hd2d_8dir/` (49 PNGs incl.
  full poses + `crystal_shard_2d.png`).
- Rig: Skeleton2D + 6 Bone2D (hips/torso/head/cloak/legs) in a
  transparent SubViewport → Sprite3D `FIXED_Y` billboard, alpha-cut
  discard, contact blob shadow, in real Briarford (main scene).
  Walk pose = bone rotations (leg swing, cloak sway, head tilt, bob).
- **12 crystal shards are 2D sprites** orbiting in the same viewport,
  front/back z + scale/alpha by orbit phase. No 3D crystals.
- Bigger read: sprite ~3.05 m incl. halo, camera ortho 6.0 m for the
  proof shot (production 12 m would read ~half this height — camera
  decision still Neonyne's).
- Capture tool: `Eclipsia-Godot/tools/capture_elyra_hd2d_8dir.gd`
  (disjoint new file; main scene/gameplay untouched).

## Proof

- Real Blazium 0.9.149 renderer (Xvfb/llvmpipe), main scene Briarford:
  `HD2D bones=6 shards2d=12 dirs=8`, all 8 direction captures PASS
  1280×720 + hero PASS. Ortho 6.0 bigger-framing run verified;
- Pics: `briarford_hd2d_hero.png`, `briarford_hd2d_<dir>.png` ×8,
  `briarford_8dir_montage.png`, `elyra_8dir_contact_sheet.png`.

## Honest limits

- Parts are rectangle-masked slices of flat poses (overlap duplicates,
  no painted-under joints): small walk rotations only; large bends
  will gap/smear. Production needs layered re-authoring per Playbook
  05 §16D (hidden caps, mesh-deform cloak/scarf/hair).
- One idle/walk pose per direction; no run/dash/combat/hurt/death
  clips, no direction-switch hysteresis/lean yet, not wired to player
  movement/facing. ElyraProto capsule hidden only for capture.
- Purple cloak/scarf tails read stronger than lining-only in some
  directions; ear units small. Neonyne look verdict pending.
- Device/FPS/touch NOT RUN; gates HD1–HD5 / R2D1–R2D6 NOT RUN.
- Next: wire facing sector + walk cycle to movement, layered parts,
  combat poses, NPC template; 16 dirs later if wanted.
