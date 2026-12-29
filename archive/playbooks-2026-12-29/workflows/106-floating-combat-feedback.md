# 106 — Floating Combat Feedback

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: floating combat text + readability caps. Neighbours: 07 numbers, 15 VFX, 16 HUD, 25 feel, 76 status. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 106 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Floating text confirms what the animation already
said. If a number is the only place a mechanic is readable,
the mechanic is broken (07/25 fix first).

## 1. Rules
- Closed set: damage dealt, damage taken (Elyra, red [Canon]
  danger), heal, status applied/expired (76 icon + word),
  weakness/resist tag (48 multipliers), ultimate self-damage
  (distinct red pulse, 70). No XP/coin popups in combat (101).
  Feedback anchors to the Dual-dagger hit (combat-only layer, D26) —
  never to floating idle crystals (0, D24) and no Sword/Scythe or
  form-switch feedback while paused; numbers in an early-visited
  area show the band-scaled applied value (D28), truthfully (§1).
- Caps [Proposal]: ≤8 concurrent, merge same-target hits
  within 0.3 s, lifetime ≤0.9 s, rise + fade, never cover a
  telegraph (≥0.45 s law) or Elyra's silhouette; priority
  Elyra-taken > status > weakness > damage > heal.
- Numbers are truthful: shown = applied after mitigation;
  rounding rule one place (48); immune shows "immune", never 0.
- Combo readout is feedback only — no combo economy, rank, or
  reward unless design adds one (09 gate); resets visibly.
- Readable at phone size in daylight scene (16 type floor);
  colour never the only channel (icon/word/position differ).

## 2. Chapter 1 slice
Damage/heal/status/weakness on remnant fights; combo counter
optional-off until playtest asks for it.

## 3. Ticket checklist
Event→text table · merge/cap pool (15) · telegraph-overlap
audit · truthfulness test vs applied damage · phone capture.

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
CF1 shown = applied damage in truthfulness test (immune ≠ 0) · CF2 caps/merge hold at 6 enemies (≤8 concurrent, ≤0.9 s) and never cover a RED telegraph in capture · CF3 colour-not-only-channel + phone-size read in capture. Owner: 106 maker, independent code QC. NOT RUN.

## 5. Worked example — Remnant fight feedback [Proposal]

Walk the §2 slice through §1; animation speaks first, floating
text only confirms it (07/25):

| Moment | Floating text (§1 closed set) | Cap / readability truth |
|---|---|---|
| Elyra hits a remnant | damage dealt, shown = applied after mitigation (48 rounding, one place) | same-target hits merge within 0.3 s [Proposal]; lifetime ≤0.9 s, rise + fade |
| Elyra is hit | damage taken in red [Canon] danger | highest priority: Elyra-taken > status > weakness > damage > heal |
| Status lands / expires | status icon + word (76), applied and expired | colour is never the only channel; icon/word/position differ |
| Weakness / resist / immune | weakness/resist tag (48 multipliers); immune shows "immune", never 0 | tag confirms the mechanic; if the tag is the only readable signal, fix 07/25 first |
| Heal / ultimate self-damage | heal in the closed set; ultimate self-damage as distinct red pulse (70) | no XP/coin popups in combat (101); combo readout, if shown, is feedback only with no economy/rank/reward (09 gate) |

Pass reading: at ≤8 concurrent [Proposal] in a ≤6-enemy fight,
nothing covers a RED telegraph (≥0.45 s law, PB-D5) or Elyra's
silhouette, and every number equals what was applied. Blue/
navy are allowed colours (PB-D4); that does not recolour
Elyra-taken danger red or RED telegraphs.

## 6. Failure modes & recovery

- **Untruthful number:** shown damage differs from applied after
  mitigation, rounding happens in more than one place, or immune
  renders as 0 → CF1 defect; fix against 48, never fudge text.
- **Cap / merge overflow:** more than ≤8 concurrent, unmerged
  same-target spam inside 0.3 s, or lifetime past ≤0.9 s → CF2
  defect; pool/merge per 15, priority order in §1 decides drops.
- **Telegraph or silhouette covered:** floating text occludes a
  RED telegraph or Elyra → CF2 defect; reposition/fade text,
  never shorten the telegraph to compensate.
- **Colour-only channel:** heal/status/weakness readable only by
  hue → CF3 defect; add icon/word/position difference (76/16).
  Blue allowed (PB-D4) is not a licence for colour-only coding.
- **Paused-form feedback:** shard-orbit, form-switch, Sword/Scythe
  text/tags, or text anchored to idle crystals → D24/D26 defect;
  Dual-dagger hits are the only weapon anchor until decided.
- **Closed-set creep:** XP/coin popups in combat, or a combo
  counter quietly gaining economy/rank/reward → §1 defect
  (101/09 gate); remove or route through design approval.
- **Phone-size illegibility:** text under the 16 type floor or
  unreadable in a daylight scene at phone size → CF3 defect;
  capture decides, desktop zoom proves nothing (PB-D12).

## 7. Evidence bundle (what unblocks CF1–CF3) — NOT RUN

Filed together per claim: truthfulness test log comparing shown
vs applied damage incl. immune ≠ 0 (CF1, 48); cap/merge test at
6 enemies showing ≤8 concurrent and ≤0.9 s lifetime plus
telegraph-overlap audit capture showing no RED telegraph
covered (CF2); phone-size daylight capture showing
colour-not-only-channel reads (CF3, 16 type floor). Name the
build/commit each log/capture came from; captures run under
`gl_compatibility` (PB-D6), telegraphs RED (PB-D5), blue allowed
(PB-D4). Independent QC covers code/logs only — no independent
art-QC gate (PB-D14); look verdict is the user's. Pixel Snapper
is banned (PB-D13) and forms no part of this evidence. Until
that bundle exists for a gate, its verdict stays **NOT RUN**
(§4).
