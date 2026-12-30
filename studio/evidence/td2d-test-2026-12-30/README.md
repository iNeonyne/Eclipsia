# td2d bounded test — Eclipsia iso Cainos

User approved test + art exception 2026-12-30. Candidate only, Gate 1A 0/18, final art 0. No commit/push/spend.

- Tool: brphillis/threedee-twodee pinned commit 8377786085bbb33bde0c27f5d4b913ac45d8eaac, MIT, cloned ~/workspace/tools/threedee-twodee
- Install: npx pnpm@12.8.1 install --frozen-lockfile && build — PASS. doctor --fix — PASS (Chromium headless downloaded, Node 24.22.1)
- Project: sprites/ Cainos palette (palettes/cainos.json, outline #4F2913), dimetric camera pitch30 yaw45 = exact 2:1, pixelsPerUnit 32, studio-toon, render lines, fixed palette snap
- Assets (JSON definitions in sprites/assets/, generated sprites/sheets in sprites/build/):
  1. houses/cottage-a — stone ground, timber/plaster, countable shingle parts, door/windows/chimney
  2. houses/cottage-b — same model rotated 90°, other ridge orientation, zero drift
  3. props/stall — striped awning, counter, goods crates
  4. props/well — stone ring courses, posts, shingle roof, bucket
  5. props/fence-corner — L corner pickets/rails both iso axes
  6. people/townsfolk — humanoid-basic rig scale 0.83, d8 idle + walk (6 frames/dir, IK), apron/scarf/bun
- Batch generate: 6/6 ok, 0 warnings, ~20s. Validate PASS.
- Proofs: proof_numbered_1280x720.png, proof_insitu_day_1280x720.png, proof_insitu_night_1280x720.png, proof_vs_imagegen_1280x720.png
- Regenerate: python3 make_assets.py; cd sprites && node ~/workspace/tools/threedee-twodee/packages/cli/dist/main.js batch --json; python3 ../make_proofs.py

## Maker notes (QC separate)
Wins: exact 2:1 footprint/ridge repeatability, 8-dir identity no drift, deterministic regen, palette-locked, fast iteration.
Weak: texture density below Cainos busy objects (flat plaster/stone side on cottage-b, stall front plain, well roof heavy), townsfolk tall/narrow vs 48px family chunkiness, hair covers face, proof ground is placeholder checker (grid feel), night is grade+pools composite not in-engine.
Recommendation pending independent QC: adopt as consistency base for house geometry/props/townsfolk directions if style >=75; image-gen stays Elyra/cast/landmarks/interiors/terrain.
