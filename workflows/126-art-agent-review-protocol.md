# 126 — Art Agent Review Protocol

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: art agent review protocol — maker conformance, agent visual review, defect list, Neonyne verdict packet. Look/identity = 31, cleanup = 120, cast contract = 121, portraits = 67, verdict system = 58. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = role 05; unblock = body evidence.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D26 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

**Latest locks (2026-12-28, LEDGER D24–D28; BOUNDARIES PB-D1–PB-D15):** blue/navy allowed; Elyra — **no ear units, no chest/side core, blue segmented spine core back upper-back→waist (8 orbs as drawn), purple scarf + inside lining (<15%), gloves kept, 0 floating idle crystals, Dual short pure-crystal daggers separate combat layer, Sword/Scythe paused**; **512×768 master → 256×384 cell, masters never resident**; **D27 no hard RAM cap (~512 MiB sprite / ~1.5–2 GB game guides, 12 GB class first)**; **residency adoption EXECUTED cycle 18, audit FAIL/G6 NOT PASS** (CURRENT); **D28 no borders/open soft gating**; Elyra merged candidate validator PASS, look NOT RUN/not final. Gates below stay NOT RUN until evidence runs.

**User decisions recorded (2026-12-28):** Neonyne authorised cast-art fix
work ("fix cast art") and gave Elyra's user look verdict as approved
("Elyra approve"). Scope limits: Elyra's approval covers Elyra only, as
shown for that verdict — it does not approve other cast, and changed
pixels are a new candidate (§9.4). Every other cast member still needs
their own Neonyne look verdict. There is no independent art-QC gate
(PB-D14): maker conformance + agent visual review prepare the packet,
Neonyne's verdict decides. Authorisation to fix is not completion —
no cast-art fix is done until its evidence packet (§7) exists and
Neonyne has given the look verdict on that version. This record also
does not authorise pushing/publishing 2D/3D assets (§7.2).

## 1. Purpose — the one gap this file owns

Eclipsia art is made by agents, reviewed by agents, and judged by
Neonyne. The owners already decide what art should be: `31` identity
and cast look, `30` art direction and colour law, `120` AI sprite
cleanup and batch consistency, `121` the sprite-cast contract, `67`
portraits, `58` §11A the art verdict system. What nobody owned is the
**review procedure between "maker thinks it is done" and "Neonyne
gives the look verdict"**: what the maker must check before showing
anything, how a reviewing agent actually looks at the pictures and
writes a defect list, what evidence goes in the packet, and how a
verdict turns into the next iteration without drift, silent changes,
or an agent quietly promoting its own taste into a gate.

This file is that procedure. It defines no new look, palette, size,
or identity rule; where it lists a lock it points at the owner file,
and the owner wins on any conflict (BOUNDARIES tie-break rules).

**Core rule (PB-D14):** there is **no independent art-QC gate**.
Maker conformance + agent visual review prepare an honest packet;
**Neonyne's look verdict decides art, and it is final.** An agent
review can find defects, cite locks, and recommend; it cannot pass,
fail, approve, or block art on taste. Independent QC exists for
code and technical proof only (§10).

### 1.1 Scope

In scope: every art candidate shown for a look verdict — Elyra and
cast sprites, android-flat softened portraits (no borders), NPC/enemy sets, dual-dagger art (no floating crystals), props,
environment dressing, icons/UI art, VFX stills, concept sheets.
The checklist depth scales with the asset (§4.3); the authority
rules (§2) never scale down.

Out of scope: making technique (owner files), animation timing
verdicts from stills (motion needs motion evidence, `05`/`25`),
audio, writing, balance, and any claim about device performance.
A still-image review never certifies frame rate, memory, or
on-device readability; those are their owners' gates, NOT RUN
until run.

## 2. Authority — who may decide what

| Role | May do | May never do |
|---|---|---|
| **Maker agent** | Produce the candidate; run the §4 conformance checklist on its own work; assemble evidence (§7); state known compromises honestly | Self-certify look/identity; call its own art "final", "approved", or "production" on look grounds; hide a failed check |
| **Reviewing agent** (visual review, §5) | Look at the actual pictures; list defects against locks, owner specs, and readability; rank severity; recommend fix / show-as-is / re-brief | Issue an art PASS/FAIL; block a packet on taste; substitute its preference for Neonyne's; review from filenames, metrics, or the maker's description without seeing images |
| **Independent code QC** | Re-run validators, atlas/manifest/data checks, import and budget proof (`41`/`58`/`121` §9); maker ≠ checker | Judge look, identity, or style; overturn a Neonyne verdict |
| **Neonyne** | Accept, accept-with-changes, revise, or reject any art on look grounds, at any stage, including art that passed every checklist | — (verdict is final; agents record and execute it) |

