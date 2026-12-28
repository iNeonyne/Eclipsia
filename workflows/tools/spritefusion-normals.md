# SpriteFusion Normals + ~~Pixel Snapper (BANNED)~~ — Playbook (Eclipsia)

> ⛔ **Pixel Snapper is BANNED by the user (2026-12-28)** — do not install, build or run it. Allowed alternative for Track B fake-pixel cleanup only: **Unfaker** ([unfaker.md](unfaker.md), playbook `workflows/120-ai-2d-sprite-cleanup-consistency.md`). §B below is struck/archived history.

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> ⚠️ **DELETED 2026-12-27 — historical record only. Do not run, do not re-download without Neonyne go.** See BOUNDARIES.md rule 7 and `tools/APPS.md (machine-local record, wiped/not in repo)`.


Two separate tools by Hugo Duprez (Hugo-Dz). Do not conflate them: ~~§A normals = default~~ (NOT INSTALLED), ~~§B snapper = optional cleanup~~ (BANNED).

Context for both: **3D isometric, pixel-texture, mobile-only Android, Blazium/Godot, agents headless**. Important 3D note: a mesh's tangent-space normal map should ideally derive from geometry/baking (Blender) or authored height. Sprite-derived normals (§A) are for **alpha cards, billboards, decals, flat props and any remaining 2D sprites** — and as a cheap relief layer on pixel textures only when a ticket proves it reads correctly under the iso camera/light. Never present a sprite normal as a baked mesh normal.

---

~~## §A spritefusion-sprite-normals (DEFAULT normal route)~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).

### Version / path / licence
- **0.1.0** (HEAD `d14b067`), `tools/bin/spritefusion-sprite-normals (machine-local, wiped)` (src `tools/spritefusion-sprite-normals/`, Rust), **MIT**.

### Eclipsia use
- Default normal maps for architecture/vegetation/stone/emissive **cards/sprites/decals**: defaults, OpenGL green-up, alpha preserved (100% alpha match in integrator test), moderate even contrast, ~3 s/asset.
- Animated sheets via `--frame-size` (normal atlas + colour atlas + JSON) if a 2D animated element is ticketed.

### When NOT to use
- Hero exception already ticketed to Laigter (never mix generators per-asset/set — consistency rule; see laigter.md).
- True 3D mesh normal baking (Blender bake from high-poly/height) or tiling PBR texture normals from height (material pipeline) — sprite silhouette relief is the wrong signal.
- Opaque tiling textures with no silhouette: shape term invents relief from image borders. Ticket must justify + prove in-engine.
- Painting normals by hand / PixelLight-generated normals: superseded by this default.

### Step workflow
1. Input = final cut diffuse PNG (pixfix route done, binary alpha, trimmed/padded as atlas requires). Normal must end same size/alpha/rects as diffuse (and emissive).
2. Run defaults first (strength 1.5, detail 6, shape 1.15). Change one parameter at a time only with lit-preview evidence; record non-defaults in manifest.
3. Validate: size = diffuse, alpha match 100%, flat areas ≈ neutral (128,128,255), no NaN/black patches.
4. Blazium import as **data texture: sRGB off**, same filter/mips as diffuse; assign via `CanvasTexture` (2D) or material normal slot (3D card). Light test: moving light above/below/left/right — bright side must face light; green inverted = wrong format, fix format not art.
5. Capture day + night / torch-lit in-engine at phone viewport; independent QC.

### Exact commands
```bash
tools/bin/spritefusion-sprite-normals (machine-local, wiped) sprite.png -o sprite_n.png
# Batch to a folder (writes <stem>_n.png per input)
tools/bin/spritefusion-sprite-normals (machine-local, wiped) a.png b.png --output-dir out/ --force
# Sheet cells
tools/bin/spritefusion-sprite-normals (machine-local, wiped) sheet.png --frame-size 64x64 -o sheet_n.png
tools/bin/spritefusion-sprite-normals (machine-local, wiped) --help
# Defaults: --normal-strength 1.5 --detail-strength 6 --detail-scale 0.6
#           --shape-strength 1.15 --shape-radius 4 --shape-softness 1.15
#           --alpha-threshold 0.03 --normal-format opengl
```
- `--normal-format directx` reverses green — **never for Blazium/Godot** (OpenGL). `--invert-x/y` only to fix a proven axis error, recorded.
- Input caps upstream (~64 MiB / ~4.2M px, ≤256 frames): split huge atlases.

