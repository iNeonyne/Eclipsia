# 100 — Projectiles & Area Attacks

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: this file owns projectile/area-attack mechanics (07 telegraph law, 60 collision, 15 VFX, 77 targeting). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 100 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Every ranged/area threat is one of four authored
types — straight, lobbed, lingering zone, expanding ring — each
with a readable tell before it can hurt. No homing in Ch1.

## 1. Rules
- Telegraph law owned by 07 (floor/caps/RED — pointer, do not
  restate); here: ground decal/shape shows final footprint before
  activation, never smaller than the real hit area.
- One shared pooled projectile system (15/40): speed, radius,
  lifetime, pierce count in data (56); no per-enemy bespoke code.
- Collision: swept or step-capped so fast shots cannot tunnel
  through Elyra/walls (60); blocked by terrain height, not
  invisible walls; dash i-frames answer every type (07/25).
- Friendly fire off by default; enemy zones hurt enemies only
  where authored as a tactic, never by accident.
- Colour law (PB-D4/PB-D5): telegraph footprint/fill is RED
  shape+colour, never purple fill — purple is corruption identity
  inside an activated zone only; white only Elyra/sanctuary;
  blue/navy allowed elsewhere, never as the danger cue. Shape+motion
  carry meaning, colour alone never does (PB-D11).
- Caps per screen [Proposal]: <=24 live projectiles, <=4 zones;
  oldest cosmetic trail dies first, gameplay shapes never culled.

## 2. Chapter 1 slice
Exactly 2 Ch1 types: Remnant straight shot + 1 lingering corruption
zone (ford pocket); 0 lobbed/ring/homing. Both dashable, taught before combined.

## 3. Ticket checklist
Type schema + pool · tell/footprint audit · tunnelling test ·
caps test · dash-answer test · colour/shape read capture.

## 4. Gates (NOT RUN)
Owner: 100 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
PJ1 tells meet 07 floor, footprint ≥ hit area (log/capture) · PJ2 0 tunnelling in swept-collision test · PJ3 ≤24 projectiles/≤4 zones in log · PJ4 dash (buffer PB-D8) answers both Ch1 types · PJ5 shape read at phone size, colour removed · PJ6 worst-view within 52 budget.
