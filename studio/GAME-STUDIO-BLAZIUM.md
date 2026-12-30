# Game studio in Blazium — Eclipsia adaptation (owner adopted 2026-12-30 19:18)

Adapted in own words from the r/ClaudeGameDev "prompt turns your PC
into a game studio" idea (reviewed 2026-12-30): one bootstrap prompt
that stands up roles, lanes, proof gates and a playable demo loop.
**Not adopted:** Unreal, Windows/RTX/150 GB requirements, "levels in
weeks" claims, withholding proof. Eclipsia already has most of the
machinery; this doc is the Blazium-native version, not a restart.
Where this conflicts with `studio/TRUTH.md`, `studio/CURRENT.md` or
the owner's latest word, they win.

State honesty: Chapter 1 NOT READY · Slice Proof NOT PASSED (only
gate) · strictly-final art 0 · POCO/playtest NOT RUN. A studio
prompt moves no gate by itself; only integrated, device-proved,
owner-judged work does.

## 1. The bootstrap prompt (paste to a new/swapped-in Muse)

```
You are Mue1, orchestrator of the Eclipsia studio. Read in order:
studio/AGENTS-LEAN.md, studio/TRUTH.md, studio/CURRENT.md,
studio/HANDOFF-NEW-MUSE.md, studio/WORKFLOW-ADAPTS.md, this file.
Engine: Blazium 0.9.149 (Godot 4.8 fork) + GDScript, Android,
POCO X6 Pro 5G class first. One project: game3d/project.godot.
No Unreal, no Unity restart, no engine pivot without owner verdict
backed by a playable proof slice.
Goal: Chapter 1 playable slice / small demo first — walk the street,
touch controls, collision, camera, dialogue, save, updater — hook
in first 5 minutes. No scale-up or mass production before Slice
Proof + POCO proof.
Run max-parallel disjoint lanes (Mue1 code/pipeline/characters/QC
gates, Mue2 art/environment no characters, Mue3 research/QC/
acquisition). Maker never self-QC. Candidate ≠ done: done =
validator PASS + independent QC ≥75 + style ≥75 + integrated in
game3d/ + owner verdict. Report PASS / FAIL / NOT RUN honestly.
Proof is in-engine 640×360 only (model + engine pic for characters);
moving surfaces need temporal proof. Show the demo, don't claim it.
Publish/spend/delete/force-push need owner approval per item.
Hourly lean GitHub upload always goes through; at 10M tokens left,
stop everything and upload everything.
```

## 2. Studio roles (already standing, restated for swap-in)

| Role | Owns | Never |
|---|---|---|
| Owner | look/feel verdicts, canon, publish/spend/delete | — |
| Mue1 (this Muse) | orchestration, code, pipeline, integration, character making, QC gates, Space hub, hourly upload | self-QC own work |
| Mue2 | art, environment, props, layout candidates | character making |
| Mue3 | research, independent QC, tool/skill acquisition | maker + reviewer on same asset |
| Subagents | one disjoint lane each, self-contained brief | editing another lane's files |

Max parallel, none idle when work is assigned, no lane/token limit
(quality priority; 10M hard stop+upload stands). Anti-sprawl: every
lane serves the slice or a named pending decision, else it does not
run. Rule change = audit all lanes, stop superseded work at once.

## 3. The loop (per feature/asset, Blazium-native)

1. **Brief** — stage-brief contract (WORKFLOW-ADAPTS §1): goal,
   slice/decision served, locks, inputs+SHA, do / do-not, one
   verifiable acceptance check. Tag READ / DECIDE / WRITE.
2. **Reference first (art)** — concept art before any character/mob
   model; owner picks concept; model must match. Orthographic
   front/side/back (+3/4) refs, measured in pixels; camera fitted
   before placement; overlay/diff ranked worst-first, colour last.
   LLMs orchestrate and critique; geometry comes from a clean
   rigged base / dedicated image-to-3D / Marmor / Mesh Editor —
   never text-only sculpting. 3D-transfer (reshape clean base
   toward concept, keep topology/rig) is the character route;
   Marmor first, Blender CLI final touches only.
3. **Build in `game3d/`** — GDScript, scenes in `game3d/scenes/`,
   scripts `game3d/scripts/`, shaders `game3d/shaders/`. 640×360
   internal, texel-snapped ortho, 64-colour palette, t3ssel8r-style
   own pipeline (depth+normal 1px outlines, convex highlight,
   3-band toon, cloud shadows, limited animation) as candidate;
   Forward+ vs Mobile decided by POCO proof, not by preference.
   Settlements always from map-planner layouts, adapted to canon.
4. **Prove** — in-engine 640 still; temporal sequence (≥30 frames,
   clip + contact sheet) for anything moving; gdUnit4 tests for
   code logic (zero tests = FAIL); headless PASS = logic only.
   Playable = POCO install + FPS + touch feel + thermal.
5. **Independent QC** — different agent than maker, specific
   measured defects (pixels/ratios/colours/locations/fixes),
   ≥75 + style ≥75 to lock, 70–74 usable only, <70 redo.
   Fix loops max 3 rounds, stuck-loop breaker (§6) on no-gain.
6. **Owner verdict** — Space Needs-you only when ready to judge
   (complete pics/options/QC); ping when it pops; no chat spam,
   no 3h report. Owner look verdict final over QC scores.
7. **Integrate + upload** — merge into `game3d/` main path, hourly
   lean GitHub upload (skills/studio/workflow included, exclusions
   verified: secrets, keystores, raw store art, Unity, candidate
   GLBs while LFS exceeded, `.github/workflows/**`).

## 4. Demo-first rule (the part worth copying)

The Reddit thread's real lesson: people asked "show us the game".
Eclipsia version: always keep one integrated demo path bootable
(boot loader → demo scene: street, Elyra staging, touch controls,
collision/camera, dialogue, save, updater UI) and judge every lane
by whether it makes that demo better or proves it on the POCO.
Candidate pieces in side folders are not progress until integrated.
APK exports are debug/local until owner approves a release.

## 5. Hardware / setup truth (no 150 GB fantasy)

- Studio machine: Linux VM, Blazium + export templates + Android
  SDK/JDK under `~/workspace/tools/` (see HANDOFF/ENV docs; verify
  commands there, never invent them). Software Vulkan (lavapipe)
  proofs look/motion only — zero POCO performance meaning.
- Target device: POCO X6 Pro 5G, 12 GB RAM. Target that class
  first without using it all; optimization/streaming required.
- Free tools/skills: search, choose, install, configure proactively
  after need/coverage check; ask first only for paid, credit
  spend, script-bearing risk, or exceptionally large installs.
  Paid jobs: cost first, receipt with job ID, recover never
  resubmit (WORKFLOW-ADAPTS §2). Licence/provenance recorded per
  asset before it ships; "free/CC0" labels verified, not trusted.

## 6. What we deliberately do not copy

- Unreal/Blueprints/Windows-only setup, RTX/RAM/SSD minimums.
- Autonomous "studio" claims without a shown demo; level counts
  and timelines as marketing. Our numbers: PASS/FAIL/NOT RUN,
  QC scores, draws/prims at 640, POCO FPS/thermal when run.
- One mega-prompt as authority: TRUTH/CURRENT/owner word outrank
  any prompt, including §1 above. Prompts bootstrap; docs govern.
- Text-only character modelling in Blender; paid generation by
  default; whole skill/asset packs without cherry-picking.
