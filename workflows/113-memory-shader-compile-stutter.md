# 113 — Memory & Shader-Compile Stutter

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: residency + shader-compile hitch contract ONLY. Pooling/allocation discipline = 118 (pointer). Neighbours: 08/52 perf, 20 streaming, 41 import budgets. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: MS1/MS3 NOT RUN, MS2 FAIL (cycle-18 audit, D27 guide); owner = 113 maker; unblock = body evidence (§4).

**Residency state (cycle 19 sync; CURRENT/LEDGER win):** adoption
**EXECUTED cycle 18** (cast+Elyra-body split pages, loaders rewired,
flag on, targeted suites PASS maker, QC owed). Audit **FAIL
overall**: 14/15 hard, guide 3/5, duplicate waste 12.54 MiB FAIL,
static worst 731.23 MiB **WARN** vs D27 ~512 MiB guide, S2 163.47
within guide; **G6 NOT PASS**, MS2 FAIL, MS1/MS3 NOT RUN, device/
frozen/full-suite NOT RUN. **D27: no hard RAM cap** — 12 GB class
first, leave headroom, ~512 MiB sprite / ~1.5–2 GB game guides
(WARN debt, not hard gates); 80/64 and 256 MiB budgets are
superseded history. Optimize/stream still required.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D26 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

## 0. Verdict
[Proposal] A hitch is a bug with a budget: first-use compile,
first-load texture, and per-frame allocation are measured,
warmed, or pooled — never discovered by the player.

## 1. Rules
- Warm-up at load/transition (105): shaders/materials for the
  incoming area compiled behind the fade; no first-cast,
  first-telegraph, or first-sanctuary hitch in gameplay.
- Residency budget per chunk ring (20): textures/meshes for
  current + neighbour chunks only; eviction on ring exit;
  ASTC/preset law stays 41/52 (ASTC gate D8 pending headroom/
  device/look). **Two distinct numbers, never conflated:**
  streamed-texture design target **≤350 MB** (BOUNDARIES
  provisional, 41/28) and resident sprites **~512 MiB guide**
  (LEDGER D27; over guide = WARN/optimization debt, never a
  budget FAIL gate alone; full game ~1.5–2 GB guide, 12 GB class
  first, leave headroom). Hard audit FAILs (oversize pages,
  duplicate waste, inactive credit) still FAIL MS2. Historical:
  frozen-tree worst 2,063.85 MiB vs old 80 hard (superseded).
- Allocation/pooling discipline = 118 (pointer only); 113
  measures the hitch it prevents, does not restate pool rules.
- Hitch metric: frame-time spike log in dev builds (84);
  [Proposal] spike = frame >2× rolling median or >33.4 ms at
  60 FPS design, worst offender captured with cause tag
  (compile/load/alloc); 0 first-use spikes in the warm-up drill
  (MS1). Thermal soak stays 52.
- Low tier sheds residency first (backdrop, ambience layers),
  never telegraph/combat readability.

## 2. Chapter 1 slice
Briarford warm-up list (Ch1 kit Dual + Dawnbrand only — 49/70;
RED telegraphs, sanctuary),
chunk residency table, spike log on dev build.

## 3. Ticket checklist
Warm-up manifest · residency budget table · spike-log drill ·
low-tier shed order test. (Alloc audit = 118.)

## 4. Gates (MS2 FAIL on current evidence; MS1/MS3 NOT RUN)
MS1 no first-use hitch: warm-up manifest covers 100% of
incoming-area shaders/materials, spike log 0 frames >2× median
(and none >33.4 ms) in drill · MS2 residency held in profiler:
streamed texture vs ≤350 MB design target **and** resident
sprites vs ~512 MiB D27 guide (WARN over guide), hard audit
checks PASS, current+neighbour ring only — cycle-18 audit FAIL
(duplicate 12.54 MiB, static 731.23 WARN, S2 163.47 in guide;
adoption executed, flag on), frozen/device re-measure owed · MS3 low-tier
shed order sheds backdrop/ambience before telegraph/combat
(shed list exercised in order, readability capture). Owner: 113 maker, independent code QC; device numbers where stated.

## 5. Worked examples (illustrative; §1/§4 win on conflict)

### 5.1 Warm-up manifest walk — Briarford entry (MS1)
1. List every shader/material the incoming area can show before
   the next transition: Briarford environment set, RED
   telegraphs, sanctuary presentation, and the Ch1 kit only
   (Dual + Dawnbrand, 49/70 — later-chapter kit does not belong
   in the Ch1 manifest, and Ch1 kit must not be missing from it).
