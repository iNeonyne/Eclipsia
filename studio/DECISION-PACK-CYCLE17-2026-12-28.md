# Decision pack — cycle 17 (2026-12-28, for Neonyne; synced cycle 17)

> State: **Chapter 1 NOT READY, Gate 1A 0/2, strictly-final art 0,
> D27 no hard RAM cap (~512 MiB sprite guide, 914.23 over guide WARN,
> audit 12/15 hard + guide 3/5, G6 NOT PASS), QC15 FAIL → idlefix
> maker, device/listening/playtest/look NOT RUN.** Supersedes
> `DECISION-PACK-CYCLE15-2026-12-28.md`. Evidence
> `studio/evidence/*-cycle16/`, `qc-cycle15/`. Nothing
> integrated/pushed by this pack.

## 1. Elyra look verdict (D3/D25/D26) — cycle16 candidates
Colour candidate (`elyra-final-cycle16/colour/`): crimson eyes,
purple desaturated, scarf shortened, black lift/rim, gold legs
bronzed, spine = continuous **9-segment channel** — approve vs D25
8-orb spine? Layers candidate (`.../layers/`): registration fixed,
`--elyra-final` PASS no WARNs, heuristic not hand-authored.
Colour↔layers are **separate, not merged** — approve direction for
merge/re-split + hand-authoring pass / revise (name frames) /
reject. Also: idlefix set (tear fixed, off-palette remap owed),
8-dir **derived** idle/walk (accept for slice or require authored
turnaround), portraits (scarf oversized, halo thick + gold choker
not in D25, two faces), Dual daggers glow g0/g1/g2. Standing
artist FAILs: walk hand-final, idle transform-derived, previous
detailed candidate FAIL by 2 reviews — do not use. Sword/Scythe
paused, later unless you unpause.

## 2. Residency adoption (D27/D8/D13) — go + scope
Dry-run PASS, recommended cast+Elyra-body only (46 groups, 88 PNG
+ 46 .tres, `residency-adopt-cycle16/`). Decide: (a) adopt go/no;
(b) baked-shard fallback retire (exclude final) vs keep (planner
gids + dedupe owed); (c) audit semantics — credit lossless S2
163.47 within ~512 guide once adopted+flag-on+frozen (recommended)
vs ASTC allowlist shortcut (not recommended). ASTC4 still pending
headroom/device/look; no `.import` flipped without your go.
Static worst stays over guide even adopted (731.23 projected) —
guide is WARN debt, not a FAIL gate (D27).

## 3. Border ruling (G2/G10) + vista — RESOLVED D28 (cycle18)
**Neonyne ruled: no borders, open soft gating** (LEDGER D28).
`GAP-BRIDGE-PLAIN`/`GAP-VISTA-FALLBACK` removed as G2/G10 border
FAIL legs; vista fallback reclassified G3 collision debt.
Streaming proximity-only (non-dormant eligible, no story-flag
load gate). Evidence `evidence/gate-softgate-cycle18/`. G2/G10
stay NOT PASS on human/open-scale legs. Original question:
`GAP-BRIDGE-PLAIN`: walkable 1100×1100 m plain, no diegetic Ch1
border, sealed gates walk-around-able. `GAP-VISTA-FALLBACK`:
large invisible-wall volume east of town.

## 4. Cast gaps — Millow/Ford identity + validator waiver
Enemy candidate fill 448 frames, **validator FAIL inherited** all
4 sets (semi-transparent/feet/edge/death-fade; no new class) —
waive inherited classes, fix art, or hold integration.
Millow Repairer / Travelling Trader: spec only, no art invented —
identity look/canon go needed before authoring.

## 5. EF9/D14 look, palette
EF9 cycle16 capture PASS 56/56 + D25 true-scale composite
(labelled; in-engine still pre-D25 crystals=12), look NOT RUN.
Blue banners/UI keep / extend D14 ink / mix is your call (D21 blue
allowed). Palette rides item 1.

## 6. Push / device (unchanged gates)
`bcce1f9` + cycles since: no push without execution-risk
go-ahead; assets/APK never without separate go. 12 GB-class device
session still needed for install/FPS/thermal/touch/listening/
ASTC A/B (D27: target that class first, leave headroom).

Resolved — do not re-ask: ear units none (D22), purple scarf kept
(D25), crystals 0 idle (D24), Dual weapon form (D26), D27 budget
guide/no hard cap.
