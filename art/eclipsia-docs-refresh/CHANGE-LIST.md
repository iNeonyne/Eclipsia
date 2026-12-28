# Change list — Space seed 28 vs current sources (2026-12-27)

Method: SHA-256 of each embedded markdown vs its current `sourcePath`
file. Sizes in bytes (seed → current). Full hashes: `manifest.json`.

## Changed — replace verbatim from source (19)

| Slug | Tab | Seed → current | Main stale content replaced |
|---|---|---:|---|
| readme | overview | 11,389 → 12,450 | Elyra production v2 → **C hood-off**; open-world framing → linear-with-branches; hourly upload → OFF |
| agent | overview | 22,926 → 23,599 | Same identity/structure/process corrections |
| master | overview | 78,219 → 79,179 | §29 linear branches, 256 PPU pure-2D, Elyra C |
| gdd-canon | overview | 168,309 → 174,120 | §26 Elyra C hood-off (v3 rejected), §27 crystal forms, §28 story polish, **§29 linear story with branches** |
| lore | lore | 74,763 → 75,263 | Elyra C appearance; Exodus/regions current |
| story | story | 83,560 → 83,969 | Current story bible state |
| story-asset-list | story | 20,782 → 21,204 | Per-chapter asset list current |
| chapter1-dialogue | story | 6,745 → 6,875 | Dialogue v2 (104 lines, validator 14/14) |
| chapter1-dialogue-game-format | story | 11,995 → 14,225 | Game-format/Ink runtime current |
| gameplay | gameplay | 34,990 → 35,559 | Linear spine/branches, crystal forms current |
| west-map | gameplay | 22,292 → 24,831 | Map v2 + verticality (terraces/stairs), Tiled pipeline. ⚠️ Source is in the Unity project and may move during parallel work — re-hash at apply |
| art | art | 29,606 → 29,839 | Doc 04: Elyra C §3, palette, **256 PPU**, strictly-final = 10 HD props |
| technical | technical | 51,041 → 52,093 | Pure-2D pipeline, Tiled, licence fixed, Icon B integrated |
| apps | technical | 4,941 → 5,211 | Apps pipeline: LibreSprite/Tiled/Inkscape/LMMS/Audacity; LDtk cut; Sculta not production |
| roadmap | roadmap | 63,410 → 72,089 | Doc 06 STATE current: Gate 1A not passed, Ch.1 not done, ground overhaul in progress. Mirror `ruinlight-design/roadmap.md` must stay identical |
| decisions-handoff | decisions | 49,267 → 49,819 | Current decisions/open items |
| decisions-needed | decisions | 30,654 → 31,040 | Current open decisions |
| progress | progress | 38,254 → 51,548 | All 2026-12-26 evening + 2026-12-27 entries (max-speed runs, layout/terrain directives, reconciliation) |
| changelog | progress | 38,884 → 50,459 | Same period, changelog form |

## Match — no change needed (6)

`chapter-outlines`, `voice-cards`, `side-quests`, `dialogue-ch1`
(Chapter 1 draft, keeps DRAFT banner), `mechanics-proposal`,
`crystal-forms`.

## Regenerate (1)

- `skills-summary` — generated, not file-backed. Skills changed since
  seed 28 (hourly-upload correction, ground-terrain material in
  `level_design`); regenerate from current `SKILL.md` + `skill.yaml`.

## Stale claims the refresh must kill (present in seed 28 as current)

1. Elyra "production v2" / A3 / porcelain mourner as current identity →
   **C Battlefield Wanderer, hood off/down** (Neonyne approved
   2026-12-26; v3 rejected). Candidate sheet, not final.
2. Seamless/open-world framing → **linear story with branches,
   wide-linear areas** (gdd §29); streaming cells are technical loading
   only.
3. Sculta/3D-to-sprite or 48/128 PPU as production direction →
   **pure 2D pixel art, 256 PPU** new world-space art (512×256 ground
   diamond); 48/128 legacy migration inputs, never blindly upscale.
4. "Unity icon slots empty / icon candidates not integrated" →
   **Icon B crystal-eclipse integrated** in all 18 Android icon slots
   (Neonyne's pick); launcher-mask/device check still owed.
5. "Unity licence dead" → **licence fixed/active** (reactivated
   2026-12-27; recurring expiry possible, verify before builds).
6. Hourly GitHub auto-upload as standing instruction → **OFF**;
   manual big upload only when Neonyne asks, secret-audit first.
7. Any "Chapter 1 done / Gate 1A passed" implication → **not done,
   Gate 1A (Greybox + Production) not passed**; no APK published/sent.
8. Progress screenshots on a cadence → **off unless Neonyne asks**;
   real Unity screenshots only when asked.

Dated log entries containing the old claims stay as history where the
source files keep them — embed verbatim, do not rewrite history.
