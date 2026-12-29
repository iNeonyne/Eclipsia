# 100 — Projectiles & Area Attacks

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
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
  inside an activated zone only; white only sanctuary/Elyra/
  Dual dagger crystal (PB-D5);
  blue/navy allowed elsewhere, never as the danger cue. Shape+motion
  carry meaning, colour alone never does (PB-D11).
- Caps per screen [Proposal]: <=24 live projectiles, <=4 zones;
  oldest cosmetic trail dies first, gameplay shapes never culled.
  Caps are readability/perf proposals, not a hard RAM cap
  (LEDGER D27 guide semantics).
- No Elyra shard-throw type: the Dual crystal daggers are held
  on a separate combat layer with 0 floating idle crystals, and
  Sword/Scythe area forms stay PAUSED (PB-D2; LEDGER D24–D26) —
  Ch1 projectile/zone types are enemy-authored only (§2).

## 2. Chapter 1 slice
Exactly 2 Ch1 types: Remnant straight shot + 1 lingering corruption
zone (ford pocket); 0 lobbed/ring/homing. Both dashable, taught before combined.

## 3. Ticket checklist
Type schema + pool · tell/footprint audit · tunnelling test ·
caps test · dash-answer test · colour/shape read capture.

## 4. Gates (NOT RUN)
Owner: 100 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
PJ1 tells meet 07 floor, footprint ≥ hit area (log/capture) · PJ2 0 tunnelling in swept-collision test · PJ3 ≤24 projectiles/≤4 zones in log · PJ4 dash (buffer PB-D8) answers both Ch1 types · PJ5 shape read at phone size, colour removed · PJ6 worst-view within 52 budget (LEDGER D27 guide semantics).

## 5. Worked example — the 2 Chapter 1 types [Proposal]

Walk each §2 type through §1; each is taught alone before
the two are ever combined:

| Type | Tell before harm | Answer / system truth |
|---|---|---|
| Remnant straight shot | RED shape+colour tell per 07 (PB-D5); the shot's path reads before it can hurt, shape+motion carry meaning with colour removed (PB-D11) | movement or dash (buffer PB-D8, 25) answers it; swept/step-capped collision (60) means it cannot tunnel through Elyra or walls, and terrain height — not an invisible wall — blocks it |
| Lingering corruption zone (ford pocket) | ground decal shows the final footprint before activation, never smaller than the real hit area; footprint/fill is RED, purple appears only as corruption identity inside the activated zone (PB-D5) | leaving the footprint is always the answer, dash crosses it; enemy zones hurt enemies only where authored as a tactic, never by accident |
| Both on screen (after teaching) | tells stay within the 07 floor/caps; caps hold at ≤24 live projectiles / ≤4 zones [Proposal] | oldest cosmetic trail dies first under pressure; gameplay shapes are never culled to meet the cap (PJ3) |

Pass reading: 0 lobbed, 0 ring, 0 homing in Ch1 — the player
masters straight and lingering reads, and every footprint
promises exactly the area that can hurt.

## 6. Failure modes & recovery

- **Purple telegraph:** footprint/fill uses purple, or blue/navy
  becomes the danger cue → colour-law defect (PB-D4/PB-D5);
  RED shape+colour telegraphs, purple stays corruption identity
  inside an activated zone only.
- **Footprint under-promise:** decal smaller than the real hit
  area, or activation before the 07 tell floor completes →
  PJ1 defect; grow the decal to the truth, never shrink the
  hit area silently to match a pretty decal.
- **Tunnelling:** a fast shot passes through Elyra or a wall
  between steps → PJ2 defect (60); swept or step-capped
  collision from the shared system, no per-enemy bespoke fix.
- **Cap culls gameplay:** exceeding ≤24 projectiles / ≤4 zones
  [Proposal] deletes a live threat shape instead of the oldest
  cosmetic trail → PJ3 defect; trails die first, always.
- **Unanswerable type:** dash (buffer PB-D8) cannot answer a
  Ch1 type, or a homing/lobbed/ring behaviour creeps into Ch1
  untaught → PJ4/§2 defect; cut or re-teach, never raise player
  speed to compensate (PB-D8 owns the numbers).
- **Accidental friendly fire / invisible block:** enemy zones
  hurt enemies where not authored, or shots stop on invisible
  walls instead of terrain height → §1 defect; author the
  tactic explicitly or turn it off.

## 7. Evidence bundle (what unblocks PJ1–PJ6)

Filed together per claim: type schema + pool record showing
speed/radius/lifetime/pierce in data (56) from the one shared
system (15/40); tell/footprint audit log against the 07 floor
with footprint ≥ hit area; swept-collision tunnelling test
with 0 tunnelling; caps log at ≤24 projectiles / ≤4 zones
[Proposal] showing cosmetic trails culled before gameplay
shapes; dash-answer test for both Ch1 types (buffer PB-D8);
phone-size capture with colour removed showing shape read
(PB-D11/PB-D12); and worst-view record within the 52 budget.
Name the build/commit the log and capture came from. Until
that bundle exists for a gate, its verdict stays **NOT RUN**
(§4) — a type schema alone passes nothing.
