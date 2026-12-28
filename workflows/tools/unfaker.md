# Unfaker (unfake-cli) — Playbook (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, blue allowed, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: Unfaker (unfake-cli). Status (verified 2026-12-28): INSTALLED. Unfaker 1.4.0 allowed, Track B fake-pixel cleanup only (120); Pixel Snapper BANNED. Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: `../BOUNDARIES.md`.

## Version / path / licence

- **unfake-cli 1.4.0** (jenissimo/unfake.js, tag commit
  `663686899e8394dfda25efd7f2a947f008c6f676`), static-pie x86_64
  musl binary at `~/workspace/tools/unfaker/unfake`; tarball +
  `README-INSTALL.txt` beside it. **MIT**; quantization uses
  imagequant/libimagequant — local arm's-length tool use only, do
  not embed in distributed game/tool without a licence decision.
- No `--version` flag. Verified 2026-12-28 by running `--help` and
  each subcommand `--help` on the installed binary; **only commands
  verified that way are documented below.**

## Verified commands (exact, from `--help` 2026-12-28)

```sh
~/workspace/tools/unfaker/unfake --help
# Commands: detect, snap, downscale, quantize, eval-bghira, help

# Detect pixel grid scale (fractional, e.g. 10.24, for resampled grids)
~/workspace/tools/unfaker/unfake detect <input.png> [--method runs|acpeak|tiled|auto] [--integer] [--manifest m.json]
#   -m/--method default: tiled

# Snap image to grid (crop to aligned bounds); --scale required
~/workspace/tools/unfaker/unfake snap <input.png> --scale <SCALE> [-o out.png] [--manifest m.json]

# Downscale by block factor; --scale required (non-integer samples a fractional grid)
~/workspace/tools/unfaker/unfake downscale <input.png> --scale <SCALE> [-o out.png] [--method nearest|median|mode|dominant|qvote] [--dom-threshold 0.15] [--no-align] [--no-elastic] [--manifest m.json]
#   -m/--method default: dominant; --no-elastic keeps a fixed grid
#   where hand-drawn cells jitter around the scale

# Quantize palette (RGB only; alpha copied through untouched)
~/workspace/tools/unfaker/unfake quantize <input.png> [-o out.png] [-c <COLORS>] [--palette "#14101C,#3A2A4A"|palette.txt]  # purple-black family example (PB-D4: blue/navy allowed; token by choice) [--reserve-color "#RRGGBB"] [--reserve-tolerance 0] [--manifest m.json]
#   -c/--colors default: 16 (incl. reserved colour when set)
```

`eval-bghira` exists (detector evaluation on a corpus) — not a
production route; not documented further.

## Eclipsia use (Track B only)

- Fake-pixel cleanup of generated/painted bases before palette/alpha
  conformance (roles 05/06, topic 120): detect grid → snap/downscale
  → quantize to the recorded ramp (fixed `--palette` preferred over
  free quantization for cast consistency).
- **Sanity-check detected scale before downscaling** (install smoke
  2026-12-28: default `tiled` reported 15 for a 16 px-cell 256 px
  test; `auto`/`runs` reported 16 on the clean version). Cross-check
  with `--method auto` and known canvas maths (256×384 cast).
- Reserve-colour: protect a locked signal colour (e.g. shard white,
  RED telegraph) with `--reserve-color` so quantization cannot drift
  it; verify alpha untouched after quantize (RGB-only contract).
- Manifests (`--manifest`) record scale/palette/params per asset —
  keep with the asset manifest entry.
- After Unfaker: Pillow/ImageMagick conformance checks, spritepacker
  atlas, oxipng last. Maker conformance only — no art-QC gate;
  Neonyne look verdict decides. Candidate ≠ final.

## When NOT to use

- As a substitute for designing at 256×384 with the locked palette;
  cleanup cannot rescue wrong identity/silhouette (role 05).
- Batch-default on every sprite without per-asset scale verification.
- Any hosted demo with unreleased art. Pixel Snapper for anything —
  BANNED, no exceptions.

## Sources

- Installed binary `--help` output (2026-12-28) + `~/workspace/tools/unfaker/README-INSTALL.txt` (source, hash, smoke).
- Internal: `../120-ai-2d-sprite-cleanup-consistency.md`, `../BOUNDARIES.md`.
