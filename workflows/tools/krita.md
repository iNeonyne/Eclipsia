# Krita — Playbook (Eclipsia)

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


## Version / path / licence
- **5.3.5** (git `1706bc8`), `tools/apps/Krita.AppImage (machine-local, wiped)` (364 MB, sha256 `05bfa8e1…fa8`), **GPL-3.0**. Source: download.kde.org/stable/krita/5.3.5 (chosen over 6.0.5 major). Local record: `tools/APPS.md (machine-local record, wiped/not in repo)`.
- Context: Eclipsia = **3D isometric, pixel-texture, mobile-only Android, Blazium/Godot, agents headless**. Krita is a paint program, not a 3D or pixel-grid editor.

## Eclipsia use
- **Concept painting, colour scripts, paintovers** of Blazium screenshots / greybox captures — decide look before building.
- **Texture paint (secondary):** large soft albedo work that will be downscaled/quantised into a pixel texture (e.g. painted stone/wood base, hand-painted variation overlay, emissive mask painting, roughness/AO touch-up). Paint at 2–4× final texture size, then reduce + palette-snap in Krita/PIL/LibreSprite (54 recipe; LibreSprite revived 2026-12-28); never ship the soft original as a "pixel texture".
- Reference sheets: Elyra/character turnaround paintover, prop colour variants, UI mood frames (final icons → Inkscape, 51).

## When NOT to use
- Production pixel textures at final resolution: Krita touch-up/cluster surgery only per 54 (hard brush, palettize); route final pixel work to LibreSprite/Pixelorama (revived/installed 2026-12-28, tools/libresprite + 22).
- UV unwrapping, baking, sculpting, retopo → Blender. Krita has no mesh/UV-island workflow for agents.
~~- Normal-map generation → Laigter hero-exception only (revived 2026-12-28; spritefusion-normals DELETED, no default generator — 04 SL rules govern); do not hand-paint normals.~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
- Anything requiring a live GUI session as proof: agents are headless; a `.kra` nobody exported proves nothing.

## Step workflow
1. Start from a real capture (Blazium renderer screenshot) or a flat UV/texture template PNG with known dimensions; record canvas size, colour space (sRGB, 8-bit/channel for game textures), and target final texture size in the ticket.
2. Paint on named layers: `base`, `variation`, `emissive`, `paintover-notes`. Keep a locked reference layer; never flatten the master `.kra`.
3. For textures: check tiling early (wrap-around preview / offset 50% and paint the seam); keep detail scale consistent with texel density of neighbouring assets — zoom to final in-game size, not 400%.
4. Export PNG per layer/output via CLI (below). Then pixel-ify: downscale nearest or area as ticket specifies, palette/quantise check, trim/alpha validation in PIL.
5. Import into Blazium, capture in-scene at iso camera distance on a phone-sized viewport; independent QC judges there, not in Krita.

## Exact headless / agent commands
Krita AppImage ships **xcb only** (no offscreen Qt plugin) — `QT_QPA_PLATFORM=offscreen` fails. Use xvfb + workspace TMPDIR/HOME (`/tmp` is 512 MB and fills during extraction; extraction cache ~1.3 GB if left):

```bash
cd tools/apps (machine-local, wiped)
mkdir -p .tmp .home
TMPDIR=$PWD/.tmp HOME=$PWD/.home \
LD_LIBRARY_PATH=$PWD/libs/usr/lib/x86_64-linux-gnu \
  xvfb-run -a ./Krita.AppImage --appimage-extract-and-run --version
# Export / convert (official CLI form: krita <in> --export --export-filename <out>)
TMPDIR=$PWD/.tmp HOME=$PWD/.home \
LD_LIBRARY_PATH=$PWD/libs/usr/lib/x86_64-linux-gnu \
  xvfb-run -a ./Krita.AppImage --appimage-extract-and-run \
  /abs/path/concept.kra --export --export-filename /abs/path/concept.png
# Animation sequence export if ever needed:
#   ... --export-sequence --export-filename frame.png anim.kra
rm -rf .tmp .home   # always clean extraction cache
```

- Use absolute paths for in/out (cwd changes under xvfb/AppImage are a classic silent-failure source).
- `kritarunner` (Python scripting) exists upstream but is fragile: known issues with a GUI instance running / module-name script loading. **Not the Eclipsia route** — do not build pipeline steps on it without a spike ticket proving it on 5.3.5 here.
- One Krita process at a time; parallel agents each need their own `.tmp`/`.home` (e.g. `.tmp-$TICKET`) or they corrupt each other's extraction/config.

## Gotchas
- xcb-only: forgetting `xvfb-run -a` = immediate Qt platform plugin error, not a Krita bug.
- Default `/tmp` TMPDIR fills mid-extraction → truncated/corrupt runs. Workspace TMPDIR is mandatory (APPS.md).
- Colour management: export PNG in sRGB; a wide-gamut/linear `.kra` exported carelessly shifts colours vs the approved concept. Normal/emissive data textures must never go through colour-managed paint/export.
- Brush texture/AA at final pixel size = mush on mobile; always judge at final texture resolution and in-engine.
- Large canvas + many layers under xvfb on shared VM: slow, RAM-heavy. Keep concepts ≤ ~2048px unless ticket says otherwise; close/clean after export.
- `--export` overwrites silently — export to a versioned filename, hash before/after if replacing an approved concept.

## QC checklist
- [ ] PASS/FAIL: `--version` prints 5.3.5 via xvfb recipe; exit code 0.
- [ ] PASS/FAIL: exported PNG exists, dimensions/colour space as ticketed, non-blank (PIL extrema/unique colours).
- [ ] PASS/FAIL: texture outputs tile (edge-wrap diff check) and read at final size / in Blazium iso capture.
- [ ] PASS/FAIL: master `.kra` kept unflattened with named layers; no production sprite shipped direct from Krita.
- [ ] NOT RUN (state explicitly): device look, FPS, touch — Krita proves none of these.

## Verdict
~~**KEEP — concept/texture-paint only.** Demote any "final pixel asset from Krita" claim on sight; final pixel work is 54 craft + LibreSprite/Pixelorama + in-engine QC (revived/installed 2026-12-28).~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).

## Sources
- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (version, path, xcb/xvfb gotcha, recipe).
- https://docs.krita.org/en/reference_manual/linux_command_line.html
- https://docs.krita.org/en/reference_manual.html
