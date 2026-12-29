---
name: residency
description: Measure residency ceilings and warm shader/material first-use for an area transition; NOT for pooling rules (118), streaming design (20), import presets (41/52), or thermal soak (52).
version: 0.1.1
status: candidate
date: 2026-12-28
owner: 113 maker · source playbooks: 113 (118, 20, 41/52, 105, 84 pointers)
---
# Residency — ceilings, warm-up, hitch measurement

Authority: `../../113-memory-shader-compile-stutter.md`. This pack
only sequences it; on conflict 113 §1/§4 win over its §5 examples.
Locks: BOUNDARIES PB-D1–PB-D15; LEDGER D27 (no hard RAM cap,
~512 MiB sprite / ~1.5–2 GB game guides, 12 GB class first).

**Standing evidence (CURRENT cycle 20; 113 body still cites
cycle 18 — CURRENT wins on state, flag 113 stale in handoff):**
adoption EXECUTED cycle 18 (cast+Elyra-body, flag on); cast
integrated cycle 19; audit **15/15 hard PASS** in a frozen window
cycle 20 (duplicate 12.54→1.29 MiB fixed, guide 3/5, static
947.98 MiB WARN vs ~512 guide, S2 163.47 in guide), **G6 still
NOT PASS** (Q-1 frozen truth/FPS/device/QC NOT RUN/owed,
`test_npc_lazybind` FAIL). MS2 profiler/device leg NOT RUN —
never report MS2/G6 PASS from the audit alone (113 §1/§4).

## Trigger / inputs
- Trigger: an area/transition ticket needs a warm-up manifest,
  residency budget table, spike-log drill, or low-tier shed test
  (113 §3 checklist), or a hitch/residency claim needs measuring.
- Inputs: ticket + area/transition (from → to); frozen tree/commit;
  device + dev build id; chunk-ring state (current + neighbours,
  20); adoption scope applied (cycle-18 cast+Elyra-body — which scope, explicitly).
- Editor-only numbers are labelled as such and never close a
  device gate.

## Steps
1. Build the warm-up manifest (§5.1): every shader/material the
   incoming area can show before the next transition — environment,
   RED telegraphs, sanctuary, and only the chapter kit in scope
   (Ch1: Dual + Dawnbrand). Placed-objects-only lists miss
   ability/telegraph first use.
2. Warm/compile behind the load/transition fade (105), then drill
   in gameplay order: enter → first cast → first telegraph →
   first sanctuary entry.
3. Read the spike log (84) against the §1 definition only; tag
   each spike compile / load / alloc. An alloc tag routes the fix
   to 118 — do not enlarge the warm-up manifest to hide it.
4. Measure residency as **two separate lines, never merged** (§1):
   streamed texture VRAM vs its ceiling (BOUNDARIES provisional
   table, 41/28), current + neighbour ring only; resident sprites
   vs ~512 MiB D27 guide (WARN over guide). Check eviction on ring
   exit (ring creep = residency grows with session length).
5. Low-tier shed drill (§5.3): force low tier in the same view,
   shed backdrop/ambience first, capture worst view; telegraph/
   combat readability never sheds at any step.

## Checks
- MS1: manifest covers 100% of incoming shaders/materials; drill
  spike log 0 first-use spikes. "Only the first cast" is the
  failure MS1 exists to catch, not an excuse.
- MS2: guide + hard audit checks held in profiler on the stated
  frozen tree/device; a different tree, partial cast set, or
  warm editor session does not supersede the cycle-20 audit, and
  the audit alone does not pass MS2/G6 (device/Q-1 NOT RUN).
- MS3: shed list exercised in §1 order + readability capture;
  harder-to-read RED telegraph = MS3 FAIL even if residency improved.
- Known-bad test: the historical cycle-18 duplicate 12.54 MiB
  fixture must read FAIL under the §5.2 reading (current 1.29 MiB
  passes that leg); if your table calls the fixture PASS/NOT RUN,
  the table is wrong. Thresholds change in 113 §1/§4 or not at all — no local
  looser spike definition.

## Evidence
Copy the 113 §7 template per ticket, every field filled: tree/
device/area/ring, manifest + drill order + spike log path with
cause tags, two-line residency + profiler capture + adoption scope,
shed list + readability capture, verdicts MS1/MS2/MS3 honest
PASS/FAIL/NOT RUN. Handoff per 129 §2 pinning "ran residency v0.1.1".

## Failure modes (113 §6)
- Warm-up after the fade → compile hitch in gameplay; move behind
  the 105 transition. Ceilings conflated → split the two lines.
- Alloc hitch misdiagnosed as compile → cause tag ignored; 118 owns
  pooling, 113 only measures. Shed order inverted → reorder by §1,
  not by size. Thermal soak claimed from a short drill → that's 52.

## Boundaries
113 measures the hitch; it does not restate pool rules (118),
streaming (20), ASTC/preset law (41/52), or thermal (52). Device
proof may tighten ceilings, never loosen silently. Code/proof
claims: independent QC, maker ≠ checker (PB-D14). A residency
number never makes an asset 100% done/final (132 §9). No gate,
milestone, or push decision may cite this candidate pack as
evidence beyond the measurements themselves.

## Changelog
- 2026-12-28 — v0.1.0 candidate extracted from 113 (129 §5).
- 2026-12-28 — v0.1.1 stale-sync vs BOUNDARIES PB-D1–D15 +
  CURRENT cycle 20 (MC locks, 100%-done rule 132 §9); candidate.
