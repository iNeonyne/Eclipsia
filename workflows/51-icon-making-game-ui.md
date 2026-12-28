# 51 — Icon Making: Game UI Glyphs, Skill/Status/Item Icons, Launcher Identity

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


> **Project lock:** Eclipsia — story dark-fantasy action RPG, **3D isometric,
> pixel-texture 3D** art (for now), **mobile-only Android, no desktop**,
> Blazium 0.9.149 / Godot + GDScript, navy/gold UI, Chapter 1 (Briarford)
> first. Researched 2026-12-27 in three parallel tracks (design
> craft/semantics/reference games · production pipeline · mobile
> sizing/testing/app-icon), synthesised by one writer.
> **Authority:** Neonyne's latest direction and canon/story truth win over
> this file. Identity choices (icon-set direction, launcher mark) are
> Neonyne gates; routine icon final status is maker checks + look verdict,
> no independent art-QC gate (Neonyne, 2026-12-27).
> **Labels:** **[L]** locked canon/brief · **[S]** sourced (URL in §13) ·
> **[P]** Eclipsia proposal to prove in HUD captures + device playtest,
> never quoted as proven fact · **[Verify]** Godot docs may differ in
> Blazium 0.9.149 — test in the actual build.
>
> **Boundaries.** `16-ui-ux.md` §8 owns the short icon rules inside the
> HUD system (grid, silhouette/meaning tests, states, naming); this file
> is the deep craft + production layer under it and does not re-decide HUD
> layout, glance tiers or touch geometry (`16`, `29`). Skill *identity*
> (what the nine skills + ultimates are) belongs to `49`/`07`; this file
> owns how they are drawn so they can be told apart. Art-direction colour
> law is `30`; asset import validation is `41`; release/store process is
> `35`. Out of scope: localization, accessibility programme, marketing,
> monetization (Neonyne exclusions, 2026-12-27) — readability/contrast
> appear only as icon craft.

---

## 1. Verdict and current state

**The one-sentence rule [P]:** an Eclipsia icon is a **silhouette with one
hint** — outer shape says the family, one accent says the verb/variant,
frame/overlay says the state, label does the teaching. If identity needs
colour, glow, particles, runes or scenery, it is a small illustration,
not an icon, and it will fail at HUD size under a thumb.

**Production verdict [P]: hybrid vector-master → raster-runtime.**
Inkscape SVG masters for glyphs/frames → controlled PNG export →
optional Krita facet/pixel detail → oxipng → padded atlas →
`AtlasTexture` → one shared slot/frame/state system in Blazium. Not an
icon font as the main system; not runtime SVG for detailed icons; not
pure low-res pixel icons until a 5-icon proof (§6.3) says otherwise.

**Current state on disk (checked 2026-12-27, not a quality verdict) — HISTORICAL snapshot, re-verify before use:**

- 63 icons in `game/assets/ui/icons/`, all 128×128 PNG,
  procedural (`make_ui.py`), status candidate/usable, plus emissive
  variants for a subset; atlas `ui_atlas0.png` (spright, padding 2).
- Import: Lossless, mipmaps **off**, Fix Alpha Border on.
- Spot check: `icon_dual_blades.png` is thin pale linework — on a navy
  disc it may read, on light/bright backgrounds it nearly vanishes.
  That is exactly the failure §5/§11 tests exist to catch; the set
  needs the §11 audit before more icons are mass-produced in this style.
- Known gaps vs this playbook: no SVG masters (procedural source only),
  atlas padding 2px is below the §7.4 proposal for linear/mipmapped
  use, no confusion-matrix or guess-test record, launcher identity
  (`ui_app_icon.png`, crystal-eclipse) not yet produced as adaptive
  layers (§10).

## 2. Semantics: recognising a picture is not understanding it

Every icon must pass three different tests:

1. **Object recognition** — "that is a crystal / sword / droplet."
2. **Function inference** — "tapping that probably dashes / heals /
   opens the sanctuary menu."
3. **Learned association** — "in Eclipsia that exact mark is the Scythe
   ultimate and it will hurt Elyra."

NN/g's classic failure: users recognised a clock perfectly, nobody
understood it meant history. Understanding depends on previous
experience; most icons have no universal standard — home, print and
magnifying-glass search are their near-universal examples **[S]**.
Apple: interface icons work best with familiar metaphors directly
related to the action **[S]**. Material: simplify, but do not be
overly literal **[S]**.

### 2.1 Metaphor vs literal vs abstract

