# 126 — Art Agent Review Protocol

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: art review procedure only. Look/identity = `31`, art direction = `30`, cleanup = `120`, cast contract = `121`, portraits = `67`, verdict system = `58`. Owner files govern their subjects. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = role 05; unblock = body evidence.

**Simplified 2026-12-28 — two tiers only.** Repeated full-critique /
redo loops on every Elyra candidate produced no main-character art
progress, so review is now: **lock ONE good Elyra keyframe, Neonyne
approves the look, then copy that style** into derivatives checked by
a short objective checklist. There is no third tier, no per-derivative
full critique, and **no independent art-QC gate** (PB-D14).
**Artist PASS = production axis only** (no standing BLOCKER on the
applicable tier); it never means final/approved by itself.
**Neonyne's look verdict is final for the keyframe look.**
Makers never self-QC code/proof (§8). **Neonyne verdicts only
three things:** (1) the keyframe look, (2) unlocking/replacing
the locked keyframe, and (3) a §4.1 escalation (including a named
waiver, §4.1). There is **no per-batch user accept/reject**:
derivative batches are done on the §1 step 5 definition, not on a
user verdict per batch.
**Pixel Snapper is BANNED** (PB-D13) — never use it to make or clean
candidates; mention only as banned.

**Elyra locks (brief reference; `31` §6 owns the detail):** adult,
white bob, hood down; crimson eyes; thin gold halo (full → damaged →
breaks, story-permanent, never heal/rest-repaired), halo interior
transparent; no ear units; purple mourning scarf — purple on Elyra
only on scarf + inside lining; black fighting gown, minimal gold,
skirt panels sides/back, no centre panel, black hems; bare upper arms
with subtle seams; black gloves with gold trim; armoured thigh
boots; no chest core; blue segmented spine core (8 orbs,
upper-back→waist), back view only; no floating crystals; short dual
crystal daggers on a separate layer; idle A regal (exploration) /
B ready (combat) / C gentle (dialogue); 512×768 master → 256×384
cell, 8 directions guaranteed; true separate layers body /
scarf-skirt / halo / core / weapon / effects; android-flat
expressions early, softening later; normal/balanced palette, blue
allowed (no-blue rule removed; navy is never a violation).
Direction approved 2026-12-28; final production NOT approved.
**Final-art wording (exact):** a candidate is never final, and a
keyframe PASS locks the *style reference only* — it does not by
itself make any frame final or integrated. A frame may be called
final production art only when it copies the Neonyne-approved
locked keyframe **and** meets the done definition (§1 step 5:
validator no-FAIL + zero BLOCKER + integrated; sole exception =
a BLOCKER covered by Neonyne's named waiver, §4.1). No separate
per-batch or final-art user verdict creates final status.
Strictly-final art stays 0 until the first frame meets that
definition. State: `studio/CURRENT.md`.

## 1. Core flow — one locked keyframe, then copy the style

1. **Make ONE keyframe: Elyra Idle B, south-facing (s), frame 0
   (f0).** A single hero frame that carries Elyra's look: face,
   hair, halo, scarf, gown, proportions, palette, rendering
   style, true separate layers (body / scarf-skirt / halo / core /
   weapon / effects), and the short dual crystal daggers gripped
   in both gloved hands on the weapon layer. Authored as a
   **512×768 master → 256×384 cell**; both are part of the
   keyframe (the core layer is present but empty in this front
   view — core is back-only). Do not batch directions/poses/
   states before the keyframe is approved — batching an
   unapproved look only multiplies rework.
2. **Tier 1 review (§3)** — one full artist critique of the
   keyframe, then the packet goes to Neonyne.
3. **Neonyne approves the look.** That exact keyframe version
   becomes the **locked keyframe**: the style reference every
   derivative copies (palette sampled from it, proportions measured
   from it, rendering matched to it). On approval the freeze is
   recorded in the packet/manifest (§6, §11): **SHA-256 of the
   512×768 master and SHA-256 of the 256×384 cell**, plus
   canvas/anchor, palette, and proportions. Changed pixels = new
   version, new hashes. Only Neonyne can unlock or replace it; a
   replacement is a new keyframe needing Tier 1 + a new user
   verdict + a new master+cell SHA-256 freeze.
4. **Derivatives copy the locked keyframe.** Other directions,
   poses, idles A/B/C, walk/attack/hurt frames, damage stages, and
   layer variants are derivatives. They are judged by **Tier 2
   conformance (§4) only** — against the locked keyframe, not
   against a reviewer's fresh idea of Elyra.
5. **No per-batch user verdict.** A derivative batch is **done**
   when, and only when: **validator no-FAIL + zero BLOCKER +
   integrated** (NOTEs logged, non-blocking; sole exception to
   the zero-BLOCKER leg = a BLOCKER covered by Neonyne's named
   waiver at a §4.1 escalation). Done batches are reported in the
   digest with that evidence; they are not sent to Neonyne for
   accept/reject, and finishing one neither re-opens nor unlocks
   the keyframe. Neonyne is asked again only for a replacement
   keyframe or a §4.1 escalation.

The same flow applies to any other character/set that needs a look
lock: one keyframe, user approval, derivatives by conformance.

## 2. Authority — who may decide what

| Role | May do | May never do |
|---|---|---|
| **Maker agent** | Produce keyframe/derivatives; run the applicable tier checklist on its own work; assemble evidence (§6); declare known compromises | Self-certify look/identity; call art final/approved before the §1 step 5 done definition is met; hide a failed check |
| **Reviewing agent** | Tier 1: full critique of the keyframe once. Tier 2: objective conformance vs the locked keyframe. Record artist PASS/FAIL (production axis only) | Issue a look/final-art verdict; block on taste; re-litigate identity/style in Tier 2; invent new style demands mid-batch; review without viewing the actual pictures |
| **Independent code QC** | Re-run validators, atlas/manifest/data checks, import/budget proof; maker ≠ checker | Judge look/identity/style; overturn a Neonyne verdict |
| **Neonyne** | Approve/revise/reject the keyframe look; unlock/replace the locked keyframe; decide §4.1 escalations (incl. named waivers). No per-batch accept/reject is asked of Neonyne | — (verdict is final; agents record and execute it) |

Status words are rationed: agents may say `candidate`,
`locked keyframe v<N> (Neonyne-approved <date>)`,
`validator PASS/FAIL/NOT RUN`, `artist review PASS/FAIL/NOT RUN
(production axis)`, `integrated / not integrated`,
`verdict: <Neonyne's words>`. Agents may not say art is `approved`,
`final`, or `production-ready` unless the frame copies the
locked keyframe and meets the done definition (validator no-FAIL
+ zero BLOCKER + integrated, §1 step 5), citing the locked
keyframe approval + master/cell SHA-256 freeze and the done
evidence. A keyframe PASS alone is quoted only as
`locked keyframe v<N> (Neonyne-approved <date>)`, never as final
art. Changed pixels after a verdict/freeze are a new candidate
version with new hashes.

## 3. Tier 1 — Keyframe review (full critique, once)

Tier 1 runs **once per keyframe candidate, before the user packet**.
This is the one place full artist critique belongs, because this is
the frame whose style everything else copies.

The reviewer views the actual pictures (never filenames, metrics, or
the maker's summary; if it cannot view images, the review is
NOT RUN) and checks, in order:

1. **Phone-size pass** — keyframe at true gameplay size in context:
   identity reads in under a second, separates from dark
   backgrounds (black gown/gloves/boots/hems stay black, not grey).
2. **Identity pass** — the Elyra locks in the header, one by one,
   on the pixels (hood down, no ear units, no chest core and no
   visible spine core in this front view, purple only scarf +
   lining, skirt sides/back with no centre panel, gloves kept,
   dual daggers gripped in both hands, no floating crystals,
   android-flat expression).
3. **Craft/detail pass** — enlarged crops: face/eyes, hands/gloves,
   halo ring and transparent interior, scarf tail, hair shadows
   (no lilac/purple cast), alpha edges on light and dark, margins/
   clipping, feet on baseline.
4. **Style-lock pass** — is this frame copyable? Palette is
   normal/balanced and extractable, proportions are measurable,
   the 512×768 master reduces cleanly to the 256×384 cell,
   layers are true separate layers (body / scarf-skirt / halo /
   core / weapon / effects; dual daggers on the weapon layer,
   core layer empty in front view) that recompose exactly, and
   the rendering style can be repeated across directions without
   reinventing it each frame. A beautiful one-off that cannot be
   copied is a production problem, stated as such.
5. **Reduction pass** — greyscale value read and black-fill
   silhouette; identity survives both.

Findings are recorded as **BLOCKER** or **NOTE** (§5) with the exact
picture/region cited. If BLOCKERs are found, the maker fixes them
and the reviewer **verifies those BLOCKERs closed** (plus a spot
check that the fix broke nothing adjacent) — that verification is
not a second full critique and may not raise new style demands.
NOTEs never hold the packet. Then the keyframe packet (§6) goes to
Neonyne with the ask: **approve this look as the locked keyframe /
approve with named changes / reject**. Artist PASS here means only
"no standing BLOCKER, ready for Neonyne's look verdict."

## 4. Tier 2 — Derivative conformance (short checklist only)

Every derivative batch is checked **side-by-side against the locked
keyframe at the same scale**, against this checklist and nothing
else. Each line is objective **PASS / FAIL / NOT RUN** with evidence
(panel or measurement), recorded per batch:

- [ ] **Palette/proportion delta vs keyframe** — colours sampled
      from / matching the locked keyframe palette family, no
      per-frame hue or saturation drift; head height, body
      proportions, and overall scale match the keyframe (record the
      measured delta; FAIL = visibly a different character or
      off-palette, not a sub-pixel difference).
- [ ] **Registration/feet** — shared pivot/baseline with the
      keyframe; feet/boot contact on the baseline in every frame,
      no floating, sinking, or per-direction drift; no scale/
      position pop against neighbouring frames.
- [ ] **Alpha/clipping** — authored transparent background (alpha
      0), no baked background/checkerboard/matte fringe; halo,
      scarf tail, skirt, daggers, and boots inside cell margins,
      nothing clipped or touching the edge.
- [ ] **Layers non-empty / recomposite** — each required layer
      (body / scarf-skirt / halo / core / weapon / effects) carries
      its own pixels where the spec expects them (e.g. core layer
      empty in front view is expected and recorded, not a FAIL),
      nothing required-separate is baked into the body, and the
      layers recompose to the flattened frame exactly.
- [ ] **Core back-only** — blue segmented spine core (8 orbs,
      upper-back→waist) present in genuine back views, absent from
      front/side views and dialogue busts; no chest core anywhere.
- [ ] **Purple rule** — purple on Elyra only on the mourning scarf
      + inside lining; no purple hair shadows, daggers, core, or
      trim. (Blue/navy elsewhere is allowed, never a FAIL.)
- [ ] **Halo interior transparent** — thin gold ring, interior
      authored alpha 0, no filled/translucent disc or glow wash,
      at every halo stage.
- [ ] **Grip contact** — where daggers are wielded, both are
      visibly gripped by the gloved hands (handle in fist, blade
      follows grip, no floating blade, no blade through fingers);
      where the spec has daggers absent/sheathed, record N/A, not
      FAIL. No floating crystals in any frame.

**Hard limits on Tier 2:**

- **Objective PASS/FAIL only.** A line fails on evidence against
  the keyframe or a lock, never on preference.
- **No taste or identity re-litigation.** The locked keyframe
  already settled what Elyra looks like. "Face looks off",
  "scarf should be bigger", "style should be softer" are not
  Tier 2 findings — at most a NOTE (§5), usually omitted.
- **No new style demands mid-batch.** A reviewer who wants a
  different look raises it as a proposal to unlock the keyframe
  for Neonyne to decide; the current batch continues against the
  current lock.
- If every line passes, artist review is **PASS (production axis)**
  and the batch proceeds to integration. It is **done** only on
  the §1 step 5 definition (validator no-FAIL + zero BLOCKER +
  integrated) and is **not** sent to Neonyne for per-batch
  accept/reject.

### 4.1 Fix-round cap — max 1 per derivative batch

A derivative batch gets **at most one fix round** on agent
authority: Tier 2 FAILs → maker fixes → reviewer re-checks the
failed lines (and adjacent regression) once. If BLOCKERs still
stand after that round, agents **stop and escalate to Neonyne**
with the batch shown **side-by-side against the locked keyframe**,
failed lines and evidence labelled, and options: **a named waiver
from Neonyne** / one named change Neonyne directs / reject the
derivative(s) / unlock-or-replace the keyframe. The named waiver
is the **only** accept exception: it names the exact BLOCKER(s),
frame(s), and version waived, is recorded verbatim in the packet,
and waives nothing unnamed (NOTEs need no waiver — they never
block). There is no agent-side "accept as-is". No second
agent-initiated fix round, no quiet re-brief, no re-running Tier 1
on derivatives. A change Neonyne directs at escalation is a user
instruction, executed once and re-checked on the affected lines.

## 5. Severity — BLOCKER vs NOTE (only two)

| Severity | Meaning | Effect |
|---|---|---|
| **BLOCKER** | Breaks the game or the identity lock: a Tier 2 line FAIL, a validator FAIL, a header-lock violation (ear units, chest core, purple beyond scarf + lining, floating crystals, centre skirt panel, hood up, skin hands), broken layers/recomposite, clipped/floating frames, unreadable at phone size | Fixed before the packet where possible; counts against the §4.1 cap; if still standing after one fix round, escalated to Neonyne side-by-side — never silently shipped, never looped on |
| **NOTE** | Polish: a validator WARN, minor craft blemish, slight rendering unevenness, reviewer taste preference, anything that does not break the game or the lock | **Does not block the batch and needs no waiver.** Logged in the packet/notes list for a later polish pass; agents may not promote a NOTE to a blocking change |

**Validator mapping: validator FAIL = BLOCKER; validator WARN = NOTE.**
A validator FAIL therefore counts against the §4.1 cap
and the §1 step 5 done definition; a validator WARN is logged
non-blocking and needs no waiver.

The old LOCK / READ / CRAFT / TASTE classes are retired in this
protocol: map lock/readability breakage to BLOCKER, everything else
to NOTE. When unsure, ask "does this break the game or the identity
lock?" — if not, it is a NOTE. Severity is judged at intended
phone/gameplay size, not at 400% zoom.

## 6. Evidence and the user packet

Pictures first, then words. A **user packet** exists only for a
keyframe/replacement look ask (Tier 1) or a §4.1 escalation;
derivative batches get an evidence packet for the record/digest,
not a user accept/reject ask. Minimum packet either way:

1. **Pictures (full packet):** the **512×768 master + 256×384
   cell**, each on **dark and light backgrounds**, plus **true
   phone size in context** and a labelled enlargement; for a
   batch, also **side-by-side with the locked keyframe** at the
   same scale. Contact sheet built by script from the actual
   candidate files, panels labelled with
   file/state/direction/version, missing slots shown as gaps.
2. **Checklist:** Tier 1 findings or the Tier 2 table, PASS/FAIL/
   NOT RUN per line with evidence pointers; BLOCKERs and NOTEs
   listed separately (§5).
3. **Status, honestly:** validator and in-engine integration each
   PASS/FAIL/NOT RUN on the exact files; known compromises
   declared; for a keyframe, the **SHA-256 master + SHA-256 cell
   freeze** fields (§11) filled on approval. **Show-only-at-100%
   rule:** ordinary derivative work is shown/reported to Neonyne
   as done only at 100% done (validator no-FAIL + zero BLOCKER +
   integrated, §1 step 5). **Carve-out:** a keyframe/replacement
   look-approval packet and a §4.1 escalation packet are shown
   before done, labelled as what they are (look ask /
   escalation), never as done/final.
4. **The ask (keyframe/escalation packets only):** approve as
   locked keyframe / approve with named changes / reject (look
   ask), or named waiver / named change / reject derivative(s) /
   unlock-or-replace keyframe (escalation) — and what the verdict
   unlocks. Derivative batch packets carry **no ask**; they record
   the done evidence or the escalation.

Store packets under `studio/evidence/<slug>-<date>/` with the
candidate version in the slug. Evidence storage authorises nothing:
pushing/publishing 2D/3D assets keeps its own explicit Neonyne
approval.

## 7. Iteration — verdict to next version

1. Record Neonyne's verdict **verbatim**, with date, version, and
   packet path. Paraphrase drift is a defect.
2. **Approve keyframe** → it is the locked keyframe (§1) with its
   master+cell SHA-256 freeze recorded; start derivative batches
   under Tier 2. **Batch done** (validator no-FAIL + zero BLOCKER
   + integrated, no user verdict) → those derivatives become the
   reference for their set; NOTEs stay logged for a later polish
   pass.
3. **Approve with named changes / revise** (keyframe), or a named
   change / named waiver at escalation → only the named items;
   re-check only the affected Tier 2 lines (or BLOCKER closure for
   a keyframe). Unnamed "improvements" are a new proposal, not
   smuggled into the fix.
4. **Reject** (keyframe look, or derivative(s) at escalation) →
   re-brief that keyframe/derivative; do not polish a rejected
   direction into resubmission, and do not re-batch derivatives
   off an unapproved keyframe.
5. Show the delta: before/after (or derivative vs locked keyframe)
   at the same size, BLOCKERs closed/open; keyframe/escalation
   verdict (or named waiver) quoted at top where one exists.
6. Agent disagreement with a verdict is recorded once, briefly,
   then the verdict is executed. Loops end on Neonyne's verdict or
   the §4.1 escalation — never on agent exhaustion or a fourth
   polish pass.

## 8. Technical proof boundary

Validators, atlas/manifest checks, import settings, budgets, and
evidence scripts are **code**: independent QC, maker ≠ checker
(PB-D14, `58`). Technical PASS never upgrades look status; a look
verdict never waives a technical FAIL; both travel in the packet.
Known validator false-FAILs (e.g. superseded navy/blue) are labelled,
never cited as colour-law verdicts and never silently dropped. A
still-image review certifies no frame rate, memory, or on-device
readability; those are their owners' gates, NOT RUN until run.

## 9. Gates — NOT RUN

**Gates (2026-12-28): NOT RUN;** owner = role 05; checker =
independent code QC for packet/validator scripts only (PB-D14, art =
Neonyne); unblock = named evidence below.

| Gate | Check | PASS evidence | Status |
|---|---|---|---|
| AR1 Keyframe loop | One Elyra keyframe through Tier 1 → user packet → recorded Neonyne look verdict | Packet under `studio/evidence/` + verbatim verdict | NOT RUN |
| AR2 Derivative batch | One derivative batch checked Tier 2 side-by-side vs the locked keyframe, ≤1 fix round, escalated if BLOCKERs stand; done = validator no-FAIL + zero BLOCKER + integrated, no per-batch user verdict | Tier 2 table + side-by-side sheet + done evidence / escalation record | NOT RUN |
| AR3 No-gate discipline | Packet language audit: artist PASS/FAIL only as production axis; no taste/identity re-litigation or new style demands in Tier 2; NOTEs non-blocking; final only per the header final-art wording (locked keyframe + done definition) | Review record over sampled packets | NOT RUN |

Chapter 1 / Gate 1A status is unchanged by this file. No gate here
is an art-QC gate: AR1–AR3 test the **protocol**; art itself remains
Neonyne's verdict (PB-D14).

## 10. Anti-patterns

1. **Redo loops.** Full critique on every derivative, round after
   round, no art shipped. Tier 2 + the §4.1 cap are the fix.
2. **Batching before the lock.** Eight directions of an unapproved
   look. One keyframe first (§1).
3. **Agent art-QC gate / taste as lock.** Blocking on preference, or
   citing "quality" as if it were a PB-D lock. Name the broken lock
   (BLOCKER) or log a NOTE.
4. **Identity re-litigation in Tier 2.** Re-arguing the look the
   locked keyframe already settled; new style demands mid-batch.
5. **NOTE creep.** Polish items quietly treated as blocking, or
   promoted to blocking by agents.
6. **Review without looking.** Findings from filenames/metrics/the
   maker's summary. Unseen = NOT RUN.
7. **Zoom-only review.** Fine at 400%, unreadable at phone size.
8. **Silent fix / verdict laundering.** Changed pixels under an
   approved/frozen version (hashes no longer match); paraphrasing
   Neonyne into broader approval.
9. **Direction/keyframe PASS laundered into final art.** Approved
   direction ≠ final art, and a locked keyframe is a style
   reference, not final art by itself; strictly-final stays 0
   until a frame copying the locked keyframe meets the done
   definition (validator no-FAIL + zero BLOCKER + integrated).
   Equally: inventing a per-batch user accept/reject (or a
   separate final-art verdict) the protocol does not ask for.
10. **Pixel Snapper.** Banned (PB-D13), full stop.

## 11. Packet template (copy-paste)

```md
# Art packet: <keyframe|batch|escalation> <subject> v<N> — <date>
Maker: <agent> · Route: <drawn/generated+cleanup> · Spec: <owner sections>
Locked keyframe: <Idle B s f0 version + Neonyne approval date, or "none — this packet asks to lock it">

## Pictures (full packet)
<512×768 master + 256×384 cell, each on dark + light backgrounds,
true phone size in context + labelled enlargement;
batch/escalation: also side-by-side vs locked keyframe>

## Freeze (keyframe; filled on Neonyne approval, cited by every derivative)
Master 512×768 SHA-256: <hash> · Cell 256×384 SHA-256: <hash>
Canvas/anchor: <…> · Palette/proportions: <…> · Layers: body/scarf-skirt/halo/core/weapon/effects

## Tier 1 findings (keyframe) / Tier 2 checklist (batch)
<per-line PASS/FAIL/NOT RUN + evidence; BLOCKERs and NOTEs separate>
Fix rounds used (batch): 0/1 · Escalation: yes/no · Named waiver (if any): <verbatim, exact BLOCKERs/frames/version>

## Status
Validator: PASS/FAIL/NOT RUN · Artist review (production axis): PASS/FAIL/NOT RUN · Integrated: PASS/FAIL/NOT RUN
Done (batch): validator no-FAIL + zero BLOCKER + integrated = yes/no · Declared compromises / logged NOTEs: <plain words>

## Verdict ask (keyframe/escalation only; batch packets: "none — no per-batch user verdict")
<keyframe: approve as locked keyframe / named changes / reject ·
escalation: named waiver / named change / reject derivative(s) / unlock-or-replace keyframe
+ what the verdict unlocks>
Evidence: studio/evidence/<slug>-<date>/
```

## 12. Sources

Local owners (pointer only; they win on conflict):
`BOUNDARIES.md` (PB-D1–PB-D15), `31-character-design.md` (identity
§6/§6A, heraldry §7.1), `30-art-direction-bible.md` (colour law),
`120-ai-2d-sprite-cleanup-consistency.md` (cleanup, metrics),
`121-hd2d-sprite-cast-contract.md` (contract, validator §9),
`67-dialogue-portraits-expression-art.md` (portraits),
`58-qc-quality-control.md` §11A (art verdict system),
`41-asset-pipeline-import-validation.md` (manifest/budgets).

*End of Playbook 126.*
