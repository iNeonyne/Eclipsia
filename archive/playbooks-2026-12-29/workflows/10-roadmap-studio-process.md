# 10 — How Big Studios Build Game Roadmaps & Milestones

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: 10 — roadmap/milestones/gates/cut order. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**D24–D28 audit sync (2026-12-28):** no milestone may schedule paused work as live scope — idle **0 floating crystals** (D24), Elyra identity = D25 locked refs (no ear units/chest core, blue spine core on back, purple scarf + lining <15%), live weapon = Dual crystal daggers only, Sword/Scythe + 12-shard assembly paused/spec-ready with no chapter schedule (D26). **D27** already governs the body below (no hard RAM cap, 12 GB class first, guides/WARN debt — never a milestone hard gate). **No borders (D28):** no milestone exit criterion may require a border/wall ring, story-flag load gate, or region lockout; open-world milestones prove proximity loading + soft gating (`sealed_by_story` locks, quest refusal, band scaling) instead.

## 1. The core idea in plain words

A roadmap is **not a list of tasks with dates**. It is a sequence of **inspectable states of the game**, each ending in a **decision**:

- **State** — what is true of the game when we get there (what a player/tester can do or see).
- **Evidence** — the build, capture, test report, benchmark or review that proves it.
- **Decision** — what the review is allowed to authorise: continue, expand, cut scope, rework, or stop an approach.
- **Owner** — one person/agent accountable for preparing the evidence and convening the review, even if many disciplines contribute.

That framing — milestone as state + evidence + decision + owner, not "team finishes its tasks" — is the single most repeated lesson in large-team milestone guides. A milestone that cannot be described from the player's side is too internal; a milestone with no defined failure state ("what does *not done* look like?") and no sign-off owner will drift.

Why games are planned differently from ordinary software: the biggest risk is not *can we build it* but *is it fun, readable, and performant at target quality*. Fun cannot be scheduled away. So the plan front-loads cheap experiments that kill bad assumptions early, and only scales expensive content production after a small finished piece proves look, feel, loop and unit cost.

Two planning levels, always linked:

1. **Strategic stages (roadmap level)** — a small set of broad phases. Each states the uncertainty it reduces and the evidence needed to leave it. Do **not** fill distant weeks with detailed tasks; unresolved creative/technical risk makes distant detail fiction.
2. **Playable iterations (execution level)** — short, reviewable slices inside a stage (commonly 2–4 weeks in agile game practice; 1–3 week sprints in Scrum variants). Each iteration has a question, a thin scope, an integration target, and a review. Planning, coding, integration, debugging and tuning happen *inside* each iteration, so the team keeps seeing what game it actually has.

Agile/iterative methods exist in games precisely because requirements emerge through play: big-design-up-front (BDUF) causes feature creep and late discovery that the fun isn't there. "Find the fun first," inspect-and-adapt each iteration, and let evidence revise the distant plan instead of defending dead estimates. Content pipelines (art/audio/levels) often fit Kanban/flow (WIP limits, cycle time) better than sprint batches; feature teams often fit Scrum. Big studios mix them by discipline.

## 2. Milestone / phase types (the standard ladder)

Definitions vary by studio/publisher — **write yours down and do not move them mid-phase**. The table below is the common usage across Ubisoft's published process and producer guides.

