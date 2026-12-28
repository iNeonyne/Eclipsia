#!/usr/bin/env python3
import json, os
OUT=os.path.dirname(os.path.abspath(__file__))
m=json.load(open(os.path.join(OUT,"manifest.json")))
groups=[r for r in m if not r["id"].startswith("center_ground")]
ground=[r for r in m if r["id"].startswith("center_ground")]
gate=[r for r in m if r["id"].endswith("storm_rift_gate")][0]
lines=[
"# Eclipsia — Center models (Ch.11 Capital of Ruin + Ch.12 Corpse of God / epilogue)",
"",
"**Status: candidates, not final** (independent QC decides final). Architecture only —",
"no characters/enemies/bosses/gods/entity/Aevon body/humanoid statues. Finale depths",
"are abstract rib/vault environment forms only. Plan: `studio/MODELS-WHOLE-GAME.md` §6e+§1.",
"",
f"- {len(groups)} groups + {len(ground)} ground sets; LOD1 on buildings/landmarks "
f"({sum(1 for r in m if r['lod1_path'])} LOD1 files, ~50% tris); `COL_` proxy boxes in every GLB.",
"- Origin ground centre, metres, Z-up in Blender (glTF Y-up export), shared pixel atlas",
"  `textures/center_atlas_512.png` (8x4 cells of 64px, nearest), ground textures 256px in `ground/`.",
"- Colour law: ash-white marble + gold + purple; white crystal **only** in",
"  `center_asha_sanctuary_grand` (CRYSTAL special); purple = corruption/rift; red = danger",
"  warning flags only; no navy (West/church only).",
"- Reuse ~60%: Ch.2 marble/ruin/sanctuary kit language (column/arch/wall/steps/rubble/",
"  name-wall/dome/stall/table/irrigation) re-skinned ash/gold/purple; new geometry is the",
"  storm-rift gate, craters x3, dead forest, tilted/floating ruins, finale vault, state sets.",
"  Registry checked before build: no `center_*` ids existed; registry not edited by this batch.",
"- Special separate meshes: `RIFT_CORE` (storm-rift gate, finale vault portal), `CRYSTAL`",
"  (Asha sanctuary), `GATE_DOORS` (Asha defence wall). State variants are separate models",
"  (`states/`): corruption receded, epilogue memorial garden, epilogue quiet meal.",
f"- Budgets: props/dressing 100-900 target where applicable, shells 1.5-6k, storm-rift gate",
f"  {gate['tris']} tris (hero 4-8k; arena set = gate incl. floor rings/cover/bollards, under 15k).",
"",
"## Rebuild",
"",
"```",
"python3 make_textures.py",
"BLENDER_USER_CONFIG=$HOME/workspace/tools/blender-config BLENDER_USER_SCRIPTS=$HOME/workspace/tools/blender-config/scripts \\",
"  ~/workspace/tools/blender/blender -b --factory-startup -noaudio --python build_center.py",
"BLENDER_USER_CONFIG=$HOME/workspace/tools/blender-config BLENDER_USER_SCRIPTS=$HOME/workspace/tools/blender-config/scripts \\",
"  ~/workspace/tools/blender/blender -b --factory-startup -noaudio --python render_sheet.py",
"python3 validate_glb.py",
"```",
"",
"Contact sheet: `contact_sheet.png` (ortho, pitch -35.264, yaw 45). Machine list: `manifest.json`.",
"",
"| id | path | tris LOD0 | LOD1 tris | dims m | note |",
"|---|---|---:|---:|---|---|",
]
for r in m:
    lines.append(f"| {r['id']} | `{r['path']}` | {r['tris']} | {r['lod1_tris'] or '-'} | "
                 f"{'x'.join(str(d) for d in r['dims_m'])} | {r['note']} |")
lines+=["","All entries status `candidate` in `manifest.json` (id/path/tris/status + LOD1/dims/specials).",""]
open(os.path.join(OUT,"README.md"),"w").write("\n".join(lines))
print("README",len(m),"rows")
