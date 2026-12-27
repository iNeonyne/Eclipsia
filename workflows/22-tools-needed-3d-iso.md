# 22 — Tools Needed: 3D Isometric Game (free stack)

Researched 2026-12-27 for Eclipsia: Blazium 0.9.149/GDScript, 3D iso,
Android+desktop, agent/headless development, free only unless Neonyne
explicitly approves exception. Canon/master win on conflict; note master
still contains older pure-2D wording — reconcile before mass production.

## Verdict

Stack is mostly complete. Real gaps were GLB optimisation/validation
(deleted in 2D era, now reinstalled), PBR bake automation, layered 3D
paint, auto-retopo, level scatter, weight/retarget help. Do not bloat:
native engine first, one tool per job, install on ticket need.

## Installed / have

| Job | Tool | Licence | Notes |
|---|---|---|---|
| Engine | Blazium 0.9.149 + GDScript, Autowork | MIT | GridMap/MeshLibrary, NavigationRegion3D, MultiMesh, LOD/visibility, occlusion culling native — use before addons |
| Model/sculpt/rig | Blender 5.2.4, Rigify, Node Wrangler, glTF exporter | GPL | deform-bones-only export, scriptable bpy |
| Retopo/UV/check | PolyQuilt, TexTools, Mio3 UV, 3D Print Toolbox | GPL | PolyQuilt GUI-only; others headless-ok |
| Blockout | Sculta 0.5.1 | GPL | primitive reference, not final art |
| Texture | Krita, Material Maker, LibreSprite, Inkscape | GPL/MIT | pixel Closest/Nearest; CC0 only if theme-fit + logged |
| Audio | LMMS, Audacity, SoX, ffmpeg, jsfxr | GPL etc | OGG music, WAV SFX |
| Dialogue | inklecate (Ink) | MIT | compile-check; custom runner currently |
| QA/device | scrcpy, gitleaks, git-lfs, uv, PIL, oxipng, astcenc | MIT/Apache/GPL | astcenc QA only, engine ETC2/ASTC import is production |
| Android | JDK17 + SDK, matching Blazium templates | free | never mix Godot templates; 0.9.149 trap fixed |

## Optimization tools (added 2026-12-27)

| Tool | Licence | Installed | Use |
|---|---|---|---|
| gltfpack 1.3 (meshoptimizer) | MIT | `tools/bin/gltfpack` 4.0MB, sha verified by installer | **engine GLBs: only `-noq -kn -km`** (41); Draco/meshopt/quantize/KTX2 banned for Godot import |
| glTF Transform CLI 4.5.1 | MIT | `tools/gltf/node_modules/.bin/gltf-transform` (66MB with deps, `--ignore-scripts`) | inspect/validate/dedupe/prune/weld/simplify/texture resize (never default optimize=meshopt; never join rigged) |

Proof on well v2 GLB 1.41MB: gltfpack `-kn -km` → 919KB;
gltf-transform optimize quantize+512 textures → 879KB (**historical size proof only — quantize output is NOT importable, banned per 41**). Inspect shows
276 meshes / 28k upload verts — draw-call merging is main win, not tris.

### Optimization rules

1. Inspect first: meshes, materials, textures, verts, extensions.
2. Props/static: merge by material, prune, simplify LODs. No quantize (41).
3. Characters/rigged: never join/flatten skeleton; keep named nodes/
   materials (`-kn -km`), preserve animation, test import + anim.
4. Meshopt/Draco/KTX2 extensions: only after Blazium import proof on
   Android; quantization is refused by Godot (`KHR_mesh_quantization`) — banned, see 41.
5. Textures: cap size by texel density, Nearest for pixel style,
   engine ETC2/ASTC reimport; KTX2 only if proven.
6. LOD/HLOD + MultiMesh + occlusion in engine; file size ≠ FPS.
7. Profile: engine profiler/visual profiler first, Perfetto/Android
   GPU Inspector/RenderDoc on device when needed (free, not installed
   — GUI/device tools, install on ticket).
8. Budgets labelled proposal until device proof (see 08).

## Gaps / candidates (not installed)