### Gotchas
- Painted highlights/shading become fake relief (detail term reads luminance): neutral midday base art is a prerequisite; sunset/baked-shadow art gives wrong normals.
- sRGB sampling of a normal map = wrong lighting that looks like an art bug. Check `.import` first.
- Normal without matching alpha/rects in atlas = bleeding relief from neighbours.
- Strength cranking for "more 3D" = harsh mobile specular crawl; judge lit, in motion, at device size.

### QC (§A)
- [ ] PASS/FAIL: size/alpha match diffuse 100%; neutral flats; OpenGL format.
- [ ] PASS/FAIL: lit preview 4-direction light test correct; day/night in-engine capture pass.
- [ ] PASS/FAIL: manifest records generator + parameters (defaults stated explicitly).
- [ ] NOT RUN: device lighting/perf until Android build.

### Verdict (§A)
~~**KEEP — default normal generator** for cards/sprites/decals. Laigter = recorded hero exception only.~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).

---

~~## §B spritefusion-pixel-snapper (OPTIONAL cleanup only)~~

~~### Version / path / licence~~
~~- **1.0.0** (HEAD `02f9315`), `tools/bin/spritefusion-pixel-snapper (machine-local, wiped)` (1.5 MB), **MIT (Hugo Duprez)**.~~

~~### Eclipsia use~~
~~- Optional rescue of messy AI-generated pixel art: snap inconsistent pixels to a grid + palette quantise, when pixfix/manual cleanup is insufficient and detail loss is acceptable.~~
~~- Local evidence: auto pixel-size ~5px shrank 640-tall sprites to ~137px native grid — chunky, high detail lost, **too coarse for Eclipsia high-detail style**; `--pixel-size 2` + 128 colours (325×320) stayed close to original.~~

~~### When NOT to use~~
~~- Default pipeline step. Final/approved assets. Pixel textures authored on-grid in LibreSprite. Anything where palette quantise would shift approved colours (hard palette lock already rejected; Resurrect 64 = guide only).~~
~~- As a substitute for regenerating a bad asset.~~

~~### Step workflow~~
~~1. Ticket states why snapper (vs pixfix/regenerate/manual) and acceptable output size/colour count.~~
~~2. Try `--pixel-size 2` + high colour count (128) first; compare side-by-side at in-game size vs original; only go coarser with evidence.~~
~~3. Re-run cut/QC after snapping (alpha, fringe, palette); snapper output is a new candidate, not final.~~

~~### Exact commands~~
~~```bash~~
~~tools/bin/spritefusion-pixel-snapper (machine-local, wiped) in.png out.png 128 --pixel-size 2~~
~~tools/bin/spritefusion-pixel-snapper (machine-local, wiped) in.png out.png 16~~
~~tools/bin/spritefusion-pixel-snapper (machine-local, wiped) inputs/ outputs/ 64   # batch dir~~
~~tools/bin/spritefusion-pixel-snapper (machine-local, wiped) in.png out.png --palette 0d2b45,ffecd6~~
~~tools/bin/spritefusion-pixel-snapper (machine-local, wiped) --help~~
~~```~~
~~- `[COLORS]` defaults 16 — almost always wrong for Eclipsia detail; pass explicitly. `--pixel-size` 1..half smallest dimension.~~

~~### Gotchas~~
~~- Auto pixel-size detection is the main hazard (over-shrink). Always pass `--pixel-size` for Eclipsia work.~~
~~- Quantise posterises gradients/dither; check faces/crystal/emissive areas closely.~~
~~- Output size changes break atlas rects/UVs — re-validate downstream.~~

~~### QC (§B)~~
~~- [ ] PASS/FAIL: before/after side-by-side at game size; detail loss accepted in ticket.~~
~~- [ ] PASS/FAIL: size/palette/alpha re-validated; downstream rects updated.~~
~~- [ ] NOT RUN: final status — snapper output still needs independent QC.~~

~~### Verdict (§B)~~
~~**DEMOTE/OPTIONAL — cleanup rescue only, never default.**~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).


## Sources
- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (both tools, tests, integrator verdicts 2026-12-27).
- ~~https://github.com/Hugo-Dz/spritefusion-pixel-snapper~~ (BANNED — historical source only, do not fetch/build)
- https://opendeer.net/en/repo/hugo-dz/spritefusion-sprite-normals
