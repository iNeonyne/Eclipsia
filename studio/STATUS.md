# Eclipsia Studio — STATUS

> Honest current state, 2026-12-27. Updated by coordinator each cycle;
> one digest, no per-agent spam. PASS / FAIL / NOT RUN / BLOCKED only —
> internal checks are never "Chapter 1 ready".

## Headline

- **Chapter 1: NOT READY. Gate 1A: 0/2 — NOT PASSED.**
- Direction (Neonyne, 2026-12-27): **3D isometric, pixel-style textures,
  mobile-only Android** (no desktop), Blazium/Godot, Blender modelling,
  Elyra crystal-shard combat, Briarford Chapter 1.
- Phase: **late Concept / early Pre-production for the 3D game.** The
  2D→3D pivot reset art pipeline, rig/animation, camera/readability and
  performance to unproven. Story outline (12 chapters) + reusable 2D-era
  systems exist; their reuse value is **unaudited** (ticket P0-AUD-01).
- **Strictly-final art: 0.** Everything visual is candidate/prototype
  until independent QC. Identity/look verdicts: Neonyne. Final-asset
  status: independent QC (makers never self-QC).

## Progress bars

```
Gate 1A      [░░░░░░░░░░] 0/2
Chapter 1    [░░░░░░░░░░] not ready — vertical slice not yet built
Research     [██████████] playbooks 01–74 + roles 01–18 + 31 tool files (2026-12-27)
Prototypes   [███░░░░░░░] candidate only (see below)
Device proof [░░░░░░░░░░] NOT RUN
```

## Done (evidence on disk)

- **Research done:** `~/workspace/workflows/` playbooks 01–84 (incl.
  01 iso camera, 02 character, 03 props, 04 pixel textures, 05 rig,
  06 town, 07 combat, 24 shader/lighting, 25 combat feel, 29 mobile-only)
  + `roles/` 01–18 + `tools/` 31 tool files + roadmap draft (P0 re-baseline
  → P2 vertical slice → Ch1 → device/RC; draft, not canon, no dates).
  Finder `find_playbook.py` / `ROUTER.md`: 83 task routes;
  newest synced batch: 75 puzzle, 76 status/poise, 77 targeting,
  78 cooking/rest, 79 restoration, 80 secrets, 81 factions, 82 vendors,
  83 front-end, 84 dev tools (all gates NOT RUN); prior 67–74 synced; 03/05/20 expanded; 06 game maps/map-making expanded (472→792 lines, MAP-1…MAP-8 NOT RUN) — all gates NOT RUN,
  weather + portraits + healing-item decisions open for Neonyne;
  story batch 62 chapter/arc, 63 arcs/antagonists, 64 scene craft,
  65 branching/endings, 66 narrative systems synced (Lead D, 66 with E),
  gates ARC/CHR/SCN/BRN/NAR NOT RUN; `BOUNDARIES.md`
  is the one-owner/no-duplicate rulebook (audit 2026-12-27).
- **New playbooks synced into the studio (2026-12-27):** 41 asset pipeline,
  42 interaction, 43 interiors/occlusion, 44 how-to-research, 45 vegetation,
  46 map/navigation, 47 ambient NPC, 48 balance, 49 skills/skill trees,
  50 isometric design, 51 icons, 52 rendering, 53 terrain/ground/roads/
  water, 54 hand-painted texture craft, 55 cutscene/dialogue staging,
  56 content authoring/data, 57 CI/headless automation, 58 QC,
  59 lore/worldbuilding, 60 character controller/physics/collision,
  61 enemy/creature roster; 13 writing/quests and 21 world design
  (124→995 lines) expanded. Lead ownership for 41–61 recorded in
  `01-ORG-AND-LEADS.md` §2. Research only — their gates (PHY/ROS/WLD)
  are NOT RUN until tickets execute them. Batch of ≥3 queues a Scout
  re-audit per BOUNDARIES cadence (next milestone).
