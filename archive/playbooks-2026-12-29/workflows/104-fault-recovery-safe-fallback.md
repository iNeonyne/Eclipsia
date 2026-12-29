# 104 — Fault Recovery & Safe Fallback

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: runtime fault containment + safe fallback incl. Android lifecycle; save-corruption recovery policy (20 owns save format/streaming). Neighbours: 27 QA, 83 front-end, 84 dev tools, 38 privacy. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 104 maker; unblock = body evidence.

## 0. Verdict
Thin-file label: decision-record scope with checklist + gates below; expand only when fault-injection evidence exists.
[Proposal] A fault must cost the player seconds, never progress:
detect, contain, fall back to a safe state, log locally, keep
playing. Silent corruption is the only unforgivable failure.

## 1. Rules
- Save integrity (20): checksum + backup slot; corrupt slot
  quarantined with a plain message, never silently defaulted
  over a real save; autosave never overwrites the last good.
- Missing/failed asset or chunk: placeholder-free fallback =
  safe empty chunk + visibly signed temporary fault containment
  + log, never a crash or a hole the player falls through
  (60/43). Containment is fault-only, never a border or
  story-flag gate (LEDGER D28): a route around or
  return-to-sanctuary is offered, entry reopens with no flag
  once the chunk loads, and the fallback sets no
  exploration/story state.
- Stuck detection: player out-of-bounds/no-progress watchdog
  offers return-to-sanctuary (92/95), no progress/currency loss.
  Legitimate open-world exploration is never a fault (LEDGER
  D28): walking around a sealed gate, early region arrival, or
  crossing the open plain must not trip the watchdog or force a
  teleport — offer only, on true no-progress/outside authored
  world bounds.
- Memory pressure (LEDGER D27): no hard RAM cap — target the
  12 GB class, leave headroom, residency over guide is WARN
  debt. On low-memory/LMK warning, trim caches/pools/cosmetics
  first; never enforce a superseded hard cap by deleting
  content, state, or the last-good save.
- MC state preservation: fallback/restore keeps Elyra's committed
  HP/damage stage, halo stage (story-permanent, never
  heal/rest-repaired by recovery), Dual-only loadout (D26) and
  position/sanctuary state from the last commit — a fault must
  never reset her to a default/final-looking state or invent
  Sword/Scythe/idle crystals.
- Dialogue/quest state faults (66): unknown flag/objective
  fails validation in dev, in release routes to journal-safe
  state and logs; story can never soft-lock on bad data.
- Logs local only (38): ring buffer, no personal data, export
  only by explicit player action; no telemetry by default (23).
