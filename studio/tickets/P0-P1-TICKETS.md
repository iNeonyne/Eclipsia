# P0–P1 Tickets — Eclipsia Autonomous Studio

> Prep only (2026-12-27). No ticket here authorises publish/spend/send,
> canon/identity change, or mass production/integration beyond its own
> scope. **Maker ≠ QC for code/proof on every ticket** (independent code QC;
> **no independent art-QC gate** — art = maker checks + Neonyne look/
> identity verdict; listening/device verdicts = Neonyne). **HD-2D (direction lock 2026-12-28):** detailed 2D cast 256x384, 8-dir guaranteed / 16-dir stretch, isometric 3D town, mobile-only Android, Blazium 0.9.149/GDScript, 12 white shards as separate 2D sprites. Pixel Snapper banned; Unfaker allowed. QC: independent code QC, **no independent art-QC gate**, user (Neonyne) look verdict. Tool status: see `workflows/BOUNDARIES.md` Tool Status (single source; do not restate installed/not-installed lists here). Repo layout: `art/ docs/ game/ story/ studio/ tools/ workflows/`. Sizes S/M/L are relative planning
> guesses, replaced by measured slice velocity. Playbooks in
> `workflows/`; roles in `workflows/roles/`.
> Slice scope/bounds/budgets: `../06-VERTICAL-SLICE-PREP.md`.

> **Mandatory fields (binding 2026-12-28, see `../05-TICKET-SYSTEM.md`):**
> every new/Ready ticket below must add verbatim labels `ID`, `Lane`, `Title`, `Status`,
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
- **QC:** Texture/Material (roles/06) look check + Test/QC. **Deps:** none. **Batch 1.**

### P0-TEX-01 · Texel density + sampling lock · S
- **Lead:** Texture/Material (roles/06) · **Playbooks:** 04, 03, 24 §5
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

---

## Cycle 2 tickets (2026-12-28, design/roadmap + docs/continuity)
> Ranked next-cycle tickets after game cycle 1 (HEAD `123a049`). Every ticket carries all mandatory fields verbatim (`../05-TICKET-SYSTEM.md`). Locks: HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, black cloth gloves with gold trim kept (variant C combat gown/high-slit layered skirt/thigh boots/light armour/less arm armour, white crystals never purple; replaces skin-hands lock, LEDGER D15; android cues D16 (options 1+2: full-health subtle seams, gold ear units, ring irises, sternum port; hurt = left chassis damage reveal; ceramic doll option 3 NOT chosen)), navy is a violation (none in new work), Pixel Snapper banned/Unfaker allowed, no art-QC gate (Neonyne look verdict), strictly-final art 0, Gate 1A 0/2 Ch1 NOT READY. Evidence: `../evidence/*-2026-12-28/`; decisions: `../LEDGER.md` §2 + `../DECISION-PROPOSALS-CYCLE2-2026-12-28.md`. BLOCKED tickets do not start until their Neonyne decision lands. **Cycle-2 outcome sync:** C2-AUDIO-01/C2-UI-01/C2-QUEST-01 DONE headless (listening/device/human NOT RUN), integrator list complete, full Autowork PASS 520/37,890/0 (supersedes interim 516/15), residency FAIL 2,063.85 vs 80, APK FAIL config (build-tools 36 missing), town collision PASS headless, character audit FAILs. Committed Playbook counts 120/18/32 + 120 routes; parallel `workflows/` wave mid-sync uncommitted, not cited as committed.