Consequences that follow from PB-D14 and are not optional:

1. **Checklist-clean ≠ good.** A candidate can satisfy every lock
   and still be rejected by Neonyne. That is the system working,
   not a checklist failure to argue with.
2. **Checklist-dirty ≠ shown anyway.** Objective lock/spec defects
   (§5.3 class LOCK) go back to the maker before the packet is
   shown, so Neonyne's verdict time is spent on look, not on
   catching a purple dagger crystal / floating crystal / ear unit / chest core. This is conformance, not an art-QC
   gate: the reviewer cites the lock, not a preference.
3. **Taste findings never block.** Class TASTE notes (§5.3) travel
   inside the packet as labelled agent opinion. Neonyne may ignore
   them without explanation; the loop does not re-litigate them.
4. **Status words are rationed.** Agents may say: `candidate`,
   `conformance-checked` (with evidence), `shown <date>`,
   `verdict: <Neonyne's words>`. Agents may not say art is
   `approved`, `final`, `locked`, or `production-ready` on look
   grounds unless quoting a recorded Neonyne verdict for that
   exact version. A new version after a verdict is a new candidate
   until Neonyne says otherwise (§9.4).
5. **Maker ≠ code checker still holds.** The one independence rule
   PB-D14 keeps — makers never self-QC code/proof — applies to
   every script, validator, and proof claim in the packet (§10).

## 3. Inputs — freeze the brief before review

Review against a written brief, never against memory of a chat.
Before §4 starts, the packet header records:

- **Subject + version:** asset/set name, version tag (`v1`, `v2`, …),
  date, maker, source route (drawn / generated-then-cleaned per
  `120` / modelled-rendered where allowed — portraits never
  3D-render, PB-D10).
- **Owner spec pointers:** the exact files/sections the candidate
  claims to satisfy (e.g. `31` §6 identity, `121` §1–§5 contract,
  `67` §5 expression set, `30` colour law). "Looks like the
  reference" is not a spec.
- **Reference set:** the approved reference images the candidate is
  judged beside (identity sheet, prior accepted version, cast
  line-up). If no approved reference exists, say so — the packet
  is then asking Neonyne to set the reference, which is a bigger
  ask and must be labelled as one.
- **Intended context:** where it will be seen (iso gameplay at
  phone size, dialogue box, icon slot, banner in town), because
  readability is judged there, not at 400% zoom.
- **Known compromises:** anything the maker already knows is off,
  deferred, or faked. A compromise discovered by the reviewer that
  the maker knew and omitted is a process defect, recorded as such.

If the brief itself contradicts a lock, stop: that is a brief
defect for the coordinator/Neonyne, not something review averages
away.

## 4. Maker conformance checklist

The maker runs this on its own candidate **before** agent review,
records pass/fail per line with evidence pointers, and fixes or
declares every failure. Unrecorded = not checked. The checklist is
conformance to written specs; it contains no taste items by design.

### 4.1 Universal (every art candidate)

- [ ] Correct asset, correct version, files named per owner spec;
      manifest/atlas entries match the files on disk (`41`/`121`).
- [ ] Dimensions, cell, pivot/baseline, padding per contract
      (`121` §1 for cast; owner file for other art); no edge contact,
      no clipped extremities, halo, scarf, or weapon inside the cell
      unless the spec puts it on a separate layer.
- [ ] Alpha clean: no baked background/checkerboard, no matte
      fringe on black, white, and town-colour backgrounds (`120`).
- [ ] Colour law (`30`, PB-D5), **normal palette**: white =
      sanctuary/Elyra; purple = corruption + Elyra **inside lining
      only**; red = danger/telegraphs/eyes/gems; blue identity =
      Elyra's **blue segmented spine core, back only (8 orbs as drawn)** (blue/navy allowed
      elsewhere — never flag blue alone as a violation); clothing
      black+gold. Telegraphs RED, shape+colour (PB-D5). **No borders**
      baked into/around sprite or portrait; Elyra 512×768 master →
      256×384 cell.
