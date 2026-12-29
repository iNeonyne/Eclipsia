# 140 — Parallel 3D Modelling: When to Split, When to Keep One Mesh

> Locks: BOUNDARIES PB-D1–PB-D15. Data as of 2026-12-29.
> Owner: 3D part-split decision only. Parallel method/DAG/WIP = 39; two-Muse lanes/claims/cross-Muse QC = 137; image→3D = 138; Marmor = 139; texture = 141; hair = 142; Blender = 12; rig = 05; import/budgets = 41; art review = 126; tokens = 74. No Blender MCP. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order).
> Gates: NOT RUN as full pipeline; local part proofs cited.

Scope: Elyra §2 candidate exploration; HD-2D + 41 govern
production. Spine: 3 short blue cores back-only (user 2026-12-29).

Parallel modelling is **good for separable parts, bad for one
continuous body**. The split decision is made before generation,
not after: a fused mesh cannot be cleanly un-fused, and split
skin cannot be cleanly re-joined at a bending joint.

## 1. The core rule

| Split in parallel (separate meshes/agents) | Keep as ONE mesh, one owner |
|---|---|
| Halo, weapons/daggers, scarf/cloak, spine core, gems, armour plates, boots as rigid shells | Body skin: head–neck–torso–arms–hands–legs continuous surface |
| Town props, buildings, modular kit pieces, vegetation sets | Face + hairline contact area; anything sharing a smooth silhouette |
| LOD/collision/texture stages AFTER mesh approval (§3.3) | UV layout + texture atlas for one character (one painter) |
| Conformance review of a finished artefact (capacity-capped) | Rig weights across a joint (shoulder, elbow, hip, knee, spine) |
| Variants to compare (same spec, 2–3 apps) | Final assembly/integration — one integrator only |

Split = separability × deformation class. Rigid (halo, daggers,
spine cores, gems): parallel freely, socket to one bone. Skinned
(boot shells, fitted armour): parallel only with joint/bend
contract frozen + bend test at integration. Cloth (scarf, cloak,
dress panels): single owner with body unless cloth route +
attachment seam frozen first. Shared materials from integrator-
owned library; lanes never fork materials (palette drift).

Why: separate pieces rig rigidly to one bone, texture without
competing for texel budget, swap without surgery, and fail
independently. Split skin breaks normals at joints, opens gaps
when edges deform differently, and doubles seam/UV work.

## 2. Elyra part map (current direction, candidate only)

- **Body (single owner, single mesh):** skin + dress base.
  Route: Tripo base from one clean front ref → Blender cleanup
  (138). Subtle robo seams only — texture/normal detail, not
  separate geometry, not loud.
- **Parallel parts (own agents OK):** broken segmented gold halo
  (Marmor, proven), 3 short blue spine cores (back only),
  purple scarf, dual crystal daggers, boot armour shells.
- **Never parallel:** face edits from two agents, hair + face
  split across owners, left/right halves by different agents
  (asymmetry), texture painting split by body region.
- Concept art loses detail when simplified (loop-10: clothes
  detail lost). Detailed sheet = look authority; clean A-pose
  pair = generation input only.

### 2.1 Detail-preservation contract (before any generation)

List every clothes/identity detail: `detail | source view |
carrier: geometry/texture/normal/separate part | owner lane |
stage | check view`. Unassigned detail = STOP, do not generate
(simplification deletes it silently). Front/back refs must match
each other + inventory exactly; mismatch = FAIL (138). At texture
approval audit sheet vs renders row by row; missing lock/detail
row = BLOCKER. Robo seams = texture/normal rows, subtle at game
size, never geometry, never loud.

## 3. How to run parallel lanes

0. **Max parallel = max ready width of the dependency graph,
   capped by QC + integrator capacity — never max agents.**
   Generation is ms–s; briefing/checking/integrating is the cost
   parallelism multiplies. Caps (39, tune from metrics): ≤2–3
   maker lanes per lead, awaiting-QC ≤5, awaiting-integration
   ≤3, 1 integrator, 1 merge at a time. Queue at cap → no new
   makers; shift agents to QC/fixes/unblocking.
   Lane sizing: one part (or prop family sharing kit/material)
   at one stage, checkable in one session. Too small (<1k tris,
   one material): bundle 3–6 related props. Dagger pair = one
   lane, never left/right split. Too big (body+clothes+hair,
   whole town, mesh+texture+rig in one brief): split by stage
   with gates, not by body region. Variants: max 2–3, same spec,
   mesh-stage only, rubric written first, losers killed at gate.
   Elyra critical path: **detail inventory → matching front/back
   refs → body grey mesh → mesh approval (user look) → UV lock
   → texture (clothes + subtle seams) → rig → bend test → part
   fit → integration → device.** Halo/daggers/scarf/spine/boots
   parallel blockout-only until body proportions freeze; final
   fit/texture before that = rework.
   Town: kit spec freeze → one-asset proof (import/place/capture,
   41) → parallel prop families → mesh approval → texture/
   package → contact-sheet review → serial integration. Batch
   never waives claim/gate/version rules; 40 unproven props
   multiply one scale error by 40.
