# Godot / Blazium vs Unity — Eclipsia 3D Isometric Action RPG

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


Date checked: 2026-12-27. Scope: 3D iso, stylized low/mid-poly pixel-textured, Android mobile-only, premium/story (no ads/IAP assumed), full-agent development, Neonyne directs from mobile, no manual editor work.

## Recommendation

**Stay Blazium 0.9.149 (Godot 4.8 line) / GDScript for Eclipsia.** Unity is stronger for broad low-end 3D mobile, Asset Store, consoles, publisher SDKs. Those are not Eclipsia's bottleneck. Bottleneck is agents building/testing/capturing without licence/editor friction, and art consistency. Blazium wins there decisively, and existing code/tests/world/combat/dialogue already run headless.

Revisit Unity only if: (a) device proof shows Blazium Mobile/Compatibility renderer cannot hold target FPS/thermal on most mobiles after optimisation, (b) console/publisher SDK becomes a funded requirement, or (c) a must-have Asset Store system has no Godot equivalent. Switching engines mid-project costs more than it gains without one of those triggers.

## Comparison

| Factor | Godot / Blazium | Unity 6 |
|---|---|---|
| Licence/cost | MIT, no royalties/fees/account. Blazium: "MIT licensed: no royalties, no fees, no account" | Personal free under $200k revenue+funding/12mo; Pro $2,310/seat/yr above; no royalty, Runtime Fee cancelled Sep 2024 |
| Agent dev | Text `.tscn`/`.tres`/GDScript, diffable; `--headless --import/--export-release`, tests CLI; nothing to activate. Blazium adds Autowork, CLI/CI, MCP (MCP off per master directive without security review+go) | C# strong corpus, official AI/MCP beta; scenes YAML Force Text but GUID/.meta fragile; batchmode needs activated licence per machine — this already blocked Eclipsia headless Unity |
| 3D mobile perf | Mobile + Compatibility renderers; stylized low-poly fine; less proven on cheap Adreno/Mali, fewer optimisation recipes, shader-compile surprises | URP tuned years on low-end Android, mature profiler/memory tools, known shadow/batching recipes — safer across full device matrix |
| 3D tools | Forward+/Mobile/Compatibility, Jolt, glTF, GridMap, Navigation, AnimationTree; smaller terrain/VFX/shader ecosystem | URP/HDRP, Shader Graph, VFX Graph, Terrain, ECS, Addressables, Cinemachine — deeper |
| Assets/store | Asset Library small, mostly free; Blender/Sculta pipeline already ours | Asset Store huge; paid assets conflict with free-only rule unless approved |
| Export | Android/iOS/desktop/web; consoles via third party, not open | Android/iOS/desktop/web/console mature (console needs Pro) |
| Build size | Smaller empty export, fast editor start, low RAM — fits VM (no GPU, ~6GB) | Larger, Hub/licence, heavier import/Library per agent copy |
| Risk | Blazium is a fork: smaller community, version lines 0.6 (Godot 4.3) vs 0.9 (Godot 4.8) not interchangeable; pin 0.9.149, keep project Godot-compatible where possible as exit route | Terms can change (Runtime Fee history); seat cost scales; licence activation friction for agents/CI |

## Eclipsia-specific fit

- Iso orthographic camera, low/mid-poly stylized models, pixel textures, few lights: inside Godot Mobile renderer comfort zone. Not AAA detailed 3D across all Android.
- Existing proof: Blazium import/autotest/playthrough/Autowork/world-check PASS headless; real-renderer captures via Xvfb/opengl3. Unity route previously failed headless licence.
- 60 FPS design target (120 gated opt-in): neither engine guarantees it; stability/thermal first. Prove on device early with one town street + combat, both renderers (Mobile vs Compatibility) measured.
- Occlusion/clipping in iso 3D: solved by camera angle, cutaway/fade, collision layers — engine-neutral design work.

## Workflow rules if staying (adopted)

1. Pin Blazium 0.9.149; record version in project; avoid Blazium-only APIs in core gameplay so plain Godot remains fallback.
2. GDScript, text scenes, one worktree/scope per agent, headless import+tests+capture as proof ladder.
3. Mobile renderer default for Android; Compatibility fallback test; Forward+ never (mobile-only Android; desktop wording superseded).
4. Budgets: draw calls, tris, texture sizes, lights/shadows per scene; profile before adding content.
5. Device proof gate before mass asset production: FPS/thermal/touch on POCO + one weaker device class if available.
6. No MCP/network editor services without security review + explicit Neonyne go (master directive).

## Sources

- https://www.gametactics.io/blog/unity-vs-godot-for-mobile-games
- https://www.gameunity.dev/2026/09/godot-game-engine-unity-3d.html
- https://oryn.dev/blog/godot-vs-unity
- https://mirven.app/guides/godot-vs-unity-for-ai-agents
- https://blazium.app/
- https://docs.blazium.app/about/faq.html
- https://github.com/blazium-games/blazium
- https://futigo.io/insights/game-engine-pricing-compared-2026
- https://pitchreadyai.com/guides/game-engine-royalties

Prices/terms checked 2026-12-27 via secondary sources summarising vendor pages; re-check official Unity pricing before any purchase/switch decision.
