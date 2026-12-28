# A2 AUDIT — Telegraphs (read-only, 2026-12-27)

Skills read: `eclipsia-autonomous-studio`, `eclipsia_game_dev`
(+ `vfx-deep-merge.md`, `design-specs.md`, `isometric-merge.md` sorting),
`game_making_workflow`. Prior evidence: `TELEGRAPH-QC.md` +
`measurements.json` in this folder. **No project files edited.**
Verdict unchanged: **FAIL for final, candidate only.** One prior-QC
number is corrected below (§3) — it makes things worse, not better.

## 1. Current state, verified in code

### Strike truth (gameplay, sound)
- Shapes/tiers: `Assets/Core/Combat/CombatTypes.cs:49-62`
  (`Light/Standard/Heavy/Signature`, `Circle/Cone/Line/Ring`).
- Timing/salience/caps: `Assets/Core/Combat/TelegraphRules.cs:19-62`
  (0.45/0.60/0.85/1.05 s, ≤6 enemies, ≤3 telegraphs, `SalienceRank=(int)tier`).
  `TelegraphSpec` carries **tier+shape+windup+damage only — no geometry**
  (no radius/arc/width/inner radius). Geometry is re-derived at each site.
- Enemy volume: `Assets/Gameplay/Enemies/EnemyActor.cs:176-196`
  (`EnemyStrikeVolume.Overlaps`): circle `r=PreferredRange+0.6`;
  ring `1.2 ≤ d ≤ PreferredRange+0.6`; cone 120° at `PreferredRange+0.6`
  via `ArcHitTest` (`Assets/Core/Combat/HitResolution.cs:170-192`,
  +0.25u point-blank); line `along ∈ [-pr, PreferredRange+1.2+pr]`,
  `lateral ≤ 0.7+pr`. `pr = PlayerRadius = 0.3`
  (`GreyboxBootstrap.cs:78`, passed at `:1404` enemy, `:1463` boss).
- Roles: `Assets/Gameplay/Enemies/EnemyRole.cs:60-69`. Placed in Ch.1
  (`WestEncounterPlacement.cs:49-85`): Swarm, FrontLine, Shield, Rusher,
  Caster, Bruiser. Kiter/Support/Summoner/Sniper are roster-only so far.
- Boss: `Assets/Gameplay/Enemies/BossRemnant.cs:44-68,234-251` —
  Sweep cone 130°/3.6u/Heavy/0.85 s, Slam circle 3.4u/Heavy/0.95 s,
  Pool **filled** circle 1.8u/Standard/1.0–1.15 s at Elyra snapshot.
  No Signature attack exists anywhere.
- Snapshot semantics are already right: origin+direction captured at
  windup begin (`EnemyBrain.cs:214-218`), never shortened/re-aimed,
  resolve once, wall-clip via `LevelLineOfSight.StrikeLine`.

### Drawing (the defect)
- Enemies: `Assets/Presentation/GreyboxBootstrap.cs:2178-2227` — every
  role draws the **same ellipse** centred on the (wall-clip-shifted)
  origin, `reach = PreferredRange+0.6`, `localScale = reach/0.625`,
  sprite from `EnvVfx256View.TelegraphSprite(radius, progress)`
  (`Assets/Presentation/Environment/EnvVfx256View.cs`, tier-by-radius).
  Shape, direction and tier from the spec are never read for drawing.
- Boss: `GreyboxBootstrap.cs:2302-2356` — legacy PPU48 sheet
  (`ProductionArt.VfxFrame("telegraph", row, col)`,
  `Assets/Gameplay/ProductionArt.cs:737-801`): Pool=row 3 **ring**
  (hole reads safe, strike is filled), Sweep=row 1 cone **never rotated**
  to `BossTelegraph.Direction` (only centre-offset `+Direction*Radius*0.5`,
  `:2325-2326`), Slam=row 0 circle (the only match).
- Tier by radius: `Assets/Gameplay/Environment/EnvVfx256.cs:154-165`
  (`≤1.4` light, `≥2.2` heavy, else standard) + self-test pinning the
  wrong mapping (`EnvVfx256.cs:470-474`). Sheets registered `:102-107`
  (light/standard/heavy only, 6 frames, 512×256 @256 PPU, pivot centre).
