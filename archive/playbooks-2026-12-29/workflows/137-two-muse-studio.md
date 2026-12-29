# 137 — Multi-Muse Studio (two or more): Lane Split, Claim Board & Cross-Muse QC

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: two-Muse operation only — lane split between the two Muses, claim board, cross-Muse handoff pipeline, cross-Muse QC assignment, and the Keyframe Approval pipeline that sequences MC production across the lanes (§5.1). Parallel method = 39, handoff format = 129, freshness = 136, QC verdicts = 58; this file owns none of their content. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = coordinator/integrator; unblock = one full cycle run on the claim board (§8, TM1–TM6).

**Current lane amendment 2026-12-29 (user: include M2 in the Unity rewrite; set the studio up for two or more Muses):** Lane A = integrator default, Unity proof/core/integration/QC coordination + MC candidate, MC updates **hourly only**, keep other Muses updated docs-only, **never send 3D model files** unless user changes sharing. **M2 (Lane B) now also codes Unity C#** in separate claimed files/systems (§9), in addition to Chapter 1 environment meshes under the mesh rules (mesh only, no textures, no mobs/characters, max parallel, manifest, **do not send/show below 90% QC/reviews**, old different = variant). Future Muses = Lane C, D, … via §9.7 onboarding. No mob/character models until user says. §5.1 sprite keyframe pipeline is historical/superseded; current MC = 3D detailed anime candidate (138/142/143/144/145/146), user look verdict final.

Two Muses working one repo double the fan-out and double the ways to
fork the truth. This file is the delta over 39 (one coordinator,
many subagents): **how the two top-level Muses split lanes, claim
work so they never write the same surface, hand work to each other,
and QC each other's makers.** Everything else — decomposition,
briefs, WIP, integration order, token economy — stays 39/74; this
file only adds the inter-Muse contract. Rules below are [Proposal]
until the §8 gates run for one full cycle.

## 1. Ownership boundaries

| Question | Owner | This file may only |
|---|---|---|
| Parallel topology, DAG, briefs, WIP caps, file ownership, integration | 39 | Assign whole lanes to a Muse (§2) |
| Handoff file contract, portable skills | 129 | Order handoffs into the cross-Muse pipeline (§5) |
| Freshness, stale check, sync duty, data-as-of | 136 | Require re-reads at claim/QC/integrate (§6) |
| QC verdict system, defect triage; art verdict policy PB-D14 | 58 + BOUNDARIES | Require the QC Muse ≠ maker Muse (§4) |
| Roadmap, gates, Definition of Done | 10 + `studio/03-ROADMAP-P0-P1.md` | Point claims at the milestone they serve |
| Token economy, 10M reserve hard rule | 74 §0.1 | Budget both Muses against one reserve (§7) |
| **Lane split, claim board, cross-Muse handoff/QC assignment** | **137** | — |

Neonyne still manages neither Muse (39 §0.7): one digest, one
decision packet per verdict, publish/spend/canon/device gates
unchanged. Two Muses never means two digests or two roadmaps.

## 2. Lane split — split by write scope, not by ego

1. **One integrator per cycle, named on the claim board.** The
   integrator Muse owns hotspots (39 §8.1: `project.godot`,
   registries/indexes, canon/roadmap docs, manifests), the six-file
   sync (136 §5), counts, and the digest. The other Muse is
   production + QC supplier that cycle. Integrator may rotate per
   cycle; it never splits mid-cycle and never has two holders.
2. **Lanes are claimed whole, by disjoint write scope.** A lane =
   one ticket/DAG branch with an explicit write_scope (39 §3.2).
   Split the ready-set so the two Muses' write scopes are pairwise
   disjoint — by directory/system/scene, never two Muses in one
   scene, script, registry, or document (39 §8). Domain affinity
   (e.g. one Muse leans art, the other code) is a tie-breaker only;
   disjointness and the critical path decide.
3. **Reads fan out freely on both Muses; writes don't.** Research,
   search, review, and variant generation parallelise across both
   Muses without claims on read scope. Any write needs a claim (§3)
   before the first edit, however small.
4. **Shared surfaces are integrator-only, cross-Muse included.**
   The non-integrator Muse files a change-request on the claim
   board (what, why, exact lines/rows) instead of editing CURRENT/
   STATUS/LEDGER/BOUNDARIES/roadmap/indexes itself. This is what
   keeps state single-sourced (136 §2) with two writers in the repo.
5. **Blocked lane ≠ idle Muse.** If a Muse's lanes block on the
   other Muse (QC queue, hotspot request, frozen tree), it pulls
   the next unclaimed disjoint lane or does QC/research — it never
   starts an unclaimed overlapping write to stay busy (39 §9).

## 3. Claim board — one board, leases with expiry

