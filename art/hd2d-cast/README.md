# HD-2D cast pack — lane C (NPC / enemy 2D sets) — CANDIDATE v1

Bigger 2D characters for 3D Briarford, built by **reusing existing art**
(`~/workspace/your_files/ch1-assets/cast_enemies_vfx_ui/` cast + enemies,
status usable there) — no new identity invention, no file duplicates
(every output is a transformed, hash-distinct derivative; source sha256
recorded per entry in `manifest.json`).

Playbooks used (finder first): **31** character design (silhouette/cast
family), **04** pixel textures (palette/texel discipline), **05**
rig/animation (shared family, counted animation bill), **17** enemy AI
(readability bounds — presentation only here, no AI).

## What's inside (25 entries)

| Group | Entries |
|---|---|
| Named NPC | `nia`, `maren`, `alba` |
| NPC | `millow_repairer`, `ford_trader`, `villager_woman/man/child` |
| Townsfolk variants (cloth recolor) | `townsfolk_woman_b/c`, `man_b/c`, `child_b/c`, `traveller_b`, `artisan_b` |
| Chapter 1 enemies | `enemy_swarm_husk`, `enemy_remnant_soldier`, `enemy_rusher`, `enemy_shield_remnant`, `enemy_caster`, `enemy_bruiser` |
| Boss | `boss_corrupted_remnant` + `phase66` + `phase33` (same scale all phases) |

- `sprites/<id>_s.png`, `variants/<id>_s.png` — one cell for all:
  **768×1024, foot row y=960**, binary alpha, chunky pixel grid
  (native texel = 4 stored px, nearest), **shared 160-colour palette**
  (`palette.png`/`palette.json`, equal sample per character so enemy
  browns don't starve NPC cloth). Adult sprite height 720–820 px
  (child 480, husk 460, boss 744) vs old 512×640 cells.
- `layers/<id>_{head,torso,legs}.png` — rig-ready horizontal bands with
  overlap, same cell coordinates (stack at 0,0 = sprite; band rows in
  manifest). For breath/sway cutout motion in-engine.
- `strips/<id>_{idle,walk}_test.png` — 4-frame **procedural TEST** strips
  (half-size cells 384×512): idle = breath bob, walk = bob + foot-anchored
  lean shear. Staging motion only, **not authored animation**.
- `emissive/<enemy>_emissive.png` — purple corruption + bright gold core
  extraction for enemies/boss (HD-2D lighting accent). NPCs: none needed.
  Existing normal maps stay with the source pack (not copied — no
  duplicates); regenerate normals from these cells at integration if the
  lit-Sprite3D route wants them.
- `manifest.json` / `manifest.csv` — registry: source + sha256, bbox,
  sprite height, world-height proposal, Sprite3D `pixel_size`, layers,
  strips, direction status.
- `contact_sheet.png` — all 25, alternating light/dark cells.
- `tools/build_hd2d_cast.py` (rebuild), `tools/validate_hd2d_cast.py`.

## Integration proposal (integrator lane owns the game edit)

- World heights (proposal, prove at gameplay camera): adults ≈1.95–2.10 m,
  Nia 1.85, child 1.25, bruiser 2.25, boss 2.45 — bigger-than-Octopath
  read matching MC lane (~2.45 m incl. halo). Per-entry
  `sprite3d_pixel_size = world_h / sprite_h_px` ≈ 0.00256–0.00264
  (boss 0.003293); foot pivot: offset so cell y=960 sits on ground.
- Texture filter **Nearest** (texel grid is deliberate); alpha-cut discard.
- The 8 staged town NPCs (`npc_staging.gd`) map 1:1 to the 8 base NPC
  entries; variants are extra town-life bodies, not replacements.

## Direction decision (proposal)

**NPC/enemy 4-dir, MC 8-dir.** Only **S (existing 3/4 front) is authored
in this pack**. N/E/W are **NOT RUN** — they need authored/generated
direction art per character (identity-checked), not mirrors. Mirror-flip
is allowed only as an E/W travel flip of the S sprite and must never be
labelled an authored direction. Authoring order suggestion: named NPCs
(Nia/Maren/Alba) → remnant soldier + husk (most-seen enemies) → rest;
boss last (mostly arena-facing). Until then billboard + procedural
idle/walk staging is the honest presentation.

## Honest status

- PASS: validator (cell/foot/binary-alpha/shared-palette/hashes/no
  duplicates/strips/layer-stack/emissive non-empty) — see report.
- PASS (maker visual check): contact sheet light+dark, silhouettes and
  cloth variants distinct, skin/hair untouched by recolors.
- NOT RUN: N/E/W directions, authored idle/walk/attack/hurt frames,
  in-engine Sprite3D capture at gameplay camera, device/FPS, Neonyne
  look verdict. Candidate only — not final, not integrated.
