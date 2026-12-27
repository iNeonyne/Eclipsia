# Free apps for Eclipsia (agents-only)

Installed 2026-12-26 as portable AppImages in `~/workspace/tools/apps/` (525 MB total).
All free/open-source (GPL-family / MIT / BSD as per each project). No sudo, no system install.

## Run recipe (important)

`/tmp` is only 512 MB and fills during AppImage extraction — always point TMPDIR at workspace:

```bash
cd ~/workspace/tools/apps
mkdir -p .tmp .home
TMPDIR=$PWD/.tmp HOME=$PWD/.home QT_QPA_PLATFORM=offscreen \
LD_LIBRARY_PATH=$PWD/libs/usr/lib/x86_64-linux-gnu \
  ./<App>.AppImage --appimage-extract-and-run <args>
rm -rf .tmp .home   # extraction cache, ~1.3 GB if left
```

- Tiled ships only the xcb Qt plugin: wrap with `xvfb-run -a` instead of offscreen.
- LMMS refuses root: add `--allowroot`.
- `libs/` holds portable `libEGL.so.1` (Ubuntu noble libegl1 deb, extracted) — Tiled/Audacity need it via LD_LIBRARY_PATH above.

## Installed + verified headless (`--version`)

| App | Version | Path | Use |
|---|---|---|---|
| LibreSprite | 1.3 | `apps/LibreSprite.AppImage` (94 MB) | pixel sprite batch/CLI |
| Tiled | 1.12.2 | `apps/Tiled.AppImage` (46 MB) | tile maps, CLI export (xvfb) |
| Inkscape | 1.4.3 | `apps/Inkscape.AppImage` (115 MB) | SVG icons, CLI export |
| LMMS | 1.2.2 | `apps/LMMS.AppImage` (92 MB) | music, headless render (`--allowroot`) |
| Audacity | 4.0.2 | `apps/Audacity.AppImage` (71 MB) | audio edit/CLI |
| LDtk | 1.5.3 | `apps/LDtk.AppImage` (109 MB) | level editor; Electron GUI only — launched under xvfb, no CLI version output |
| ffmpeg | 9.1 | `/usr/bin/ffmpeg` (already present) | capture/encode/trailer |

Sources: official GitHub releases (LibreSprite, mapeditor/tiled, LMMS, audacity, deepnight/ldtk), inkscape.org AppImage. Tiled SHA-256 matched GitHub digest.

## Art-pipeline constraint

Eclipsia production visuals are directly authored 2D pixel art. Blender is retained only as an optional spatial-reference aid; its renders are not production inputs. Sculta is not part of the active art pipeline. See `docs/PIXEL_ART_PRODUCTION_BIBLE.md`.

## Added 2026-12-26 (gap scan)

| App | Version | Path | Use |
|---|---|---|---|
| Git LFS | 3.8.1 | `tools/bin/git-lfs` (14 MB) | large binaries in repo; `PATH=~/workspace/tools/bin:$PATH git lfs …` |
| oxipng | 10.2.1 | `tools/bin/oxipng` (1.1 MB) | lossless PNG shrink for sprites/atlases |
| fontTools | 4.46.0 | python3 (already present) | font inspect/subset; no FontForge needed |
| PIL | 10.2.0 | python3 | validator/packer |
| Blender | 4.2.9 | `tools/blender/blender` | optional spatial/composition reference only; never render production sprites |

Skipped again: Krita (~382 MB, LibreSprite covers), OBS, ImageMagick/sox (PIL/ffmpeg cover), FontForge (fontTools covers), pngquant (oxipng lossless preferred for pixel art).

## Added 2026-12-26 (second gap scan — headless/agent gaps only)

Official GitHub releases, portable in `tools/bin/` (no sudo). SHA-256 verified where upstream publishes sums (scrcpy, gitleaks, astcenc, uv). All smoke-tested headless.

