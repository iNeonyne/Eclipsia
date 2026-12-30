# Package D — Trial designs: FuncGodot/TrenchBroom vs Blender kit; Terrain3D & ProtonScatter instance budgets

Status: designs only. No installs until exact Blazium line/version is pinned and Mue1/human green-lights. All numeric budgets are proposals to calibrate against the proven street slice baseline, except frame-time arithmetic (60fps = 16.7ms, 30fps = 33.3ms) and QC bars already agreed (style ≥75/100, style-fit <75 blocks, maker ≠ QC, PASS/FAIL/NOT RUN, device proof required, Mobile renderer, Forward+-only fails).

## 0. Verified facts / unverified points (accessed 2026-12-30)

- FuncGodot: MIT; pure GDScript, no other dependencies; official requirement is always latest Godot 4.x, older 4.x unsupported; directly supports TrenchBroom 2025 config resources. Asset Library lists func_godot 2025.12, Godot 4.5, MIT, dated 2026-01-01. Implication: on a Godot-4.3-based Blazium line this is a compatibility risk, not a pin; on 4.8-based line, still verify against that exact build. Sources: https://func-godot.github.io/func_godot_docs/FuncGodot%20Manual/pages/guide_install.html ; https://godotengine.org/asset-library/asset/1631
- FuncGodot generates meshes/materials/UVs and convex/concave collision from Quake .map / Valve VMF; customizable solid/point entity definitions; texture/material lookup by brush-face texture name into material/texture dirs; meshes generated per entity, so worldspawn-as-one-entity merges into one mesh and hurts culling — geometry must be split into entities deliberately. Sources: https://github.com/func-godot/ ; https://func-godot.github.io/func_godot_docs/FuncGodot%20Manual/pages/guide_textures.html ; https://func-godot.github.io/func_godot_docs/FuncGodot%20Manual/pages/tips_worldspawn.html
- TrenchBroom: GPL-3.0 editor (maps you make are yours; do not ship/redistribute modified editor without GPL compliance), actively released; 2026.2 reported Aug 2026 by secondary sources. FuncGodot config support is stated for TrenchBroom 2025, so 2026.x config compatibility is UNVERIFIED — pin editor version in trial and record it. Source: https://github.com/TrenchBroom/TrenchBroom
- Terrain3D: MIT, C++ GDExtension, works with official Godot builds, GDScript-accessible; clipmap terrain, up to 32 textures, up to 10 terrain LODs, foliage instancing with LODs. Version gates matter: v1.0.x line supports Godot 4.3/4.4 (separate builds), v1.1 supports Godot 4.5–4.8 per release reporting; Android/mobile described as experimental; release includes arm32/arm64 binaries; Mobile renderer reported fully supported, Compatibility mostly supported with caveats. No lightmaps (no static mesh/UV2), no built-in streaming, foliage instances reported to have no collision — last three from docs/secondary summaries, VERIFY in pinned version. Sources: https://github.com/TokisanGames/Terrain3D ; https://github.com/TokisanGames/Terrain3D/releases/tag/v1.0.0-stable ; https://www.godotengine.org/asset-library/asset/edit/16388
- ProtonScatter: MIT, GDScript addon, procedural non-destructive placement (ProtonScatter node + ScatterItem + ScatterShape, modifier stack). Version signals inconsistent: Asset Store shows 4.2.0 changelog dated 2026-07-28; Asset Library listing shows 4.1 for Godot 4.1. Render modes (MultiMesh instancing / copies / particles), caching, chunking, LOD and collision generation are reported by secondary documentation — VERIFY each in the pinned release before relying on it. Demo textures/assets must be stripped and licence-ledger checked per studio rule. Sources: https://store.godotengine.org/asset/hungryproton/protonscatter/ ; https://github.com/HungryProton/
- Godot visibility ranges/HLOD can fade/swap GeometryInstance3D incl. MultiMeshInstance3D by distance; MultiMesh instances are culled as a whole, so chunking by area is required for culling/LOD sanity. Source: https://docs.godotengine.org/en/4.0/tutorials/3d/visibility_ranges.html (verify against pinned Blazium/Godot base).