- **Side quests expanded (2026-12-27):** Playbook 13 §4.8 deep dive (optional contract, reference take/adapt/reject, S/M/L scope tiers, Ch.1 portfolio proposal = Second Bowl + investigation/town-state/exploration/companion-lite, discovery channels, tired-shape redemption, tone portfolio, repeatables ban in Ch.1, production brief, gates SQ1–SQ8 NOT RUN). No new Playbook number; counts unchanged (74 topics). Writers own final Ch.1 slate; no canon changed.
- **Concept art production expanded (2026-12-27):** Playbook 30 §8A (exploration vs production reference, stage pipeline brief→thumbnails→value→variants→selection→sheet→handoff→capture, variant counts/axes/contact-sheet discipline, subject sheets incl. Elyra human/skin-hands undamaged + robotic damaged states, AI generation governance/provenance/batch caps, scorecard+ruling, gates CA1–CA6 NOT RUN). No new Playbook number; counts unchanged (74 topics, 73 routes). Subject owners unchanged (31/06/03/61/69/70).
- **Scout batch 75–84 added + synced (2026-12-27):** 10 new lean Playbooks (126–174 lines each, gates+checklists) filling scout-verified gaps — 75 puzzle, 76 status/elements/poise, 77 targeting/soft lock, 78 cooking/food/rest, 79 town restoration, 80 secrets/collectibles, 81 factions/standing, 82 vendors/shops/services, 83 front-end/game flow, 84 dev tools/debug gyms. Library now 84 topics (01–84) + 18 roles + 31 tool files, 83 finder routes; index/BOUNDARIES/ROUTER/studio counts/lead ownership (A:75/79/80, B:75/76/77/78, D:78/81/82/83, E:84) synced same change. All gates PZ/ST/TG/FD/RS/SC/FA/VD/FE/DV NOT RUN; proposals labelled, healing model + hidden dev keyboard still open. Batch of ≥3 queues Scout re-audit at next milestone (BOUNDARIES cadence).
- **Scout batch 85–89 added + synced (2026-12-27):** 5 new lean Playbooks filling scout-verified gaps — 85 traversal/movement verbs, 86 wildlife/ambient animals, 87 dynamic world events/ambushes, 88 minigames/challenge trials, 89 festivals/calendar. Library now 89 topics (01–89) + 18 roles + 31 tool files, 88 finder routes; index/BOUNDARIES/ROUTER/studio counts synced same change. All gates TV/WL/EV/MG/FS NOT RUN; proposals labelled. Rejected as owned/scattered: haptics (77/29), photo mode (defer), boss rush (inside 88, deferred). Batch of ≥3 queues Scout re-audit at next milestone.
- **ARPG/JRPG + foreshadowing expansion synced (2026-12-27):** 09 §13A genre position (JRPG story played as ARPG; "story-driven action RPG"; take/adapt/reject; gates GEN1–GEN3 NOT RUN), 13 §10A foreshadowing (ledger both ways, surface job, question-not-answer, one Aevon trace/chapter, Nia attachment-not-death; gates FS1–FS5 NOT RUN). README/BOUNDARIES/finder keywords + ROUTER regenerated (88 routes, both queries verified read-first); counts unchanged 89 topics.
- **Standing rule recorded (Neonyne, 2026-12-27): always update the
  studio as we add Playbooks.** Same-change sync checklist in
  `studio/README.md`, operating loop §2, org/RACI, workflows README
  how-to-use, and Scout role 17 §6 definition of done (index, ROUTER/
  finder, BOUNDARIES, studio counts/headers, ownership/RACI, STATUS,
  affected roadmap/tickets; Lead E checks; not synced = not done).
- **Playbook Scout role added (2026-12-27):** role 17 researches
  missing/useful playbooks, keeps the scored gap backlog (founding audit
  in `workflows/roles/17-playbook-scout.md` §8), reports to coordinator.
- **Game balance playbook + Balance Designer role added (2026-12-27):**
  `workflows/48-game-balance.md` (whole-game coherence: form/skill
  viability, degenerate loops, simulation/telemetry, gates B1–B7) +
  role 18 Balance Designer under Lead B with Lead E QC dotted line.
  Research only — no balance numbers in the game changed, device
  playtest NOT RUN.
- **Studio prep written:** `06-VERTICAL-SLICE-PREP.md` (Briarford
  street→plaza→shrine bounds proposal, Elyra rig/anim list, enemy/
  telegraph, camera/texel/renderer bake-offs, counted 48-deliverable
  asset list, risks) and `tickets/P0-P1-TICKETS.md` (15 tickets, batches,
  QC owner ≠ maker on each).
- **Project exists, untouched by this prep:** `~/workspace/Eclipsia-Godot`
  (Blazium 0.9.149/GDScript, legacy folder name). Verified 2026-12-27:
  `project.godot` renderer = `gl_compatibility` desktop+mobile,
  1280×720, `canvas_items`/`expand`; scenes/scripts/data present from
  2D-era candidate slice. Its README states Gate 1A not passed, Ch1 not
  done, art paused, device/visual verdicts NOT RUN. Prep docs only —
  nothing integrated, nothing broken.

## Prototypes (candidate, NOT final, NOT integrated)