| App | Version | Path | Licence | Use |
|---|---|---|---|---|
| inklecate | 1.2.1 | `bin/inklecate` (62 MB) | MIT | Ink dialogue compiler gate: `inklecate -o out.json story.ink` (compile-check before Unity import; no dialogue drafting until Neonyne says) |
| scrcpy | 5.2 | `bin/scrcpy/scrcpy` (+ bundled adb, 45 MB) | Apache-2.0 | POCO mirror/record/control over USB or Wi-Fi adb for playtest capture: `scrcpy --record=file.mp4` (needs device adb access) |
| gitleaks | 8.30.1 | `bin/gitleaks` (21 MB) | MIT | secret audit before every GitHub push: `gitleaks dir <path> --no-banner` / `gitleaks git .` |
| spright | 4.0.0 | `bin/spright` (1.4 MB) | GPL-3.0 | sprite atlas packer + JSON metadata (spright.conf: output/description/glob); Unity SpriteAtlas stays in-engine route, this is QA/web/external sheets |
| astcenc | 5.7.1 | `bin/astcenc` (3.9 MB, AVX2) | Apache-2.0 | ASTC texture encode/QA for Android budgets: `astcenc -cl in.png out.astc 4x4 -fast` (pixel sprites stay uncompressed unless a ticket proves otherwise) |
| jsfxr | 1.4.1 | `tools/jsfxr/` (npm, node) | Unlicense | deterministic retro SFX synth → WAV from presets/params, no samples: `node -e "const {sfxr}=require('jsfxr');…sfxr.toWave(sfxr.generate('blipSelect'))"`; clean in Audacity/ffmpeg |
| uv / uvx | 0.14.0 | `bin/uv`, `bin/uvx` (38 MB) | MIT/Apache-2.0 | fast Python venv/package runner for agent scripts (`uvx ruff …` on demand, nothing else preinstalled) |

Skipped this scan: Laigter (sprite normal maps — no Linux release, Qt build not worth it; fake lighting in shader/PIL), TexturePacker (paid; spright + Unity cover), Furnace/OpenMPT trackers (LMMS covers), butler/itch (no publish channel decided), bundletool (needs Java; Unity/Gradle cover), ImageMagick (PIL/ffmpeg cover), pandoc/Vale/lychee (docs Space + agents cover), Krita/OBS (as above).

## Added 2026-12-27 (quality apps, Neonyne approved)

| App | Version | Path | Licence | Use |
|---|---|---|---|---|
| Krita | 5.3.5 (git 1706bc8) | `apps/Krita.AppImage` (364 MB, sha256 `05bfa8e1…fa8`) | GPL-3.0 | **concept painting / colour scripts / paintovers only** — never production sprites (LibreSprite, 256 PPU pure 2D) |
| oxipng | 10.2.1 | `tools/bin/oxipng` (already present, re-verified) | MIT | lossless PNG shrink for sprites/atlases; preferred over pngquant for pixel art |
| SoX | 14.4.2 (`14.4.2+git20190427-5build1` debs) | `tools/bin/sox` wrapper → `tools/sox/rootfs/` (2.9 MB) | GPL-2.0/LGPL-2.1 | batch audio: normalise/trim/convert/stat (`sox in.wav out.ogg`, `sox in.wav -n stat`) |
| pngquant | pkg 2.18.0-1build3 (binary prints libimagequant `4.0.3`) | `tools/bin/pngquant` wrapper → `tools/pngquant/rootfs/` (56 KB) | GPL-3.0 | lossy palette PNG shrink; only where lossy is acceptable, oxipng first for sprites |

Gotchas:
- Krita AppImage ships **xcb only** (no offscreen Qt plugin): run via `xvfb-run -a` with the recipe above (TMPDIR/HOME in workspace, `--appimage-extract-and-run`); verified `--version` headless that way. Source: download.kde.org/stable/krita/5.3.5 (5.3.5 chosen over 6.0.5 major).
- SoX/pngquant: Ubuntu noble debs downloaded from azure.archive.ubuntu.com pool and extracted user-local (no system install; `apt-get update` hung via proxy, archive.ubuntu.com 403). SoX format plugins (ogg/mp3/flac/opus-read/wavpack/amr) live in `sox/rootfs/usr/lib/x86_64-linux-gnu/sox/`; libsox's compiled plugin path was patched in the extracted copy to `~/.soxfmt`, and the `tools/bin/sox` wrapper recreates that symlink + sets LD_LIBRARY_PATH. Extra codec libs (libflac14, libmad0, libid3tag0, libopusfile0, libwavpack1, libopencore-amr*) are extracted into the same rootfs. Opus is read-only in SoX (normal). Verified: synth WAV → stat/ogg/mp3/flac conversions.
- This supersedes the "Skipped" Krita/pngquant/SoX notes below.

