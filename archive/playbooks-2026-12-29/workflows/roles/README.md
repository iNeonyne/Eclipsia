# Team Roles — Eclipsia

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: role index + coverage matrix (ownership, not companion claims); coverage matrix below assigns every topic 61–144 an accountable role; topic files own their numbers. Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.

16 role workflow references (researched 2026-12-27; roles 07→06 and
15→14 merged and stubs deleted 2026-12-28). Each: purpose, responsibilities, inputs/outputs, workflow, checklist, handoffs, QC gates PASS/FAIL/NOT RUN, anti-patterns, Eclipsia specifics, sources.

1. [Coordinator/Producer](01-coordinator-producer.md)
2. [Design/Roadmap](02-design-roadmap.md)
3. [Level/Town Design](03-level-town-design.md)
4. [Gameplay/Combat](04-gameplay-combat.md)
5. [Character Art](05-character-art.md)
6. [Prop/Environment Art](06-prop-environment-art.md)
8. [Rig/Animation](08-rig-animation.md)
9. [UI/UX](09-ui-ux.md)
10. [Audio](10-audio.md)
11. [Test/QC](11-test-qc.md)
12. [Performance/Release](12-performance-release.md)
13. [Docs/Continuity](13-docs-continuity.md)
14. [Team Making](14-team-making.md)
16. [Agents Game Making](16-agents-game-making.md)
17. [Playbook Scout](17-playbook-scout.md) — researches missing/useful Playbooks, gap backlog, library hygiene (added 2026-12-27)
18. [Balance Designer](18-balance-designer.md) — whole-game balance coherence: curves/bands, form/skill viability, encounter budgets, degenerate-loop audit, canonical tables/simulation/telemetry, tuning gates B1–B7; Lead B accountable, Lead E QC dotted line (added 2026-12-27)

Rules: Neonyne director gates identity/canon/publish/spend/listening/device. Makers never self-QC code/proof (independent code QC, role 11). No independent art-QC gate: art candidate → topic 126 + `../skills/art-review/` packet (role 05) → Neonyne look verdict, which decides art and is final (direction approval ≠ final production; strictly-final art 0, CURRENT). MC-ready Elyra identity = topics 30/31 headers, contract 121, cleanup 120, sheet 127. One digest. Precedence: `../../studio/OPERATING-CONTRACT.md` §1. The 2026-12-28 HD-2D lock (header above) supersedes former pure-2D / Android+desktop / fully-3D-cast text. Role files: 16 active roles (07 merged into 06, 15 merged into 14;
stubs deleted 2026-12-28) — narrative, HD-2D cast, VFX, pipeline and accessibility coverage is mapped onto existing roles below; no new role files. Counts reconciled/recounted 2026-12-29: 146 topics, 16 roles, 28 tool files, 160 finder routes, 8 skill packs.

## Ownership matrix — roles × coverage topics 61–144

Topics 01–60: accountable role = the ROUTER.md Role column for that
topic's route (every topic is routed; verified cycle 5) plus the role
purpose above — this matrix only extends coverage to 61–144, it does
not replace ROUTER accountability for 01–60.

Roles own RACI/handoffs; topics own rules/numbers (BOUNDARIES).
Coverage ownership (accountable role per subject; topic files own
numbers): writer/narrative → role 02 (13 continuity, 09 surfaces);
HD-2D cast incl. 121 contract → roles 05/08 (accountable); texture/material → role 06 (ex-07 merged);
VFX/tech-art → role 06 (04 timing, 08 markers); pipeline/tools →
role 12 (01 delivery, 11 QC, 16 topology); accessibility → role 09
(in scope); RACI/capacity single truth → role 14 (ex-15 merged;
01/16 point there). No new role files; 07/15 stubs deleted 2026-12-28.

| Role | Owns (RACI) | Coverage topics 61–144 |
|---|---|---|
| [01](01-coordinator-producer.md) | delivery/gates/digest | 62, 66, 68, 74, 83, 84, 94, 104, 112, 114, 125, 132, 136, 137 (delivery, pipeline, gates, chapter estimation/ETA, two-Muse integrator/claim board) |
| [02](02-design-roadmap.md) | design/roadmap + writer/narrative | 62–66, 68, 73, 75, 79, 81, 88, 89, 94, 98 (narrative structure + systems design) |
| [03](03-level-town-design.md) | level/town layout | 69, 72, 73, 75, 79, 80, 85, 87, 89–91, 95, 97, 99, 102, 107, 111, 133, 134 |
| [04](04-gameplay-combat.md) | gameplay/combat code (VFX construction: 06) | 61, 70, 73, 75–78, 85, 87, 90, 92, 93, 95–101, 103, 106, 110, 115–119 (incl. VFX-facing 70/100/106) |
| [05](05-character-art.md) | HD-2D character art/portraits | 61, 63, 67, 70, 73, 86, 110, 120, **121**, 122, 123, 126, 127, 128, 131, 133, 135 (HD-2D cast, portraits, sprite cleanup; accountable for 121 with 08; 122 portrait/expression, 123 weapon/shard layer, 126 art-agent review, 127 sprite-sheet/Pixelorama, 128 HD-2D fit proof, 131 image ledger, 133 routing, 135 motion ledger) |
| [06](06-prop-environment-art.md) | prop/environment + texture/material (ex-07) + VFX/tech-art | 69, 72, 73, 79, 80, 86, 89–91, 95, 97, 99, 102, 108 (isometric 3D town) |
| [08](08-rig-animation.md) | sprite animation/directions + rig where required | 61, 67, 70, 86, 100, 106, 110, 120, **121**, 130, 135, 144 (HD-2D sprite directions/animation; accountable for 121 with 05; 144 3D character rigs/bones) |
| [09](09-ui-ux.md) | UI/UX + accessibility owner | 64, 67, 71, 77, 78, 80–83, 88, 92, 94, 96, 98, 105–107 |
| [10](10-audio.md) | audio | 64, 67, 72, 73, 78, 79, 87, 89, 92, 95, 99, 102, 105, 106, 108, 109 |
| [11](11-test-qc.md) | test / independent code QC | 66, 68, 70, 84, 92, 98, 103, 104, 110, 112, 114, 119, 120, 130, 137 (independent code QC incl. cross-Muse, QC Muse ≠ maker Muse; no art-QC gate) |
| [12](12-performance-release.md) | performance/release + pipeline/tools | 68, 69, 72, 83, 84, 86, 87, 91, 100, 102, 103, 109, 111–115, 117, 118, 124 (incl. 124 total-size budget) |
| [13](13-docs-continuity.md) | docs/canon continuity | 62–66, 68, 73, 74, 81, 94, 98, 107, 108, 114, 129, 131, 132, 136, 137 (narrative canon/continuity, handoffs/freshness, cross-Muse handoff pipeline) |
| [14](14-team-making.md) | team making+leading, single RACI/capacity truth | 62, 66, 68, 74, 84, 88, 98, 104, 112, 114 |
| [16](16-agents-game-making.md) | agent orchestration/pipeline | 66, 68, 70, 74, 84, 104, 112, 114–121, 137 (agent pipeline incl. sprite cleanup/contract routing, two-Muse lane split) |
| [17](17-playbook-scout.md) | playbook gaps/index hygiene | 61–144 (whole range for gap/overlap audit; esp. 67, 69–74, 84, 112, 114, 120, 121, 129–144) |
| [18](18-balance-designer.md) | balance coherence | 61, 70, 71, 73, 75, 76, 78, 80–82, 87, 88, 90, 92, 93, 95, 96, 98, 100, 101, 103, 106, 110 |
