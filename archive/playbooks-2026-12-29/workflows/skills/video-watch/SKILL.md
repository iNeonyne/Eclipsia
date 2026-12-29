---
name: video-watch
description: Turn a video into timestamped frame/clip evidence and a motion or playtest review report; NOT for animation craft (05), combat feel/timing targets (25), QC verdicts (58), golden captures (112), or art look verdicts (126/Neonyne).
version: 0.1.1
status: candidate
date: 2026-12-28
owner: 130 maker · source playbooks: 130 (05, 25, 58, 112, 126 pointers)
---
# Video Watch — sampling, contact sheets, timestamped findings

Authority: `../../130-video-watch.md`. This pack only sequences it;
on conflict 130 decides how to look at motion, owners decide the
rest (05 craft, 25 timing/feel, 58 QC, 112 baselines, 126 packets
+ Neonyne look verdict, PB-D14: video review recommends, never
pass/fails art). Locks: BOUNDARIES PB-D1–PB-D15; tool status there.

**Standing status:** gates VW1–VW5 NOT RUN 2026-12-28; no
device/playtest video exists yet. Nothing here certifies on-device
readability, frame rate, input latency, haptics, battery, or
thermals. Absent ffmpeg = NOT RUN, never simulated from stills.

## Trigger / inputs
- Trigger: a motion/playtest/readability claim needs video
  evidence, or a capture/clip/reference needs review.
- Inputs: source file + origin (device/desktop/engine/reference),
  date, capturer, build/asset version claimed (unknown = say so),
  one-sentence claim under review, privacy class. No claim = no
  review, just filing.
- Record `ffmpeg -version`; probe before sampling, never trust
  container extensions or the maker (§2 `ffprobe` command):
  duration/resolution/fps/audio. A 30 fps or downscaled recording
  cannot evidence 60 fps behaviour or phone-size readability —
  state limits up front.

## Steps
1. Intake header (§8) first: source, claim, owner spec, privacy.
2. Overview pass in the evidence folder, source never overwritten:
   `fps=1` frames (1/5 for long playtests), scene-change triage
   with `showinfo` pts_time saved to log, black/freeze/silence
   detect as triage only — filter output alone is never a finding;
   classify each hit (menus/loading freezes are expected).
3. Contact sheet per pass, script-built from the actual video,
   never hand-picked to flatter the claim (§4): labelled
   source/version/rate/offset, chronological, black segments shown
   black, enlargements nearest-neighbour for pixel work, phone-size
   panel when readability is claimed. A v1 sheet never evidences v2.
4. Targeted passes: exact frames with accurate seek (`-ss` AFTER
   `-i`; fast seek snaps to keyframes — triage only, never
   evidence), dense bursts around events, short re-encoded clips
   for motion claims (label `-c copy` cuts as keyframe cuts),
   slow-mo only beside the real-time original.
5. Motion review (§5): watch at speed first, note first-impression
   failures; frame-step anticipation/contact/follow-through,
   silhouette, feet slide, baseline jumps, Dual-dagger layer tracking
   (idle 0 floating crystals D24/D26; spot-check MC locks PB-D2–D5
   — spine-core back-only, purple scarf, gloves — as defects to
   flag, never a look verdict),
   RED telegraph shape+colour for its full window; timing table
   vs 25 targets quoting measured ms, recording fps, ±1-frame
   error bar; loop seam check first/last frames.
6. Playtest review (§6, when video exists): session header
   (device, Android, build, route, anonymised player, consent),
   full 1×–2× pass with timestamped notes, targeted replays of
   stuck/death/backtrack/UI-confusion moments; one defect row per
   defect with timestamp range + expected behaviour + owner file.
   Performance claims only from overlay/counter actually shown.
7. Reference clips: extract the principle in words + timestamps;
   never copy reference footage into assets/packets/evidence as
   ours; cite source + licence, keep out of repo unless licence
   clearly allows storage.

## Checks
- Every finding: source timestamp `HH:MM:SS.mmm` + frame/clip
  pointer + rule/owner + severity. "Felt clunky" without a
  timestamp is returned for specification or labelled opinion.
- Motion claims backed by clips; stills-only parts marked NOT RUN
  (126 §5.2 pass 7). Timing claims state fps and error bar.
- Known-bad test: fast-seek frame quoted as exact, flattering
  sheet with no phone-size panel, or unexamined filter log
  reported as defects must be rejected by these checks.
- Sheet honesty (VW5): sheet regenerates from source by script;
  black/missing segments visible; labels complete.

## Evidence
`studio/evidence/<slug>-<date>/`: §8 report (header, probe,
method, timestamped findings table, Not shown/NOT RUN by name,
recommendation as advice only), sheets, cited frames, clips.
Source video stored only if size/licence/privacy allow; else
location + `sha256sum`. Handoff per 129 §2 pinning
"ran video-watch v0.1.1".

## Failure modes (130 §9)
- Maker's selected stills instead of the video → sample the source.
- Scene threshold skipping the defect / flagging every VFX frame →
  overview + targeted passes, classify hits by looking.
- Timestamp drift vs re-encoded clip → always quote source time.
- Audio claims from a muted recording; slow-mo without original →
  NOT RUN / re-capture.
- Uploading to "watch" elsewhere → forbidden (§7): no external
  upload/transcription/host without explicit Neonyne approval
  naming service and files. Review is local ffmpeg.

## Boundaries
Privacy (§7): internal-only by default; redact before sharing
beyond the studio — strip metadata (`-map_metadata -1`), drop
audio (`-an`) where voices/names present, crop/blur notifications,
faces, location cues; playtesters are anonymised IDs, consent
recorded or the video is not reviewed. Evidence storage authorises
no asset push, video publication, or APK send. A candidate seen
in video is not a finished asset (100%-done rule, 132 §9). Independent QC
covers scripts/measurements only (PB-D14). No gate decision may
cite this candidate pack beyond the evidence files themselves.

## Changelog
- 2026-12-28 — v0.1.0 candidate extracted from 130 (129 §5).
- 2026-12-28 — v0.1.1 stale-sync vs BOUNDARIES PB-D1–D15 +
  CURRENT cycle 20 (MC locks, 100%-done rule 132 §9); candidate.
