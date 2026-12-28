# Ledger — metrics + decision queue (minimal, 2026-12-28)

> The only metrics/decision record. One row per cycle (append, never
> rewrite; corrections are new rows). Blank = NOT RECORDED, never
> estimated after the fact. B-pilot report reads this file.

## 1. Metrics per cycle
| Cycle/date | Accepted tickets | Tokens / accepted | Rework (sent back) | Worst culled draws (/180) | Route walk | Device |
|---|---|---|---|---|---|---|
| ≤cycle5 (to 2026-12-27) | NOT RECORDED | NOT RECORDED | NOT RECORDED | NOT RECORDED | NOT RUN | NOT RUN |
| cycle6 QC 2026-12-28 | NOT RECORDED | NOT RECORDED | 1 FAIL found+fixed (dead 2D playthrough scripts) | 164 plaza (PASS) | headless 25/25, teleports | NOT RUN |
| cycle7 maker log 2026-12-28 | NOT RECORDED | NOT RECORDED | NOT RECORDED | 82 (maker log, QC owed) | no-teleport PASS (maker log) | NOT RUN |
| B-pilot cycle (next) | record | record | record | record | record | record or NOT RUN |

Residency: cycle6 74.9 MiB (≤80 hard PASS, >64 target); cycle7 maker
log 37.15 MiB (QC owed). Autowork: cycle6 296/11,124 PASS; cycle7
291/11,054 (moving tree — TRUTH-01 frozen rerun owed).

## 2. Decision queue (one place; defaults apply until decided)
| # | Decision | Owner/gate | Default until decided | Blocks |
|---|---|---|---|---|
| D1 | Healing/consumable model | Neonyne/studio | field healing refused; no consumable built | SLICE-01, G1 |
| D2 | CF-1 scope: Dual-only slice vs 3 forms | coordinator | 3 forms stay integrated; G4 stays FAIL | G4 verdict |
| D3 | Elyra candidate pick + look verdict | Neonyne identity | no body integrated; candidates only | SLICE-01, P1* |
| D4 | Sanctuary IDs (`sanctuary_banner_road` vs shrine) | studio | do not seed corpus either way | G11, Q-14 |
| D5 | Camera pitch −35.264° vs −30° phone A/B | device run | −35.264°/45°/ortho 12 m working lock | G3, G8 |
| D6 | Renderer Mobile vs Compatibility | device proof | Compatibility proven headless; Mobile unproven (no Vulkan on VM) | P4*, P5* |
| D7 | Fast travel sanctuary-only vs anywhere-safe | Neonyne/studio | sanctuary-to-sanctuary (doc06) | G5 |
| D8 | Q-10 compression per page class | studio + device | uncompressed/lossless; ASTC not locked | P5* |
| D9 | Q-13 lower-tier device | Neonyne/hardware | BLOCKED; claim POCO-class-only | P6* |
| D10 | Publish/send/APK/GitHub push | Neonyne, each time | not authorised | G7 send, P7* |
| D11 | Rust toolchain / clone tools | coordinator | not an approved local route; local tools = Blazium+Blender+Git LFS only; **Pixel Snapper banned, Unfaker allowed** | none |

## 3. Machinery honesty (downgraded claims)
**Ticket model (binding, 2026-12-28): single legacy file**
`studio/tickets/P0-P1-TICKETS.md` with the mandatory fields listed in
`05-TICKET-SYSTEM.md` (incl. `Lane`, `Budget`, `Touch map`); validator
enforces those exact labels for new/Ready tickets. Per-ticket files /
`new_ticket.py` scaffolding are proposal-only until the tool fixer updates
the template. Described in 02/05/39 but **not built**: `state.json`
checkpoint, per-run JSONL trace, senses packets — proposal, not operating
machinery. What exists: this ledger, CURRENT/CHANGELOG, GATE-MAP, the
single ticket file, QC reports, `game/tools/run_blazium.sh`,
`game/tools/proof_ladder.sh`, `game/.autoworkconfig.json`.
