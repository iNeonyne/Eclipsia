# Laigter — Playbook (Eclipsia)

> ⚠️ **DELETED 2026-12-27 — historical record only. Do not run, do not re-download without Neonyne go.** See BOUNDARIES.md rule 7 and `~/workspace/tools/APPS.md`.


## Version / path / licence
- **1.13.1 AppImage** (binary prints **1.12.0**; 1.14.0 has no Linux asset), wrapper `~/workspace/tools/laigter/laigter` → extracted `squashfs-root/usr/bin/laigter` (129 MB with AppImage, SHA-256 `775572e0…a7c` verified), **GPL-3.0-or-later**. Local record: `~/workspace/tools/APPS.md`.
- Context: **3D isometric, pixel-texture, mobile-only Android, Blazium/Godot, agents headless**.

## Eclipsia use (hero exception only)
- **Recorded-exception hero normals**: a single hero card/sprite/prop where spritefusion-normals (§A default) demonstrably fails and Laigter's stronger bevel/height controls fix it — proven by lit side-by-side, approved in the ticket.
- Preset-driven repeatability for that hero set (`-r preset.ini` exported from Laigter GUI settings, kept with the asset).
- Specular/occlusion/parallax generation only if that same hero ticket adopts them (local test: occlusion near-all-white at default = weak, specular = blurry luminance — assume unusable until proven).

## When NOT to use
- **Default/batch normals** → spritefusion-normals. Integrator evidence: Laigter RGB no-alpha output, 82 s/3 assets, harsh (p5 lit 0.047 on shrine), over-bevel vs spritefusion alpha-match 100%, even contrast, ~3 s/asset.
- **Never mix generators within a set/scene family.** Mixed normal styles read as inconsistent lighting — a hard consistency rule. One generator per asset family, recorded in manifest.
- 3D mesh normal baking / tiling PBR normals from height → Blender/material pipeline. Laigter is a sprite tool.
- Directory-mode batch without care: it can ingest its own outputs (`_n` of `_n`). Always pass explicit file lists.

## Step workflow
1. Ticket records: hero asset, spritefusion failure evidence (lit capture), Laigter preset/parameters, scope (exactly which assets — no creep to the whole set).
2. Input = final cut diffuse (pixfix route, binary alpha). Keep a copy; Laigter writes suffix outputs beside/into `--location`.
3. Run `--no-gui` CLI (below). Then **restore alpha**: Laigter maps come out without sprite transparency — copy diffuse alpha onto each map (PIL), verify size/alpha match 100%.
4. Validate neutral flats, OpenGL green-up (light above/below test in Blazium; never invert Y twice — if spritefusion assets in same scene are correct and Laigter is inverted, fix Laigter output/preset, not engine).
5. Lit day/night/torch capture vs spritefusion version side-by-side; independent QC decides hero exception stands or reverts to default.

## Exact headless / agent commands
Wrapper already sets libEGL `LD_LIBRARY_PATH` (`tools/apps/libs`), `HOME` under `tools/laigter/.home`, and `xvfb-run -a` (xcb-only Qt). Do not bypass it with raw AppImage runs:

```bash
# Hero normal only (default preset)
~/workspace/tools/laigter/laigter --no-gui -d /abs/path/hero.png -n -l /abs/path/outdir
# With recorded preset (preferred for hero work)
~/workspace/tools/laigter/laigter --no-gui -d /abs/path/hero.png -n \
  -r /abs/path/hero-preset.ini -l /abs/path/outdir
# All maps (only if ticket adopts them): -n normal, -c specular, -o occlusion, -p parallax
~/workspace/tools/laigter/laigter --no-gui -d /abs/path/hero.png -n -c -o -p -l /abs/path/outdir
~/workspace/tools/laigter/laigter --help
```
- Outputs: `<stem>_n.png`, `_s`, `_o`, `_p` in location dir. Note upstream typo `--paralax-suffix` (one l) if suffix options are ever used — prefer defaults + rename in PIL step.
- `-d` accepts file, directory, or comma list upstream — Eclipsia rule: **explicit single files / explicit list only**, never a directory that may contain prior outputs.
- Slow (~27 s/asset locally): budget ticket time; do not parallel-spam xvfb instances on shared VM.

## Gotchas
- Version print 1.12.0 ≠ broken install: 1.13.1 AppImage binary reports 1.12.0 (also noted upstream). Record both numbers in tickets to avoid re-investigation.
- No alpha in outputs (see workflow step 3) — shipping raw Laigter normal = rectangular lit card edges.
- Over-bevel/harsh contrast at defaults; preset tuning is the work, not an afterthought. Low distance/height values suit pixel art upstream guidance.
- Occlusion/specular defaults weak/blurry locally — do not wire into materials without lit proof; mobile cost of extra maps is real.
- sRGB off on import (data texture), same rects/filter/mips as diffuse.
- GUI preset creation needs a display session; agents should reuse committed `.ini` presets, not invent GUI steps. New preset = spike under xvfb + commit the `.ini`.

## QC checklist
- [ ] PASS/FAIL: hero-exception ticket with spritefusion failure + lit side-by-side evidence.
- [ ] PASS/FAIL: alpha restored, size/alpha match diffuse 100%, neutral flats, green-up verified lit.
- [ ] PASS/FAIL: preset `.ini` + parameters committed/recorded; generator named in manifest; no mixed set.
- [ ] PASS/FAIL: in-Blazium day/night capture beats default; independent QC sign-off.
- [ ] NOT RUN (state it): specular/occlusion/parallax value, device perf, until separately proven.

## Verdict
**DEMOTE — hero-exception only, never default, never mixed.** Default remains spritefusion-normals.

## Sources
- Local: `~/workspace/tools/APPS.md` (version/path/wrapper, tests, integrator verdict 2026-12-27).
- https://github.com/azagaya/laigter
- https://deepwiki.com/azagaya/laigter/6-cli-mode
