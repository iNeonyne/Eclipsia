# Q-5 VFX candidate (2026-12-27) — NOT final, independent QC owed

Maker/integrator pass fixing the V-01…V-04 FAIL sets from
`your_files/q5-vfx-20261227/Q5-VFX-AUDIT.md`. Candidate only:
independent QC (greyscale naming, hitbox overlay drawn=true,
crowd/phone-size captures), in-engine playtest and POCO device
proof (120 FPS thermal soak, telegraph overlap) are NOT RUN and
gate any final promotion. Old VFX packs untouched (deletion only
after replacement is proven). No screenshots sent to Neonyne.

## What changed
- Sheets (generator `Tools/make_q5_vfx.py`, seed 20261227, hard
  alpha, 256 PPU, ≤3072 px wide) in `Assets/Resources/Production/VFX/`:
  `VFX_Q5DawnbrandArc` (one directional arc, Elyra-origin pivot
  x=0.18), `VFX_Q5DualBladeRibbons` (diag-down / diag-up mirror /
  rising cross / twin open arcs), `VFX_Q5HitSpark` (directional
  burst / crit cross-star+broken arcs / block fan / inward red
  hurt shards, no rings), `VFX_Q5HealRing` (row0 broken rune ring
  ground + row1 mint motes/shard split), `VFX_Q5SanctuaryCleanse`
  (row0 irregular pool→dull fragments + row1 thin gold edge),
  `VFX_Q5BossImpact` (irregular corruption mass + tendril residue;
  telegraph stays mesh `TelegraphView`, drawn=true, tick-driven),
  `VFX_Q5DashTrail` (white shard stamps), `VFX_Q5Ambient`
  (dust/leaves/ash), `VFX_Q5Staging` (shadow blob, dissolve,
  shrine unlock, level-up orbit, dotted safe boundary, status aura).
- Registry `Assets/Gameplay/Vfx/VfxRegistry.cs`: 24 rows adopting
  the proposed registry + missing V-04 rows; validated colour law
  (white crystal, gold Radiance, mint heal only, red danger only,
  purple corruption only), anticipation floors (≥500 ms normal /
  ≥700 ms boss), peak frame = damage tick, sorting bands
  (shadow 0 < ground/ambient/dash 1 < actor body 2 < actor VFX 3
  < telegraph edge 4 < contact 5 < HUD), pools, particle/FSE caps
  (worst case ≤300 normal), reduced variant per row.
- Player `Assets/Presentation/Vfx/VfxFlipbookPlayer.cs`: pooled,
  prewarmable, 60 Hz sim-tick sampled, split-band second renderer,
  directional rotation, reduced flash/motion (peak skipped,
  luminance cap 0.72, ambient suppressed, rotation stopped;
  telegraph boundary/lock never reduced, mesh row refused).
  Integrator still must call `Play(id, ground, band, facing)` from
  combat events — GreyboxBootstrap legacy path untouched here.

## Maker evidence (not QC)
- `python3 Tools/validate_q5_vfx.py` PASS: alpha {0,255}, 0 empty
  frames, margins >0, red only hurt row, purple only corruption,
  measured peak = claimed peak every one-shot row, combo-row
  silhouette diff 87–96% pairwise.
- `bash Tools/run_self_tests.sh VfxRegistrySelfTests` PASS; all
  assemblies compile (Core/Data/Ink/Gameplay/Presentation/Editor/
  Tests/PlayMode). Full suite NOT RUN in this pass.
- Device: NOT RUN. Playtest: NOT RUN. Independent QC: separate.
