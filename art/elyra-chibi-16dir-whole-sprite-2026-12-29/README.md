# Chibi Elyra 16-direction whole-sprite sheets (candidate)

User direction 2026-12-29: whole sprite only, **no layers**, make her **16 dir**
with idle / walk / run / dash.

## Sheets (transparent RGBA, whole sprite, no layer files)

Rows = 16 directions in order
`S SSE SE ESE E ENE NE NNE N NNW NW WNW W WSW SW SSW`,
columns = frames. Cell **108×166**, pivot **(54,161)**, feet baseline y=161
(4px top pad vs the earlier 108×162 cell so the halo never clips on bob).

- `elyra_chibi_standing_16dir_108x166.png` — 108×2656
- `elyra_chibi_idle_16dir_6frames_108x166.png` — 648×2656, 6f @190ms
- `elyra_chibi_walk_16dir_8frames_108x166.png` — 864×2656, 8f @130ms
- `elyra_chibi_run_16dir_8frames_108x166.png` — 864×2656, 8f @80ms
- `elyra_chibi_dash_16dir_4frames_108x166.png` — 432×2656, 4f @70ms

## Direction provenance (honest)

- **Authored [A]**: S, SE, E, NE, N — from the layers-v2 composite sheet.
- **Derived [D]**: SSE (from S), ESE (from SE), ENE (from NE), NNE (from N) —
  whole-sprite turn interpolation (horizontal squash + shear). These are
  **not hand-drawn in-between directions**; they reuse the nearest authored
  drawing turned part-way.
- **Mirror [M]**: SSW, SW, WSW, W, WNW, NW, NNW — exact horizontal mirror of
  SSE, SE, ESE, E, ENE, NE, NNE. Asymmetric details (scarf tail, halo tilt)
  flip with the mirror.

Animation stride is baked into each whole-sprite frame (leg/arm region
rotation + bob/lean/squash, lean signed by direction), same method as the
S whole-sprite set. Alpha binarized: 0 semi-transparent px in every sheet;
feet never below pivot (max y=161). Walk/run/idle cycles reuse passing poses
by symmetry (80 unique frames of 96/128); dash 64/64 unique.

## Proof

- `numbered_proof_16dir_standing.png` — 1–16 numbered, [A]/[D]/[M] tags.
- `numbered_proof_16dir_anim.png` — idle/walk/run/dash rows × 16 directions.
- `turn16_{idle,walk,run,dash}_preview.gif` — turning through all 16 dirs.
- `{S,E,N,W}_{idle,walk,run,dash}_preview.gif` — cycle previews.
- `arena_run_circle_16dir.gif` + `arena_16dir_still.png` — run around an
  arena ellipse, direction quantizing to the 16 sectors, single game size.
- `manifest.json` — rows/angles/provenance/timing/measurements.
- Regenerate: `python3 make_16dir_whole_sprite.py`.

## Honest flaws / NOT RUN

Candidate only, not final, Gate 1A 0/18, strictly-final art 0, user look
verdict owed. Derived in-between directions are squash/shear turns, not new
drawings — the E→ENE and ESE→E steps still jump because the authored NE is
already mostly back-facing and SE mostly front-facing. Stride is baked region
rotation, not hand-redrawn limb frames; cape/centre panel hide much of the
legs front/back, arm swing reads mainly via skin patches, dash has no true
side pose or baked afterimages (engine ghosts). Halo diamond still purple,
~3-head proportions, scarf-tail/halo asymmetry flips under mirror.
Unity import/arena-in-engine/device/FPS/touch/playtest NOT RUN.
No weapon/VFX. No push.
