# SpriteFusion Sprite Normals vs Laigter — A/B 2026-12-30

Repo: https://github.com/Hugo-Dz/spritefusion-sprite-normals (MIT, Hugo Duprez,
commit d14b067). Local CLI only — no web upload, no spend.
Built from source with local Rust: `cargo build --release --locked` 2m18s,
binary 1.5 MB at `~/workspace/tools/spritefusion-sprite-normals/target/release/`,
wrapper `~/workspace/tools/bin/spritefusion-normals` (v0.1.0).

## Same-input A/B (Blazium, identical lamp)
Same diffuse as Laigter proof: house 225x235 + Elyra 33x64.
Identical lamp offset/energy 1.6/texture_scale 1.3, CanvasModulate night
(0.32,0.38,0.58) in all panels. `project/` scratch, xvfb 1280x720.
1. Laigter normal + specular (shininess 0.4)
2. SpriteFusion default normal only (strength1.5 detail6 scale0.6 shape1.15 radius4)
3. SpriteFusion tuned normal only (house radius24 / Elyra radius8, detail3, strength1.2)

Proofs: `proof_night_1280x720.png`, `proof_day_1280x720.png`,
`proof_maps_sheet_1280x720.png` (diffuse / Laigter / SF default / SF tuned / SF DirectX).

## Measured
- Generation: house 0.059s, Elyra 0.022s. Sheet 512x576 `--frame-size 64x64`
  0.228s → normal atlas + `.color.png` + `.frames.json` (maps/elyra_sheet_sf_n*).
- SF preserves alpha/silhouette; Laigter normal is opaque RGB incl. background.
- Normal deviation mean|R-128|+|G-128|: house Laigter 56.5 / SF 58.7 / SF tuned 87.8;
  Elyra Laigter 72.5 / SF 101.0 / SF tuned 93.1 (SF relief stronger, esp. small sprites).
- SF file sizes larger for house normal (80.8KB vs Laigter 54.8KB), Elyra similar (3.9 vs 2.9KB).

## Read of the proof
- Maps: Laigter = smooth whole-sprite volume gradient (balloon shading, soft planes).
  SF default = crisp painted-relief: shingles, stone, timber read in the normal itself.
  SF tuned (big shape radius) = over-planar triangular facets on house — worse, do not use.
- Night: all three relight roof/walls/Elyra from lamp. Laigter door glows strongest
  (specular map SF does not make). SF default door/wall relief subtler but cleaner;
  Elyra hair/face relief comparable, slightly harder edges.
- SF makes ONLY normals. Laigter also specular/occlusion/parallax in one CLI pass.
- SF wins: MIT (vs GPL tool), native sheet/GIF/APNG batch + frames.json, alpha,
  deterministic CLI flags per asset class, no AppImage/xvfb wrapper needed.
- Risks: painted highlights become relief (README warns), default detail may be noisy
  on busy Cainos texture at game size, green-channel convention to lock per engine
  (OpenGL default used here; DirectX variant generated in maps/ for compare),
  young repo (2 commits, no releases), device FPS NOT RUN (same cost class as Laigter:
  one extra texture per lit sprite, max 8 real lights).

## Verdict
Independent QC 76/100 PASS >=75, style-fit not a blocker.
ADOPT-AS-SECONDARY: SpriteFusion DEFAULT for batch/sheets/props/townsfolk;
Laigter stays primary for hero house/Elyra (specular/occlusion, warmer relight).
Tuned config (shape-radius 24) REJECTED: triangular facets, false diagonal
night cutoff, detail erased. SF default under-lights door at same energy —
next test strength sweep 1.2/1.6/2.0 at default radius + opposite lamp +
animated sheet flicker + in-town night before any primary adoption.
Candidate only, Gate 1A 0/18, final art 0, device/user verdict NOT RUN.
No commit/push/spend/web upload.
