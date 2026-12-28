# Eclipsia Chapter 1 — Cast & Enemy sprites (candidate)

Lane output, disjoint scope: this folder + `Eclipsia-Godot/assets/characters/cast_ch1/`
only. Elyra files, town scenes and quest code untouched. Candidate art — not final,
no device/playtest verdict yet.

## What is here
- `frames/<name>/` — individual 256×384 frames (cycle2 refit, Neonyne ruling:
  all characters fit Elyra's cell; feet baseline y=368).
- `atlases/<name>_atlas.png` + `<name>_spriteframes.tres` — shelf-packed atlas
  (cast 1280×768, enemy/boss 1536×1536, no empty cells), 256-colour palette
  PNG (frames stay lossless masters), Blazium/Godot `SpriteFrames` regions.
- `backup_320x384_cycle1.tar.gz` — pre-refit atlases/manifest/README
  (frames reconstructable by slicing atlas grid; note cycle1 brute atlas in
  this folder was 0 bytes, project copy was valid).
- `tools/refit_256.py` + `tools/refit_256_fix_asym.py` — refit record.
- `telegraphs/` — iso ground telegraph shapes, 3 fill stages per enemy
  (stage = time-to-impact progress) + `telegraphs_atlas.png` (rows = manifest order).
- `preview_cast_enemy_ch1.png`, `preview_talk_attack.gif`, `manifest.json`,
  `tools/build_cast_enemy.py` (reproducible builder), `tools/validate.py`.

## Cast (idle 4f @6fps loop, talk 6f @8fps loop)
Nia 262px tall (child scale vs Elyra ~350, sx=1.00), Maren 336px incl. staff
(sx=0.92), Alba 308px (sx=1.00). Talk = nod/lean/gesture-bounce warp cycle; idle = breathing sway.
Anti-flat pass on every body: warm top-left key-light gradient, cool falloff,
warm rim light on the lit silhouette edge, ground-contact AO + soft contact
shadow that stays planted while the body bobs.

## Enemies (idle 4, walk 6, attack 7, hurt 2, death 5)
7 regular Chapter-1 jobs per Playbook 61 + boss: Remnant Soldier (sector),
Husk Runner (line), Grave Mite (small circle), Banner Warden (wide sector),
Pool Acolyte (target circle), Standard Remnant (gold dashed buff ring —
derived from Soldier + navy banner, support read = tall pole), Battlefield
Brute (slam circle), Corrupted Remnant boss (boss sector).
Attack = 3 windup frames (lean-back counter-pose + purple glow + red diamond
marker + ground shape) → 2 strike (forward stretch + arc smear) → 2 recover.
Windup durations are baked into SpriteFrames frame durations at 10fps:
mite 0.45s (canon floor), runner 0.50, soldier 0.55, standard 0.65,
warden 0.70, boss 0.75, acolyte 0.80, brute 0.90. Never below 0.45s.
Encounter caps honoured by design data in manifest: ≤6 enemies alive,
≤3 simultaneous major telegraphs (enforcement is combat-code side, not art).

## Cycle2 refit (256×384)
Per character one transform for all frames (no popping): sx fit so the widest
extent about cell centre (weapon/banner/attack arc) keeps >=4px clearance,
sy = 1-(1-sx)*0.45 retains 55% of height so boss/brute keep scale hierarchy
vs Elyra ~350px and Nia 262px (mild narrowing, identity intact, zero clipping
verified on alpha>0 bbox). sx: nia/alba 1.00, maren 0.92, mite/soldier/runner/
warden/standard 0.81, acolyte 0.80, brute/boss 0.76. Body heights now:
boss 313, standard 322 (banner), warden 308, acolyte 302, soldier 295,
brute 288, runner 200, mite 163. Telegraph timing/durations unchanged
(mite floor 0.45s). Atlases 23.4MB -> 4.0MB total (packed + palette).
Validator: tools/validate.py ALL PASS (222 frames).

## Integration (for integrator, not done here)
- AnimatedSprite3D/Sprite3D billboard, `pixel_size` same as Elyra lane
  (≈0.0047 → 384px ≈ 1.8m cell, feet at y=368/384 of cell; offset so ground
  line sits on floor). Texture filter: nearest-with-mipmaps to match HD-2D.
- Play ground telegraph stage 0→2 across the windup, flash stage 2 edge on
  the strike frame; drawn shape must equal strike shape.
- Flip horizontally for left-facing movement (bases face front/right).

## Honest limits
- Animation is cutout mesh-warp of the existing detailed bases, not newly
  hand-drawn frames: walk reads as bob/lean/sway (no true leg stepping),
  talk has no mouth/hand redraw. Good enough to block encounters and judge
  scale/telegraphs; hand-frame pass still wanted before "final".
- Single facing in cycle2 set; 8-dir idle added cycle3 (derived, see below).
- Standard Remnant is a derived variant (banner added), not a unique base.
- Boss phase looks (66%/33%) added cycle3 as overlays (see below).
- Not yet seen in-engine at ortho-9 gameplay camera or on device: NOT RUN.

## Cycle3 — boss phase looks + 8-direction idle (candidate)
Builder: `tools/build_cycle3.py` (reproducible); preview: `preview_cycle3.png`.
Existing cycle2 atlases/frames untouched; new separate atlases in both folders.

- **Boss phases (locked 66%/33% HP):** `corrupted_remnant_boss_phases_atlas.png`
  (2048×2304, 48 frames) + SpriteFrames with every animation as `*_p2` / `*_p3`
  (idle/walk/attack/hurt/death), timings identical to phase 1 incl. 0.75s attack
  windup. Phase 2 (≤66%): violet corruption veins brighten, 7 glowing chest
  cracks, 5 floating crystal shards, violet aura. Phase 3 (≤33%): darker
  red-violet grade, 12 brighter cracks + chest core, 9 larger shards, stronger
  aura, embers. Frames in `frames/corrupted_remnant_boss/phase2|phase3/`.
  Integrator: at threshold swap to the phases SpriteFrames and play the
  same-named `*_p2`/`*_p3` animation; phase-change logic is combat code.
- **8-direction idle, all 11 cast/enemies:** `<name>_idle8dir_atlas.png`
  (2048×1536, 32 frames) + SpriteFrames `idle_s/se/e/ne/n/nw/w/sw`, 4f @6fps.
  Frames in `frames/<name>/idle8/`. Derived from the cycle2 front idle:
  SE/E squash+lean+side-shade profile reads, NE/N back-graded (front detail
  faded toward the character's own dark tone, centre back seam, rim light),
  SW/W/NW mirrored, S = existing idle.
- Honest limits: directional reads are derived candidates, not hand-drawn
  back/profile views; mirrored directions flip held props (Maren staff,
  Standard banner, shields). Boss phase looks are glow/crack/shard overlays on
  the same poses, not new poses. Not yet seen in-engine or on device: NOT RUN.

## Cycle4 — cast talk 8-dir merged + enemy walk 8-dir core (candidate)
Builder: `tools/build_cycle4.py` (reproducible); previews:
`preview_cycle4.png` + `preview_cycle4.gif` (rotating facing).
Existing cycle2/cycle3 atlases/frames untouched; new merged atlases in
both folders, so the integrator swaps ONE SpriteFrames per character and
facing never pops between states. Directional transform is verbatim from
cycle3, and the cycle3 idle8 frames are reused as-is inside the merges.

- **Cast talk 8-dir merge (Nia/Maren/Alba):** `<name>_cast8dir_atlas.png`
  (2048×3840, 80 frames) + SpriteFrames `idle_<dir>` 4f @6fps +
  `talk_<dir>` 6f @8fps for s/se/e/ne/n/nw/w/sw. New talk frames in
  `frames/<name>/talk8/` (144 total); `talk_s` is the original front talk,
  pixel-identical. Dialogue normally faces the player (s/se/sw); back
  talk exists for staging/overheard lines.
- **Enemy walk 8-dir core (all 8 enemies incl. boss):**
  `<name>_core8dir_atlas.png` (2048×3840, 80 frames) + SpriteFrames
  `idle_<dir>` 4f @6fps + `walk_<dir>` 6f @9fps — the core locomotion
  set from one resource. New walk frames in `frames/<name>/walk8/`
  (384 total); `walk_s` pixel-identical to front walk. Attack/hurt/death
  remain front-facing in the cycle2 atlas (flip for left); boss phase2/3
  walk remains front-facing in the cycle3 phases atlas (known gap).
- Honest limits: directional reads are derived candidates, not hand-drawn
  back/profile views; walk still has no true leg stepping (cycle2 warp
  family); mirrored directions flip held props (Maren staff, Standard
  banner, shields). Not yet seen in-engine or on device: NOT RUN.
