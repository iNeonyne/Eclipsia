# P0–P1 Tickets — Eclipsia Autonomous Studio

> Prep only (2026-12-27). No ticket here authorises publish/spend/send,
> canon/identity change, or mass production/integration beyond its own
> scope. **Maker ≠ QC for code/proof on every ticket** (independent code QC;
> **no independent art-QC gate** — art = maker checks + Neonyne look/
> identity verdict; listening/device verdicts = Neonyne). **HD-2D (direction lock 2026-12-28):** detailed 2D cast 256x384, 8-dir guaranteed / 16-dir stretch, isometric 3D town, mobile-only Android, Blazium 0.9.149/GDScript, 12 white shards as separate 2D sprites. Pixel Snapper banned; Unfaker allowed. QC: independent code QC, **no independent art-QC gate**, user (Neonyne) look verdict. Local tools: Blazium + Blender + Git LFS only (machine-local: `~/workspace/tools/blazium`, `~/workspace/tools/blender`, `~/workspace/tools/git-lfs`). Repo layout: `art/ docs/ game/ story/ studio/ tools/ workflows/`. Sizes S/M/L are relative planning
> guesses, replaced by measured slice velocity. Playbooks in
> `workflows/`; roles in `workflows/roles/`.
> Slice scope/bounds/budgets: `../06-VERTICAL-SLICE-PREP.md`.

> **Mandatory fields (binding 2026-12-28, see `../05-TICKET-SYSTEM.md`):**
> every new/Ready ticket below must add verbatim labels `Lane`, `Status`,
> `Priority`, `Owner`, `Reviewer`, `Outcome`, `Why`, `Scope IN`, `Scope OUT`,
> `Dependencies`, `Affected paths`, `Touch map` (allowed|forbidden|escalation),
> `Canon/creative constraints`, `Risks`, `Playbooks/roles/skills`,
> `Acceptance criteria`, `Test-first plan`, `Verification commands`,
> `Evidence`, `Budget`, `Rollback/checkpoint`, `Independent review verdict`,
> `Final status`. Legacy prep tickets lacking them are historical/not Ready.

## Order + parallel batches

```
Batch 1 (parallel, no deps):  P0-AUD-01  P0-CAM-01  P0-REN-01  P0-TEX-01  P0-DOC-01
Batch 2 (after Batch 1 locks): P0-KIT-01  P0-ELY-01  P0-CMB-01  P0-LVL-01
Batch 3 (P1 prototype):        P1-MOV-01  P1-RIG-01  P1-ENM-01  P1-TCH-01  P1-AND-01
Batch 4 (P1 exit):             P1-QC-01 (independent) → coordinator gate digest
```
Disjoint scopes per agent; shared integration only via coordinator.
A ticket whose dependency FAILs does not start — rework the dependency.

---

## P0 — Re-baseline & lock (question: what survived the pivot, what do we prove first?)

### P0-AUD-01 · Reuse audit of 2D-era systems · S
- **Lead:** Coordinator/Producer (roles/01) · **Playbooks:** 09, 10, roadmap draft P0
- **Work:** Per system (dialogue, UI/HUD, touch, audio, save, combat,
  sanctuary, streaming logic) verdict Keep / Adapt / Rewrite / Drop **with
  run evidence** in current Blazium build; note 2D-node/coordinate coupling.
  Project checked read-only first; do not break `game/ (historical name Eclipsia-Godot)`.
- **Acceptance:** Audit table complete, every verdict backed by a run/capture
  or marked NOT RUN; no "reuse assumed" rows.
- **QC:** Test/QC (roles/11), not the auditor. **Deps:** none. **Batch 1.**

### P0-CAM-01 · Camera pitch bake-off −30°/45° vs −26.57° · S
- **Lead:** Level/Town (roles/03) · **Playbooks:** 01 §2, 06, 29
- **Work:** Same greybox street, both pitches, ortho size 10–14, phone
  aspects 16:9/19.5:9/20:9; capture Elyra silhouette, telegraph read,
  door/face read, roof-occlusion frequency. Recommend one; coordinator locks.
- **Acceptance:** Side-by-side real-renderer captures + written lock decision
  recorded; zoom=size rule and camera-relative input verified in rig.
- **QC:** Gameplay/Combat (roles/04) for telegraph read + Test/QC.
  **Deps:** none (greybox boxes only). **Batch 1.**

### P0-REN-01 · Renderer bake-off Compatibility vs Mobile (gate G0) · S
- **Lead:** Performance/Release (roles/12) · **Playbooks:** 24 (G0, §1–2), 29 §3, 28
- **Work:** Current project is `gl_compatibility` (historical note; target mobile-only Android, verified
  2026-12-27). Compare vs Mobile renderer on identical greybox+well/stairs
  scene: hybrid toon-pixel look, ortho shadows, emissive glow, particles
  (absent on Compatibility), draw calls/tris. **Proposal only in prep**;
  flipping `project.godot` needs coordinator approval inside this ticket.
