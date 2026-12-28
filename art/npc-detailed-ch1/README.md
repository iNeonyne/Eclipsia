# Eclipsia Ch1 — Detailed NPCs (candidate)

Status: **candidate only — QC / Neonyne look verdict pending.** Not final, not integrated.
Playbooks used: `31-character-design.md` (silhouette/shape language, Elyra identity reservation),
`47-ambient-npc-town-life-companion.md`, `67-dialogue-portraits-expression-art.md`
(portraits decision-blocked there; these are proof candidates per this task, not adopted canon).

## Design
Six new Briarford NPCs matched to Elyra v3 (`elyra-2d-mc-v3`) rendering: tall proportions,
HD-2D pixel detail, volumetric anti-flat shading, dark outlines — with distinct silhouettes/palettes
and none of Elyra's reserved identity (no white bob/red eyes/gold halo/purple scarf/black armour/shards):

| NPC | Silhouette | Palette | Role read |
|---|---|---|---|
| shrine_keeper | round, robe cone, lantern staff | teal/cream | elderly shrine keeper |
| guard_captain | square, pauldrons+shield+spear | steel/burgundy, auburn ponytail | Briarford guard |
| innkeeper | big round belly, tray | rust/brown apron | inn/bakery |
| scout_cartographer | lean triangle, mustard cloak, map tube | mustard/green | scout/guide |
| smith | very wide square, hammer+goggles | olive/soot leather | repair/smith |
| messenger_boy | small child scale, cap+satchel | teal/green/cream | messenger |

## Files
- `sprites/npc_<name>_<dir>.png` — 256x384 transparent, bottom-anchored (feet ~y378).
  Dirs: s, se, e, ne, n, nw, w, sw. Adult heights 322–352px in frame (Elyra-scale), child 258px.
- `sprites/npc_<name>_8dir_atlas_256x384.png` — 1024x768, order s/se/e/ne / n/nw/w/sw.
- `sprites/npc_<name>_idle_0/1.png`, `_talk_0/1.png` — S-facing bob/tilt frames.
- `portraits/npc_<name>_portrait_384.png` + `_portrait_talk_384.png` — 384x384 transparent busts.
- `src/` — generated source sheets (front/east/back/portraits).
- `npc_detailed_ch1_preview.png` — contact sheet vs Elyra on dark/light + directions + portraits.
- `manifest.json` — file index.

## Limits (honest)
- S/E/N are generated views; **SE/NE are shear-derived approximations** and W/NW/SW are mirrors —
  usable for direction coverage, not hand-authored 8-dir art. Asymmetric props flip on mirrors.
- Idle/talk are transform frames (bob/tilt), not redrawn mouth/hand animation.
- White-background keying may leave faint edge fringing on cream/white details at some zooms.
- No walk cycle, no Blazium import/capture, no device test — NOT RUN.
- Names/roles are design proposals, not canon; writers/Neonyne decide identity.

## Cycle 2 (2026-12-28)
Playbooks via finder: `41-asset-pipeline-import-validation.md`, `47-ambient-npc-town-life-companion.md`, `25-animation-combat-feel.md`.
Script: `cycle2_npc.py` (refuses rerun — defringe is not idempotent). Preview: `npc_detailed_ch1_cycle2_preview.png`.
- **Defringe (in place, all 8-dir sprites + portraits; idle/talk/atlas regenerated from defringed art):**
  white unmultiply on semi-transparent pixels + alpha trim ≤18 + 3px colour bleed into transparency.
  Light semi-transparent pixels roughly halved per NPC (exact before/after in `manifest.json` → `cycle2.defringe_stats`);
  remaining light semi pixels are mostly legit cream/white detail. Halo visibly reduced on dark (preview zoom).
- **Walk-bob:** `sprites/npc_<name>_walk_<s|se|e|ne|n>_<0-3>.png` (120 files, 256x384) — 4-frame
  contact/passing bob+sway+tilt+squash anchored at feet, amplitude scaled by NPC height. Legs NOT redrawn.
  W/SW/NW walk = `flip_h` of E/SE/NE animations (no duplicate mirrored files).
- **SpriteFrames:** `spriteframes/npc_<name>_spriteframes.tres` ×6, 25 animations each:
  `idle` (2f,2fps), `talk` (2f,4fps), `dir_<8dir>` (1f), `idle_<8dir>`, `walk_s/se/e/ne/n` (4f,8fps),
  `portrait`, `portrait_talk`. ext_resource paths assume the folder is copied to
  `res://assets/npc_detailed_ch1/` — integrator remaps if placed elsewhere.
- **Limits:** SE/NE still shear-derived, W/NW/SW mirrors, idle/talk/walk are transforms not redrawn animation,
  no Blazium import/capture, no device test — NOT RUN. Candidate only, Neonyne verdict pending.

## Cycle 3 (2026-12-28)
Script: `cycle3_npc.py`. Preview: `npc_detailed_ch1_cycle3_preview.png`.
- **Baseline reanchor copies (originals untouched):** `sprites_y368/` (192 sprites + 6 regenerated
  8-dir atlases) + `spriteframes_y368/` (6 .tres, paths remapped to `sprites_y368/`, portraits
  unchanged). Uniform **−10px** shift: nominal alpha bbox bottom (exclusive) **378 → 368** for all
  8-dir + idle_0; idle/talk/walk relative bob offsets preserved exactly (pixel-shift verified,
  no top clipping — min top 17→7). Innkeeper talk_0 tilt dip 379→369 preserved, not flattened.
- **Temp Blazium load proof PASS:** disposable project in `/tmp/npc_cycle3_proof`, folder copied to
  `res://assets/npc_detailed_ch1/`, Blazium 0.9.149 headless import exit 0 + `cycle3_proof.gd` load
  run exit 0: **12/12 SpriteFrames** (original + y368 × 6 NPCs) load, 25 animations each,
  44 total frames each, 0 bad textures, idle texture 256×384. Full log: `cycle3_blazium_proof.log`.
- **Limits unchanged:** SE/NE shear-derived, W/NW/SW mirrors, transforms not redrawn animation,
  not integrated into main project (no main edits), no device test — candidate only, verdict pending.
