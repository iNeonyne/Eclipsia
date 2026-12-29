# 130 — Video Watch: Frame Sampling & Motion Review

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: video-watch procedure — ffmpeg sampling, timestamps, contact sheets, motion/playtest review reports. Animation craft = 05, combat feel = 25, QC verdicts = 58, golden captures = 112, art review = 126. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

## 1. Purpose and honest status

Agents cannot "watch" video via filename, transcript, or maker
summary. This file turns video into inspectable evidence: probe
metadata, timestamped frames, contact sheets, clips, and a report
whose every claim points at a timestamp.

**Status 2026-12-28: NOT RUN.** No device/playtest video exists
yet; no §10 gate has run; nothing here certifies on-device
readability, frame rate, or player experience. Desktop captures
prove only what they show. `ffmpeg`/`ffprobe`: INSTALLED per
BOUNDARIES Tool Status (check there); record `ffmpeg -version` in
the report. Absent ffmpeg = NOT RUN, never simulated from stills.

**MC motion review:** Elyra takes are reviewed as a labelled
8-direction set (idle A/B/C, walk, attack, hurt; 135) with
derived/mirrored/procedural directions and frames named in the
report — a turntable of derived dirs is not hand-turnaround
proof. Idle must show 0 floating crystals and no dagger layer;
combat shows Dual daggers only (D24/D26). Cycle-20 Elyra
candidates are validator-PASS, look NOT RUN, not integrated:
video review recommends, it never upgrades them to MC-ready.

Owners win on conflict: this file decides *how to look at motion*;
05 craft, 25 timing/feel, 58 QC verdicts, 112 golden baselines,
126 art packets + Neonyne's look verdict (PB-D14: video review
recommends, never pass/fails art).

## 2. Intake — freeze what the video is

Before sampling, record in the report header (§8):

- **Source:** file name, origin (device recording / desktop capture /
  engine export / reference clip), date, who captured it, build or
  asset version it claims to show. Unknown build = say unknown.
