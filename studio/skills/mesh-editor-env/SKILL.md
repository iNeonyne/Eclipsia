---
name: mesh-editor-env
description: >
  Mesh Editor (peer2p, free Apache-2.0) env/prop workflow for Eclipsia —
  MCP/agent asset packs, GLB cleanup, style-bible batching, import into
  Blazium 640 pixel pipeline. Use for props, clutter, modular env pieces,
  quick mesh edits (pivot/CSG/material). Env craft = 3d-environment-props;
  layout = map planner + 3d-pixel-world-building; houses/hero = Marmor.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-30"}
---

# Mesh Editor env (Eclipsia)

Status 2026-12-30: owner said get it, install/test lane running —
treat capabilities below as upstream claims until our engine proof
lands. Engine look only, 640 judge, 64 palette, candidate ≠ done.

## What it is good for
Browser/Docker/Electron 3D studio (Babylon.js), BYO-AI + live MCP:
agent creates/inspects/edits/exports assets in a live scene.
Best Eclipsia uses, in order:
1. **Prop/clutter packs** — crates, barrels, stalls, signs, lanterns:
   batch with one style bible (palette, proportions, trim language),
   per-asset tri budget, origin-centred individual GLBs.
2. **Quick surgery** on existing GLBs — pivot fix, CSG combine/subtract,
   transform cleanup, material tweak — instead of slow Blender.
3. **Game-readiness preflight** — budget audit vs mobile/Godot targets
   as a first filter only; our IQC + POCO proof still decide.

Not for: settlement layout (map planner always), hero houses/Elyra
(Marmor + ref), characters (Mazat/Morphora/Marmor), paid/cloud AI
generators inside it (owner approval + cost first, free-plan terms
checked — generated output rights vary by provider).

## Workflow
1. Style bible first, one page: 64-palette subset, silhouette rules,
   tri/draw budget per prop class, pivot/origin convention, scale
   (1 unit = 1m), naming. No bible = incoherent pack, reject batch.
2. Generate/edit via MCP in small batches (one prop family), export
   individual origin-centred GLBs + manifest (tris, materials, sha).
3. Cleanup gate before engine: decimate to budget, merge by material,
   one atlas or vertex colour (never mixed atlas copies), nearest-mag
   import forced in Blazium, collision proxy + LOD1 stated, COL/LOD
   nodes out of default scene (double-draw defect precedent).
4. In-engine 640 proof in street context, same framing before/after,
   day + night if emissive/lamp. Temporal sequence if animated.
   Painter/editor shots are not shown to owner.
5. IQC ≥75 + style ≥75 to promote; below = usable candidate or redo.
   Stuck-loop breaker applies to regeneration loops too — same defect
   twice means fix the bible/prompt root cause, not reroll forever.

## Traps
- PBR-first tool vs our toon/pixel look: strip PBR maps, re-shade
  flexible_toon, quantise colours to palette, check banding at 640.
- AI pack coherence is claimed, not guaranteed: judge the pack as a
  set in one street shot; one off-style prop poisons the set.
- BYO-AI keys: never paste keys into chat/repo; local/free route
  first, paid only with owner go-ahead naming cost.
- Docker/MCP ports stay localhost; do not expose bridge publicly.