- **Acceptance:** Decision recorded with captures + numbers; no look tuning
  done on the losing renderer; Forward+-only features listed as banned.
- **QC:** Texture/Material (roles/07) look check + Test/QC. **Deps:** none. **Batch 1.**

### P0-TEX-01 · Texel density + sampling lock · S
- **Lead:** Texture/Material (roles/07) · **Playbooks:** 04, 03, 24 §5
- **Work:** Well/stairs v3 textures at 32/64/128 px/m equivalents, captured
  in Blazium at gameplay zoom (locked camera if available, else both
  pitches), day+night, phone resolution. Decide density (64 primary
  candidate), Nearest vs Nearest-mipmaps, compression, palette ramps.
- **Acceptance:** One density + sampling + compression locked in writing
  with captures; stone/wood courses read, no shimmer in motion capture.
- **QC:** Prop/Environment (roles/06) + Test/QC; Neonyne look verdict if
  coordinator escalates. **Deps:** soft on P0-CAM-01 (can start, lock after). **Batch 1.**

### P0-DOC-01 · Canon/master reconciliation note (3D iso + mobile-only) · S
- **Lead:** Docs/Continuity (roles/13) · **Playbooks:** workflows README, 29, master directive
- **Work:** List every place canon/master/roadmap still say 2D sprites or
  desktop; propose exact replacement text. **Does not edit canon** —
  Neonyne/coordinator approve; canon wins until then.
- **Acceptance:** Conflict list complete with file/section refs + proposed
  text; zero silent edits.
- **QC:** Coordinator (roles/01). **Deps:** none. **Batch 1.**

### P0-KIT-01 · Briarford kit budgets + well/stairs productionising spec · M
- **Lead:** Prop/Environment (roles/06) · **Playbooks:** 03, 04, 01 §4–5
- **Work:** Per-prop tri/draw/material budgets; spec to join/atlas/LOD/
  collision well v3 (237 meshes/30,916 tris) + stairs v3 (164/17,296)
  into game-ready pieces on 2 m grid; naming/manifest/import contract.
- **Acceptance:** Budget table + spec a second agent can execute; prototype
  counts vs budget gap stated honestly (candidate, not final).
- **QC:** Performance/Release (roles/12). **Deps:** P0-TEX-01, P0-REN-01. **Batch 2.**

### P0-ELY-01 · Elyra slice model spec (identity → 3D) · M
- **Lead:** Character Art (roles/05) · **Playbooks:** 02, 05, 04
- **Work:** Height lock proposal, proportions, outfit/hair/cloak/scarf/
  halo/ear-unit/shard separation, tri budget 8–12k LOD0, 2048² vs 1024²
  atlas test plan, UV margins. Prototype `elyra-blender/` = reference only.
- **Acceptance:** Spec + blockout silhouette judged at iso gameplay camera
  (not close-up); identity checklist vs canon C hood-off, item by item.
- **QC:** Rig/Animation (roles/08) deformability + maker art checks (no art-QC gate);
  identity verdict Neonyne. **Deps:** P0-CAM-01. **Batch 2.**

### P0-CMB-01 · Combat data + telegraph spec · S
- **Lead:** Gameplay/Combat (roles/04) · **Playbooks:** 07, 25
- **Work:** Attack/EnemyData schemas, token director rules (≤6 alive,
  ≤3 telegraphs, 0.45 s floor), Dual Blades frame data in ms, 200 ms
  buffer, dash/soft-aim rules, ultimate self-damage presentation.
  Sword/Scythe slice Must-or-defer recommendation for coordinator.
- **Acceptance:** Data tables complete; every attack has ≥2 telegraph
  channels; no colour-only tells.
- **QC:** Test/QC (roles/11) frame-count verification plan. **Deps:** none
  hard; telegraph radii feed P0-LVL-01. **Batch 2 (can start Batch 1).**

### P0-LVL-01 · Slice greybox spec + metrics block · M
- **Lead:** Level/Town (roles/03) · **Playbooks:** 06, 01 §5–7,10
- **Work:** Street→plaza→shrine bounds (prep §2) as greybox plan: metrics
  block (capsule, door/street widths, interact/talk radii, dash+telegraph
  arena sizing), node/edge graph, landmark sightlines, occlusion test points.
- **Acceptance:** Beat sheet + graph + metrics all numbers, no adjectives;
  arena exit lanes/safe pocket marked; ground transition plan included.
- **QC:** Gameplay/Combat (roles/04) arena check + Test/QC.
  **Deps:** P0-CAM-01, P0-CMB-01 radii. **Batch 2.**

**P0 exit gate:** locks recorded (camera, renderer, texel), reuse audit +
counted slice list exist, P1 question written. FAIL = reuse assumed,
budgets absent, scope in adjectives.

---

## P1 — 3D Prototype / First Playable (question: is shard combat fun + readable in 3D?)