1. **Freeze the interface contract; every brief carries it
   verbatim + version:** spec_version, units (1=1 m), front/up
   axis + sign, origin/pivot, bbox + fit tolerance (±mm),
   socket bone/node + offset/rotation/scale, deformation class,
   tri budget + material slots + texture size, UV/atlas owner,
   collision/LOD route (41), node naming, export preset,
   renderer preset ID, ref hash, detail rows owned. Elyra:
   halo broken segmented (segments/gap/float/tilt/head-bone
   follow-or-lag stated); spine 3 short blue back-only (front-
   visible core = FAIL); daggers grip socket per hand.
   Contract change = version bump + stop affected lanes.
   Lanes never negotiate interfaces; coordinator amends once.
2. **Claim, dedupe, then write.** Coordinator checks claim board
   (137 §3) before spawning: same objective or overlapping write
   scope = never a second maker (becomes QC or dropped; variants
   only as declared test, different claim IDs). Folder carries
   claim: `art/<part>-<app>-<claimID>-v<NN>/`. Live write scopes
   pairwise disjoint, checked at claim time. Integrator-only
   hotspots: assembly scene, shared material/atlas, manifest/
   registry, integrated `.import` sidecars. Collision mid-flight:
   later claim yields, partials quarantined as evidence, never
   silently merged. (Well duplicate agents = this failure.)
3. **Mesh-approval gate (hard).** No texture/LOD/collision/rig
   lane starts until its mesh is approved + frozen by hash.
   Brief cites `depends_on: <part>-mesh v<N> sha256:<…>
   approval:<evidence>`. No citation = BLOCKED, not dispatchable.
   Evidence: grey solid+wire front/¾/back/game-iso under frozen
   preset. Bundled generator texture = disposable candidate; no
   polish/credits/downstream on unapproved mesh. Mesh change =
   v<N+1>, downstream texture/UV/rig/LOD/collision/QC void (§7).
4. **Track cost per accepted part:** wall-clock, tokens, credits
   in manifest. Raise parallelism only if cycle time to
   integrated falls without rework/queue-age/conflicts rising;
   else next agent is QC/integration. Parallel hurts when serial
   estimate < brief+claim+check+integrate overhead, part is
   small, or taste/spec unlocked (parallel variants of undecided
   look = parallel rework).
5. **Integrator assembles serially, one approved part at a
   time:** import → scale/pivot/socket vs tolerance → pose checks
   (halo float, scarf clip, dagger grip, spine under bend, boots
   at knee/ankle) → draw calls → LOD/collision → in-engine iso
   screenshot → device or NOT RUN. Only manifest-listed approved
   versions; assembly manifest = rollback point. Integration
   defects return to maker lane; integrator never silently
   remodels. Parts PASS ≠ assembled PASS ≠ device PASS.
6. **Two-Muse split (137 governs).** Lane A (this Muse) =
   production + Blender/validator/in-engine checks + integration.
   Lane B (M2) = conformance review/QC only, never edits Lane A
   pixels/meshes, never fixes defects, never replaces user look
   verdict; no Blender/Blazium/validator on M2 — unrun = NOT RUN.
   Code/proof QC cross-Muse (QC Muse ≠ maker Muse); makers
   never self-QC. Art: no independent art-QC gate; maker
   conformance + Lane B BLOCKER/NOTE review + user verdict.
   Handoff packet = actual files: renders (frozen preset), wire,
   manifest, detail checklist PASS/FAIL/NOT RUN per row.
   Done = validator no-FAIL + zero BLOCKER + integrated +
   hero/identity user verdict. Conforming derivative batches
   need no per-batch verdict (126).
7. **Renderer preset:** comparisons valid only under one frozen
   preset cited by ID: renderer+version, cameras (front/¾/back/
   game-iso), focal, resolution, grey+wire mesh stage, lights,
   exposure, background, scale reference, one game-size view.
   Cross-preset comparison = void, re-render, do not debate.
   Number comparison images; same renderer/light apple-to-apple.