- [ ] Reserved identity elements belong to their owner only (§6);
      no NPC/enemy borrows Elyra's reservation (`31` §6).
- [ ] Set completeness: every direction/state/expression the spec
      counts is present or explicitly listed missing (`121` §3,
      `67` §5); mirrored frames follow `121` §2 (body flip +
      unmirrored asymmetry overlays, or recorded acceptance) — a
      byte-identical copy is not a mirror.
- [ ] Batch consistency: same scale, baseline, head height, light
      direction, and palette family across the set; no per-frame
      hue/scale drift (`120`).
- [ ] Validator/metrics run where one exists (`121` §9 sprite
      validator, `120` §9 metrics) and output attached — including
      known false-FAILs labelled as such (e.g. a superseded
      navy/blue FAIL is never cited as a colour-law verdict,
      PB-D4; `121` §9 check 4).
- [ ] In-context capture exists: the candidate in its real scene/UI
      at gameplay/phone size, not only on a transparent backdrop.
- [ ] Provenance recorded: source, tool route, cleanup steps
      (`120` intake); raw generation is never presented as the
      shipped sprite.

### 4.2 Identity locks (Elyra and heraldry — see §6 for detail)

- [ ] Gloves: black cloth with gold trim, intact at full health /
      DMG0 (PB-D3); damage tears only per damage stage (`31` §6A,
      `121` §4).
- [ ] Core/ears: **no ear units, no chest core**; **short blue spine
      core on the back only** (back views only; front/side/portrait
      bust shows no core).
- [ ] Crystals/daggers: **no floating crystals** (idle/portrait = 0);
      **short dual crystal daggers**, white family, never purple,
      separate combat layer, never baked into body/cloak (`121` §5).
- [ ] Heraldry: #14101C field + small red cross, consistent
      proportions on every banner/guard tabard (`31` §7.1, `30`
      §4.1; PB-D4 chosen heraldry).

### 4.3 Depth by asset type

| Asset | Extra conformance beyond §4.1 |
|---|---|
| Elyra sprite set | §6 in full; 8 directions guaranteed / 16 stretch uniform per character (`121` §2); DMG0 base + DMG1–DMG3 overlays, DMG4 pulse-only with zero drawings (`121` §4); dual daggers counted separately, idle 0 floating |
| NPC/enemy set | Cast-matrix slot (`31` §7); anti-clone ≥3 differences (`121` §8); Elyra protection checked; tier cell/state set (`121` §3/§8) |
| Portrait set | Detailed 2D only (PB-D10), **android-flat with softening, normal palette, no borders**; class expression count (`67` §5); base locked before expression layers; parade sheet updated (`67` §13 G1) |
| Prop/environment | Scale vs cast/door reference in capture; palette family vs town (`30`/`04`); no reserved-colour theft; sorting/occlusion behaviour shown, not asserted |
| Icon/UI art | Reads at slot size in greyscale (shape+colour, PB-D11); no placeholder ships (`51`) |
| Concept sheet | Labelled concept, not candidate; variants counted; selection ask stated (`30` §8A) |

## 5. Agent visual review — show pictures, list defects

### 5.1 The reviewer must actually look

The reviewing agent opens and views the images themselves — the
candidate files, the contact sheets (§7), and the in-context
captures. Reviewing from the maker's summary, filenames, validator
JSON, or a previous version's pictures is not a review; if the
reviewer cannot view images in its environment, it says so and the
review is NOT RUN, never simulated. Every defect cites the exact
picture it was seen in (§5.4), so Neonyne and the maker can find
the same pixels.

### 5.2 Viewing passes (in order)

1. **Phone-size pass first.** Candidate at true gameplay/dialogue
   size, in context. What reads in under a second? Who is it?
   What merges into the background or the crowd? Defects found
   here outrank defects only visible zoomed in.
2. **Set pass.** Whole set together (all directions / expressions /
   line-up): drift between frames, one direction that is a
   different character, scale/baseline jumps, clone NPCs.
3. **Identity pass.** §6 locks one by one, on the pictures, at
   both sizes. Back view checked for what it must still say
   (hair/cloak/scarf/posture, `121` §2).