| Approach | Strength | Failure mode | Eclipsia use |
|---|---|---|---|
| Literal object | Fast recognition | Says what it *is*, not what tapping *does*; detail muddies | Items, keys, currency, buildings |
| Action metaphor | Shows verb/direction/result | Degenerates into generic energy swirls | Skills, dash, status, telegraphs |
| Abstract symbol | Compact, ownable | Arbitrary until taught | Forms, corruption, sanctuary, ultimate |
| **Hybrid: literal anchor + action cue** | Strongest for games | Two ideas compete if both detailed | Most skills: weapon = family, one arc/impact = verb |

**Rule [P]:** every skill icon answers in order — *what family?*
(Dual/Sword/Scythe/dash/sanctuary/corruption) then *what verb?*
(strike/sweep/thrust/pull/guard/burst/execute/heal/cleanse). If the
verb needs small particles or background scenery, redraw.

NN/g's 5-second rule **[S]**: if the designer needs >5 seconds to
think of a suitable image, the meaning probably cannot be drawn
unaided — it needs label + teaching + repetition. (Not the same as a
5-second exposure test, §11.3.)

### 2.2 Label policy [P]

NN/g is strict: visible text label beside the icon, hover-only labels
fail on touch **[S]**. Games may relax this in the combat HUD only
after teaching — the justification is fixed position + repetition +
immediate feedback + prior labelled exposure, not "gamers get icons."

| Surface | Icon alone? | Pairing required |
|---|---|---|
| First unlock/acquisition | No | Large icon + name + one-line function + VFX preview |
| Skill tree / loadout / character | No | Name always; cost/cooldown as data, never baked into glyph |
| Combat HUD after teaching | Yes, conditionally | Fixed slot, form identity, sweep/ready state; long-press = name |
| Status effects | Mostly | Duration/stack outside glyph; pause/inspect gives name |
| Map markers | Partly | Labelled legend; selected marker shows name |
| Inventory grid | Partly | Labelled category tabs; selected item named |
| System navigation | No for non-standard meanings | Visible label, esp. sanctuary/forms/codex/quests |
| Enemy danger/status | Only if shape-coded | Red danger shape + motion/decal; never a tiny purple glyph alone |

**The HUD icon is a memory trigger, not a teacher.** Teaching happens
at unlock, in menus, tutorial and first successful use (`33`).

## 3. Taxonomy and Eclipsia metaphor grammar [P]

Container = category · silhouette = identity · accent = verb/state/cost ·
frame/overlay = selected/ready/cooldown/locked/rarity/duration ·
label = teaching. Never bake state, rarity or duration into the glyph.

### 3.1 Forms and core verbs

| Mark | Primary silhouette | Secondary cue | Avoid |
|---|---|---|---|
| Dual Blades | Two opposed diagonals / X / paired chevrons | Mirrored rhythm, two shard points | Single sword; red accent |
| Sword | One upright blade / single decisive diagonal | Crossguard horizontal stabiliser | Cross/plus reading as heal/quest |
| Scythe | Large crescent on long diagonal handle | Hook/pull curve | Moon without handle; purple fill |
| Dash | Shard-head chevron + two trailing cuts | Directional asymmetry | Wind swirl; Dual Blades X |
| Ultimate | Eclipse ring broken by white shard | Red cost notch/crack (self-damage [L]) | Generic sun/gear/AoE ring |
| Sanctuary | White crystal inside gold arch/ring | Only white mark family | Reusing for currency/heal |
| Corruption | Purple irregular growth breaking regular geometry | Crack/fractured diamond | Purple as magic/Scythe/rarity colour |

Reusable verb cues across forms: strike = weapon + impact wedge ·
sweep = broad arc/ring segment · thrust = narrow forward triangle ·
shard throw = separated shard head + short trail · pull = hook/inward
chevrons · push = outward chevrons · guard = arch/shield segment ·
execute = blade over broken ring · buff = gold notch integrated in
frame · cleanse = gold wedge splitting a purple crack · heal/restore =
bowl/arch/returning shard (no medical cross unless lore establishes
it) · orbit shards = centre + 3–5 large shard points, not many tiny
crystals.

Each form's three skills differ by **verb silhouette**, not particle
count: Dual = crossing strike / twin orbit arcs / dash-through X;
Sword = vertical cleave / thrust line / guard arc; Scythe = crescent
sweep / hook pull / full spin ring. (Skill identities themselves: `49`.)

### 3.2 Status, items, map, system

- **Status:** buff = intact ring/arch + gold up-notch; debuff = broken
  notch/irregular edge; corruption = purple crack; slow/bind =
  horizontal bar/chain/root; stun = split ring; shield = partial
  segmented ring; vulnerable = open/cracked shield. Droplet alone is
  banned as a differentiator (bleed/poison/corruption collide).
- **Items:** literal object first, one variant symbol on it second;
  rarity in frame pattern + label, never object recolour; consumable
  containers differ by shape (flask/vial/bundle/ration/shard), not
  liquid colour alone.