## 1. Common trial rules (all trials)

- Entry gate (else NOT RUN): exact Blazium version + Godot base recorded; Mobile renderer; candidate addon/tool versions pinned with licence files copied to ledger; trial on a branch/copy, production scenes untouched; baseline street slice metrics captured first (golden route frame percentiles, draw calls, primitives, texture/video memory, final-size screenshots).
- Device proof: exported Android build on POCO-class device, golden route, p50/p90/p99 frame time, sustained run for thermal on final candidate. Editor/headless = supporting evidence only.
- Frame gates: target p90 ≤16.7ms on golden route; floor: no sustained segment >33.3ms; p99 ≤25ms (1.5×60fps budget) outside loading. Subsystem incremental budget proposal: terrain OR scatter layer adds ≤3ms p95 vs baseline at target density; combined environment layers ≤5ms p95.
- Scene budgets (from QC G3 proposals): worst-view draw calls ≤300 target, >500 FAIL; texture memory ≤256MB town slice; video memory ≤512MB. Incremental proposals: scatter layer ≤40 draw calls worst view; terrain layer ≤30; each additional material/texture justified in ledger.
- Style gate: independent QC scores final-size in-context screenshots, ≥75/100 and style-fit ≥75, else FAIL regardless of speed.
- Evidence bundle: commit, build hash, engine/addon/tool versions, renderer, device/Android, route/save, raw metrics, screenshots/video, licence ledger diff, maker vs QC names.
- Rollback: delete trial branch/addon folder, restore baseline scene; baked/exported artefacts retained only if they pass without the addon at runtime (see per-trial runtime-dependency test).

## 2. Trial 1 — FuncGodot/TrenchBroom vs Blender modular kit

Hypothesis: brush editing in TrenchBroom + FuncGodot generation iterates town architecture (walls, streets, interiors) faster than Blender modular kit, without losing 3D-pixel style, trim/palette control, lightmap quality, collision/nav, or device performance. Counter-hypothesis: Blender kit wins on silhouette detail (shingles, timber, porch, clutter), UV2/lightmaps, glTF control, and already-covered team skills.

Smallest proof first (half-day cap once green-lit): one room + doorway + window + stairs/slope in TrenchBroom → FuncGodot build in pinned Blazium → collision walk, one trim/palette texture applied, LightmapGI bake attempt, Android export screenshot. If plugin won't load/build on pinned Blazium, or UV2/lightmap path is absent with no workaround, trial stops as FAIL for adoption (not NOT RUN) and Blender remains default.

Main task (identical spec both arms, same maker skill baseline, timed separately for setup/authoring/iteration):
- Street segment: 3 house fronts (one detailed hero: stone base, timber, shingles, lit windows, chimney, porch, clutter), street, fences, lamps, pond edge or plaza corner, one enterable doorway/interior room, stairs/slope, NPC path between 3 POIs, quest interactable marker.
- Same palette/trim atlas, same texel/pixel-density rule, same module dimensions, same final camera/resolution upscale.
- Iteration round (timed, after first QC): move door, widen street by 1 module, change roof pitch/material, add window variant, block/unblock NPC path, swap facade material. Measure time-to-QC-ready for each change.
- Learning cost: cap training at agreed hours before timing; record prior Blender vs TrenchBroom experience; a second maker repeats one iteration change to test hand-off.

Metrics: setup time; authoring time; iteration time per change; build/rebuild time in editor; generated node/mesh/material/draw-call counts; texture count/memory; collision correctness (route traversal, no holes/invisible walls); navmesh bake success + NPC path completion; LightmapGI bake success/time/quality (seams, leaks, texel density); style score; device p90/p99 + memory; file diffability (text .map vs .blend binary/LFS); runtime dependency (does exported game need FuncGodot plugin present?); export size delta.

