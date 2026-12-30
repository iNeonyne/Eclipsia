# Lane 7 — UI (5 roles) + Day/Night (6 roles) — CANDIDATE

**Candidate only. Strictly-final 0, Gate 0/18. No commit/push/spend. No self-QC —
independent QC + user look verdict owed (user verdict final). Listening / device /
FPS / touch / Blazium integration: NOT RUN.**
Output only in this folder. New art image-generated (`raw/` 3 sheets); scripts
(`build_lane7.py`) did magenta key, split, speck cleanup, palette mute, grade/LUT,
pool/emissive extraction and proof composition only — no procedural/handmade art.

Prior evidence carried in (not re-scored here): VFX/UI QC77, slice day/night QC78,
shadow QC81, Laigter QC83, SpriteFusion QC76 (secondary normals only).

Locks applied: night never pure black (LUT lift; measured night scene min 25,
0 pure-black px — `proof_stats.json`); RED telegraph + Elyra/HUD ungraded above the
grade so they read in all 4 grades; fake ground pools `#C6A740`, max 8 real
PointLight2D near camera, rest fake pools; Cainos muted palette, outline `#4F2913`.
Raw Cainos/store PNGs are NOT copied here or to any repo (manifest references only);
`02-hud/keep_hud_layout_1280x720_DO-NOT-COMMIT-cainos-icons.png` contains Cainos
icons in a mock — local only, DO-NOT-COMMIT.

## Proofs (1280×720)
- `proof_day_1280x720.png` / `proof_night_1280x720.png` — same iso-slice-v3 scene
  (background candidate, centre-cropped), HUD/touch/icons ungraded, RED telegraph
  ungraded; night adds lit windows/lanterns/forge/hearth/crystal + `#C6A740` pools.
  Window/forge/hearth placements in the night proof are overlay placeholders at
  proof scale, not registered house/interior integration.
- `proof_grades_shadow_1280x720.png` — dawn/day/dusk/night grades + shadow fade row.
- `proof_ui_sheet_1280x720.png` — new icons at 96 + 32, portraits, lit-prop variants.

## UI roles
1. **Icons — KEEP Cainos 107 + custom missing** (`01-icons/`): `cainos_107_manifest.csv`
   lists all 107 owned 32×32 icons by category/name/source path (verified count 107
   on disk; raw files stay in `~/workspace/assets-library/`, never copied/committed).
   New custom image-gen icons at 96 + 32: bowl, banner, Elyra (white bob, crimson
   eyes, broken segmented gold halo, purple scarf), crystal blade (one blade, A-114),
   status poison/burn/frost/stun. Prior custom icons kept as `keep_*` (8 from
   ch1-vfx-ui-audio) and `keep_cycle2_*` (10: stamina/blade/ult-locked/quest/dialogue/
   updater/dash/interact/pause/check).
2. **HUD — KEEP** (`02-hud/`): HP bar + separate fill strip, stamina bar + fill,
   empty minimap frame (live render behind), layout proof. CanvasLayer, unshaded.
   Still owed: font, safe-area/notch, live values in engine.
3. **Menus — KEEP** (`03-menus/`): dialogue box (translucent interior, 9-slice
   L48 R48 T30 B30 from prior lane) + panels proof (inventory/settings/updater/
   dialogue). No separate menu panel asset set yet — panels exist as proof only.
4. **Touch — KEEP** (`04-touch/`): ATK/dash buttons with pressed + cooldown states,
   joystick base + knob. Sizes from prior lane (ATK 144, dash 104 @720p).
   Device touch on POCO NOT RUN.
5. **Portraits — refresh** (`05-portraits/`): new image-gen 256×256 Elyra, Alba,
   smith, elder, Maren, Nia; previous 4 kept as `variant_prev_*` (never deleted).
   Known defect: new Elyra portrait has a blue chest gem (prior QC removed one) —
   needs edit/regeneration or user acceptance; halo reads broken/segmented, no
   floating crystals. Portraits still painterly vs Cainos pixel family — QC owed.

## Day/night roles
6. **4 grades dawn/day/dusk/night LUT** (`06-grades/`): `lut_{dawn,day,dusk,night}_256.png`
   (256×256, 16×16 blue tiles), `grades.json` params, `daynight_grade.gdshader`
   (world layer only; lerp lut_a→lut_b by cycle t). Dawn warm low, day identity
   (full Cainos palette), dusk amber-violet, night blue-dark with lift floor
   (LUT min: dawn 10, dusk 14, night 23). Interpolation stops, not separate art.
