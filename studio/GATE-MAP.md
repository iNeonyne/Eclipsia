# Gate 1A ↔ P-phase map (recorded 2026-12-28, GATE-MAP-01)

> One vocabulary for "ready". Criteria of record: doc06 §5 (G1A-G 11
> items, G1A-P 7 items). Phases: `03-ROADMAP-P0-P1.md` P0–P6. This map
> was proposed in 03 §1 and is now recorded here + doc06 STATE; it
> passes nothing by itself. A gate passes only when every required
> criterion is PASS on an identified/frozen tree; NOT RUN/BLOCKED on a
> required item = not passed. Verdicts below: GATE1A audit 2026-12-28.

## Why P1≠G1A-G and P2≠G1A-P (the old shorthand was wrong)
P1 exit proves a greybox street loop; G1A-G additionally requires the
full Chapter 1 fresh-save playthrough, open-West proof (Q-8), APK
packaging, touch layout, placeholder inventory, Q-9/Q-14. P2 exit
proves a near-final slice + unit costs; G1A-P additionally requires
placeholder-zero production build, device proof (§9), listening, and
Neonyne's POCO playtest verdict. So phases *feed* gates; gate verdicts
are taken at P4 (G) and P6 (P), not at P1/P2.

| Phase | State 2026-12-28 | Feeds | Gate verdict taken |
|---|---|---|---|
| P0 Re-baseline | done (audit/locks; renderer G0 device leg NOT RUN) | G6, P5 (budgets) | — |
| P1 3D prototype | skeleton built, **exit gate NOT passed** (fresh touch + Android smoke NOT RUN) | G3, G4, G8 | — |
| P2 Vertical slice | **partial** (no fresh finish/device perf/unit costs) | G1–G4, P1, P3 | — |
| P3 Ch1 production | partial candidate content (town/models/code integrated; Elyra not integrated) | G1, G2, G9–G11, P1 | — |
| P4 Ch1 alpha | not started | all G1A-G | **G1A-G verdict** (0/11 PASS today) |
| P5 Ch1 beta | not started | P1, P3, P5 | — |
| P6 Device proof/RC | not started | P2, P4–P7 | **G1A-P verdict** (0/7 PASS today) |

## Criterion map (doc06 §5 → phase → verdict)
| ID | Criterion (short) | Phase | Verdict |
|---|---|---|---|
| G1 | Fresh-save playthrough wake→boss→meal, any-order West | P4 | NOT RUN |
| G2 | Open-region proof, marker-off, POI p90 ≤45 s | P3–P4 (Q-8) | NOT RUN |
| G3 | Collision/camera walk-test every prop | P1→P4 | NOT RUN |
| G4 | Combat scope/telegraphs/ult floor/buffer | P1–P2 | FAIL (3 forms vs CF-1 Dual-only unreconciled; phone readability NOT RUN) |
| G5 | Save/sanctuary suite §8 | P3–P4 | NOT RUN |
| G6 | Truth ladder, FPS-equivalence, Q-1 green frozen | P0→P4 | FAIL (Q-1 RED, no frozen rerun) |
| G7 | APK packaging BUILT + install/smoke | P1 smoke → P4 | NOT RUN |
| G8 | Touch layout/safe area/mirror | P1→P4 | NOT RUN |
| G9 | Placeholder inventory + uncoached diary | P3–P4 | NOT RUN |
| G10 | Q-8 West-opening exit | P3–P4 | NOT RUN |
| G11 | Q-14 corpus seeded + Q-9 Signature readable | P3–P4 | FAIL (stale pins; unmeasured) |
| P1* | Placeholder zero, shipped sets listed | P5 | FAIL (all candidate, final 0) |
| P2* | Production audio listened (POCO) | P6 | NOT RUN (Neonyne gate) |
| P3* | Readability one cast family, phone size | P2→P5 | NOT RUN |
| P4* | Device proof §9 (thermal/FPS/streaming/touch) | P6 | NOT RUN |
| P5* | Q-9 final, Q-10/11/12/14 device legs | P5–P6 | NOT RUN |
| P6* | Q-13 lower-tier or claim downgraded | P6 | BLOCKED (claim = POCO-class-only) |
| P7* | Neonyne POCO playtest verdict | P6 | NOT RUN (Neonyne gate) |

*P1*–P7* here are G1A-P items, not phases — always write G1A-P item N
in reports to avoid the collision. Chapter 1 is ready only after
G1A-P passes (= P6 + playthrough + device proof + Neonyne verdict);
C2 production waits for that. Open scope decision blocking G4: CF-1
Dual-Blades-only slice vs 3 forms integrated — see LEDGER §2.

## Environment-fit gates EF1–EF9 → phase → Gate 1A (added 2026-12-28)

Owner: Playbook 04 §"Making the 3D environment fit the detailed 2D
cast" (256×384 Elyra vs 128 px/m town proposal). All EF gates are
**NOT RUN proposals** — no style/density lock, and none of them passes
or upgrades any G1A item by itself. EF9 is the only EF verdict gate;
EF1–EF8 are its measured inputs. Desktop/Xvfb A/B can rank variants
but cannot pass EF9: its device leg is P6 and its look leg is
Neonyne's verdict. Sprite lighting maps (04 SL1–SL8, also NOT RUN)
are an EF7/EF8 implementation dependency, not a separate gate here.

| ID | Criterion (short, 04 owns numbers) | Phase | Feeds G1A | Verdict |
|---|---|---|---|---|
| EF1 | Town density 128 px/m, cast:env ratio 1.25–1.75:1 cap 2:1 | P2 A/B → P3 repaint | G1A-P item 3 (readability), item 1 (placeholder-zero repaint scope) | NOT RUN |
| EF2 | Detail hierarchy: Elyra edge/cluster vs quiet town | P2 → P3 | G1A-P item 3 | NOT RUN |
| EF3 | Value band: town mid-L*, perimeter ΔL*, greyscale read | P2 → P3 | G1A-P item 3; G1A-G item 11 (Signature readable, input only) | NOT RUN |
| EF4 | Saturation ceiling, reserved red/purple budget | P2 → P3 | G1A-P item 3 | NOT RUN |
| EF5 | Edge language: Elyra selout vs un-outlined town | P2 → P3 | G1A-P item 3 | NOT RUN |
| EF6 | H-ratio scale: doors/props derived from locked H | P2 lock → P3 rescale | G1A-P item 3; G1A-G item 3 (collision walk-test re-run after rescale) | NOT RUN |
| EF7 | Grounding: contact ellipse + alpha-scissor cast shadow | P2 (01/24 mechanics) | G1A-P item 3 | NOT RUN |
| EF8 | Shared light: clamped response, floor, per-map presets | P2 (01/24 + SL1–SL8) | G1A-P item 3 | NOT RUN |
| EF9 | A/B proof: locate/silhouette/blind belongs-vs-pasted + POCO FPS/thermal | P2 visual ranking → P6 device + Neonyne verdict | G1A-P items 3, 4 (device), 7 (Neonyne verdict) | NOT RUN |

Sequencing consequence: EF9's P2 ranking must land before P3 mass
repaint/rescale (EF1/EF6 change every town surface and door), or P3
content is built twice. Until EF9 ranks, 64 px/m town surfaces and
the 128×160 hero cell are superseded proposals, not production input.