- **Map:** sanctuary = white crystal in arch (only white mark); main
  quest = filled gold diamond; side quest = hollow diamond; danger =
  red triangle, corruption purple only inside it; vendor = coin/awning;
  craft = shard over square base; POI = ring + centre point; locked =
  arch + horizontal bar; player = directional wedge. No map pin.
- **System:** familiar metaphors, labelled — bag/grid inventory, folded
  map, banner/scroll quests, book + eclipse codex, gear settings
  (square mechanical teeth so it cannot read as sun/eclipse; label it),
  pause bars, standard close/back/check, sanctuary arch for save/rest
  (no floppy disk).

## 4. Shape language and colour law

Conventions, not laws **[S as convention]**: circle = safe/complete/
area, square/arch = stable/built/defensive, triangle/shard = dynamic/
sharp/danger, crescent/hook = Scythe/pull/eclipse, broken/asymmetric =
corruption/damage, diagonal = motion, vertical = formal, horizontal =
rest. Danger: Elyra, crystals, danger, dash and all forms are naturally
sharp — if everything is a shard, "shard" identifies nothing. Reserve
the pure white shard for Elyra/sanctuary/ultimate identity **[L colour
law, `30`]**.

Colour roles **[L/P]**: navy = field/negative space · gold = interface
structure/order (not simultaneously rarity+currency+quest+buff+ready
without shape differences) · **white crystal reserved** Elyra/sanctuary/
ultimate, never generic highlight/heal/rarity · **purple = corruption
only**, never Scythe/magic/rarity · **red = danger/low-HP/lethal cost
only**, never ordinary damage or form identity · pale gold/ivory =
focal highlight where white would break the reservation · desaturated
= inactive, always paired with shape change. Form identity is
shape-first; Eclipsia's restricted palette means redundancy comes from
silhouette + slot position + animation + sound + label, not a colour
per form (contrast CrossCode/Genshin element colour-coding, §12).

**Value structure [P]:** three roles only — navy field/counter, gold
structure, one bright focal fill. Outline-only for system/inactive;
filled silhouette + one navy counter for combat/status/danger (survives
reduction better than detailed outline). Glow is a state cue, never
identity: cooldown dimming, sunlight or bright background must not
erase the glyph. Stroke terminals/joins/corner treatment set-wide:
sharp crystal terminals for weapon/action marks, small consistent
radius for interface containers — "sharp = crystal/action, softened =
structure" becomes learnable.

## 5. Grid, optical size, detail budget

Material's public model **[S]**: 24dp grid, 20×20 live area, 2dp
padding, keylines square 18×18 / circle Ø20 / vertical 16×20 /
horizontal 20×16, stroke 2dp, corner radius 2dp, optical sizes
20/24/40/48dp drawn for their scale, content may enter padding for
weight but never cross trim. Keylines equalise *optical* size: a
circle fills ~78.5% of its box, so Ø20 circle ≈ 18 square in area.