Single source for who holds what:
**`studio/TWO-MUSE-CLAIM-BOARD.md`** (integrator-owned; exists
since 2026-12-28 — this is the one canonical board path; there is
no `studio/CLAIM-BOARD.md`, do not create a second board).
Chat, memory, and subagent reports are not the board (136 §2). One row per claim:

| Field | Rule |
|---|---|
| Claim ID + ticket | Stable ID; ticket/DAG pointer (39 §3.2 fields) |
| Muse + lane/subagent | Which Muse, which of its subagents is maker |
| Write scope | Exact paths/globs; pairwise disjoint vs every live claim |
| Read owners | Owner files to re-read (136 §4.1) + data-as-of line (136 §4.7) |
| State | `CLAIMED → IN-PROGRESS → RETURNED → QC-PASS/QC-FAIL → INTEGRATED`, or `BLOCKED`/`EXPIRED` |
| QC Muse | Assigned at claim time; must differ from maker Muse (§4) |
| Integrator | The cycle's one integrator (§2.1) |
| Claimed / expiry | Timestamp + TTL (default: cycle end or 48h, whichever first — mirrors handoff expiry, 136 §6) |
| Evidence | RETURN/handoff path (129), QC verdict path, integrate commit/tree identity when landed |

Board mechanics alignment (2026-12-28; board workflow note carries
the same mapping — the two texts must not diverge). The board's
status spellings and this file's state names are one lifecycle,
not two:

| Board status | 137 state | Meaning / gate |
|---|---|---|
| `READY` | — (pre-claim) | Seeded only, **unclaimed: no write authorised**. Owner must claim (below) before starting. |
| `CLAIMED` | `CLAIMED` | Row complete: exact paths, owner, claimed/expiry (below). |
| `IN_PROGRESS` | `IN-PROGRESS` | Maker working inside claimed scope (underscore = hyphen; same state). |
| `HANDOFF` | `RETURNED` | RETURN/handoff + manifest filed; awaiting QC/review/look verdict. |
| `QC/REVIEW` | `RETURNED` (QC pending) | QC/review running; becomes `QC-PASS` or `QC-FAIL` only on a filed verdict (§4). |
| `DONE` | `INTEGRATED` | Only after `QC-PASS` (art: §5.1 done definition) **and** integrator integration evidence. `QC-PASS` alone ≠ `DONE`. |
| `FAIL` | `QC-FAIL` (QC/review verdict) or terminal maker `FAIL` | Defect list filed; fix is a new/updated claim (§4.2). |
| `BLOCKED` | `BLOCKED` | Reason + unblock owner named in the row. |
| `BLOCKED (stale/EXPIRED …)` until the integrator adds an `EXPIRED` board value | `EXPIRED` | TTL passed (below); integrator-verified. |

- **Claim before write, release on integrate/expire.** No row = no
  write. A second Muse wanting a held scope queues a change-request
  or takes another lane; it never edits around the claim.
- **Expiry/TTL is real.** Every claim records claimed-at +
  expiry = **cycle end or 48h from claim, whichever first**
  (mirrors handoff expiry, 136 §6). The board has no
  Claimed/Expiry columns yet, so until the integrator adds them
  the owner writes `claimed: <ts>; expires: <ts>` in its own
  row's Next field and repeats both in the handoff manifest.
  The board's ">1 cycle, no update" stale flag is detection,
  not a grace period — it never extends the TTL. An expired
  claim's scope is free, its partial work is quarantined as
  evidence (not silently adopted), and the next claimant
  re-reads owner files before touching it (136 §4). Renewal =
  owner requests in its own row **before** expiry, with reason;
  integrator verifies and the new expiry is recorded the same way.
- **QC Muse + integrator fields live in the manifest until the
  board has columns.** The board row fields do not yet include
  QC Muse or Integrator. Both are still assigned at claim time
  (QC Muse ≠ maker Muse, §4; one integrator per cycle, §2.1)
  and are **required handoff-manifest fields** (`qc_muse:`,
  `integrator:`; §5.1 step 8 for the keyframe pipeline) until
  the integrator — as claimed board work, never an owner editing
  columns/other rows ad hoc — adds those columns. A manifest
  missing either field is an incomplete handoff: QC/integration
  does not start (`BLOCKED` until supplied). For art, `qc_muse:`
  names the Lane B Tier 2 reviewer; Neonyne's look verdict is a
  separate field, never conflated with it (§4.3).
- **Own-row updates vs integrator-only state column — reconciled.**
  The row **owner updates its own row** without an extra claim
  (board hygiene): claim-time scope/paths, `IN_PROGRESS`,
  `HANDOFF` + RETURN/evidence pointer, blocker, next, updated,
  expiry/renewal request. The **integrator verifies state
  transitions** and is sole writer/verifier of the closing
  states `QC-PASS` / `INTEGRATED` (`DONE`) / `EXPIRED`: the QC
  Muse files the verdict, the owner records the evidence pointer
  and proposes the transition, the integrator flips/verifies it.
  Until verified, report e.g. "`HANDOFF` (QC-PASS verdict filed,
  integrator verify pending)", never self-certified `DONE`. If
  the integrator made the change, the non-integrator Muse
  verifies (§4.4). Nobody edits another lane's row — file a
  change-request to owner + integrator. This keeps one verifier
  on closing state (39 §8) without making the integrator the
  typist for every progress update.
