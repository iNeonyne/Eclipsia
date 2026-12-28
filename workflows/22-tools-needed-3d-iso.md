# 22 — Tools Needed: 3D Isometric Game (free stack)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


Researched 2026-12-27, direction updated 2026-12-28: HD-2D detailed 2D
cast in isometric 3D town, Blazium 0.9.149/GDScript, **mobile-only
Android** (Android+desktop wording superseded), free only unless the user
explicitly approves exception. **Tool-status truth: local tools present
are Blazium + Blender + Git LFS only; every other tool below is NOT
INSTALLED locally** (historical/research record) until re-verified.
**Pixel Snapper is banned — do not use. Track B fake-pixel cleanup =
Unfaker only (allowed).**

## Verdict

Stack is mostly complete. Real gaps were GLB optimisation/validation
(deleted in 2D era; historical reinstall claim — NOT INSTALLED locally), PBR bake automation, layered 3D
paint, auto-retopo, level scatter, weight/retarget help. Do not bloat:
native engine first, one tool per job, install on ticket need.

## Historical/research tool list — NOT INSTALLED locally except Blazium + Blender + Git LFS

| Job | Tool | Licence | Notes |
|---|---|---|---|
| Engine | Blazium 0.9.149 + GDScript, Autowork | MIT | GridMap/MeshLibrary, NavigationRegion3D, MultiMesh, LOD/visibility, occlusion culling native — use before addons |
| Model/sculpt/rig | Blender 5.2.4, Rigify, Node Wrangler, glTF exporter | GPL | deform-bones-only export, scriptable bpy |
| Retopo/UV/check | PolyQuilt, TexTools, Mio3 UV, 3D Print Toolbox | GPL | PolyQuilt GUI-only; others headless-ok |
| Blockout | Sculta 0.5.1 | GPL | primitive reference, not final art |
| Texture | Krita, Material Maker, LibreSprite, Inkscape — all NOT INSTALLED locally | GPL/MIT | historical/research mention; pixel Closest/Nearest; CC0 only if theme-fit + logged |
| Audio | LMMS, Audacity, SoX, ffmpeg, jsfxr | GPL etc | OGG music, WAV SFX |
| Dialogue | inklecate (Ink) | MIT | compile-check; custom runner currently |
| QA/device | scrcpy, gitleaks, git-lfs, uv, PIL, oxipng, astcenc | MIT/Apache/GPL | astcenc QA only, engine ETC2/ASTC import is production |
| Android | JDK17 + SDK, matching Blazium templates | free | never mix Godot templates; 0.9.149 trap fixed |

## Optimization tools (added 2026-12-27)

| Tool | Licence | Installed? (NOT INSTALLED locally unless Blazium/Blender/Git LFS) | Use |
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

## Update 2026-12-27 (new-tools scan, historical installed claims + blocked) — NOT INSTALLED locally now

Historical claim installed/smoke-tested (record: tools/APPS.md) — NOT INSTALLED locally: gdtoolkit 4.8.0
(gdformat/gdlint/gdparse), ruff, Lefthook, ShellCheck, SVGO,
glTF-Validator (npm JS). Deferred: KTX-Software (Blazium basisu proof
first), bundletool (AAB stage), Perfetto (device stage), shfmt.
Corrections: Bake Wrangler is paid ($25-40) — skip; free bake route =
PAWS Bakery. Extensions download still 403 (clone route used).

## Update 2026-12-27 (historical: addons installed + smoke PASS) — NOT INSTALLED locally now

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

## Update 2026-12-28 (HD-2D / 2D rig tools, Neonyne directed research+install)

Direction: HD-2D liked, bigger/better 2D characters than Octopath,
3D MC model stopped. Owners: 01 §11 presentation, 05 §16D 2D rig,
04 pixel density, 41 atlas/import. Native Skeleton2D stays production
runtime; no GDExtension skeletal runtime (Android arm64 unproven).

Historical claim (installed + smoke PASS 2026-12-28, record: tools/APPS.md) — **NOT INSTALLED locally now** except Blazium/Blender/Git LFS:
- **COA Tools 2 2.2.1** (GPL-3.0-or-later, Blender addon) in
  `tools/blender-config/scripts/addons/coa_tools2`, source
  `tools/hd2d/coa_tools2` @ a7f2634. Authoring aid only: cutout
  rig/weights in Blender → own converter/bake to native
  Skeleton2D/Polygon2D. Godot importer in repo unverified for
  Blazium — do not depend on it. Enable PASS Blender 5.2.4 headless.