### C2-RES-01 · Residency shipping-set decision + export-exclude pack
- **ID:** C2-RES-01
- **Lane:** Studio Production
- **Title:** Residency shipping-set decision + export-exclude pack
- **Status:** BLOCKED
- **Priority:** Critical
- **Owner:** Performance/Release (role 12)
- **Reviewer:** Test/QC (role 11), maker != reviewer
- **Outcome:** Shipped texture set fits residency budget so G6 can go green
- **Why:** Truth FAIL: worst resident 1,368/2,064 MiB vs 80 hard; alternate Elyra sets ~1,012 MiB co-shipped
- **Scope IN:** Decision pack + (after Neonyne go) export-exclude filters, .import commit/exclude per set, mipmap fixes, page-split/dedupe list
- **Scope OUT:** Any asset edit/deletion or .import staging before Neonyne approval (D13); art rework
- **Dependencies:** LEDGER D13 Neonyne approval; EF9 cast pick informs shipping set
- **Affected paths:** game/export_presets.cfg, game/assets/**/.import (only after go), studio/evidence/
- **Touch map:** allowed: audit/report files | forbidden: assets/.import/export presets pre-approval | escalation: Neonyne D13
- **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, black cloth gloves with gold trim kept (variant C combat gown/high-slit layered skirt/thigh boots/light armour/less arm armour, white crystals never purple; replaces skin-hands lock, LEDGER D15; android cues D16 (options 1+2: full-health subtle seams, gold ear units, ring irises, sternum port; hurt = left chassis damage reveal; ceramic doll option 3 NOT chosen)), navy is a violation (none in new work), Pixel Snapper banned/Unfaker allowed, no art-QC gate (Neonyne look verdict), strictly-final art 0, Gate 1A 0/2 Ch1 NOT READY.
- **Risks:** Excluding a runtime-referenced set breaks scenes; candidate sets mistaken for final
- **Playbooks/roles/skills:** Playbooks 41, 24, 58; roles 12, 11
- **Acceptance criteria:** Residency audit worst resident <=80 MiB hard (target <=64) on frozen tree; no missing-texture errors in import/playthrough; shipped sets listed
- **Test-first plan:** Residency audit mutation checks first (already PASS); add shipped-set assertion test before excluding
- **Verification commands:** python3 game/tools/residency_audit.py; game/tools/proof_ladder.sh
- **Evidence:** studio/evidence/perf-2026-12-28/, truth-2026-12-28/; new evidence dir per run
- **Budget:** M; reserve for independent QC + digest; max 2 repair rounds
- **Rollback/checkpoint:** Config-only revert; no asset deletion without hash-verified report
- **Independent review verdict:** NOT RUN (reviewer != maker; art = maker checks + Neonyne look verdict)
- **Final status:** BLOCKED — awaiting Neonyne decision named in Dependencies

### C2-TRUTH-02 · Frozen-tree truth rerun on post-cycle1 HEAD
- **ID:** C2-TRUTH-02
- **Lane:** Studio Production
- **Title:** Frozen-tree truth rerun on post-cycle1 HEAD
- **Status:** READY — interim suite PASS, frozen rerun owed
- **Priority:** Critical
- **Owner:** Test/QC (role 11)
- **Reviewer:** Coordinator (role 01) countersign; makers supply evidence only
- **Outcome:** One frozen verdict for Autowork/residency/route/draws on current HEAD
- **Why:** Pin fixed after frozen run; full suite on 123a049 NOT RUN; exit leaks remain
- **Scope IN:** Freeze tree, rerun import/Autowork/playthrough/residency/perf, report leaks honestly
- **Scope OUT:** Fixing failures inside this ticket (queue as new tickets); device/APK claims
- **Dependencies:** C2-RES-01 for residency green; can run before it to re-baseline FAIL
- **Affected paths:** studio/evidence/ (new dated dir), studio/CURRENT.md, LEDGER.md, GATE-MAP.md
- **Touch map:** allowed: evidence + studio status docs | forbidden: game code/assets, workflows/ | escalation: coordinator on FAIL
- **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, black cloth gloves with gold trim kept (variant C combat gown/high-slit layered skirt/thigh boots/light armour/less arm armour, white crystals never purple; replaces skin-hands lock, LEDGER D15; android cues D16 (options 1+2: full-health subtle seams, gold ear units, ring irises, sternum port; hurt = left chassis damage reveal; ceramic doll option 3 NOT chosen)), navy is a violation (none in new work), Pixel Snapper banned/Unfaker allowed, no art-QC gate (Neonyne look verdict), strictly-final art 0, Gate 1A 0/2 Ch1 NOT READY.
- **Risks:** Cold import ~615s; parallel lanes moving tree invalidates freeze
- **Playbooks/roles/skills:** Playbooks 57, 58, 27; roles 11, 12
- **Acceptance criteria:** Every rung PASS/FAIL/NOT RUN with exact commands on named frozen HEAD; suite count + leaks stated; no gate upgraded on partial
- **Test-first plan:** N/A test-first (verification ticket); mutation-check residency audit before trusting green
- **Verification commands:** game/tools/run_blazium.sh import; game/tools/proof_ladder.sh; python3 game/tools/residency_audit.py
- **Evidence:** New studio/evidence/truth-<date>/ with logs
- **Budget:** M; reserve for digest; import ceiling 1200s
- **Rollback/checkpoint:** Evidence-only; revert doc updates if freeze invalidated
- **Independent review verdict:** NOT RUN (reviewer != maker; art = maker checks + Neonyne look verdict)
- **Final status:** NOT RUN (frozen) — interim full Autowork PASS 520/37,890/0 after integrator wiring (supersedes 516/15) on moving tree; residency FAIL 2,063.85 vs 80; frozen-tree rerun still owed
- **Cycle-2 outcome:** Evidence `../evidence/integrator-cycle2/`, `../evidence/release-cycle2/`.