| Phase / milestone | Question it answers | Typical evidence / exit criteria | Decision at gate |
|---|---|---|---|
| **Concept / Conception** (incl. pre-conception spiral) | Is this worth exploring? What is the player promise? | 1–2 sentence pitch, pillars that rule things *out*, target player/platforms, reference games, rough scope/budget. Ubisoft: core team matures vision via prototypes/proofs of concept + research; a Project Mandate records vision/objectives/planning as the alignment point. | Fund discovery, change premise, or stop. |
| **Prototype (proof of concept)** | Is the core mechanic/loop fun? Is the riskiest tech/pipeline feasible? | Rough, often throwaway greybox build testing **one** question; playtest notes from people not told what to do; keep/kill decision recorded. No final art. If movement/combat isn't satisfying with cubes, graphics won't save it. | Keep, pivot, or kill the mechanic/approach. |
| **Pre-production** | Can we build the whole game, and how? | Design doc (living), counted content list (not guessed), art direction/art bible, tech/engine choice proven on the 12 GB RAM-class target first (LEDGER D27: no hard RAM cap, ~512 MiB sprite / ~1.5–2 GB game guides, leave headroom; lower tiers are later optimisation, not a pre-production gate), tools/pipelines, production plan + schedule basis. Ubisoft: develop/evaluate tools & processes so content development can start. | Commit to vertical slice scope. |
| **First Playable** | Does the core loop hold together as a game draft? | Core loop playable start-to-(a)-finish with placeholder/early art; controls + camera working; first impression of intended experience. Ubisoft: WIP draft of core experience, sufficiently complete to judge the immersive target. | Proceed to slice / fix loop first. |
| **Vertical Slice** | What will the finished game feel like — and what does one unit of content really cost? | Short section (often ~3–15 min; cut content, not quality) at **near-final quality in every discipline**: gameplay, art, audio, UI, save/load where relevant. Representative systems all present. **Measured cost/velocity per unit** (per room/street/character/enemy). | **The big gate:** expand to full production, rework, run one more constrained milestone, or stop/shelve. Publishers often decide funding here. |
| **Production** | Build the game at scale. | Feature + content creation through proven pipelines, in sprints/iterations, regular integrated builds + playtests. Usually the longest phase (>half the schedule in many guides). Team grows only after slice approval. | Rolling gate reviews per milestone. |
| **Alpha** | Is everything *in*, even if rough? | **Feature-complete**: every planned feature/system/mode exists and works in some form; playable start-to-finish; narrative systems in place; world sufficiently built for a lucid draft of the whole. Placeholder content/bugs allowed. **No new features after alpha without explicit approval.** | Feature lock. Remaining work = content completion + fixes. |
| **Content lock / Content complete** | Is all content final? | All levels, text, assets final; only fixes allowed. (Localisation excluded, BOUNDARIES rule 6.) | Freeze content. |
| **Beta** | Is it stable, balanced, polished? | **Content-complete**; focus shifts to bug fixing, balancing, performance/optimisation, external/closed playtests. No known critical/blocker bugs; performance near target; no localisation testing (excluded, BOUNDARIES rule 6). Ubisoft wording: beta delivers the fully polished experience, then playtesting/balancing/debugging. (Studios differ — hence written criteria.) | Enter release-candidate hardening. |
| **Release Candidate (RC) / Gold / Master** | Can this exact build ship? | Build the team believes can ship; bug thresholds met (zero blocker/crash); platform certification / store review passed; final approval of content + functionality. | Ship / submit. |
| **Launch + Operations / Live** | Is it ready to sell, and supported after? | Store pages, trailer, review access, crash/support monitoring in first days; post-launch content/updates (Ubisoft Operations/Live phase). | Release, then live roadmap. |
| **Post-mortem** | What did we learn? | Structured review: what went well/wrong, keep / rework / defer / cut table, lessons for next milestone/game. | Feed next plan; do not repeat. |

Notes that matter:

- **Prototype ≠ First Playable ≠ Vertical Slice.** Prototype answers one question cheaply and is disposable. First Playable proves the loop hangs together. Vertical Slice proves *quality bar + production cost*. Confusing them is how teams scale content for a loop that was never proven fun, or polish a slice that proves nothing about velocity.
- **Alpha = features in. Beta = content in.** After alpha, designing new systems is a schedule breach, not creativity. After beta, adding content is the same.
- **Horizontal vs vertical:** building many rough levels/systems first (horizontal) burns runway on content for an unproven loop. Vertical (one thin, finished cut through *all* systems) proves fun + feasibility + sellability together.
- Schedule-share rules of thumb in guides (concept <5%, pre-production ~10–20%, production ~50–60%, alpha ~10%, beta ~10%) are orientation only — never a promise for a specific team.

## 3. The vertical slice, in depth

A slice is a **decision tool, not a small finished game**. It must validate four things at once:

1. **Fun survival** — the fun from the prototype survives full design, real art, real UI/audio.
2. **Pipeline** — the team can actually produce this quality repeatedly (model/sprite → rig/animate → import → light → optimise → capture/QC), not once heroically.
3. **Architecture/feasibility** — engine, camera, input, save, streaming, performance budget on target device.
4. **Velocity / unit cost** — how long one representative unit *actually* took, including rework, integration, testing and QC. That number, not hope, sizes the rest of the roadmap.

