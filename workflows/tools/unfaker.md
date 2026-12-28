# Unfaker (Unfake.js) — Playbook (Eclipsia)

> ✅ **ALLOWED by the user (2026-12-28), Track B only.** ~~Pixel Snapper~~
> is **BANNED** — Unfaker is the allowed fake-pixel cleanup route instead.
> ⚠️ **NOT INSTALLED / NOT VERIFIED (2026-12-28):** Unfaker is not among the
> locally installed tools (Blazium, Blender, Git LFS only, machine-local).
> This file unblocks it as a candidate; first install/build/run needs an
> approved ticket recording exact upstream, version/commit, licence and
> hash. Do not upload unreleased cast art to any hosted/browser demo —
> run locally only.

Context: HD-2D detailed 2D cast **256x384**, 8-direction guaranteed /
16-direction stretch, isometric 3D town, mobile-only Android,
Blazium 0.9.149. Design authority:
`workflows/120-ai-2d-sprite-cleanup-consistency.md` (Track A detailed cast
vs Track B fake-pixel); this file is the per-tool companion.

## Version / path / licence

- **Unfake.js / Unfaker** (jenissimo): browser tool + Rust/WASM core +
  native CLI (`unfake detect/snap/downscale/quantize`, JSON manifest),
  per playbook 120 §4. **MIT** for Unfake itself; its quantization path
  uses imagequant/libimagequant (GPL-3.0-or-later or paid commercial) —
  arm's-length local tool use only; embedding the core/libimagequant into
  a distributed tool or the game needs a licence decision first
  (playbook 120 §4).
- No verified local version/path yet (NOT INSTALLED above). Record them
  here in the install ticket; do not quote a version from memory.

## Eclipsia use (Track B only)

- True fake-pixel sources only: visible chunky cells with inconsistent
  size/position, drifting grid, colour bleeding between cells (small
  icons, retro props, a deliberately pixel-grid variant if 04/30 choose
  that medium). Scale detection → grid snap → dominant/median downscale
  to native 1× → fixed-palette quantization → alpha binarization, with
  manifest output (playbook 120 Track B).
- **Never Track A:** Elyra/NPC/portrait detailed 256x384 cast gets no
  grid snapping and no aggressive quantization — alpha hygiene, soft
  palette lock, identity/direction conformance and hand-fix only
  (playbook 120 Track A).
- Morph/jaggy cleanup OFF by default on faces/eyes/highlights (eats
  1-px identity detail). Slice sheets first and process per frame;
  verify frame widths/registration afterwards — tool output is a
  *candidate* entering hand-fix + gates, never a final asset.

## When NOT to use

- Detailed HD-2D cast sprites (Track A), on-grid authored pixel art, or
  as a substitute for regenerating/hand-fixing a bad source.
- Hosted demos with unreleased art; paid tiers/services without explicit
  user go; embedding its quantization core without a licence decision.

## Step workflow (after install ticket)

1. Ticket names the Track B source, why it is fake-pixel (400% cell-size
   test, playbook 120), target native size and fixed palette.
2. Detect scale, sanity-check the detected cell size against the source;
   snap/downscale per frame; quantize to the fixed palette only.
3. Re-run alpha/palette/identity/width checks (playbook 120 metrics);
   hand-fix; record tool version + parameters + manifest in the ticket.

## QC checklist

- [ ] PASS/FAIL/NOT RUN — install ticket recorded upstream/version/hash/licence
- [ ] PASS/FAIL/NOT RUN — Track B test passed; no Track A cast processed
- [ ] PASS/FAIL/NOT RUN — per-frame widths, alpha, palette re-validated
- [ ] PASS/FAIL/NOT RUN — before/after at in-game size; detail loss accepted

## Verdict

**ALLOWED — Track B primary candidate, NOT INSTALLED.** Unblocked
2026-12-28 (~~Pixel Snapper~~ BANNED; Unfaker allowed). Adoption proof
(bake-off/gates in playbook 120) is NOT RUN until the install ticket.

## Sources

- Playbook `workflows/120-ai-2d-sprite-cleanup-consistency.md` §3–§4.
- Upstream (verify at install time): https://jenissimo.itch.io/unfaker
  (evaluation only — never upload unreleased art).
