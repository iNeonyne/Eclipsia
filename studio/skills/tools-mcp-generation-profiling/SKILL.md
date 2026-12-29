---
name: tools-mcp-generation-profiling
description: Eclipsia tool routing for local MCP servers (filesystem/git/godot/pixelorama/audio via client.py, no Blender MCP), hosted generation (Tripo, Meshy, Hyper3D Rodin, Pixellab; Spriterrific forgotten), Android GPU profiling (RenderDoc, Android GPU Inspector/gapit), Unity-stopped history, and Rust/cargo deferral. Use before invoking any of these tools, spending credits, or profiling on device.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: tool-routing
  domain: studio-tools
---

# Tools: MCP, hosted generation, GPU profiling (Group E)

> **Eclipsia overrides win over every vendor doc:** Blazium + GDScript,
> 2D high top-down Cainos anchor, whole-sprite chibi, candidate != done
> (independent QC + user look verdict). **No Blender MCP. Spriterrific
> forgotten — do not use. Unity stopped — do not restart.** Every credit
> spend needs exact cost + explicit user approval first; a configured
> key/OAuth connection is never consent. Pixel Snapper banned.

## 1. Local MCP servers — one client, read first

- Entry point: `python3 ~/workspace/tools/mcp/client.py list-tools <server>`
  / `call-tool <server> <tool> '<json>'`. Config:
  `~/workspace/tools/mcp/servers.json`; versions/paths/smoke results:
  `~/workspace/tools/ENV.md` (MCP sections). Re-verify there, do not
  trust this file for versions.
- Current servers: `filesystem`, `git`, `godot`, `pixelorama`, `audio`.
  GitHub MCP is already connected in Muse — never duplicate it locally
  with a PAT. Tripo is remote (see §8), not run by the stdio client.
- Workflow: `list-tools` first, read the exact schema, prefer read-only
  tools, state any mutating call (write/commit/checkout/launch/process)
  and get normal studio/user authorization before it. A tool that
  appears later stays unreviewed until its schema is read.
- Prefer native Muse file/shell/git tools when they already do the job;
  MCP is for the server's unique surface, not a slower duplicate.

## 2. Filesystem MCP

Official modelcontextprotocol server, allowed directory **only**
`~/workspace/Eclipsia`. Never widen the allowed dir to reach secrets,
home, or other repos; use normal tools under normal rules instead.

## 3. Git MCP

Official `mcp-server-git`, repository `~/workspace/Eclipsia`. Read tools
(status/diff/log/show) are safe probes. Write tools (add/commit/checkout/
branch/reset) are gated: no commit/push without the user's approval for
that action, no force-push ever, asset pushes need their own approval,
raw Cainos store PNGs and secrets never enter the repo.

## 4. Godot MCP

Coding-Solo/godot-mcp built from source; `GODOT_PATH` points at the
Blazium 0.9.149 binary, so "Godot" results are Blazium results — label
them so. Smoke probe: `get_godot_version`. Headless CLI
(`blazium --headless ...`, blazium-verify skill) remains the backbone
for import/test/export; MCP launch/run tools are mutating/process tools
and need authorization. Do not install paid Godot MCP Pro/GDAI or a
second Godot MCP without a skill-gap audit.

## 5. Pixelorama MCP

CyberIce2077/pixelorama-mcp; needs Pixelorama actually running with the
extension enabled (Preferences > Extensions, listens 127.0.0.1:7651).
An error when Pixelorama is closed is expected, not a broken install.
Headless Pixelorama CLI sheet export (ENV.md) is the default agent
path; MCP is only for live-canvas work. Aseprite MCPs: rejected
(Aseprite paid/not installed); Pixelorama MCP Pro: paid, skipped.

## 6. Blender MCP — BANNED

User rule: **no Blender MCP** (2026-12-29). It was removed from
`servers.json` and Blender prefs; do not reinstall, re-enable, or route
around it via a community fork. Blender work is CLI/scripts only
(`blender -b --python ...`, blender-* skills). Rationale on record:
the official server executes LLM code in Blender with no guards.

## 7. Audio MCP

mshark1/audio-mcp (MIT): analyze/loudness/spectrogram/synthesize +
`audio_check_game_project` Godot audit. Slow start (~70s,
scipy/matplotlib) — batch calls, don't probe repeatedly. Speech extra
(faster-whisper) not installed. ffmpeg `loudnorm`/`ebur128` + rfxgen
CLI remain the fast default (audio-design skill); use MCP for its
audit/spectrogram surface. Synthesized audio is a candidate until
listening QC + user verdict.

## 8. Tripo Studio MCP — covered, credits gated

Owning skill: `tripo-studio-mcp`; connector:
`~/workspace/custom-connectors/custom.tripo/CONNECTOR.md`.
`list-tools` is free; generation/texture/rig/export spend Studio
credits (Free plan: public/non-commercial test only — never ship
free-plan output commercially). Exact cost + approval per job, keep
task IDs, poll instead of resubmitting, download promptly, report as
candidate. Current game is 2D: Tripo is variant/reference only unless
the user reopens a 3D lane.

## 9. Meshy MCP — covered, credits gated, connect caveat

