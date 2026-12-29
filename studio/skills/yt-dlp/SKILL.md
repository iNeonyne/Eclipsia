---
name: yt-dlp
description: Use yt-dlp for Eclipsia video research — probe metadata, get subtitles/transcripts first, and only then download the smallest useful video/audio clip. Use when the user sends a video link to check, extract lessons from, or apply to Eclipsia/workflow. Not for bypassing logins, DRM, paywalls, or platform terms.
license: Apache-2.0
metadata:
  author: Muse for Eclipsia (adapted)
  version: "1.0"
  type: tool
  domain: video-research
---

> **Eclipsia override (2026-12-30):** User's latest instruction and Eclipsia locks win. Chapter 1 playable slice first; videos the user sends are checked for what's useful, applied only if genuinely better/not already covered, and pushed back on if not. Transcript/probe first — never download a whole video/playlist/channel by default. No cookies-from-browser, login, DRM or paywall bypass unless the user explicitly asks for their own content and it is lawful. Candidate lessons are never "done" until applied + QC'd. Report PASS/FAIL/NOT RUN honestly.

# yt-dlp — video research for Eclipsia

## Source / licence note

Adapted 2026-12-30 from TerminalSkills/skills `skills/yt-dlp/SKILL.md`
(Apache-2.0, version 1.1.0 in frontmatter; read via GitHub) and the
transcript-first idea in wyatt9000/agents `skills/yt-dlp` (MIT, but
script-bearing — scripts NOT installed, ASK before any script-bearing
install). This file is a concise Eclipsia adaptation, docs-only, no
scripts. yt-dlp itself: https://github.com/yt-dlp/yt-dlp (Unlicense/
public-domain dedication for the program; check upstream for details).
Rejected: miguelarios/ikatkov variants (licence unclear / cookie-first
framing), Jansen611 youtube-dlp-python (script-bearing + Whisper
fallback duplicates transcribe-recordings).

## Local install (verified 2026-12-30)

- Binary: `~/workspace/tools/yt-dlp-venv/bin/yt-dlp` (2026.12.12).
  Not on PATH — always call by full path or set `YTDLP=...` in the shell.
- ffmpeg: `~/workspace/tools/bin/ffmpeg` (needed to merge streams /
  convert audio / cut sections). Pass `--ffmpeg-location ~/workspace/tools/bin`
  if yt-dlp cannot find it.
- YouTube may warn about a missing JavaScript runtime and hide some
  formats. Do not install deno/node extras silently for a transcript
  job; first try subtitles/metadata, report the warning if formats
  are missing, and only then propose the free runtime install.

## Workflow — probe, transcript, then (maybe) media

### 1. Probe (no download)

```bash
YTDLP=~/workspace/tools/yt-dlp-venv/bin/yt-dlp
"$YTDLP" --no-playlist --print "%(title)s | %(uploader)s | %(duration)s s | %(id)s" "URL"
"$YTDLP" --no-playlist --list-subs "URL"
```

`--no-playlist` by default even if the URL carries a playlist id,
unless the user asked for the playlist.

### 2. Transcript / subtitles first

```bash
# Manual subs if listed, else auto-captions; no video download
"$YTDLP" --no-playlist --skip-download --write-subs --sub-langs "en.*" \
  --convert-subs srt -o "/tmp/%(id)s.%(ext)s" "URL"
"$YTDLP" --no-playlist --skip-download --write-auto-subs --sub-langs "en.*" \
  --convert-subs srt -o "/tmp/%(id)s.%(ext)s" "URL"
```

Pick the source language the user/video uses, not always English.
Clean SRT/VTT to text before summarising; keep timestamps for claims
that will change the roadmap. If no subs exist, say so — fallback is
the transcribe-recordings skill on downloaded audio, not a silent
Whisper install.

### 3. Download only what's needed

```bash
# Formats first when quality/size matters
"$YTDLP" --no-playlist -F "URL"
# Smallest useful video (research, not archive): cap height
"$YTDLP" --no-playlist -f "bestvideo[height<=720]+bestaudio/best[height<=720]" \
  --merge-output-format mp4 -o "/tmp/%(id)s.%(ext)s" "URL"
# Audio only (transcription / listening check)
"$YTDLP" --no-playlist -x --audio-format wav -o "/tmp/%(id)s.%(ext)s" "URL"
# A section only (needs ffmpeg)
"$YTDLP" --no-playlist --download-sections "*01:00-03:30" -o "/tmp/%(id)s.%(ext)s" "URL"
```

Playlists/channels/batch: only on explicit request; then use
`--playlist-items`, `--download-archive`, `--limit-rate` and
`--sleep-interval` to avoid hammering the source, and state the count
and total size before starting.

## Rules

- Download only content the user has the right to save / asked to
  research; keep downloads in `/tmp` or a named research folder, never
  commit video/audio or transcripts of others' work into the Eclipsia
  repo. Lessons go in our own words with source title + URL + timestamp.
- No `--cookies-from-browser` / `--cookies` by default. If a video is
  login/age/members-only, stop and report; do not coach bypasses.
- Update yt-dlp in its venv only (`pip install -U yt-dlp` inside
  `~/workspace/tools/yt-dlp-venv`) when extractors break; verify
  `--version` after. Never `yt-dlp -U` on a pip install.
- A 403/429/extractor error is reported as FAIL with the exact error,
  not retried in a loop or via another downloader.
- Output for the user: what the video actually says, what's useful
  for Eclipsia, what's already covered/rejected and why, and the
  concrete change proposed — short, numbered options when a choice
  is theirs.
