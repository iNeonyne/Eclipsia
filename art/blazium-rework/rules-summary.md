# Eclipsia standing rules — Blazium wording (Scope E, 2026-12-27)

One-page summary of every standing rule, updated to the Blazium Engine
decision (Neonyne, 2026-12-27, superseding Unity and Godot). Where this
summary and a canonical doc disagree, canon (`gdd-canon.md`) and doc 06 win;
this page is the readable copy for the board/Docs Space, not a new authority.
Canonical process authority: `~/workspace/Eclipsia-Godot/docs/MASTER_AGENT_INSTRUCTIONS.md`
(Neonyne adopted 2026-12-27, canon §35) + header rulings; priorities
Foundation > Core gameplay > World > Chapter 1 > Polish.

## Engine & project

- **Blazium Engine + GDScript only** (MIT Godot 4.8-base fork). Unity and
  Godot trees/proofs/exports are reference/history; no gate evidence is
  inherited across engines, and the engine choice is not re-litigated per
  ticket.
- Pin the exact Blazium editor version + matching Blazium export templates
  in every build ticket; Godot/Redot templates never match a Blazium
  editor, and no APK ships from the known-bad Blazium 0.9.83–0.9.142
  Android export range. Detect the project by `project.blazium` first.
- Package `com.eclipsia.game`; landscape; 120 FPS render / 60 Hz sim target
  on most mobiles (POCO X6 Pro 5G is the current test target only).
- Blazium-only/network surface (Blazium Games/store/Hub, crash analytics,
  Steam/Discord modules, JustAMCP/remote_control/ACP/Hub/store and any
  network-accessible editor service) stays off unless a security review
  plus explicit Neonyne authorization enable it (master ruling 6). No addons by default; any addon = licence check + free-only rule.
- Pure 2D isometric pixel art at 256 PPU visual-density intent
  (master §2) for new world-space art; LibreSprite sprites, Blazium
  TileMapLayer maps (Tiled greybox/reference only), Inkscape/LMMS/
  Audacity/ffmpeg pipeline, PIL
  validator/packer only. Sculta/Blender are not the production pipeline.
  Free assets/packages only unless Neonyne approves a specific exception;
  CC0 only if it fits the theme, recoloured/reworked.

## Studio & workflow

- **Coordinator + 5 leads** (Ground/Level, Combat/VFX, Cast/Audio/UI,
  Performance/Release/Docs, Writer); each lead spawns maker + independent-QC
  subagents on disjoint queues. Neonyne does not control agents — the
  coordinator decides count/roles/tickets; one status digest per cycle, no
  per-agent spam. Studio Live (`eclipsia-studio-live`) is dashboard-only.
- Start loops cycle after cycle until the chapter is truly ready, a genuine
  blocker only Neonyne can clear, or Neonyne says Stop. "Stop / hold / wrap
  up / don't build" stops that work at once; resume-after-stop needs an
  explicit go. Every cycle integrates ≥1 PASS pack or names the blocker.
- Chapter by chapter: Chapter 1 fully made and good (no placeholders, final
  via independent QC, playtest + device proof) before later chapters are
  built. Tell Neonyne when Chapter 1 is truly ready — never on internal
  checks alone.
- Always use skills: check for a relevant skill before acting, name it in
  briefs, auto-download/merge missing useful skills without asking again
  (licence-checked, gaps only, selective merge). Skills never override
  Neonyne's explicit instructions.
- **Benchmark ≥3 reference games** for substantial work, before building.
- Agents-only development: agents handle code, art, builds, tests, docs and
  release preparation; Neonyne directs, decides, playtests, and gives
  publish go/no-go — never asked to do manual editor/dev steps. Explain in
  plain words, no two-word status replies.

## Proof & quality

- **Makers never self-QC.** Independent QC promotes assets to final and
  issues gate verdicts; asset final status is QC's call, not Neonyne's
  verdict (identity/look choices remain Neonyne's).
- Verdicts are only **PASS / FAIL / BLOCKED / NOT RUN**. NOT RUN ≠ PASS;
  prep/conditional work is never gate evidence; a percentage without its
  denominator is not status; an ETA is an estimate with its basis.
- Proof ladder: STATIC → AUTOTEST → IMPORTED → RUNTIME → BUILT → DEVICE.
  A lower rung never proves a higher one; headless PASS ≠ device PASS;
  emulator is never a device verdict. Fix-round cap: 3 per item, then
  re-scope/split/scrap — never a silent fourth identical round.
- No placeholders as production work: final assets only; placeholders are
  deleted only after replacement with real assets. Strong contrast, cast in
  one style family, consistent art per character, ground designed at
  macro/medium/micro scale — decorations do not count as fixing the ground.
- **Internal Blazium-renderer capture/inspection is mandatory for
  visual work; progress screenshots to Neonyne OFF unless Neonyne
  asks**; when asked, real Blazium captures at the exact revision
  only, never mock/concept/PIL substitutes.

## GitHub & files

- **Local-first:** the local checkout is authoritative; GitHub
  `iNeonyne/Eclipsia` is an archive mirror only — no routine fetch, push,
  or PR. At a completed major milestone, the coordinator validates, runs a
  redacted gitleaks scan, and — **only with explicit Neonyne approval
  for that push/tag/upload; no pre-agreed archive exception** — pushes
  source + tag and/or uploads the signed APK + SHA-256 to an
  **unpublished draft release** (not a public release). Never
  force-push. Autopilot is opt-in only.
- **Delete, don't archive, what is not needed:** duplicates, replaced sets,
  placeholders-after-replacement, and stale/superseded files (including
  Unity/Godot-era material once its Blazium replacement or history note
  exists) are deleted in scope after hash/reference verification and
  reported in the digest — not kept in archive folders "just in case".
  Canon, unique source, and anything in trash stay protected unless
  explicitly named; a destructive delete beyond that verified in-scope set
  still needs Neonyne's explicit go.
- Docs Space (`eclipsia-docs`) always kept up to date after
  docs/roadmap/story changes; roadmap lives there (doc 06 canonical, mirror
  second). Final Assets Space (`ruinlight-final-assets`) holds only
  final/production assets.

## Gates (need Neonyne's explicit go, every time)

- Every GitHub push/PR/merge/release/APK upload/distribution, and
  publishing or sending an APK anywhere; spend money;
  destructive delete beyond the verified in-scope set above (canon/
  unique source only if Neonyne names it); listening/device verdicts;
  canon/identity
  changes (writers may revise canon/story within the dark-fantasy vision,
  recorded + reported — identity choices stay Neonyne's); resume after a
  stop. An earlier authorisation is not standing permission; the latest
  instruction wins.
- Current truth under these rules: **Gate 1A 0/2, Chapter 1 not ready,
  strictly-final = 10**, Q-10/Q-11/Q-14 in_review, Q-12 FAIL 4/16, Q-13
  blocked/NOT RUN, device proof NOT RUN, ETA ~4–8 more cycles (estimate,
  basis doc 06 velocity). The Blazium swap re-proves the toolchain, not the
  game.