Owning skill: `meshy-mcp`; connector:
`~/workspace/custom-connectors/custom.meshy/CONNECTOR.md`.
Known blocker: Meshy DCR rejects Muse's OAuth callback
(`invalid_redirect_uri`) — site use only until Meshy allowlists it;
never mimic another client's name/callback. Below Pro, downloads are
limited and preview may be encrypted, not a file: prove download
eligibility from account read tools before promising an export.
Exact cost + approval per spend; fresh `request_id` per generation,
same ID only to retry that exact call.

## 10. Hyper3D Rodin MCP — connector ready, no owning skill until now

Connector: `~/workspace/custom-connectors/custom.hyper3d/CONNECTOR.md`
(hosted MCP, OAuth DCR verified, `ALLOWED_TOOLS` empty until schemas
reviewed post-auth). Free plan is preview/pay-by-result — do not
promise a free downloadable GLB; confirm workspace, balance, and
exact confirm/download credit cost in the live account first.
Allowlist read tools (status/balance/presets) before any generation
tool. Same candidate/QC/2D-variant rules as Tripo.

## 11. Pixellab — connector UNFINISHED, verify before any use

`~/workspace/custom-connectors/custom.pixellab/` still contains the
scaffold template (CONNECTOR.md/yaml not filled in) — do **not**
assume it is connected or that its client works. Before any Pixellab
work: finish/verify the connector via custom-connector-setup, prove
access with a no-spend balance read, and re-check the live OpenAPI
(`api.pixellab.ai`) — endpoints and prices change often.
Cost trap (vendor docs, re-verify live): non-Pro routes ~1
generation/credit, but `-v2`-suffixed Pro routes fan out candidates
at roughly 10-25+ generations — never pick a Pro route by default.
Exact cost + approval per job; one anchor/keyframe approved by the
user before batches, 8-direction sets, or animation spends. Output
must match the Cainos anchor + whole-sprite locks or it is a reject,
however pretty. Check output licence/plan terms before shipping.

## 12. Spriterrific — FORGOTTEN, do not use

User rule: Spriterrific is forgotten. The `spriterrific-api` skill and
`custom.spriterrific` connector remain on disk as history only — do
not call them, check their balance, enqueue jobs, or suggest them as
an option. If sprite generation is needed, use the current routes
(pixel-art / sprite-gen / Pixellab-after-verification / hand cleanup)
or ask the user.

## 13. RenderDoc — frame capture/debug, device proof NOT RUN

Installed 1.47: `~/workspace/tools/bin/renderdoccmd` (+ `qrenderdoc`,
GUI not usable headless on this VM — CLI is the agent path). Android
capture needs: debuggable build, device visible in `adb devices`,
Android SDK tools + JDK reachable, RenderDoc's on-device app installed
by the tool. Workflow: reproduce one bad frame on the POCO → capture
→ inspect draw calls/state/textures → fix one cause → re-capture same
scene. Never profile a release/non-debuggable build and call it
representative; never claim FPS from a capture alone (capture
overhead). Device capture is NOT RUN until actually done on the POCO.
Docs: https://renderdoc.org/docs/how/how_android_capture.html

## 14. Android GPU Inspector (AGI) / gapit — system + frame profile

Installed 3.3.3: `~/workspace/tools/bin/agi`, `gapit` (GUI likely
fails on VM: libwebkit2gtk missing — gapit CLI is the agent path;
`gapit --help` lists verbs: devices, packages, dump, profile,
memory, framegraph...). Requirements: supported device Android 11+,
debuggable app, USB/adb; Vulkan needs validation/debug layers enabled
via `adb shell settings put global enable_gpu_debug_layers 1` +
`gpu_debug_app` / `gpu_debug_layer_app` / `gpu_debug_layers`.
**Always clean up** those global settings after profiling
(`settings delete global gpu_debug_layers` etc.) or later runs are
silently distorted. System profile first when the bottleneck is
unknown (CPU/GPU/memory timeline, short duration — traces grow fast);
frame profile once the bad frame is known. Pair with
blazium-performance (in-engine monitors) — AGI/RenderDoc explain
*why*, engine monitors + device FPS prove *whether it helped*.
Docs: https://developer.android.com/agi/start

## 15. Unity — STOPPED, history/reject only

Unity APK work stopped by user 2026-12-29 ("Stop apk on unity").
`~/workspace/Eclipsia/unity/EclipsiaProof` and Unity-era studio docs
are proof/variant/history. Do not restart Unity, install Unity
skills/packages, or port work to C# unless the user explicitly
reverses this. If a Unity technique looks useful, translate the idea
to Blazium/GDScript and say that is what you did. RenderDoc/AGI above
survive the stop because they profile the Android/Blazium build too.

## 16. Rust / cargo — deferred, reject for now

No cargo/rustc installed, no `Cargo.toml`/`.rs` in Eclipsia, game is
GDScript. godot-rust/gdext Android support is experimental with
lacking docs/tooling (upstream README) and cross-compiling
`aarch64-linux-android` needs NDK + toolchain setup — a large install
and a second language for no proven bottleneck. Rule: GDScript first;
only revisit if blazium-performance + device profiling prove a
GDScript hotspot that optimization cannot fix, then propose exact
scope/cost (rustup size, gdext version pin, Android export proof on
POCO) and get user approval before installing anything. Standalone
Rust CLI tools are judged case-by-case under the free-tools rule,
not via this deferral.

## Reporting

State per tool: used / not used and why, read-only vs mutating,
credits quoted vs spent (0 unless approved), PASS / FAIL / NOT RUN
for any device or generation claim. Never present a generated asset,
capture, or profile as final proof without its QC/verdict step.