2. Compile/warm the manifest behind the load/transition fade
   (105), then run the drill in gameplay order: enter area →
   first cast → first telegraph → first sanctuary entry. The
   drill deliberately triggers each first-use moment §1 names.
3. Read the spike log (84) against the §1 definition only: a
   frame is a spike if it exceeds 2× the rolling median or
   33.4 ms. Tag each spike's cause (compile / load / alloc);
   an alloc tag routes the fix to 118, it does not get fixed by
   enlarging the warm-up manifest.
4. MS1 needs 0 first-use spikes in the drill (§4). A spike
   explained away as "only the first cast" is exactly the
   failure MS1 exists to catch.

### 5.2 Reading a residency measurement (MS2)
The two ceilings are different measurements and are reported on
separate lines, never averaged or substituted:
- Streamed texture VRAM vs ≤350 MB (BOUNDARIES provisional
  table, 41/28), for current + neighbour chunk ring only (20).
- Resident sprites vs ~512 MiB D27 guide (WARN over guide).

Worked reading (cycle 18): static worst 731.23 MiB is WARN over
the ~512 guide and duplicate waste 12.54 MiB is a hard FAIL, so
MS2 reads FAIL — not "close", not NOT RUN — until duplicate
waste is fixed and the audit re-runs on a frozen tree (§1/§4).
S2 163.47 within guide does not cancel the hard FAIL. A partial
cast set or warm editor session does not supersede it.

### 5.3 Low-tier shed drill (MS3)
Force the low tier, then enter the same Briarford view used for
the residency table. Confirm the shed order from §1: backdrop
and ambience layers shed first; telegraph and combat readability
do not shed at any step. Capture the worst view after shedding;
if a RED telegraph is harder to read in the capture, MS3 fails
even if residency improved — readability is the constraint,
residency is what gives.

## 6. Failure modes

| Failure | Symptom | Root cause to check first | Gate |
|---|---|---|---|
| Manifest covers scene, not first use | Hitch on first cast/telegraph despite warm load | Manifest built from placed objects only; ability/telegraph/sanctuary materials missing (§5.1) | MS1 |
| Warm-up after the fade | Compile hitch visible in gameplay | Warm-up not behind the 105 transition | MS1 |
| Ceilings conflated | "Under budget" claim mixing texture VRAM with sprite residency | 350 MB target and ~512 MiB guide treated as one number (§1) | MS2 |
| Ring creep | Residency grows the longer the session runs | Eviction on ring exit missing; beyond-neighbour chunks retained (20) | MS2 |
| Stale FAIL quietly dropped | MS2 reported clean with no re-measure | Cycle-18 audit FAIL (duplicate 12.54 MiB) not re-measured on frozen tree | MS2 |
| Alloc hitch misdiagnosed as compile | Manifest grows, hitch remains | Cause tag ignored; pooling/allocation is 118's contract, 113 only measures | MS1 |
| Shed order inverted | Low tier loses telegraph/combat readability first | Shed list ordered by size instead of §1 order | MS3 |
| Spike definition drift | Drill "passes" under a looser local threshold | §1 spike definition (2× median / 33.4 ms) replaced ad hoc; thresholds change in §1/§4 or not at all | MS1 |
| Thermal soak claimed here | Sustained-load verdict cited from a short drill | Thermal soak is 52's gate, not MS1–MS3 | — |

## 7. Evidence template (copy per ticket; MS2 FAIL stands until re-measured)

```text
113 evidence — <ticket> — <date> — maker: <name> — independent QC: <name, not maker>
Tree/commit (frozen?): <hash>   Device/build: <device, dev build id>
  Area/transition: <from → to>   Chunk ring state: <current + neighbours>
MS1 warm-up manifest: <manifest path/list; coverage of incoming-area
  shaders/materials>  Drill order run: <entry/first cast/first
  telegraph/first sanctuary>  Spike log: <path; spikes >2x median
  or >33.4 ms, each cause-tagged compile/load/alloc; alloc → 118>
MS2 residency (two lines, never merged):
  streamed texture VRAM <measured> vs ≤350 MB (41/28)
  resident sprites <measured> vs ~512 MiB D27 guide (WARN over guide); hard audit FAILs listed
  Profiler capture: <path>  Shipping set applied (LEDGER D13): <which>
MS3 low-tier shed: <shed list exercised in order; readability
  capture path; telegraph/combat intact Y/N>
Verdicts: MS1 <PASS|FAIL|NOT RUN> MS2 < > MS3 < >
  (a PASS needs the measurement above it filled on the stated
  tree/device; editor-only numbers are labelled as such and do
  not close a device gate)
```
