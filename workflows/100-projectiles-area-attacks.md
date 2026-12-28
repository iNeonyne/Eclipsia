# 100 — Projectiles & Area Attacks

> Owner (BOUNDARIES): projectile/area-attack mechanics contract.
> 07 combat rules, 25 feel, 60 collision, 15 VFX, 77 targeting.
> Scout gap 2026-12-28: projectile in 20 files, no owner;
> "area of effect" in 0. [Canon] [Proposal]. Closed types only.

## 0. Verdict
[Proposal] Every ranged/area threat is one of four authored
types — straight, lobbed, lingering zone, expanding ring — each
with a readable tell before it can hurt. No homing in Ch1.

## 1. Rules
- Telegraph law [Canon]: >=0.45 s tell, <=3 major telegraphs,
  <=6 enemies; ground decal/shape shows final footprint before
  activation, never smaller than the real hit area.
- One shared pooled projectile system (15/40): speed, radius,
  lifetime, pierce count in data (56); no per-enemy bespoke code.
- Collision: swept or step-capped so fast shots cannot tunnel
  through Elyra/walls (60); blocked by terrain height, not
  invisible walls; dash i-frames answer every type (07/25).
- Friendly fire off by default; enemy zones hurt enemies only
  where authored as a tactic, never by accident.
- Colour law [Canon]: danger red tell, corruption purple zone,
  white only Elyra/sanctuary; shape + motion carry meaning,
  colour alone never does.
- Caps per screen [Proposal]: <=24 live projectiles, <=4 zones;
  oldest cosmetic trail dies first, gameplay shapes never culled.

## 2. Chapter 1 slice
Remnant straight shot + one lingering corruption zone in the
ford pocket; both dashable, both taught before combined.

## 3. Ticket checklist
Type schema + pool · tell/footprint audit · tunnelling test ·
caps test · dash-answer test · colour/shape read capture.

## 4. Gates (NOT RUN)
PJ1 tells >=0.45 s/footprint true · PJ2 no tunnelling ·
PJ3 caps hold · PJ4 dash answers all · PJ5 shape read at phone
size · PJ6 worst-view budget.