- Sorting: one `SpriteRenderer` per telegraph, default sorting layer
  (only layer in `ProjectSettings/TagManager.asset:40-43`),
  `sortingOrder = IsoMath.SortingOrder(origin,height)+1`
  (`GreyboxBootstrap.cs:2226-2227,2355`; body is `order+2`, `:2097`).
  No fill/edge split, so no edge-above-decorative pass exists, contrary
  to `vfx-deep-merge.md` Telegraphs-deep + `isometric-merge.md`
  canonical bands (Background→Ground→GroundDecals→WorldPropsLow→
  Actors→WorldPropsHigh→VFX→UIWorld→UI) and `ch1-vfx.json` sorting note.
- Tint/pulse: `GameFeelDirector.TelegraphTint` +
  `GameFeelRules.cs:167-192` (alpha 0.80→1.0, edge pulse 2→6 Hz,
  lock ≥0.85). This part is fine and reusable.

## 2. Measured drawn-vs-strike IoU (ground plane, this audit)

Method: drawn sprite alpha bbox → ground-space equivalent circle
(`IsoMath.GroundToRender`, `Assets/Core/IsoMath.cs:14-19`: ground circle
r projects to render semi-axes √2·r × r/√2); numeric grid IoU vs the
exact `EnemyStrikeVolume` shape. "Centre" = Elyra foot centre in shape;
"disc" = current strike incl. `PlayerRadius 0.3` expansion.

| Role (tier/shape) | Reach | Sheet drawn | IoU centre | IoU disc | False-safe (centre) | False-danger |
|---|---:|---|---:|---:|---:|---:|
| Swarm Light Circle | 1.8 | Standard* | 0.86 | 0.63 | **13.9%** | 0% |
| FrontLine Std Cone 120° | 2.2 | Heavy | 0.29 | 0.36 | 0% | 71.5% |
| Shield Std Cone 120° | 2.4 | Heavy | 0.28 | 0.36 | 0% | 71.7% |
| Rusher Std Line | 2.0 | Standard | 0.21 | 0.32 | **30.3%** (tip) | 76.5% |
| Bruiser Heavy Circle | 2.6 | Heavy | 0.83 | 0.97 | 0% | 16.8% |
| Caster Heavy Circle | 6.6 | Heavy | 0.83 | 0.91 | 0% | 16.7% |
| Kiter Std Line (roster) | 6.1 | Heavy | 0.07 | 0.10 | 0.5% | 93.4% |
| Support Heavy Ring (roster) | 7.1 | Heavy | 0.81 | 0.89 | 0% | 19.1%† |
| Sniper Heavy Line (roster) | 9.6 | Heavy | 0.04 | 0.06 | 0% | 95.9% |

\* Swarm reach 1.8 > 1.4, so a Light attack draws the Standard sheet.
† Ring IoU looks deceptively OK only because the outer disc is huge;
the 1.2u safe centre — the entire player answer ("step in") — is drawn
as danger. Area IoU must therefore always be paired with the
safe-centre / false-safe checks in §6.
Boss: Slam drawn semi-axes 4.81×2.44u vs true 4.81×2.40u (match);
Pool outer matches but centre hole is false-safe; Sweep authored cone
is 70° total (`ch1-vfx.json` cone half-angle 35°, radius 52 ground px)
vs 130° strike, unrotated — direction error up to 180°.

## 3. Correction to prior QC: scale error is tier-dependent, Light under-draws

Prior QC's "~13% overdraw" assumed the ellipse fills the 512×256 frame.
Alpha bboxes (all 6 frames identical bbox per sheet) say otherwise:

| 256 sheet | Alpha bbox | Drawn semi-axes per unit r (scale r/0.625) | vs true (1.414, 0.707) |
|---|---|---|---|
| Light | 312×152 | 0.975 × 0.475 | **−31% / −33% (false-safe)** |
| Standard | 424×208 | 1.325 × 0.650 | −6% / −8% (false-safe) |
| Heavy | 496×248 | 1.550 × 0.775 | +9.6% / +9.6% |

Note the Light sheet is currently unreachable in play (smallest enemy
reach is Swarm 1.8 > 1.4; boss uses the legacy sheet) — its −31%
under-draw is latent, and would activate the moment tier-keying (§5)
is naively wired to these sheets. Tier-keying must therefore land
with the mesh (§4) or with per-sheet scale correction, never alone.
So tier sheets were authored at different in-frame radii, and the single
`radius/0.625` scale (inherited from the legacy sheet, whose circle
bbox 85×43px @48 PPU *does* scale true) cannot be right for all three.
Interim sprite-only scale factors (× current scale, x-axis; y differs
~2% because ellipse aspect ≈2.05 not 2.0): Light ×1.45, Standard ×1.07,
Heavy ×0.91. **Do not ship this as the fix** — it still draws the wrong
shape for cone/line/ring. It is only a stopgap if a build must go out
before §4 lands, and even then cone/line/ring remain P0.