## Skipped (don't bloat)

- **Krita** — official AppImage is ~382 MB alone; LibreSprite + PIL cover pixel needs. Get later only if painting needed.
- **OBS** — latest Linux build is a 159 MB .deb for Ubuntu 26.04 (this VM is 24.04), needs system install/deps; ffmpeg covers agent capture/encode. Get later only if live streaming needed.

## Godot pipeline audit 2026-12-27 (canon §33 — Godot 4.8, GDScript, `~/workspace/Eclipsia-Godot`)

Audited each app against Godot native TileMapLayer/TileSet, SpriteFrames/
AnimatedSprite2D/AnimationPlayer, texture/audio/SVG import, and audio buses.
Project state at audit: code-built scenes (no TileMapLayer/AnimatedSprite2D/
audio assets yet), PNG import lossless (`compress/mode=0`), mipmaps off,
nearest canvas filter, ETC2/ASTC VRAM import enabled in project settings.
**No new app installed — no clear win over what is already here.** Aseprite
and TexturePacker are paid; Tiled/LDtk/Aseprite importer plugins are
unapproved addons and native routes below are better for agents anyway.

| App | Verdict | Godot-native counterpart / routing |
|---|---|---|
| LibreSprite 1.3 | **KEEP — authoring** | Godot has no pixel editor. Godot replaces only playback/slicing: export sheet PNG (+frame data) → `SpriteFrames`/`AnimatedSprite2D` for frame anims, `AnimationPlayer` for timed/multi-track (hitboxes, VFX, cutscenes). No Aseprite-importer plugin. |
| Tiled 1.12.2 | **REPLACE for production → Godot `TileMapLayer` + `TileSet`** | Native isometric tile shape, terrain autotiling, per-tile physics/navigation/occlusion/custom-data, Y-sort, animated tiles, and `set_cell`/`set_cells_terrain_connect` code generation (agent-friendly, diffable `.tres`/`.tscn`). No TMX importer plugin needed. Tiled demoted to optional greybox/reference only; binary kept (no delete without gate). Same for LDtk (already cut). |
| Krita 5.3.5 | **KEEP — concept only** | No Godot painting equivalent needed; unchanged rule: concepts/colour scripts/paintovers, never production sprites. |
| Inkscape 1.4.3 | **KEEP — icons** | Godot imports SVG but rasterises at a fixed import scale (not runtime vector). Use SVG import for scalable UI icons, exported PNGs where pixel-exact sizes matter. Authoring stays Inkscape. |
| LMMS 1.2.2 | **KEEP — compose** | Godot has no DAW. Render stems/loops → OGG; adaptive playback in-engine via `AudioStreamInteractive`/`AudioStreamPlaylist`/buses, not LMMS. |
| Audacity 4.0.2 | **KEEP — edit/clean** | Godot import does trim/normalise/loop/QOA-or-IMA compression only; no waveform editing, noise cleanup or crossfades. Seamless-loop fixes happen here/SoX, loop points set in Godot `.import`. |
| SoX 14.4.2 | **KEEP — batch audio** | Scriptable trim/convert/level/stat at scale; Godot has no batch CLI for this. Music/ambience → OGG Vorbis (loop-safe), short SFX → WAV (Godot QOA import). Avoid MP3 for loops (encoder padding). |
| ffmpeg 9.1 | **KEEP — capture/encode** | Trailer/capture, OGG encode, loudness measure. Godot `--write-movie` can render deterministic frames if ever needed; ffmpeg still encodes. |
| PIL 10.2.0 | **KEEP — validate/pack** | Godot has no atlas packer or palette/alpha validator (`AtlasTexture` regions are manual). PIL stays validator/packer; spright stays QA/external sheets only. |
| oxipng 10.2.1 | **DEMOTE — repo/web only** | Godot re-encodes PNG → `.ctex` on import; the source PNG is **not** in the APK, so oxipng does not shrink APK or residency. Use only for repo/Docs Space/web images. Real size levers: dimensions, atlas packing, import `compress/mode` (pixel art stays lossless + nearest; VRAM ETC2/ASTC only if a ticket proves no quality loss). Supersedes "run before Godot import/APK sizing" routing. |
| pngquant | **REMOVE from game pipeline** | Lossy palette quantise before import only degrades pixels, and Godot re-encodes anyway — zero APK benefit. Web/docs thumbnails only, never sprites/tiles/UI. Binary kept. |
| astcenc / spright | **DEMOTE (bonus)** | Godot VRAM import (ETC2/ASTC) replaces astcenc for in-game textures; astcenc = QA/budget checks only. |

