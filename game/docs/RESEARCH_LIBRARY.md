# Eclipsia — Research Library

> Created 2026-12-27 under §10 of the canonical master directive
> `~/workspace/Eclipsia-Godot/docs/MASTER_AGENT_INSTRUCTIONS.md`
> (Neonyne adopted 2026-12-27; Blazium 0.9.149 / GDScript).
> Companion docs: `IMPROVEMENT_BACKLOG.md`, `IMPROVEMENT_LOG.md`,
> `TECHNICAL_DEBT.md`, `KNOWN_ISSUES.md` (same folder).
>
> **No-duplication rule (§10, adapted to existing structure):** prior
> reference-game study notes already live in handoff
> `docs/REFERENCE_GAME_STUDIES.md`. This library is the to-study
> queue and index; it does not copy or restate findings from that
> file. When a study below is actually done, record it once —
> either as a full entry here following the §10 record format, or in
> `REFERENCE_GAME_STUDIES.md` with a one-line pointer here — never
> both in full.
>
> **Honesty rule:** every entry below is **TO STUDY**. The "study
> focus" column is the master's §5 framing of what to look at, not
> an observed finding. Nothing here claims what a reference game
> does, why it works, or that it fits Eclipsia until a dated study
> with sources/evidence replaces the placeholder fields. References
> are for transferable technique only; never copy proprietary
> assets or another game's distinctive expression.
>
> **Benchmark gates `BLOCKED` pending merge (2026-12-27):** benchmark
> material/PR sync was reported in flight with the merge team;
> scope D did not verify its contents and claims no findings from
> it. Until it lands, every entry below stays TO STUDY and the
> ≥3-reference-games gate for substantial work is `BLOCKED`, not
> `PASS` (backlog B-14). Art is paused (Neonyne, 2026-12-27) until
> the style is fixed, so pixel-art/visual studies (e.g. Eastward,
> Octopath Traveler) inform no asset production this phase.

## §10 record format (fill in only after a real study)

For each significant finding record: game/source/technique; what
was observed; which Eclipsia problem it addresses; why it works;
whether it fits Eclipsia; prototype or implementation performed;
evidence and outcome (`PASS` / `FAIL` / `NOT RUN` / `BLOCKED` for
any validation); final decision and limitations. Benchmark at least
three reference games for substantial work.

## To-study queue (seeded 2026-12-27 — no findings claimed)

| Game | Study focus (master §5 framing) | Status | Observed / problem / fit / prototype / evidence / decision |
|---|---|---|---|
| Children of Morta | Isometric environments, atmosphere, combat readability | TO STUDY | Not yet studied under this library — all fields TBD. Check `REFERENCE_GAME_STUDIES.md` for any prior notes before starting; do not duplicate them here. |
| CrossCode | World design, puzzles, interaction, exploration | TO STUDY | Not yet studied under this library — all fields TBD. Check `REFERENCE_GAME_STUDIES.md` for any prior notes before starting; do not duplicate them here. |
| Hyper Light Drifter (HLD) | Visual language, environmental storytelling, combat | TO STUDY | Not yet studied under this library — all fields TBD. Check `REFERENCE_GAME_STUDIES.md` for any prior notes before starting; do not duplicate them here. |
| Unsighted | World structure, exploration, encounter design | TO STUDY | Not yet studied under this library — all fields TBD. Check `REFERENCE_GAME_STUDIES.md` for any prior notes before starting; do not duplicate them here. |
| Eastward | Detailed pixel-art environments, settlements, storytelling | TO STUDY | Not yet studied under this library — all fields TBD. Check `REFERENCE_GAME_STUDIES.md` for any prior notes before starting; do not duplicate them here. |
| Tunic | World connectivity, secrets, environmental communication | TO STUDY | Not yet studied under this library — all fields TBD. Check `REFERENCE_GAME_STUDIES.md` for any prior notes before starting; do not duplicate them here. |
| Death's Door | Encounter design, pacing, composition | TO STUDY | Not yet studied under this library — all fields TBD. Check `REFERENCE_GAME_STUDIES.md` for any prior notes before starting; do not duplicate them here. |
| Octopath Traveler | Pixel-art detail, lighting, depth | TO STUDY | Not yet studied under this library — all fields TBD. Check `REFERENCE_GAME_STUDIES.md` for any prior notes before starting; do not duplicate them here. |

## Rules

- A to-study entry never justifies implementation by itself; turn a
  validated finding into a backlog item in `IMPROVEMENT_BACKLOG.md`.
- Record platform/version and source for any observation; a source's
  publication date is not the build date it describes.
- Rejected ideas stay recorded with the reason, so they are not
  re-proposed without new evidence.
- Engine/tooling research (Blazium 0.9.149 APIs, Autowork, CLI,
  capture workflow) follows the same format. MCP/network-accessible
  editor services stay off unless a security review plus explicit
  Neonyne authorization enable them (master reconciliation ruling 6);
  evaluation is allowed, adoption is not.

## Applied principles — West ground integration (2026-12-27)

Principles taken from master §5 + `~/workspace/docs/ART_AND_LEVEL_DESIGN_BENCHMARK.md`
(existing study notes; no new external study claimed here):
- Children of Morta: isometric environment craft/biome identity → zone
  material fields (battlefield warm cracked stone, banner-road grass/dirt,
  ash arena, Briarford grass/plaza) instead of one flat field.
- Hyper Light Drifter: silhouette/value hierarchy, restrained signals →
  quiet arena floor for telegraphs, corruption purple reserved, road as
  the single strong route signal with banners/markers.
- CrossCode: exploration legibility → one curved readable road spine,
  gate chokepoint, landmark shrine/gate orientation.
- Eastward: environmental storytelling/material identity → war remains,
  crater, banners, corruption-sealed gate, plaza-centred Briarford.
Outcome: integrated candidate; capture-inspected. Limitations: diamond
lattice + whole-diamond transitions remain (see KNOWN_ISSUES KI-08).

## Asset optimization study (2026-12-27, done)

- Sources: Godot docs Importing images/ResourceImporterTexture
  (lossless for 2D; VRAM/Basis for 3D; mipmaps +33% memory);
  2D batching guides (shared texture/material batches, atlases
  biggest win, draw order breaks batches); mobile atlas practice
  (2048 max, MaxRects, 2px padding, split by scene); SpriteFrames
  sheet→AtlasTexture pattern. URLs in `docs/ASSET_OPTIMIZATION.md`.
- Problem: 234 project assets, 84 unreferenced, duplicate portraits,
  HD colour counts 3k–80k, dash sheets 2048×3072, ~7,297 candidate
  pack files outside project.
- Fit/decision: adopted rules + `tools/asset_validator.py` +
  generated catalog; backlog B-12. Validation: validator mutation
  self-test PASS, real run FAIL 5/WARN 118 (ticketed, not hidden);
  device/visual NOT RUN. Reference-game asset studies remain
  TO STUDY above — no findings claimed from them here.