| Prototype | State | Honest limits |
|---|---|---|
| Well v3 + stairs v3 `~/workspace/your_files/blender-practice-v3/` | Blender 5.2.4, GLB verified (well 237 meshes/30,916 tris/1.5 MB; stairs 164/17,296/913 KB), iso+front previews inspected | Practice remake; many separate meshes, bevel-heavy; procedural textures; no join/atlas/LOD/collision; no in-engine import test; no device proof |
| Elyra `~/workspace/your_files/elyra-blender/` | Procedural model + previews, identity elements present (white bob, red eyes, halo/ear units, purple scarf, cloak, shards) | Not 1:1, simplified face/hair/cloak, **no rig/animation**, no hand-painted UV texture; measuring reference only |

## Proof

- ✅ PASS: research playbooks/roles on disk; prototype GLB headers parsed;
  project existence/settings verified read-only.
- ❌ FAIL: Gate 1A (0/2). No 3D pipeline proven end-to-end.
- ⏸ NOT RUN: device/FPS/touch/thermal proof, playtest, visual-quality
  verdict, in-engine (Blazium) import of well/stairs/Elyra GLBs,
  camera/texel/renderer bake-offs, Android smoke build.
- 🚧 BLOCKED on decisions (internal, coordinator): camera pitch
  −30°/45° vs −26.57°; renderer Compatibility vs Mobile (gate G0);
  texel density (64 px/m primary candidate); Elyra height/atlas;
  Sword/Scythe in-slice or deferred. Canon/master reconciliation for
  3D + mobile-only still owed (canon wins until updated).

## Visual

No screenshots sent (Neonyne: off unless asked). Internal real-Blazium-
renderer capture is mandatory for visual work when tickets run; never
mock/PIL/concept substitutes. Blender previews above are prototype
evidence only, not in-game proof.

## Review

Independent QC has not passed any 3D asset as final. Next QC is ticket
P1-QC-01 at P1 exit; per-ticket QC owners are named in the ticket file
and are never the maker.

## Next cycle — Batch 1 (parallel, no dependencies)

1. **P0-AUD-01** reuse audit (Coordinator; QC Test/QC)
2. **P0-CAM-01** camera pitch bake-off (Level; QC Combat + Test/QC)
3. **P0-REN-01** renderer bake-off, gate G0 (Performance; QC Texture + Test/QC)
4. **P0-TEX-01** texel/sampling lock (Texture; QC Prop + Test/QC)
5. **P0-DOC-01** canon/master reconciliation note (Docs; QC Coordinator)

Then Batch 2 (kit/Elyra/combat/level specs) → Batch 3 P1 prototype
(movement, rig, enemy, touch, Android smoke) → Batch 4 independent
P1 exit QC → coordinator digest. No publish/spend/integration beyond
ticket scope; publish/send/spend, canon/identity, listening/device
verdicts and resume-after-stop need explicit Neonyne go. ETA: none
promised — velocity unknown until vertical slice is measured.

## Playbook sync 2026-12-27 (grass)

Playbook 45 expanded with §17 Grass production deep dive (581→903 lines):
geometry tufts primary, cards specialist, shell rejected; blade/tuft/patch
construction, mask density+height+tint, ground coupling, scatter/bake,
drawn-vs-visible chunk budget + shader collapse fix, player bend if
capture-clean, states, gates GR1–GR8 NOT RUN. Index/README, ROUTER/finder
keywords, BOUNDARIES vegetation row synced same change. No new Playbook
number, counts unchanged. Grass assets/shader/device proof NOT RUN.

## P0 Batch 1 — 2026-12-27 evening (coordinator digest: p0/BATCH1-DIGEST-2026-12-27.md)
- 5 leads parallel done: AUD PASS(QC owed), CAM PASS(QC owed) lock rec −35.264°/45°/ortho/12m, REN BLOCKED final lock (Mobile visual NOT RUN on VM, no Vulkan; Compatibility PASS; GPUParticles work on Compatibility — playbook correction owed), TEX PASS(QC owed) 64px/m Nearest-mipmap, DOC 64 conflicts + decisions D1–D7 for Neonyne.
- Concurrent deletion removed 115 non-reusable 2D files; live tree is donor library, no integrator; next: Node3D Main + frozen-tree test rerun. 171MB 2D PNGs remain (delete only if Neonyne names).
- Gate 1A 0/2, Ch1 not ready, device/playtest/listening NOT RUN. Next Batch 2: KIT/ELY/CMB/LVL.
- Independent QC Batch1: 5/5 PASS, 4 minor numeric/wording defects logged in digest, none blocking.