### C2-EF9-01 · EF9 A/B ranking pack (density/outline/grounding/palette/scale)
- **ID:** C2-EF9-01
- **Lane:** Studio Production
- **Title:** EF9 A/B ranking pack (density/outline/grounding/palette/scale)
- **Status:** READY
- **Priority:** High
- **Owner:** Character Art + Prop/Environment (roles 05/06)
- **Reviewer:** Neonyne look verdict (no art-QC gate); Test/QC for metrics
- **Outcome:** Neonyne can rank cast-in-town variants and lock density/scale before P3 mass repaint
- **Why:** Elyra reads flat in Briarford; door 0.90H vs EF6 1.15-1.35H; 64px/m town superseded
- **Scope IN:** Real-renderer A/B arms per Playbook 04 EF1-EF8 inputs, phone-size captures, locate/silhouette/blind belongs-vs-pasted protocol
- **Scope OUT:** Mass repaint/rescale before ranking; final-art claims; navy in any arm
- **Dependencies:** Cycle1 env-fit code (landed); Elyra candidate set
- **Affected paths:** game/scripts/hd2d/ (probe only), studio/evidence/; captures candidate-only
- **Touch map:** allowed: probe/capture/evidence | forbidden: production asset repaint, workflows/ | escalation: Neonyne verdict gate
- **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, black cloth gloves with gold trim kept (variant C combat gown/high-slit layered skirt/thigh boots/light armour/less arm armour, white crystals never purple; replaces skin-hands lock, LEDGER D15; android cues D16 (options 1+2: full-health subtle seams, gold ear units, ring irises, sternum port; hurt = left chassis damage reveal; ceramic doll option 3 NOT chosen)), navy is a violation (none in new work), Pixel Snapper banned/Unfaker allowed, no art-QC gate (Neonyne look verdict), strictly-final art 0, Gate 1A 0/2 Ch1 NOT READY.
- **Risks:** Desktop ranking mistaken for device pass; arms drift from locks (black cloth gloves/gold trim, variant C outfit, 12 shards)
- **Playbooks/roles/skills:** Playbooks 04, 01, 31, 120; roles 05, 06, 07
- **Acceptance criteria:** Ranked arms + measured EF1-EF8 inputs filed; Neonyne verdict recorded; EF9 device leg stays NOT RUN until POCO run
- **Test-first plan:** Headless env-fit metrics tests first (153 asserts PASS cycle1); extend per arm
- **Verification commands:** Blazium headless env-fit suite via game/tools/run_blazium.sh; capture read-back
- **Evidence:** studio/evidence/hd2d-envfit-2026-12-28/ + new EF9 pack
- **Budget:** L split into arms; reserve for Neonyne review round
- **Rollback/checkpoint:** Probe-only changes revert cleanly; no production surfaces touched
- **Independent review verdict:** NOT RUN (reviewer != maker; art = maker checks + Neonyne look verdict)
- **Final status:** NOT RUN — not started