Legacy sheet geometry (`ch1-vfx.json` `true_geometry`) also cannot be
uniform-scaled into truth: cone 70°≠120°/130°, lane 56×24 ground px
(half-width 0.25u) vs strike half-width 0.7u and length
`PreferredRange+1.2`, ring inner/outer 16/30=0.53 vs strike
1.2/(range+0.6)≈0.16–0.17 for roster ring roles. Aspect/angle/inner
ratio all differ — no scale factor fixes a sprite. This kills the
"just pick the right row + rotate" option for line/ring/cone.

## 4. Recommended fix: one geometry source, procedural ground-space mesh

**Decision to lock first (presentation-only, no balance change):**
drawn shape = strike volume expanded by `PlayerRadius 0.3`, i.e.
"Elyra's foot centre inside the drawn shape ⇔ hit" (wall-clip and
dash i-frames excepted, both already communicated). Exact per shape:
circle `r+0.3`; ring inner `0.9`, outer `r+0.3`; cone same angle,
reach `r+0.3`, plus point-blank disc `0.55`; line rectangle
`along [-0.3, L+0.3] × lateral ±1.0` (square corners — code has square
corners, so drawn must too). Alternative (FFXIV-style centre test,
§7) would change gameplay generosity; not recommended inside a
presentation ticket.

**Why mesh, not sheets:** direction is continuous ground-space;
rotating a bitmap in render space shears the iso projection (the
`ch1-vfx.json` direction policy already bans bitmap rotation).
A ground-space polygon projected vertex-by-vertex through
`IsoMath.GroundToRender` is exact at every angle/radius/aspect,
one pooled mesh per telegraph (≤3 + boss ≤3, but cap is shared),
no 4 shapes × 4 tiers × 16 directions × 6 frames sheet explosion.
Pixel look is kept in the fragment/vertex pattern: quantise
checker/dither to a ground-space grid (e.g. 1/16u cells), hard edge,
existing coral/plum palette; tier = pattern density + edge width +
tick count + pulse/sound, never footprint.

