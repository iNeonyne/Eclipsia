# Studio Live board update pack — Blazium rework (parent applies; Scope E, 2026-12-27; master-cycle docs audit refresh, same date)

> **Master directive:** canonical process authority is
> `~/workspace/Eclipsia-Godot/docs/MASTER_AGENT_INSTRUCTIONS.md`
> (Neonyne adopted 2026-12-27, canon §35) + header rulings; canon
> `gdd-canon.md` governs story/design (incl. §32 shard law over
> master §7). Priorities Foundation > Core gameplay > World >
> Chapter 1 > Polish; loop Inspect→Research→Design→Prototype→
> Implement→Test→Capture→Review→Improve. Improvement docs
> (`IMPROVEMENT_BACKLOG/LOG`, `RESEARCH_LIBRARY`, `TECHNICAL_DEBT`,
> `KNOWN_ISSUES`) live in `~/workspace/Eclipsia-Godot/docs/`.

Apply to: Studio Live Space (`eclipsia-studio-live`, dashboard-only) and any
queue/status surface still saying Unity or Godot as the production engine.
Do not publish/send anything from this pack. The board is a snapshot of the
roadmap STATE digest (doc 06) — it never becomes a second source of truth,
and it carries no manual spawn/task-status controls.

## Replace / retire (exact wording to remove)

- Engine "Unity" / "Unity + C#" / "Godot 4.8 (GDScript)" as production →
  **Blazium Engine (MIT Godot 4.8-base fork) + GDScript** (Neonyne,
  2026-12-27, superseding Unity and the same-day Godot choice)
- "Unity licence blocker", "Unity Hub sign-in", "Asset Store downloads
  pending" → **RETIRED** (already retired under Godot; stays retired —
  Blazium is free/open-source, no licence, no Hub, no store session)
- Godot export templates / Godot APK as current proof → **HISTORY ONLY**
  (Godot templates do not match a Blazium editor; never cite Godot/Unity
  proof as Blazium gate evidence)
- Queue items for Unity builds, Godot exports, DOTween, Addressables,
  EditMode → **RETIRED**, replaced by the Blazium queues below
- Package `com.neonyne.ruinlight*` → **`com.eclipsia.game`** (unchanged)
- Project path: stays wherever the Blazium port ticket leaves it (was
  `~/workspace/Eclipsia-Godot`); board shows the path the port records,
  detected by `project.blazium` first, then `project.godot`

## Board snapshot content (copy verbatim, fill bracketed fields per cycle)

- **Engine:** Blazium Engine + GDScript (Godot 4.8-base fork) — Unity and
  Godot superseded 2026-12-27. Pinned editor + matching Blazium export
  templates recorded per ticket: **0.9.149 pinned**. Never export with Godot/Redot
  templates or from the known-bad Blazium 0.9.83–0.9.142 Android range.
- **Game:** Eclipsia — open-world dark-fantasy action RPG, pure 2D isometric
  pixel art at 256 PPU visual-density intent (master §2,
  translated into Blazium texture/sprite/camera density), landscape, 120 FPS render / 60 Hz sim target on most
  mobiles (POCO X6 Pro 5G is the current test target only).
- **Chapter / gate:** Chapter 1 (West) in progress, chapter-by-chapter.
  **Gate 1A 0/2 — neither 1A-Greybox nor 1A-Production passed. Chapter 1
  not done, not shippable.** The engine swap changes none of this.
- **Assets:** strictly-final = **10**; everything else candidate until
  independent QC promotes it in the Blazium scene (import/copy alone never
  promotes). Final Assets Space: `ruinlight-final-assets` (final/production
  only — no placeholders, replaced sets, or source/tool files).
- **APK state:** no current APK published or sent. Any Blazium debug APK is
  local-only until Neonyne gives the explicit go to send/install; device
  proof on POCO X6 Pro = **NOT RUN** until then.
- **ETA:** estimate **~4–8 more cycles to Chapter 1 ready** (basis unchanged:
  doc 06 §1/STATE velocity; estimate, not a date or commitment). Board shows
  ETA in minutes + cycles, updated each cycle from actual cycle durations
  and remaining gate evidence.
- **Blocker banner:** only when something truly needs Neonyne (publish/send,
  spend, canon/identity, listening/device verdicts, resume-after-stop;
  verified non-needed material is deleted and reported, canon/unique
  source only if Neonyne names it). Otherwise
  no banner, no per-agent chat spam — one digest per cycle.

## Roster (coordinator + 5 leads, dashboard display)

One Start = 6 full agents; each lead spawns its own maker + independent-QC
subagents on disjoint queues. Board lists every subagent grouped by lead —
maker vs independent QC, ticket, status, task, elapsed; the counter derives
from the roster (a count without the list is not status). Snapshot at cycle
start, mid-cycle only if changed, and in the digest — max 3 per cycle.

