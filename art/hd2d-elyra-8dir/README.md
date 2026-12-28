# Elyra HD-2D 16-direction layered rig — candidate (Lane A)

Folder name keeps the original 8-dir ticket name; scope was superseded to
**16 directions** by Neonyne 2026-12-28. Candidate only — not integrated
into the game project, not final, no publish/spend/GitHub/APK.

Playbooks used first (`find_playbook.py`): **01 §11** HD-2D presentation,
**04** bigger-HD-2D-character pixel design, **05 §16D** layered 2D rig,
**31** Elyra identity. Proof camera is true isometric **pitch −35.264°,
yaw 45°** (not 3/4), set explicitly in `project/main.gd`.

## What was built

- **Cell 128×160** (04 hero tier), feet baseline y=150, centre x=64,
  halo-to-feet ≈132 px, binary alpha, selout outline, 43–44 colours/dir.
- **9 authored facings** S, SSE, SE, ESE, E, ENE, NE, NNE, N
  (`art/elyra_<DIR>.png`); **7 mirrored** SSW/SW/WSW/W/WNW/NW/NNW at
  runtime. Mirror asymmetry note: scarf tail, hair clip/star, cloak
  tatter and halo break flip sides on mirrored facings — accepting that
  is Neonyne's look verdict (04/05 gate), else author all 16.
- Sources: S from existing transparent 2D MC
  (`your_files/elyra-2d-mc/char_elyra_mc_2d.png`); N/E from the concept
  sheet back/side views (`user/files/1000536271_2_pbko.png`, E flipped to
  face right), background flood-removed, disconnected purple crystals
  dropped; SSE/SE/ESE and NNE/NE/ENE are **derived turns**
  (squash + shear + far-side shading), not hand-painted 3/4 views.
  Halo arc redrawn gold (source halo is sub-pixel at this cell).
- **Layered parts** per authored facing (`parts/<DIR>/`): cloak, leg_l,
  leg_r, torso, arm_l, arm_r, scarf, head, halo (z0–z8), each with
  **hidden caps**: the part expands up to 7 px under higher-z neighbours
  with nearest-colour fill, so joint rotation does not open transparent
  holes. Caps are edge-extended/inpainted, not hand-painted underlayers.
  Rest composite of parts = cell art exactly (alpha diff 0 px, all 9).
- **12 separate 2D white crystal shards** (`shards/shard_00..11.png`),
  code-driven orbit layer in the rig, never baked into the body.
- **Rig** (`project/`, Blazium 0.9.149): Skeleton2D + 10 Bone2D
  (hips root + 9 part bones) in a transparent 256×320 SubViewport →
  ViewportTexture on vertical Sprite3D billboard `FIXED_Y`,
  alpha-cut discard 0.5, nearest-with-mipmaps, contact blob shadow,
  greybox iso plaza. Bigger character: 2.35 m quad, body ≈1.94 m.
  AnimationPlayer clips **idle** (2.0 s), **walk** (0.64 s),
  **dash** (0.36 s) keying bone rotation/position/scale; direction
  switching swaps part textures + mirror flip. Demo loop walks all 16
  directions, then dash, then idle.
- Rebuild: `python3 tools/build_art.py && python3 tools/contact_sheet.py`
  then copy `parts/*` + `parts_manifest.json` into `project/`.
  Capture: `xvfb-run -a ~/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64 --path project --resolution 1280x720 -- proof/frames`

## Proof

- `proof/contact_sheet_16dir.png` — all 16 facings, authored/mirror tags.
- `proof/parts_and_shards.png` — z0–z8 parts (S) + 12 shards.
- `proof/plaza_proof_close.png` — real Blazium renderer, iso
  −35.264°/45°, ortho 5.2 m, SE walk.
- `proof/plaza_proof_ortho9.png` — same at ortho 9.0 m (04 proposal
  8.5–9.5 m gameplay framing A/B).
- `proof/elyra_16dir_walk.gif` — 16-dir walk + dash + idle capture.
- `proof/frames/` — 234 captured frames @30 fps timeline.

## QC candidate → final criteria (honest)

| Criterion | Verdict |
|---|---|
| 16 facings present, same cell/baseline, turn order readable | PASS (contact sheet) |
| Rest composite = authored cell, no missing pixels | PASS (alpha diff 0, 9/9) |
| Hidden caps on lower parts (cloak/legs/torso/scarf) | PASS (cap px in `parts_manifest.json`) |
| 12 separate white 2D shards, countable | PASS |
| Skeleton2D/Bone2D rig + idle/walk/dash in real Blazium | see proof; script errors = FAIL if present in capture log |
| Iso −35.264°/45° plaza proof, feet planted, blob shadow | see proof pics |
| Hand-painted true 3/4 + side-profile quality (ESE/ENE derived) | FAIL for final — derived turns, needs artist pass |
| Head share 4–4.5 heads (04 proposal) | FAIL — concept proportions kept, head reads small |
| Palette 24–40 colours (04 proposal) | FAIL (close) — 43–44 |
| Mirror asymmetry accepted | NOT RUN — Neonyne verdict |
| HD1–HD5 / PX7–PX11 / R2D1–R2D6 gates | NOT RUN |
| Device FPS/touch/thermal (POCO) | NOT RUN |
| Combat poses, hurt/death, shard weapon forms | NOT RUN / not built |
| Neonyne identity/look verdict | NOT RUN |

## Limits

Derived intermediate facings will pop/squash-read on slow turns;
region-cut parts (rectangular ownership bands) can seam at extreme
rotations despite caps; arm caps are thin on some facings (arm_l cap
0 px on ESE/ENE/NNE — torso cap behind covers); small baked purple
crystal glints remain in cloak art on E/N; SubViewport-per-character
cost unproven on device; greybox plaza is not Briarford.
