# Eclipsia — Multi-Muse Claim Board (two or more Muses)

> **STUDIO REVIEW 2026-12-29 (Unity move, docs only):** Chapter 1 NOT READY, Gate 1A 0/18, final art 0. Ready for proof slice only after G0 editor verified (install/login/headless/Android NOT RUN/pending); not ready for full migration. Map deleted no archive, assets kept, rebuild fresh simple grey. Dirty tree at review: main HEAD 1feeca80, 0 ahead/38 behind origin/main, 1,798 entries — no plain pull/rebase/push, no force-push, checkpoint decision owed (options in `studio/evidence/unity-studio-review-2026-12-29/README.md`). M2 docs update prepared, delivery NOT RUN. MC hourly-only. Older truth blocks below are timestamped history; Unity truth block wins on conflict.


> **UNITY WORKFLOW TRUTH 2026-12-29 (user direction, supersedes stale HD-2D/Blazium-first wording below; history preserved, do not follow conflicts):** Eclipsia moves to **Unity** workflow now — proof slice first, then decision gate, no full migration before user look/feel verdict. Chapter 1 first, **grey, no textures, simple layout**, open isometric, mobile Android (POCO X6 Pro class). Art: **3D detailed anime**; 2D kept only for UI/portraits/textures. **Assets kept; Chapter 1 map deleted by user choice, no archive** — rebuild fresh simple in Unity, do not restore/copy old map as active. Characters/mobs: **simple 3D placeholders only; no mob/character 3D models until user says** (Mint CC0 bases are candidate bases only). **MC/Elyra updates only inside hourly studio update**, not separate updates. Gate 1A **0/18**, Chapter 1 **NOT READY**, strictly-final art **0**; device/FPS/touch/listening/playtest/look NOT RUN.
>
> **Clean Unity workflow:** read `workflows/146-unity-unity7.md` first for any Unity task (finder: `python3 workflows/find_playbook.py "unity addressables gltfast humanoid"`). Unity 6.7 LTS compatibility first; **Unity 7 beta feature only if proven better** than 6.7 in recorded test/device proof, labelled beta-risk, with fallback. C# clean structure, data/dialogue/story as text/JSON separate from code, pinned package versions + lockfile, one plugin at a time with proof + licence recorded. Day-1 free stack: URP, Input System, Cinemachine, Addressables, **glTFast (required: Unity cannot import GLB natively; M2 59 + Mint bases are GLB)**, uGUI/TextMeshPro, AI Navigation, Test Framework, Yarn Spinner, DOTween free; UniVRM/MToon only if VRM route (VRM 1.0 only). No paid plugin/purchase without approval.
>
> **Non-negotiables before first Unity build:** **Addressables remote catalog + content-state preservation set up before first build** or small updates never work; durable Android keystore decision; signing break vs Blazium debug APK noted. Small updates = Addressables (GitHub test channel; Play build later = Play Asset Delivery/In-App Updates, self-updater removed). **Humanoid** rig/retarget is the character win (Mint bases unrigged: rig → Humanoid Avatar → retarget proof or honest FAIL).
>
> **Proof tooling (adapted Danm72/ai-gamedev-kit ideas, MIT):** dev-only JSON **bridge** (`get_state`/real input/`screenshot`, localhost, stripped from release/Play), API lookup do-not-guess pinned to exact editor/package versions, **guard** hooks (`tools/unity_guard.py`), **process cap** (`tools/engine_slot.sh`), proof before done (player-camera screenshot at game size, test failed first or independent breaker). CLI stays backbone; Beckett/Unity MCP = live-debug extra only, tested on copy. Independent code QC, makers never self-QC; honest PASS/FAIL/NOT RUN; no push/APK/release without explicit approval for that release; no force-push; Pixel Snapper banned.
>
> **Multi-Muse lanes (user 2026-12-29: include M2 in Unity rewrite; set studio up for two or more Muses):** Lane A (this Muse) = integrator default + Unity proof/core/integration/QC coordination, MC candidate, keep other Muses updated. **M2 (Lane B) now also codes Unity C# in separate claimed files/systems** (Playbook 137 §9 + claim board), plus its Chapter 1 mesh work under the same mesh rules: mesh only, no textures, no mobs/characters, max parallel, do not send/show below 90% QC/reviews, old different = variant keep. Future Muses join as Lane C, D, … by onboarding (137 §9.7), never by editing unclaimed files. One integrator per cycle; disjoint write scopes; interface contracts first; **makers never self-QC code/proof — QC Muse ≠ maker Muse**. Keep M2/other Muses updated with docs only — **never send 3D model files** unless user changes the sharing rule. Hourly studio card on the hour (MC inside it only); hard rule: at 10M tokens left stop everything and upload everything to GitHub.


