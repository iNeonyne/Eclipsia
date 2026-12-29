---
name: sprite-sheet
description: Turn cleaned/authored frames into a validated shipping atlas via Pixelorama; NOT for cleanup (120), contract numbers (121), timing (05/25), or import policy (41/01).
version: 0.1.1
status: candidate
date: 2026-12-28
owner: role 05 · source playbooks: 127 (121, 120, 05, 41 pointers)
---
# Sprite Sheet — Pixelorama authoring → validated atlas

Authority: `../../127-sprite-sheet-making-pixelorama.md`. This pack
only sequences it; on conflict 127's owners win (121 contract, 120
cleanup, 05/25 timing, 41 import/budgets). Tool truth: BOUNDARIES
Tool Status + `../../tools/pixelorama.md` — verify there, do not
restate versions/paths from memory. Two sheets, never conflated
(127 §0): Pixelorama authoring sheet (review/slicing, never ships)
vs spritepacker shipping atlas (padding 4, no trim).

Identity locks (PB-D2–D5 + LEDGER D24–D26, BOUNDARIES reconciled): idle 0
crystals; no ear units, no chest/side core; blue segmented spine core back-
only (upper-back→waist, gold-framed, 8 orbs as drawn, D25); purple scarf
wrap + long tail kept (<15% with lining); black cloth gloves with gold trim;
blue/navy allowed; Dual crystal daggers combat-only, white/pale-ice never
purple. Detail: BOUNDARIES/31 — this line is a pointer, not a second lock
table.
Daggers never enter the body file. 100%-done rule (132 §9): a candidate is
never listed/shown as a finished asset; only 100% finished + checked +
Neonyne look verdict on that exact version counts, and any later change
removes it until re-verdicted. Strictly-final art: 0 (CURRENT cycle 20);
Elyra direction approval ≠ candidate verdict, cycle-20 Elyra
look/integration NOT RUN.

## Trigger / inputs
- Trigger: one character × one clip of frames is ready to assemble,
  export, slice, validate, and pack.
- Inputs: frames cleaned under 120 (Track A detailed cast default;
  Track B fake-pixel via **Unfaker only**) or authored at final
  cell size. Raw generation is never the shipped sprite — importing
  it into a `.pxo` does not clean it (127 §1).
- One batch = one character × one clip; never mix characters in a
  `.pxo`. Pixel Snapper BANNED (PB-D13); Aseprite/LibreSprite not
  installed — no ticket may name them as a step (127 §1).

## Steps
1. Project setup (§2): canvas = exact 121 tier cell, author at 1×,
   batch palette/ramp set identical every frame (record file+hash),
   pivot/sole/head guides on a guide layer excluded from export.
2. Frames/tags/layers per §3 convention: direction-major in 121
   order, one `<clip>_<dir>` tag per direction (subset states tag
   only their subset), fixed layer stack (`overlay_asym` / `body`
   / `glow` / `guide`). DMG overlays are their own part set; no
   DMG4 file. Held poses recorded; Pixelorama durations are
   preview only — timing/markers live in the 05/25 table.
3. Authoring checks (§4): onion-skin registration, turn test,
   identity at 100% **and** phone size. >~25% silhouette/face
   redraw needed = reject the source, not heroic repaint.
4. Export headless spritesheet + JSON (§5; exact invocation in
   `tools/pixelorama.md`, record it + tool version in manifest).
   Verify exit 0 **and** sheet size = grid × cell, JSON frame
   count = tag counts, no guide colour present.
5. Slice with Pillow from JSON rects (no trim/rescale/re-centre;
   full cell, pivot intact), naming per §5 / 120 §10 / 41 §3.
6. Validate (Checks below), contact sheet + metrics JSON, batch
   manifest (§6 fields). No manifest = no handoff (41 §10).
7. Pack shipping atlas (§7: padding 4, trimming off, no rotation,
   ≤2048², record pitch/occupancy); hand off atlas + resources +
   manifest + contact sheet + known defects to 01/41.

## Checks
```sh
python3 tools/studio/sprite_validator.py --tier elyra --json cleaned/
# idle crystal/shard files FAIL by default (D24); never --expect-shards 12
```
- Batch handoff runs **without** `--no-directions`; FAIL blocks
  packing, WARN = fix or recorded waiver. Label known caveats:
  blue/navy allowed, never a validator FAIL/WARN (PB-D4/D21,
  validator updated cycle 11); DMG grouping not yet implemented, so
  10/28/33 + zero-DMG4 is a manifest/manual check (121 §9).
- Known-bad test: wrong-cell frame and identical-bytes-across-
  directions fixture must FAIL before the batch is trusted.
- Order is fixed: Unfaker (Track B) → 120 cleanup → Pixelorama →
  slice → validate → pack. pngquant never on cast; oxipng
  lossless only for repo copies (121 §7).
- Gates SS1–SS3 (127 §9) honest PASS/FAIL/NOT RUN; NOT RUN
  2026-12-28. A packed atlas is not a perf PASS or a finished
  asset (residency proof vs D27 guides + 132 §9 still owed).

## Evidence
`.pxo` + hash, authoring sheet/JSON, sliced PNGs, validator JSON,
contact sheet, atlas actuals, full batch manifest (§6), handoff
(129 §2) pinning "ran sprite-sheet v0.1.1".

## Failure modes (127 §8)
- Direction swap with validator green → tag/frame order broke §3;
  re-export, manifest diff. Baked guide/dagger → exclude + pixel-check.
- Posterised Track A art → soft palette lock, reject batch.
  Atlas bleed → shipped authoring sheet or skipped padding/dilation.
  Flat-fps clip → restore 05/25 ms table. Cell drift → canvas = cell.

## Boundaries
Maker conformance + Neonyne look verdict; no art-QC gate (PB-D14).
Slicing/validation scripts = code, independent QC (maker ≠ checker).
Import settings are 41/01's — record what was produced, do not
choose import policy. No asset push/publish without explicit
Neonyne approval.

## Changelog
- 2026-12-28 — v0.1.0 candidate extracted from 127 (129 §5).
- 2026-12-28 — v0.1.1 stale-sync vs BOUNDARIES PB-D1–D15 +
  CURRENT cycle 20 (MC locks, 100%-done rule 132 §9); candidate.