4. **Detail pass.** Enlarged crops (labelled enlargement, nearest-
   neighbour for pixel work): hands/gloves kept (never skin hands), face/eyes, no ear units/chest core, spine core in back views, dagger tips / no floating crystals, heraldry cross, alpha edges on light and dark, no borders.
5. **Reduction passes.** Greyscale (value read, telegraph shape),
   black-fill silhouette beside cast mates (`31` §2.1), and — for
   portraits — the parade grid (`67`).
6. **Comparison pass.** Beside the reference set and the previous
   version: what changed, what regressed, what the last verdict
   asked for and whether this version does it (§9).
7. **Motion honesty pass.** If the claim involves animation, the
   evidence must move (clip/GIF/in-engine capture). A stills review
   records motion claims as NOT RUN.

### 5.3 Defect classes and severity

| Class | Meaning | Effect |
|---|---|---|
| **LOCK** | Contradicts a PB-D lock, owner spec, or §6 identity lock | Return to maker before showing; cite the lock/section |
| **READ** | Fails its job at intended size/context: unrecognisable, merges with crowd/background, telegraph unclear, expression misread | Maker fixes or packet shows it as a declared compromise with the capture that proves the problem |
| **CRAFT** | Visible quality defect within spec: fringe, banding, mushy detail, inconsistent light, sloppy edges | Maker fixes if cheap; otherwise listed in packet for Neonyne to weigh |
| **TASTE** | Reviewer preference with no spec behind it ("I'd push the scarf bigger") | Labelled opinion inside the packet; never blocks, never re-raised after Neonyne ignores it |

Severity inside a class is by player impact at intended size, not
by zoomed-in ugliness: a LOCK defect invisible in game still
returns (locks are locks), a CRAFT defect invisible at phone size
ranks below one that shimmers in motion.

### 5.4 Defect list format

