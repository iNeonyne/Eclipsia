# Elyra MC retopo / decimate prep — candidate only

NOT ready/final. No overwrite of final/no-weapon assembly, nothing
integrated into game or pushed. Grey+wire proof only.

## Current state
- No-weapon assembly 95,762 tris + hair v2 8,620 = ~104,382 tris.
  Too dense for phone hero at game size; dress (~39k) and base
  (~19k, all-triangle Mint shell) are the main weight.
- Parts are separate (good): body, dress, scarf, boots, gloves,
  halo, spine, hair clumps can be budgeted independently.

## Phone tri targets (hero MC, 3D detailed anime)
- LOD0 (close/dialogue): 30–36k tris total
- LOD1 (normal gameplay): 15–18k
- LOD2 (far): 6–8k
- Indicative LOD0 split: base/face/hands 6k, dress 7k, hair 5.5k,
  scarf 3.5k, boots 3.8k, gloves 3.4k, halo 4k, spine 3.3k.
  Halo/spine/gloves keep ratio higher — small detail reads at size.
  Dress/base/scarf take the deepest cuts — large smooth areas.

## Decimate test (this folder)
Blender CLI Collapse decimate on a copy, per-category ratios:
dress 0.18, base 0.30, scarf 0.35, spine 0.40, halo 0.50,
boots 0.60, hair 0.65, gloves 0.70; tiny parts (<80 tris) ≥0.85.
See decimate_stats.json for before/after per category, bbox,
non-manifold/boundary edge counts, and grey-wire views 1–4.

Decimate = LOD/proof only. It does NOT give rig-ready topology:
collapse triangles bend badly at elbows/knees/shoulders/waist and
face loops are absent.

## True retopo plan (before rig, after user look verdict)
1. Body/face/hands: manual quad retopo in Blender over current
   sculpt — edge loops at eyes/mouth/jaw, shoulder/elbow/wrist,
   hip/knee/ankle, fingers. Target ~5–6k tris. One owner only;
   do not split skin across agents.
2. Dress bodice: quad retopo following corset seams; skirt/scarf
   panels keep separate, quad strips along fold direction for
   bone-chain cloth. Target dress ~7k, scarf ~3.5k.
3. Hair clumps: keep solid clumps, decimate/retopo per clump,
   preserve fringe/side-lock silhouettes. Target ~5.5k.
4. Boots/gloves/halo/spine: decimate is enough (rigid parts follow
   bones); clean flat plates, preserve trim silhouettes.
5. Then: UV (Playbook 141), texture, rig + weights, bend test
   (elbow/knee/waist/neck), LOD1/LOD2 from retopo'd LOD0,
   in-engine import + device FPS. All NOT RUN.

## Risks
- Decimating before look verdict wastes work if silhouette changes.
- Hidden shrink-overlap inside gloves/boots (WT=BAD pre-existing)
  must be cleaned in retopo, not carried into rig.
- Quadriflow/auto-remesh unproven on this assembly — test on one
  part (hair cap or boot) before committing body to it.

PASS/FAIL: see final report / decimate_stats.json.
NOT RUN: user verdict, true retopo, UV, texture, rig, cloth,
in-engine, device.

## Test result 2026-12-29
- 104,382 -> 36,359 tris (111 parts), bbox 0.696x0.433x1.813m preserved.
- Per category: dress 39,194->7,043; base 19,120->5,736; scarf
  10,072->3,520; hair 8,620->5,570; spine 8,304->3,319; halo
  7,920->3,960; boots 6,304->3,819; gloves 4,848->3,392.
- Silhouette/hair/halo/scarf/boots read at full body in grey wire.
- FAIL: dress 0.18 too aggressive — base pokes through bodice/hips
  in white patches front view. Use dress 0.28-0.32 in real pass
  (LOD0 lands ~40k, or trim halo/spine harder to compensate).
- Boundary/non-manifold edge counts in stats are high (open shells
  + unwelded GLB verts); not a watertight claim. Retopo must weld.
