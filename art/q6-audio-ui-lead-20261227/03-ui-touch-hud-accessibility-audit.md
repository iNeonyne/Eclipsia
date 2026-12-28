# 03 — UI touch/HUD accessibility audit vs phone size (code geometry)

Method: read-only audit of `HudLayout.cs` / `TouchHud.cs` / `PauseMenu.cs` /
`TextScale.cs` constants vs spec (targets 64–84 dp, text ≥14 dp floor,
contrast ≥4.5:1, state never colour-alone, safe area, left-handed mirror).
No screenshots (OFF), no device run — geometry proof only, device = NOT RUN.
POCO X6 Pro: 2712×1220, ~446 dpi, layout Scale = √(2712/1920·1220/1080)
≈ 1.263; 1 ref-px ≈ 0.453 dp. IMGUI implementation mimicking the
1920×1080 match-0.5 CanvasScaler policy (no uGUI canvas yet).

## HUD targets — PASS on POCO (barely, density-sensitive)

| Target | Ref Ø | POCO dp | Verdict |
|---|---:|---:|---|
| Attack | 184 | 83.4 | PASS, 0.6 dp under 84 ceiling |
| Skill1/2/3, Dash, Form, Repair | 144 | 65.3 | PASS, 1.3 dp over floor |
| Ultimate | 152 | 68.9 | PASS |
| Stick base / knob (visual) | 230 / 104 | 104 / 47 | claim zone generous; knob visual only |

- ⚠️ Density risk: same layout on 2400×1080 @420 dpi → Scale 1.118,
  skill/dash = 61.3 dp **FAIL <64**. dp depends on dpi, not just
  resolution; "most mobiles" claim needs a dpi sweep or dpi-aware floor
  clamp before final. `HudSelfTests` asserts attack 64–88 dp — wider
  than spec 64–84; tighten test to spec.
- Safe area: `Screen.safeArea` recomputed on change, last-good layout
  kept, 24 ref-px (≈11 dp) inset — PASS by construction, punch-hole
  proof NOT RUN.
- ⚠️ Mirror bug candidate: `MirroredCopy` flips around `ScreenWidth`,
  not the safe rect — with asymmetric punch-hole inset, left-handed
  layout can push controls into the cutout side. Fix: mirror within
  safe area. Left-handed option exists (pause toggle) — device NOT RUN.
- Centre third clear, boss bar top-centre, bars top-left: PASS by
  construction; chaos-frame/clutter proof NOT RUN.
- Repair top-right corner reserved; no pause touch button in TouchHud
  (pause entry path on device to confirm in device pass).

## Menu/settings targets — FAIL (fix before device pass)

| Element | Ref height | POCO dp | Verdict |
|---|---:|---:|---|
| Menu row / Test sound / Back (`Row` h=64) | 64 | 29.0 | **FAIL** (<64) |
| Audio slider hit area (track h=32; knob Ø48 visual) | 32 | 14.5 hit / 21.8 knob | **FAIL** |
| Toggle hit rect 128×70 | 70 | 58×31.7 | **FAIL** height |
| Slider row spacing | 92 | 41.7 | rows will overlap if hit height grows — panel re-layout needed |

Fix spec: hit height ≥141 ref-px (=64 dp on POCO) for rows/toggles;
slider hit band ≥141 ref-px tall centred on track (visual track/knob
may stay smaller), label+% inside band; re-space Audio page (4 sliders
+ test + back) and check panel fits 1220 px height at TextScale 1.5.
Re-audit at 420 dpi example too (≥150 ref-px there) — prefer dpi-aware
minimum over POCO-tuned constant.

## Text / accessibility

- HUD label 32 / small 31 / bar 31 ref-px → 14.5 / 14.0 / 14.0 dp at
  TextScale 1.0: **exactly at 14 dp floor, zero margin** (audit FAIL in
  truth gate per Q-14 — reconcile validator vs these bases).
  Dialogue body 34 → 15.4 dp PASS; plate/hint 31 → 14.0 dp floor.
- TextScale steps 0.85–1.5 persisted; 0.85 → 11.9 dp, below floor
  (user-chosen smaller — record as accepted exception or raise bases).
  1.5× clipping/longest-string/+30% expansion: NOT RUN.
- Contrast ≥4.5:1 over bright marble + dark battlefield: NOT RUN
  (no captures; screenshots OFF until Neonyne asks / QC internal).
- Colour-blind simulation: **not run, no tooling found** — FAIL to claim.
  Grayscale/state-not-colour-alone, icon silhouette test: NOT RUN.
  Palette rule (purple=corruption only) helps but is not proof.
- Audio accessibility owed: UI-family slider (spec minimum
  master/music/SFX/ambience/**UI** — only 4 exist), mono toggle,
  captions, reduced dynamic range. None claimed; ticket each.
- TalkBack/menu narration: honest gap, not claimed (spec).
- UI manifest 114/113/113 mismatch (Q-14 audit) still owed:
  `west_map_fragment_hd.png`, font atlas row, `app_icon_1024.png` path.

## Verdict

HUD geometry PASS on POCO / FAIL on denser smaller phones; menu/slider
geometry FAIL everywhere; text at floor; colour-blind/grayscale/chaos/
contrast/device all NOT RUN. UI remains candidate, 0 final.
