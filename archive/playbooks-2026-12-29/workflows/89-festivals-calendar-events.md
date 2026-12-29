# 89 — Festivals & Calendar Events

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: this file owns festivals/calendar scenes (72 clock, 47 schedules, 79 restoration). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 89 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Festivals are authored story-state scenes, not real-time
or seasonal live events. A town's festival shows what Elyra restored
(79) and what ordinary life looks like — the thing she protects.
No real-world calendar hooks, no limited-time rewards, no FOMO.

## 1. Rules
- Trigger: chapter/restoration state, not date (soft gating,
  LEDGER D28: festival state never locks the town, a route, or
  region load — arriving early is ordinary-town exploration and
  consumes no festival flag/reward); replayable in-world
  (annual cycle compressed to rest cycles, 72/78) so nothing is
  missable; first occurrence may carry a story beat, repeats are
  ambient variants.
- Each festival: one culture-true centrepiece (59), NPC schedule
  overrides (47), vendor stock variant (82), lighting/music variant
  (24/14), one playable verb (eat, help, watch, carry) — never a
  cutscene-only festival.
- Church presence follows canon: minimal in Chapter 1, pantheon
  village-shrine practice; festival never becomes corruption set
  piece in Briarford plaza [Canon].
- Budget: dressing variants of existing kit (69), pooled crowd
  within NPC caps (47), perf gate at plaza worst view (08/52).
  Residency is a guide, not a hard RAM cap (LEDGER D27: 12 GB
  class first, leave headroom) — over-guide = WARN/optimization
  debt, never a budget-only FAIL.
- Elyra arc: early festivals she watches from edge; later she is
  given a role — participation state is the reward (63).

## 2. Chapter 1 slice
No full festival. Exactly 1 market-morning variant after Second Bowl:
the 4 Ch1 vendors/services of 82 open in festival variant
(market stall + repairer stall + inn/hearth + travelling
trader — 4 services, not 4 stalls), hens/cat ambient (86),
Alba's table busy,
1 playable verb (carry/help) — promise of a later full festival.

## 3. Ticket checklist
Festival table per town · schedule overrides · stock/lighting/music
variants · crowd perf · repeat-variant dialogue · plaza-ban check.

## 4. Gates (NOT RUN)
Owner: 89 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
FS1 state trigger + replay works · FS2 crowd perf within 47/52 caps on a 12 GB-class device (LEDGER D27 guide semantics) · FS3 participation verb completable start-to-finish · FS4 0 missable rewards in festival table · FS5 59 culture/canon checklist signed · FS6 schedule/stock/lighting overrides applied to every named NPC/stall in capture.

## 5. Worked example — market-morning after Second Bowl [Proposal]

Walk the §2 slice through §1; restoration state, not the
real-world date, decides whether Briarford is celebrating:

| Beat | Authored data / trigger | Player experience / system truth |
|---|---|---|
| Trigger | chapter/restoration state (79) after Second Bowl; no date check, no limited-time window (§0–§1) | the morning happens when Elyra's story earns it, and repeats as an ambient variant on the rest cycle (72/78) — nothing is missable |
| Dressing | variants of existing kit (69); lighting/music variant (24/14); hens/cat ambient (86) | the town reads as itself on a good morning, not a new map; plaza stays free of any corruption set piece [Canon, §1] |
| People | NPC schedule overrides (47); the 4 Ch1 vendors/services of 82 in festival variant; Alba's table busy | every named NPC/stall is either overridden or deliberately unchanged — no half-applied festival |
| Participation | 1 playable verb (carry/help, §2); Elyra watches from the edge early, is given a role later (§1, 63) | completable start-to-finish; participation state is the reward, not a limited-time item |
| Repeat | first occurrence may carry a story beat; repeats are ambient variants with repeat dialogue (§1, §3) | returning later shows ordinary life continuing — the thing Elyra protects (§0) |

Pass reading: a player who never touches a real-world calendar
sees the whole event, can replay its ambient form, and loses
nothing by arriving late.

## 6. Failure modes & recovery

- **Calendar/FOMO creep:** a festival keys off real date/season
  or offers a limited-time reward → FS4/§0 defect; re-key to
  chapter/restoration state (79) and make repeats ambient (§1).
- **Cutscene-only festival:** no playable verb, or the verb
  cannot be completed start-to-finish → FS3 defect; §1 requires
  eat/help/watch/carry-style participation, never spectating only.
- **Plaza-ban breach:** festival dressing or a story beat turns
  Briarford plaza into a corruption set piece → [Canon] defect
  (§1); church presence stays minimal in Chapter 1, pantheon
  village-shrine practice (59).
- **Half-applied overrides:** a named NPC keeps weekday schedule,
  a stall keeps weekday stock, or lighting/music stays weekday
  while the rest celebrates → FS6 defect; override table (§3)
  is applied whole or the variant does not ship.
- **Crowd over budget:** pooled crowd exceeds NPC caps (47) or
  the plaza worst view breaks the perf gate (08/52) → FS2
  defect; cut dressing variants/crowd, never the playable verb.
  Resident-memory overage alone is WARN debt (LEDGER D27), not
  the FS2 failure — frame/perf evidence decides.
- **Missable first occurrence:** story beat or reward exists
  only on first trigger with no replay path → FS1/FS4 defect;
  annual cycle stays compressed to rest cycles (72/78).
- **Culture-foreign centrepiece:** centrepiece contradicts 59
  culture/canon → FS5 defect; one culture-true centrepiece (§1)
  or the festival waits for its town.

## 7. Evidence bundle (what unblocks FS1–FS6) — NOT RUN

Filed together per claim: state-trigger + replay record showing
first occurrence and ambient repeat (FS1); on-device plaza
worst-view perf capture against 47/52 caps (FS2);
start-to-finish completion record of the participation verb
(FS3); festival table audit showing no missable rewards (FS4);
signed 59 culture/canon checklist incl. plaza-ban check (FS5);
capture set showing schedule/stock/lighting overrides applied
to every named NPC/stall (FS6). Name the build/commit each
log/capture came from; captures run under `gl_compatibility`
(PB-D6); telegraphs, if any appear, remain RED (PB-D5).
Independent QC covers code/logs only — no independent art-QC
gate (PB-D14); look verdict is the user's. Until that bundle
exists for a gate, its verdict stays **NOT RUN** (§4).