- **Android lifecycle (mobile-only; owner = 104 policy, 20 format):**
  *Process kill* (LMK / Don't-keep-activities / swipe-away):
  relaunch restores last committed save + area/flags; uncommitted
  encounter state is discarded, never half-applied. Autosave on
  pause/background (`NOTIFICATION_APPLICATION_PAUSED`) is a
  commit point, not a promise the process survives.
  *Suspend/resume* (call, shade, lock, audio-focus loss): pause
  simulation + timers on focus loss; on resume re-acquire audio
  focus, restore `gl_compatibility` surface, clamp delta so no
  catch-up spiral (115) and no telegraph expires while suspended.
  *Storage-full / write failure:* save writes temp file → flush/close →
  readback-verify → atomic rename + backup rotation (20 §6.3; Godot has
  no fsync — backups are the durability story); on ENOSPC/IO error keep
  last-good untouched, show plain message (83) with free-space
  guidance, retry only on player action — never truncate the
  only save, never crash-loop on boot.
  *Save corruption:* checksum mismatch → quarantine slot (rename,
  keep for support export), load backup slot, tell the player
  exactly what was recovered/lost; 104 owns this recovery policy
  and message, 20 owns schema/migration. Corrupt ≠ new game.
  *Update/permission:* APK update or revoked storage permission
  must not orphan saves (app-private storage only, 38).
- Every fallback is tested by fault injection (27/84 gyms) +
  adb drills: `am kill`/force-stop, fill-storage, background/
  foreground cycles, bit-flipped save. **Tool caveat
  (BOUNDARIES Tool Status, 2026-12-28):** adb/Android SDK are
  installed and **headless debug APK export is proven**
  (2026-12-28, BOUNDARIES Tool Status caveat; first-party
  sdkmanager licence acceptance still not proven, device install
  NOT RUN); no emulator/system image is listed installed.
  So emulator-image drills are NOT RUN/blocked until an emulator
  + image are installed, and device drills need a real device —
  headless fault injection
  is the only leg runnable today, and FR2 stays NOT RUN until
  the device/emulator leg actually runs.

## 2. Chapter 1 slice
Checksum+backup saves, chunk fallback, stuck return, fault-
injection gym + Android lifecycle drills; messages (83).

## 3. Ticket checklist
Save checksum/backup/atomic write · chunk fallback · watchdog ·
bad-data routing · local log · fault drills (headless) + lifecycle drills (adb; licence/emulator caveat §1).

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
FR1 fault-injection suite passes: corrupt save quarantined/last-good kept, missing chunk no crash/hole and containment never becomes a permanent/story gate, bad flag no soft-lock, early exploration/walk-around never flagged stuck (LEDGER D28) · FR2 Android lifecycle drills pass (§1: process kill, storage-full, suspend/resume, kill-mid-save) with zero progress loss beyond last commit · FR3 logs local-only, no personal data (38 audit). Owner: 104 maker, independent code QC; device drills on Android. NOT RUN.

## 5. Worked example, failure modes, evidence [Proposal]

### Worked example [Proposal] — corrupt save, killed process
- On boot the primary save fails checksum (§1): the slot is
  quarantined by rename, the backup slot loads, and the
  message (83) says plainly what was recovered — corrupt is
  never presented as a new game, and the last good save is
  never overwritten by the failure path.
- Mid-session the process is killed in the background: on
  relaunch only the last committed save plus area/flags
  restore; the uncommitted encounter is discarded whole,
  never half-applied (§1 Android lifecycle).
- A missing chunk on the route falls back to a safe empty
  chunk with signed temporary containment and a local log
  entry — no crash, no hole to fall through (60/43), a route
  around/return is offered, and entry reopens flag-free once
  the chunk loads (never a border, LEDGER D28).
- An unknown quest flag routes to the journal-safe state and
  logs locally (66/38); story progress is not soft-locked.

### Failure modes [Proposal]
- Silent defaulting: corruption quietly replaced by a fresh
  or default state over a real save. Catch: FR1 fault
  injection with a bit-flipped save proving quarantine +
  last-good kept.
- Autosave overwrites the last good save, or a storage-full
  write truncates the only copy. Catch: temp-write →
  readback-verify → atomic rename path (§1) under fill-storage
  drill; retry only on player action.
- Suspend/resume spiral: delta catch-up or a telegraph
  expiring while suspended. Catch: focus-loss pause and
  clamped-delta resume drill (§1, 115).
- Crash-loop on boot after corruption, update, or revoked
  permission orphaning saves. Catch: app-private storage
  rule (38) and boot-after-fault drill.
- Log leakage: personal data or telemetry leaving the device
  by default. Catch: FR3 local-only audit (38/23).
- Fallback becomes a border / watchdog punishes exploration:
  containment persists after the chunk loads, demands a story
  flag, or early arrival/walk-around triggers a forced return
  → FR1 defect (LEDGER D28); containment is fault-only and the
  watchdog only ever offers.
- Half-applied state after process kill. Catch: commit-point
  rule (§1) proven by kill-mid-save drill — DEFERRED leg:
  device/emulator drills stay NOT RUN until a device or an
  installed emulator image exists (§1 tool caveat); headless
  fault injection is the only leg runnable today.

### Evidence pack (NOT RUN)
NOT RUN as of 2026-12-28. To unblock FR1–FR3, attach:
fault-injection suite output (corrupt save, missing chunk,
bad flag), local-log audit, and — for FR2 — the Android
lifecycle drill record (process kill, storage-full,
suspend/resume, kill-mid-save). FR2's device/emulator leg is
DEFERRED/NOT RUN per the §1 caveat; no recovery figure is
claimed here. No asset is approved or included by this
section; PB-D1–PB-D15 locks apply.
