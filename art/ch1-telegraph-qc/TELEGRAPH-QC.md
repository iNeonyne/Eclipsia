# Chapter 1 telegraph / combat-readability QC (independent, 2026-12-27)

Reviewer only — nothing in the project was edited or deleted. Skills read:
`eclipsia_game_dev` (+ design-specs / vfx-deep routing) and
`game_making_workflow`. Snapshot is unfrozen (parallel agents active);
file:line references are as inspected. Composites in this folder are
synthetic measurement aids (sheet frames over ground tiles), **not**
Unity screenshots and not device proof.

## Verdict

**FAIL for final; candidate only.** Timing law and caps are sound, but
the drawn shape does not reliably equal the strike volume — the core
fairness contract. Strictly-final stays 10 HD props; telegraph VFX are
not final. Gate 1A not passed by this evidence.

## Ranked blockers

### P0 — Drawn shape ≠ strike volume (enemies)
`GreyboxBootstrap.cs` (~2193–2227) draws every enemy telegraph as the
same ellipse centred on the enemy, scaled by `PreferredRange + 0.6`,
whatever `Profile.DefaultShape` says. The strike test
(`EnemyActor.cs:177–196`) is shape-specific:
- **Cone** (FrontLine, Shield; 120° arc): ellipse marks danger behind
  and beside the enemy where the strike cannot hit.
- **Line** (Rusher; lateral ≤0.7u, length PreferredRange+1.2): ellipse
  is far wider than the lane and shorter than its tip — false danger
  sideways, false safety at the tip.
- **Ring** (Support/Summoner; inner dead zone 1.2u): ellipse fills the
  safe centre.
- Ranged roles are extreme: Caster reach 6.6u draws a ~1795×898 px
  ellipse at 1080p phone scale (ortho half-height 6.354, ≈85 px/unit),
  covering most of the screen for a circle read centred on the caster.

### P0 — Boss pool ring hole + sweep direction
Boss uses the legacy sheet rows (`GreyboxBootstrap.cs` ~2330–2355):
- **Pool** draws the ring row, but `BossRemnant.Overlaps` is a filled
  circle (radius 1.8u). The ring's empty centre reads safe; it is not.
- **Sweep** draws the cone row with **no rotation** to
  `BossTelegraph.Direction`; the sprite points one fixed way (apex
  left, arc right in sheet space) and is only offset toward the
  direction. Direction read is wrong for most facings.
- Slam circle is the only boss shape that matches its volume.

### P1 — Uniform ~13% overdraw
Sheet frame is 512×256 @256 PPU (2×1u, semi-axes 1.0×0.5u) scaled by
`radius/0.625`, giving drawn semi-axes 1.6r × 0.8r in render space.
A ground circle of radius r projects to √2r × 0.707r under
`IsoMath.GroundToRender`. Drawn is therefore ≈13% larger than true in
both axes, for enemies and boss circle/cone. Conservative (never
false-safe at the edge) but "drawn == true" comments are not accurate.

### P1 — Tier presentation is by radius, not by tier; no Signature read
`EnvVfx256.TelegraphSheetForRadius`: ≤1.4 light, ≥2.2 heavy, else
standard. So Light Swarm (reach 1.8) shows the Standard sheet and
Standard FrontLine (2.2) shows Heavy — salience rank does not rise
with damage tier as `TelegraphRules.SalienceRank` requires. There is
no Signature sheet and no Signature attack authored (boss is
Heavy/Standard only), so the 1.05 s tier is unproven in presentation.

### P2 — Contrast on grass/dirt is hue-carried
Measured (frame 5, tint α≈0.9 composited over ground-tile means):
contrast ratio ≈1.32–1.39 on grass/dirt, 1.85–1.87 on corruption,
3.47–3.55 on marble plaza. Grayscale luminance of fill ≈60–70 vs
grass 91.6 / dirt 53.9 — on dirt the fill is near-isoluminant and the
read is carried by the bright edge ring + checkerboard pattern.
That is acceptable pattern redundancy, but it means the edge must
never be covered: sorting is foot-order+1 (above ground, can sit
under actors/props in front), and no separate above-decorative edge
pass exists as vfx-deep requires.

## What passes

- **Timing floors:** `TelegraphRules.WindupSeconds` light 0.45 /
  standard 0.60 / heavy 0.85 / signature 1.05 s; enemies author
  exactly at floor; boss slam 0.95, sweep 0.85, pools 1.0/1.15.
  Difficulty trims slack only, never below floor (self-tested).
  Committed telegraphs cannot shorten or re-aim; resolve once;
  caps ≤6 enemies, ≤3 telegraphs, Ch.1 attack token 1.
- **Tier density read:** frame coverage light ≈17%, standard ≈33%,
  heavy ≈61% of the 512×256 frame (dither density + ticks), alpha
  hard 1.0 in-sheet, tint α 0.80→1.0, edge pulse 2→6 Hz, lock at
  progress ≥0.85. Inner ring shrinks across 6 frames; footprint
  full-size from tick 0. Phone-size: smallest drawn telegraph
  (Swarm) ≈490×245 px at 1080p — size is not the problem.
- **Not colour alone (partial):** shape/pattern density, shrinking
  inner ring, pose change (attack column while telegraphing),
  per-role telegraph audio + distinct boss cues. Colour-only risk
  remains for tier identity (density helps) and dirt-ground fill.
- **Wall clipping:** drawn reach shortens to cover; pools exempt by
  design. Approximation only (centre-shift), exact strike line may
  differ at corners.

## Evidence files

- `measurements.json` — per-frame coverage/alpha/RGB/luminance, legacy
  rows, ground means.
- `telegraph-over-grounds.png` + `-grayscale.png` + `-half.png` +
  `-phone-1080p-sim.png` — Light/Standard/Heavy frame 5 over
  grass/dirt/marble/corruption (synthetic composite).
- `boss-telegraphs-over-grounds.png` + `-grayscale.png` — legacy
  circle/cone/ring lock frames over grass/dirt.

## Owed before final

1. Shape-true enemy telegraphs (cone/line/ring drawn as authored,
   rotated to direction) and boss pool filled / sweep rotated.
2. Scale correction so drawn == true (or document deliberate margin
   and remove drawn==true claims).
3. Tier-keyed presentation incl. Signature, salience rising with tier.
4. Edge-above-decorative sorting pass; overlap readability at 3
   simultaneous telegraphs in-engine.
5. Real Unity fixed-camera captures + device proof (touch/HUD
   occlusion, ASTC, thermal) — editor composites cannot tick final.
