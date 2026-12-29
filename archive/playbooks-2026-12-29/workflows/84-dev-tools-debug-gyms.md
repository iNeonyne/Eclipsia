# 84 — Dev Tools, Debug Menus & Test Gyms

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: this file owns dev/debug tools+gyms (57 CI/headless, 40 code, 27 QA, 38 security). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 84 maker; unblock = body evidence.

## 0. Verdict

Agents build this game headless; dev tools are how they *see* it.
[Proposal] One small in-house debug layer, **compiled out / locked
in release**, plus authored test gyms. Tools serve tickets: every
tool exists because a gate in another Playbook needs it (targeting
score log 77, status simulation 76, map validation 06). No tool
zoo, no paid addons without approval, no network debug services
(MCP-off rule, master directive).

## 1. The debug layer (one panel, touch + dev-only keyboard exception)

- Toggle: hidden gesture/sequence on touch + dev keyboard key in
  debug builds only. **Keyboard here is a dev-only exception to
  mobile-only PB-D12** (workstation/headless debugging), never a
  player input scheme; it is compiled out of release with the
  rest of the debug layer and no gate may require it on device. Release builds: code path removed or locked
  behind build flag — verified by release checklist (35/57), not
  by trust. [Sourced pattern: Godot consoles lock in release by
  default; live inspector + cheat menu + time control in one panel.]
- Panel sections (tabs, phone-readable):
  **State** (flags/quest/stage viewer, set flag with audit log) ·
  **Teleport** (sanctuary/POI/cell list, 46/20; dev teleport is a
  debug verb only — it must not mask a D28 defect: normal traversal
  has no borders, every non-dormant region is proximity-load-eligible
  regardless of story flags, gating = `sealed_by_story` interactables
  + quest refusal + band scaling) ·
  **Spawn** (enemy/NPC/item by id, 61/71) ·
  **Combat** (god mode, dev-only weapon-state reset — idle 0 floating crystals (D24) / Dual-dagger-only lock (D26) unchanged in saves, reset can never resurrect Sword/Scythe or a shard pool as live state, kill target, status apply
  76, poise viewer, targeting score log 77) ·
  **Time** (pause/step/slow-mo, phase set 72) ·
  **Render** (FPS/frame graph, draw calls, tris, resident-sprite/
  game memory vs D27 guides — over-guide shown as WARN debt, never
  a hard-RAM-cap FAIL, overdraw view,
  collision/nav visible, occlusion view — 52/60) ·
  **Save** (slot dump, migration test, autosave force — 20) ·
  **Capture** (screenshot at phone size, contact-sheet burst — 58).
- Every cheat writes an audit line to the session log; a save made
  with cheats active is marked `dev_tainted` and never used as a
  golden/QC proof (58). Cheats never write canon/story flags
  silently — flag sets are listed before confirm.

## 2. Test gyms (authored scenes, not game content)

| Gym | Proves | Owner gate |
|---|---|---|
| Metrics gym | step/vault/dash/stair/door dimensions (85 verb set — no jump verb) | 06 MAP, 60 |
| Combat arena | rotations, telegraphs, status/poise, targeting | 07/76/77 |
| Lineup street | asset scale/style/day-night contact sheet; Elyra lineup vs D25 locked refs (0 idle crystals D24, Dual layer D26) | 41/58 |
| Dialogue stage | staging tiers, skip≡watched | 55 |
| Streaming run | cell (64 m, PB-D8) traversal, hysteresis, load hitches; early-region run with story flags unset proves proximity-only eligibility, no border/story-flag load gate (D28) | 20 |
| UI bench | HUD states, shop, pause stack, settings | 16/82/83 |
| Save torture | migration goldens, corrupt slots | 20/83 |

Gyms live outside shipping scenes (excluded from export or behind
dev flag), load by id from debug panel/CLI, and are deterministic:
fixed seed, fixed spawns, scripted inputs for headless runs (57).
A gym that rots is deleted or fixed in the same change that breaks
it — gyms are tests, not museums.

## 3. Headless & CLI surface (agent-first)

