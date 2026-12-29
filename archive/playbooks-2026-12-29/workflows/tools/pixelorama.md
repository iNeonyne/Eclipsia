# Pixelorama — Playbook (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: Pixelorama (sprite-sheet authoring/export; route = `../127-sprite-sheet-making-pixelorama.md`). Status (verified 2026-12-28): INSTALLED 1.2.5 (BOUNDARIES Tool Status). Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = role 05; unblock = body evidence (export smoke SS1 in 127).

## Version / path / licence

- **Pixelorama 1.2.5**, **MIT**, official GitHub Linux-64bit
  release; SHA256 verified against the release digest at install
  (machine-local record `~/workspace/tools/ENV.md`, tool pass 2,
  2026-12-28).
- Install dir `~/workspace/tools/pixelorama/Pixelorama-Linux-64bit/`
  (`Pixelorama.x86_64` + `Pixelorama.pck` + `pixelorama_data/`
  brushes/palettes/patterns). Callable as
  **`~/workspace/tools/bin/pixelorama`** (symlink to the binary;
  `export PATH="$HOME/workspace/tools/bin:$PATH"` makes bare
  `pixelorama` work). There is no `bin/` inside the Pixelorama
  install dir — do not cite that path.
- Free Aseprite alternative. **Aseprite is paid and NOT
  installed** (trial cannot save; BOUNDARIES Tool Status) — never
  write an Aseprite step into a ticket. LibreSprite is likewise
  NOT installed and superseded by this route
  (`libresprite.md` is historical only).

## Verified commands (2026-12-28, this machine)

```sh
~/workspace/tools/bin/pixelorama --headless --help   # exit 0; prints GODOT ENGINE help, not Pixelorama CLI help
~/workspace/tools/bin/pixelorama --version          # exit 0; prints the Godot engine version (4.8.stable…), NOT 1.2.5
# Sprite-sheet export (canonical form; user args go after `--`):
~/workspace/tools/bin/pixelorama --headless --quit -- file.pxo --spritesheet --json --output sheet.png
```

- The `1.2.5` version claim rests on the install record
  (`ENV.md` + release tarball in `~/workspace/tools/downloads/`),
  not on `--version` — Pixelorama is a Godot application and the
  engine answers `--version`/`--help` before the app sees them.
  Never "verify" the Pixelorama version with those flags.
- Further user-arg flags recorded at install (`ENV.md`):
  `--export`, `--frames 1-6`, `--scale`, `--split-layers`.
  They are **not re-verified here**; smoke-test any of them on a
  scratch `.pxo` before a production batch depends on it, and
  record the exact invocation in the batch manifest.
- Headless runs may print Godot shader-compiler `ERROR:` lines
  (`custom_samplers…`) and still exit 0 — harmless per the
  install smoke; judge success by exit code **and** the output
  file existing with the expected size, never by stderr silence.

## Eclipsia use

- **Sheet authoring:** frames/tags/layers for cast clips at the
  exact 121 cell (Elyra/NPC/enemy 256×384; small enemy 192×288;
  boss 384×512; shard 64×96), hand-fix at 1×, onion-skin review,
  then headless spritesheet + JSON export. Full route, naming,
  slicing and validation: `../127-sprite-sheet-making-pixelorama.md`.
- **Track discipline (120):** Elyra/NPC/portrait art is Track A
  detailed illustration — Pixelorama is the frame/layer/tag
  organiser and hand-fix surface, **not** a reason to posterise
  her into chunky pixel art or hard-lock her palette. Track B
  fake-pixel sources are cleaned with **Unfaker only**
  (`unfaker.md`) before they enter Pixelorama; **Pixel Snapper
  is BANNED** (PB-D13) — mention only as banned, never as a step.
- Export is an **authoring sheet**, not the shipping atlas:
  slice to named per-frame PNGs, validate (121 §9), then pack
  with `godot_universal_spritepacker` (`spritepacker.md`).

## When NOT to use

- Concept painting / soft illustration at large canvas, vector
  icons, 3D texturing — no installed paint/vector editor route
  (Krita/Inkscape NOT installed, BOUNDARIES); ticketed route only.
- Palette quantization / grid snapping of fake-pixel sources —
  that is Unfaker's job (Track B); doing it by eye in Pixelorama
  reintroduces mixels (120 §12).
- Rigging/skeletal animation — 05 owns the rig-vs-redraw split;
  Pixelorama frames are the redrawn-keys side of it, never a
  Skeleton2D substitute, and shards are never baked into body
  frames here (12 separate sprites, PB-D2/121 §5).
- Batch image surgery (chroma key, despill, dilation, slicing,
  contact sheets) — scripted Pillow/ImageMagick (120 §5), so it
  is repeatable and diffable; GUI-only steps do not scale to a
  293-frame Elyra set (121 §8).

## Gotchas

- `--help`/`--version` answer as Godot (see above). Pixelorama's
  own flags only work **after** the `--` separator, with
  `--headless --quit` before it; putting `--spritesheet` before
  `--` hands it to the engine, which ignores/errors on it.
- GUI authoring is human/maker work; agents drive the headless
  export + Pillow slicing/validation. Do not claim a GUI step
  was "run" headlessly — record who authored the `.pxo`.
- One `.pxo` per character × clip, tags per direction, fixed
  121 direction order — convention and rationale in 127 §3.
  Ad-hoc frame order makes the JSON/slicing step silently
  mislabel directions (validator catches copies, not swaps).
- Guide/pivot layers must not reach the export: hide or delete
  them in the export copy and verify the sheet pixels (127 §3);
  a baked baseline guide is a fringe/colour-law defect.
- `.pxo` masters are source files: keep them with the batch
  (manifest records hash + Pixelorama version); shipped tree
  gets PNGs/atlases per 41, not `.pxo` files.

## QC checklist — NOT RUN (export smoke owed)

- [ ] NOT RUN: scratch `.pxo` (known cell/frames/tags) →
  headless `--spritesheet --json` export exit 0; sheet size =
  frames × cell; JSON frame rects/tags match the `.pxo`.
  Owner: 127 maker; unblock = run it, record evidence.
- [ ] NOT RUN: `--frames`/`--scale`/`--split-layers`/`--export`
  each smoked once before production use (flags per `ENV.md`).
- [ ] PASS (2026-12-28): binary present at
  `~/workspace/tools/bin/pixelorama`; `--headless --help` and
  `--version` exit 0 (Godot engine answers — see above).
- Maker conformance only; no art-QC gate — Neonyne look verdict
  decides art (PB-D14).

## Sources

- Installed binary + `~/workspace/tools/ENV.md` tool-pass-2
  record (version, SHA256, CLI flags, Aseprite skip rationale).
- Internal: `../127-sprite-sheet-making-pixelorama.md`,
  `../121-hd2d-sprite-cast-contract.md`,
  `../120-ai-2d-sprite-cleanup-consistency.md`, `spritepacker.md`,
  `unfaker.md`, `../BOUNDARIES.md` (Tool Status)
  add the Pixelorama INSTALLED entry; this file does not edit it).