Slice discipline:

- Write a **falsifiable validation question** before building, e.g. "Does a player starting from nothing experience [core fantasy] within [N] minutes without developer guidance — and can we build one such loop in [budget] at representative quality?"
- Include **all core-loop systems at minimum**; if a system is required to complete one start → challenge → resolution cycle, it's in. Everything else is out.
- **Cut scope before cutting quality.** A low-quality slice cannot validate production feasibility. If it plays longer than the target window, cut content.
- Set a **hard timebox**. Exceeding it means scope was wrong — stop and reassess, don't silently extend. Slice scope creep is the highest-risk creep in pre-production.
- End with a **post-mortem / verdict**: Proceed / Proceed-but-rebuild-critical-systems / One more constrained milestone / Stop-shelve. Score each system on player value × technical risk × production cost → **Keep / Rework / Defer / Cut**. High value + high pain = rework; promising but not needed next = defer explicitly (deferred ≠ quietly in scope); low on all three = cut.

## 4. Estimation (how studios avoid lying to themselves)

- **Planning fallacy is systematic in games:** real time ≈ 1.5–2× first estimates, because fun/quality is discovered by building, not specified. Budget against that, not against optimism.
- **Estimate from history, even thin history:** how long similar work *actually* took (including tuning, testing, documentation, integration, rework — not just first implementation) beats instinct. Record estimate-vs-actual per task type so the next milestone gets smarter.
- **Heuristics when no history exists** (producer-guide rule of thumb, treat as starting assumption to replace with measured data): ×1.5 for familiar work, ×2.5 for genuinely novel work, then +15–20% buffer **at milestone level, not padded into every task** (task-level padding gets spent; milestone buffer is managed). Other guides advise ~25% contingency before certification/submission for platform compliance surprises. Pick one policy, write it down, apply consistently.
- **Break work down before estimating:** features → tasks of roughly hours-to-3-days. If a task estimates longer than ~3 days, split it; hidden dependencies live inside big tasks. Estimate *all aspects* of a feature (code, art, tuning, test, docs, integration), and rate impact separately — priority is a function of cost × impact.
- **Three-point / range estimates** (optimistic / most-likely / pessimistic, e.g. PERT `(O + 4M + P)/6`) communicate uncertainty better than a single date — but an unsupported range is still a guess. State assumptions next to every estimate.
- **Distinguish estimate vs forecast vs commitment:** an estimate is judgement under assumptions; a forecast is expectation from evidence (comparable work, measured velocity); a commitment is an agreement others plan around, with an authority and a change process. Roadmaps fail when estimates are silently treated as commitments.
- **Re-estimate at every gate** with slice/iteration velocity. The first full estimate will be very late or wildly optimistic; that's normal — the sin is not updating it.
- **Scope = features × polish × content**, squeezed into fixed runway (time/money/attention). With time fixed, quality per feature falls as feature count rises — cut feature count to raise quality. Indie survival rule, useful for any small team: estimate scope, cut it in half, then consider cutting again; ship before runway hits zero. An unreleased game has no quality, audience or revenue.
- **Polish is not linear:** the last ~10% (juice, feedback, bug fixing) can take a disproportionate share of time. Reserve for it explicitly instead of discovering it at beta.

## 5. Dependencies & the critical path

- A **dependency** names: deliverable, owner, and the moment it's needed. "Art depends on design" is useless; "Elyra 8-direction sprite set v2 (owner: character track) needed before combat animation integration can start" is a plan.
- Most dependencies are **finish-to-start** (B can't start until A finishes); start-to-start and finish-to-finish exist for overlap (e.g. testing sign-off can't finish before development finishes). Record only *real* dependencies (work, materials, approvals, shared people/tools) — imaginary/habitual sequencing serialises work that could run parallel.
- **Critical path** = longest chain of dependent tasks; it sets the shortest possible duration. Tasks on it have **zero float** (slack): slip a day, finish a day late. Off-path tasks have float they can absorb. Float belongs to the *chain*, not the individual task — if the first task spends it, the next becomes critical.
- How to find it: list activities → estimate durations (ask the people doing the work) → write dependencies (the step most schedules skip) → forward pass (earliest start/finish) → backward pass (latest start/finish) → float = latest − earliest start; zero-float chain is critical.
- Management use: watch critical tasks daily, let float tasks wait/help critical work, and only "crash" (add resources) or "fast-track" (overlap) **critical** tasks to shorten the schedule — speeding non-critical work changes nothing. Recompute when evidence changes; a new path becomes critical.
- **Bottlenecks** are usually shared resources, not tasks: one reviewer, one rig, one device, one approval gate, one integrator. Map people/tool dependencies across teams, load-balance, and avoid single points where every track queues. Parallel agents/teams only help if scopes are disjoint and integration/QC capacity scales with them — otherwise parallelism just creates a bigger merge/QC queue.
- Provisional work: state what can proceed on assumptions (greybox, placeholder data, mock interfaces) and what cannot. That sentence is what lets tracks run in parallel without building on sand.

