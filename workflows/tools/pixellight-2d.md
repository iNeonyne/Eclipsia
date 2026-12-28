# PixelLight 2D — Playbook (Eclipsia)

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> ⚠️ **PixelLight zip DELETED 2026-12-27; only project addon copy may remain — verify before use.** See BOUNDARIES.md rule 7.


## Version / path / licence
- **1.1.0**, addon at `game (historical name Eclipsia-Godot; machine-local, not a current repo path)/addons/pixel_light_2d/` (addon-only zip `tools/pixellight-2d/pixellight-2d-addon-only.zip`, 19,154 B, SHA-256 `7b800706…34bc51`), **MIT (Antahonist)**, GDScript, Godot 4.3+ (tested upstream 4.7). Enabled in `project.godot [editor_plugins]`. Local record: `tools/APPS.md (machine-local record, wiped/not in repo)`.
- **Licence trap:** demo town art is paid-pack material, **not licensed** — addon-only zip only; never download/use demo art.
- Context: **3D isometric, pixel-texture, mobile-only Android, Blazium/Godot, agents headless**. This is a **2D-era addon**; its relevance shrinks sharply in 3D (verdict below).

## What it does (upstream)
- Auto normal maps: finds `name_n.png`/`name_normal.png`/`normal/` beside texture or generates one; works on `Sprite2D`, `AnimatedSprite2D`, `TextureRect`.
- Lights from glowing pixels / `_emit` image → flickering `PointLight2D` in sampled colour (`PLAuto`).
- `LightOccluder2D` from silhouette or base (iso-building friendly in 2D).
- `PLDayNight`: sun + sky tint + lights on at dusk. `PLLight`: 8 presets (Torch/Campfire/Candle/Lantern/Magic/Neon/Moonlight/Lava), flicker/pulse, follow node.

## Eclipsia use (narrow)
- Only for **ticketed true-2D elements**: 2D overlay/minimap art, billboard sprites rendered in canvas, 2D VFX/UI scenes — with **few hand-placed `PLLight`s**, occluder/normal-apply convenience, and normals supplied by spritefusion (`_n.png`), not addon-generated.
- Reference for day/night tuning values (tint/sun angles) even if 3D implementation is native.

## When NOT to use
- **3D world lighting.** 3D iso uses native 3D: `DirectionalLight3D` (sun/shadows), `OmniLight3D`/`SpotLight3D` (torches/lamps, budgeted), `WorldEnvironment` (sky/ambient/fog/tonemap), emissive materials + glow. PixelLight nodes (`PointLight2D`, `CanvasModulate`, `LightOccluder2D`) do not light meshes; adding them to a 3D scene is dead weight/confusion.
- `PLAuto` auto-glow lights: **forbidden default** — local shrine test made **103 PointLight2D** from a detailed emissive mask. Mobile death: every 2D light costs fill/shadow work; 103 is not a tuning problem, it's a design failure.
- Addon-generated normals as default (spritefusion is default; Laigter hero exception). PixelLight should *consume* `_n.png`.
- Demo scenes/art, editor-dock-only workflows agents cannot reproduce headless.

## Step workflow (if a 2D ticket adopts it)
1. Ticket states 2D scope, light budget (hand lights count, e.g. ≤8 on screen), shadow on/off per light, and why native `PointLight2D`+`CanvasTexture` alone is insufficient.
2. Supply diffuse + spritefusion `_n.png` (+ `_emit` only as mask reference). Set `PLAuto.lights = false` always; occluder/normal-apply only.
3. Place `PLLight`s by hand (preset + tuned colour/energy/range), merge nearby glows into one light, prefer additive glow sprite (CanvasItemMaterial blend Add) for short-lived/no-shadow glows.
4. `PLDayNight` only if scene has no competing `CanvasModulate`/sun ownership — one owner of ambient tint.
5. Capture day/dusk/night in Blazium renderer (xvfb) at phone viewport; count lights in scene tree programmatically; profile on device before final.

## Exact headless / agent commands
No CLI — it's an in-project addon. Agent route is GDScript/scene files + headless Blazium capture/test:

```bash
# Verify addon present/enabled (read-only checks)
ls game (historical name Eclipsia-Godot; machine-local, not a current repo path)/addons/pixel_light_2d/
grep -A2 editor_plugins game (historical name Eclipsia-Godot; machine-local, not a current repo path)/project.godot
grep -rn "PLAuto\|pl_auto" game (historical name Eclipsia-Godot; machine-local, not a current repo path) --include=*.tscn --include=*.gd | head
# Headless import + test scene run/capture via pinned Blazium (see engine playbook for binary path)
# <blazium> --headless --path game (historical name Eclipsia-Godot; machine-local, not a current repo path) --import
# <blazium> --headless --path game (historical name Eclipsia-Godot; machine-local, not a current repo path) --aw-dir=res://tests/gdscript
```
- Local proof scene: `Eclipsia-Godot/tests/pixellight/shrine_night_test.tscn` (PLDayNight 21:00 + 5 hand PLLights = good; PLAuto variant = 103 lights warning capture).
- Light-count audit in GDScript: recursively count `PointLight2D` in the live scene and fail the test over budget — do not eyeball.

## Gotchas
- PLAuto 103-lights: emissive detail (windows/crystals) → light per blob. `PLAuto.lights=false` is a hard rule, re-check after any addon update/scene regeneration.
- Generated normals embedded in `.tscn` bloated scenes upstream pre-1.0.1; ensure maps save as `name_n.png` files, scenes stay small/diffable.
- 2D normal green-up/OpenGL convention; sRGB off for normal import.
- Shadow-casting PointLight2D + occluders on mobile: budget shadows to hero lights only; filter settings affect pixel look (hard shadows suit pixel art, cost/aliasing trade-off).
- Addon updates from itch.io are manual downloads — no auto-update; version pin 1.1.0 until a ticket re-tests in Blazium 0.9.149 + Android.
- Keeping it enabled in a 3D project costs editor/plugin surface even if unused in world scenes — if no 2D ticket uses it by Chapter 1 lock, disable/remove (reported, hash-checked) rather than carrying dead code.

## QC checklist
- [ ] PASS/FAIL: 2D scope + light budget in ticket; `PLAuto.lights=false` verified in scene/code.
- [ ] PASS/FAIL: hand light count ≤ budget (programmatic count), shadows only where ticketed.
- [ ] PASS/FAIL: normals are spritefusion `_n.png`, sRGB off, alpha/rects match.
- [ ] PASS/FAIL: day/dusk/night captures at phone viewport; no demo art anywhere in project.
- [ ] NOT RUN (state it): Android FPS/thermal with lights until device build; 3D relevance = none claimed.

## Verdict
~~**DEMOTE for 3D iso — keep only for ticketed 2D elements, few hand lights, PLAuto lights off.** 3D world lighting is native Blazium 3D. Remove/disable if unused at Chapter 1 lock.~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).

## Sources
- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (install, shrine test, 103-lights warning, integrator verdict).
- https://antahonist.itch.io/pixellight-2d-normal-maps-lights-for-godot
- https://itch.io/devlog/1766763/pixellight-2d-11-pllight-8-ready-lights-for-pixel-art.amp
