# Navy scrim token — cycle 3 (maker lane)

Date: 2026-12-28 · HEAD `123a049` (cycle-2 uncommitted tree; Playbook wave
mid-commit). No git add/commit/push, `workflows/` untouched, no asset edits.
Maker only — independent QC owed (makers never self-QC).

## Decision applied
Internal UI token decision (not heraldry/D14): the dark-navy scrim/dim/
outline/button literals from `studio/evidence/navy-cycle3/README.md`
(hue 228–230°) now share one named dark-neutral token derived from the
existing approved `UiKit.INK`:

- `game/scripts/ui/ui_kit.gd:24`
  `const SCRIM := Color(0.06, 0.05, 0.038)` — INK
  `Color(0.15, 0.125, 0.094)` scaled 0.4 (warm dark-neutral, r>g>b).
  Max channel 0.06 matches the old dim value; outline/button discs get
  slightly darker at the same alpha (contrast preserved/improved).
  Call sites use `Color(UiKit.SCRIM, <original alpha>)` — alpha and role
  preserved, no visual redesign.

## Sites swapped (9)
The navy-cycle3 audit lists 9 sites in this class (brief said 10; the
audit enumeration is 4 dim + 3 outline + 2 button = 9, and a fresh
hue-band scan of `game/**/*.gd` confirms exactly these 9 — no 10th site
invented or found).

| Role | Site | Was | Now |
|---|---|---|---|
| dim | `game/scripts/ui/front_end_flow.gd:60` | `Color(0.01,0.02,0.06,0.78)` | `Color(UiKit.SCRIM, 0.78)` |
| dim | `game/scripts/ui/map_objective_journal_screen.gd:175` | `Color(0.01,0.02,0.06,0.72)` | `Color(UiKit.SCRIM, 0.72)` |
| dim | `game/scripts/ui/pause_settings_panel.gd:82` | `Color(0.01,0.02,0.06,0.72)` | `Color(UiKit.SCRIM, 0.72)` |
| dim | `game/scripts/ui/service_screen.gd:79` | `Color(0.01,0.02,0.06,0.72)` | `Color(UiKit.SCRIM, 0.72)` |
| outline | `game/scripts/ui/ui_kit.gd:82` | `Color(0.02,0.03,0.08,0.9)` | `Color(SCRIM, 0.9)` |
| outline | `game/scripts/ui/compact_hud.gd:187` | `Color(0.02,0.03,0.08,0.9)` | `Color(UiKit.SCRIM, 0.9)` |
| outline | `game/scripts/ui/dialogue_choice_polish.gd:41` | `Color(0.02,0.03,0.08,0.9)` | `Color(UiKit.SCRIM, 0.9)` |
| button disc | `game/scripts/touch_controls.gd:381` | `Color(0.04,0.06,0.14,0.85/0.62)` | `Color(UiKit.SCRIM, 0.85 if pressed else 0.62)` |
| button disc | `game/scripts/ui/mobile_touch_cluster.gd:602` | `Color(0.04,0.06,0.14,alpha)` | `Color(UiKit.SCRIM, alpha)` |

Skipped: none of the 9 (no site where the swap changes meaning — all are
neutral darkening/outline/plate roles). Out of scope, unchanged per
navy-cycle3: heraldry `greybox_briarford.gd` C_NAVY (D14), `panel_navy.png`
asset + theme/test refs (D14 asset pass), indigo/violet-black scrims
(hue ≥240°, purple family), cast cloak blue-grey, arena slate, disabled
grey-blue, cyan dash accent, environmental blues.

Note: `touch_controls.gd` had no prior `UiKit` reference; `UiKit` is a
global `class_name` already used from outside `ui/` (dialogue.gd, hud.gd).

## Verification (maker checks; independent QC still owed)
- Grep edited files for the three navy literals + `#101E4A/#0B1226/#1E2A5A`:
  **NONE**. (The word "navy" remains in ui_kit comments and the
  `panel_navy.png` asset path — D14 asset pass, not a colour literal.)
- Hue-band scan (200–235°, sat ≥0.25, val ≤0.65) over all 9 edited files:
  **0 hits**.
- Headless UI tests (Blazium 0.9.149, `--aw-file`, logs in `logs/`):
  - test_ui_kit: 4 tests / 92 asserts **PASS**
  - test_ui_front_end: 5 / 24 **PASS**
  - test_ui_touch_lane_20261228: 8 / 185 **PASS** (instantiates
    TouchControls, proving the new UiKit reference resolves)
  - test_slice_ui_lane6: 5 / 28 **PASS**
  - test_ui_cycle2_20261228: 6 / 36 **PASS**
  - test_hud: 6 / 68 **PASS**
  - test_ui_phone_audio: 6 / 100 **PASS**
  - No SCRIPT ERROR / parse errors in any log.
- NOT RUN: device/playtest/look verdict (warm-vs-navy tint on device is
  Neonyne's look call), full autowork suite, export.

## Files changed (this lane)
`game/scripts/ui/ui_kit.gd` (token + outline site),
`game/scripts/ui/front_end_flow.gd`,
`game/scripts/ui/map_objective_journal_screen.gd`,
`game/scripts/ui/pause_settings_panel.gd`,
`game/scripts/ui/service_screen.gd`,
`game/scripts/ui/compact_hud.gd`,
`game/scripts/ui/dialogue_choice_polish.gd`,
`game/scripts/touch_controls.gd`,
`game/scripts/ui/mobile_touch_cluster.gd`,
plus this evidence dir. Several files were already cycle-2/3-dirty;
this lane's edits are the 1-line swaps + token block above only.

## Verdict
Maker: **PASS** (token defined, 9/9 audit sites swapped, grep-clean,
UI headless tests pass). Independent QC: **owed / NOT RUN**.