- **Pixelorama 1.2.5** (MIT) `tools/pixelorama/pixelorama`, official
  Linux 64-bit tar.gz sha256 a0fa82ea…abc9. Bigger-sprite
  authoring/frame/tag management, headless sheet+JSON export.
  Version smoke PASS.
- **LibreSprite 1.3** (GPL-2.0) `tools/apps/LibreSprite.AppImage`
  94 MB sha256 fd90bdd…f30. **Revived** after 2026-12-27 deletion:
  HD-2D reopens indexed/palette/tag/.ase + batch CLI need.
  `--version` PASS. Krita is NOT INSTALLED locally (historical primary-painting claim superseded); these are frame/palette/cluster tools (also NOT INSTALLED locally).
- **Importality 0.4.0 tag** (MIT, plugin.cfg still says 0.3.0)
  `tools/hd2d/importality` — editor-only GDScript importer
  Pixelorama/LibreSprite/Krita/Piskel → SpriteFrames/AnimatedSprite3D.
  NOT integrated into game project yet; headless Blazium editor
  load PASS in scratch project. Zero Android runtime footprint.
- **rectpack 0.2.2** (Apache-2.0) + Pillow venv
  `tools/hd2d/rectpack-venv` — deterministic atlas packing core;
  we own PNG+JSON+SpriteFrames .tres generation, identical
  diffuse/normal packing, no rotation/unrecorded trim for characters.

Rejected/spike-only: Spine (paid runtime licence), DragonBones/
LoongBones (paid cloud editor, GDExtension Android unproven),
Rigby2D/OpenBone (beta, no Android build — spike gated on arm64
proof), Live2D/Rive (proprietary/free-tier traps, no Linux/Godot),
Synfig/OpenToonz (bake-only), Aseprite/TexturePacker (paid;
LibreSprite+Importality cover), Piskel/ShoeBox/AwesomeBump/
Materialize (stale/wrong problem). Normal maps: Laigter/
spritefusion-normals spike on Elyra sheet judged lit in-engine;
CanvasTexture normals are 2D-only (SubViewport-internal), 3D-lit
normals need QuadMesh+StandardMaterial3D or custom shader.
NoClipSprite3D (MIT) spike for billboard clipping vs native Fixed-Y.

## Update 2026-12-28 (more HD-2D cleanup/atlas/lighting tools)
Topic already existed (22 tools, 120 cleanup, 04 lighting maps,
41 atlas/memory) — expanded owners, no new Playbook, counts
120 topics / 120 routes / 32 tool files (env-fit route added 2026-12-28).
Historical claim (installed + smoke PASS on Elyra 256×384 sprite) — **NOT INSTALLED locally now**:
- **Laigter 1.13.1 REVIVED** (GPL-3.0-or-later) `tools/laigter/laigter`
  AppImage sha256 775572e0…a7c verified vs GitHub digest (1.14.0
  still no Linux asset). Normal/spec/occlusion maps PASS same size,
  no alpha (copy diffuse alpha). Hero-exception only, never mixed
  generators in a set (tools/laigter.md).
- **free-tex-packer-core 0.5.0** (MIT) `tools/node-tools`
  (`npm --ignore-scripts`) — MaxRects atlas, padding+extrude
  (anti-bleed), trim/multipack, GodotAtlas exporter. Smoke: 2 Elyra
  sprites → atlas PNG + .tpsheet PASS. Character rule unchanged:
  no rotation, no unrecorded trim (41); rectpack stays deterministic
  core, this is extrude/exporter cross-check. Maintenance-mode
  upstream; TinyPNG service never used (network/spend).
- **colorgram.py 1.2.0** (MIT) in `tools/hd2d/rectpack-venv` —
  palette extraction/proportions for 120/04 audits. Smoke PASS;
  mask transparent pixels first or transparent-black dominates.
**Unfaker: allowed** — Track B fake-pixel cleanup = **Unfaker only**.
**Pixel Snapper: BANNED by the user — do not use/build/run it** (strike
any keep/use instruction). Neither is installed locally by default;
Unfaker use still follows the normal licence/hash/smoke-test install
policy above. rembg/BiRefNet (heavy models), waifu2x/Real-ESRGAN
(upscale ≠ cleanup), Lit 2D (Forward+ only, mobile/Compatibility
unsupported), GameAssetStudio/GameForge MCP (GPU/MCP, security
review gate), Aseprite/TexturePacker/SpriteIlluminator (paid).
PixelLight 2D already in project (MIT, few hand lights only).