### C2-AUDIO-01 · Audio emitter registry events + wiring (per-archetype/boss/skill/sanctuary)
- **ID:** C2-AUDIO-01
- **Lane:** Studio Production
- **Title:** Audio emitter registry events + wiring (per-archetype/boss/skill/sanctuary)
- **Status:** DONE (headless; listening NOT RUN)
- **Priority:** High
- **Owner:** Audio (role 10)
- **Reviewer:** Test/QC (role 11); listening = Neonyne NOT RUN
- **Outcome:** Combat/sanctuary actions emit their authored cues through the registry
- **Why:** Emitter gaps FAIL cycle1: cues exist, no registry events/emitters; dispatching unregistered events is silent
- **Scope IN:** Registry events + gameplay emitters for listed gap cues; HUD volume persistence gap fix if in scope files
- **Scope OUT:** New audio assets; mix/listening verdicts; direct play_cue bypassing registry
- **Dependencies:** Audio evidence gap list; integrator main scope coordination
- **Affected paths:** game/scripts/audio/, game/scripts/main_3d.gd (integrator-owned hunks), related tests
- **Touch map:** allowed: audio registry/emitters/tests | forbidden: assets, workflows/ | escalation: integrator for main hunks
- **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, black cloth gloves with gold trim kept (variant C combat gown/high-slit layered skirt/thigh boots/light armour/less arm armour, white crystals never purple; replaces skin-hands lock, LEDGER D15; android cues D16 (options 1+2: full-health subtle seams, gold ear units, ring irises, sternum port; hurt = left chassis damage reveal; ceramic doll option 3 NOT chosen)), navy is a violation (none in new work), Pixel Snapper banned/Unfaker allowed, no art-QC gate (Neonyne look verdict), strictly-final art 0, Gate 1A 0/2 Ch1 NOT READY.
- **Risks:** Double-emission with existing telegraph cues; polyphony on device unproven
- **Playbooks/roles/skills:** Playbooks 16 (UI/audio pointers), 58; roles 10, 11
- **Acceptance criteria:** Every gap cue has registry event + emitter + test; unknown-event silence impossible for listed cues; headless suites PASS
- **Test-first plan:** Write failing emitter tests per cue family first
- **Verification commands:** Blazium --aw-file audio suites via game/tools/run_blazium.sh
- **Evidence:** studio/evidence/audio-2026-12-28/ + new logs
- **Budget:** M; reserve QC + digest
- **Rollback/checkpoint:** Registry additions are additive; revert per family
- **Independent review verdict:** NOT RUN (reviewer != maker; art = maker checks + Neonyne look verdict)
- **Final status:** DONE headless cycle 2 — registry 19→80 events, 79/79 one-shot cues, wired in `main_3d` by integrator; full Autowork PASS 520/37,890/0. Listening/mix/phone NOT RUN; no-flow rows (sanctuary menu, shield_block, analysis, pool, wood) honestly unwired
- **Cycle-2 outcome:** Audio lane tests ran in a scratch harness (byte-identical copies; real-tree run NOT RUN by that lane) — real-tree evidence is integrator wiring + full-suite PASS. Evidence: `../evidence/audio-cycle2/`, `../evidence/integrator-cycle2/`. Independent QC owed.

### C2-UI-01 · Settings completion: text_speed interface + stick-only joystick opacity
- **ID:** C2-UI-01
- **Lane:** Studio Production
- **Title:** Settings completion: text_speed interface + stick-only joystick opacity
- **Status:** DONE (headless; device NOT RUN)
- **Priority:** Normal
- **Owner:** UI/UX (role 09)
- **Reviewer:** Test/QC (role 11); device feel NOT RUN
- **Outcome:** Every pause setting visibly does what it says on touch
- **Why:** text_speed stored but DialogueBox has no interface; joystick_opacity dims whole cluster
- **Scope IN:** DialogueBox set_text_speed/text_speed interface; joystick-only opacity property; settings round-trip tests
- **Scope OUT:** New settings; device verdicts; desktop layout
- **Dependencies:** Integrator settings consumers (landed cycle1)
- **Affected paths:** game/scripts/dialogue.gd, game/scripts/ui/, game/scenes/ui/mobile_hud.gd, tests
- **Touch map:** allowed: UI/dialogue interface + tests | forbidden: assets, workflows/ | escalation: coordinator if HUD layout changes
- **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, black cloth gloves with gold trim kept (variant C combat gown/high-slit layered skirt/thigh boots/light armour/less arm armour, white crystals never purple; replaces skin-hands lock, LEDGER D15; android cues D16 (options 1+2: full-health subtle seams, gold ear units, ring irises, sternum port; hurt = left chassis damage reveal; ceramic doll option 3 NOT chosen)), navy is a violation (none in new work), Pixel Snapper banned/Unfaker allowed, no art-QC gate (Neonyne look verdict), strictly-final art 0, Gate 1A 0/2 Ch1 NOT READY.
- **Risks:** Reveal-speed change breaks dialogue timing tests; opacity hides hit feedback
- **Playbooks/roles/skills:** Playbooks 16, 29; roles 09, 11
- **Acceptance criteria:** text_speed changes reveal rate measurably in test; opacity affects stick only, hit areas unchanged; dp floors still PASS
- **Test-first plan:** Failing interface tests first (speed tiers, opacity scope)
- **Verification commands:** Blazium --aw-file UI lane suite via game/tools/run_blazium.sh
- **Evidence:** studio/evidence/ui-touch-2026-12-28/ + new logs
- **Budget:** S; reserve QC
- **Rollback/checkpoint:** Interface additions backward-compatible; revert per setting
- **Independent review verdict:** NOT RUN (reviewer != maker; art = maker checks + Neonyne look verdict)
- **Final status:** DONE headless cycle 2 — text_speed interface, stick-only joystick opacity, volume persistence; full Autowork PASS 520/37,890/0. Device touch/feel NOT RUN
- **Cycle-2 outcome:** Evidence `../evidence/ui-cycle2/` (6 tests/36 asserts + regressions PASS). Independent QC owed.