PASS (adopt for architecture blockout/layout, possibly hybrid): FuncGodot arm ≥30% faster on iteration round, style ≥75, device gates pass, collision/nav/lightmap pass, material count within budget, no runtime plugin dependency in export (or dependency explicitly accepted + pinned), and hero-detail elements can be supplied by Blender props/kit pieces without fighting brush geometry.
FAIL: slower or equal iteration once learning cost counted; style <75 (blocky/flat, trim/pixel-density drift); lightmap UV2 absent/broken; worldspawn merging/culling causes draw-call or overdraw breach that entity-splitting can't fix within budget; collision/nav defects; plugin incompatible with pinned Blazium.
NOT RUN: engine version unpinned, baseline missing, only editor screenshots, maker self-QC, different spec/assets between arms.
Likely hybrid outcome to test explicitly: TrenchBroom for street/interior layout + collision shell, Blender kit/props for hero detail. Decision criteria: adopt hybrid if layout iteration wins but hero detail/style only passes with Blender pieces; adopt Blender-only if kit iteration is within 30% and style/lightmap scores higher; adopt FuncGodot-primary only if it wins iteration AND matches style/lightmap/device gates.

Risks/exit: latest-Godot requirement vs fork lag; FGD/entity-definition design cost upfront; brush texture workflow vs atlas/trim discipline; per-entity mesh merging vs occlusion; .map text diffs are a plus, binary .blend needs LFS locking. Exit is clean: .map sources retained, generated scenes are ordinary Godot scenes (verify), Blender arm remains production path.

## 3. Trial 2 — Terrain3D instance/terrain budget

Hypothesis: Terrain3D gives sculpted town-edge terrain + foliage instancing within frame/memory budgets on device, beating hand-authored modular ground meshes for areas beyond the built-up street. Counter: for a mostly flat built-up Chapter 1 slice, modular meshes are simpler, lightmap-friendly, and avoid native-binary risk.

Smallest proof first: empty 64×64m terrain, one slope, one painted texture blend, 500 foliage instances, Android export on device. Check: plugin loads on pinned Blazium, arm64 binary present, Mobile renderer correct, no crash on pause/resume, frame/memory captured. Any load/export failure = FAIL for that version pin.

Main test scenes: (A) town-edge slice adjoining street: sculpted bank, path, pond depression, painted ground textures (≤4 in trial), fences/lamps as normal scenes; (B) stress field: foliage tiers below; (C) collision/nav route across slope, bridge/steps, hole/edge cases; (D) lighting comparison vs modular-mesh ground with LightmapGI (Terrain3D has no lightmaps — judge dynamic-light look honestly at final size, day state; night/lamp state if in scope).
Instance tiers (visible worst view, chunked/region-limited, shadows off for grass/small foliage): grass tufts 5k/15k/30k; flowers/small props 1k/3k/6k; trees/rocks 100/300/600 with LODs; record per-tier p95 delta, draw calls, primitives, memory. Stop tier escalation at first budget breach; that tier is the ceiling, not a target.
Settings to sweep: terrain LOD count/quality, max rendered regions (1.1+), texture count/size/compression (ETC2/ASTC, mipmaps), foliage LOD distances/shadow impostor, collision mode/update cost, lightweight shader option if present in pinned version.

PASS: target density tier (agree before trial; proposal 15k grass + 3k flowers + 300 trees/rocks in worst view) within incremental ≤3ms p95 and scene budgets; style ≥75 (dense calm, no fleck noise, faceted trees readable); collision/nav route pass; Android export/install/pause-resume pass; sustained thermal run pass; licence ledger complete; native binary provenance recorded (official release, hash, version match) or built from source at pinned commit.
FAIL: Android experimental issues reproduce (crash, corruption, renderer artefacts); frame/memory breach at/below target tier; no-lightmap look fails style/lighting vs modular ground; foliage collision absence breaks gameplay needs that real scenes can't cover cheaply; version requires engine upgrade not approved.
NOT RUN: desktop-only metrics, unpinned version, demo assets included, no baseline.
Decision vs modular meshes/Blender GN: adopt Terrain3D only for terrain areas where sculpting/painting iteration clearly beats modular ground AND device gates pass; keep town core modular. If Chapter 1 terrain is mostly flat, defer adoption (watch) even on PASS — no gap, no adoption.

