> **HISTORY / SUPERSEDED (stale-info-audit banner 2026-12-30):** This document is from the Unity / 3D / HD-2D era and is **history/variant only — do not follow where it conflicts** with current truth: final game **2D high top-down, Cainos style anchor, Blazium + GDScript, Unity stopped** (Unity APK stopped by user 2026-12-29), whole-sprite chibi no parts/layers, A-114 one crystal blade, Chapter 1 NOT READY / Gate 1A 0/18. Current authority: `studio/HANDOFF-NEW-MUSE.md` → `studio/WORKFLOW-2026-12-29.md` → `studio/CURRENT.md` truth block. Nothing deleted; kept as variant/history.

> **SUPERSEDED IN PART 2026-12-29 (story/roadmap review, user "You can
> change"):** rigged sprite parts/paper-doll, Spine, Addressables, and
> Unity/Blazium decision gate below are superseded by Blazium +
> chibi whole-sprite (no parts/layers) + Cainos Basic style anchor +
> Elyra variant 3 elegant pick. Gates S1-S5/C1-C5 remain useful proof
> shape only; cycle order and ETA are replaced by WORKFLOW-2026-12-29
> §16.5 R0-R6 and §16.3 re-estimate. Gate 1A still 0/18, device NOT RUN.

# Eclipsia Roadmap — Locked Style: Arena Proof → Chapter 1 (2026-12-29)

> Status: **CANDIDATE roadmap, manual update only.** Chapter 1 NOT READY,
> Gate 1A 0/18, strictly-final art 0, nothing 100% done. No push/APK
> publish without explicit approval. Tokens 135M remaining at
> 2026-12-29 16:00; hard rule stop everything + upload at 10M left.
> ETA/token figures are planning estimates, not promises; device,
> user verdicts and art cleanup are the real clocks.

## Locked style (user 2026-12-29 16:36–16:41)

High-angle three-quarter top-down orthographic camera, ground pitch
~50–60°, upright characters, follow+lookahead, elliptical rings.
Character scale copy reference **~150 px at 720p, numbered test
140/150/170, user picks**. 2D characters/mobs as **rigged sprite
parts** (paper-doll + springs), **5 authored S/SE/E/NE/N + mirror =
8 played, not 32**. Elyra locked design Playbook 149 (symmetric,
complete gold halo, strong gold, purple major, centre panel, no
spine cores/crystals/weapon base). **Pretty 2D environment depth,
no 3D buildings** (150). Fluid VFX, RED telegraphs only (151).
Route B 2.5D ground + yaw-billboards recommended, Route A pure-2D
Y-sort fallback same art/rig (152). Playbooks 149–152 own method;
BOUNDARIES PB-D1/PB-D3–PB-D5/PB-D7 amended to match.

## Gates

| Gate | Name | PASS evidence | FAIL → |
|---|---|---|---|
| S0 | Workflow lock | This roadmap + 149–152 + BOUNDARIES/AGENTS/CURRENT synced; M2 pack prepared | Fix docs, no build on stale truth |
| S1 | One-direction Elyra | S parts painted-under ~30, rig+springs, idle/run/dash/combo/hurt, master+~150px numbered proof, maker conformance | Redraw/simplify parts; no multiplying directions |
| S2 | Pretty arena | Painted ground+path+scatter, 3 trees+1 building cutout roof-fade, fog/parallax/foreground, walk-behind sorting PASS, no 3D buildings | Route A fallback same art; sorting bug = FAIL not polish |
| S3 | Combat feel | Dummy mob simple rig, slash arcs, RED ellipse telegraph readable, dash afterimages, hitstop/shake/flash, damage numbers | VFX density cut; telegraph never hidden |
| S4 | Device proof | APK installs POCO X6 Pro, FPS 60 aim/30 floor measured, touch, 15-min thermal, overdraw/draws ≤150, Addressables catalog + keystore discipline (146), no publish w/o approval | Fix APK/keystore/perf or engine fallback decision |
| S5 | Verdict gate | Independent QC (maker≠QC) + user look/feel/scale verdict recorded = Route A/B + Unity/Blazium decision | Iterate slice or fallback with evidence; no silent scope shrink, no full rewrite |
| C1 | Chapter 1 town | Briarford 2D layered town, NPC rigs, dialogue/save/HUD, free explore, sorting/occlusion | — |
| C2 | West route | Crater→sanctuary→gate→Remnant arena→resonance→Briarford spine playable, branches loop/rejoin, soft gates | — |
| C3 | Cast & mobs | Enemy/NPC rig template scale-up, telegraphs, boss phases | — |
| C4 | Systems parity | Quest/dialogue/save/combat forms/update channel proof in chosen engine | — |
| C5 | Gate 1A proof | 18 legs re-proven in this style (route, combat, save, device, FPS/touch, listening, fresh-player playtest, look verdict, frozen tree) | Chapter 1 stays NOT READY until legs pass |

Gate 1A stays **0/18** until C5 legs actually pass. Arena slice
PASS does not make Chapter 1 ready; it only earns scale-up.

## Cycles (max parallel, disjoint claims, makers never self-QC)

| Cycle | Lanes in parallel | Output |
|---|---|---|
| 1 | A: Elyra S parts · B/M2: environment chunk reference/QC spec (no Unity there) · QC: conformance packet prep | S1 candidate parts |
| 2 | A: rig/animation · B: arena ground/scatter cutouts · VFX arcs/rings | S1+S2+S3 grey-to-pretty arena |
| 3 | A: dummy mob/combat · B: building/tree cutouts · Device: APK/keystore/Addressables | S3+S4 candidate |
| 4 | Independent QC + fixes · user scale 140/150/170 + look/feel verdict | S5 decision |
| 5–8 | Town, west route, cast/mobs, systems (claimed folders) | C1–C4 candidates |
| 9+ | Boss, polish, playtest, Gate 1A re-proof, frozen tree | C5 evidence |

## ETA (estimate)

- Arena proof S1–S5: **5–10 working days** of studio cycles
  (part separation/painted-under is the bottleneck; APK/keystore
  blockers can extend it).
- Chapter 1 playable C1–C4 after S5 PASS: **4–7 weeks**.
- Gate 1A C5 + polish/playtest: **+1–3 weeks** after playable.
- Chapter 1 total: **weeks, not days.** Any shorter claim needs
  device + playtest evidence first.

## Tokens (estimate)

- Arena S1–S5: **8–15M** (art cycles + QC + device fixes).
- Chapter 1 C1–C5: **35–70M** additional.
- Reserve: keep **≥10M hard-rule buffer untouched**; at 10M left
  stop everything and upload everything to GitHub (asset scope
  confirmed with user per standing rule).
- Track per cycle in hourly card: used, remaining, ETA change.

## Needs user only

Scale pick 140/150/170 · Elyra look verdict · arena look/feel
verdict · device playtest · publish/spend (Spine ~$379 only if
free rig fails, exact price first) · keystore backup locations.

## Parked / superseded

M2 3D meshes = candidate variants, not placed as 3D buildings;
3D character/mob models parked; 32 directions parked unless slice
evidence + user re-decides; isometric/grey-no-texture Chapter 1
superseded by pretty 2D environment. Nothing deleted by this
roadmap.

## Release after Chapter 1 (2026-12-30, user ask)

Plan/proof only, no publish/spend/account action. Full plan:
`studio/evidence/release-readiness-2026-12-30/RELEASE-AFTER-CH1.md`.
Phases R0 AAB/signing proof -> R1 Gate 1A device/save/privacy ->
R2 Play account ($25; personal 12x14 closed test / org D-U-N-S) ->
R3 internal track -> R4 closed beta + listing/IARC/Data safety ->
R5 open beta/soft launch staged -> R6 launch -> R7 live updates
(Play Asset Delivery, self-updater out of Play build). Blazium
0.9.149 meets API 36 + 16 KB engine-side; presets still APK/no
Gradle/no release keystore = first release task. Skill added:
google-play-release (118 custom). Decisions owed: account type,
package ID, keystore backups, monetization, cloud save, analytics,
launch languages, support/privacy host, testers, launch scope.
