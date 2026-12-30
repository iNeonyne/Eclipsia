---
name: mazat-morphora
description: >
  Mazat + Morphora character-editor workflow for Eclipsia (both free MIT,
  installed/tested 2026-12-30) — routing, headless CLI/MCP, VRM/GLB export,
  import cleanup, 640 engine proof. Use when dressing/varying a chibi/anime
  base, agent-editing hair/face/outfit, or exporting a rigged character.
  Proportions = chibi-character; sculpt-from-scratch = marmor-character;
  rig/anim = rigging-animation-3d. Character making is Mue1 only.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Mazat + Morphora (Eclipsia)

Owner rules: engine look only (in-engine 640 proof, never painter/editor
shot as verdict), 64 palette, uniform scale, candidate ≠ done,
IQC ≥75 + style ≥75, owner verdict final, no Blender, quality > caps,
no lane/token limit. Concept/style first — editors dress a base, they do
not invent Elyra identity; match the frozen ref or it is a variant.

## Routing (both, different jobs)
- **Mazat** = true chibi base + wardrobe. Templates momo/pip chibi,
  rigged VRM 1.0 export, headless CLI/MCP easiest. Dress-from-library,
  not sculpt-from-scratch — custom identity parts (halo, flame cape,
  scarf) still come from Marmor/code and attach after.
- **Morphora** = richer agent editing. MCP hair/face/outfit/pose/export,
  pictures→character, GLB export. Adult default (~164cm); chibi only via
  proportion sliders (untested 2026-12-30 — prove before relying).
  Needs studio tab/server running; cel ink/glint need its Runtime, so
  expect material loss in Blazium and re-shade with our toon shader.
- Mazat→Morphora VRM import: untested. Do not promise round-trip;
  test one file, check rig/materials survive, before planning on it.

## Installed (verified 2026-12-30, trial README in your_files)
- Mazat partial clone `~/workspace/tools/character-editors/mazat`
  (full repo ~1.2GB, library ~1.9GB — sparse only, never full-pull
  without need). `npm ci --omit=dev` PASS.
  CLI `node tools/create.mjs --list templateIndex` (12 templates);
  MCP `node tools/mcp.js` 9 tools (list/search/find/inspect/replace
  texture/offset/options/create_avatar).
  Proof export: momo → VRM 2.50MB, 29,542 tris, 3 skins, MToon 17,
  springBone, no anims.
- Morphora `~/workspace/tools/character-editors/morphora`, pnpm install
  + build:packages PASS, studio dev PASS headless, MCP 23 tools PASS,
  export GLB 4.66MB, 28,260 tris, 4 skins, 5 anims.
- Commercial use of Mazat-created characters allowed, no royalties
  (MIT; imported/third-party assets keep their own terms — check any
  piece not from the bundled library before shipping).

## Workflow
1. Pick base by silhouette first at 640, not editor beauty shot.
   Save editable project (`.avatar.json` / Morphora config) beside
   every export — export alone is not editable source.
2. Vary one axis per pass (hair, outfit, palette) so QC can attribute
   the change. Screenshot each pass in-engine, same camera/framing.
3. Export VRM (Mazat) / GLB (Morphora). Record tris, skins, materials,
   bones, anims, file size, sha in the pack manifest.
4. Import cleanup before judging: ~29k tris is hero-heavy for townsfolk
   — decimate/LOD per lod-optimization-3d, merge by material
   (draw-call proof: merge cut 564→258), strip unused blendshapes/
   textures, remap colours into 64 palette, replace MToon/cel with
   flexible_toon + outline hull, verify vertex colour actually renders.
5. Spring bones: keep hair/skirt/cape chains only, cap simulated
   chains per character, temporal proof (≥30-frame sequence) for
   flicker/clip — stills hide spring defects. POCO decides cost.
6. Attach custom identity parts in Marmor/code, re-proof front/back/
   head in-engine 640. Independent QC vs ref; maker never self-QC.
   Stuck-loop breaker: 3 rounds, no gain → change approach, report.

## Traps
- Editor viewport ≠ engine: T-pose, original materials, and editor
  lighting flatter everything. Only Blazium 640 counts.
- Library look = generic look. If it reads "template" at 640, restyle
  palette/hair/outfit or reject — style-fit <75 blocks.
- Young tools (Dec 2026): pin version/commit in manifest, expect
  rough edges, keep export + project so a tool death loses nothing.
- Never upload raw library/store art to public repo; exports follow
  manifest/Lefthook gate (GLBs local while LFS exceeded).