## 4. When parallel is BAD (stop and merge lanes)

- Parts must share topology: continuous skin, cloth fused to
  body, hair merging into scalp, dress panels attached at hip.
- The interface is undefined: no socket/pivot spec, parts sized
  by eye from different refs → assembly mismatch costs more
  than the parallelism saved.
- One part blocks all others (body not approved): making halo/
  scarf/daggers to final before body proportions lock = rework.
  Blockouts OK, final NO.
- Small asset (<~1k tris, one material): coordination overhead
  exceeds build time. One agent, one script.
- Texture/atlas work: split painting = seam, palette and texel
  density drift. One painter per atlas.
- Rig/animation: weights, bend tests and clip cleanup are
  single-owner; parallel only for separate clips on a frozen rig.

## 5. Generation-specific (138 applies)

- Generate body **without** weapons, halo, scarf tails, floating
  crystals: fused props cannot be separated cleanly afterwards
  (segmentation of a fused shell is unreliable; hidden geometry
  is unrecoverable). Generate props separately, socket them.
- A-pose 45°, limb gaps, plain background, crimson eyes and
  lock-correct colours in the ref — generator copies ref errors.
- Part-level generation (one mesh per named part) beats
  post-splitting a fused output every time.

## 6. Town/props parallel

- Modular kits: parallel by piece type (walls, roofs, props),
  shared grid/module spec + material palette frozen first (69).
- Each prop: Marmor `game_ready()` LOD + collision (139);
  Sculta for fastest blockout/material-only; Blender finish
  only when sculpt/rig/complex material is needed.
- Batch review: contact sheet of all parts in same light;
  reject floating/detached ornaments, striations, wrong scale.

## 7. Versioning, manifest, stop criteria

Candidates immutable: `v<NN>` never overwritten; final names
carry no version (41 §3), version lives in manifest:
`part/claim/owner/spec_version/ref hash/parent/app+version or
script/GLB sha256/tris/materials/texture/status: candidate|
approved|rejected|superseded/time/tokens/credits/preset/
approval evidence`.
Invalidation: mesh→texture/UV/rig/LOD/collision/QC void;
UV→texture void; spec→all old-version lanes stop; ref→
generation + detail audit void. Void = labelled superseded.

Stop and report when: budget exhausted; same defect fails twice
(escalate with options, 39); variant gate reached (kill losers
same cycle); awaiting user verdict (park lane, no speculative
iteration); spec/ref change; QC/integration queue at cap; claim
expired/collision; detail rows unassigned or refs mismatch.
User Stop/Hold stops all building until explicit resume.

## 8. QC checklist

- [ ] Spec contract frozen/versioned, identical in every brief
- [ ] Claim deduped; claim-ID folders; scopes disjoint
- [ ] Mesh gate: downstream briefs cite approved mesh hash
- [ ] Detail inventory rows all owned; refs match
- [ ] Same renderer preset ID; numbered comparisons
- [ ] Body single mesh/owner; skin never split at joints
- [ ] Props generated/modelled separate, socket spec stated
- [ ] Time + tokens tracked per lane; candidate labelled
- [ ] Integrator assembly check: scale, pivot, draw calls,
      LOD/collision, in-engine screenshot or NOT RUN
- [ ] Bend test on rig (arm 90°, thigh 110°) before clips
- [ ] Done = validator no-FAIL + zero BLOCKER + integrated +
      hero/identity user verdict; candidate labelled candidate

## 9. Local proof (2026-12-29)

- Halo 4-app parallel test: Marmor 0.55s/~3k, Sculta 0.35s/~5k,
  Blender CLI 32s/~6k, Blender MCP 35s/~7k (MCP then banned).
- Apple-to-apple same-renderer: Marmor vs Blender halo virtually
  identical; earlier gap was preview light only.
- Broken segmented halo + spine core made as separate Marmor
  parts while concept loop ran — no file conflicts.
- Loop-10 concept review: identity PASS, clothes detail lost in
  simplification, direct generation FAIL until front matches back.
- Well parallel lanes: texture before mesh approval + duplicate
  agents one folder = wasted work (gate/claim rules §3.2–3.3).
- Proven: separable-part generation, same-renderer comparison.
  NOT RUN: full pipeline (approved body → fit → rig/bend →
  integration → device), cost per accepted part, Lane B packet
  review of a 3D part. Halo = candidate, not integrated/approved.