One row per defect; no prose-only findings. Vague rows ("face
looks off") are returned to the reviewer to specify or reclassify
as TASTE.

| Field | Content |
|---|---|
| ID | `AR-<packet>-<n>`, stable across iterations of the same packet |
| Class | LOCK / READ / CRAFT / TASTE |
| Where | File + direction/state/expression + region ("`elyra_se_idle`, left glove") and the contact-sheet panel that shows it |
| Seen | What is actually in the picture, in plain words |
| Rule | Lock/owner section it breaks, or "none — taste" |
| Fix | Smallest concrete change that would close it, or "re-brief" if cleanup would have to invent identity (`120` §1: reject, don't rescue) |
| Status | open / fixed in vN / declared compromise / withdrawn |

The review closes with a short summary: pictures viewed (list),
passes run, defect counts by class, and one recommendation —
`fix-then-show`, `show with declared compromises`, or `re-brief`.
The recommendation is advice to the maker/coordinator; the packet
still goes to Neonyne with the defect list attached either way
once LOCK defects are cleared or explicitly escalated.

### 5.5 What the reviewer must not claim

- Anything about frames, directions, or states not in the pictures
  viewed; unseen = NOT RUN, listed by name.
- Device readability, performance, or battery from desktop captures.
- That Neonyne "will like it" / "approved similar before" as a
  substitute for the verdict; prior verdicts are cited verbatim
  with version, or not cited.
- Identity certainty from a single front view: directions, back
  view, and crowd context are where identity actually fails.

## 6. Identity locks — the review checklist

Owners: `31` §6/§6A (design), `121` §4/§5 (production), `67`/`122`
(portrait crop, android-flat softening, no borders), latest user locks
in the header; PB-D2/PB-D4 identity wording is flagged conflict-side. This section is the
reviewer's pointer list, not a second definition.

### 6.1 Gloves (PB-D3)

- **Gloves kept:** black **cloth** gloves with **gold trim**, intact at full health
  (DMG0). Skin hands, bare robotic hands, or a mechanical shell at
  full health = LOCK defect (`31` §12 item 12).
- Gloves read as gloves at gameplay size, separated from cloak/
  dress mass (`31` §4); gold trim points visible, not a gold mass.
- Damage progression only with damage stage: DMG1 one torn glove +
  one gold joint showing; DMG2 left forearm exposed (pale steel +
  gold joints + thin blue seam, trim scraps remain); DMG3 both
  gloves torn away, remnants persist; DMG4 pulse only (`31` §6A,
  `121` §4). Robotics showing at DMG0, or intact gloves at DMG3,
  are both LOCK defects.
- Fighting outfit stays light armour with less arm armour; heavy
  plate creeping in via generation = LOCK/READ defect.

### 6.2 blue segmented spine core, back only (8 orbs as drawn) (no chest core, no ear units)

- **No chest core** in any view/portrait; **no ear units**. **Short
  blue spine core on the back only**: present in genuine back views,
  absent from front/side chest read and dialogue busts. A chest core
  or ear units present = LOCK defect; spine core missing in a back
  view = LOCK defect; front view showing no core is correct.
- Short/small: a spine core, not a glowing weak-point target or a blue
  torso. Blue/navy elsewhere is allowed (normal palette) and is never
  itself a violation; the spine core is Elyra-only — the same core on
  an NPC/enemy is an identity-theft LOCK defect.
- Damage states: thin blue core-glow seam at exposed areas, pulse
  only at DMG4, slow, no strobe (`121` §4).

### 6.3 No floating crystals; short dual crystal daggers

- **No floating crystals**: idle/portrait pictures show 0. Combat
  pictures show exactly the **short dual crystal daggers**, separate
  combat layer, never baked into body/cloak (`121` §5). Count them
  in the picture. PB-D2 12-shard presentation is the flagged conflict
  side (123-Q1, not settled), not a conforming candidate.
- **White family, never purple**, at every damage stage; brightness
  change at low HP is never a hue change. Blue belongs to the short
  spine core (back only), not as dagger tint (`121` §9 check 6).
- No NPC/enemy uses Elyra's dual crystal daggers; crystal-like enemy
  spikes must not read as Elyra's reservation (`31` §2.2/§6).

### 6.4 Heraldry (PB-D4, chosen heraldry)

- **#14101C field + small red cross**, same proportions on every
  banner, guard tabard, and motif chip (`31` §7.1, `30` §4.1,
  `67` §9). A cross that grows, recolours, or changes field colour
  between assets = LOCK defect; blue/navy fields are not a
  substitute heraldry just because blue is allowed elsewhere.
- Heraldry is faction identity, not decoration: corrupted/torn
  variants keep the base readable enough to say what was torn
  (`31` §8).

### 6.5 Rest of Elyra's reservation (pointer)

White bob, red eyes/gems, thin gold halo, **no ear units, no chest
core, blue segmented spine core (back, 8 orbs as drawn) back only, purple scarf + inside lining (<15%),
gloves kept**, black cloak (hood off/down), outfit/boots per the
current direction — `31` §6 owns the full list and protection rules
(no other character combines them), subject to the flagged D24/D25 vs
PB-D2/PB-D4 conflict (not settled). The reviewer checks the
combination, not only single items: a white-bobbed NPC borrowing the
inside-lining purple/halo/spine-core combination still fails protection.

## 7. Evidence and contact sheets

Evidence is pictures plus the minimum text to trust them. A packet
without pictures is not shown; pictures without labels are not
evidence.

### 7.1 Contact sheet spec

One sheet per set (directions, expressions, line-up, damage
stages), built by script from the actual candidate files — never
hand-assembled from older exports:

- **Panels labelled** with file/state/direction and version; grid
  order matches the spec order (`121` §2 direction order, `67` §5
  expression order) so missing slots are visible as gaps.
- **True size + enlargement:** one row at intended display size,
  enlargements labelled with factor and nearest-neighbour scaling
  for pixel work; no smoothing that hides fringe or mush.
- **Backgrounds:** transparent-checker plus one light, one dark,
  and the real town/UI context capture; fringe hides on exactly
  one background, so one background proves nothing (`120`).
- **Reductions:** greyscale and black-fill rows for cast/portraits
  (`31` §2.1, `67` G1); crowd/line-up panel with cast mates and a
  scale reference (door/well/Elyra) where scale is claimed.
- **Reference panel:** approved reference or previous version beside
  the candidate, same size, labelled with its version/verdict.
- **Defect pins:** LOCK/READ defects marked on the panel they were
  found in, keyed to the §5.4 IDs.

### 7.2 Packet contents and storage

Packet = brief header (§3) + maker checklist (§4, with failures
declared) + contact sheets + in-context captures + validator/
metrics output where applicable + defect list (§5.4) + the verdict
ask (§8). Store under `studio/evidence/<slug>-<date>/` with the
candidate version in the slug; the packet text names that path.
Evidence storage is not asset approval: nothing here authorises
pushing 2D/3D assets or publishing anything — those keep their own
explicit Neonyne approvals.

### 7.3 Honesty rules for evidence

- Captures come from the real renderer/scene where context is
  claimed; a mock composite is labelled mock and proves layout
  intent only.
- No cherry-picked direction: if `n` (back) is weak, it is in the
  sheet. Missing states appear as labelled empty slots.
- Dates and versions on every sheet; a sheet from v1 never
  evidences v2.

## 8. Presenting to Neonyne — the verdict packet

Order matters: **pictures first**, then words. Neonyne judges the
look; the text exists to make the judgement informed, not to
pre-argue it.

1. **The pictures:** contact sheet(s) and in-context capture at
   phone size, shown directly in the message/digest — not only as
   file paths Neonyne must open to see anything.
2. **What this is:** one or two lines — subject, version, where it
   will be seen, what changed since the last version/verdict.
3. **The ask:** exactly what verdict is wanted, as options where
   possible (accept / accept with named changes / revise direction
   / reject), plus what accepting unlocks (next set, production
   batch) and what it does not.
4. **Declared compromises and open defects:** READ/CRAFT rows that
   remain, in plain words, with the panel that shows each. TASTE
   notes last, labelled agent opinion.
5. **Evidence pointers:** packet path, checklist, validator output
   — available, not dumped.

Batching: one verdict ask per packet; related small asks may share
a digest, but each keeps its own pictures and options. Never bury
a look verdict inside a status report, and never ask Neonyne to
verdict art that still carries uncleared LOCK defects unless the
escalation itself is the ask ("lock X blocks this; decide").

## 9. Iteration loop — verdict to next version

1. **Record the verdict verbatim**, with date, version it applies
   to, and packet path, in the packet/ledger the coordinator owns.
   Paraphrase drift ("she basically liked it") is a defect; quote
   or mark as summary.
2. **Classify the response:** accept (this version becomes the
   reference for its set), accept-with-changes (named changes only),
   revise (direction kept, execution reworked), reject (re-brief;
   do not polish a rejected direction into resubmission).
3. **Fix smallest first:** LOCK → READ → CRAFT; TASTE only if
   Neonyne adopted it. Changes beyond the verdict's scope are a
   new proposal, labelled as such, not smuggled into the fix round.
4. **Re-run the whole loop on the new version:** maker checklist
   (§4) in full, agent review (§5) including the comparison pass
   against the verdict, fresh contact sheets (§7). A fix that
   breaks another direction/state is the common case, not bad luck.
   Prior acceptance does not carry to changed pixels.
5. **Show the delta:** before/after panels at same size, defect IDs
   closed/open, verdict quote at the top. Neonyne should not have
   to re-judge unchanged parts — and must be able to see that they
   are unchanged.
6. **Stop conditions:** loop ends on Neonyne accept, Neonyne
   reject/re-brief, or escalation. [Proposal] Three rounds on the
   same READ defect without closing it = stop tweaking; the brief,
   reference, or route is wrong — escalate with options instead of
   a fourth polish pass. Agent disagreement with a verdict is
   recorded once, briefly, and then the verdict is executed.

## 10. Technical proof boundary

Validators, atlas/manifest checks, import settings, budgets, and
any script that produces evidence are **code**: independent QC,
maker ≠ checker (PB-D14, `58`). The reviewer of the pictures may
also be the code checker only if they did not make the art or the
script. Technical PASS never upgrades look status, and a look
verdict never waives a technical FAIL — both statements travel in
the packet when both apply. Known validator false-FAILs (PB-D4
blue) are labelled, never silently dropped from output. Residency
adoption = GO and 12 GB optimize/no-hard-cap (124) are not art-review
verdicts and a still-image review certifies neither residency nor size.

## 11. Gates — NOT RUN

**Gates (2026-12-28): NOT RUN;** owner = role 05; checker =
independent code QC for packet/validator scripts only (PB-D14,
art = Neonyne); unblock = named evidence below.

| Gate | Check | PASS evidence | Status |
|---|---|---|---|
| AR1 Protocol dry-run | One real candidate packet (brief → maker checklist → agent review with defect list → contact sheets) assembled end-to-end | Packet under `studio/evidence/` with §5.4 defect table | NOT RUN |
| AR2 Verdict loop | One packet shown to Neonyne with pictures-first ask (§8), verdict recorded verbatim, next version produced per §9 | Digest + verdict record + before/after sheet | NOT RUN |
| AR3 Identity catch | Reviewer finds seeded §6 violations (skin hands, ear units, chest core, spine core not back-only, purple beyond scarf + inside lining, floating crystals, borders, heraldry) in a known-bad fixture set, classes them LOCK, cites owners | Defect list vs fixture answer key | NOT RUN |
| AR4 No-gate discipline | Packet language audit: no agent art PASS/FAIL/approved/final claims; TASTE labelled and non-blocking | Grep/review record over sampled packets | NOT RUN |
| AR5 Evidence honesty | Contact sheets regenerate from candidate files by script; missing states show as gaps; versions/dates present | Script + regenerated sheet diff | NOT RUN |

Chapter 1 / Gate 1A status is unchanged by this file. No gate here
is an art-QC gate: AR1–AR5 test the **protocol**, and art itself
remains Neonyne's verdict (PB-D14).

## 12. Anti-patterns

1. **Agent art-QC gate.** Reviewer "fails" art on taste, or maker
   waits for reviewer approval before showing Neonyne. PB-D14
   forbids it; §2 is the fix.
2. **Review without looking.** Defect list written from filenames,
   metrics, or the maker's description. If you didn't see the
   picture, the review is NOT RUN (§5.1).
3. **Zoom-only review.** Beautiful at 400%, unreadable at phone
   size. Phone-size pass is first (§5.2) for a reason.
4. **Single-hero shot.** One front idle shown; back view, crowd,
   and damage states unexamined. Sets are reviewed as sets.
5. **Checklist theatre.** Every box ticked, no evidence pointers,
   failures discovered later by Neonyne. Unrecorded = unchecked.
6. **Silent fix after verdict.** "Improved" pixels shipped under an
   accepted version number. New pixels = new version (§9.4).
7. **Verdict laundering.** Paraphrasing Neonyne into broader
   approval than given, or citing a v1 verdict for v3.
8. **Rescuing wrong identity.** Cleanup/review contortions to save
   a candidate whose face/costume/silhouette is wrong; reject and
   re-brief (`120` §1).
9. **Taste as lock.** Citing "quality" or a reference game as if it
   were a PB-D lock to block a packet. Name the rule or label TASTE.
10. **Evidence from last version.** Stale contact sheets, mock
    composites presented as in-engine captures, cherry-picked
    directions (§7.3).

## 13. Packet template (copy-paste)

```md
# Art packet: <subject> v<N> — <date>
Maker: <agent> · Route: <drawn/generated+cleanup/modelled> · Spec: <owner sections>
Reference: <approved ref + verdict, or "none — asking to set reference">
Context: <where seen, at what size>

## Pictures
<contact sheet(s) + in-context phone-size capture, shown inline>

## Maker conformance (§4)
<checklist with pass/fail + evidence pointers; failures declared>

## Agent visual review (§5)
Pictures viewed: <list> · Passes: <§5.2 numbers run>
| ID | Class | Where | Seen | Rule | Fix | Status |
Recommendation: fix-then-show / show with compromises / re-brief

## Declared compromises
<plain words, panel references>

## Verdict ask
<options + what accept unlocks>
Evidence: studio/evidence/<slug>-<date>/
```

## 14. Sources

Local owners (pointer only; they win on conflict):
`BOUNDARIES.md` (PB-D1–PB-D15, header spec), `31-character-design.md`
(identity §6/§6A, heraldry §7.1), `30-art-direction-bible.md`
(colour law), `120-ai-2d-sprite-cleanup-consistency.md` (cleanup,
metrics, rejection), `121-hd2d-sprite-cast-contract.md` (contract,
validator §9), `67-dialogue-portraits-expression-art.md` (portraits,
parade, identity gate §12), `58-qc-quality-control.md` §11A (art
verdict system), `41-asset-pipeline-import-validation.md`
(manifest/budgets), `04-pixel-textures-3d.md` (pixel craft/cohesion).

*End of Playbook 126.*