Security/version: GDExtension = native code in shipped game. Require: pinned release + hash, .gdextension compatibility min/max checked against Blazium base, arm64 (and arm32 if min device needs it) binaries present, changelog/API-break review, upgrade = re-run canary + this trial's smallest proof. Prefer GDScript alternatives where quality comparable.

## 4. Trial 3 — ProtonScatter instance budget

Hypothesis: ProtonScatter places grass/flowers/props/clutter procedurally with exclusion zones (paths, doors, quest areas) faster than hand placement or Blender Geometry Nodes, with baked/chunked MultiMesh output inside budgets and no runtime cost. Counter: Blender GN already covered, deterministic, exports baked instances with no addon dependency.

Smallest proof first: 10×10m plot, 1,000 grass instances, one exclusion path, bake/cache, export device screenshot + metrics; verify render mode used, whether runtime scene depends on addon scripts/cache files, and demo assets stripped.

Main test: same street-edge/pond/fence scene as Terrain3D trial foliage tiers (5k/15k/30k grass etc.) so results are comparable; scatter on modular ground AND, separately, on Terrain3D if both trials run (one scatter owner per asset class — do not double-scatter same foliage). Rules tested: density masks, slope/height limits, exclusion around doors/paths/interactables, seeded reproducibility (same seed = same transforms), re-scatter after layout change (iteration time), chunk size sweep (e.g. 8m/16m/32m chunks) with visibility ranges, shadow policy, collision policy (none for grass; explicit colliders only for trees/rocks that need them).
Bake/cull strategy required for PASS: editor-time scatter → cached/baked transforms → chunked MultiMeshInstance3D with per-chunk AABB + visibility range; no per-instance nodes in shipped scene ("copies" render mode = FAIL for foliage tiers); particles mode only if it passes style, sorting, shadows-off, and device gates, with shader reviewed.

PASS: target tier within incremental ≤3ms p95, scatter draw calls ≤40 worst view, style ≥75, exclusion zones respected 100% on route check, seeded reproducibility verified, iteration (move path, re-scatter) faster than Blender GN arm by agreed margin (proposal ≥30%) or uniquely enables masks GN arm can't match, exported build has no demo assets and no unreviewed runtime dependency.
FAIL: instance/draw-call/memory breach; non-deterministic or cache-loss rebuild changes approved scene; demo texture licence contamination; version incompatible with pinned Blazium; runtime regeneration cost on device; style fleck noise <75.
NOT RUN: editor-only counts, unpinned/inconsistent version, no seed recorded, maker self-QC.
Decision vs Blender GN: adopt ProtonScatter for in-editor dressing if iteration/masks win and bake output is clean; keep Blender GN for kit/asset-internal scatter. If GN arm matches iteration and output, reject addon (already-covered tool wins, less dependency).

## 5. Combined decision table

| Question | Adopt | Hybrid | Reject/defer |
|---|---|---|---|
| Architecture layout | FuncGodot iteration ≥30% win + all gates | TrenchBroom shell + Blender hero detail | Blender kit matches/beats, or style/lightmap fail |
| Terrain | Sculpted areas needed + device PASS | Terrain3D edges, modular town core | Flat slice / experimental Android fail / no-lightmap style fail |
| Scatter | Masks/iteration win + baked chunked PASS | ProtonScatter dressing, GN asset-internal | GN matches, or budget/licence/version fail |

## 6. Blockers

1. Exact Blazium line/version + Godot base (gates FuncGodot latest-Godot requirement, Terrain3D 1.0 vs 1.1, ProtonScatter pin).
2. Baseline street slice metrics + golden route (else all deltas NOT RUN).
3. Target density tier and town scale/interiors model; day/night scope (lightmap decision).
4. Camera/render resolution lock for final-size style scoring; human art approver.
5. Min Android device/API + arm32 need; LFS/CI quotas for .blend/.map/terrain data.
6. Who makers/QC are per trial (must differ); training-time cap for TrenchBroom fairness.