> **Purpose:** one shared board so the two Muses never do the same
> work twice, never edit the same files at the same time, and never
> claim a verdict the other lane owns. **Claim before start — no
> claim row, no work.**
> Authority order unchanged: Neonyne (user) latest direction >
> `studio/OPERATING-CONTRACT.md` §1 > `studio/CURRENT.md` (state) >
> `workflows/BOUNDARIES.md` PB-D1–PB-D15 (locks/ownership) > this
> board (coordination only; it creates no canon, lock, or gate).
> Verdicts: **PASS / FAIL / NOT RUN / BLOCKED** only. Internal checks
> are never "Chapter 1 ready". **Chapter 1 NOT READY, Gate 1A 0/18,
> strictly-final art 0** (CURRENT, cycle-20 sync).

## Freshness / tree stamp (update on every claim change)

| Field | Value |
|---|---|
| Board created | 2026-12-28 21:03 +03, two-Muse optimization lane 1 |
| State read | `studio/CURRENT.md` + `studio/STATUS.md` (pointer) + `studio/LEDGER.md` (cycle 19–20 row latest) + `workflows/BOUNDARIES.md` (PB-D1–PB-D15) + `studio/handoffs/` (latest: `2026-12-28-cycle20-roadmap-sync.md`) |
| HEAD at creation | `1feeca8079351a354d2c731978db8a51cd4d2977` (`main`, **behind `origin/main` by 38** at check time) |
| Tree at creation | **DIRTY / moving:** 1,526 porcelain entries (1,495 modified, 31 untracked) — counts are point-in-time, regenerate before citing |
| Consequence | Nobody pulls/rebases/pushes blind over this tree. See §HEAD/tree check + §Push rules. Frozen-tree claims (Q-1/C2-TRUTH-02) stay **NOT RUN** until a real freeze. |

## Lane split (fixed; cross-lane work needs a new claim row)

| Lane | Owner | Owns (makes) | Never does |
|---|---|---|---|
| **A — Integrator + Unity proof/core (Lane A)** | **Neonyne Muse** | Integration/hotspots (137 §9.3), Unity proof slice, `Core/Player/Camera/Contracts`, Addressables/glTFast/Humanoid wiring, MC candidate (hourly only), keep other Muses updated docs-only | Self-QC of own code/proof; sending 3D model files to M2/others; final-art declaration (user verdict); mob/character models until user says |
| **B — M2 code + meshes (Lane B)** | **Osama Muse (M2)** | Unity C# systems in separate claimed folders (default `Enemies/`, `UI/`, `Quests/` adapters) with tests + evidence; Chapter 1 environment meshes (mesh only, manifest, ≥90% QC before send, old different = variant) | Editing A/C files or hotspots unclaimed; self-QC; textures; mobs/characters models; sending meshes below 90%; deleting variants; final-art declaration |
| **C+ — Future Muses** | **Named at onboarding (137 §9.7)** | Next unclaimed disjoint system folder, contract-backed, QC Muse named | Anything already claimed; unclaimed writes; self-QC |

Shared, integrator-only unless claimed: `studio/CURRENT.md`,
`studio/STATUS.md`, `studio/LEDGER.md`, roadmap, handoff index,
git integration/push execution. A lane that needs one of these
claims it explicitly (own row, named paths) or hands off.

## Claim protocol (claim before start)

1. **Re-read** `studio/CURRENT.md`, this board, and the latest
   `studio/handoffs/` entry. If CURRENT/board disagree, CURRENT
   wins on state; fix the board in the same claim.
2. **HEAD/tree check** (§below) and record HEAD + tree state in
   the claim row.
