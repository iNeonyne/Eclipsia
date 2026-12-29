# 85 — Traversal & Movement Verbs

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: this file owns movement verb set/gating/readability (60 controller, 06 layout, 21 macro gating). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 85 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Small verb set, authored places: walk/run at 4.5 m/s (200 ms input buffer), dash [Canon],
step/vault, ladder/stair, shallow wade, ledge drop, marked
Elyra crossing at authored points (white accent only — no floating
crystals, D24; not a dagger/shard verb, D26). No free climbing, swimming, gliding or
mounts in Chapter 1 — each is a whole animation/collision/camera
system; compact world + sanctuary fast travel [Canon] makes mounts
unnecessary. Revisit only with a chapter whose identity needs it.

## 1. Rules
- Every verb: one touch input or context prompt (42), readable
  start/end, cancel/fail state that never strands Elyra.
- **No borders (D28):** traversal is open — marked crossings are
  authored nodes with state, not physics exploits, and sealed gates
  can be walked around by design; dash distance is fixed and cannot
  cross designed gaps unless marked. Gating is soft only:
  `sealed_by_story` locks a gate interactable/shortcut, quest
  machines refuse early beats (early arrival = exploration, no flag
  set), band scaling teaches the route — never a border/wall ring
  or story-flag load gate (21/66).
- Heights are authored in tiers (06 metrics gym) within 60's collision
  mechanics (60 wins on mechanics): curbs ≤0.09 m roll-over, 0.10–0.25 m
  micro-ramp or guarded step-up (60 §5.4/60-Q2), vault only as an
  authored context verb where 60 collision support is proven in the gym
  (no free mantle/climb, 60 §5.4.5), ladder above; drops >3 m
  blocked/returned to ledge (sanctuary return is death-only, 92), no
  fall-damage stat. Vault height band is `[Proposal]` until TV1 proves it.
- Water: wade to knee depth slows 30%; deeper = blocked edge with
  visible reason (current, depth colour), never invisible wall.
- Iso readability: landing zone visible before committing; no blind
  drops toward camera; occlusion fade (24/43) covers under-ledge.
- Enemies/NPCs use only verbs their 2D sprite state set (121)
  and nav support (17/47);
  Elyra-only routes are marked by white accents, sparingly
  (colour law: white = Elyra/sanctuary).
- Unlocks (if any later) come from story progression, never gear
  [Canon] and never a crystal/shard count (D24 ditched/paused);
  a locked shortcut is a `sealed_by_story` interactable (D28), not
  a region lock. Earlier areas gain optional secrets (80), never
  required backtracking for main quest.

## 2. Chapter 1 slice
Dash + step/vault + stairs/ladders + ford wading + 2 marked
crossings (orchard, shrine terrace). Teach in safe ground (33),
test once, then optional use. No new verb after Briarford arrival.

## 3. Ticket checklist
Verb table with heights/speeds · metrics-gym proof (84) · nav/collision
agreement (60) · camera occlusion pass · fail/stranding sweep ·
enemy/NPC verb matrix · save mid-traversal resume (20).

## 4. Gates (NOT RUN)
Owner: 85 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
TV1 metrics gym pass (heights in §1) · TV2 0 strandings in greybox sweep of every verb · TV3 landing zone visible in phone-size capture before commit · TV4 0 border/story-flag load gates in sweep; walk-around + early-arrival exploration proven, only `sealed_by_story` interactables/quest refusal gate (21, D28) · TV5 dash/vault within 200 ms buffer, no combat-input conflict (16/29) · TV6 dash VFX within 52 budget on device.

## 5. Worked example — orchard crossing, ford wade, guarded step [Proposal]

Walk the §2 slice through §1; the authored node, not physics
improvisation, decides what Elyra may cross:

| Beat | Authored data / input | Player experience / system truth |
|---|---|---|
| Approach | walk/run at 4.5 m/s (PB-D8); white accent marks the orchard crossing (no floating crystals, D24) (§1 colour law, PB-D5) | the route reads as Elyra-only before any prompt; unmarked gaps stay uncrossable, dash included |
| Commit | one touch input or context prompt (42), 200 ms input buffer (PB-D8); landing zone visible before committing (§1) | readable start/end; no blind drop toward camera; cancel/fail returns Elyra to authored ground, never stranded |
| Ford wade | shallow water to knee depth, slowed 30% (§1); deeper edge blocked with visible reason | slowing is the tell; the blocked edge explains itself (current, depth colour), never an invisible wall |
| Guarded step / vault | height tier from §1 (curb, micro-ramp/guarded step-up, vault only where 60 collision support is proven in the gym) | 60 wins on mechanics; vault band stays `[Proposal]` until TV1 proves it — no free mantle/climb appears by accident |
| Exit / save | traversal state resolves on authored ground; save mid-traversal resume (20, §3) | resume never leaves Elyra mid-crossing or inside collision; resuming in an early-visited region is legal exploration (D28), quest flags unchanged |

Pass reading: every crossing was taught in safe ground (33),
tested once, then optional (§2) — and no verb, dash included,
crossed an unmarked designed gap — while walking around a sealed
gate into an early region remains legal exploration (D28), not a skip.

## 6. Failure modes & recovery

- **Stranding:** a verb's cancel/fail state leaves Elyra with no
  authored exit → TV2 defect; fix the node's fail state (§1),
  never add a teleport as the recovery (sanctuary return is
  death-only, 92).
- **Border/gating defect:** dash/vault crosses an *unmarked*
  designed gap, OR a border/wall ring / story-flag load gate blocks
  open traversal or early arrival (21/66, D28) → TV4 defect;
  crossings stay authored nodes, gating stays soft (§1). Walking
  around a sealed gate is by design, never a defect.
- **Blind commit:** landing zone off-frame or occluded at commit
  time → TV3 defect; re-author approach/occlusion fade (24/43),
  never ask the player to trust an unseen landing.
- **Invisible wall:** deep water or a >3 m drop blocks with no
  visible reason → §1 defect; show current/depth colour or
  return Elyra to the ledge; no fall-damage stat is invented
  to punish the attempt.
- **Vault beyond proof:** vault authored where 60 collision
  support is unproven in the gym → TV1 defect; downgrade to
  micro-ramp/guarded step-up or ladder until TV1 proves the band.
- **Input conflict:** dash/vault eats or is eaten by a combat
  input outside the 200 ms buffer (16/29) → TV5 defect; the
  buffer (PB-D8) is the contract, not per-verb exceptions.
- **Wrong verb set on others:** an enemy/NPC uses a route its
  sprite state set (121) or nav (17/47) does not support, or an
  Elyra-only marked route → §1 defect; verb matrix (§3) decides.

## 7. Evidence bundle (what unblocks TV1–TV6) — NOT RUN

Filed together per claim: metrics-gym record for the §1 height
tiers (TV1); greybox sweep log covering every verb's
cancel/fail state with strandings counted (TV2); phone-size
capture showing the landing zone before commit (TV3); open-traversal sweep against 21/D28 with borders/load gates counted and walk-around/early-arrival proven (TV4); input-timing log
for dash/vault inside the 200 ms buffer with no combat-input
conflict (TV5); on-device dash VFX capture against the 52
budget (TV6). Name the build/commit each log/capture came
from; captures run under `gl_compatibility` (PB-D6) on Android
touch input (PB-D12). Independent QC covers code/logs only —
no independent art-QC gate (PB-D14); look verdict is the
user's. Until that bundle exists for a gate, its verdict stays
**NOT RUN** (§4).