- One named entry: `game/tools/run_blazium.sh` (+ `game/tools/proof_ladder.sh`) — verify present on the identified tree before citing either as proof (undated presence claims are not evidence). No verify-tier script is claimed here — do not cite one until 57 creates it and it is verified on-tree. Gym runners print verdicts, not logs (74): PASS/FAIL + artefact paths.
- Debug commands callable headless (spawn, set flag, teleport,
  capture) so agents reproduce bugs without a human at a dev
  keyboard (dev-only exception above).
  Command registry is data-driven; `help` lists all, unknown
  command fails loudly.
- Screenshot capture uses the real Blazium renderer only (master
  ruling); debug overlays can be toggled out of evidence captures,
  and evidence packs state overlay on/off (58).

## 4. Tester builds

- Internal tester build (a separate flavour, never the public/
  release build) = debug layer locked but present via
  tester code [Proposal], crash log export, bug-report button that
  bundles version/save/log/screenshot (27 QA / 83 diagnostics; topic 36 cut).
- Public/release build = debug layer absent; release gate greps
  the export for debug scene ids/commands (57 sabotage suite).
- No remote debug, no network console, no analytics backdoor
  (38): logs stay on device until user shares them.

## 5. Build-vs-buy

Free Godot console addons exist [Sourced: Rabbit Developer Console,
MIT, release-locked]. Verdict [Proposal]: **spike before adopting**
— 1 ticket to test Blazium 0.9.149 compatibility headless + touch;
adopt only if it beats in-house on maintenance, licence recorded
(41 manifest), else build the thin in-house panel. Paid tools
(e.g. DevDeck) need Neonyne spend approval — default no.

## 6. Anti-patterns

Debug menu reachable in release · cheats silently setting story
flags · tainted saves as QC proof · gyms shipped as content ·
network debug services · tool zoo nobody maintains · overlays in
evidence captures unlabelled · paid addon without approval.

## 7. Gates (all NOT RUN)
Owner: 84 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.

- DV1 debug toggle works in debug export; release export grep = 0 debug scene ids/commands.
- DV2 cheat audit log + dev_tainted save marking works.
- DV3 all 7 gyms in §2 exist, deterministic (fixed seed), headless PASS/FAIL + artefact path.
- DV4 command registry help/unknown/loud-fail; CLI reproduction.
- DV5 tester build bug bundle end-to-end; release grep clean.
- DV6 addon decision recorded: spike verdict (adopt/reject +
  licence + Blazium-version check) if an addon is adopted;
  building in-house without adopting satisfies DV6 — the spike
  is a precondition for adoption, not a gate on the in-house route.

## 8. Sources

[Sourced] Free Godot dev console, release-locked by default:
https://lost-rabbit-digital.itch.io/rabbit-developer-console
Live inspector/cheat/time-control panel pattern (paid, NOT INSTALLED, reference only):
https://deckhand-tools.itch.io/devdeck
(Godot 3.0 debug docs removed: wrong engine line for Blazium 0.9.149 — verify current docs before citing.)

## 9. Worked first slice [Proposal]

Ticket 1: debug panel skeleton (State/Teleport/Spawn/Time/Render)
behind dev flag + audit log + dev_tainted marking. Ticket 2:
combat arena + metrics gyms deterministic headless. Ticket 3:
capture command + contact-sheet burst for 58 evidence. Ticket 4:
release-export grep gate (57 owns creating any tier runner; none exists yet); until then run via `game/tools/run_blazium.sh`. Addon spike (Rabbit
Console) runs parallel as a verdict ticket, not a dependency.

## 10. Ticket checklist

- [ ] Dev flag/build lock verified in debug and release exports
- [ ] Panel sections phone-readable; touch toggle + dev-only keyboard exception (PB-D12) absent from release
- [ ] Cheat audit log; story-flag sets confirm-listed first
- [ ] dev_tainted saves excluded from goldens/QC proof
- [ ] Gyms deterministic, outside shipping scenes, verdict output
- [ ] Headless commands reproduce bugs; help/unknown loud-fail
- [ ] Tester bug bundle; no network debug; logs stay on device
- [ ] Addon spike verdict + licence recorded; gates DV1–DV6 stated
