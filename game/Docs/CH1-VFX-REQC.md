# Eclipsia Chapter 1 — VFX re-QC + candidate fix (2026-12-26)

Scope: Dawnbrand arcs, dual-blade ribbons, sanctuary heal ring, enemy
telegraphs, boss sweep/slam. Maker pass — **candidate only, not final**
(independent QC + in-engine playtest + POCO VFX perf/telegraph proof
owed; Gate 1A not passed). Rubric: `vfx-deep-merge.md` +
`design-specs.md` VFX + prior `ruinlight-design/chapter1-assets/QC-VFX.md`
(all sets FAIL final). Colour language: white crystal, gold Radiance/
sanctuary edge, red = telegraph/danger only, purple = corruption only.

## Worst failures found on disk (measured, PIL)

The five on-disk sheets had **diverged from the checked-in recipe**
(`Assets/Presentation/Production/VFX/make_vfx.py`) and from
`ch1-vfx.json` validation claims:

| Effect | Failure (before) |
|---|---|
| Dual-blade slash | **Row 1 (reverse arc) entirely empty, 6/6 frames** — every 2nd basic hit (`_slashRow` cycles 0–3) showed no ribbon. Rows 0/2/3 touched cell left/right edges (margin 0, clipped). |
| Dawnbrand arc | Single top crescent only (not two crossing arcs), peak frame touched right cell edge (bbox x→160, clipped), white core invisible on white (hairline plum/gold only). |
| Enemy telegraph | Lock column bbox expanded outside cone/lane/targeted shapes (ticks outside true boundary = drawn ≠ true); targeted marker was a white cross, not iso diamond. |
| Boss sweep/slam | Impact = sparse purple grape clusters with transparent holes inside the shape (sweep peak 2,325 opaque px vs 6,449 lock); plus code pivot `(0.5,0.46)` vs JSON/geometry centre `(0.5,0.5)` shifting drawn vs true ≈0.08 u. Sheet also **not wired** in game (boss uses enemy telegraph rows) — wiring owed, see below. |
| Sanctuary heal | Dashed gold ring + grey diamonds, no motes/columns; near-static. Sheet **not wired** in game (no `PlayVfx("heal")`) — wiring owed. |
| All five | 48 PPU legacy tier. 256 PPU re-author is ART-256-PORT batch 5 (last) and is **not** done here; never blindly upscale. This pass restores correct candidate art at the wired tier only. |

## Fixes applied (candidate)

Regenerated the five sheets from `make_vfx.py` (Presentation source +
Resources runtime copies, byte-identical), with recipe changes:
Dawnbrand second arc complete at peak frame 3 (was truncated stub,
QC#2 V-01.4); boss impact = irregular black-violet corruption mass
with magenta boundary only (no radial spokes/web, no grapes,
QC#2 V-02.3); heal central shard 21→14 px (QC#2 V-03.3).
`ProductionArt.cs` boss pivot 0.46→0.5. `ch1-vfx.json` validation +
status updated for the five effects. No level/cast/validator/audio/
dialogue files touched; no APK/publish/GitHub/delete.

## Measured after

- Empty frames: **0** in all five sheets (dual row 1 peak 1,979 opaque px).
- Min frame margin: dawnbrand 10, dual 9, telegraph 2, boss 5, heal 5 px.
- Drawn == true: inverse-projecting every alpha>0 px of telegraph
  (38,812 px) and boss (143,320 px) sheets through IsoMath ground
  space: **0 px outside** declared circle/cone/lane/ring/targeted/
  sweep/slam shapes (1 ground-px tolerance).
- Palette: dawnbrand/dual/heal 0 red / 0 purple px (white+gold+plum
  only, 6–7 colours); telegraph red only (3 colours, 0 purple);
  boss red telegraph cols 0–4, purple corruption impact cols 5–7
  (0 white/gold), impact fills the full true shape
  (sweep 6,614 px, slam 11,301 px = lock-frame coverage).
- Heal motion: adjacent-frame diffs 1,904–2,116 px (rising motes,
  pulsing rings, bobbing shards); loop, 10 fps.
- Particles (registry, flipbooks carry shape): dawnbrand 18, dual 8,
  heal 14, telegraph 0, boss 20; worst-case simultaneous sum of the
  five = **80 ≤ 300 normal cap** (≤100/emitter). No ParticleSystem
  exists yet — these are admission budgets, POCO proof owed.
- Contact sheet (white + dark): `Docs/ch1-vfx-reqc-contact.png`.
- Real Unity capture (telegraph lock + finisher slash staged at
  Elyra): `Docs/ch1-vfx-reqc-unity.png`.

## Still owed before any final claim

1. Independent QC (maker ≠ checker): consistency, rubric, in-engine
   playtest at phone size, 3-telegraph + player-VFX overlap shot.
2. Wire boss sweep/slam sheet (cols 0–4 stretched to boss timing,
   impact cols 5–7 on strike) and heal loop at sanctuary — currently
   boss reuses enemy telegraph rows and heal never plays. (Bootstrap
   ownership/integrator ticket; not done here to avoid parallel-file
   collision.)
3. 256 PPU native re-author (ART-256-PORT batch 5) + loader PPU flip.
4. POCO thermal/FPS + telegraph readability proof; reduced-flash check.
5. Ribbon scale vs Elyra in motion (finisher cell 2.67 u reads large
   in the Unity capture) — confirm in playtest, shrink cell/scale if needed.
6. Direction variants: arcs authored screen-east reference only;
   other facings must be parametric re-authors, never bitmap rotation.