3. **Duplicate check:** search this board + `studio/handoffs/` +
   evidence dirs for the same task/subject/paths. Same subject
   already `CLAIMED`/`IN_PROGRESS`/`HANDOFF` = **do not start**;
   add a note to that row or claim the distinct next step
   (e.g. review of a production claim). One subject, one maker.
4. **Write the claim row first** (table below): task id, lane,
   owner, exact paths owned, status `CLAIMED`, evidence path
   planned, blocker, next step, timestamp. A claim the other Muse
   cannot see is not a claim: in a shared checkout the saved board
   row is the claim; in separate checkouts the row must be pushed
   (per §Push rules) or otherwise confirmed visible before work
   starts.
5. **Stay inside claimed paths.** Needing another lane's paths =
   stop, new/updated claim, other lane releases or hands off
   first. No silent scope creep; no drive-by edits to the other
   lane's files.
6. **Update the row at every transition:**
   `READY → CLAIMED → IN_PROGRESS → HANDOFF → QC/REVIEW → DONE`
   (or `BLOCKED` / `FAIL` with reason). Evidence path + verdict
   go in the row when they exist; until then `NOT RUN`.
7. **Handoff:** maker writes `studio/handoffs/<date>-<lane>-<task>.md`
   (template + freshness stamp + proof links) and sets status
   `HANDOFF`. The other lane claims the review/QC as its own row —
   review is never folded into the maker's row as self-QC.
8. **Release:** `DONE`/`FAIL`/`BLOCKED` rows stay on the board
   (history); paths are released only when status leaves
   `CLAIMED`/`IN_PROGRESS`. Stale claim (>1 cycle, no update) =
   other lane flags it `BLOCKED (stale — owner confirm)`; it does
   not silently take the work over.

### Claim row fields (all mandatory)

`Task id · Lane · Owner · Task (one line) · Paths owned · Status ·
Evidence (path + PASS/FAIL/NOT RUN) · Blocker · Next · HEAD/tree
at claim · Updated`

Task ids: `A-<nnn>` Lane A, `B-<nnn>` Lane B, sequential per lane,
never reused. Cross-lane follow-ups get the receiving lane's next
id and cite the originating id.

## HEAD/tree check (before claim, before handoff, before push)

```sh
git rev-parse HEAD
git status --porcelain=v1 -b | head -n 50   # branch, ahead/behind, dirty paths
git status --porcelain=v1 | wc -l           # dirty count, point-in-time
```

- Record HEAD + behind/ahead + dirty count in the claim row.
- **Behind origin or dirty tree = moving tree.** Work may proceed
  only inside claimed paths that do not collide with existing
  dirty paths owned by the other lane; verdicts are stated as
  moving-tree, never frozen-tree.
- Collision with the other lane's dirty/claimed paths = `BLOCKED`
  on that lane's handoff — do not overwrite, stash, or "fix" their
  files.
- Never `git pull`/rebase/merge over a dirty tree without an
  integrator claim naming that operation. No force-push, ever.
- Evidence/handoff freshness stamps cite the HEAD actually
  checked; a PASS from an older HEAD is downgraded to `NOT RUN`
  for the new HEAD until re-run.

## Push rules (user direction, 2026-12-28)

- **Push everything is allowed by the user** — code, docs,
  playbooks, evidence, and 2D/3D assets included. This supersedes
  the older zero-assets push wording in CURRENT/BOUNDARIES for
  push scope; those files are owed a sync by Lane B (claim it,
  do not silently diverge further).
- **No APK publish/send, ever, under this rule.** Building a local
  APK for proof is not publishing; uploading/sending/releasing an
  APK/AAB still needs Neonyne's explicit go for that build.
- Push execution is still integrator-claimed work: one pusher at a
  time (claim row `push/integrate`), HEAD/tree check first,
  explicit pathspecs, gitleaks/secrets check before push, no
  force-push, no history rewrite, no `.github/` workflow-scope
  changes unless separately authorised (known OAuth-scope limit).
- A claim row in a separate checkout is pushed before the claimed
  work starts (§Claim protocol step 4); work itself is pushed at
  handoff or at the integrator's batch point, whichever the claim
  row states.
- This board's creation lane: **no commit/push** (task instruction).

## Token hard rule (10M)

**HARD RULE (Neonyne, 2026-12-28): when 10M tokens are left, stop
everything and upload everything to GitHub then.**
(Owner text: `workflows/74-token-economy-lean-briefs.md` §0.1;
pointer in `workflows/BOUNDARIES.md`.)

