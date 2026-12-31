---
name: asset-pipeline-design
description: Design and build a production pipeline for Eclipsia assets — stages, inputs/outputs, automation, QC gates, proof, integration, export — for 3D pixel (candidate), iso sprite, or code systems. Use when creating a new asset lane, workflow rewrite, or mass-production system. Candidate != done; QC >=85, style blocker, user verdict final, device proof before scale-up.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: production
  domain: pipeline
---

# Asset Pipeline Design (Eclipsia)

A pipeline is a repeatable path from idea to integrated, proven asset.
If a step needs heroics or memory, it is not a pipeline yet.

## Design order (never skip ahead)
1. **Target proof first.** One hero example at final size/context that the
   user approves (look verdict). No mass production before this.
2. **Freeze spec.** One page: style, palette, scale, format, naming,
   budgets (poly/texture/draw calls), QC bar, what "done" means.
   Contradictions go to studio/TRUTH.md, not scattered docs.
3. **Stages with inputs/outputs.** Each stage: tool, input file,
   output file, automated check, failure action. Example 3D pixel:
   silhouette spec -> Marmor/Python low-poly -> strict eval -> palette/
   toon/outline -> in-scene proof 480x270 -> independent QC ->
   integration -> device proof -> user verdict.
4. **Automate the boring 80%.** Generators (Python seeds), validators
   (strict eval, bbox, palette lock), proof renders (fixed camera/light),
   ledger (one row per asset: status, QC, verdict, path).
5. **QC gate per stage, not only at end.** Maker never self-QCs.
   QC >=85 to move on, style-fit below 85 blocks at any total.
   FAIL redoes failing axis only, not whole asset.
6. **Integration is a stage.** Asset in game scene, collision, Y-sort/
   occlusion, save/dialogue hooks, export preset includes it,
   candidates/legacy excluded from export.
7. **Device proof before scale.** POCO FPS/thermal/touch on a slice
   containing the asset class. Headless PASS never moves the gate.
8. **Scale last.** Variants by parameter/seed, batch lanes disjoint,
   max parallel only after single-lane proof passes.

## Pipeline template (fill per lane)
- Asset class / role list (exact count, no open-ended "make all")
- Reference/target image approved by user (date)
- Tools + versions + licences (free first; paid = exact price + approval)
- Source format kept beside output (.pipe/.py/.blend; mesh alone is
  not reproducible)
- Naming: class_name_variant_vN, status in ledger not filename alone
- Budgets: size, poly, texture, lights, draw calls, file size
- Proof: fixed scene, camera, light, day/night if relevant, numbered
- QC rubric axes + bar + reviewer (never maker)
- Integration checklist + export exclusion check
- Rollback/variant rule: old differing versions kept, never deleted
  on vague instruction; deletions list-first with approval

## Anti-patterns (learned 2026-12)
- Mass candidates before integration/device proof (bottleneck moves,
  gate doesn't).
- Three parallel projects/mains; one project is the game.
- QC bars differing per doc (85 now; historical 75 vs 80 vs 90
  superseded 2026-12-31): one bar, everywhere.
- Docs universe: pipeline doc max 2 pages + ledger; detail in skills.
- Fake effects labelled real (godrays, volumetric): label fake.
- Forward+-only shaders in a Mobile-renderer game: check renderer
  limits (normal buffer) before adopting any shader/addon.
- Security-flagged clones: warn user, get explicit approval, isolate.

## Related skills
3d-pixel-art, 3d-pixel-world-building, low-poly-character-3d,
sculta-marmor-3d, art-qc, blender-export-pipelines, blazium-export,
android-device-proof, game_sprite_production (iso variant).
