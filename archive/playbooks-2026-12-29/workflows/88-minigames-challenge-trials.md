# 88 — Minigames & Challenge Trials

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: this file owns minigames/challenge trials (94 NG+/replay rules, 83 chapter-select screen, 07/18 combat). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: DEFERRED 2026-12-28 (no Ch1 minigame/trial ships, §2/§4); owner = 88 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Chapter 1: no standalone minigame. Ordinary-life play
(sanctuary cooking, helping, exploring) is the counterweight [Canon].
Later: at most one authored minigame per region if it teaches
place/culture. Challenge trials are owned here; NG+/replay rules →
94, chapter-select screen → 83 (pointers, not restated). Boss rush
deferred until ≥4 bosses exist. Fishing rejected unless a region needs it.

## 1. Rules
- A minigame must reuse core verbs/touch (16) — no new control
  scheme, no rhythm/QTE that fights text-dialogue pacing.
- Rewards: cosmetic/story/materials only; never required power,
  never gear [Canon], never missable uniques (80); score is local,
  no leaderboards/accounts.
- Trials: unlocked after the related story beat, use existing
  arenas/enemies (06/61), modifiers from status/elements (76),
  clear fail/retry in <10 s, no stamina/energy gating.
- Difficulty assists (34) apply inside trials; trial completion
  never required for endings (65). A trial arena is a local
  authored space, never a world border: entry/exit and region
  loading stay open/soft-gated (D28, BOUNDARIES pointer).
- Cost rule: minigame/trial tickets state reuse %; [Proposal]
  ≥80% of verbs/assets/arena reused and 0 new control schemes,
  else it is a feature needing a roadmap slot (10), not side
  content. A new mechanic, sprite state set or interior always
  reclassifies it, whatever the reuse %. 

## 2. Chapter 1 slice
None shipped. One prototype candidate only if time remains after
vertical slice: Dual-dagger target practice at the battlefield edge /
(D26/PB-D2: short pure-crystal daggers, separate combat-only layer,
idle hidden, 0 floating idle crystals D24; no Sword/Scythe trial
verb — paused, no chapter schedule),
Briarford outskirts (teaches aim 77; not Veywatch — church spur,
Ch3 pressure, 21/62),
reward = dialogue + materials.

## 3. Ticket checklist
Reuse audit · reward audit · touch scheme check · retry loop ·
assist coverage · save of best scores · cut criteria.

## 4. Gates (DEFERRED — no Ch1 minigame/trial ships, §2; not aging Ch1 NOT RUNs, BOUNDARIES rule 7)
Owner: 88 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). DEFERRED (not Ch1 scope); unblock = evidence named below.
MG1 reuse measured: ≥80% verbs/assets reused, 0 new control
schemes (ticket reuse table) · MG2 reward audit: 0 required-power,
0 gear, 0 missable-unique rewards in reward table · MG3 retry
<10 s from fail to control, logged over ≥5 fails · MG4 every
34 assist toggled on/off inside the trial changes its stated
parameter (checklist 100%) · MG5 0 ending/progress gates depend
on trial completion (65 audit) · MG6 score/reward caps in data:
best-score save round-trips, repeat-clear reward ≤ first-clear.