## Playbook sync 2026-12-27 (models QC)
Playbook 41 expanded §16 Model QC deep dive (950→1,623 lines, 3 research
tracks): three-kind QC split reconciling no-art-QC-gate with maker-never-
self-QC (objective auto / measured thresholds / Neonyne look verdict),
GEO/NRM/XFM/UV/TEX/MAT/COL/RIG/ANM defect catalogues with severities,
modular-kit manifold exception, UV stretch/texel/seam/bleed metrics,
ASTC-vs-lossless + ETC2 trap, LOD/collision/rig/animation QC, suffix +
.import-drift checks, glTF validator triage, capture matrix/Briarford
lineup/occlusion walk/grounding, visual defect catalogue, sampling
(100% unique), golden regression, seeded-defect calibration, evidence
pack. README/BOUNDARIES/finder/ROUTER synced same change; no new number,
counts unchanged. Validator/harness + all model-QC gates NOT RUN.

## Playbook sync 2026-12-27 (art QC)
Playbook 58 expanded §11A Art QC (1,008→1,421 lines, 3 research tracks):
no-art-QC-gate authority + decision-rights matrix (deterministic proof
re-run / code QC / maker conformance / Neonyne look), status vocabulary
blockout/candidate/production + expiry, staged maker self-check,
gold-standard + calibration batch, set evidence pack, colour/value/
density/readability measurement, FLIP/pixel-diff limits, AI-art
provenance, vision-judge protocol, feedback format, art defect taxonomy
+ owner escapes, house/tree acceptance shape. README/BOUNDARIES/finder/
ROUTER synced same change; no new number, counts unchanged. Flagged
contradictions for sync: 54 §17/§21.2, 51 §11.3, STATUS headline vs
no-gate ruling. All art-QC gates NOT RUN (no gold standards yet).

- 2026-12-27 story rewrite pass (Neonyne delegated): canon §36 added + inline contradiction fixes (Corvin lives Ch.9, Selene bounded knowledge, purpose protect/free/absorb, artificial beings post-Exodus, Garden Rows epilogue, 3D/mobile-only stale text, church-minimal/plaza/colour law operative), Ch.1 close hook rewritten, Ch.9 load relieved, Ch.2/Ch.5 strengthened, open-world story-state law + setup/payoff ledger. Narrative defects fixed in code/data (west-open writer, dead flag removed, NPC staging save whitelist). Owed: Node3D integrator wiring; dialogue walk/playtest NOT RUN.

## Playbook sync 2026-12-27 (colour palettes + NPC design)
Playbook 30 expanded §4.6–4.10 palette deep dive (710→846 lines) and
Playbook 31 expanded §7.4–7.11 NPC design deep dive (651→805 lines),
2 lean research tracks, no duplicates (30 owns palette, 31 owns NPC
identity/look/kit, 47 keeps behaviour/schedules). 30: OKLCH ramps +
shared value ladder, skin/hair undertone ramps, palette budgets
(master ~96–128 / region ~48–64 / texture ≤24) + role-token governance
+ off-palette audit, day/night/fog single-transform + purple-vs-navy
night risk, UI palette separate system, ΔE/phone testing gates.
31: NPC identity card want/verb/motif/voice, salient-tuple clone rules
+ Briarford kit math aligned to 47 tiers, diversity-in-one-family cast
matrix quotas, role-readability gate, NPC registry/naming, memory bits
not hearts, quest signalling without "!" flood, tier visual budgets.
README/BOUNDARIES/finder keywords/ROUTER synced same change; counts
unchanged (74 topics, 73 routes). All new gates NOT RUN (no populated
Briarford capture / palette audit yet); proposals labelled, canon
colour law unchanged.

## Playbook sync 2026-12-27 (animations)
Playbook 05 expanded §16A animation deep dive (925→1169 lines), 3 lean
research tracks, no duplicate (05 owns rig/animation craft+content, 25
feel/timing, 70 shard assembly, 47 NPC behaviour, 61 enemy jobs):
iso/mobile principles + silhouette gate, locomotion stride/phase law,
per-transition blend table + layer stack + tree architecture, procedural
lean/IK/look-at/springs, root-motion/retarget/library rules, non-combat
+ archetype NPC + enemy content, damage-state animation (skin hands
full health, robotic internals damaged), mocap adopt/reject + licence
ledger, review pack, animation perf tiers. Gates R10–R13 added, all
NOT RUN. README/BOUNDARIES/finder/ROUTER synced same change; counts
unchanged (84 topics, 83 routes).

