# Q-13 Lower-tier device — BLOCKED route (Cycle 7 maker B, 2026-12-27)

**Verdict unchanged: BLOCKED. Device NOT RUN.** No lower-tier device is
available to agents; nothing here upgrades the claim. Claims stay
**POCO-class only; most-mobiles / lower-tier BLOCKED (NOT RUN)**.

## 1. Wording audit (fresh, source-parsed)

- Floor decided and in doc06: **Helio G99-class (Mali-G57 MC2, 6 GB,
  120 Hz panel)**, studio-delegated decision #14; doc06 Q-13 row says
  blocked, most-mobiles UNVERIFIABLE, REL-1 cannot claim most-mobiles.
- Grep of every handoff `.md` for `most mobiles` / `most-mobiles`:
  **0 unqualified claim lines** (every hit carries BLOCKED / NOT RUN /
  POCO / UNVERIFIABLE / target / until / does-not-prove qualification).
  Same result as cycle 6 — wording discipline is holding; re-run this
  audit on any docs/Space refresh (validator check `q13 unqualified=0`).
- Standing rule for every digest/status card until Q-13 runs: write
  "POCO-class only; most-mobiles / lower-tier BLOCKED (NOT RUN)".
  "Proven on POCO" only after Q-7 device proof actually runs.

## 2. Route script — ready to run the day a device appears

Preconditions: Q-0/Q-1 frozen tree, Q-7 POCO proof done first (same build),
Neonyne APK go for that build, hitch gate signed before the sweep.

1. **Device record:** exact model, SoC/GPU, RAM, panel Hz, Android version,
   thermal state at start. Must be Helio G99-class or named equivalent —
   a faster device does not close Q-13.
2. **Install:** fresh install of the identical APK (record version/
   versionCode, SHA-256, signer); cold start timed; airplane-mode cold
   start (no remote catalog dependency).
3. **Worst-case route (same as POCO):** settlement + combat at a seam
   (≤6 live enemies, ≤3 telegraphs), dash-chain seam crossings both ways
   + diagonals, sanctuary fast travel then immediate dash out,
   death → respawn → re-cross.
4. **Numbers per route:** median/p95/worst frame ms, pop-in seconds
   (camera-rect not Active), cell load+activate ms, max resident cells
   (≤13), handle-ledger balance (= 0), PSS/texture residency vs Q-11
   budget (128/96 total, textures 80/64).
5. **Quality ladder:** log every dynamic-resolution/quality step;
   prove 120→60→40 panel-divisor behaviour; simulation (60 Hz), 200 ms
   input buffer and telegraph clarity must never degrade — any
   degradation there is FAIL regardless of FPS.
6. **Thermal soak:** 15–20 min representative combat + streaming;
   sustained render rate, temperature/battery recorded. A cold-device
   burst number is not a pass.
7. **Lifecycle:** background/resume mid-load, low-memory shed order
   (distant decoration → portraits → cosmetic VFX → non-resident
   atlases; never telegraphs/hero/save).
8. **Verdict:** PASS/FAIL/BLOCKED/NOT RUN per box with numbers; only a
   full pass on this tier unblocks the most-mobiles claim, and only for
   G99-class-and-above wording. Independent QC ≠ runner.

## Owner input needed
Device availability only (Neonyne info): is a Helio G99-class device
available to test on, or is Q-13 accepted as BLOCKED through Gate 1A
with POCO-class-only claims? No agent action can substitute.