## 6. Risk register (operational, not decorative)

A register is only useful if each material risk connects to an **observable trigger, a response owner, and a pre-agreed decision**.

Template columns:

| Field | Meaning |
|---|---|
| ID / Risk | Specific, falsifiable statement. Not "combat might be hard" but "client-side prediction for dodge could add X based on initial tests" — specific cause, specific consequence. |
| Category | Design/fun, tech, pipeline/art, performance/device, schedule/capacity, external (platform/store/licence), quality/QC. |
| Probability × Impact | Low/Med/High × Small/Med/Large. The point is forcing the conversation, not spreadsheet theatre. |
| Trigger (observable) | The measurable signal that the risk is materialising (e.g. "slice street misses frame budget on target device after representative test"). |
| Response type | **Proactive** (eliminate/reduce upfront: prototype, spike, pipeline test) vs **reactive** (contingency plan + trigger + padding to execute it). Defaulting to "add padding" alone is the weakest option. Unknown-unknowns still need general contingency. |
| Mitigation / contingency | What we do now; what we do if trigger fires (reduce complexity, change implementation, move/cut scope, accept documented constraint). |
| Owner + review point | Who watches it; which gate/iteration reviews it. |
| Status / assumption health | Stronger / weaker / still untested — review assumptions, not just dates. |

Process:

- Identify top risks **at the start of each milestone** (top-3 minimum), not after they bite. Regular reviews + discussion surface new ones; risk analysis belongs in technical/design planning, not as an afterthought.
- **Risk-first ordering:** do first whatever can kill the project (unproven mechanic, unfamiliar tech, unvalidated asset pipeline) while there's still room to turn around. Validate the pipeline in the first slice, not month six.
- Separate **uncertainty** (unknown that needs evidence — state question, decision it affects, cheapest credible test) from **missing effort** (known work not yet done) and from **issues** (risks that already happened). Each needs a different response.
- Update the plan when evidence changes and **preserve why** the decision changed (decision log). A plan that never changes is not being inspected.

## 7. Gates & kill criteria
> Gate status 2026-12-28: NOT RUN until run; owner: 10 (this file); unblock: named evidence in this section (independent code QC; art = Neonyne look verdict).

A **gate** is a short list of questions written **when the phase is planned**, not when it ends — otherwise the bar moves to fit whatever got built.

Gate review checklist (generic):

- [ ] Evidence presented is a playable build / capture / test report on target conditions — not slides about intent.
- [ ] Exit criteria from phase start checked one by one: PASS / FAIL / NOT RUN (honest, no partial-credit inflation).
- [ ] Independent QC/review: makers never self-QC their own gate evidence.
- [ ] Velocity/unit cost measured and compared to plan; forecast updated.
- [ ] Top risks reviewed: triggers checked, register updated, new risks added.
- [ ] Scope triage re-run (see §8): what moves Must→Should/Could/Won't to protect the next gate?
- [ ] Decision recorded: Proceed / Proceed with rework / Repeat constrained milestone / Pivot / Kill-shelve — with owner and rationale.
- [ ] Next phase gate criteria written before work starts.

**Kill / pivot criteria** (agree them while calm, apply them when attached):

- Prototype: players not told what to do don't enjoy/repeat the loop after agreed iteration budget → kill or pivot the mechanic, don't add content to rescue it.
- Slice: quality bar missed, **or** measured unit cost × remaining content exceeds runway even after scope cuts → rework, shrink the game, or shelve. Do not enter full production on hope.
- Any gate: a Must-have cannot be met without breaking a pillar, performance budget, or external constraint (platform/store/licence) → escalate to a scope/identity decision, not silent overtime.
- Kill-gate portfolio logic (big studios): many ideas enter conception, few survive each gate. Killing early is the system working, not failing. Sunk cost is not evidence.
- Stop/pause authority and resume-after-stop rules should be explicit (who can stop, who can authorise resume, what evidence resume requires).

