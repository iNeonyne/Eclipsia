# LANE 5 — Mobs/Boss (3) + VFX (6) · Eclipsia iso · CANDIDATE
Candidate only. **Strictly-final 0 · Gate 1A 0/18** · independent QC + user look
verdict owed (maker did not self-QC) · device/FPS/touch/in-engine NOT RUN ·
no commit/push/spend. Chapter 1 NOT READY.

## Method / provenance
- Kept existing candidates unchanged (bytes copied): husk QC79 set
  (`iso-husk-motion`), Remnant QC78 sprite + Dawnbrand sanctuary
  (`ch1-landmarks-boss`), VFX slash/dash/impact/telegraph/corruption/heal
  (`ch1-vfx-ui-audio/vfx/frames`, QC74-fix set; combat logic QC84 axis and
  VFX/UI QC77 in parent brief — files on disk record QC74 FAIL→fix, re-QC owed),
  weather atlas subset (`weather-v2`).
- Missing art image-generated 2026-12-30 (4 magenta sheets in `raw/`):
  husk N-walk/attack-S/attack-N/stagger/death, brute (new), Remnant P1/P2
  phases, Dawnbrand/smoke/forge/hearth/hit/death/crystal VFX.
- Scripts (`build_lane5.py`, `make_proof.py`) cleanup/proof only: magenta key,
  despill, saturation mute, palette quantize, #4F2913 edge-outline blend (mobs),
  binary alpha, common-canvas anchoring, proof composite. No procedural
  pictorial art. Exception: telegraph shapes are code-geometry masks
  (contains==damage requires exact polygons, per combat canon).
- Locks honoured: Cainos iso, husk 48px family (~50px content), A-114 one
  blade / shards attack-only / no idle crystals, RED telegraph-only readable
  day/night/weather, elevation telegraph contains==damage, outline #4F2913
  never black (new mobs), no red on any mob sprite (measured 0 red px).

## Roles (per-role README in each dir)
1. `01-husk/` keep idle8+walk7dir+attackSE, NEW walk N 6f, attack S 4f,
   attack N 3f, stagger 2, death 2. Mirror SW/W/NW attack from SE/S/N in engine.
2. `02-remnant/` keep QC78 keyframe, NEW P1 idle/windup/slam/stagger,
   P2 roar/leap/slam, death. 2x2 footprint.
3. `03-brute/` NEW corruption brute: idle SE/S/E/N, walk SE 4f, slam 3, stagger.
4. `04-dawnbrand/` keep sanctuary sprite, NEW glow/burst/beam/ring VFX.
5. `05-blade-shards/` keep slash 4f (shards attack-only).
6. `06-dash-afterimage/` keep dash 2f (engine-spawned fading copies).
7. `07-telegraphs/` keep diamond 4f+lane, NEW exact 2:1 ellipse/diamond/
   wedge(±55°,1.7 tiles grid-space)/lane code-geometry masks.
8. `08-smoke-forge-hearth/` NEW smoke 2, forge fire, hearth fire.
9. `09-hit-death-crystal-weather/` keep impact/corruption/heal + weather
   subset, NEW hit 2, death dissolve/ash, crystal dim/glow/ring/motes.

`anchors.json` = canvas+anchor+bbox for all 144 sprites.
Proofs: `proof_day_1280x720.png`, `proof_night_1280x720.png` (telegraph/VFX
unshaded redraw, rain), `proof_numbered_1280x720.png`. Proof assembly only —
flat terrace/terrain are annotation, not final art, not in-engine.

## Honest defects
- Husk attack S frames 2-4 near-identical (generated repetition); attack N
  only 3 poses + idle-back as recover; E/W/diagonal attacks = engine mirror,
  untested. N walk stride subtle at 1x.
- Brute walk frames near-identical; no brute death; idle dirs SE/S/E/N only
  (mirror for W side).
- Remnant new phases smaller/darker than QC78 keep sprite; P2 still purple-
  saturated after mute; halo stones merge at 1x; no walk (boss stationary/
  leap assumed — design call owed). Keep sprite has baked ground plate.
- Dawnbrand beam/fire VFX bright vs muted Cainos (flame orange trips naive
  red-pixel counts; no telegraph-red #E30000). Smoke reads cartoon-puffy.
- Kept slash arc pale/oversized vs Elyra in proof (known QC74 defect);
  dash ghosts collapse at game size. Telegraph fill alpha is baked 110/255 —
  engine should own pulse/alpha; wedge mask is one facing, rotate in grid
  space, never screen-rotate (would break 2:1/contains==damage).
- No Snapper/Unfaker palette-lock, no Laigter normals, no animation playback,
  no Blazium integration, no device proof. All candidate until QC+user verdict.

## QC75 conditional fixes (2026-12-30, `fix_lane5_qc75.py`)
Cleanup/rescale/recolour of existing image-gen art only; originals in `variant_qc75_prefx/`.
- Dawnbrand: beam narrowed/shortened (content 56x100), all 4 muted warm-gold, white capped 222.
- Blade slash: 144->96 canvas, content ~69px vs Elyra 48 native, muted; A-114 attack-only unchanged.
- Remnant P1/P2/death: canvas 256x240, content x1.55 (~180-218px, QC78-keep scale),
  gamma-lifted + purple muted, near-black->warm brown; night proof redraws boss unshaded.
- Dash: pink fringe removed, grey->violet, white-hair/violet Elyra ghost (128x80, stepped alpha);
  proof now uses the dash sprite itself, not grey silhouettes.
- Smoke: pixel-cluster (24px grid nearest), muted warm grey, binary alpha, smaller.
- Palette lock 64-80c on changed sprites; anchors.json refreshed (144).
Still owed: independent re-QC, user verdict, in-engine/device, animation/mirror, Laigter normals.
Candidate only, strictly-final 0, Gate 1A 0/18.
