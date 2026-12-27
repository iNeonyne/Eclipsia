# Eclipsia Chapter 1 — QA + Release + Improver independent audit (2026-12-27 ~02:40 Asia/Damascus / 2026-12-26 23:40 UTC)

Independent audit only. No other team's code/art/level fixed, no APK
built (device proof needs Neonyne's APK go — not given), nothing
published/pushed/deleted/spent. Skills: `game_making_workflow`
(QA/Release/Improver teams, maker ≠ checker, §5 proof annotations,
§8 release gate), `eclipsia_game_dev` (Gate 1A split 1A-Greybox →
1A-Production, candidate ≠ final, 120 FPS/POCO budgets).

**Tree-unfrozen caveat (binding):** tree was quiet for ~2 h at audit
start, then parallel edits resumed mid-gate. `run_gate.py --fast`
stamp `17aff1e3094cc35e` (3,169 files) → after-stamp
`db7056f851b01f97`, **161 files changed during the run** (UI `.meta`
batch, `Resources/Dialogue/chapter1.json.txt`, +141 more).
Result: **RED + UNFROZEN, exit 3 — snapshot only, not gate
evidence** [ran: Tools/run_gate.py --fast]. Per
`GATE1A-FROZEN-TRUTH-GATE.md`, exit 3 = discard as evidence,
re-freeze, rerun full gate (never `--fast`) for any verdict.

## Verdict: Gate 1A FAIL — neither 1A-Greybox nor 1A-Production passed

Benchmark re-confirmed [ran: Tools/validate_benchmark.py]:
**27 PASS / 10 WARN / 4 FAIL** — (1) cast/enemies/boss 8-dir sheets,
(2) Elyra/cast final grading, (3) VFX final grading ×4 sets,
(4) Gate 1A/POCO proof. Strictly-final remains **10 HD props**;
everything else candidate/missing (ledger
`ASSET-STATUS-LEDGER-CH1.md`). A skipped/unfrozen check is not a
pass (doc 06).

Gate snapshot detail (unfrozen, do not quote as frozen evidence):
validators `--all` exit 1, 85 PASS / 2 FAIL / 1 GAP — FAILs were
`validate_no_placeholders.py` + `validate_ch1_art256.py` during the
mid-run edit batch; re-running `validate_no_placeholders.py` alone
minutes later = **PASS** [ran], i.e. at least one FAIL was transient
tree motion, not necessarily a defect. Negative tests PASS.
Self-tests skipped (`--fast`); prior round 26/27
(`VisualKeySelfTests` regression) still not re-proven green on a
frozen tree. Audio wiring moved again: 116/123 clips wired in gate
output (ledger says 102/111) — ledger is stale, refresh at freeze.

## Ranked blockers

1. **POCO device proof absent** [unproven: no APK go]. No install,
   touch verdict, 15–20 min thermal soak, sustained 120 FPS render /
   60 Hz sim, audio speaker/headphone mix, or Neonyne playtest.
   Blocks 1A-Production outright; headless/editor numbers never
   substitute.
2. **Texture memory FAIL, worsening** [ran:
   Tools/qa_perf_accessibility_audit.py → 9 PASS / 10 WARN / 1 FAIL].
   `Assets/Resources`: 468 PNGs, 582 Mpx = **2,222 MiB RGBA32 if all
   resident** (was 1,790 MiB / 464 PNGs last QA round); 30 textures
   >2,048px atlas budget, 21 >4,096px; five 4,608×6,144 sheets at
   **108 MiB each** resident; Elyra body+shards 256 sheets 144 MiB.
   Trim/pack/ASTC decision unmade — must land before
   1A-Production, and it makes the eventual soak result genuinely
   uncertain. Draw-call cap 120 still has no headless counter;
   streaming residency cap enforcement unproven (QC-05).
3. **Final grading FAILs**: Elyra/cast (48/109 frames, density gap,
   cast256 sheets landed but unregistered/un-QC'd last ledger;
   benchmark directional scan still blind to cast256 — grep
   `cast256` in `validate_benchmark.py` = 0 [ran]), VFX all 4 sets
   FAIL-final (re-QC + in-engine telegraph measurement owed).
   Presence on disk ≠ pass.
4. **No frozen-tree green gate**: naming/placeholder/art256 reds
   keep rotating with parallel edits; full gate + mutation
   spot-checks + stamp-scope extension (Docs/Maps/ArtSource256
   blind spots) still owed per `GATE1A-FROZEN-TRUTH-GATE.md`.
5. **No in-engine PlayMode / uncoached playtest**: EditMode/PlayMode
   compile-checked only; QC-01…QC-05/QC-07/QC-08 level findings and
   blind-playtest diary still open.
6. **Release identity** (below): debug signing only, icon slots
   empty, package id unconfirmed — all Neonyne gates, none taken
   here.
7. **Accessibility residual** (below): colour-blind simulation
   evidence absent; device thumb-reach/readability unproven.

## Accessibility (static audit [ran: qa_perf_accessibility_audit.py])

- **Text: now PASS** (was FAIL ×4 last round). Dialogue body
  15.4dp, hint 14.0dp, HUD label 14.5dp, HUD small/bar 14.0dp at
  default scale; `TextScale` setting wired (0.85–1.5×, persisted,
  pause-menu cycle) [seen: Assets/Presentation/TextScale.cs].
  Credit to UI/integrator team; QA did not fix this.
- **Touch PASS (static)**: smallest action button 65dp, Attack
  83dp vs 48dp floor. Thumb reach/arc = device verdict, owed.
- **Telegraph PASS (static)**: boss windups 0.85–1.15 s,
  Circle/Cone geometry + outline/pattern/alpha-floor non-colour
  channels. In-engine readability at phone size unproven; VFX
  FAIL-final.
- **WARN colour-only**: red telegraph / purple corruption / white
  crystal have shape/outline redundancy, shake slider, reduce-flash
  and left-handed HUD wired — but **no colour-blind simulation
  evidence**; element/form icon silhouette distinctness unverified.

## Release readiness checklist (prepare-only; verified this audit)

- [ ] Neonyne explicit go per channel+version (publish/APK) — not given
- [ ] Gate 1A passed + Ch.1 scope frozen — **FAIL, see verdict**
- [ ] Package id confirmed final — `com.eclipsia.game` in
      ProjectSettings [ran: grep], **needs Neonyne confirm**;
      changing later breaks updates
- [ ] Release keystore + backup + Secure Vault passwords —
      `androidUseCustomKeystore: 0`, no `.keystore`/`.jks` on disk
      [ran]; debug key only, not shippable. **Neonyne gate**
- [ ] App icon/splash — `m_BuildTargetIcons: []` [ran]; 3 candidates
      exist (`your_files/eclipsia-icon/`), **Neonyne pick owed**,
      slots empty today
- [ ] Version bump — still bundleVersion 0.1.0 / versionCode 1 [ran]
- [ ] IL2CPP pinned explicitly (implicit today), ARM64
      (`AndroidTargetArchitectures: 2`), minSdk 26 / targetSdk 36
- [ ] Debug Console removed/disabled for release — still in
      `Packages/manifest.json` (`com.yasirkula.ingamedebugconsole`)
      [ran]; removal + re-prove packaging owed (owner: release/code)
- [ ] Fresh packaging proof on frozen tree — only stale
      `Builds/ticketc-proof` APK + failed `ch1-20261226-1442`
      attempt on disk [ran: ls Builds/]; **do not build without go**
- [ ] POCO verdict (install/FPS/thermal/touch/audio) — absent
- [ ] Credits/privacy/changelog/age-rating artefacts — drafted in
      `RELEASE-PLAN-CH1.md`, not final; privacy surface clean by
      construction last check (no analytics/ads/permissions creep)
- [ ] gitleaks clean on exact release tree — re-run at freeze;
      GitHub ≠ live tree (hourly sync stopped, staging dirty)
- [ ] Save-acceptance suite on release candidate build (headless
      PASS piece-wise; on-build owed)
- [ ] Updater two-version test — N/A unless updater enters scope

## Improver — top 3 proposals (evidence-ranked, none implemented here)

1. **Texture residency budget gate + compression decision ticket**
   (QA-owned gate, art/code own the fix). Evidence: FAIL worsened
   1,790 → 2,222 MiB in one day while 256-PPU sheets landed;
   108 MiB single sheets. Proposal: audit script becomes a gate
   with a per-family resident budget (e.g. no single texture
   >16 MiB resident, total Resources ceiling), FAILing new sheets
   at intake; decision ticket compares trim/pack vs ASTC 6×6
   (~108 → ~12 MiB/sheet) on pixel-art quality at phone size
   before more 256 batches land. Cheapest now, most expensive
   after cast/VFX final.
2. **Close gate blind spots: cast256 scan + stamp scope + ledger
   drift validator** (QA-owned). Evidence: benchmark cannot see
   cast256 (grep = 0), stamp excludes Docs/Maps/ArtSource256 that
   the benchmark reads, ledger already stale (audio 102/111 vs
   116/123; `validate_asset_ledger.py` proposed last round still
   absent [ran: ls]). Proposal: extend directional scan to
   registered cast256 paths (presence still ≠ QC pass), extend
   stamp scope, ship ledger-vs-disk drift FAIL. Prevents quoting
   green that the tree has already outrun — exactly what happened
   mid-gate today (161 files).
3. **Release preflight script, no build** (release-owned).
   Evidence: `release_preflight.py` proposed last round still
   absent [ran: ls]; today's manual grep found the same 5–6 reds
   in seconds (keystore off, icon empty, debug console present,
   version 0.1.0/1, package unconfirmed flag, IL2CPP unpinned).
   Proposal: one read-only script asserting those + gitleaks +
   placeholder-inventory-zero, run at every freeze so packaging
   surprises surface before a build cycle, not during one.
   Colour-blind simulation capture set rides as the accessibility
   follow-up ticket (WARN above), not a 4th proposal.

## Next tickets (owners, acceptance)

Freeze window (coordinator) → full `run_gate.py` + mutation checks
→ ledger refresh; texture decision (art/code+QA gate); cast256
register/integrate/QC + VFX re-QC (art/VFX, independent QC);
VisualKey regression re-proof frozen (level/visual); in-engine
PlayMode + uncoached playtest (QA/playtester); colour-blind sim
(UI/QA); release preflight + debug-console removal (release/code).
Neonyne gates, prepared not taken: icon pick, package-id confirm,
keystore creation/backup, APK/publish go.
