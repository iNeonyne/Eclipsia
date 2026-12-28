# Cycle 3 — Cast/Audio/UI candidate pack (Q-4/Q-6)

Status: **candidate only**. Nothing integrated into the live tree, nothing
promoted to final (strictly-final remains the 10 HD props). Maker evidence
only — coordinator/independent QC still required. Screenshots to Neonyne: OFF.

## Audit on disk (2026-12-27)
- Elyra live sheet: `Assets/Resources/Production256/CHAR_ElyraCHoodOff_Sheet_256.png`
  3072×6144 = 8 dirs × (idle0,idle1,walk0-3) of 512×768 @256 PPU, loaded by
  `ElyraSprite.cs` (no fallback). White shards separate sheet, same grid.
  No dash/attack/hurt body frames on disk (dash = VFX trail sheets only).
- Legacy 96×128 frame sets under `Presentation/Production/Elyra/frames*`
  (a3 + "improved", heavy duplication: improved set 48 files/24 unique,
  N/NE/NW share frames) are NOT what the runtime loads — do not QC those.
- Cast 256 sheets: Alba/Maren/Nia 7 cols, Boss + 5 enemies 9 cols, all
  8 rows; Nia also P0/P1/P2 partial sheets. **Portraits: 0 files found**
  (FAIL — dialogue has name plates, no portrait art).
- Audio: 123 files in `Resources/Production/Audio` (110 wav + 13 ogg).
  Wav scan: 0 clipped, 0 near-silent, durations 0.12–2.80 s.
  Listening: NOT RUN (Neonyne deferred). Licence: UNVERIFIABLE. Speaker: NOT RUN.
- UI: 114 PNGs in `Presentation/Production/UI`, 113 in Resources copy.
  HUD action buttons pass (65.3dp @POCO vs 64 floor) but menu/dialogue
  touch heights FAIL (below).

## Pixel Pass (validator-after.txt)
PASS: sheet dims, foot row 639 every cell (0px drift, pivot claim 640),
no duplicate cells, walk loop seam ≈ adjacent-step diff in all 8 dirs,
no chroma magenta (58 light-purple scarf px are not key magenta),
gold present incl. cell top (halo/ears; placement = visual QC),
shards sheet grid. WARN: purple share (scarf/lining placement visual-only),
centroid-X swings in S walk (243–272) and N/NW walk2 (~222–227 vs ~256)
— possible pose asymmetry, needs in-engine visual QC, NOT RUN here.

## Touch heights — root cause + fix (highest-impact pack)
Spec/code unit mismatch: DialogueBox header claims "choice buttons
>=64dp" but 64 ref px at HudLayout scale 1.263 on POCO (2712×1220,
~446dpi) = **29.0dp**; Skip/Log/Auto 52 ref = 23.6dp. PauseMenu used a
different scale (height/1080) with 56 ref rows = **22.7dp**, travel 84 =
34.0dp, close 72 = 29.2dp, pause button 110 = 44.6dp. All under 48dp.

`touch-heights.patch` (applies cleanly, dry-run verified; patched copies
in `src/`): dialogue choice 144 ref (65.3dp), dialogue buttons 112 ref
(50.8dp) + taller box/body offset; PauseMenu unified to
`HudLayout.ComputeScale`, rows/travel/close/slider-hit/toggle/back rows
112 ref (50.8dp), pause button 128 ref (58.0dp), main rows in a scroll
view (~1460 ref content vs 920 panel) so targets never shrink to fit.
Compile: NOT RUN. Device touch: NOT RUN. Label truncation in scroll
rows at 150% text scale: untested, QC item.

## Benchmark (≥3, principles only, nothing copied)
- Eastward: dialogue/name-plate hierarchy stays readable because text
  block, speaker identity and advance affordance never compete for the
  same band — our taller box + separated button row follows this.
- Octopath Traveler: cast consistency via shared proportions/outline/
  palette ramps across party+NPCs; side-by-side at game scale is the
  gate our cast sheets still owe (visual QC NOT RUN).
- Hyper Light Drifter: animation reads from strong silhouette poses and
  held frames, not frame count — idle/walk-only is viable if seams/foot
  planting are clean (measured PASS above); dash needs a distinct pose,
  trail VFX alone will read as sliding.
- CrossCode: dense action UI stays usable via large, consistently
  placed targets and one scaling policy — the exact failure fixed here
  (two scale policies, sub-48dp targets).

## Blockers / next
1. Independent QC: apply patch in a worktree, compile, device touch test
   (POCO), 150% text scale, scroll-vs-tap conflict check.
2. Portraits: 0 on disk — needs art ticket (identity-sheet anchors first).
3. Elyra dash/attack/hurt frames: none — art ticket, reuse C construction.
4. Audio listening (Neonyne) + licence verification still open; 117/123
   patched-copy claim not re-verified here (file count 123 confirmed).
5. Board `eclipsia-studio-live` addactivity: NOT RUN — no board/space
   action tool available to this lead (only artifact.restore loaded).
