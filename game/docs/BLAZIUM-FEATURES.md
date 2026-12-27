# Blazium features — Eclipsia ledger (2026-12-27)

Engine pinned: **Blazium 0.9.149** (`0.9.149.release (4.8.dev.blazium)`,
Godot 4.8 base, MIT) at `~/workspace/tools/blazium/`. Sources:
blazium.app/features, blazium.app/migrate, github.com/blazium-games/blazium,
blazium-skills (MIT, vetted earlier), binary `--help`/`--version` verified.

## USED (safe, proven here) — ranks 1-4,9; 5-8,10 candidate NOT RUN
| Rank | Feature | Use | Proof |
|---|---|---|---|
| 1 | Autowork tests | `tests/gdscript/test_*.gd` extends AutoworkTest, `.autoworkconfig.json` | headless run 8 tests / 20 asserts PASS, exit 0 |
| 2 | Headless CLI | `--import`, `--aw-dir`, `--quit-after`, `--check-only`, `--export-debug/release/pack` | import exit 0; Blazium 0.9.149 templates present; export proof = port ticket |
| 3 | project.godot compat | opens unchanged; convert to project.blazium only by port ticket (keeps .bak) | import PASS on current file |
| 4 | GDScript typed/signals/Y-sort | Godot-base strengths, no lock-in. TileMapLayer/particles/lights/shaders NOT yet in slice (tickets) | existing slice, QC-verified |
| 5 | Asset Tags / Semantic Search / Tiled importer | editor-only, optional greybox/tagging; TileMapLayer stays production | NOT RUN, ticket-gated |
| 6 | JSON (built-in) used dialogue/save; CSV/INI/SQLite modules | only if data outgrows JSON | JSON proven; rest NOT RUN |
| 7 | GOAP | enemy AI candidate later; hand FSM now | NOT RUN |
| 8 | @abstract + style warnings | safe GDScript extras, adopt per-file | NOT RUN |
| 9 | Capture pipeline | `tools/capture.sh/.gd` Xvfb+opengl3, internal QC only; `--headless`=dummy=blank | PASS independent QC 2026-12-27: 1280x720, 7568 colours, Xvfb+llvmpipe. `--write-movie` headless failed earlier (0-byte wav) — do not use |
| 10 | blazium-cli | install editors/templates only, official route | NOT RUN (zip route used) |

## REJECTED / BANNED (unless Neonyne ticket + safety proof)
- JustAMCP / ACP / remote_control / multi-user editor: agent/editor network
  surface; headless CLI+files is our route. Never `allow_eval`, E2E, 0.0.0.0.
- Experimental traits/structs/Luau: breaks portability, no need.
- Steam/Discord/GDK/Twitch/Kick/OBS/IRC/RCON/Socket.IO/HTTP server/Warcry:
  no multiplayer/live-ops in Eclipsia; account/token surface.
- Blazium Games store/Hub publishing, crash analytics, anticheat, watermark:
  cloud/telemetry, publish gate is Neonyne's.
- llama.cpp/sherpa-onnx/AI Controller/Context: APK size/thermal, no design need.
- Obfuscation/ColdStorage/JWT/BigNum/GIF/TrenchBroom/console exports: no need.
- Godot/Redot export templates with Blazium editor: do not match.
- Android exports 0.9.83–0.9.142: close on launch; pinned 0.9.149 avoids.

## Headless truth
import/run/Autowork/export = headless. Screenshots are NOT headless
(dummy rendering = blank) — Xvfb + real rendering driver, internal QC
only, shown to Neonyne only when asked. Device proof separate.
