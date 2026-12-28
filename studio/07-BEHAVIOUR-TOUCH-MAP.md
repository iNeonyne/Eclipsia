# 07 — Behavioural Touch Map (GiantWaffle discipline)

> **Precedence (audit order 1, 2026-12-28): latest Neonyne direction > canon §36/§32 > master process directive > owner Playbook (BOUNDARIES) > B-pilot (studio 02 §11 / Playbook 39 §19) beats older research-first / blocked-agent-prep sections.**

One page every ticket obeys. Purpose: stop research/content running ahead
of proof, stop agents touching systems they don't own, and keep a playable
game in hand every cycle. Owners: this file (discipline), 39 §19 (lanes/
WIP), `05-TICKET-SYSTEM.md` (template), `04-GATES-AND-QC.md` (proof/aging).

## 1. Full design doc — the pointer (read before building)

Behaviour is implemented from a named design source, never invented in code:

| Question | Source of truth |
|---|---|
| Story/design/canon | `~/workspace/ruinlight-design/gdd-canon.md` (§36 settlements, §32 shards win) |
| Process | `~/workspace/Eclipsia-Godot/docs/MASTER_AGENT_INSTRUCTIONS.md` (canon §35) |
| Full design docs | `~/workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/` 00 Master GDD, 01 Lore, 02 Story, 03 Gameplay, 04 Art, 06 Roadmap/Acceptance, 07 Decisions (05 Unity = historical, dead scope) |
| Rule/number owner | `~/workspace/workflows/BOUNDARIES.md` ownership table + authoritative perf table |
| Cycle/gates/tickets | studio `02` / `04` / `05`; current state `STATUS.md` |

Every ticket names its design-doc pointer (canon § / spec / Playbook §).
No pointer = clarification escalation to coordinator/writers, never invent.
Doc vs code disagree = defect: fix at source in the same ticket or file a
ticket; never silently match whichever is easier.

## 2. Quick playable turnaround rule

- A gameplay ticket is **playable integrated** (real game, walked route,
  senses packet per 39 §19.2) by the cycle named on the ticket — or it is
  a labelled `Vibe Spike` with expiry. Docs/research/model-count alone
  never closes a gameplay ticket.
- Each cycle ends with the integrated build bootable and the Chapter 1
  slice path walked (or FAIL/BLOCKED named with owner). Broken integrated
  build stops feature work until fixed (`05` §3).
- Research is capped by B-pilot WIP (≤4) and the research stop rule
  (39 §19.4): unblocks a named ticket, prevents duplication, or Neonyne
  asks — ending in change / no-change / ticket. Blocked agents do **not**
  default to later-chapter prep; they take unblocked slice/proof work or
  report BLOCKED (B-pilot beats older blocked-agent-prep sections).
- NOT RUN ages (`04` §4): gate proof >1 cycle or any NOT RUN >3 cycles
  escalates to cut/re-scope/Neonyne packet. No new content in a system
  whose gate proof is aged NOT RUN unless it unblocks that proof.

## 3. CHANGELOG discipline

- Canon/design behaviour changes: line in
  `~/workspace/ruinlight-design/CHANGELOG.md` in the same change.
- Game behaviour changes: CHANGELOG line in the ticket + cycle digest
  (and docs at source, mirror second): `date · ticket · system ·
  behaviour before → after · proof PASS/FAIL/NOT RUN · rollback`.
- No silent behaviour change: tuning numbers, flag/quest logic, save
  format, input, perf budgets, and canon-visible behaviour all count.
  Pure refactor with identical behaviour says so and names its regression
  proof. A behaviour change with no CHANGELOG line fails independent QC.

## 4. Touch / don't-touch map (per ticket, mandatory)

Ticket fields (`05` template): **Allowed** files/systems · **Forbidden**
files/systems · **Escalation** trigger + owner. Defaults below; a ticket
may narrow, never widen without coordinator + owning lead.

| System | May touch (owning ticket) | Don't touch without escalation |
|---|---|---|
| Combat/shards/skills | combat scripts/data, telegraphs, shard forms (07/25/48/70) | canon shard identity, save flags, enemy roster numbers (61/48) |
| Save/quest/dialogue flags | quest/dialogue data + state (13/56/66), reviewer-owned tests | save format/version, canon story outcomes — escalate coordinator+writers |
| World/streaming/level | assigned area/scene, greybox→final (06/21/53) | shared main scene, sanctuary/fast-travel rules (95/46), other lanes' areas |
| Models/assets | assigned asset family + manifest rows (41) | registry-wide renames, other families, Elyra identity (Neonyne gate) |
| Renderer/perf | presets/budgets evidence (52/08), BOUNDARIES table via Scout | quoting a second budget; renderer flip without bake-off proof |
| UI/touch/audio | assigned screens/cues (16/14) | touch layout law (29), listening/device verdict claims (Neonyne gate) |
| Docs/Playbooks | owner Playbook + same-change sync (index/ROUTER/finder/BOUNDARIES/README/STATUS counts) | canon text, another owner's numbers — summary + link only |
| Export/release/GitHub | prepare evidence only | publish/push/APK/spend — Neonyne gate, every time |

Escalate (stop that step, do safe part, name owner in digest) when: scope
crosses a Forbidden row, design pointer missing/conflicting, a Neonyne
gate is hit, proof ages past §2 limits, or token reserve (10M) would not
cover build + independent QC + digest. Makers never self-QC code/proof;
no art-QC gate (maker checks + Neonyne look verdict).

## 5. Proof

PASS = touch map on ticket + playable/senses evidence + CHANGELOG line +
independent QC. FAIL = forbidden touch, silent behaviour change, or
docs-only gameplay close. NOT RUN = named, dated, aged per `04` §4 —
never upgraded, never hidden.
