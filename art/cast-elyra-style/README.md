# Cast restyled to Elyra (style master) — candidate, NOT final

Direction (Neonyne correction 2026-12-27): make the REST OF CAST like
Elyra's style, not Elyra like them. **Elyra unchanged** — sha256 of all
102 Elyra body/shard/action PNGs verified identical before/after
(`elyra_hashes_before.txt`).

## What was done
Regenerated in 4 identity-locked lineup sheets with Elyra S
(`char_elyra_body_s.png`, bbox h=560) as style reference, then cut/graded:
- Cast (magenta key — herbs present): Nia, Maren, Alba, Millow repairer,
  Ford trader, villager woman/man/child.
- Enemies (green key — purple corruption): bruiser, caster, remnant
  soldier, rusher, shield remnant, swarm husk, corrupted remnant boss.
- Boss phase33/phase66: same grade+selout applied to existing phase art
  (damage states preserved, not regenerated).
- Pipeline per sprite: connected-component slice → pixfix chroma-key
  (tolerance 0.25, grid 2, no quantize) → despill/choke → binary alpha →
  Elyra grade (contrast 1.07, saturation 1.06, sharpen, dark selout edge
  ring) → placed in original canvas at original foot row, heights anchored
  to Elyra 560 (adults 535–575 incl. Maren staff, Nia 495, child 350,
  boss 640) → normal (spritefusion-sprite-normals) + emissive
  (violet corruption / enemy gold-red glow; cast near-black).
- Nia: generation added a pointed elf ear — skin pixels repainted to hair;
  reads as a hair lock. Identity otherwise locked (braid, rust dress,
  cream apron, herb basket).
- Synced identical files to project
  `Eclipsia-Godot/assets/world/west/{cast,enemies}/` and source duplicate
  `your_files/ch1-assets/cast_enemies_vfx_ui/{cast,enemies}/`
  (body+normal+emissive, hash-identical). Same filenames/canvas sizes, so
  CastCatalog cells/foot pivots unchanged. Rebuild: `build_cast.py`
  (note: rerun re-grades boss phases again — guard before rerunning).

## Validation (measured)
- Fringe 0 px and semi-alpha 0 px on all 17 sprites (manifest.json).
- Normal/emissive same size as body, alpha-masked.
- Blazium 0.9.149 headless import PASS; Autowork 209 tests / 5130 asserts
  / 0 failing; asset_validator --self-test PASS.
- Internal proof (not for chat/publish):
  `proof/cast_vs_elyra_side_by_side.png` — Elyra + every cast/enemy at
  true relative scale on white / marble / dark / battlefield rows.

## Honest limits
- Candidate only: independent QC, in-engine playtest and device proof
  NOT RUN. Not final, not in Final Assets.
- Heads still read larger than Elyra's (~1/5 vs her ~1/6.2) despite the
  prompt — outline/detail/cluster/palette/scale now match her family,
  proportions are closer but not identical. A further pass would need
  redrawn proportions, not grading.
- Static single frames (as before); cast animation still owed.
- Dialogue portraits (Nia/Maren/Alba) not regenerated in this pass.