- **Conflict = stop that lane, not both Muses.** Overlapping scope
  discovered mid-flight: later claim yields, work is preserved as
  evidence, integrator re-splits. Never merge two live writes to
  one surface by hand-waving (39 §8.3 forbidden list applies to
  both Muses: no `git add .`, stash, branch switching, mass format
  in the shared checkout).

## 4. Independent QC across Muses — maker never self-QC

PB-D14/39 §12/58, strengthened for two Muses:

1. **QC Muse ≠ maker Muse, always, for code/proof.** Work made by
   Muse A's subagents is QC'd by a fresh-context subagent of
   Muse B, and vice versa. Same-Muse review — even a different
   subagent — is maker-side checking, not independent QC, and may
   not be reported as QC PASS. Rationale: the maker Muse wrote the
   brief, chose the decomposition, and shares the blind spots.
2. **QC judges the artefact + contract, not the maker's summary**
   (39 §16): acceptance criteria, owner playbook, deterministic
   gates first (tests/validators/captures), then judgement.
   Verdict is structured `PASS | FAIL | BLOCKED | NOT RUN` +
   evidence paths + specific defects (58); FAIL returns to the
   maker Muse's lane with the defect list — the QC Muse does not
   silently fix it (that would make QC the maker and void §4
   point 1 for the fix; a fix is a new claim, QC'd back across).
3. **Art is unchanged:** no independent art-QC gate on either Muse
   (PB-D14) — maker conformance + 126 review packet (role 05),
   Neonyne's look verdict decides and is final for the keyframe look. Cross-Muse
   art review may fill the 126 packet; it is never a verdict.
   Lane-B (non-maker Muse) art review runs the 126 §4 Tier 2
   conformance checklist (fix-round cap/escalation: 126 §4.1) as
   conformance evidence only. **Show-only-at-100%:** ordinary
   derivative work is shown/reported to Neonyne as done only at
   100% done — **validator no-FAIL + zero BLOCKER + integrated**
   (126 §1 step 5, §6) — with **no per-batch user accept/reject**.
   **Carve-out:** the keyframe/replacement look packet (126 §3,
   §6) and a 126 §4.1 escalation packet are shown before done,
   labelled look ask / escalation, never done/final. Candidate ≠
   final; a keyframe PASS locks the style reference only, and a
   frame is final production art only when it copies the locked
   keyframe and meets the done definition above (sole exception:
   a BLOCKER covered by Neonyne's named waiver, §5.1 step 7).
   Pixel Snapper banned (PB-D13) on both Muses.
   For MC sprite derivatives this review is the Tier 2 conformance
   check in §5.1 step 5 — against the user-locked keyframe only,
   never a substitute look verdict.
4. **Integrator ≠ QC of its own integration.** Post-merge integrated
   check (39 §10/§12) is run or verified by the non-integrator
   Muse when the integrator made the merged change; frozen-tree
   proof names tree/build identity in the digest (39 §19.3.7).
5. **QC capacity gates production on both Muses.** RETURNED work
   waiting on cross-Muse QC is inventory (39 §0.6): if the QC
   queue grows, the producing Muse stops spawning makers and
   helps clear QC/integration instead (§7).

## 5. Handoff pipeline — claim to integrated, no chat-only steps

```
claim (§3) → brief with data-as-of (39 §7, 136 §4.7)
  → maker subagent (maker Muse) → RETURN + handoff file (129)
  → cross-Muse QC (§4) → PASS: integrator integrates serially (39 §10)
                        → FAIL: defect list back to maker Muse, new claim
  → six-file sync + counts recount (136 §5/§7) → one digest (132)
```

- Every arrow is a file: claim row, brief, RETURN/handoff, QC
  verdict, sync, digest. A handoff that exists only in chat
  between the Muses does not exist (129 core claim).
- Handoffs carry date+cycle, author Muse/lane, receiver Muse,
  owner files summarised, and invalidation condition; expiry and
  indexing per 136 §6. The receiving Muse verifies load-bearing
  facts against owner files before acting — a handoff from the
  other Muse is evidence, not truth (136 §4.4).
- Pipeline states live on the claim board (§3), so either Muse
  can orient from disk alone after compaction/restart: board +
  CURRENT + LEDGER + BOUNDARIES, never the other Muse's memory.

### 5.1 Historical Keyframe Approval pipeline — superseded 2026-12-29, do not start

Why: batch-producing directions/actions before the user has
approved the MC's look multiplies an unapproved style across every
derivative and burns both lanes re-making it — the direct cause of
"lots of candidates, no MC progress". So MC production is gated on
one approved keyframe. **No batch production before keyframe PASS**
— no other directions, frames, actions, layers, or atlas built from
an unapproved keyframe, however parallelisable they look (§7 fan-out
applies *after* the gate, not around it).

Current lane assignment for this pipeline (board §Lane split):
**Lane A — production, Neonyne Muse** (makes the keyframe and all
derivatives); **Lane B — QC, Osama Muse on M2** (read-only GitHub
access; no Blender, Pixelorama, or Blazium on M2; Pillow
conformance checks only). Lane B never edits sprite pixels (§4.3)
and, being read-only, never executes the push/integration step —
that stays with Lane A / the cycle integrator (§6, board §Push
rules).

```
A-001: ONE Idle B south f0 keyframe, 512×768 master → 256×384
       cell, layers + dual daggers included (Lane A)
  → full user approval packet → Neonyne look verdict
      PASS → style-lock freeze (SHA-256 master + SHA-256 cell
               + manifest)
               → A-002+ derivatives, parallel batches (Lane A)
               → M2 Tier 2 conformance vs locked keyframe (Lane B)
               → BLOCKERs: max 1 fix round → recheck → integrate
               → done = validator no-FAIL + zero BLOCKER +
                 integrated (no per-batch user verdict)
      FAIL / NOT RUN → revise the same single frame, re-packet;
                       derivatives stay unclaimed
```

1. **A-001 = a single keyframe, nothing else.** Scope is exactly
   one frame: Elyra Idle B, south-facing (s), frame 0 (f0),
   authored as a **512×768 master → 256×384 cell** (PB-D1 cell),
   **including its true separate layers** (body / scarf-skirt /
   halo / core / weapon / effects; core layer present but empty
   in this front view — core is back-only) **and the short dual
   crystal daggers** gripped in both gloved hands on the weapon
   layer, plus maker conformance on that frame. Not a pack: no
   other directions/frames/actions, no atlas, no `game/`
   integration. The seeded board rows for
   A-001 and B-001 are **stale** (broad cycle-21 pack / broad
   review of it, `READY` seeded); each must be narrowed to this
   pipeline by its own owner at claim time before work starts
   (board workflow note, 2026-12-28) — **the narrowing note
   wins** over both rows until they are updated, and `READY`
   authorises no write (§3 mapping). Candidate path
   `studio/evidence/elyra-keyframe-south/` likewise needs a
   **claim row by its owner before any packet**: the Lane A
   owner claims/updates A-001 naming that exact path in Paths
   owned (status, claimed/expiry per §3) before the packet is
   sent to Neonyne or Lane B; files already sitting there are
   unclaimed candidate evidence, not a packet, until that row
   exists. A-001 is the critical path: it
   is claimed and produced before any other MC sprite claim, and
   progress is reported as "packet sent / verdict received", not
   as internal candidate counts.
2. **User approval packet, then verdict.** Lane A sends Neonyne
   one **full packet**: **512×768 master + 256×384 cell, each on
   dark and light backgrounds, plus true phone size in context**
   (and a labelled enlargement), a one-page manifest (step 8),
   and the exact question — PASS locks this look as the style
   reference for derivatives; FAIL names what to change in this
   one frame. This packet is the show-only-at-100% **carve-out**
   (§4.3): shown before done, labelled a look ask. Candidate ≠
   final art and PASS ≠ integration (PB-D14): PASS approves the
   *style reference only*; a frame becomes final production art
   only by copying the locked keyframe and meeting the done
   definition (validator no-FAIL + zero BLOCKER + integrated) —
   there is no separate per-batch/final-art user verdict.
   Silence is NOT RUN, and NOT RUN gates derivatives exactly like
   FAIL.
3. **Style-lock freeze on PASS.** The approved keyframe is frozen
   as the reference: **SHA-256 of the 512×768 master and SHA-256
   of the 256×384 cell**, canvas/anchor, palette, proportions,
   and the identity/outfit features the verdict approved are
   recorded in the A-001 handoff + manifest (126 §6/§11 packet
   template), and every derivative brief cites both hashes. The
   locked keyframe is immutable — changing it is a new keyframe
   approval (steps 1–2 again, new master+cell SHA-256 freeze),
   and derivatives made against the old hashes are re-checked or
   re-made, never silently carried over.
4. **A-002+ derivatives only after PASS + freeze, in parallel
   batches.** Remaining idle frames/directions and further
   actions are claimed as A-002, A-003, … in disjoint write
   scopes (§2–§3) and fanned out per §7, batch size bounded by
   Lane B conformance capacity (§4.5) — a batch that cannot be
   checked is inventory, not progress. Each batch brief cites the
   locked master+cell SHA-256 hashes and names its frames; a
   systematic deviation found in one batch stops sibling batches
   until the cause is fixed, instead of letting every batch
   inherit it. **No per-batch user accept/reject:** a batch is
   done at validator no-FAIL + zero BLOCKER + integrated (step 7
   named-waiver exception aside) and is reported in the digest
   with that evidence; Neonyne is asked again only for a
   replacement keyframe or a step 7 escalation.
5. **M2 Tier 2 conformance — vs the locked keyframe only.**
   Lane B (Osama Muse, M2) checks each derivative batch against
   the frozen keyframe + manifest, running the full 126 §4
   checklist: palette/proportion delta vs keyframe;
   registration/feet; alpha/clipping; **layer separation**
   (required layers non-empty where expected, nothing
   required-separate baked into the body, layers recompose
   exactly); **core back-only** (blue segmented spine core in
   genuine back views only, absent front/side/bust, no chest
   core); **purple rule** (purple only on scarf + inside lining);
   **halo interior transparent** (thin gold ring, interior alpha
   0, every stage); and **grip contact** (both daggers visibly
   gripped where wielded, no floating blade/crystals). Pillow
   covers the measurable lines (master/cell canvas size, alpha,
   anchor/bounding box, palette drift, frame count/naming,
   SHA-256 vs manifest); the identity lines are checked by
   **viewing the attached pictures** — metrics alone never pass
   them, and a checker that cannot view images records NOT RUN.
   That is the whole of Tier 2: conformance evidence, not an
   art/look verdict (PB-D14, §4.3); it cannot approve a style
   change, and M2's tool limits (no Blender/Pixelorama/Blazium)
   mean it never fixes pixels — defects return to Lane A as a fix
   claim. Missing or unreadable attachments = `BLOCKED`/`NOT RUN`
   for the check, never a FAIL on the art.
6. **Every finding is BLOCKER or NOTE, classified by Lane B.**
   **BLOCKER** = breaks the lock or the contract: wrong
   master/cell canvas or anchor, identity/outfit/palette drift
   from the locked keyframe, core visible outside back views or
   a chest core, purple beyond scarf + lining, filled halo
   interior, ungripped/floating daggers, broken layer separation
   or recomposite, missing/extra frames, alpha defects,
   SHA-256/manifest mismatch. A BLOCKER stops that batch from
   integrating (and from being done).
   **NOTE** = minor deviation that breaks neither lock nor
   contract: recorded in the verdict, does not block the batch,
   does not trigger a fix round, and is batched for later polish
   or a later polish pass (NOTEs are not held for a per-batch
   user packet — there is none). **Validator mapping (126 §5):
   validator FAIL = BLOCKER; validator WARN = NOTE** — a WARN
   never blocks or triggers a fix round. No unclassified defect
   lists, and no taste preference reported as a BLOCKER — taste
   is Neonyne's look verdict, already given at step 2.
7. **One fix round cap per batch.** Lane A gets exactly one fix
   round for a batch's BLOCKERs; Lane B then rechecks only the
   changed files and the original BLOCKER list. Still BLOCKER
   after that round = stop and escalate a decision packet to
   Neonyne (shown side-by-side vs the locked keyframe; the
   show-only-at-100% carve-out, §4.3): **a named waiver from
   Neonyne** / one named change Neonyne directs / reject the
   derivative(s) / unlock-or-replace the keyframe. The named
   waiver is the **only** accept exception — it names the exact
   BLOCKER(s), frame(s), and version waived, is recorded
   verbatim, and waives nothing unnamed; no agent-side "accept
   as-is", and NOTEs need no waiver. No second/third fix loop,
   and NOTEs never consume the round. A new style direction is a
   new keyframe (step 1), never a fix round. A batch is **done**
   only at validator no-FAIL + zero BLOCKER (or BLOCKER(s)
   covered by that named waiver) + integrated.
8. **Token-lean handoff, attachments mandatory.** Because M2 has
   read-only GitHub access, local/unpushed paths are invisible to
   Lane B: every Lane A → Lane B handoff **attaches the PNGs +
   manifest**; a path-only handoff does not exist (§5). The
   attachments are the **full packet**: 512×768 master + 256×384
   cell, each on dark and light backgrounds, plus true phone
   size in context (batch: also side-by-side vs the locked
   keyframe). The manifest is the whole brief — claim id, maker
   Muse/lane, **`qc_muse:` + `integrator:` (required until the
   integrator adds those board columns, §3)**, claimed/expiry,
   locked keyframe **SHA-256 master + SHA-256 cell**, file list with
   SHA-256 hashes, canvas/anchor, checks already run + result,
   known BLOCKER/NOTE items (named waiver verbatim, if any),
   next step — and nothing else: no re-briefed canon, no
   production history, owner files linked not copied (129/136).
   Lane B returns the same manifest
   annotated with its Tier 2 verdict (`PASS` / `FAIL` on named
   BLOCKERs / `BLOCKED` / `NOT RUN`, §4.2), so each round-trip is
   one small file plus the images, not a fresh essay from either
   Muse.

Unchanged by this pipeline: push-everything is allowed (assets
included, executed as integrator/Lane A claimed work — M2's
read-only access means Lane B never pushes), no APK publish/send,
no force-push (§6, board §Push rules), and the 10M-token hard rule
— at ≤10M left both Muses stop and push everything (§7, 74 §0.1).

## 6. Up-to-date data — both Muses, every handoff

136 applies unchanged, with three two-Muse sharpenings:

1. **Re-read at three points:** at claim (orient), before QC
   verdict, and before integrate/digest (136 §4.6) — parallel
   lanes on the *other* Muse move truth during your task, so
   orient-time truth is not report-time truth.
2. **Counts/metrics are integrator-recomputed from disk** at
   integrate time (136 §7), never summed from the two Muses' lane
   claims (136 §9 count drift). Each Muse reports its numbers as
   maker-reported with method + data-as-of until then.
3. **HEAD/tree identity is named per claim and per digest:**
   branch, HEAD, dirty state, origin-ref freshness (136 §7) —
   with two Muses writing, "the tree" without an identity is a
   stale claim. No routine fetch to freshen origin. Push rule
   (Neonyne, 2026-12-28): push everything is allowed, 2D/3D assets
   included, executed as integrator-claimed work per the claim
   board's §Push rules; no APK publish/send and no force-push.
   This file authorises no push by itself — the claim row does.

## 7. Max parallel subagents — each Muse, one shared ceiling

- **Each Muse spawns max parallel subagents** for its claimed
  lanes: fan out reads/research/review freely and disjoint writes
  up to the WIP/integration/QC capacity (39 §9, §19.3.6 pilot caps
  until superseded by evidence). "Max" means saturate the
  bottleneck-aware ready-set, not spawn to a number — capacity
  (39 §0.7) is a ceiling, not a target, and it is shared: two
  Muses each spawning to the ceiling against one integrator/QC
  queue just builds inventory faster.
- **Batch QC in parallel across the boundary:** when makers land,
  the other Muse spawns QC subagents the same turn (39 §12), one
  per returned pack, so cross-Muse QC is never a serial queue
  behind either coordinator.
- **One token reserve for both Muses** (74 §0.1): usage is checked
  against the single 10M-token hard rule; either Muse hitting the
  threshold stops both and triggers the upload rule. Per-ticket
  budgets (74) still apply; fresh-context lean briefs (39 §19.3.9)
  are how subagents on both sides start.
- **Heavy jobs stay serial across both Muses:** one full
  build/export/device lane at a time on the shared machine
  (39 §12); unique temp/output paths per subagent (39 §8.1).

## 8. Checklists and gates

Per cycle (integrator unless noted):

- [ ] Integrator named; lane split disjoint by write scope; every
      write claimed on the board before first edit (§2–§3). (Both.)
- [ ] Every claim names QC Muse ≠ maker Muse; no same-Muse
      review reported as independent QC (§4). (Both.)
- [ ] Handoffs are files, indexed, unexpired; pipeline state on
      the board, orientable from disk alone (§5). (Both.)
- [ ] Re-reads at claim/QC/integrate; data-as-of on every brief
      and report; counts integrator-recomputed; HEAD/tree named
      (§6, 136).
- [ ] Subagent fan-out saturates ready-set within WIP/QC capacity
      on each Muse; QC spawned same turn makers land; one token
      reserve checked (§7, 39/74).
- [ ] Six-file sync + one digest; expired/blocked claims aged,
      not silently carried (136 §5, BOUNDARIES tie-break 7).
- [ ] MC keyframe gate (§5.1): A-001 is the single Idle B south
      f0 keyframe only (512×768 master → 256×384 cell, layers +
      dual daggers included, full packet to Neonyne); no A-002+
      derivative batch claimed before Neonyne's keyframe PASS +
      style-lock freeze (SHA-256 master + SHA-256 cell recorded);
      FAIL/NOT RUN = revise the one frame, derivatives stay
      unclaimed. (Lane A.)
- [ ] Every derivative handoff attaches the full packet (master
      + cell, dark/light, phone size) + manifest (M2 is
      read-only) and cites the locked master+cell SHA-256; Lane B
      Tier 2 (126 §4, incl. core back-only / purple / halo
      interior / grip / layer separation) classifies every finding
      BLOCKER vs NOTE; at most one fix round per batch before
      escalation, whose only accept exception is Neonyne's named
      waiver; batch done = validator no-FAIL + zero BLOCKER +
      integrated, no per-batch user verdict; show-only-at-100%
      with keyframe/escalation carve-out. (Both.)

Gates: **NOT RUN** 2026-12-28 — TM1 claim board exists at
`studio/TWO-MUSE-CLAIM-BOARD.md` (created 2026-12-28) and is used
for one full cycle (owner: integrator; unblock: both Muses claim
through it for a full cycle — creation alone does not pass TM1);
TM2 one cycle with zero overlapping write scopes and
zero unclaimed writes (owner: coordinator; unblock: board audit
vs `git status`/diff paths); TM3 every code/proof QC verdict in
the cycle issued by the non-maker Muse (owner: role 11;
unblock: verdict files name maker Muse + QC Muse); TM4 handoff
pipeline run claim→integrated with no chat-only step (owner:
roles 01/13; unblock: board states + indexed handoffs); TM5
counts/digest from integrator recount with tree identity, stale
check recorded (owner: integrator; unblock: 136 §3/§10 evidence);
TM6 Keyframe Approval pipeline (§5.1) run end-to-end once: A-001
single-frame full packet (512×768 master + 256×384 cell,
dark/light, phone size) → Neonyne verdict → SHA-256 master+cell
freeze recorded → first A-002+ batch Tier 2-checked on M2 (126 §4)
from attached full packet + manifest with BLOCKER/NOTE
classification, ≤1 fix round, and done = validator no-FAIL +
zero BLOCKER + integrated with no per-batch user verdict
(owner: Lane A + Lane B; unblock: packet, verdict, and annotated
manifest on file — until the user verdict exists TM6 is NOT RUN
and no derivative batch may start).
Until TM1–TM6 pass, two-Muse operation is [Proposal] run under
39/129/136 as written — where this file and an owner file differ,
the owner file wins (BOUNDARIES tie-break 1).

## 9. Multi-Muse Unity coding — two or more Muses, no collisions (2026-12-29)

User direction: M2 joins the Unity C# rewrite for speed, and the
studio must handle **two or more Muses** in future. This section is
the operative contract; §2–§8 still apply, with "the other Muse"
read as "a different Muse". Sharing rule is **unchanged**: keep
M2/other Muses updated with docs/text only, **never send 3D model
files** (GLB/FBX/OBJ/STL/USDZ/BLEND/mesh) unless the user explicitly
changes sharing. M2 sending its own mesh packs to Lane A is separate.

### 9.1 Roles and lane letters

| Role | Rule |
|---|---|
| Integrator (one per cycle) | Lane A default. Owns hotspots (§9.3), merges serially, owns board/CURRENT/digest, verifies closing states. Rotates only at cycle boundary, never two at once. |
| Maker Muse | Owns claimed systems/files end-to-end: code + its tests + evidence. Spawns its own subagents inside its claim only. |
| QC Muse | **≠ maker Muse, always, for code/proof.** Fresh context, judges artefact + contract, files PASS/FAIL/BLOCKED/NOT RUN. Never silently fixes (fix = new claim, QC'd back across). |
| User | Look/feel verdict, publish/spend/delete/canon gates. No Muse self-approves these. |

Lane letters are permanent identities: **A** = Neonyne's Muse,
**B** = M2 (Osama's Muse), **C, D, …** = future Muses (§9.7).
Claim ids `<letter>-<nnn>`, sequential per lane, never reused.
A Muse may hold several claims only if write scopes stay disjoint
and QC capacity (§4.5) is not starved.

### 9.2 Default Unity system split (claim overrides, disjointness doesn't)

Canonical Unity project root once created at G0: `unity/`
(`Assets/`, `Packages/`, `ProjectSettings/`). Until the skeleton
exists, code claims are contract/spec/test-design only — nobody
writes blind C# against an uncreated project. First split:

| Lane | Default systems (separate folders) | Not theirs |
|---|---|---|
| A (integrator) | `Assets/Scripts/Core/`, `Player/`, `Camera/`, `Contracts/` (integrator-owned), build/Addressables wiring, MC candidate | B/C systems; self-QC |
| B (M2 code + meshes) | `Assets/Scripts/Enemies/` (AI/telegraphs), `UI/` (HUD/dialogue presenter), `Quests/` adapters; Chapter 1 meshes per mesh rules | Core/Player/Contracts edits; textures; mob/character models; below-90% mesh sends |
| C+ (future) | Next unclaimed system folder (e.g. `Audio/`, `Save/`, `World/` streaming) assigned at onboarding | Anything already claimed |

The split is a starting map, not a cage: any system can move lanes
by claim + handoff. What never moves is the rule — **one system
folder, one maker Muse at a time**; needing another lane's file =
stop, contract change-request (§9.4), owner or integrator edits.

### 9.3 File ownership and Unity hotspots

Integrator-only unless explicitly claimed by name:
`unity/ProjectSettings/`, `unity/Packages/manifest.json` + lockfile,
Addressables settings/groups/catalog config, Input Actions asset,
root `.asmdef` files, `Assets/Scripts/Contracts/`, main/bootstrap
scene, `LICENCES.md`, build scripts, `AGENTS.md`,
`studio/CURRENT.md`, claim board closing states, BOUNDARIES,
roadmap. Non-integrators file change-requests, never drive-by edits.

Unity-specific collision rules:
- **One Muse per scene/prefab file.** Parallel scene work uses
  additive scenes per area or separate prefabs; integrator assembles.
- **Never hand-edit Unity YAML** (`.unity/.prefab/.meta/.asset`) —
  guard-enforced (`tools/unity_guard.py`); editor/CLI generates it.
- `.meta` travels with its asset; rename/move only by owner +
  integrator note, so GUIDs never fork between Muses.
- Packages: one plugin added at a time, integrator claim, pinned
  version + licence row before use (146). No Muse adds a package
  inside a system claim.
- Generated files (Addressables catalog, Library/, build output)
  are never claimed, merged, or hand-resolved.

### 9.4 Interface contracts first — how parallel coding stays fast

Before two Muses code against each other, the integrator claims and
freezes a **contract** in `Assets/Scripts/Contracts/` (or docs until
skeleton exists): public interfaces/events, data schema (JSON/Yarn
node + flag names), save-schema version, Addressables addresses,
Input action names, bridge `get_state` keys. Then:
- Each side codes against the contract + a stub/fake, so neither
  waits for the other's implementation.
- Contract change = new claim citing both owners; breaking change =
  contract version bump + both sides updated in the same cycle, or
  it does not merge.
- Tests are written against the contract (EditMode/PlayMode), must
  fail first or be broken by independent QC, and travel with the
  system claim. Guard + bridge screenshot proof per 146 §6.

### 9.5 Branch / worktree rules

- **Each Muse works in its own checkout/worktree on its own
  branch** `muse/<lane>-<task-id>-<slug>`. No two Muses write one
  shared checkout; no branch switching, stash, or `git add .` in a
  shared tree (§3 conflict rule).
- Claim row must be **visible to the other Muses before work
  starts**: pushed branch/board update, or docs pack sent via
  connection. An unseen claim is not a claim.
- Integrator merges serially, one claim at a time, HEAD/tree check
  before each merge; merge conflicts in another lane's files go
  back to that lane's owner, integrator never hand-waves them.
- Current tree reality (2026-12-29): dirty, behind origin, no clean
  checkpoint yet — so until the checkpoint decision lands, Unity
  coding claims run in separate checkouts and hand off as branch/
  patch + handoff file. No plain pull/rebase/push over the dirty
  tree, no force-push, no push/APK/release without explicit user
  approval for that release.
- Heavy jobs (Unity editor/build/device) stay serial across Muses
  via process cap (`tools/engine_slot.sh`); unique temp/output
  paths per Muse/subagent.

### 9.6 QC rotation with 2, 3, or more Muses

- 2 Muses: A-made → B QCs; B-made → A QCs. Integrator-made merges
  are verified by the non-integrator.
- 3+ Muses: QC assigned at claim time to any Muse except maker
  (prefer the one who will integrate/consume the system next).
- Art unchanged: maker conformance + user look verdict; cross-Muse
  art review is evidence, never a verdict. Mesh sends keep ≥90%
  QC/reviews + manifest rule.
- QC queue is inventory: if RETURNED work waits, makers stop
  spawning and clear QC/integration first (§4.5).

### 9.7 Future Muse onboarding (Lane C, D, …)

1. Integrator assigns lane letter, records identity/owner + tool
   inventory (editor version, Blender/Marmor, device access) on
   the board; unknown tools = NOT RUN, never assumed.
2. Read list before first claim: `AGENTS.md` Unity truth,
   `studio/CURRENT.md`, this file §9, `workflows/146-unity-unity7.md`,
   claim board, BOUNDARIES locks. Docs pack sent text-only; no
   model files unless user changes sharing.
3. First claim is small, disjoint, contract-backed, with QC Muse
   named; it proves claim → handoff → cross-QC → integrate once
   before the new Muse takes a whole system.
4. Token rule applies to every Muse: check usage at claim/handoff;
   at 10M left, stop everything and upload everything (74 §0.1).
5. A Muse leaving/stopping: claims marked BLOCKED (owner confirm),
   partial work quarantined as evidence, scope freed only by
   integrator after TTL/owner release — never silently adopted.

### 9.8 Gates for this setup

NOT RUN until proven: MM1 one A claim + one B code claim run in
parallel with disjoint scopes and zero collisions; MM2 cross-QC
both directions filed (maker ≠ QC named in verdicts); MM3 one
contract frozen before parallel coding and honoured at merge;
MM4 integrator merge of both branches with HEAD/tree identity +
proof (tests/guard/bridge screenshot). Until MM1–MM4 pass, §9 is
[Proposal] run under §2–§8 + 146.