| Agent | Queue |
|---|---|
| Coordinator | Q-0/Q-1, integration, gate verdict, digest/ETA/roster |
| Ground/Level lead | Q-2 ground, Q-8 West-opening |
| Combat/VFX lead | Q-3/Q-9 telegraphs, Q-5 VFX, ultimate |
| Cast/Audio/UI lead | Q-4 cast, Q-6 audio/UI |
| Performance/Release/Docs lead | Q-10–Q-14 (below), docs/roadmap |
| Writer lead | side quests, dialogue, canon/story revisions |

## Queues Q-10–Q-14 (Blazium wording of record)

All five carry their prior status over — no pass is inherited from Unity or
Godot; each is re-derived through Blazium import/headless/device evidence.
Sequencing unchanged: Q-8/Q-9 → Q-10–Q-12/Q-14 → Q-1 frozen tree → G1A-G →
fitting → G1A-P. Fix-round cap 3 per item.

- **Q-10 — Blazium import compression** (in_review, NOT locked): per page
  class (hero/cast/enemy/boss/UI/telegraph vs ground/props/soft-VFX),
  Blazium import modes (Lossless vs VRAM Compressed ETC2/ASTC) measured for
  imported size + VRAM, side-by-side at phone size + enlarged, palette/
  edge/alpha damage scored by independent QC. Unity-encoder ASTC numbers
  and any Godot-import figures are history — re-measure through Blazium
  import; adopting compression on pixel pages overturns the uncompressed-
  pixel rule and needs the Neonyne/skill-amendment gate.
- **Q-11 — Residency budget** (in_review; all-resident 149.1 MiB FAIL
  stands as the carried figure): re-derive from Blazium imports — numeric
  budget for textures/render targets/transients, PSS, resident cells —
  enforced by validator; breach = gate FAIL. Device leg NOT RUN.
- **Q-12 — Resource/scene streaming** (FAIL 4/16 stands): region/cell
  scenes + resources via `ResourceLoader.load_threaded_request`/
  `load_threaded_get`, predictive load + hysteresis ring, unload returns
  memory to baseline ± tolerance, resident set inside the Q-11 budget,
  seam proof at dash speed (headless leg first, device leg in G1A-P),
  delta persistence by stable ID through unload/reload/fast travel.
  Addressables bundles/catalogues are history; no remote content unless
  separately approved.
- **Q-13 — Lower-tier device floor** (blocked, NOT RUN): Helio G99-class
  run, or every performance claim stays "POCO-class only; most-mobiles
  BLOCKED (NOT RUN)".
- **Q-14 — Save corpus** (in_review): 44-case corpus of record must run in
  Blazium headless autotest (Autowork), including the D4 sanctuary-ID
  decision (`sanctuary_banner_road` vs decision #13; never alias
  `millow_shrine`). Unity EditMode/Mono and Godot headless legs are history;
  seeding/device legs NOT RUN until run in Blazium.

## Proof ladder (board shows the highest rung actually reached)

STATIC (script parse / `--check-only`, validators) → AUTOTEST (Autowork
headless run, results read) → IMPORTED (`blazium --headless --import`
exit 0, clean log) → RUNTIME (`blazium --headless --quit-after N`, logs
read) → BUILT (export exit 0 + output read back: signature, package,
version) → DEVICE (installed on a real phone, FPS/thermal measured).

- A lower rung never proves a higher one; headless PASS ≠ device PASS.
- Verdicts are only **PASS / FAIL / BLOCKED / NOT RUN** — NOT RUN ≠ PASS,
  and prep/conditional work is never labelled gate evidence.
- Makers never self-QC; independent QC promotes assets and issues gate
  verdicts. Percentages always carry their denominator.
- Internal capture/inspection in the real Blazium renderer is mandatory
  for visual work; progress screenshots to Neonyne OFF unless Neonyne
  asks; when asked, real Blazium captures at the exact revision only —
  never mock/PIL/concept substitutes.

## Queue wording for every role

- Queue Blazium work only: GDScript scenes/scripts, headless truth-ladder
  proof, Blazium export with matching templates. Never queue Unity/Godot
  builds, licence fixes, Hub steps, Asset Store downloads, DOTween, or
  Addressables work.
- Blazium-only/network surface (Blazium Games/store/Hub, crash analytics,
  Steam/Discord modules, JustAMCP/remote_control/ACP and any
  network-accessible editor service) stays off unless a security review
  plus explicit Neonyne authorization enable it (master ruling 6);
  evaluation is allowed, adoption is not. Headless CLI + Autowork is
  the proven route.
- Gates unchanged: explicit Neonyne approval for **every** GitHub
  push/PR/merge/release/APK upload/distribution (no pre-agreed archive
  exception, never force-push), plus publish/send/spend, canon/identity,
  listening/device verdicts and resume-after-stop. Chapter 1 is ready only when independent QC +
  playtest + device proof say so — the board never announces it early.