- Both Muses check remaining usage regularly — at minimum on every
  claim, handoff, and cycle update — and record it in the claim
  row update when known (`tokens-left: <n>` or `NOT RUN` if the
  surface does not expose it; never invent a number).
- At ≤10M left: stop starting new work, finish no new claims,
  write/refresh handoffs for anything in flight, then commit/push
  **everything** (per §Push rules — assets included, **no APK
  publish**), and report the pushed HEAD to Neonyne.
- The threshold overrides lane ownership for the upload only;
  it does not authorise APK publish, force-push, or deleting the
  other lane's uncommitted work to make the push clean.

## Current claims (seeded 2026-12-28, cycle 21)

Context: cycle-20 Elyra 8-dir idle/walk/attack/hurt + portraits/
Dual-dagger **candidates** validator PASS, look **NOT RUN**, not
integrated/final; limits = derived diagonals, procedural
attack/hurt, heuristic layers, single-dir weapon
(`studio/evidence/elyra-cycle20/`, `portrait-weapon-cycle20/`).
Cycle 21 goal: **MC ready** = a reviewable Elyra candidate pack
that Lane B can pass/fail as a candidate and Neonyne can give a
look verdict on — not final art, not integration, not a gate pass.

| Task id | Lane | Owner | Task | Paths owned | Status | Evidence | Blocker | Next | HEAD/tree at claim | Updated |
|---|---|---|---|---|---|---|---|---|---|---|
| A-001 | A | Neonyne Muse | Cycle-21 MC-ready Elyra sprite production: close cycle-20 candidate limits (authored/checked diagonals, attack/hurt pose quality, layer cleanliness, weapon-dir coverage as scoped in handoff) into one candidate pack + maker conformance/validator proof | `studio/evidence/elyra-cycle21/` (new), its handoff file; no `game/` integration, no `workflows/` edits | READY (seeded, unclaimed — claim before start) | NOT RUN (planned: `studio/evidence/elyra-cycle21/` + validator output) | Neonyne look verdict on cycle-20 candidate still NOT RUN — A-001 proceeds as candidate production only, final/integration blocked on that verdict; dirty/behind tree (see stamp) | Neonyne Muse: HEAD/tree check, duplicate check vs cycle-20 evidence, flip row to CLAIMED with exact scope/paths, then produce | `1feeca80`, behind 38, 1,526 dirty (at seeding) | 2026-12-28 |
| B-001 | B | Osama Muse | Cycle-21 MC-ready artist review + QC/playbook: (1) review criteria/packet for MC-ready from cycle-20 candidate (126 route), (2) artist review + independent QC of A-001 pack at handoff, (3) playbook sync owed (push-everything scope, D24–D28/current locks) in `workflows/` | `studio/evidence/artist-cycle21/` + `studio/evidence/qc-cycle21/` (new), `workflows/` sync paths named at claim, its handoff file; no sprite-pixel edits | READY (seeded, unclaimed — claim before start) | NOT RUN (planned: review packet + QC report; cycle-20 inputs `elyra-cycle20/`, `portrait-weapon-cycle20/`, `artist-cycle19/`) | A-001 pack does not exist yet — part (2) BLOCKED on A-001 HANDOFF; parts (1)/(3) unblocked. Review verdict ≠ Neonyne look verdict (final art stays 0) | Osama Muse: HEAD/tree check, claim parts (1)/(3) now with exact `workflows/` paths; claim part (2) only after A-001 HANDOFF | `1feeca80`, behind 38, 1,526 dirty (at seeding) | 2026-12-28 |

### Queued after A-001/B-001 (not claimed; claim in order, no duplicates)

- Lane A candidates: Millow/Ford cycle-20 candidate integration
  prep (validator PASS both, integration NOT RUN — needs Neonyne
  go); enemy atlas alpha-exact rebuild + older-4 cast fix
  (cycle-20 FAILs); baked-shard retire/keep execution after
  decision.
- Lane B candidates: independent QC of cycle-19/20 lanes still
  owed; `test_npc_lazybind` FAIL triage/QC; import + quiet-tree
  full-suite rerun QC; CURRENT/STATUS/LEDGER cycle-21 sync at
  integrator batch point.