**Eclipsia 48-unit grid [P, doubling Material ratios]** (matches `16`
§8): canvas 48 · live area 40×40 · padding 4 · square keyline 36×36 ·
circle Ø40 · vertical 32×40 · horizontal 40×32 · standard stroke 4 ·
dense-counter correction stroke 3 (Material's 1.5dp exception **[S]**).
Optical corrections: round/pointed overshoot ~1–3% **[S secondary]**;
triangle glyphs shifted ~5% of width toward the point; asymmetric
icons bake optical-centring padding into the asset **[S Apple]**;
thin strokes locally in dense counters, never skew the geometry **[S]**.

### 5.1 Glyph size inside touch buttons [P]

Touch target ≠ glyph. Material floor 48×48dp target, ≥8dp separation,
24dp glyph may sit in 48dp target **[S]**. Eclipsia combat containers
are larger [L, `29`]; glyphs start at **57–62% of button diameter**,
then optically equalised by silhouette area/weight (wide scythe arc
smaller height, narrow shard taller, filled glyph heavier than outline
at same bounds):

| Control | Container | Glyph box | Live silhouette |
|---|---:|---:|---:|
| Attack | 76–84dp | 44–52dp | 38–46dp |
| Dash | 64–72dp | 36–44dp | 32–39dp |
| Skill | 56–64dp | 32–40dp | 28–35dp |
| Ultimate | 64–72dp | 36–44dp | 32–39dp |
| Form swap / interact | ≥48, prefer 52–56dp | 28–34dp | 24–30dp |
| Menu/HUD utility | ≥48dp target | 24dp | ~20dp |
| Status pip (non-touch) | — | 16–20dp test size | must survive 16dp |

Record four measurements separately in the manifest: hit area, visible
disc, glyph box, live silhouette. Glow/particles/cooldown never define
glyph bounds. Hit areas never overlap; resolve by priority
attack > dash > ultimate > skills > swap/interact, thumb-roll tested.

### 5.2 Detail budget by display size [P]

Apple's optical-sizing model: small versions need fewer, thicker lines;
at 16×16 some lines are removed entirely **[S]**.

| Display | Role | Budget |
|---|---|---|
| 16–20dp | Status pips, mini-markers | 1 silhouette + 1 counter/accent; no interior linework/runes |
| 24dp | System/list | Silhouette + 1 secondary mark; min gap ≈ stroke |
| 32–40dp | Inventory/map/status inspect | Primary + secondary + 1 accent; one material cue |
| 48–64dp | Combat buttons/form selector | Family + verb + state frame; no scenery |
| 72–96dp+ | Unlock/codex detail | Extra facet only if removal leaves same silhouette |

No identity-bearing line or gap thinner than standard stroke at final
size; ≤3 value groups; ≤1 hue accent beyond navy/gold normally.
Authoring huge invites false detail — judge at ship size, set together:
the costly failure is two icons players cannot tell apart **[S
secondary]**.

## 6. Style route: vector, pixel, or hybrid

Pixel-textured 3D world does not force low-res pixel icons.

| Route | Strengths | Risks |
|---|---|---|
| Vector/smooth | Legible all densities; consistent large set; recolour/state easy | Too clean/generic; thin strokes vanish; gradients muddy |
| Pixel | Echoes world texture; strong native-size silhouette; palette unity | Integer-scale only; 24–32px detail starved; rotation/pulse uneven; Krita-only production needs strict templates (LibreSprite deleted) |
| **Hybrid [P]** | Vector silhouette + flat/faceted colour + carved edge + limited Krita pixel/facet highlight; frame carries fantasy identity | Needs discipline so detail layer never becomes identity |

### 6.1–6.3 Proof before mass production [P]

Make the same five icons three ways — Dual Blades skill, potion/item,
shield/ward, corruption status, settings/lock glyph — pure vector,
pure pixel, hybrid. Judge in the real HUD at final size on device
captures (bright/dark/VFX), greyscale and cooldown-dimmed, never
enlarged in an art tool. Winner locks: canvas/safe inset, outline,
stroke/detail scale, palette, light direction, disc/plate, frame,
rarity, filtering/mipmaps, export size per class. Icon-set direction
is a Neonyne identity gate before the full set is produced.

## 7. Production pipeline

### 7.1 Masters (Inkscape) [S/P]

Inkscape native format is SVG; CLI exports PNG with explicit size/area/
object-ID, plain SVG, text-to-path **[S]**. One icon per SVG master
(128-unit skill/item/status, 64-unit HUD/system, 256 only large
emblems); named layers guide/silhouette/base/detail/highlight/outline/
effects; shared palette swatches; silhouette approved small before
detail. Editable master kept; delivery copy converts text (and usually
strokes) to paths. Avoid live text, complex filters/blur/shadows,
external images, CSS-dependent styling, untested masks/clips, many-stop
gradients at small size. Flat shapes + deliberate highlight/shadow
shapes survive downscale; painterly SVG effects do not.

### 7.2 Runtime format: PNG atlas, selective SVG, no icon font

Godot rasterises SVG at import via ThorVG; support limited, complex
vectors may render wrong, text must be paths; Godot's own docs
recommend Inkscape-rendered PNGs for complex vectors **[S]**. SVG
Scale sets rasterisation size **[S]**; editor-scale/theme-colour
options are for editor icons, off for game icons **[S]**. `DPITexture`
(runtime re-rasterisation) is experimental in Godot docs **[S]** —
**[Verify]** in Blazium before any pipeline depends on it.

| Route | Verdict |
|---|---|
| SVG master → PNG runtime → atlas | **Recommended** |
| Runtime SVG | Selective simple glyphs only, after ThorVG test per glyph |
| Individual PNGs | Large/unique icons |
| Icon font | Not main system: single-colour, baseline/alignment pain, subsetting, poor fantasy fit **[S]**; at most tiny inline text symbols |

### 7.3 Export sizes and density [S/P]

Android dp: 160dpi baseline, buckets mdpi ×1 / hdpi ×1.5 / xhdpi ×2 /
xxhdpi ×3 / xxxhdpi ×4 **[S]**. But Blazium UI renders in viewport
units scaled by stretch settings — it does not pick Android density
folders for in-game textures. So: no five density variants per icon;
export one PNG sized for the largest physical size it can occupy,
downscale controlled by filtering/mipmaps, test across densities.
Density variants remain for launcher/notification/native surfaces (§10).

Starting export sizes **[P]**: inline glyph 64² · HUD system/status
96–128² · skill/item 192² · large reward/quest 256–384² · frame
nine-patch source 128–192². Masters 512² or vector-equivalent.
Never upscale a 96px menu export into the attack button.

Import **[S/P]**: Lossless (VRAM compression artifacts unacceptable at
icon size), Fix Alpha Border on for smooth icons (test hard pixel
separately). Mipmaps cost ~+33% memory and prevent downscale grain
**[S]** — enable when 192px icons routinely show at 48–64px, UI scale
varies, or shimmer is seen; off for native-size/integer pixel icons;
atlas padding must grow if mipmaps on. Filtering is CanvasItem/project
setting in Godot 4 **[S]**: Linear(-Mipmap) smooth, Nearest true pixel.

### 7.4 Atlas rules [S/P]

`AtlasTexture` crops regions from one texture, optimising VRAM/render
calls **[S]**; it does not tile properly in TextureRect/Sprite2D **[S]**.
Group by use/lifetime (`ui_glyphs`, `skill_icons_ch1`, `item_icons_ch1`,
`status_icons`, `map_icons`, `frames_badges`); 1024²/2048² preferred,
4096 only after device test; power-of-two if mipmapped. Padding:
≥2px nearest/native, 4px linear, ≥8px mipmapped/downscaled, edge
extrusion where packer supports it — bleeding is bilinear/mipmap
sampling of neighbours, and each mip level halves the gutter **[S]**.
(Current atlas padding 2px: re-pack before linear/mipmap use.)
Fixed-size cells first (predictable regions/QC); tight packing only if
measured need. Don't trim away optical alignment; store offsets if
trimmed. `filter_clip` **[Verify]** is not a padding substitute.
Atlas ≠ automatic perf win: profile real HUD; main wins are fewer
texture/material switches and trimmed transparent overdraw.

### 7.5 Batch automation and optimisation [S/P]

```text
art_src/ui/icons/**/*.svg → validate manifest/names → Inkscape CLI PNG
→ optional Krita detail → oxipng → atlas pack (padding/extrusion)
→ generate regions/manifest → contact sheet → Blazium QC scene capture
```

```bash
inkscape --export-type=png --export-filename=build/ui/icons/skill_dual.png \
  --export-width=192 --export-height=192 art_src/ui/icons/skill_dual.svg
oxipng -o 4 --strip safe icon.png
```

Oxipng is lossless PNG optimisation **[S]**; test `--alpha` separately
(transparent-pixel colour changes can affect filtering fringes/atlas
bleed). It shrinks download, not GPU memory. Export script fails/warns
on: missing/duplicate manifest ID, wrong canvas, empty/edge-touching
art, missing licence metadata, size mismatch, region overlap, missing
contact-sheet entry, source newer than export. Never silently
overwrite approved art without contact-sheet diff review.

## 8. Slot architecture and states

Custom slot scene over raw `TextureButton` **[P]** (`TextureButton`
state textures exist **[S]** but bake icon+frame+state together):

```text
SkillSlot (BaseButton-derived)
├── Frame (NinePatchRect/StyleBoxTexture)   ├── Icon (TextureRect)
├── RarityOverlay                           ├── CooldownSweep (TextureProgressBar)
├── LockOverlay                             ├── ChargeBadge / CooldownLabel
└── SelectedOverlay                         (all overlays mouse_filter=ignore)
```

`TextureRect`: slot determines size (`EXPAND_IGNORE_SIZE` **[Verify]**),
`STRETCH_KEEP_ASPECT_CENTERED`, no tile with AtlasTexture, decorative
children ignore mouse. Nine-patch: corners unstretched, edges/centre
stretch or tile **[S]**; `StyleBoxTexture` in Theme for slots/buttons/
panels, `NinePatchRect` one-offs; keep gems/runes out of stretch zones;
margins recorded in manifest and scaled with source; test min/normal/
max sizes; never bake icon into frame.

**State language — never colour alone** (WCAG 1.4.1 principle **[S]**;
Material selected toggles need ≥2 properties **[S]**):

| State | Non-colour cue | Support |
|---|---|---|
| Ready | Complete rim, filled glyph | Brightest value |
| Pressed | Disc/glyph scale settle, rim thickens | Brief lift |
| Cooldown | Radial sweep geometry + seconds if long | Desaturate/darken |
| Locked | Lock/seal badge, segmented rim | Low saturation |
| Disabled | Hollow glyph, recessed/flattened disc | Lower contrast, still identifiable |
| No resource | Empty pips, legible cost marker | Value change |
| Ult charging | Segmented ring fills stepwise | Gold intensity follows fill |
| Ult ready | Closed double rim/notch, filled glyph | Strongest gold in cluster |
| Selected form | Filled glyph + complete rim + notch/pips | Gold rim |
| Unselected | Outlined glyph, thinner rim | Navy/desaturated |

Greyscale test: cooldown = time geometry, locked = seal geometry,
disabled = hollow geometry, ready = complete rim + fill. Gold encodes
readiness/selection/ultimate — if every rim is full bright gold,
"ready" means nothing. Cooldown via radial `TextureProgressBar`
(clockwise fill, angle/degrees configurable **[S]**) first; canvas
shader only for defined effects built-in cannot do (bright leading
edge, partial desaturation, fracture reveal) — mind atlas UVs, unique
materials per slot, low-end GPU cost. `modulate` multiplies (tints
white glyphs well, cannot neutralise saturated colour, brightening
clips) **[S/P]**; `self_modulate` for icon-only. Disabled options in
order: shader desaturate → dark overlay → pre-rendered muted variant
only where readability fails. Hover is not a mobile state.

## 9. Naming, manifest, licences, AI

Naming **[P]**: lowercase snake_case stable IDs, function not colour/
appearance, no `_final_v3`: `icon_skill_dualblade_01`, `icon_form_scythe`,
`icon_status_corruption`, `icon_ui_journal`, `frame_skill_normal`.
State suffixes only for real separate art. Renames need project-wide
reference search; deprecated IDs stay mapped until removed safely.

Manifest per icon **[P]**: id, category, display-name key, source
file/type, atlas + region, canvas/export size, safe inset, pivot,
filter/mipmaps, states, palette version, licence/author/source URL/
modifications/attribution, source_version, status
(concept/candidate/qc_passed/final/deprecated/rejected), QC flags
(small/greyscale/dark/light/device). Runtime PNG/atlas reproducible
from source + script; contact sheet per atlas release; credits checked
against manifest.

Licence-safe libraries (verify per icon, record notices; not legal
advice) **[S]**:

| Library | Licence | Use | Risk |
|---|---|---|---|
| Lucide | ISC (+ Feather MIT subset) | System glyphs | Too modern/clean raw |
| Tabler | MIT, 24-grid 2px stroke | System/object glyphs | Don't mix raw with Lucide |
| Kenney | CC0, logo reserved | Prototype/base shapes | Generic style |
| Game-icons.net | CC BY 3.0 default, some CC0 | Fantasy silhouettes | Per-author attribution; style variance |

Select individual icons, restyle to grammar, never bulk-import a set
into the final game. Free only **[L]**; no paid packs without explicit
Neonyne exception.

AI-generated icons **[P]**: ideation/reference only unless rights/
provenance explicitly approved. Risks: set inconsistency, fake detail
collapsing at 48px, broken object logic, light/outline drift, halo/
fringe, palette drift, accidental similarity to existing game icons,
no editable structure, variant difficulty. Cleanup = redraw silhouette
in Inkscape, rebuild divisions, apply palette/frame, Krita edge pass,
test final size/greyscale, record AI involvement + human redraw steps;
never label minimally-cleaned AI output "original" in provenance.
(U.S. guidance: prompt alone ≠ human authorship **[S secondary]**;
provider terms still apply.)

## 10. Launcher, Play listing, notification — identity, not UI glyphs

Launcher mark is an **identity asset: Neonyne verdict gate**, separate
from HUD QC. Do not reuse the attack glyph by default.

Adaptive icon **[S]**: foreground + background layers (vectors
preferred), monochrome layer for theming, all 108×108dp; logo
48–66dp inside central 66×66dp safe zone never clipped by OEM mask;
outer 18dp/side reserved for masking/parallax; clean edges, no baked
mask/shadow; background fills full 108dp. Preview circle/squircle/
rounded-square/square masks + monochrome silhouette (hue detail dies).
Bitmap layers: 108/162/216/324/432px across density buckets.
Android 13+ themed icons; newer Android auto-themes apps without a
monochrome layer — ship our own to stay in control **[S]**.

Play listing icon **[S]**: 512×512, 32-bit PNG, sRGB, ≤1024KB, full
square, no baked shadow/rounding (Play masks ~30% radius + adds
shadow), avoid transparent background. QC at 512/128/64/48px: identity
must survive listing size; facet detail that only works at 512 fails.

Notification/status **[S/P]**: monochrome silhouette, system-tinted —
derive bold mark from approved identity, design/test ~24dp grid in
real status bar/shade, one silhouette unless categories truly differ,
never shrink full navy/gold artwork and hope.

## 11. Testing and QC gates

NN/g separates findability, recognition, information scent,
attractiveness; recognition tested out of context, findability in full
interface; time-to-locate + first-selection accuracy expose
differentiability vs discoverability failures **[S]**. Five Eclipsia
questions **[P]**: recognition ("what is it?") · scent ("what happens
if tapped?") · findability ("tap dash now") · state reading (ready/
cooldown/locked/disabled) · family consistency ("which belongs to
another game?"). Never collapse into "do you like it?"

### 11.1 Protocols [P]

- **Guess test:** glyph alone at combat size, no label → "what does it
  depict?" then "what would tapping do?"; verbatim answers, confidence,
  time; then in-HUD action task. Action-RPG players new to Eclipsia,
  unbriefed, randomised order, task wording must not prime metaphor
  **[S NN/g]**.
- **5-second HUD test:** real combat capture 5s **[S method]**, hide,
  ask attack/dash/ready/selected-form locations; bright/dark/VFX
  variants. Tests hierarchy/memory, not glyph recognition.
- **Silhouette/greyscale:** solid-fill + greyscale full HUD at 100%
  and 50%; states and neighbouring skills must stay separable. Fail =
  redesign shape/value/rim before touching colour.
- **Blur/squint:** NN/g squint test **[S]**; blur radii + 50%/25%
  reduction. Attack dominant, dash/ult importance unswapped, cluster
  grouped, no scenery/VFX outranking ready ultimate. Fine identity
  not required under heavy blur.
- **Capture matrix:** real Blazium renderer, bright/dark/mid scenes ×
  idle/combat/heavy-VFX × all states × each form × thumb resting/
  rolling × normal/low brightness × full/50%/greyscale/blur + motion
  clip for cooldown completion/ready transition. Physical POCO
  thumb-roll wrong-tap test recorded separately from misunderstanding.
- **Confusion matrix:** intended × guessed/first-tapped; report pairs
  ("dash guessed as swap"), not just %. Fix pairs by silhouette/
  position/rim/label, never by adding detail to both.
- **A/B:** only after both variants pass recognition/state; one
  variable, position/size/tutorial/encounter fixed **[S]**; measure
  first-tap, locate time, wrong activation, cooldown re-taps, missed
  ult-ready. Preference votes never override confusability. Small
  pre-launch samples are diagnostic, not statistical proof.
- **Delayed recall:** NN/g recommends memorability retest after delay
  **[S]** — abstract form/status symbols must survive beyond tutorial.
  ISO symbol floors (66% general, ANSI 85% + ≤5% critical confusion,
  ≥50 respondents **[S summary]**) are reference, not game standard:
  danger/status use strict end, labelled system icons test label +
  findability instead of naked guessing.

### 11.2 Proposed pass bars [P — calibrate after first round]

Core attack/dash/interact ≥90% correct first tap in context ·
skills/ult/swap ≥80% after normal introduction · ready vs not-ready
≥90% · cooldown/locked/disabled distinction ≥80% · no confusion pair
>10% of responses for a core control · dominant out-of-context guess
= different combat action ⇒ redesign or label, regardless of beauty.

### 11.3 Gates (PASS / FAIL / NOT RUN / BLOCKED, honest)

| Gate | Criterion |
|---|---|
| IC1 Silhouette | Solid-fill + greyscale at final size, beside neighbours, family+verb readable |
| IC2 Semantics | Guess/scent test; label policy §2.2 satisfied per surface |
| IC3 Distinctness | Pairwise ≥2 channels differ (silhouette/orientation/counter/container/accent); confusion matrix clean per §11.2 |
| IC4 States | Ready/cooldown/locked/disabled/selected separable greyscale; sweep doesn't hide identity |
| IC5 In-context | Capture matrix + 5s/blur tests; thumb occlusion; bright/dark/VFX |
| IC6 Technical | Manifest/licence complete, atlas padding/no bleed smallest size, Lossless, filter/mipmap intentional, nine-patch margins, POCO profile (draw calls/frame time in combat) |
| IC7 Identity | Launcher/Play/notification per §10 + Neonyne verdict (identity assets only) |

Makers never self-QC substantial sets; independent reviewer runs
IC1–IC6 on captures, not source files alone. No placeholder icon ships
in a playable build presented as progress.

## 12. Reference lessons (take / adapt / reject)

- **Hades:** one hue per Olympian across icons/glow/VFX/numbers,
  rarity separate in frame; hard shapes/flat colour legible in chaos
  **[S secondary]**. Take: family-as-legend (form = legend), frame
  carries rarity. Adapt: navy negative space + bold silhouette does
  ink's job. Reject: hue-per-family (palette law forbids).
- **Genshin:** descriptive labels + stable layout + element colour
  **[S study/secondary]**. Take: menus labelled, fixed positions,
  ready illumination. Reject: being more icon-pure than Genshin.
- **Diablo IV:** node shape = category (square active/diamond upgrade/
  round passive) **[S]**. Take: container grammar. Adapt shapes so
  frame never fights weapon silhouette.
- **CrossCode:** element colour + role + animation + UI state repeat
  one association **[S]**. Take: redundant coding. Adapt: silhouette/
  position/sound/label redundancy instead of colour.
- **Alabaster Dawn:** 8 quickly-switched weapons, 4 elements, combo
  trees **[S presskit]**; no primary icon-construction source found.
  Inference only: rapid switching ⇒ identity from silhouette/position
  before detail — Dual/Sword/Scythe as three outer shapes, not three
  similar crystal clusters.

**Anti-patterns (ban list):** thin gold line-art everything · glow as
identity · colour-only differences · same swirl for every skill ·
scenery/faces/runes inside HUD glyphs · baked cooldown/rarity/lock
variants per icon · raw mixed library sets · icon font for skills ·
runtime SVG untested in ThorVG · atlas padding 0–2px with mipmaps ·
judging enlarged in art tool · preference-vote A/B · launcher = HUD
glyph reuse · AI set shipped without redraw/provenance.

## 13. Sources

- Material Design 3, Designing icons: https://m3.material.io/styles/icons/designing-icons/
- Material, Applying icons: https://m3.material.io/styles/icons/applying-icons
- Material, Icon buttons: https://m3.material.io/components/icon-buttons/guidelines
- Material, Structure/touch targets: https://material.io/foundations/designing/structure
- Apple HIG, Icons: https://developer.apple.com/design/human-interface-guidelines/icons
- NN/g, Icon Usability: https://www.nngroup.com/articles/icon-usability/
- NN/g, Icon Testing: https://www.nngroup.com/articles/icon-testing/
- NN/g, Testing Visual Design (5-second): https://www.nngroup.com/articles/testing-visual-design/
- NN/g, Visual Hierarchy (squint test): https://www.nngroup.com/articles/visual-hierarchy-ux-definition/
- WCAG Use of Color: https://w3c.github.io/wcag/understanding/use-of-color.html
- Android grids/units/density: https://developer.android.com/design/ui/mobile/guides/layout-and-content/grids-and-units
- Android adaptive icons: https://developer.android.com/develop/ui/compose/system/icon_design_adaptive
- Google Play icon specifications: https://developer.android.com/google-play/resources/icon-design-specifications
- Android notifications: https://developer.android.com/design/ui/mobile/guides/home-screen/notifications
- Godot, Importing images (SVG/ThorVG/mipmaps): https://docs.godotengine.org/en/4.4/tutorials/assets_pipeline/importing_images.html
- Godot, AtlasTexture: https://docs.godotengine.org/en/4.4/classes/class_atlastexture.html
- Godot, TextureProgressBar: https://docs.godotengine.org/en/4.3/classes/class_textureprogressbar.html
- Godot, TextureButton: https://docs.godotengine.org/en/4.0/classes/class_texturebutton.html
- Godot, CanvasItem modulate: https://docs.godotengine.org/en/4.1/classes/class_canvasitem.html
- ThorVG about: https://www.thorvg.org/about
- Inkscape man page (CLI): https://inkscape.org/doc/inkscape-man.html
- Krita display settings (pixel grid): https://docs.krita.org/en/_sources/reference_manual/preferences/display_settings.rst.txt
- Oxipng: https://github.com/oxipng/oxipng
- Lucide: https://github.com/lucide-icons/lucide
- Tabler Icons: https://github.com/tabler/tabler-icons
- Kenney support/licence: https://kenney.nl/support
- Game-icons.net about/licence: https://game-icons.net/about.html
- ISO/ANSI symbol comprehension summary: https://gala.gre.ac.uk/id/eprint/34049/1/34049 GALEA_Signage_Comprehension_Survey_(Sup-Info)_2021.pdf
- Hades art direction analysis (secondary): https://teemo.dev/game-design/hades/systems/art-direction-and-visual-language/
- Diablo IV skill tree shapes (secondary): https://www.esports.net/news/blizzard/diablo-4-skill-tree/
- CrossCode elements: https://bw.hanabi.so/crosscode/wiki/Heat
- Radical Fish, Alabaster Dawn presskit: https://www.radicalfishgames.com/presskit/sheet.php?p=alabaster_dawn
- Game icons at small size (secondary): https://blog.makko.ai/game-icons-that-read-small/

**Open decisions:** vector/pixel/hybrid winner (§6 proof, Neonyne
identity gate) · glyph % lock after device capture · mipmaps on/off
per atlas · runtime SVG allowed classes after ThorVG test · existing
63-icon set: audit-and-fix vs redraw in locked style · launcher mark
final + monochrome derivation (Neonyne verdict).