### C2-QUEST-01 · Second Bowl abandon initiation UI + Alba routing UX confirm
- **ID:** C2-QUEST-01
- **Lane:** Studio Production
- **Title:** Second Bowl abandon initiation UI + Alba routing UX confirm
- **Status:** DONE (headless; human UX NOT RUN)
- **Priority:** Normal
- **Owner:** Gameplay/Combat + UI/UX (roles 04/09)
- **Reviewer:** Test/QC (role 11); canon/UX call = coordinator/Neonyne if disputed
- **Outcome:** Player can abandon/reaccept Second Bowl in game, not only via state machine
- **Why:** Routing from abandoned state landed; no player-facing abandon call site/UI exists
- **Scope IN:** Abandon initiation in journal/dialogue UI, confirm prompt, routing tests incl. load reset behaviour
- **Scope OUT:** New quest content/dialogue canon; Ch2 dialogue invention
- **Dependencies:** Quest/integrator routing (landed cycle1)
- **Affected paths:** game/scripts/ui/, game/scripts/quest_second_bowl.gd (call sites), tests
- **Touch map:** allowed: UI call sites + tests | forbidden: dialogue data canon edits, assets | escalation: Neonyne if authored lines change
- **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, black cloth gloves with gold trim kept (variant C combat gown/high-slit layered skirt/thigh boots/light armour/less arm armour, white crystals never purple; replaces skin-hands lock, LEDGER D15; android cues D16 (options 1+2: full-health subtle seams, gold ear units, ring irises, sternum port; hurt = left chassis damage reveal; ceramic doll option 3 NOT chosen)), navy is a violation (none in new work), Pixel Snapper banned/Unfaker allowed, no art-QC gate (Neonyne look verdict), strictly-final art 0, Gate 1A 0/2 Ch1 NOT READY.
- **Risks:** Alternating-talk UX confuses players; accidental abandon without confirm
- **Playbooks/roles/skills:** Playbooks 98, 16; roles 04, 09, 11
- **Acceptance criteria:** Abandon/reaccept reachable in UI with confirm; once-only reward intact; headless quest suites PASS
- **Test-first plan:** Failing UI-flow tests first (abandon -> reaccept -> complete)
- **Verification commands:** Blazium --aw-file quest/dialogue suites via game/tools/run_blazium.sh
- **Evidence:** studio/evidence/quest-2026-12-28/, integrator-2026-12-28/
- **Budget:** S; reserve QC
- **Rollback/checkpoint:** UI call site removal restores prior behaviour; save state unchanged
- **Independent review verdict:** NOT RUN (reviewer != maker; art = maker checks + Neonyne look verdict)
- **Final status:** DONE headless cycle 2 — abandon initiation UI (two-tap confirm) + `quest_abandon_requested` consumer wired in `main_3d` by integrator; full Autowork PASS 520/37,890/0. Fresh-player UX NOT RUN
- **Cycle-2 outcome:** Evidence `../evidence/ui-cycle2/`, `../evidence/integrator-cycle2/`. Independent QC owed.

