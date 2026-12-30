# procedural/ — runtime procedural generation (GDScript only)

What lives here: ArrayMesh modular builders (houses, terraces/cliffs/
stairs/bridges, fences, scatter placement), seeded variant assembly,
gameplay-data emitters (doors, collision footprints, light anchors,
interaction points). Python never runs in-game (Android export has no
Python) — offline generators live in `../generators/` + `../../tools/`.

Rules:
- Deterministic seeds; same seed + params = same output, every run.
- Output must respect budgets in `../../README.md` (tris, draw calls,
  outline passes) and emit collision = visible footprint.
- Every builder ships with a proof placement in the proof scene and a
  QC ledger row (`../../qc/qc_ledger.csv`) before mass use.
- Placeholder stub: `modular_builder.gd` (interface only, no fake art).