External gates to plan around, not discover: publisher/funding milestone payments (where applicable), platform certification, store review, licence/legal clearance (music, fonts, assets). (Localisation is excluded, BOUNDARIES rule 6 — no localisation lock to plan.) These waits are not under team control — buffer before them.

## 8. Scope triage — what to cut, in what order

**MoSCoW** (per release/milestone, against pillars):

- **Must** — without it the delivery fails / isn't the promised game. Challenge every Must; Musts form the minimum usable subset. Guideline: Musts should fit in roughly half to ~60% of available effort, leaving Should/Could as the buffer that absorbs estimation error.
- **Should** — important, painful to omit, but a workaround exists and the game still works.
- **Could** — desirable polish/depth; first to go when time is short; including one must never endanger a Must.
- **Won't (this time)** — explicitly out, in writing. Paused-by-decision work (Sword/Scythe, 12-shard assembly, D26) sits here by lock, not by triage: it re-enters only via a superseding decision, never via scope triage. A written Won't list is a scope-creep defence: future arguments become references to a decision already made. Not "never" — "not now, reconsider at [gate]."

Rules:

- **Pillar test first:** if a feature serves no pillar, it doesn't belong, however cool. Cut early (concept cuts cost nothing; post-implementation cuts cost everything), cut often, cut with data.
- **Risk-weighted order:** high-risk features get built/prototyped first, not merely high-importance ones.
- **Trade explicitly:** promoting a Could to Must requires naming what moves down to make room.
- **Cut list is preserved** with date, reason, revisit condition — so cuts aren't silently re-added or re-litigated.
- **Minimum Viable Game:** name the smallest version that delivers the core fantasy. Everything beyond it is negotiable; that core is not.
- Cut order when a gate is threatened: Coulds → Shoulds (with workaround) → content quantity (fewer rooms/enemies/variants at same quality) → feature variants → only then quality bar on Musts (and that last one is a director-level identity decision, not a scheduling tweak).

## 9. Tracks, cadence & Definition of Done

Big studios run **parallel discipline tracks** (design, gameplay/code, art/animation, level/world, audio, UI/UX, QA, production/release) against shared milestones. Roadmap shows tracks × phases; iterations synchronise them into integrated builds.

- Each track needs: pipeline (how a unit goes from start to in-game QC-passed), unit cost, WIP limit, and handoff contracts (formats, naming, budgets: tris/texture/draw calls/audio/UI states).
- **Definition of Done (DoD)** per work type, unshakeable at First Playable/slice: e.g. cast asset = 2D sprite set (02/05) or town asset = modelled/UV/textured in Blender (03/12), imported, lit, performance-checked, captured in-engine, independent code/proof QC passed, art look user-approved (no art-QC gate), manifest/docs updated. "Made" is not done; "in build, at quality, on device" is done.
- Integration cadence: frequent integrated builds (not big-bang merges), automated smoke tests where feasible, regular playtests with fresh eyes, capture/inspection in the real renderer for visual work.
- Release/device proof is its own track, not a final-week surprise: named RC build, supported-device matrix (12 GB RAM class first per D27; mid/low tiers later optimisation, guides/WARN debt not hard RAM gates), full sessions (first launch, complete loop, save/resume, interruptions, offline), sustained performance (frame time, memory, thermal/battery, startup, download/installed size), store declarations/screenshots/rating reconciled with the actual build. Emulator-only testing misses device-specific crashes/rendering.

## 10. Checklists (copy-ready)

### 10.1 Milestone definition (write before starting)
- [ ] Name + phase; question it answers
- [ ] State: what player/tester can do/see at exit
- [ ] Evidence: build/capture/report/benchmark required
- [ ] Exit criteria (measurable) + explicit "not done" failure state
- [ ] Owner + sign-off authority; independent QC named
- [ ] Dependencies (deliverable / owner / needed-by) + critical path noted
- [ ] Estimate basis: comparable work / measured velocity / assumptions; buffer policy
- [ ] Top-3 risks + triggers + responses
- [ ] MoSCoW for this milestone; Won't list written
- [ ] Kill/pivot criteria + timebox

