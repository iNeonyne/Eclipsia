# Cycle 7 — CAST maker D: Audio/UI Q6 touch/portrait/splash audit vs Cycle 6

**Status: candidate audit only, not final.** No live edits made by this pack.
Listening **NOT RUN (Neonyne gate)**; device touch / scroll-vs-tap / compile /
playtest / splash device capture NOT RUN; screenshots OFF.
Machine twin: `audit.json`. Validator: `validate_cycle7_audio_ui.py`
(`--self-test` = 8/8 mutations killed, control PASS; see
`validator-results.txt`, 24 PASS, exit 0). Independent QC must re-run;
maker does not self-QC.

## 1. Touch — delta: Cycle 5 patch has landed live
Cycle 6 README said the Cycle 5 `touch-heights.patch` was still unapplied.
Measured now: live `Assets/Presentation/Dialogue/DialogueBox.cs` and
`Assets/Presentation/PauseMenu.cs` are **byte-identical to
`cycle5-cast/src/`** (sha256 equal) — the patch is in the live tree, so
Cycle 5's `KNOWN-FAIL live.touch_heights` and its patch-apply check are
obsolete (re-applying would fail). Geometry re-measured on live code at
POCO scale (2712×1220, ~446 dpi, scale≈1.26): pause rows 112 ref =
50.8 dp, dialogue Auto/Log/Skip 160×112 ref, choice height 144 ref =
65.3 dp — all ≥48 dp (choices ≥64 dp).
New coverage vs Cycle 5/6 validator (which never measured HUD circles):
HudLayout radii Attack 92, Ultimate 76, Dash/Skill1-3/Form/Repair 72 ref
→ min diameter 65.3 dp; stick base r115 → 104.2 dp diameter. All ≥48 dp.
Name plate (ends x+388 ref) vs Auto button (starts boxW−528): gap 324 ref
at max box 1240; overlap only if box width <916 ref (narrow/portrait
safe area) — untested aspect, flagged not fixed.
Still NOT RUN: real device touch, scroll-vs-tap, 150% text, thumb reach.

## 2. Portrait — unchanged: 0 art, plus a Cycle 6 correction
Still **0** `*portrait*` / `PORT_*` files in live Assets, no
`PortraitTexture` loader, DialogueBox draws the 360×44 name plate only.
Speakers elyra|nia|maren|alba|stage (stage = no portrait); portrait
approval still owed — do not wire silently. Cycle 6's exact proposed
paths/sheet contract (512×512 cells, neutral|smile|hurt|determined,
256 PPU) stand.
**Correction:** Cycle 6 said body at box+36,+74. Live body is
**box+36,+142, width−72**, and the top-right 528 ref is occupied by the
Auto/Log/Skip buttons — there is no free "right zone" as-is. Portrait
insertion must shrink the body and/or relocate those buttons, then
re-run choice-stack geometry. Maren must read male when art is made.

## 3. Splash — candidates exist, not integrated
`eclipsia-splash/` candidates measured: dark/light × landscape
2400×1080 / portrait 1080×2400 (opaque; dark corner RGB 16,13,26) +
1024×1024 medallion with transparent corners. Dark landscape is the
recommended pick; subtitle "Ashes of the West" is a Neonyne gate.
**Not integrated:** 0 candidate hashes anywhere in live Assets;
ProjectSettings `m_SplashScreenLogos: []`, `androidSplashScreen`,
landscape/portrait background sources all `{fileID: 0}`, and
`m_ShowUnitySplashScreen: 1` (Unity Personal splash behaviour
unverified). Next: Neonyne pick → Player Settings wiring → device
capture (NOT RUN).

## 4. Audio — counts unchanged, listening gate intact
123 clips on disk (110 wav + 13 ogg), same as Cycle 6/Q6. No listening
claim: **NOT RUN, Neonyne-gated** (listening pack verdict + POCO
speaker/headphone mix still owed).

## Open / blockers to anything beyond candidate
Portrait approval + art + button-relocation geometry; splash pick +
integration + device capture; device touch/scroll-vs-tap/150% text;
audio listening (Neonyne); compile/playtest. Gate 1A / strictly-final
unchanged by this pack.
