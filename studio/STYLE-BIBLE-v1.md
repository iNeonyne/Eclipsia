# Eclipsia Style Bible v1 — HD-2D (CANDIDATE, not locked)

Date: 2026-12-31 · Lane 3 · Status: **candidate v1 — IQC + owner look verdict owed.
Lock bar (owner 2026-12-31): QC ≥85 AND style ≥85; 70–84 usable candidate; <70 redo.
Maker never self-QC; this doc + proof street are judged once, together.**
Money: **excluded entirely — free/open/our-built only.** Paid tools are parked/excluded
(see §10), never proposed as active steps.
Inputs: `studio/CHARACTER-SPRITE-STANDARD.md` (owner lock), env/art research
`your_files/studio-pipelines/research-env-art.md`. Proof: `your_files/rebuild-style-briarford/`.

## 1. Character lock (unchanged, from sprite standard)
128px native hair-to-feet · 4 heads · 160×160 cell · 8 directions all drawn ·
64-colour palette · 1px dark outline · normal map · ellipse ground shadow ·
1080p (1920×1080) internal judging. NPCs same standard. Concept art is reference
only — redraw simplified, never trace/convert the image itself.

## 2. The 64 palette (one palette for the whole game)
Machine files: `your_files/rebuild-style-briarford/palette64.json` / `.gpl` /
`palette64_swatch.png`. Allocation: character reserve 43 (outline 2, skin 5,
hair 6, eyes 3, black outfit 6, gold 5, scarf 5, cape flame 8, accents 3) +
environment/UI 21. Env **reuses character ramps** (cape red = roof tile, gold =
thatch/lamp, scarf purple = awning/dusk, crystal blue = water sparkle) — that
reuse is what makes sprite and town one picture. A hero uses ~28–36 of the 64;
never force all 64 onto one character. Blue is allowed.
Ramp rules: 4–8 steps per family, hue-shifted shadows (cool/purple, never grey
mush, never pure black — deepest is plum `outline-deep #1a1024`), warm
highlights, 2–3 hard shade bands + 1 highlight per material, no gradients, no
dither on characters, whole-sheet shared palette (never per-frame).
Checker: `check_palette.py` in the proof folder — code hex literals + texture
pixels must be palette colours (lighting tints/lerps are state, not palette).
Proof run 2026-12-31: **PASS** (35 code hexes, 7 textures, 0 off-palette).

