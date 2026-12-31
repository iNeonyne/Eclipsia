---
name: eclipsia-ui-ux
description: Eclipsia UI/UX in Blazium — greybox→Theme tokens→candidate skin, touch HUD, dialogue balloon skin, pause/settings menus, updater screens, accessibility. Replaces 3d-pixel-ui framing (native-res UI, style-agnostic tokens). Free/open/our-built only.
license: MIT
metadata: {author: Muse for Eclipsia, version: "1.0", created: "2026-12-31"}
---

# Eclipsia UI/UX (candidate wiring, 2026-12-31)

Supersedes `3d-pixel-ui` as the working skill (that file stays as
candidate-era history: 640 pixel direction). Surviving rule from it:
**dialogue/menus never render inside a low-res viewport** — UI is native
res on CanvasLayer, whatever the world style lock becomes.

## Money rule (owner, 2026-12-31)
Free/open/our-built only. **Parked/excluded:** paid UI/touch kits, Figma
or other design subscriptions, Aseprite or any paid editor, paid fonts/
icon packs. Allowed: Blazium Controls/Theme, Krita, Pixelorama,
ImageMagick, OFL/CC0 fonts and sprites with licence beside the files,
our generated candidate set.

## QC bar (owner, 2026-12-31)
Lock/final needs QC **≥85 + style ≥85** + owner look/UX verdict on POCO.
70–84 = usable candidate. <70 = redo. Maker never self-QC.

## Owner locks still owed (provisional choices flagged)
- **EN vs EN+AR: provisional EN.** Fonts are Liberation Sans/Serif
  (SIL OFL 1.1). AR would need an Arabic fallback font, shaping test and
  RTL layout pass *before* skin lock — decide before mass-producing text.
- **UI family: provisional candidate black-plate/gold** (113-sprite set,
  conditional PASS 2026-12-26). Layout code is family-agnostic; a re-skin
  replaces tokens/sprites in `eclipsia_theme.gd` only.

## Architecture (wired in game3d, candidate)
Greybox → Theme → skin. Screens are plain Controls with correct anchors;
one Theme carries the look.
- `game3d/scripts/ui/eclipsia_theme.gd` (`EclipsiaTheme`): tokens
  (plate `#101422`, plate2 `#1c243a`, gold `#d9a441`, gold-light
  `#f5d68c`, crystal white, text `#f4f1e6`), fonts, StyleBoxes.
  `EclipsiaTheme.apply(root_control, text_scale)` at the top Control of
  each CanvasLayer (CanvasLayer subtrees don't inherit window theme).
  Text scale S/M/L = 0.9/1.0/1.2.
- Sprite plates (dialogue/menu panels) as 9-patch `StyleBoxTexture` with
  small texture margins (~20 px); **small controls use flat token
  StyleBoxes** — sprite plates distort below ~150 px wide (proved in
  proof screenshots). Slider knob/toggle icons need resized derivatives
  (`*_small.png`, 36/48 px); Theme icons don't scale.
- `skin_dialogue(panel, name, body)` = balloon **skin only**. Dialogue
  logic/merge core is Lane 2 (Dialogue Manager); integration point:
  Lane 2 owns lines/choices/signals, this owns panel/name/chevron look.
  Chevron must NOT be a PanelContainer child (container stretches it
  full-rect) — parent it to the panel's host, sync visibility.
  Choice Buttons created later inherit the root theme automatically.
- `skin_objective(label)`: labelled status plate, never colour-alone.
- `game3d/scripts/ui/pause_menu.gd`: settings (Music/SFX/Ambience/UI
  sliders → `EclipsiaAudio` buses, mute, text size, Resume). Tree pause
  is opt-in (`pause_tree`) until pause semantics lock.
- Touch (`scripts/demo/touch_controls.gd`): floating-origin stick +
  ATK/USE candidate sprites, circle fallback, finger ownership by touch
  index, slide-off cancels held visual, focus-out resets (no stuck
  input), `mirror`/`opacity` options. Buttons 60 px, stick 104 px at
  640×360 design size; verify ≥48 dp on POCO (NOT RUN).
- Updater screens are first-class UI (progress/error/retry in plain
  language), themed like everything else; never a raw error code alone.

## Rules
- Purple = corruption/Elyra lining only, never UI trim (QC-UI-AUDIO #3).
- Ch1 HUD honesty in code, not mocks: FORM hidden, locked skills/ult
  show lock + reason, no menu screens for systems Ch1 doesn't have.
- Touch targets ≥48 dp, ≥8 dp gaps, centre third clear, safe areas
  (punch-hole side) proven on device, contrast ≥4.5:1 body text,
  colour never alone (icon + label + shape).
- Long-name (MAREN) and long-line dialogue tests; +30% pseudoloc
  overflow before localisation lock; bar labels clear of the fill.
- Assets: wired subset in `game3d/assets/ui/` (28 sprites + fonts).
  The 113 PNGs were missing on disk; regenerated exactly from the
  archived `make_ui.py`/`make_ui_extra.py` generators (manifest-verified
  113/113) — generators are the source, keep them with the set.

## Icons
Icons are a UI/UX stage: skill `eclipsia-icons`, doc
`studio/ICONS-PIPELINE.md`, shared master palette + consistency
validator. Route: AI sheet → simplify pixel (owner pick 3).

## Proof
- `blazium --headless --path game3d -s tests/test_audio_ui.gd` (theme,
  skin, menu sliders, touch targets/sprites, focus reset).
- Screenshots: demo `--proof=<dir>` (HUD/dialogue/updater) and
  `tests/proof_pause_menu.gd` under xvfb. Judging res is native 1280×720
  until style lock; demo design size is 640×360, screenshots upscale.
- POCO screenshots, thumb reach, multitouch, fresh-player session:
  **NOT RUN** — headless/layout checks are not UX proof.