- **Claim under review:** one sentence ("walk cycle reads at phone
  size", "telegraph gives ≥X ms warning per 25", "Ch1 route has no
  stuck state"). No claim = no review, just filing.
- **Privacy class (§7):** internal-only by default; note any faces,
  voices, notifications, names, or location data visible/audible.
- **Probe output** (never trust container extensions or the maker):

```sh
ffprobe -v error -show_entries \
  format=duration,size:stream=codec_type,codec_name,width,height,avg_frame_rate,nb_frames \
  -of default=noprint_wrappers=1 input.mp4
```

Record duration/resolution/fps/audio. A 30 fps or downscaled
recording cannot evidence 60 fps behaviour or phone-size
readability — state such limits up front.

## 3. Frame sampling with ffmpeg

Work in the evidence folder (§7); never overwrite the source.
Overview first, then targeted passes. Timestamps are
`HH:MM:SS.mmm` from video start, quoted that way in reports.

```sh
# Overview: 1 frame/sec (use fps=1/5 for long playtests)
ffmpeg -i input.mp4 -vf fps=1 frames/%05d.png
# Frame N (1-based) ≈ second N-1; verify against a burned-in clock if present.

# Scene-change triage: frames where the picture actually changes
ffmpeg -i input.mp4 -vf "select='gt(scene,0.4)',showinfo" -vsync vfr scenes/%05d.png
# showinfo logs pts_time per kept frame — save stderr to scenes.log.

# One exact frame (accurate seek: -ss AFTER -i)
ffmpeg -i input.mp4 -ss 00:01:23.500 -frames:v 1 frame-0123.500.png
# Fast seek (-ss before -i) snaps to keyframes: triage only, never evidence.

# Dense burst around an event (e.g. 12 fps for 3 s from 00:00:41)
ffmpeg -i input.mp4 -ss 00:00:41 -t 3 -vf fps=12 burst/%03d.png

# Short clip for motion claims (re-encode = frame-accurate;
# -c copy is faster but cuts on keyframes — label which was used)
ffmpeg -i input.mp4 -ss 00:00:41 -to 00:00:46 -c:v libx264 -an clip-0041-0046.mp4

# Slow motion for timing review (0.25×; keep original beside it)
ffmpeg -i clip-0041-0046.mp4 -vf setpts=4*PTS -an clip-0041-0046-slow.mp4
```

Automated triage (find candidate moments, then look at them —
filter output alone is never a finding):

```sh
ffmpeg -i input.mp4 -vf "blackdetect=d=0.5:pix_th=0.10" -an -f null - 2>black.log
ffmpeg -i input.mp4 -vf "freezedetect=n=-60dB:d=2"       -an -f null - 2>freeze.log
ffmpeg -i input.mp4 -af "silencedetect=noise=-50dB:d=1"  -vn -f null - 2>silence.log
```

`freezedetect` hits on menus/loading are expected; classify each
hit in the report, never count raw hits as defects.

## 4. Contact sheets

One sheet per pass, script-built from the actual video — never
hand-picked to flatter the claim (cf. 126 §7).

```sh
# 1 frame / 2 s, 6×5 grid = 60 s per sheet; repeat with -ss offsets
ffmpeg -i input.mp4 -vf "fps=1/2,scale=320:-1,tile=6x5:margin=4:padding=4" \
  -frames:v 1 sheet-0000.png

# Timestamp burned into each sampled frame (check font availability;
# if drawtext fails, keep the frame-index↔time table instead)
ffmpeg -i input.mp4 -vf "fps=1,drawtext=text='%{pts\:hms}':x=8:y=8:fontsize=24:fontcolor=white:box=1:boxcolor=black@0.6" \
  stamped/%05d.png
```

Sheet rules: label source/version/rate/start offset; chronological
grid; black segments shown as black frames, not gaps; enlargements
labelled, nearest-neighbour for pixel work; phone-size panel when
readability is claimed (126 §5.2). A v1 sheet never evidences v2.

## 5. Motion / animation reference review

For sprite animation/VFX/cutscenes/reference clips (05, 25, 70):

1. **Watch at speed first** (clip, not frames): does the action read
   in one pass at intended size? Note first-impression failures
   before analysing — players get one pass too.
2. **Frame-step the burst** (§3): anticipation / contact / follow-
   through present? Silhouette changes between key poses? Feet
   slide, baseline jumps, shard layer (PB-D2, separate 2D) tracks
   the body without lag or swimming? Telegraph RED + shape+colour
   (PB-D5) visible for its full warning window?
3. **Timing table:** event timestamps (input, first telegraph frame,
   active frame, recovery end) measured from frames, compared with
   25's targets. Quote measured ms and recording fps; ±1 frame of
   the recording is the error bar — say so.
4. **Loop check:** first/last frames of idle/walk loops side by
   side; pop, scale drift, or palette shift at the seam = defect.
5. **Reference clips** (other games, film): extract the principle
   (timing, spacing, staging) in words + timestamps. Reference
   footage is never copied into assets, packets, or evidence as if
   ours; cite source and licence status, keep it out of the repo
   unless its licence clearly allows storage.

Stills-only review of a motion claim = NOT RUN (126 §5.2 pass 7).
Video never certifies input latency, haptics, battery, thermals.

## 6. Playtest / device video review

When device/playtest video exists (none yet — §1):

1. **Session header:** device model, Android version, build, route/
   quest, player (anonymised ID), session length, recording method
   (on-device vs camera-over-shoulder — the latter cannot evidence
   readability or colour).
2. **Full pass at 1×–2×** with timestamped notes; then targeted
   replays of every stuck moment, death, backtrack, UI confusion,
   and long pause. Hesitation is data: log where the player stopped
   and what was on screen.
3. **Defect rows** (§8): timestamp range, what happened, expected
   behaviour + owner file, severity by player impact, repro clip
   extracted per §3. One row per defect; "felt clunky" without a
   timestamp is returned for specification or labelled opinion.
4. **Performance claims** only from what the recording + device
   overlay actually show (frame-time overlay, fps counter);
   eyeballing smoothness from a 30 fps recording proves nothing —
   mark NOT RUN and route to 08/58 measurement.
5. **Compare across sessions** by timestamped event, not vibes:
   same doorway, same telegraph, same dialogue skip point.

## 7. Evidence, privacy, storage

- Evidence under `studio/evidence/<slug>-<date>/`: report (§8),
  probe, sheets, cited frames, clips. Store source video only if
  size/licence/privacy allow; else record location + `sha256sum`.
- **No upload.** Video, frames, and clips are never uploaded to
  external services, transcription sites, or public hosts without
  explicit Neonyne approval naming the service and files. Review
  happens locally with ffmpeg; that is the point of this playbook.
- **Redact before sharing beyond the studio:** strip metadata
  (`-map_metadata -1`), drop audio (`-an`) when voices/names are
  present, crop/blur notification bars, faces, and location cues.
  Playtesters are anonymised IDs in reports; consent for recording
  and retention is recorded in the session header or the video is
  not reviewed.
- Evidence storage is not approval: nothing here authorises pushing
  2D/3D assets, publishing video, or sending an APK (standing rules).

## 8. Report template (copy-paste)

```md
# Video watch: <subject> — <date>
Source: <file, origin, build/asset version, sha256> · ffmpeg: <version>
Probe: <duration, resolution, fps, audio> · Privacy: <class, redactions>
Claim: <one sentence> · Owner spec: <05/25/58/112/126 sections>
Method: <sampling rates, sheets, clips, filters run>

## Findings (timestamped)
| ID | Time | Seen | Rule/owner | Severity | Clip/frame |
| VW-<slug>-1 | 00:00:41.200–00:00:43.000 | … | 25 §… | … | clip-0041-0046.mp4 |

## Not shown / NOT RUN
<claims this video cannot evidence, by name>

## Recommendation
<fix / re-capture / escalate — advice only; verdicts belong to
58 (QC) and Neonyne (art look, PB-D14)>
Evidence: studio/evidence/<slug>-<date>/
```

## 9. Failure modes and checklist

Failure modes: maker's selected stills instead of the video;
fast-seek frames quoted as exact; scene threshold skipping the
defect (or flagging every VFX frame); flattering-scale sheet, no
phone-size panel; timestamp drift vs re-encoded clip (quote source
time); audio claims from muted recording; slow-mo without real-time
original; filter logs reported unexamined; uploading to "watch"
elsewhere (§7 — forbidden without approval).

Checklist per review:

- [ ] Intake header + probe recorded; claim and owner spec named.
- [ ] Overview sheet viewed before targeted sampling; phone-size
      panel checked where readability is claimed.
- [ ] Every finding has source timestamp + frame/clip pointer.
- [ ] Timing claims state recording fps and ±1-frame error.
- [ ] Motion claims backed by clips, not stills; stills-only parts
      marked NOT RUN.
- [ ] Privacy: redactions done, no upload, consent/anonymisation
      recorded for playtest video.
- [ ] Report filed in `studio/evidence/<slug>-<date>/` with sheets.

## 10. Gates — NOT RUN

**Gates (2026-12-28): NOT RUN;** owner = this file; checker =
independent QC for scripts/measurements only (PB-D14); unblock =
named evidence below. No device/playtest video exists yet, so VW2
cannot run until one is captured with consent.

| Gate | Check | PASS evidence | Status |
|---|---|---|---|
| VW1 Sampling dry-run | Probe → overview sheet → burst → clip on one real capture, timestamps verified against burned-in clock or known event | Evidence folder with report §8 | NOT RUN |
| VW2 Playtest review | One device/playtest session reviewed per §6 end-to-end | Session report + defect clips | NOT RUN |
| VW3 Timing accuracy | Measured event interval from frames matches known ground truth within ±1 recording frame | Timing table vs fixture | NOT RUN |
| VW4 Privacy discipline | Sample packet audit: metadata stripped, audio handled, no external upload, anonymised IDs | Audit record over sampled packets | NOT RUN |
| VW5 Sheet honesty | Contact sheet regenerates from source by script; black/missing segments visible; labels complete | Script + regenerated sheet diff | NOT RUN |

Chapter 1 / Gate 1A status unchanged by this file.

## 11. Sources

Local owners (pointer only; they win): `BOUNDARIES.md` (PB-D1–PB-D15,
Tool Status — ffmpeg INSTALLED), `05` craft, `25` timing/feel,
`58` QC, `112` golden captures, `126` art packets/PB-D14/sheets §7.
Tool docs: `ffmpeg -h filters`, `man ffmpeg-filters` (local).

*End of Playbook 130.*
