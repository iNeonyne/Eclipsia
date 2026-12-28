# Studio board update pack — Blazium swap (parent applies; 2026-12-27)

Apply to: Studio Live board (`eclipsia-studio-live`) + any queue/status
surface still saying Unity or Godot. Do not publish/send anything
from this pack. Supersedes `your_files/godot-swap/board-update.md`
(same-day Godot pack, now history).

## Replace / retire (exact wording to remove)

- Engine "Unity" / "Unity + C#" / "Godot 4.8" / "Godot + GDScript" →
  **Blazium Engine 0.9.149 + GDScript** (canon §34, Neonyne 2026-12-27)
- "Unity licence blocker / licence expired / reactivate licence" → **RETIRED**
  (Blazium is MIT; no account, no licence, no royalty, no Hub sign-in,
  no Asset Store session)
- "Unity Hub GUI sign-in step", "Asset Store downloads pending" → **RETIRED**
- Unity/Godot APK build queue items → **RETIRED**, replaced by Blazium
  export below (matching Blazium templates only — never Godot templates)
- Godot-era verified lines (import OK / AUTOTEST PASS / debug APK +
  SHA) → **HISTORY ONLY** — proof re-earned in Blazium, NOT inherited;
  do not copy them as current status
- Package `com.neonyne.ruinlight` / `com.neonyne.ruinlightdemo` → **`com.eclipsia.game`**
- Project path `~/workspace/Eclipsia` (Unity) → **`~/workspace/Eclipsia-Godot`**
  (legacy folder name; `project.godot` opens unchanged in Blazium,
  `project.blazium` conversion is a toolchain step)

## New board status lines (copy verbatim)

- **Engine:** Blazium Engine 0.9.149 + GDScript (MIT Godot fork, Godot 4.8 line, latest stable 2026-12-26; canon §34) — supersedes same-day Godot 4.8 (§33, history) and Unity; Unity licence blocker retired; no account/royalty.
- **Project:** `~/workspace/Eclipsia-Godot` (legacy folder name) · package `com.eclipsia.game` · landscape 1280×720, 120 FPS cap, 60 Hz physics.
- **Pipeline:** agents-only, `--headless` import/autotest/run/export once the toolchain ticket installs Blazium + matching Blazium templates and repoints `tools/run_headless.sh`; no manual editor steps. Docs: `docs/PIPELINE.md`, `docs/BLAZIUM-STRENGTHS.md`.
- **Proof state:** Blazium import/autotest/export **NOT RUN** (engine not yet installed; docs ticket downloaded nothing). Godot-era import/autotest 17/17/debug-APK evidence is history only.
- **APK state:** no Blazium APK exists. The Godot-era debug APK at `~/workspace/your_files/eclipsia-godot/Eclipsia-Godot-debug.apk` was **not sent, not published, not installed** and is not current-engine evidence. Device proof on POCO X6 Pro = NOT RUN (needs Neonyne go to send/install).
- **Templates:** matching Blazium 0.9.149 export templates required; **never Godot templates**. Godot 4.8 templates on disk are retired/history.
- **Gate state:** Gate 1A **0/2**, Chapter 1 **not ready** — unchanged by the swap; NOT RUN ≠ PASS, headless PASS ≠ device PASS.

## Queue wording for every role

- Queue Blazium work only: GDScript scenes/scripts, `--headless`
  proof, Blazium export with matching Blazium templates. Never queue
  Unity/Godot builds, licence fixes, Hub steps, or Asset Store downloads.
- Proof standard unchanged: makers never self-QC, independent QC promotes,
  NOT RUN ≠ PASS, headless PASS ≠ device PASS, proof re-earned not inherited.
- Gates unchanged: publish/send APK, spend, destructive delete,
  canon/identity changes need Neonyne's explicit go.
- Chapter 1 status unchanged by the swap itself: not done/shippable until
  independent QC + playtest + device proof say so.
