# MC-03 Elyra engine import/capture SPIKE (disposable, NOT integration)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Real Blazium 0.9.149 renderer, Xvfb + Mesa llvmpipe (OpenGL Compatibility),
1280x720. Script: `Eclipsia-Godot/tools/capture_elyra_spike.gd` loads both GLBs
from external paths via GLTFDocument — nothing copied into the project, main
scene/player untouched. Lighting copied from `scenes/main.tscn` (bg, ambient,
sun basis/energy, filmic tonemap, shadows); ground is plain stone-coloured
planes, NOT Briarford geometry. Camera: pitch -35.264 / yaw 45 / ortho 12 m
(gameplay), ortho 2.6 m close-ups same angle, perspective dialogue framing.
GLB faces -Z in-engine; model yawed 180 to face cameras.

## Result: PASS import + capture (both GLBs)
- Gameplay: append/generate OK, 219 nodes, 67 mesh instances, 78 surfaces,
  47,618 tris, 44,391 verts, 24 materials, 149 bones, shards 12/12.
  Elyra-alone frame: 47,620 primitives (incl. 2-tri ground strip),
  158 draw calls incl. shadow pass + strip => Elyra ~156 (78 visible + 78 shadow).
- Dialogue: OK, 222 nodes, 70 meshes, 81 surfaces, 83,936 tris, 27 materials,
  149 bones, shards 12/12. Iso frame 83,940 primitives, 166 draw calls w/ stage.
- Anims present idle 2.5 s / walk 1.25 s / dash 1.0 s, ALL loop_mode=NONE.

## Pictures
gameplay_iso12_{idle,walk,dash}.png (gameplay truth), gameplay_close_*.png
(deformation), gameplay_close_back_idle.png, dialogue_dialogue_{idle,walk}.png,
dialogue_iso12_idle.png, gameplay_alone_stats.png. Log: run.log.

## Defects found in-engine
1. **Idle does not reset legs/spine**: GLB idle keys only arms; engine import
   keeps only non-constant tracks (idle 5, walk 6, dash 7 tracks). Switching
   dash->idle leaves stride+lean stranded (see gameplay_close_idle.png — that
   is the stranded dash pose, not true idle; true idle = iso12/dialogue shots).
   Promotion needs RESET/blend handling or re-export with full idle keys.
2. Animations are minimal: no hips bob/sway/rotation in any clip, no lower-leg/
   foot, head, hair, cloak or scarf motion; walk/dash = upper-leg + arm swing
   (+spine in dash). Cloak/scarf/hair move as rigid slabs; dash leg exits
   through cloak hem. No mesh tearing or gross clipping seen; bone min-Y = 0
   in all poses (no floor penetration/floating at bone level).
3. At ortho 12 m she is ~90 px: white hair, gold halo and pale shards read,
   dark dress/cloak merges with her shadow, face/identity detail invisible.
   Dialogue framing: red eyes, gold ear units, purple scarf, bone panel read;
   hair tall/blocky, shards pale lavender, halo near frame top.
4. Loop mode NONE on idle/walk will freeze after one cycle unless set in code.

## Expiry / promotion needs
Spike expires on Neonyne identity verdict. Promotion (separate ticket, her
gate) needs: verdict, copy GLB into project assets + editor import settings,
facing-yaw convention in player proto, loop flags, idle RESET/blend fix,
sockets/shard-orbit wiring, LOD/perf budget sign-off (78 surfaces is high for
one character), device/FPS proof (NOT RUN here; llvmpipe numbers are not
device evidence).
