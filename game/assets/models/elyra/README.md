# Elyra HQ optimized (candidate, cycle2 lane A)

Source: `your_files/elyra-mc-full-health/elyra_mc_full_health_hq_rigged.blend`
(346,456 tris / 206 objects). Rebuild: `build_elyra_hq.py` (Blender headless,
`-- lod0|lod1`). Proof: `tools/capture_elyra_hq.gd` (Xvfb+opengl3, internal QC).

- `elyra_hq.glb` LOD0: 29,839 tris, 2.26 MB, 1 skinned mesh / 12 surfaces,
  textures ≤1024 (JPEG q88 embedded), 21 bones, idle/walk/dash.
- `elyra_hq_lod1.glb` LOD1: 11,341 tris (38% of LOD0), 1.14 MB, textures ≤512.
- Decimate-collapse per object (silhouette/detail protected: hair, cloak, face,
  halo, filigree, crystal), then joined to one mesh; vertex groups preserved.
- Facing -Z, feet at origin, ~1.79 m incl. halo (player_proto contract).
- Shards NOT baked in (separate shard rig per contract); chest crystal kept.
- Sockets (bone-parented Node3D): socket_hand_L/R, socket_chest,
  socket_shard_orbit (behind chest), socket_head.
- walk/dash recreated from rig_hq.py (only idle had survived in the .blend).

Proof PASS: Blazium import; proto has_visual+has_lod1, stats 1 mesh/29,839 +
LOD1 11,341; 5/5 sockets at expected positions; anims dash/idle/walk;
captures `.qc/elyra_hq_socket_idle.png` + `_walk.png` (front, markers visible,
walk stride deforms cleanly). NOT RUN: device/FPS, dash pose capture, LOD
distance swap in arena, independent QC / final verdict.
Note: proto shard rig renders as oversized white bars in capture — separate
lane, not part of this model.