### C2-CONSUME-01 · Consumable model implementation (per D1 decision)
- **ID:** C2-CONSUME-01
- **Lane:** Studio Production
- **Title:** Consumable model implementation (per D1 decision)
- **Status:** BLOCKED
- **Priority:** High
- **Owner:** Gameplay/Combat (role 04)
- **Reviewer:** Test/QC (role 11); Neonyne model + canon name gate
- **Outcome:** Fresh player can recover mid-route under the approved healing model
- **Why:** Field healing refused, model undecided; blocks slice fairness/G1; proposal filed cycle2
- **Scope IN:** Implement approved model only (recommended: capped refillable flask, sanctuary/cooking refill, ult-debt ceiling respected, touch button >=48dp, save charges, tutorial beat)
- **Scope OUT:** Shop/farmable potions, regen gear, revive items, invented canon name/flavour
- **Dependencies:** LEDGER D1 Neonyne decision (model + name); proposals file
- **Affected paths:** game/scripts/systems/, game/scripts/ui/, save state, tests
- **Touch map:** allowed: systems/UI/tests after D1 | forbidden: canon text invention, assets pre-approval | escalation: Neonyne D1
- **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, black cloth gloves with gold trim kept (variant C combat gown/high-slit layered skirt/thigh boots/light armour/less arm armour, white crystals never purple; replaces skin-hands lock, LEDGER D15; android cues D16 (options 1+2: full-health subtle seams, gold ear units, ring irises, sternum port; hurt = left chassis damage reveal; ceramic doll option 3 NOT chosen)), navy is a violation (none in new work), Pixel Snapper banned/Unfaker allowed, no art-QC gate (Neonyne look verdict), strictly-final art 0, Gate 1A 0/2 Ch1 NOT READY.
- **Risks:** Healing trivialises boss/ult floor; charge economy untested on device
- **Playbooks/roles/skills:** Playbooks 96, 78, 48; roles 04, 18, 11
- **Acceptance criteria:** Approved parameters implemented + tested (charges, interrupt, ceiling, refill, death refill, save round-trip); playtest falsifiers recorded
- **Test-first plan:** Failing tests per rule first (ceiling, interrupt-spends-charge, refill points)
- **Verification commands:** Blazium --aw-file systems/quest suites via game/tools/run_blazium.sh
- **Evidence:** DECISION-PROPOSALS-CYCLE2-2026-12-28.md D1; new evidence dir
- **Budget:** M; reserve QC + playtest digest
- **Rollback/checkpoint:** Feature-flag/model constant revert to refused field healing
- **Independent review verdict:** NOT RUN (reviewer != maker; art = maker checks + Neonyne look verdict)
- **Final status:** BLOCKED — awaiting Neonyne D1; pre-built candidates behind `consumable_model_override` flag (`CONSUMABLE_MODEL="undecided"`, production refusal unchanged) acknowledged, not pre-empting Neonyne

### C2-S23-01 · S2/S3 crystal-milestone source (per D12 decision)
- **ID:** C2-S23-01
- **Lane:** Studio Production
- **Title:** S2/S3 crystal-milestone source (per D12 decision)
- **Status:** BLOCKED
- **Priority:** Normal
- **Owner:** Gameplay/Combat (role 04)
- **Reviewer:** Test/QC (role 11); Neonyne canon beats gate
- **Outcome:** S2/S3 unlock from authored crystal milestones, fail-closed otherwise
- **Why:** S2/S3 locked: milestone state has no save source (flagged, not invented)
- **Scope IN:** Approved source shape (recommended: versioned crystal_milestones save field, idempotent grant API, derive in can_use_skill, migration/backfill per decision)
- **Scope OUT:** Inventing milestone beats/chapters/names; grind/counter unlocks; chapter-number backfill without approval
- **Dependencies:** LEDGER D12 Neonyne decision (beats + source + backfill)
- **Affected paths:** game/scripts/quest_second_bowl.gd (derivation), save state, HUD locked state, tests
- **Touch map:** allowed: derivation/save/tests after D12 | forbidden: canon invention, assets | escalation: Neonyne D12
- **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, black cloth gloves with gold trim kept (variant C combat gown/high-slit layered skirt/thigh boots/light armour/less arm armour, white crystals never purple; replaces skin-hands lock, LEDGER D15; android cues D16 (options 1+2: full-health subtle seams, gold ear units, ring irises, sternum port; hurt = left chassis damage reveal; ceramic doll option 3 NOT chosen)), navy is a violation (none in new work), Pixel Snapper banned/Unfaker allowed, no art-QC gate (Neonyne look verdict), strictly-final art 0, Gate 1A 0/2 Ch1 NOT READY.
- **Risks:** Renamed IDs silently re-lock skills; old saves corrupt on schema bump
- **Playbooks/roles/skills:** Playbooks 49, 98; roles 04, 11
- **Acceptance criteria:** Grant idempotent/once-only; save round-trip + old-save load PASS; unknown ID locked; HUD reflects state
- **Test-first plan:** Failing tests first (grant, migration, unknown-ID lock)
- **Verification commands:** Blazium --aw-file quest/integrator suites via game/tools/run_blazium.sh
- **Evidence:** DECISION-PROPOSALS-CYCLE2-2026-12-28.md D12; quest/integrator evidence
- **Budget:** S; reserve QC
- **Rollback/checkpoint:** Schema version gate; empty list = current locked behaviour
- **Independent review verdict:** NOT RUN (reviewer != maker; art = maker checks + Neonyne look verdict)
- **Final status:** BLOCKED — awaiting Neonyne D12 beats/backfill; `skill_milestones` save shape pre-built + `story_unlocks` reads it (all-zero = locked, no beats invented) acknowledged, not pre-empting Neonyne; ShardForms read owed

