# Team Roles — Eclipsia

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, ../120).
> QC: independent code QC; no independent art-QC gate — Neonyne's
> look verdict decides art. Draw tiers are single-source in
> [../BOUNDARIES.md](../BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this
> role file. Roles own RACI/handoffs; topics own rules/numbers — a
> number here that differs from its topic is wrong by definition.
> Older numbers, directions and snapshots below are
> superseded/historical where they conflict with this header.
> NOT RUN gates: owner is this role; unblock = named evidence
> (in-engine capture / device run / Neonyne verdict as stated).

18 role workflow references, researched 2026-12-27. Each: purpose, responsibilities, inputs/outputs, workflow, checklist, handoffs, QC gates PASS/FAIL/NOT RUN, anti-patterns, Eclipsia specifics, sources.

1. [Coordinator/Producer](01-coordinator-producer.md)
2. [Design/Roadmap](02-design-roadmap.md)
3. [Level/Town Design](03-level-town-design.md)
4. [Gameplay/Combat](04-gameplay-combat.md)
5. [Character Art](05-character-art.md)
6. [Prop/Environment Art](06-prop-environment-art.md)
7. [Texture/Material](07-texture-material.md)
8. [Rig/Animation](08-rig-animation.md)
9. [UI/UX](09-ui-ux.md)
10. [Audio](10-audio.md)
11. [Test/QC](11-test-qc.md)
12. [Performance/Release](12-performance-release.md)
13. [Docs/Continuity](13-docs-continuity.md)
14. [Team Making](14-team-making.md)
15. [Team Leading](15-team-leading.md)
16. [Agents Game Making](16-agents-game-making.md)
17. [Playbook Scout](17-playbook-scout.md) — researches missing/useful Playbooks, gap backlog, library hygiene (added 2026-12-27)
18. [Balance Designer](18-balance-designer.md) — whole-game balance coherence: curves/bands, form/skill viability, encounter budgets, degenerate-loop audit, canonical tables/simulation/telemetry, tuning gates B1–B7; Lead B accountable, Lead E QC dotted line (added 2026-12-27)

Rules: Neonyne director gates identity/canon/publish/spend/listening/device. Makers never self-QC code (independent code QC). No independent art-QC gate (maker conformance + Neonyne look verdict decides art). One digest. Latest Neonyne direction > canon > BOUNDARIES owner Playbook > role file. The 2026-12-28 HD-2D lock (header above) supersedes former pure-2D / Android+desktop / fully-3D-cast text. Role count stays **18** — narrative, HD-2D cast, VFX and pipeline coverage is mapped onto existing roles below; no new role files. Index/router/count sync is integrator-owned.

## Ownership matrix — roles × companion topics 61–120

Roles own RACI/handoffs; topics own rules/numbers (BOUNDARIES).
Coverage note: narrative → roles 02/13 (+09/10 surfaces); HD-2D cast
→ roles 05/08 (+06/07 town/materials, 120 cleanup); VFX → role 04
(70/100/106) with 08 animation; pipeline → roles 01/11/12/16
(68/84/112/114/119/120). No new roles invented; count stays 18.

| Role | Owns (RACI) | Companion topics 61–120 |
|---|---|---|
| [01](01-coordinator-producer.md) | delivery/gates/digest | 62, 66, 68, 74, 83, 84, 94, 104, 112, 114 (delivery, pipeline, gates) |
| [02](02-design-roadmap.md) | design + narrative structure | 62–66, 68, 73, 75, 79, 81, 88, 89, 94, 98 (narrative structure + systems design) |
| [03](03-level-town-design.md) | level/town layout | 69, 72, 73, 75, 79, 80, 85, 87, 89–91, 95, 97, 99, 102, 107, 111 |
| [04](04-gameplay-combat.md) | gameplay/combat code + VFX-facing systems | 61, 70, 73, 75–78, 85, 87, 90, 92, 93, 95–101, 103, 106, 110, 115–119 (incl. VFX-facing 70/100/106) |
| [05](05-character-art.md) | HD-2D character art/portraits | 61, 63, 67, 70, 73, 86, 110, 120 (HD-2D cast, portraits, sprite cleanup) |
| [06](06-prop-environment-art.md) | prop/environment art, 3D town | 69, 72, 73, 79, 80, 86, 89–91, 95, 97, 99, 102, 108 (isometric 3D town) |
| [07](07-texture-material.md) | texture/material, 128 px/m | 69, 73, 79, 91, 99, 102, 120 (128 px/m town materials; sprite palette discipline) |
| [08](08-rig-animation.md) | sprite animation/directions + rig where required | 61, 67, 70, 86, 100, 106, 110, 120 (HD-2D sprite directions/animation; 3D rig only where a topic owner requires it) |
| [09](09-ui-ux.md) | UI/UX | 64, 67, 71, 77, 78, 80–83, 88, 92, 94, 96, 98, 105–107 |
| [10](10-audio.md) | audio | 64, 67, 72, 73, 78, 79, 87, 89, 92, 95, 99, 102, 105, 106, 108, 109 |
| [11](11-test-qc.md) | test / independent code QC | 66, 68, 70, 84, 92, 98, 103, 104, 110, 112, 114, 119, 120 (independent code QC; no art-QC gate) |
| [12](12-performance-release.md) | performance/release | 68, 69, 72, 83, 84, 86, 87, 91, 100, 102, 103, 109, 111–115, 117, 118 |
| [13](13-docs-continuity.md) | docs/canon continuity | 62–66, 68, 73, 74, 81, 94, 98, 107, 108, 114 (narrative canon/continuity) |
| [14](14-team-making.md) | team structure/RACI | 62, 66, 68, 74, 84, 88, 98, 104, 112, 114 |
| [15](15-team-leading.md) | team leading/reviews | 62, 66, 68, 74, 84, 98, 104, 112 |
| [16](16-agents-game-making.md) | agent orchestration/pipeline | 66, 68, 70, 74, 84, 104, 112, 114–120 (agent pipeline incl. sprite cleanup) |
| [17](17-playbook-scout.md) | playbook gaps/index hygiene | 61–120 (whole range for gap/overlap audit; esp. 67, 69–74, 84, 112, 114, 120) |
| [18](18-balance-designer.md) | balance coherence | 61, 70, 71, 73, 75, 76, 78, 80–82, 87, 88, 90, 92, 93, 95, 96, 98, 100, 101, 103, 106, 110 |