7. **Lit-window variants** (`07-lit-windows/`): `window_dark` / `window_lit` pair
   (same wall section, registered size 192h), `window_arched_lit`, emissive-only
   overlays for the ungraded additive layer, window spill pool 192×96.
   Production houses still need per-plot registered window swaps in situ.
8. **Lantern on/off + pools** (`08-lantern-pools/`): `lantern_off` / `lantern_on`
   pair (160h), emissive overlay, `pool_warm_256x128.png` (`#C6A740`, 2:1 iso ellipse).
   Fade pools with cycle phase; ≤8 real PointLight2D, Laigter normals near lamps.
9. **Forge/hearth glow** (`09-forge-hearth/`): `forge_glow`, `hearth_glow` (192h),
   emissive overlays, larger pool 384×192. Flicker = pool alpha/energy noise in
   engine (not baked); interior integration owed.
10. **Crystal glow** (`10-crystal-glow/`): `crystal_cluster` (160h), emissive overlay;
    ground pool stays `#C6A740` per lock (crystal core itself pale blue). Attack-only
    shard rule unaffected — this is a world prop, no idle crystals on Elyra.
11. **Night shadow fade** (`11-night-shadow/`): KEEP contact/cast/AO masks +
    manifest from shadow lane (QC81), `shadow_fade.json`: cast alpha day 0.32 →
    dawn 0.24 (len 0.55×H) → dusk 0.27 (0.50×H) → night 0.13 + lamp wedge;
    contact stays ~0.25→0.22; rain 0.15, snow 0.20 `#4A4E63`. RED renders above
    shadows, never dimmed. Mask alpha is baked; engine `modulate.a` is relative.

## Known defects / owed (maker, pre-QC)
- Elyra portrait blue chest gem (above); portraits painterly vs Cainos family.
- Night proof window/forge/hearth overlays are placeholders, not in-situ registered;
  houses in proof have no per-plot lit-window swap yet.
- Menus are proof + dialogue box only; no inventory/settings panel assets, no font.
- HP fill in proof covers frame ornament (clip rect tuning owed in engine).
- Grades/LUT/shader untested in Blazium; dawn/dusk shown as grade stops only.
- Independent QC, user verdict, device/FPS/touch, listening, integration: NOT RUN/owed.

## QC FIX 2026-12-30 (qc/QC-lane7-8.md: 75/style74 FAIL) — candidate, no self-QC
Script: `fix_lane7.py` (cleanup/split/palette/proof only). New art image-gen:
menus sheet + portraits sheet in `raw/`.
- **Menus (was 68/72 FAIL):** real panel assets `03-menus/panel_inventory.png`,
  `panel_settings.png`, `panel_updater.png`, `panel_pause.png` (640x480) +
  `panels.json` 9-slice spec + `FONT-SPEC.md`/`font_spec.json` (SPEC ONLY —
  no font bundled, license/user pick owed; proof text is placeholder metrics).
  Proof: `proof_menus_1280x720.png`.
- **Portraits (was 74/70 FAIL):** new chunky-pixel Cainos-family set x6
  (`05-portraits/portrait_*.png`, 128->256 nearest crunch); Elyra white bob/
  crimson eyes/broken segmented gold halo/purple scarf, **blue chest gem
  removed** (measured 0 saturated-blue px in chest band, `proof_stats.json`).
  Painterly set kept as `variant_painterly_*`, older as `variant_prev_*`.
- **Lit windows (was 72/73 FAIL):** no pasted rectangles. Night proof uses
  lane2 `*_night` house sprites whole — windows registered to each plot/wall;
  registry `07-lit-windows/registered_windows.json` (window/door/lantern UVs).
- **Pool over RED fixed:** draw order pool -> RED telegraph -> HUD; night red
  centre RGB (186,59,46) vs day (183,53,44), not washed pale.
- **Forge/hearth/crystal muted:** `09-forge-hearth/*_muted.png`,
  `10-crystal-glow/crystal_cluster_muted.png` (desat/darken palette cleanup);
  crystal grounded small at shrine in night proof, forge glow registered in
  smithy night sprite; hearth interior integration still owed.
- **Touch:** joystick knob re-paletted purple->brass
  (`04-touch/joystick_knob_brass.png`), base 124px / knob 56px in proof.
- Proofs rebuilt: `proof_day/night/ui_sheet/menus_1280x720.png`.
Still owed: independent re-QC, user verdict, Blazium grades/LUT/9-slice/<=8
lights, device touch/FPS, font license+pick. **Final 0, Gate 0/18.**