## 3. Value tiers (readability is a style rule)
Character > interactive/hero (doors, Alba's Hearth, well, stalls) > dressing >
ground. Grounds calm and flat (one mid value, sparse flecks); objects busy.
Sprite must pop from env in **every** state: dark outline + lightest hair/face
values reserved to characters (env plaster stays one step below `hair-pale`),
plus a **readability floor** at night — sprite tint never below ~0.85 luminance
(Live A Live lesson), pools wrap the sprite, never swallow it.
Greyscale check on every proof still: if Elyra vanishes in value-only, it fails
before colour is judged.

## 4. Outline / edge treatment (one system)
Sprites: 1px dark outline (`outline-deep`/`outline-plum`). Environment: **no
shader outline** — trim/shadow-gap system everywhere: dark timber trim, stone
plinths, roof ridge/eave shadow line, retaining-wall cap. Mixed systems are a
defect. Interior detail = value separation, not outline everywhere.

## 5. Texel ratio + scale sheet
Sprite: 128px over ~1.6m character = **80 px/m native**.
Environment textures: **64 px/m** (64×64 pattern = 1m tile), nearest filter with
mipmaps — ratio **env:sprite = 0.8**, env deliberately one step softer so the
cast pops; mixed densities beyond this ratio are the #1 cohesion killer.
Pattern textures only where pattern names the material (roof bands, awning
stripes, cobble, planks); flat colour masses elsewhere (A Short Hike restraint).
Scale (buildings shrunk to the 4-head sprite, Octopath lesson, less than their
2-head shrink): character 1.6m · door 2.0m · lamp 3.0m · cottage eaves ~3.4m,
ridge ~5m · hero (Alba's Hearth) eaves ~5m · tree canopy top 4–6m · terrace
step 1.2m, stair riser 0.24m. Camera (owner go iso, 2026-12-31): **classic isometric orthographic,
~35° elevation, fixed yaw 45°**, Fixed-Y billboard sprites, fixed
travel camera (not rotatable in Ch1). High ~55° top-down compared
in-engine and not chosen (roofs dominate, sprite squashed, faces/
doors hide); low HD-2D perspective superseded as judging/play
camera. Judge sprite readability at 1080p at the 35/45 preset.
Any camera change re-opens this section + layout/facing proofs.

## 6. Per-location identity (inside the one 64, no new palettes)
- **Briarford day:** grass/plaster/red-roof warmth, lavender ambient tint.
- **Briarford sunset:** gold sun, scarf-purple ambient/shadows, windows+pools on.
- **Briarford night:** slate/sky-night blues, warm gold pools as the only warm
  masses, sprite readability floor.
- **West ford:** water-deep/mid + crystal sparkle, sandy `earth-light` bank,
  teal shallows — coolest spot in town, reads as entry/exit.
- **Market Green:** lightest grass, scarf/parchment awnings, saturated goods —
  busiest colour cluster, hub landmark.
- **Alba's Hearth:** biggest mass, red roof, awning porch, flame sign glyph,
  warmest windows — visible from ford/street (wayfinding sightline).
- **Interior (Hearth only in slice):** wood/gold/flame ramps, blob shadows,
  no directional sun. New location later = new identity + grade inside the 64.

## 7. Lighting / day–night (static states + fake pools)
One static directional sun + ambient colour per state; **no dynamic point-light
showcase, no custom render pipeline** (Sea of Stars/Eastward cost explicitly
declined). Fake lamp pool kit = additive radial-gradient ground quad (5.6m) +
emissive lamp head + emissive windows, all state-driven (day 0 / sunset 0.38 /
night 0.55 pool alpha in proof). Coloured shadows always (ambient is a palette
hue, never dead grey). Fog: light, state-coloured, depth cue only. Grade:
filmic tonemap + per-state saturation/contrast/brightness; fake
tilt-shift first, real DOF **out** until POCO proof says otherwise;
bloom/vignette subtle-or-off, device decides. Sunset Steps feel
(owner vision) is implemented as pipeline rules + validator style
gate in `studio/PROPS-ENV-PIPELINE.md` -- own implementation only,
no copied scene/geometry/brand. Rain/snow: prepared in every env kit (clear/rain/snow states,
wet/snow-cap/wind hooks, particle guardrails in pipeline doc),
activation post-slice + POCO proof. Temporal proof required
for flicker/water/wind (contact sheet, not one still).

## 8. Briarford layout law
Map-planner natural layout (good Watabou roll as reference principle, adapted
to canon/height) — **never grid/arena skeleton**. Canon anchors: west
ford/bridge entry → curved main street → Market Green → Alba's Hearth, north
terrace +1.2m with stairs, back raised (tiered diorama). Doors face paths,
paths never blocked by dressing/scatter, foreground never hides player/door.
Azgaar = region planning only. Density: 5 layers (texture/trim/props/ground/
light-life) without noise; lived-in small > large empty.

## 9. Proof + gates
One street proves the bible: 1080p in-engine stills day/sunset/night, same
framing, candidate sprite in frame; overview with canon labels; temporal
contact sheet (night walk + pool flicker). Gates: palette checker PASS ·
independent QC ≥85 + style ≥85 to lock (70–84 usable, <70 redo) · owner look +
layout verdict · POCO FPS/thermal/touch on slice route · fresh-player
wayfinding (ford → Green → Hearth unaided). Candidate ≠ done; nothing here is
final art. Stuck-loop breaker: max 3 fix rounds on one defect, then change
approach. Every asset ledger entry records the bible version it was made under.

## 10. Tools — free/open/our-built only (money excluded)
Blazium 0.9.149 (installed), Pixelorama/Krita, Laigter/SpriteFusion normals
(generated, hero hand-fix only), ImageMagick/Pillow, Watabou (web reference),
Azgaar (region), our scripts: palette generator, off-palette checker, proof
capture, fake-pool kit, contact-sheet builder.
**Parked/excluded (paid — not active, no buy research/proposals):** Aseprite,
SpriteIlluminator, TexturePacker, Tilesetter, Pyxel Edit, AssetPlacer,
Wonderdraft/Dungeondraft/Inkarnate paid, Clip Studio Paint, paid palette/LUT
packs, store art packs as style basis. Revisit only if owner revives money.

## 11. Do / don't
Do: calm grounds + busy objects · coloured shadows · landmark sightlines ·
ramp reuse across sprite/env · prove in-engine at 1080p before judging.
Don't: grid streets · grey/black shadows · per-frame palettes · hand-painted
normals for every prop · dynamic-light rebuild · judging by stale 640/Cainos/
pixel-filter rules · showing candidates as done.

## Appendix — the 64 (name · hex · ramp · use)
| name | hex | ramp | use |
|---|---|---|---|
| outline-deep | `#1a1024` | outline | sprite/env edge, deepest shadow |
| outline-plum | `#2e1a33` | outline | sprite outline on light grounds, interior line |
| skin-shadow | `#5c3428` | skin | skin deep shadow |
| skin-shade | `#8a4f38` | skin | skin shade |
| skin-mid | `#c07a52` | skin | skin mid |
| skin-light | `#e8a87c` | skin | skin light / NPC variant |
| skin-high | `#ffd9b0` | skin | skin highlight, Elyra face |
| hair-deep | `#4a3a6b` | hair | hair shadow root |
| hair-shade | `#6b5496` | hair | hair shade |
| hair-mid | `#8f76b8` | hair | hair mid |
| hair-light | `#b39ddb` | hair | hair light |
| hair-pale | `#d6c8f0` | hair | hair pale mass |
| hair-spec | `#f2ecff` | hair | hair specular / eye catchlight |
| eye-deep | `#5e0f1e` | eyes | iris shadow |
| eye-mid | `#a3162e` | eyes | crimson iris |
| eye-bright | `#e63a4e` | eyes | iris bright / danger accent (sparingly) |
| cloth-black | `#17121f` | outfit | bodysuit deepest |
| cloth-shade | `#241b31` | outfit | bodysuit shade |
| cloth-mid | `#332747` | outfit | bodysuit mid (value gap vs boots) |
| cloth-light | `#46365c` | outfit | bodysuit light |
| cloth-rim | `#5d4a78` | outfit | rim / glove light |
| cloth-pale | `#7a6496` | outfit | cloth specular edge |
| gold-deep | `#6b3d10` | gold | halo/trim shadow, lamp metal |
| gold-shade | `#9c621c` | gold | gold shade |
| gold-mid | `#c98f2e` | gold | gold mid, thatch shade reuse |
| gold-light | `#eab54d` | gold | gold light, lamp pool core reuse |
| gold-spec | `#ffe08a` | gold | gold specular, window glow reuse |
| scarf-deep | `#2e1548` | scarf | scarf shadow |
| scarf-shade | `#47206e` | scarf | scarf shade, dusk sky reuse |
| scarf-mid | `#64309a` | scarf | scarf mid, awning reuse |
| scarf-light | `#8548c2` | scarf | scarf light |
| scarf-pale | `#a876e0` | scarf | scarf rim |
| flame-ember | `#4d0d18` | cape | cape deepest |
| flame-deep | `#7a1420` | cape | cape shadow, roof shade reuse |
| flame-red | `#a81f24` | cape | cape red, roof tile reuse |
| flame-bright | `#d63a22` | cape | cape bright |
| flame-orange | `#f06a24` | cape | cape orange, sunset reuse |
| flame-amber | `#f99a32` | cape | cape amber, lamp pool reuse |
| flame-yellow | `#ffc44d` | cape | cape tip |
| flame-pale | `#ffe9a3` | cape | cape hottest tip / fire core |
| crystal-blue | `#7fd4ff` | accent | crystal blade, water sparkle, blue allowed |
| teal | `#2e8f86` | accent | verdigris, ford shallows, sign paint |
| leaf-bright | `#b8e986` | accent | spring leaf highlight, herb/UI positive |
| grass-deep | `#2e4a22` | grass | grass shadow |
| grass-shade | `#476b2f` | grass | grass shade |
| grass-mid | `#6b9440` | grass | grass mid / Market Green |
| grass-light | `#97bd5c` | grass | grass light |
| earth-deep | `#5c4630` | earth | path edge / dirt shadow |
| earth-mid | `#8a6b48` | earth | path mid |
| earth-light | `#b99a6e` | earth | path light / sand ford |
| stone-deep | `#3c3f4d` | stone | stone shadow, retaining wall |
| stone-mid | `#5d6175` | stone | stone mid, cobble |
| stone-light | `#8b90a6` | stone | stone light, cobble top |
| wood-deep | `#3a2416` | wood | timber shadow |
| wood-mid | `#5e3c22` | wood | timber / door |
| wood-light | `#8a5f36` | wood | plank light, stall |
| plaster-shade | `#d9c49a` | plaster | wall shade |
| plaster-light | `#f0e2c0` | plaster | wall light |
| slate | `#33415e` | roof | slate roof / night roof |
| water-deep | `#1e4a6b` | water | river deep |
| water-mid | `#3d7fa8` | water | river mid |
| sky-night | `#10182e` | sky-ui | night sky / UI panel |
| sky-dusk | `#1e2c4d` | sky-ui | dusk sky / UI panel light |
| parchment | `#f4ecd8` | sky-ui | UI text / sign face / day cloud |
