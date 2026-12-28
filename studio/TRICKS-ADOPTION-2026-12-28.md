# Trick stack adoption audit — 2026-12-28

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.

Owner Playbook 52 §17; cross 41/54/24/43/69/102/115/117/118/21/15.
## Already using (verified in tree)
- MultiMesh: 23 refs in scripts/scenes. Visibility ranges: region_models,
  npc_staging, authored_dressing, player_proto, remnant_dummy, perf_budget.
- Occlusion fade: scripts/world/occlusion_fade.gd. Streaming:
  chunk_streaming/model_streaming/resource_streaming.gd. Pooling:
  combat_vfx pools, telegraph_pool, light_budget omni pool.
- LOD1 files: 48 in models-p0/models-ch2; Elyra LOD1 exists (old build).
## Start using now (tickets, disjoint from town/model lanes)
1. TOWN: per-chunk MultiMesh x LOD for trees/fence/crates/grass; merge
   static same-material props per chunk; HLOD proxy + backdrop cards for
   far Briarford/Aldenmere; worst-view draw-call audit (TRK1).
2. MODEL: Elyra dialogue-density vs gameplay-density swap, same rig/
   materials; atlas/trim audit (target <=5 zones); vertex-colour AO/
   variation; shader-mask damage state, no duplicate mesh (TRK2).
3. CAST/ENEMY: pooled spawns + visibility-range LOD + instance-colour
   variants; blob/fake shadows before extra dynamic lights.
4. PROOF: device FPS town+Elyra+enemies (TRK3) — NOT RUN, gate for
   shipping 100k density vs LOD.
## Sources
https://docs.xogot.com/documentation/xogot/optimizing_3d_performance/
https://slicker.me/godot/mobile-optimization.html
https://mlh.forem.wtf/eviston/how-to-build-a-forest-in-godot-4-that-doesnt-kill-your-fps-multimesh-lod-and-visibility-ranges-1oi6
https://3dmodelingservice.com/mobile-game-3d-assets/
https://www.waitheregames.com/game-dev-wisdom/blender-model-in-unity
