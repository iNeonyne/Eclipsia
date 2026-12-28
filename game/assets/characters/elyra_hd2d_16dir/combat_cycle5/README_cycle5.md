# Elyra 16-dir combat intermediates — cycle 5 (candidate)

Disjoint stretch, no main/controller edits (Elyra integration ran in
parallel). Playbooks: 05-rig-animation §16D.5 (16-dir sectors, turn
lean), 25-animation-combat-feel (startup/active/recovery), 70 shard
forms, 41-asset-pipeline-import-validation (compression).

## What landed
- Combat odd-sector atlases derived from the baked set the controller
  drives (`elyra_ch1`, 256×384 cells, feet pivot 128,368, body +
  separate 12-shard layer): `elyra_<action>_<layer>_odd.png` for
  attack_dual / attack_sword / attack_scythe (4f), ultimate (6f),
  hurt (3f); rows = 8 odd dirs (sse, ese, ene, nne, nnw, wnw, wsw,
  ssw), cols = frames. Derivation: turn-parallax from the previous
  even neighbour about the feet pivot — body leans/shifts toward the
  intermediate facing, shard layer leads further so the arc swings
  ahead of the body, slight x-foreshorten. Candidate art; painted
  16-dir combat rows replace these 1:1 (same anim names).
- `elyra_combat_odd_body_spriteframes.tres` /
  `elyra_combat_odd_shards_spriteframes.tres`: 40 anims each
  (`<action>_<odd>`, fps/loop matching elyra_ch1), integrator-ready.
  Integrator: when sector is odd and action is combat, point layers
  at these SpriteFrames; even sectors keep elyra_ch1 rows. Locomotion
  odd rows are cycle-4 parts / not in this lane.
- Source body atlases for the 3 attacks are byte-identical in
  elyra_ch1 (shard layer differentiates forms), so sword/scythe body
  anims alias `elyra_attack_dual_body_odd.png` — no duplicate files
  (−5.7 MB). Painted per-form bodies restore per-action files.
- `scripts/hd2d/combat_pose.gd` (`Hd2dCombatPose`, pure logic):
  attack_pose(form 0/1/2) / hurt_pose / ultimate_pose / phase_at /
  frame_index. Timing seeds = hd2d-combat table (dual 75/90/115 ms,
  sword 130/120/190, scythe 220/160/320, ultimate 420/260/520, hurt
  320; proposals, not canon). Fields mirror run_dash_pose.gd
  (bob/lean/leg_swing/cloak_swing/squash/blob_scale) + shard_lead_px,
  smear_scale (ultimate: ring scale), flash (hurt). Odd sectors lean
  ×1.15. Scythe startup moves shard_lead from frame 1 (25 §3).
- `preview_cycle5_combat.png` (+ `.jpg` share copy) /
  `preview_cycle5_sse_combat.gif`: PIL composite (NOT engine capture),
  active frame per action × odd dir, body+shards, feet line marked.
  Inspected: odd sectors read between neighbours, forms distinct
  (dual 6+6 / sword blade / scythe crescent / ultimate ring / hurt
  scatter+red), feet planted. Dual/sword shard blades read fairly
  solid — inherited from baked elyra_ch1, not introduced here.

## Compression (8-dir RGB-noise trick, disjoint-safe)
Controller/main no longer reference `elyra_hd2d_8dir` parts (cycle-2
retarget to elyra_ch1); only the capture tool and crystal_field_2d
(shard png) read them. Applied in place with atomic per-file rename:
zero RGB+alpha where alpha<8 (invisible under alpha_cut DISCARD 0.5),
visible pixels (alpha≥8) verified byte-identical before each replace.
49 PNGs: 26,476,487 → 9,522,949 B (−64.0%, lossless-visible). No
backup kept (noise under transparency has no value; delete-don't-
archive). Alpha 8–127 fringe deliberately preserved (not zeroed to
the 0.5 discard threshold) so blending reuse stays intact.
Note: elyra_ch1 atlases still carry some transparent RGB (attack_dual
body ~2.2% of transparent px) — NOT touched, integration lane owns
them live; same trick there is integrator's call.

## Rebuild
`python3 tools/build_16dir_cycle5.py` (full; slow under parallel load,
~5 min) · `--finish` (tres+preview from landed atlases) ·
`--compress-only` (idempotent) · `--no-compress`.

## Proof / NOT RUN
- PASS: combat_pose.gd parse (Blazium 0.9.149 --check-only, exit 0);
  both tres 40/40 unique anims, all ext paths exist; 272 atlas cells,
  0 near-empty; 8-dir transparent-RGB noise remaining = 0 files;
  preview visually inspected (above).
- NOT RUN: engine capture of odd combat rows in town (needs
  integrator hook), .import generation (next Blazium import),
  device/FPS, hitbox/arc fit, Neonyne look verdict. Candidate only.