### 10.2 Iteration (2–4 week) planning
- [ ] Iteration question + thin scope + integration target + review date
- [ ] Tasks broken to ≤~3 days, dependencies mapped, bottlenecks checked
- [ ] Provisional vs blocked work stated; handoff contracts clear
- [ ] Playtest/capture/QC slots booked (not "if time")
- [ ] Estimate-vs-actual capture planned

### 10.3 Gate review
> Gate status 2026-12-28: NOT RUN until run; owner: 10 (this file); unblock: named evidence in this section (independent code QC; art = Neonyne look verdict).
- [ ] §7 checklist completed; PASS/FAIL/NOT RUN per criterion
- [ ] D24–D28 check: no paused Sword/Scythe/12-shard scope scheduled as live (D24/D26), identity per D25 refs, no hard-RAM-cap gate (D27), no border/story-flag load gate in exit criteria (D28)
- [ ] Decision + rationale logged; roadmap/forecast updated
- [ ] Next gate criteria written; cut list updated

### 10.4 Alpha / Beta / RC entry
- [ ] Alpha: feature list frozen; all features in some working form; start-to-finish playable; new-feature ban in force
- [ ] Beta: content complete/locked; blocker bug count = 0 (or agreed threshold); performance near target on the 12 GB-class device first (D27 guides, not a hard cap; lower-tier results recorded as optimisation debt, not a beta blocker by budget alone); external playtest done/planned
- [ ] RC: exact build named; certification/store checklist from current dashboards; declarations match build; residual risks accepted in writing with owner + workaround

## 11. Sources

Full URLs verbatim from search/open results used for this synthesis:

- Ubisoft — Creative Process / How we make games: https://www.ubisoft.com/en-us/company/how-we-make-games/creative-process
- Game Development Project Management: A Producer's Guide: https://neuralprojectinstitute.com/project-management/industries/game-development-project-management/
- Game Dev Roadmap: From Idea to Launch for a Small Team: https://mythstead.com/blog/game-dev-roadmap
- Game development guide: the process and its 7 stages: https://rocketmandevelopment.com/game-development-process/
- Game Project Milestones: A Practical Roadmap for Large Teams: https://sekin.in/how-to-break-a-large-game-project-into-manageable-milestones/
- Ship Your Game on Time: The Milestone Planning Guide: https://gamedevproducer.com/posts/how-to-set-realistic-game-dev-milestones/
- Game Production Glossary: https://gamedevproducer.com/glossary/
- Agile Methodology in Game Development: Year 3 (GDC Vault, Clinton Keith): https://gdcvault.com/play/1013415/Agile-Methodology-in-Game-Development
- Indie production: scope, realism, postmortems: https://gamedev-canon.alekseiprikhodko.com/m05-indie-production.html
- How to run a capstone: from idea to release: https://gamedev-canon.alekseiprikhodko.com/m12-capstone.html
- Production Planning (phased gating / vertical slice audit / MoSCoW razor): https://skillmd.com/skills/poorvith-mp/production-planning.md
- Scope & Feature Prioritizer (MoSCoW, dependency graph, cut list): https://skillmd.com/skills/wanghaisheng/scope-feature-prioritizer
- MoSCoW Prioritisation: rules, steps and debrief: https://serious-games.com/en/jeux/moscow-prioritization
- MoSCoW Prioritization Explained, With Examples: https://becomeaprojectmanager.com/moscow-prioritization/
- Critical path: how to find it (CPM, float): https://reperline.com/insights/critical-path-in-construction
- Critical Path Method: Steps, Example & Float: https://www.shoeblodhi.com/blog/critical-path-method-guide
- Prepare and Verify a Mobile Game Release: https://enbilex.com/en/scenarios/mobile-game-release/
- Mobile game testing for iOS and Android: full guide: https://game-ace.com/blog/mobile-game-testing/

> Caveat: several sources are producer/practitioner guides synthesising studio practice, not primary disclosures from every big studio. Ubisoft's page is a primary studio source for phase naming/order. Where guides disagree (exact alpha/beta wording, sprint length, buffer %), this doc says so and tells the team to write its own criteria down — which is itself the studio practice.