| Gap | Candidate | Licence | Gate |
|---|---|---|---|
| Bake automation | Bake Wrangler / Texture Patisserie | GPL free | verify Blender 5.2.4 compat first |
| Layered 3D paint | Open Painter / Ucupaint | GPL free | only if Krita+Material Maker insufficient; ignore paid MCP |
| Auto-retopo | QRemeshify | GPL-3.0 | local clone incomplete — re-clone + smoke test |
| Modelling helpers | LoopTools, Bool Tool, EdgeFlow, Wiggle Bones | GPL free | Extensions download 403 previously; clone route, small |
| Level scatter | ProtonScatter | MIT | test in Blazium; strip demo textures |
| Terrain | Terrain3D | MIT | GDExtension binary/Android compat risk; defer |
| Weight/retarget | Mio3 Copy Weight etc | GPL | weak/unproven; Rigify first |

Skip: Mixamo/Auto-Rig Pro/UVPackmaster/RetopoFlow/Quad Remesher/
ArmorPaint official (paid/signup), Terrain3D now, TrenchBroom/Cyclops
(FPS blockout, GridMap covers), MCP/network editor services without
security review + explicit go.

## Install policy

Free + licence-checked + official source + hash where published +
headless smoke test + record in `tools/APPS.md`. Downloaded code that
fails execution-risk check needs explicit Neonyne approval. No signup,
spend, publish, or external upload without go.

## Sources

- https://github.com/zeux/meshoptimizer · https://meshoptimizer.org/
- https://github.com/donmccurdy/glTF-Transform · https://gltf-transform.dev/
- https://docs.godotengine.org/en/4.4/tutorials/3d/using_gridmaps.html
- https://docs.godotengine.org/en/4.1/tutorials/3d/occlusion_culling.html
- https://github.com/TokisanGames/Terrain3D
- https://github.com/ksami/QRemeshify
- https://docs.blender.org/manual/en/5.2/addons/scene_gltf2.html
- https://docs.godotengine.org/en/latest/engine_details/development/profiling/perfetto.html

## Update: compatibility + small-install shortlist

Critical: stock Godot 4 importer rejects Draco/meshopt GLBs; KTX2/Basis
imports. Assume Blazium same until smoke-tested on 0.9.149. Never
gltfpack `-c/-cc` or glTF-Transform draco/meshopt for engine-bound GLBs.
Use prune/dedup/join (static only)/simplify/texture-resize; engine GLBs only via `gltfpack -noq -kn -km` (41).
KTX2/WebP/quantize: NOT RUN / banned until Blazium smoke proof (41).

Shortlist candidates (not installed): Lefthook MIT hooks
(gitleaks/glTF validate/inklecate), Perfetto trace_processor Apache-2.0
headless Android profiling, SVGO MIT, Khronos glTF-Validator Apache-2.0
optional, bundletool Apache-2.0 when AAB starts, inkgd MIT trial for
Ink runtime gap (stale/godot4 branch, test first). Vendor Lucide ISC/
Tabler MIT/Kenney CC0 icons, Inter/Noto OFL fonts subset fontTools.
Skip opus (no engine route), Dialogic/Yarn C# stack, Maestro, mergiraf,
AGI until GPU-bound proof, second texture encoder.

## Update 2026-12-27 (new-tools scan, installed + blocked)

Installed/smoke-tested (record: tools/APPS.md): gdtoolkit 4.8.0
(gdformat/gdlint/gdparse), ruff, Lefthook, ShellCheck, SVGO,
glTF-Validator (npm JS). Deferred: KTX-Software (Blazium basisu proof
first), bundletool (AAB stage), Perfetto (device stage), shfmt.
Corrections: Bake Wrangler is paid ($25-40) — skip; free bake route =
PAWS Bakery. Extensions download still 403 (clone route used).

## Update 2026-12-27 (Neonyne approved: addons installed + smoke PASS)

Blender (5.2.4, enabled in saved prefs, record: tools/APPS.md):
Ucupaint 3.0.2 PASS headless layer setup (painting GUI, NOT RUN;
updater auto-check off). PAWS Bakery 0.5.1 simple bake PASS under
Xvfb GUI only — `-b` background FAILS by design (modal job), budget
Xvfb+timer into bake tickets; re-clone needs Git-LFS fetch of
`materials.blend` or baking breaks.
Blazium addons cloned to `tools/godot-addons/src/`, smoke PASS in
scratch `tools/addon-smoke/`, NOT integrated (separate decision):
Dialogue Manager 4.3.0, State Charts 0.22.5, ProtonScatter 4.2.0
(pin `7198cc0`, strip demos/ on integration, editor-bake),
Beehave 2.9.4-dev. All MIT pure GDScript, no GDExtension; device
NOT RUN. Integration must add autoloads (DialogueManager +
Beehave metrics/debugger). Defer Phantom/LimboAI/Terrain3D
(GDExtension spike), skip Dialogic/inkgd.