### Exact files to change (implementer ticket)
1. **NEW `Assets/Core/Combat/TelegraphVolume.cs`** (pure C#, no Unity):
   `readonly struct TelegraphVolume { Shape, Origin, Direction,
   Reach, ArcDegrees, HalfWidth, InnerRadius, Length }` +
   `Contains(Vec2 centre, float playerRadius)` implementing today's
   `EnemyStrikeVolume`/`BossTelegraph.Overlaps`/`ArcHitTest` semantics
   in one place, and `Polygon(int segments)` returning ground-space
   outline points of the playerRadius-expanded shape. This is the
   single source both strike and drawing read — drift becomes
   impossible by construction.
2. `Assets/Gameplay/Enemies/EnemyActor.cs:162-196` — `EnemyStrikeVolume`
   delegates to `TelegraphVolume` (keep public API; delete duplicated
   constants 0.6/1.2/0.7/120 into the volume factory).
3. `Assets/Gameplay/Enemies/BossRemnant.cs:44-68,234-251` — build
   `TelegraphVolume` per kind (Sweep 130°/3.6, Slam 3.4, Pool filled
   1.8); `Overlaps` delegates. Pool stays Circle — drawing it filled
   is then automatic.
4. `Assets/Gameplay/Enemies/EnemyBrain.cs:202-218` — snapshot the
   volume (origin/direction/shape params) at windup begin alongside
   the spec; expose `ActiveVolume` for presentation. (Spec itself
   may gain the volume, but keep `TelegraphRules.cs` timing-only if
   preferred — either way one owner.)
5. **NEW `Assets/Presentation/TelegraphView.cs`** — pooled
   `MeshFilter/MeshRenderer` pair per telegraph slot: **fill mesh**
   (GroundDecals band) + **edge mesh** (outline strip, §5 sorting).
   Builds vertices from `TelegraphVolume.Polygon()` via
   `IsoMath.GroundToRender` relative to origin; pattern/tier/progress
   via material property block (density, alpha, pulse, lock) reusing
   `GameFeelRules.TelegraphAlpha/EdgePulse/Locked`. No per-frame
   allocation: pre-sized vertex buffers, rebuild only on begin/clip.
   Wall-clip: clip polygon against the strike lane occluder
   (replace centre-shift approximation `ClipTelegraph`,
   `GreyboxBootstrap.cs:2368-2383`; minimum acceptable: clip reach
   along direction for cone/line, keep pool exempt as today).
6. `Assets/Presentation/GreyboxBootstrap.cs` — enemy views
   (`:182-192` struct, `:805-810` build, `:2178-2227` sync) and boss
   views (`:126,829-841,2302-2356`) swap `SpriteRenderer` ellipse/
   legacy rows for `TelegraphView`, keyed by spec tier+shape+volume.
   Delete `reach/0.625`, `52/48`, row mapping, sweep centre-offset.
7. `Assets/Gameplay/Environment/EnvVfx256.cs:102-107,154-174,470-477`
   + `Assets/Presentation/Environment/EnvVfx256View.cs`
   (`TelegraphSprite`) — retire tier-by-radius; either delete the
   three telegraph sheets from the registry or keep as pattern
   reference only. Update the self-test that pins radius mapping.
   Asset deletion itself needs the usual delete gate — code can stop
   referencing first.
8. `Assets/Gameplay/ProductionArt.cs:737-801` — legacy `telegraph`
   sheet rows no longer used for boss; keep sheet for other rows only
   if referenced elsewhere, else mark retired in `ch1-vfx.json`.
9. Tests: **NEW `Assets/Core/Combat/TelegraphVolumeSelfTests.cs`**
   (§6) + extend `EnemySelfTests`/`IntegratorSelfTests` strike cases
   to assert volume/strike agreement; update
   `EnvVfx256SelfTests` expectations.
10. Docs: `Docs/CH1-ENV-VFX-256-INTEGRATION.md:55-59` (drawn==true
    claim), `Assets/Presentation/Production/VFX/ch1-vfx.json`
    (direction policy/geometry superseded by mesh), registry row per
    `vfx-deep-merge.md` effect-registry (owner/role/tier/FSE/pool).

**Design flag exposed by shape-true drawing (separate decision, not
this ticket):** ranged volumes are absurd as authored — Caster circle
r6.6 centred on caster, roster Support/Summoner ring outer 7.1/7.6,
Sniper lane 10.2 long. Drawing them truthfully will cover most of the
screen (prior QC: Caster ≈1795×898px at 1080p). Recommend re-authoring
ranged attacks as targeted circle at Elyra snapshot (r≈1.6–2.0, like
boss Pool) / lane from caster, in an encounter-design ticket. Until
then shape-true mesh at least stops lying about it.

## 5. Tier-keyed presentation + edge sorting

- Key presentation by `Spec.Tier` (never radius): density/edge/ticks
  must rise with `TelegraphRules.SalienceRank`. Starting point from
  measured sheet coverage: Light ≈17%, Standard ≈33%, Heavy ≈61%
  frame coverage; **Signature (new)**: densest fill + double edge +
  corner ticks + unique lock sound, 1.05 s — author one Signature
  attack (boss phase-3 slam is the natural candidate) or the tier
  stays unproven. Boss Pool is Standard and must *look* Standard
  even though r1.8; FrontLine Standard must not look Heavy.
- Contrast (prior QC, frame 5): fill contrast 1.32–1.39 grass/dirt,
  1.85–1.87 corruption, 3.47–3.55 marble; on dirt fill is
  near-isoluminant (lum ≈60–70 vs dirt 53.9) — read is carried by
  edge+pattern. Fix: plum/dark-coral **edge ≥3:1 against every ground
  family** (grass/dirt/marble/corruption, worst weather), edge width
  ≥2px at phone scale (design-specs), fill alpha capped so 3 overlaps
  don't white-out and boundaries stay individually readable
  (vfx-deep overlap rule). Verify in greyscale, not just colour.
- Sorting: create real sorting layers per `isometric-merge.md`
  canonical list in `TagManager.asset` (currently Default only) **or**
  keep single-layer orders but reserve bands: fill =
  `SortingOrder(origin)-?` in GroundDecals band (above floor tiles/
  decals, below actors), **edge = above decorative VFX/weather and
  above fill of every other telegraph**, below actors/HUD. Actors in
  front may occlude fill (correct depth) but never the boundary edge
  on the player's side of the shape. Foreground occluders
  (`DepthLayers.cs` sorting 9000, corners only) must never cover edge.
  Tie-break overlapping edges by lock progress (most imminent on top).

## 6. Acceptance measurements (all must pass; NOT RUN ≠ PASS)

Geometry (headless, deterministic):
1. **IoU ≥ 0.98** drawn-polygon vs strike-expanded shape, per shape ×
   16 directions × radii {1.8, 2.2, 2.6, 3.4, 3.6, 6.6} (polygon
   segment error only; use ≥48 segments circle/ring, ≥32 cone arc).
2. **False-safe = 0**: grid-sample ground plane at 0.05u; every point
   where strike hits Elyra centre must be inside drawn polygon
   (tolerance ≤0.02u boundary band). False-danger ≤2% of drawn area.
3. **Safe-centre probe**: ring centre + boss pool centre explicitly
   asserted (ring centre safe *and drawn safe*; pool centre hit *and
   drawn danger*) — the two historical inversions.
4. **Rotation**: cone/line axis error ≤1° at 16 directions incl.
   diagonals; sweep direction = `BossTelegraph.Direction` exactly.
5. **Scale**: drawn semi-axes within ±1.5% of √2·r / r/√2 for circles
   at every tier (tier must not change footprint — regression test
   for §3: same volume, 4 tiers, identical polygon).
6. **Tier monotonicity**: measured fill coverage + edge width +
   pulse rate strictly increase Light<Standard<Heavy<Signature;
   presentation keyed by tier unit-tested (radius sweep changes
   nothing but size).
7. Wall-clip: behind-wall sample points drawn-safe and strike-safe;
   pool exempt; clip never shrinks the unoccluded side.
8. Timing/caps regression: existing windup-floor, ≤3 telegraph,
   resolve-once, no-shorten tests stay green; mutation check
   (invert one shape test → suite must go red).

In-engine / device (independent QC, maker ≠ checker):
9. Fixed-camera Unity captures (real, not composites): each Ch.1 role
   + boss 3 kinds, 3 simultaneous overlapping, over
   grass/dirt/marble/corruption, greyscale + colour, phone size;
   edge contrast ≥3:1 measured on captures; boundary visible with
   actor/prop in front, weather on, HUD/touch zones clear.
10. POCO proof: telegraph clarity at 120 FPS render / 60 Hz sim,
    ASTC, thermal soak worst case (6 enemies + 3 telegraphs +
    weather + ult) per vfx-deep FSE budgets (telegraph fill ≤25%
    screen per `Docs/PERFORMANCE-BUDGETS.md:223` — note Caster r6.6
    violates this today, see §4 design flag).
11. Uncoached read test: player states shape meaning + safe spot +
    time-to-impact from shape/pattern/sound with colour removed
    (greyscale) and with sound muted — both must pass.

## 7. Benchmark (≥3 reference games, labelled sources)

- **Final Fantasy XIV** — fixed shape vocabulary (circle/donut/line/
  cone), snapshot at marker disappearance, position = model centre.
  Lesson: one shape = one meaning game-wide, lock moment is explicit;
  centre-test semantics are a *choice* that must match the marker.
  Source: community wiki (not developer) —
  https://ffxiv.consolegameswiki.com/wiki/Ring_AoE
- **Diablo IV** — developer source: Lead VFX Artist Daniel Briggs,
  Quarterly Update Dec 2021 (via Icy Veins repost): monster telegraphs
  must read in all areas/lighting; animated target areas ("payloads")
  line up with damage application. Lesson: telegraph = payload
  geometry, readability checked per environment/lighting, exactly
  Eclipsia's dirt-contrast failure mode.
  https://www.icy-veins.com/forums/topic/63196-diablo-4-quarterly-update-december-2021-skill-ranks-affixes-legendary-affix-transfers-paragon-talents-visual-effects/
- **Into the Breach** — developer interview (Justin Ma, Game Developer
  2018): telegraphed enemy attacks as core mechanic so failure feels
  like the player's fault; clear rulesets over randomness. Lesson:
  fairness contract is the product — drawn≠strike breaks attribution
  of every death. Turn-based, so timing lessons don't transfer;
  geometry-truth lessons do.
  https://www.gamedeveloper.com/game-platforms/road-to-the-igf-subset-games-i-into-the-breach-i-
- **Hades** (supporting, secondary sources): readability tuned
  iteratively in Early Access (clarity patches, colour separation);
  reserved danger colour discipline. Lesson: budget iteration +
  capture-based QC, don't expect first pass to read.
  https://www.gamedeveloper.com/design/supergiant-s-fourth-outing-i-hades-i-introduces-a-more-mature-organized-dev-process

## 8. Ticket split suggestion

A2a geometry core (`TelegraphVolume` + delegation + headless tests,
no visual change) → A2b mesh view + bootstrap swap + tier/edge
sorting → A2c Signature presentation + one authored Signature attack
→ A2d ranged-volume re-author (design decision) → independent QC
(§6.9–11). A2a/A2b are disjoint-file parallelisable after A2a API
freezes; A2b is the player-visible fix. Rollback: revert bootstrap
swap (views are pooled presentation, no save/combat state).