- Blocked on Neonyne (human), neither lane self-approves: Elyra/
  Millow/Ford/EF9 look verdicts, integration gos, ASTC4,
  Sword/Scythe, device/listening/playtest verdicts, APK publish.


## Unity multi-Muse claims (seeded 2026-12-29, user: M2 codes too; READY = unclaimed, no write until claimed)

G0 editor verified is still NOT RUN/pending, so code claims below start as contract/spec/test-design; implementation starts when the `unity/` skeleton exists. Mesh order (fix 8 weak + building variety) remains M2's standing order unless M2/user reprioritises on the board — code lane does not silently cancel it.

| Task id | Lane | Owner | Task | Paths owned | Status | Evidence | Blocker | Next | HEAD/tree at claim | Updated |
|---|---|---|---|---|---|---|---|---|---|---|
| A-U01 | A | Neonyne Muse | Integrator: Unity skeleton + contracts freeze (Core/Player/Camera/Contracts, Addressables before first build, glTFast) after G0 | `unity/` skeleton + hotspots (137 §9.3) | READY | NOT RUN | G0 editor/login/Android module; checkpoint decision | Claim at G0, freeze contracts B/C code against | `1feeca80`, dirty/behind (regenerate) | 2026-12-29 |
| B-U01 | B | Osama Muse (M2) | Code: Enemies AI/telegraph system vs contract (spec+tests first, C# when skeleton exists) | `unity/Assets/Scripts/Enemies/` + its tests/evidence | READY | NOT RUN | A-U01 contract freeze; M2 editor version confirm | M2 claims, confirms tools, QC Muse = A | regenerate at claim | 2026-12-29 |
| B-U02 | B | Osama Muse (M2) | Code: HUD/dialogue presenter (uGUI/TMP + Yarn adapter) vs contract | `unity/Assets/Scripts/UI/` + `Quests/` adapters + tests | READY | NOT RUN | A-U01 contract freeze | M2 claims after/parallel B-U01 if scopes disjoint, QC Muse = A | regenerate at claim | 2026-12-29 |
| A-U02 | A | Neonyne Muse | Independent QC of B-U01/B-U02 (maker ≠ QC) + merge serially | QC evidence only, no B file edits | READY | NOT RUN | B handoffs | Claim per handoff, verdict PASS/FAIL/NOT RUN | regenerate at claim | 2026-12-29 |
| B-U03 | B | Osama Muse (M2) | Independent QC of A-U01 proof/core | QC evidence only, no A file edits | READY | NOT RUN | A handoff | Claim at A handoff | regenerate at claim | 2026-12-29 |

## Board hygiene

- One board, append/update rows in place; never delete a row —
  superseded rows are marked `DONE`/`FAIL`/`BLOCKED` with the
  superseding id cited.
- Board edits are themselves claimed work if they change lane
  split, push rules, or another lane's row; updating your own row
  needs no extra claim.
- If this board and a handoff disagree, the handoff's evidence
  wins on facts and the board is corrected in the same update;
  if board and CURRENT disagree on state, CURRENT wins.

## Workflow note — Keyframe Approval pipeline (2026-12-28; **historical/superseded 2026-12-29**, rows below are history, do not start sprite keyframe work)

Added per `workflows/137-two-muse-studio.md` §5.1. **Conflict
flagged, not silently resolved:** the seeded A-001 row above
describes a broad cycle-21 MC candidate pack and B-001 a broad
review of it; the Keyframe Approval pipeline narrows both. The
row owners / integrator must update their own rows at claim time
to match — until then the narrower scope below wins and **no
batch production starts**:

- **A-001 (Lane A, Neonyne Muse, production) = one keyframe
  only:** Elyra Idle B, south-facing (s), frame 0 (f0), authored
  **512×768 master → 256×384 cell**, **including true separate
  layers** (body / scarf-skirt / halo / core / weapon / effects;
  core layer present but empty in front view — core is back-only)
  **and the short dual crystal daggers** gripped in both gloved
  hands on the weapon layer, plus maker conformance. No other
  directions/frames/actions, atlas, or integration. Lane A sends
  Neonyne the **full packet**: master + cell, each on dark and
  light backgrounds, plus true phone size in context (labelled
  enlargement), one-page manifest, PASS/FAIL question
  (`workflows/126-art-agent-review-protocol.md` §3/§6/§11).
  FAIL or NOT RUN (silence) = revise that single frame and
  re-packet; derivatives stay unclaimed.
- **Style-lock freeze on PASS:** approved keyframe frozen by
  **SHA-256 of the 512×768 master + SHA-256 of the 256×384 cell**
  + manifest (canvas/anchor, palette, proportions, approved
  identity/outfit features). Changing the locked keyframe = new
  keyframe approval with a new master+cell SHA-256 freeze;
  derivatives against the old hashes are re-checked/re-made.
- **A-002+ (Lane A) derivatives only after PASS + freeze,** in
  parallel batches with disjoint claimed scopes, each brief
  citing the locked master+cell SHA-256, batch size bounded by
  Lane B check capacity. **No per-batch user accept/reject:**
  Neonyne verdicts only the keyframe look, unlocking/replacing
  it, and escalations (below). A batch is **done** only at
  **validator no-FAIL + zero unwaived BLOCKERs + integrated**
  (NOTEs logged, non-blocking; sole exception to the
  zero-BLOCKER leg = a BLOCKER covered by Neonyne's named
  waiver, below), reported in the digest with that
  evidence. **Show-only-at-100%:** ordinary derivative work is
  shown/reported to Neonyne as done only at that 100% done
  definition; **carve-out** — the keyframe/replacement look
  packet and an escalation packet are shown before done,
  labelled look ask / escalation, never done/final. Candidate ≠
  final, and a keyframe PASS locks the style reference only; a
  frame is final production art only when it copies the locked
  keyframe and meets the done definition — no separate
  per-batch/final-art user verdict.
- **Lane B (Osama Muse, M2) = Tier 2 conformance only:** M2 has
  read-only GitHub access and no Blender/Pixelorama/Blazium.
  Lane B runs the full 126 §4 checklist vs the locked keyframe +
  manifest: palette/proportion delta, registration/feet,
  alpha/clipping, **layer separation** (non-empty where expected,
  nothing required-separate baked into body, exact recomposite),
  **core back-only** (absent front/side/bust, no chest core),
  **purple rule** (scarf + inside lining only), **halo interior
  transparent**, **grip contact** (both daggers gripped, no
  floating blade/crystals). Pillow covers the measurable lines
  (master/cell canvas, alpha, anchor/bbox, palette, frame
  count/naming, SHA-256 vs manifest); identity lines are checked
  by viewing the attached pictures (cannot view = NOT RUN).
  Tier 2 is conformance evidence, not a look/final-art verdict
  (PB-D14); Lane B never edits pixels and never pushes. Every
  finding classified **BLOCKER** (breaks lock/contract — batch
  cannot integrate or be done) or **NOTE** (minor — recorded,
  does not block, no fix round, no waiver needed). **Validator
  mapping (126 §5): validator FAIL = BLOCKER; validator WARN = NOTE.**
  **Max 1 fix
  round per batch** for BLOCKERs, then recheck of changed files
  only; still BLOCKER = escalate a decision packet to Neonyne
  (side-by-side vs locked keyframe), no further fix loops. The
  escalation **accept exception is Neonyne's named waiver only**
  (exact BLOCKER(s)/frame(s)/version named, recorded verbatim,
  waives nothing unnamed); other escalation outcomes: one named
  change Neonyne directs, reject derivative(s), or
  unlock/replace the keyframe. No agent-side "accept as-is".
- **Handoff must attach the full packet + manifest** (M2
  read-only: local/unpushed paths are invisible to Lane B, so
  path-only handoffs do not count): 512×768 master + 256×384
  cell, each on dark and light backgrounds, plus true phone size
  in context (batch: also side-by-side vs locked keyframe).
  Token-lean: manifest = claim id, maker Muse/lane,
  **`qc_muse:` + `integrator:` (required until the integrator
  adds those board columns — see mechanics bullet below)**,
  claimed/expiry, locked SHA-256 master +
  SHA-256 cell, files + SHA-256 hashes, canvas/anchor, checks
  run + result, known BLOCKER/NOTE (named waiver verbatim, if
  any), next step; Lane B returns it annotated with the Tier 2
  verdict. No re-briefed canon or production history.
- **Board mechanics alignment (137 §3; same mapping in both
  texts).** Board status ↔ 137 state is one lifecycle:
  `READY` = pre-claim seeded only, **unclaimed — no write
  authorised**; `CLAIMED` = `CLAIMED`; `IN_PROGRESS` =
  `IN-PROGRESS`; `HANDOFF` = `RETURNED` (RETURN/handoff +
  manifest filed, awaiting QC/review/look verdict);
  `QC/REVIEW` = `RETURNED` with QC pending, becoming
  `QC-PASS`/`QC-FAIL` only on a filed verdict; `DONE` =
  `INTEGRATED` only after `QC-PASS` (art: done definition
  above) **and** integrator integration evidence — `QC-PASS`
  alone ≠ `DONE`; `FAIL` = `QC-FAIL` (QC/review verdict) or
  terminal maker `FAIL`, fix = new/updated claim; `BLOCKED` =
  `BLOCKED` (reason + unblock owner in row); TTL expiry =
  137 `EXPIRED`, written `BLOCKED (stale/EXPIRED …)` until the
  integrator adds an `EXPIRED` board value.
  **Expiry/TTL:** every claim records claimed-at + expiry =
  **cycle end or 48h from claim, whichever first** (137 §3).
  No Claimed/Expiry columns yet, so until the integrator adds
  them the owner writes `claimed: <ts>; expires: <ts>` in its
  own row's Next field and repeats both in the handoff
  manifest. The §Claim protocol ">1 cycle, no update" stale
  flag is detection, not a grace period — it never extends
  the TTL. Expired scope is free; partial work is quarantined
  as evidence, not silently adopted; next claimant re-reads
  owner files first. Renewal: owner requests in its own row
  before expiry, with reason; integrator verifies.
  **QC Muse + integrator:** assigned at claim time (QC Muse
  ≠ maker Muse for code/proof; one integrator per cycle) but
  the board has no such columns yet, so **`qc_muse:` +
  `integrator:` are required handoff-manifest fields** until
  the integrator adds those columns as claimed board work
  (owners do not add columns or edit other rows ad hoc).
  Manifest missing either = incomplete handoff, QC/integration
  does not start (`BLOCKED` until supplied). For art,
  `qc_muse:` names the Lane B Tier 2 reviewer; Neonyne's look
  verdict is separate, never conflated with it.
  **Own-row updates vs integrator-only state column,
  reconciled:** the row owner updates its own row without an
  extra claim (§Board hygiene) — claim-time scope/paths,
  `IN_PROGRESS`, `HANDOFF` + RETURN/evidence pointer, blocker,
  next, updated, expiry/renewal request. The integrator
  verifies state transitions and is sole writer/verifier of
  closing states `QC-PASS` / `INTEGRATED` (`DONE`) /
  `EXPIRED`: QC Muse files the verdict, owner records the
  evidence pointer and proposes the transition, integrator
  flips/verifies it; until then report e.g. "`HANDOFF`
  (QC-PASS verdict filed, integrator verify pending)", never
  self-certified `DONE`. Integrator-made change = the
  non-integrator Muse verifies (137 §4.4). Nobody edits
  another lane's row — change-request to owner + integrator.
- **Seeded A-001/B-001 rows are stale; this narrowing note
  wins.** Both rows above still describe the broad cycle-21
  pack/review and sit at `READY` (seeded, unclaimed). Until
  each owner updates its own row at claim time to the
  narrowed keyframe scope above, **the narrowing note wins**
  over both rows: no broad pack, no batch production, and
  `READY` authorises no write. This note does not rewrite the
  claim rows. Candidate path
  `studio/evidence/elyra-keyframe-south/` **needs a claim row
  by its owner before any packet**: the Lane A owner
  claims/updates A-001 naming that exact path in Paths owned
  (status, claimed/expiry per mechanics bullet) before the
  packet is sent to Neonyne or Lane B; files already there
  are unclaimed candidate evidence, not a packet, until that
  row exists.
- **Unchanged:** push-everything allowed (assets included,
  integrator/Lane A executed), no APK publish/send, no
  force-push (§Push rules), 10M-token hard rule — stop everything
  and push everything at ≤10M left (§Token hard rule).