### C2-PLACE-01 · Placeholder inventory + Q-8 border register/heatmap
- **ID:** C2-PLACE-01
- **Lane:** Studio Production
- **Title:** Placeholder inventory + Q-8 border register/heatmap
- **Status:** READY
- **Priority:** High
- **Owner:** Level/Town + Docs/Continuity (roles 03/13)
- **Reviewer:** Test/QC (role 11)
- **Outcome:** Every placeholder and West border is listed, owned, and measurable (G2/G9/G10 inputs)
- **Why:** No placeholder inventory or border register exists; G9/G10 NOT RUN, G1A-P item 1 FAIL
- **Scope IN:** Inventory of candidate/placeholder sets with shipped/final status, border register, cadence heatmap data, uncoached probe protocol
- **Scope OUT:** Replacing placeholders with final art; navy dressing; gate upgrades
- **Dependencies:** C2-RES-01 shipped-set list; C2-EF9-01 ranking for repaint scope
- **Affected paths:** studio/ (inventory/register docs), studio/evidence/
- **Touch map:** allowed: studio docs/evidence | forbidden: assets, game code, workflows/ | escalation: Neonyne look verdicts
- **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, black cloth gloves with gold trim kept (variant C combat gown/high-slit layered skirt/thigh boots/light armour/less arm armour, white crystals never purple; replaces skin-hands lock, LEDGER D15; android cues D16 (options 1+2: full-health subtle seams, gold ear units, ring irises, sternum port; hurt = left chassis damage reveal; ceramic doll option 3 NOT chosen)), navy is a violation (none in new work), Pixel Snapper banned/Unfaker allowed, no art-QC gate (Neonyne look verdict), strictly-final art 0, Gate 1A 0/2 Ch1 NOT READY.
- **Risks:** Inventory goes stale as lanes land; candidate labelled final by drift
- **Playbooks/roles/skills:** Playbooks 06, 50, 27; roles 03, 13, 11
- **Acceptance criteria:** Inventory complete vs shipped sets, zero unlisted placeholders on main route, border register covers West opening; counts reproducible by script
- **Test-first plan:** Script/count check first, then manual classification
- **Verification commands:** python3 game/tools/residency_audit.py (shipped sets); inventory count script in evidence
- **Evidence:** GATE-MAP G2/G9/G10; new studio inventory file
- **Budget:** M; reserve QC recount
- **Rollback/checkpoint:** Docs-only; supersede with dated revision
- **Independent review verdict:** NOT RUN (reviewer != maker; art = maker checks + Neonyne look verdict)
- **Final status:** NOT RUN — not started