Stale Unity pointers above (spright "Unity SpriteAtlas", inklecate "before
Unity import") are superseded by this section: atlas route is PIL/spright →
Godot `AtlasTexture`/`SpriteFrames`; Ink compiles before Godot import.

## Engine: Blazium 0.9.149 (2026-12-27, Neonyne — supersedes Godot §33 and Unity)

Eclipsia production engine is **Blazium Engine + GDScript**: MIT Godot
fork, current line built on Godot 4.8. MIT, no engine account/licence
gate, headless import/test/run/export on the VM is the proof route.
This section supersedes the Godot pipeline audit above wherever it
says "Godot" — read TileMapLayer/TileSet, SpriteFrames/AnimatedSprite2D,
AnimationPlayer, `.import`/`.ctex`, AudioStreamInteractive/buses and the
app verdicts (LibreSprite/Tiled-demoted/Krita/Inkscape/LMMS/Audacity/SoX/
ffmpeg/PIL keep; oxipng/pngquant/astcenc/spright demoted) as Blazium
equivalents. Stale Unity pointers earlier in this file (spright
"Unity SpriteAtlas", inklecate "before Unity import", bundletool
"Unity/Gradle cover") are likewise superseded: atlas = PIL/spright →
Blazium `AtlasTexture`/`SpriteFrames`; Ink compiles before Blazium import.

| Item | State |
|---|---|
| Editor | Blazium 0.9.149 pin. `tools/blazium/downloads/BlaziumEditor_v0.9.149_linux.x86_64.zip` present (40,603,648 bytes at audit); install/extract + `--version` verification owned by the port ticket — do not claim installed until proven headless |
| Export templates | **Matching Blazium templates only** for the exact pinned version/channel. Godot/Redot templates do not match a Blazium editor — never mix. Template install state to be recorded by the port ticket |
| Android trap | Blazium 0.9.83–0.9.142 exports install then close on launch (wrong start class); fixed in 0.9.149. Update editor **and** templates, delete any in-project `android/build`, re-export. Never ship an APK from the bad range |
| Project file | `project.blazium` first; Blazium also opens `project.godot`, converting renames it (`.bak` kept, stock Godot then cannot find the project). Cache dir stays `.godot/` — never hand-edit |
| Tests | Autowork headless (`blazium --headless --path <project> --aw-dir=res://tests/gdscript`); read `user://autowork_results.json` |
| Android build | JDK 17 + Android SDK in editor settings; `--install-android-build-template` in-project before Gradle/AAB, reinstall after any engine change; package id `com.eclipsia.game` |
| Off by default | JustAMCP/remote_control/ACP/Hub/Blazium Games store/crash analytics/Steam/Discord modules, experimental traits/structs/Luau — ticket adoption only |
| Proof | Gate 0 and Gate 2 proof is **re-earned in Blazium**; Unity/Godot import/autotest/export/device evidence never carries over. Truth ladder + procedure: `~/workspace/custom-skills/blazium_android_game_builds/SKILL.md` |
| Legacy tools | Godot editor/templates deleted 2026-12-27 after Blazium proof; Unity project reference only — never production, never gate evidence |

## Blazium pipeline 2026-12-27 (supersedes Godot 4.8 / Unity sections above)

Neonyne chose **Blazium Engine** (Godot fork) 2026-12-27; delete non-needed,
do not archive. Blazium is Godot-compatible: GDScript, scenes, `TileMapLayer`,
import system and export presets carry over — pipeline below is the Godot audit
above re-pinned to Blazium, not a new art/audio pipeline.

### Engine pin (in progress — parallel agent downloading/porting, do not re-download)

| Item | Pin / path | Status 2026-12-27 ~05:35 UTC |
|---|---|---|
| Editor | Blazium **v0.9.149** linux x86_64 → `~/workspace/tools/blazium/` (binary + `blazium` symlink once extracted) | `blazium/downloads/BlaziumEditor_v0.9.149_linux.x86_64.zip` present and **still growing** (39→74 MB during this audit, not yet a valid zip) — partial download by parallel agent; NOT extracted/verified yet |
| Headless | `<blazium> --headless --path <project> --import / --export-release / -s script.gd` (same CLI as Godot) | verify `--version` + `--headless --check-only` once download completes; record exact version string here |
| Export templates | matching v0.9.149 templates → `~/.local/share/blazium/export_templates/0.9.149.stable/` (confirm dir name from editor on first run; Godot used `~/.local/share/godot/export_templates/`) | not yet present; must match editor version exactly or Android export fails |
| JDK | **17** Temurin 17.0.21.1+2 at `~/workspace/android-toolchain/jdk/bin/java` (no system java) | verified |
| Android SDK | `~/workspace/android-toolchain/sdk/` — platforms android-34/35/36, build-tools 34.0.0–36.1.0, cmdline-tools 16.0/latest, platform-tools | present; point Blazium Editor Settings → Export → Android at this SDK + JDK 17 above |
| Tests | **Autowork** (Blazium's built-in test framework) headless via editor CLI | adopt for unit/scene tests; no GUT/external addon unless a ticket proves Autowork insufficient |
| Godot 4.8 (old) | deleted 2026-12-27 (tools/godot + godot-toolchain, ~1.6 GB) after Blazium import/autotest/APK proof; debug keystore moved to tools/blazium/keystores/ |

### App audit for Blazium (keep / replace / demote)

| App | Verdict | Routing |
|---|---|---|
| LibreSprite 1.3 | **KEEP — authoring** | Pure 2D isometric pixel art, 256 PPU. Sheet PNG → `SpriteFrames`/`AnimatedSprite2D`, `AnimationPlayer` for timed tracks. No importer plugin. |
| Krita 5.3.5 | **KEEP — concept only** | Concepts/colour scripts/paintovers; never production sprites. |
| Inkscape 1.4.3 | **KEEP — icons** | SVG import rasterises at fixed scale; export PNG where pixel-exact. |
| LMMS 1.2.2 | **KEEP — compose** | Render OGG stems/loops; adaptive playback in-engine (buses/`AudioStreamInteractive`). |
| Audacity 4.0.2 + SoX 14.4.2 | **KEEP — edit/batch audio** | Clean/loop-fix/convert; music+ambience OGG Vorbis, short SFX WAV (QOA import). No MP3 loops. |
| ffmpeg 9.1 | **KEEP** | Capture/encode/loudness; Blazium `--write-movie` frames if needed. |
| PIL 10.2.0 | **KEEP — validator/packer** | Palette/alpha/atlas validation; `AtlasTexture` regions are manual in-engine. |
| Tiled 1.12.2 | **DEMOTE — greybox only** | Production maps = native **`TileMapLayer` + `TileSet`** (isometric shape, terrain autotiling, per-tile physics/nav/occlusion/custom-data, Y-sort, codegen via `set_cell`/`set_cells_terrain_connect`). No TMX importer plugin. |
| oxipng / pngquant / astcenc / spright | **DEMOTE — repo/web/QA only** | Engine re-encodes PNG→`.ctex` on import; source PNG not in APK. Import compression: pixel art **lossless (`compress/mode=0`) + nearest filter + mipmaps off**; ETC2/ASTC VRAM only if a ticket proves no quality loss. pngquant never on sprites/tiles/UI. |
| inklecate, jsfxr, scrcpy, gitleaks, git-lfs, uv | **KEEP** | Ink compile-check before Blazium import; SFX synth; device mirror; secret audit; LFS; script runner. |
| Blender 4.2.9 | **KEEP — spatial reference only** | Never renders production sprites (pure 2D rule). |
| LDtk 1.5.3, Sculta test, glTF tooling, NeoCube status script | **DELETED 2026-12-27** | See deletions below. |

### Deletions 2026-12-27 (hash/reference-checked, `~/workspace/tools/` only)

Reference check: no live references outside archived crons, agent logs and
Botobia research docs. Game source/canon untouched.

- `apps/LDtk.AppImage` (109 MB, sha256 `8b5cd2b5…a737d3`) — cut long ago; TileMapLayer production, Tiled greybox.
- `sculta-test/` (35 MB) — Sculta not in pipeline.
- `gltf/` (66 MB, glTF-Transform/validator) + `bin/gltfpack` (4.0 MB, `59544104…e7da3`) + `bin/gltfpack-ubuntu.zip` (1.9 MB, `0666d9dc…d06017`) — 3D/Botobia-era; game is pure 2D.
- `neocube-build-status.py` (20 KB, `47313d96…06870e`) — Botobia scrapped.

Deleted after proof: `tools/godot/`,
`wrong-pipeline-test/` (19 MB, not clearly Godot/Unity-only — coordinator call),
Blender (spatial reference), Tiled (greybox).

## Added 2026-12-27 (Sculta, Neonyne approved)
| Sculta | 0.5.1 | `tools/sculta/sculta` (+`sculta-mcp`) | GPL-3.0-or-later | pure-Rust headless 3D polyhedral modelling for agents; official wrong-nebula/sculta release v0.5.1 linux-x86_64-musl, SHA-256 verified `21dab1a6…104d10d` vs release digest + .sha256 asset. CLI only, no GUI/MCP use without approval. |

## Added 2026-12-27 (OpenCode, Neonyne approved)
| OpenCode | 2.6.7 | `tools/opencode/opencode` | MIT | open-source terminal coding agent; official anomalyco/opencode (formerly sst/opencode) release v2.6.7 linux-x64, SHA-256 verified `528ca8f3…87217` vs release digest. `--version`/`--help`/`auth --help` verified. No model/API key configured, no MCP enabled — needs provider login (`opencode auth login` / `/connect`) or free models to code. |

## Added 2026-12-27 (Pixelorama, Neonyne approved)
| Pixelorama | 1.2.5 | `tools/pixelorama/pixelorama` (→ `Pixelorama.x86_64` + `Pixelorama.pck` + `pixelorama_data/`, 80 MB) | MIT | free open-source pixel editor (Godot-based, Orama Interactive); official GitHub release v1.2.5 Linux 64-bit, SHA-256 verified `a0fa82ea…abc9` vs release digest. Headless verified: `./pixelorama --headless --quit -- --pixelorama-version` → `v1.2.5-stable` (Godot 4.8 engine). CLI export: `pixelorama --headless --quit -- file.pxo --export --output out.png` (Pixelorama options after `--`). Native `.pxo` = ZIP (data.json + raw RGBA cel data). |

## Added 2026-12-27 (cosprite, Neonyne approved localhost-only)
| cosprite | 0.1.0 (HEAD 50761a3) | `tools/cosprite/` (npm deps 157 MB, `--ignore-scripts`) | MIT | agent pixel-sprite editor (gracelungu/cosprite); server binds 127.0.0.1:4777 only — never expose (`--host 0.0.0.0` forbidden, it can start agents/shells). Run: `cd tools/cosprite && npm run build && node server/index.mjs`. CLI: `node bin/sprite.mjs info|render|from-png <file.sprite.json>`. Cottage test: `your_files/village-cosprite/` (.sprite.json + render). |
