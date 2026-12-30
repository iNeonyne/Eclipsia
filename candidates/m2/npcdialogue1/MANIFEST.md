# m2npcdialogue1 - Briarford NPC dialogue busts

Candidate only, look Neonyne's, independent QC owed, in-engine/Robert-K pipeline NOT RUN.
No slab/checker, no raw/spend/publish/push/integration.

Maker QC **46/60 = 76.7 ABOVE75 maker-QC only** (variety 9 · silhouette/read 9 · palette/style 8 · density/context 7 · pack/proof 8 · Cainos/Robert-K exact 5).

## Contents
- 15 GLBs: elder/alba/smith/herbalist/priest × neutral/talk/smile bust keyframes (no rig/animation claim).
- Enlarged readable faces: eye whites+pupils+glints, brows (raise on talk), nose, cheeks, ears; mouth neutral / open talk (teeth+tongue) / smile arc.
- Identity: elder grey beard+cap+spectacles+pendant; Alba bun+ribbon+apron+necklace; smith bandana+beard+apron+hammer pin+scar; herbalist scarf+leaf pin+vials; priest circlet+gem+stole+cross.
- Tapered plinth + shoulders/torso (lathe/ball/tube, not boxes), metres +Y base y=0 facing -Z, vertex colours flat, muted Cainos.
- Each GLB: COL_capsule (hide_in_game) + anchors head/eye_L/R/mouth/shoulder_L/R/nameplate/plinth.
- Tris per bust 3640–4856; heights 1.01–1.12 m.
- anchors.json / stats.json / dialogue_lines.json (sample lines) / scene_placements.json.
- Script m2_npcdialogue1.py in pack + workspace root (Python-authored, disclosed; primitives adapted from m2_cast3.py, not Marmor/Blender).

## Proof
- proof_scene_480x270_day.png: Alba talk bust in dialogue panel (nameplate, sample line, choice, continue prompt) over Briarford street, timber/shingle/stone-base houses, lit windows, lamps, organic cobble.
- proof_scene_480x270_night.png: Elder talk, night grade, lamp glow outlines, moon/stars.
- preview_sheet.png: 5 roles × 3 expressions labelled. Day+night visually checked; all 15 GLBs re-parsed.

## Fails / NOT RUN
- Procedural forms, vertex-colour only, no textures/UV.
- Expressions are mouth/brow swaps only; no blink/lip-sync/rig, head static.
- Beards/scarf/bandana stiff; spectacles thin at 480×270; dialogue text is proof composite, not engine UI.
- Painter-sort proof, night grade/glow composite; COL untested; no LOD.
- Scale vs Elyra/house, in-engine dialogue UI, beside-real Robert-K NOT RUN.