### C2-NAVY-01 · Navy purge audit for new work + replacement decision pack — RETIRED (D21)
- **ID:** C2-NAVY-01
- **Lane:** Studio Production
- **Title:** Navy purge audit for new work + replacement decision pack
- **Status:** RETIRED / CANCELLED 2026-12-28 (cycle 11) — obsolete per LEDGER D21: no-blue rule removed, blue incl. navy allowed, stop navy purges, residual navy no longer FAIL. Do not start. D14 heraldry (warm ink-black/red/gold as applied) stands and is not reverted; any heraldry repaint is a fresh look decision. Historical fields below preserved as record, superseded where they call navy a violation.
- **Priority:** Normal
- **Owner:** Prop/Environment Art (incl. texture/material) + Docs (roles 06/13)
- **Reviewer:** Neonyne identity verdict (D14); no art-QC gate
- **Outcome:** No new work ships navy; replacement heraldry decision is teed up with options
- **Why:** Navy is now a violation; historical banners/canopy variants and docs still reference it
- **Scope IN:** Audit studio/game-facing references, classify historical-inventory vs new-work, options pack for replacement (no invented pick), maker conformance checklist
- **Scope OUT:** Asset repaints/deletions without approval; inventing replacement colour/heraldry
- **Dependencies:** LEDGER D14 for replacement; asset approval for any repaint
- **Affected paths:** studio/*.md, studio/tickets/; asset paths read-only audit
- **Touch map:** allowed: docs/audit | forbidden: asset edits, workflows/ | escalation: Neonyne D14
- **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, black cloth gloves with gold trim kept (variant C combat gown/high-slit layered skirt/thigh boots/light armour/less arm armour, white crystals never purple; replaces skin-hands lock, LEDGER D15; android cues D16 (options 1+2: full-health subtle seams, gold ear units, ring irises, sternum port; hurt = left chassis damage reveal; ceramic doll option 3 NOT chosen)), navy is a violation (none in new work), Pixel Snapper banned/Unfaker allowed, no art-QC gate (Neonyne look verdict), strictly-final art 0, Gate 1A 0/2 Ch1 NOT READY.
- **Risks:** Historical registry names treated as approval; replacement drifts in unapproved
- **Playbooks/roles/skills:** Playbooks 04, 30; roles 06, 13
- **Acceptance criteria:** Audit list complete with classification; new-work guidance navy-free; D14 options filed for Neonyne
- **Test-first plan:** Grep-based audit script/checklist first, rerun to zero new-work hits
- **Verification commands:** grep -R -i navy studio/ (classified output in evidence)
- **Evidence:** CURRENT/LEDGER D14; new audit evidence
- **Budget:** S; reserve Neonyne review
- **Rollback/checkpoint:** Docs-only; historical entries preserved as history
- **Independent review verdict:** NOT RUN (reviewer != maker; art = maker checks + Neonyne look verdict)
- **Final status:** RETIRED — purge obsolete per D21 (blue/navy allowed, residual navy not FAIL, no purge owed). Validator updated cycle 11 so blue/navy no longer FAIL/WARN (metrics only; evidence `../evidence/validator-cycle11/`, independent QC owed).
- **Cycle-2 outcome (historical, superseded by D21):** Character audit navy FAILs (shrine_keeper 27.83%, remnant banner 15.96%, messenger 8.53%, remnant_soldier 5.08%) — now inventory only, not violations. Evidence `../evidence/character-cycle2/`, `../evidence/town-cycle2/`.
- **Cycle-11 retirement:** Ticket retired in this sync; no audit/purge/repaint owed under this ticket. Elyra small glowing blue chest core is approved direction (D21); ear disc/fin/none + palette still pending Neonyne (D3).

### C2-BUILT-01 · Android export + BUILT read-back pack (no send/publish)
- **ID:** C2-BUILT-01
- **Lane:** Studio Production
- **Title:** Android export + BUILT read-back pack (no send/publish)
- **Status:** READY — export FAIL (config), retry after tool install
- **Priority:** High
- **Owner:** Performance/Release (role 12)
- **Reviewer:** Test/QC (role 11); send/publish = Neonyne go each time
- **Outcome:** A named APK builds from current tree and reads back verified (G7 input)
- **Why:** APK export FAIL (config) cycle 2 — build-tools 36.1.0 missing; device proof (Phase E) blocked behind it
- **Scope IN:** Blazium 0.9.149 matching templates, ARM64 export, hash/version/signer read-back, install/smoke evidence plan
- **Scope OUT:** Publish/send/upload, Play Store, Godot templates, signing-key invention
- **Dependencies:** C2-TRUTH-02 frozen tree preferred; D10 go for any send
- **Affected paths:** game/export_presets.cfg (read/verify), studio/evidence/; APK outside repo unless approved
- **Touch map:** allowed: export + evidence | forbidden: publish/send, assets, workflows/ | escalation: Neonyne D10
- **Canon/creative constraints:** HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, iso 3D town, mobile-only Android, Blazium 0.9.149, 12 shards, black cloth gloves with gold trim kept (variant C combat gown/high-slit layered skirt/thigh boots/light armour/less arm armour, white crystals never purple; replaces skin-hands lock, LEDGER D15; android cues D16 (options 1+2: full-health subtle seams, gold ear units, ring irises, sternum port; hurt = left chassis damage reveal; ceramic doll option 3 NOT chosen)), navy is a violation (none in new work), Pixel Snapper banned/Unfaker allowed, no art-QC gate (Neonyne look verdict), strictly-final art 0, Gate 1A 0/2 Ch1 NOT READY.
- **Risks:** Template version mismatch instant-close; residency FAIL makes APK huge (report, do not hide)
- **Playbooks/roles/skills:** Playbooks 29, 57; roles 12, 11
- **Acceptance criteria:** APK exists with read-back hash/version/signer, size reported vs residency FAIL, smoke plan filed; device install NOT RUN until device leg
- **Test-first plan:** Export preset/template version check first
- **Verification commands:** game/tools/run_blazium.sh (export rung if present) + read-back commands logged verbatim
- **Evidence:** New studio/evidence/built-<date>/
- **Budget:** M; reserve QC read-back
- **Rollback/checkpoint:** Delete local APK artefact; no repo state changed
- **Independent review verdict:** NOT RUN (reviewer != maker; art = maker checks + Neonyne look verdict)
- **Final status:** FAIL (config) cycle 2 — build-tools 36.1.0 missing (only 34.0.0), no SDK licences dir, adb blocked; no APK produced/sent. Install build-tools 36 + licences, then rerun export + read-back
- **Cycle-2 outcome:** Evidence `../evidence/release-cycle2/` (APK attempt log). Device install/smoke NOT RUN.