## Playbook sync 2026-12-27 (rigs deep dive)
Playbook 05 expanded §16B rig deep dive (1169→1422 lines), 3 lean
research tracks, no duplicate (05 owns rig craft, 02 topology, 41
budgets/import, 61 enemy jobs, 70 shards): control-rig defaults
(arms FK/legs IK, snap+key switching, rotational poles, 4-space cap,
stretch ≤1.10×, foot_roll/curl properties incl. damaged-hand cap,
fixed constraint order, 1mm bake test), twist/roll/pivot placement,
LBS-only runtime (Preserve Volume/DQS + delta mush banned as
dependencies, author QC off), correctives/morph budgets + drivers,
numeric deformation sweep, creature rigs inside §2.3 caps (track
proposals above cap rejected), props pivot-only/no-skeleton default,
free-tool verdicts (Rigify route, Mixamo reference, AccuRIG verify,
Auto-Rig Pro paid/excluded), runtime IK caps (Elyra ≤3 solvers),
modular rig semver/migration. Gates R14–R17 added, all NOT RUN.
README/BOUNDARIES/finder/ROUTER synced same change; counts unchanged
(84 topics, 83 routes).

## Playbook sync 2026-12-27 (lighting deep dive)
Playbook 24 expanded §16 (769→887 lines): value-first/focal design,
practicals/light pools + temperature language, light as gameplay
information (telegraph floor, sanctuary beacon, corruption by
subtraction), region/interior lighting cards, placement + scene-lint
validator rules, golden captures, gates LT1–LT5 NOT RUN. Stale lines
fixed: GPUParticles3D do render on Compatibility (P0 capture),
camera 12 m shadow maths, G0 = Mobile primary/Compatibility fallback
BLOCKED pending device proof. README/BOUNDARIES/finder/ROUTER synced
same change; counts unchanged (84 topics, 83 routes).

- **P0 Batch 2 integrator+greybox (2026-12-27):** Node3D Main (camera -35.264/45/ortho12, Elyra capsule proto, dialogue/quest/save/HUD/touch guarded wiring) + PROTO Briarford greybox (street/plaza/shrine/orchard/ford, collision, markers). Independent QC PASS gdparse/import/headless-run; visual/device NOT RUN. Models needed: studio/p0/MODELS-NEEDED-CH1.md — P0 slice ~11 groups; top: Elyra rig+shards, remnant, cottage texture/LOD, inn, Alba cottage, shrine+crystal, tree pick, street props, ground set. Ch1 NOT READY, Gate1A 0/2.

## Playbook sync 2026-12-27 (concept art for 3D models)
Playbook 30 expanded §8B (1035→1218 lines): easy-to-model sheet —
appeal image vs model sheet, callout/orthographic turnaround/construction
pack by asset class, alignment guides/dimensions/separate Blender crops,
primary forms/parts list/layer-exploded/symmetry/depth, material callouts
+ geometry-vs-texture-vs-cut split, easy-to-model design rules, AI
view-drift audit, sheet layout template, blockout silhouette check, gates
CA7–CA10 NOT RUN. README/BOUNDARIES/finder/ROUTER synced same change;
counts unchanged (84 topics, 83 routes).

## Playbook sync 2026-12-27 (pixel art style for 3D)
Playbook 04 expanded (235→408 lines): pixel-3D style pillars, reference
adopt/adapt/reject, texel-vs-screen maths (64px/m = 1 render px @768p),
camera-snapping vs SubViewport A/B, shimmer/mip-bias/anisotropy,
alpha-scissor erosion, toon/quantised lighting, posterize caution,
vertex-snapping rejected, per-surface rules, gates PX1–PX6 NOT RUN.
Working locks recorded (64px/m + Nearest-mipmaps). README/BOUNDARIES/
finder/ROUTER synced same change; counts unchanged (84 topics, 83 routes).

## Playbook sync 2026-12-27 (dialogue deep dive)
Playbook 13 expanded §3.11 (879→1111 lines): conversation as system —
learned-topic list, Press/Present, noticing/learn-then-return/one-time
social moments (no persuasion stat/dice), agency verbs
Ask/Press/Present/Give/Refuse/Leave, conversation state
walk-away/interrupt/resume/repeat, knowledge/belief stores + authored
lying with detection paths, no ordinary-dialogue timers, NPC
initiative, volume/editing passes, validator additions
(knowledge-leak/contradiction/lie/verb/length/voice), dialogue
metrics, gates DL1–DL7 NOT RUN. README/BOUNDARIES/finder/ROUTER
synced same change; counts unchanged (84 topics, 83 routes).