### P1-MOV-01 · 3D movement/dash/camera/occlusion in greybox · M
- **Lead:** Gameplay/Combat (roles/04) · **Playbooks:** 01 §2,3,6,7; 25 §8
- **Work:** Camera-relative move, dash+i-frames, collision/nav, follow rig
  (locked pitch), occlusion fade (2-of-3 rays ~0.2 s), bounds clamp.
- **Acceptance:** Capture: no camera/character clipping through test
  geometry; screen-up = away from camera; lamp posts don't trigger fade.
- **QC:** Level/Town (roles/03) + Test/QC. **Deps:** P0-CAM-01, P0-LVL-01. **Batch 3.**

### P1-RIG-01 · Elyra first rig + blockout animation set · L
- **Lead:** Rig/Animation (roles/08) · **Playbooks:** 05, 02 §9, 25
- **Work:** Rigify metarig→export skeleton (single root, deform only,
  ≤4 influences), cloak 4×4 + scarf/hair chains, shard layer separate;
  blockouts: idle/run/dash/Dual-Blades attack 1 (slice list prep §5).
  Blender→GLB→Blazium import pipeline v1 written down.
- **Acceptance:** Second agent repeats import from written steps; weights
  pass stress poses (dash lean, windup) in capture; stride-matched run.
- **QC:** Character Art (roles/05) + Test/QC; maker does not self-QC.
  **Deps:** P0-ELY-01. **Batch 3.**

### P1-ENM-01 · One enemy + telegraph + token director prototype · M
- **Lead:** Gameplay/Combat (roles/04) · **Playbooks:** 07, 25 §9, 17
- **Work:** Corrupted remnant FSM idle→windup→active→recovery, shared
  telegraph marker family, token cap ≤6/≤3, soft auto-aim, hit/hurt/death
  → sanctuary respawn loop stub.
- **Acceptance:** 60 fps recording frame-count proves ≥0.45 s telegraph;
  cap enforced under stress spawn; fresh tester kills enemy unaided.
- **QC:** Test/QC (roles/11). **Deps:** P0-CMB-01, P1-MOV-01. **Batch 3.**

### P1-TCH-01 · Touch controls prototype (mobile-only) · M
- **Lead:** UI/UX (roles/09) · **Playbooks:** 29 §2, 16
- **Work:** Floating joystick, Attack/Dash/skills/Ultimate/Form layout per
  prep §4.3 sizes, safe areas, contextual dimming, multi-touch; dialogue/
  pause stubs. No desktop-first layout.
- **Acceptance:** Targets ≥48 dp, gaps ≥8 dp, Ultimate outside mash arc;
  tested at 16:9/19.5:9/20:9 captures; press acknowledged same frame.
- **QC:** Test/QC (roles/11); device feel verdict Neonyne (gate).
  **Deps:** P0-AUD-01 (reuse verdict). **Batch 3.**

### P1-AND-01 · Android smoke build (boot + greybox run) · M
- **Lead:** Performance/Release (roles/12) · **Playbooks:** 29 §3–4, 08, 28
- **Work:** Blazium 0.9.149 matching templates (never Godot templates),
  export greybox slice, boot + run on emulator/available device path,
  frame-time + draw/tris snapshot vs prep §4.3 budgets. **No publish/send**
  without Neonyne go.
- **Acceptance:** Build boots, greybox playable, numbers recorded honestly;
  instant-close trap checked (template version) before gameplay debugging.
- **QC:** Test/QC (roles/11); device verdict Neonyne. **Deps:** P0-REN-01,
  P1-MOV-01. **Batch 3.**

### P1-QC-01 · P1 exit verification (independent) · S
- **Lead:** Test/QC (roles/11) · **Playbooks:** 27, 10, roadmap draft P1 gate
- **Work:** Verify every P1 exit criterion PASS/FAIL/NOT RUN with evidence:
  fresh-tester loop, telegraph read, no clipping, pipeline repeatability,
  in-engine FPS + Android smoke. Makers supply evidence, QC judges.
- **Acceptance:** Gate report published to coordinator; NOT RUN counted as
  not passed; kill/pivot trigger assessed explicitly.
- **QC:** Coordinator (roles/01) countersigns; QC maker ≠ feature makers.
  **Deps:** all Batch 3. **Batch 4.**

**P1 exit gate:** all criteria PASS. Kill/pivot: combat unreadable/unfun
after agreed iterations, or rig/pipeline not repeatable → stop, rework
approach before any final-quality art. Do not rescue with content.

## Standing rules for every ticket
- Name playbook + role in the agent brief; checklist → ticket items.
- Report PASS / FAIL / NOT RUN / BLOCKED honestly; one coordinator digest.
- Benchmark ≥3 reference games for substantial work.
- Gates needing explicit Neonyne go: publish/send/spend, canon/identity,
  listening/device verdicts, resume-after-stop.
- Delete non-needed material (hash/reference-verified, reported); canon/
  unique source protected. GitHub milestone mirror only, approval per push.
