# Elyra 8-dir idle A/B/C candidates — cycle15 lane2

Date: 2026-12-28. **CANDIDATES ONLY.** No git/commit/push, `workflows/`
untouched, no integration. Look verdict: **NOT RUN** (Neonyne).

## Sources (locked refs, `~/workspace/elyra-res/`)

- `s` ← `front-fixed-512x768-128c.png`
- `n` ← `back-fixed-512x768-128c.png`
- `w` ← `side-nocore-512x768-128c.png` (faces viewer-left = west)

## Honest direction coverage

Grounded/authored-from-ref: **s, n, w** (3/8).
**OWED, not authored: se, e, ne, nw, sw** (5/8). No mirroring was used
or claimed — `e` is NOT a flipped `w`, diagonals are NOT skews. Owed
dirs appear as labelled OWED panels in `contact_8dir_ABC_f0_dark.png`.
They need authored turnaround art (scarf side, spine-core occlusion,
halo azimuth are asymmetric).

## What was built (`build_idle8_cycle15.py`, reproducible)

Per pose A regal / B ready / C gentle × grounded dir s/n/w × 4-frame
idle loop f0–f3 = **36 composites**, each with 4 layers
(body / scarf-purple / core / halo) = **144 layer PNGs**, at master
512×768, plus 36 cell derivatives at 256×384. 219 PNGs total incl.
3 contact sheets.

- Extraction: border flood-fill off the black ref background; floating
  white shards in the refs removed (no-crystals lock; ~5.2–5.6k px/dir,
  incl. one front shard bridged to the figure). No ear units in refs.
- Locks held: purple = scarf/lining layer only; spine core layer
  non-empty **only in n** (1,343 px master; s/w core layers empty);
  halo full ring in every frame (own layer, 761–1,321 px by dir).
- Palette: integer/nearest transforms only, so master colours stay a
  subset of the source 128 (measured max 128, 0 semi-transparent px).
  Cell 256×384 = BOX downscale snapped back to the master palette,
  binary alpha (101–113 colours measured; corrected cycle16 per QC15 —
  originally misstated as 103–113).
- Pose motion is **transform-derived candidate motion, not
  hand-authored limb re-posing**: A upright, shallow breath bob +
  halo lag; B crouched/leaning (lean toward facing in w), deeper bob,
  scarf counter-sway; C head tilt + softer bob/sway. Feet stay planted
  (upper-body row shifts only). True A/B/C limb poses remain owed.

## Sheets

- `contact_8dir_ABC_f0_dark.png` — 8 dirs × A/B/C, owed panels explicit
- `contact_idle_frames_ABC_grounded_dark.png` — f0–f3, s/w/n × A/B/C
- `contact_layers_A_f0_checker.png` — composite/body/scarf/core/halo
- `manifest.json` — per-frame metrics (px, colours, bbox, layer sizes)

## Checks

- Sprite validator (elyra tier, `--no-directions`) on
  `cell256/A/s/elyra_idleA_s_f0_256x384.png`: **PASS** with WARNs
  inherited from locked-ref framing (body height 365px vs 300–364;
  bbox bottom 375 vs feet line 368). Not rescaled/shifted, to avoid
  distorting the locked ref — reframe is a look-verdict call.
- Visual: shards gone, halo full, core reads in n only, no mirror fakes.

## Owed / NOT RUN

- se/e/ne/nw/sw authored art (all poses): **OWED**
- Hand-authored A/B/C limb poses + cleanup pass: **OWED**
- Halo damage stages, walk/action sets, 16-dir: **NOT RUN**
- Neonyne look verdict, integration, asset push: **NOT RUN**
