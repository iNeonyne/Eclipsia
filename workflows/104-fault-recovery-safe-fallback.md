# 104 — Fault Recovery & Safe Fallback

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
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
  safe empty chunk + blocked entry + log, never a crash or a
  hole the player falls through (60/43).
- Stuck detection: player out-of-bounds/no-progress watchdog
  offers return-to-sanctuary (92/95), no progress/currency loss.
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
FR1 fault-injection suite passes: corrupt save quarantined/last-good kept, missing chunk no crash/hole, bad flag no soft-lock · FR2 Android lifecycle drills pass (§1: process kill, storage-full, suspend/resume, kill-mid-save) with zero progress loss beyond last commit · FR3 logs local-only, no personal data (38 audit). Owner: 104 maker, independent code QC; device drills on Android. NOT RUN.
