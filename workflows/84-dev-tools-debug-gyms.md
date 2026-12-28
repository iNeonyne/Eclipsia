# 84 — Dev Tools, Debug Menus & Test Gyms

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, 120). QC:
> independent code QC; no independent art-QC gate — Neonyne's look
> verdict decides art. Draw tiers are single-source in
> [BOUNDARIES.md](BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this file.
> Topics own rules/numbers; roles own RACI/handoffs. Older numbers,
> directions and snapshots below are superseded/historical where
> they conflict with this header. NOT RUN gates: owner is this
> topic's owner (BOUNDARIES) with the companion role; unblock =
> named evidence (in-engine capture / device run / Neonyne verdict
> as the gate states), never intention.
> **Overlap-cluster boundary:** renderer cost/budgets → 52 (+41 asset budgets, 08 device proof, 29 tiers; draw tiers in BOUNDARIES).

> Owner (BOUNDARIES): in-game dev/debug tooling, cheat flags, test
> gyms, debug overlays, tester builds. 57 owns CI/headless pipeline,
> 40 code craft, 27 QA method, 38 security, 56 authoring tools.
> Scout gap 2026-12-27: "debug menu" in only 2 files. Hidden dev
> keyboard is an open P0 decision — this file proposes the safe shape.
> Labels: [Sourced] [Proposal]. Gates NOT RUN. Nothing here ships
> enabled to players without explicit Neonyne go.

## 0. Verdict

Agents build this game headless; dev tools are how they *see* it.
[Proposal] One small in-house debug layer, **compiled out / locked
in release**, plus authored test gyms. Tools serve tickets: every
tool exists because a gate in another Playbook needs it (targeting
score log 77, status simulation 76, map validation 06). No tool
zoo, no paid addons without approval, no network debug services
(MCP-off rule, master directive).

## 1. The debug layer (one panel, touch + keyboard)

- Toggle: hidden gesture/sequence on touch + dev keyboard key in
  debug builds only. Release builds: code path removed or locked
  behind build flag — verified by release checklist (35/57), not
  by trust. [Sourced pattern: Godot consoles lock in release by
  default; live inspector + cheat menu + time control in one panel.]
- Panel sections (tabs, phone-readable):
  **State** (flags/quest/stage viewer, set flag with audit log) ·
  **Teleport** (sanctuary/POI/chunk list, 46/20) ·
  **Spawn** (enemy/NPC/item by id, 61/71) ·
  **Combat** (god mode, infinite shards, kill target, status apply
  76, poise viewer, targeting score log 77) ·
  **Time** (pause/step/slow-mo, phase set 72) ·
  **Render** (FPS/frame graph, draw calls, tris, overdraw view,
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
| Metrics gym | jump/dash/stair/door dimensions | 06 MAP, 60 |
| Combat arena | rotations, telegraphs, status/poise, targeting | 07/76/77 |
| Lineup street | asset scale/style/day-night contact sheet | 41/58 |
| Dialogue stage | staging tiers, skip≡watched | 55 |
| Streaming run | chunk traversal, hysteresis, load hitches | 20 |
| UI bench | HUD states, shop, pause stack, settings | 16/82/83 |
| Save torture | migration goldens, corrupt slots | 20/83 |

Gyms live outside shipping scenes (excluded from export or behind
dev flag), load by id from debug panel/CLI, and are deterministic:
fixed seed, fixed spawns, scripted inputs for headless runs (57).
A gym that rots is deleted or fixed in the same change that breaks
it — gyms are tests, not museums.

## 3. Headless & CLI surface (agent-first)

- One entry: `game/tools/run_blazium.sh` (+ `game/tools/proof_ladder.sh`) today; `tools/verify.sh` tiers are a [Proposal — NOT PRESENT] (57) + gym runners that print
  verdicts, not logs (74 token law): PASS/FAIL + artefact paths.
- Debug commands callable headless (spawn, set flag, teleport,
  capture) so agents reproduce bugs without a human at a keyboard.
  Command registry is data-driven; `help` lists all, unknown
  command fails loudly.
- Screenshot capture uses the real Blazium renderer only (master
  ruling); debug overlays can be toggled out of evidence captures,
  and evidence packs state overlay on/off (58).

## 4. Tester builds

- Internal tester build = debug layer locked but present via
  tester code [Proposal], crash log export, bug-report button that
  bundles version/save/log/screenshot (36/83 diagnostics).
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

- DV1 debug layer toggle/lock verified in debug + release exports.
- DV2 cheat audit log + dev_tainted save marking works.
- DV3 gyms list exists, deterministic, headless verdict output.
- DV4 command registry help/unknown/loud-fail; CLI reproduction.
- DV5 tester build bug bundle end-to-end; release grep clean.
- DV6 addon spike verdict recorded (adopt/reject + licence).

## 8. Sources

[Sourced] Free Godot dev console, release-locked by default:
https://lost-rabbit-digital.itch.io/rabbit-developer-console
Live inspector/cheat/time-control panel pattern (paid, reference):
https://deckhand-tools.itch.io/devdeck
Godot debugging tools overview:
https://docs.godotengine.org/en/3.0/tutorials/debug/overview_of_debugging_tools.html?highlight=profiling

## 9. Worked first slice [Proposal]

Ticket 1: debug panel skeleton (State/Teleport/Spawn/Time/Render)
behind dev flag + audit log + dev_tainted marking. Ticket 2:
combat arena + metrics gyms deterministic headless. Ticket 3:
capture command + contact-sheet burst for 58 evidence. Ticket 4:
release-export grep gate in the proposed verify.sh [NOT PRESENT] (57); until it exists, run via `game/tools/run_blazium.sh`. Addon spike (Rabbit
Console) runs parallel as a verdict ticket, not a dependency.

## 10. Ticket checklist

- [ ] Dev flag/build lock verified in debug and release exports
- [ ] Panel sections phone-readable; touch + keyboard toggle
- [ ] Cheat audit log; story-flag sets confirm-listed first
- [ ] dev_tainted saves excluded from goldens/QC proof
- [ ] Gyms deterministic, outside shipping scenes, verdict output
- [ ] Headless commands reproduce bugs; help/unknown loud-fail
- [ ] Tester bug bundle; no network debug; logs stay on device
- [ ] Addon spike verdict + licence recorded; gates DV1–DV6 stated
