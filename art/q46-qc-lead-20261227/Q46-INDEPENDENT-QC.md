# Q-4 / Q-6 INDEPENDENT QC — verdict (2026-12-27)

Checker: independent QC lead, maker of none of the reviewed sets.
Skills: eclipsia-autonomous-studio, eclipsia_game_dev, game_making_workflow.
Reviewed: `q4-cast-20261227/Q4-CAST-REPORT.md` + 4 contact sheets
(white/marble/dark/field, S-idle, authored WorldH, NEAREST — contact
sheets, NOT in-game screenshots); `q14-save-audio-20261227/02-audio-ui-
candidate-audit.md` + checklist 03. Canon: Art Bible §1/§3/§4/§5/§6/§9,
eclipsia_game_dev invariants (256 PPU, palette semantics, promotion rule).
Live project and maker folders NOT edited. Screenshots to Neonyne: OFF.

## Headline

**Strictly-final stays 10 (HD props). Zero promotions. Nothing in Q-4
or Q-6 enters the Final Assets Space.** Every set below is FAIL for
final promotion today — mostly on evidence that does not exist yet
(playtest/device/listening = NOT RUN, and NOT RUN is never PASS), plus
several hard measured defects. Maker reports are honest: spot-checks
below re-derived their numbers from disk and they hold.

## Independent spot-checks (read-only, this QC)

- Sheet sizes confirmed: Elyra/shards 3072×6144, Nia/Maren/Alba
  3584×6144, enemies/boss/7 FX 4608×6144; only Nia has split parts
  on disk (3072×3072, 3072×3072, 3072×1536). Code grep: only
  `cast_nia` has `Split = true`.
- Android importer cap confirmed in .meta: platform override
  `maxTextureSize: 3072`, `spritePixelsToUnits: 256`. A 6144-tall
  unsplit sheet therefore imports at half size on Android ≈128
  effective PPU. Maker's core defect claim is **correct**.
- S-idle cell (512×768) measured: Elyra bbox 174×352 foot y=639,
  Nia 185×288, Maren 220×368, Alba 188×336, all foot y=639 — foot
  line exact. Binary alpha confirmed (0% semi-transparent pixels).
  Shards cell opaque 0.55% — residency waste claim correct.
  (Magenta % is threshold-definition-sensitive because Elyra's
  intended purple scarf trips naive magenta tests; visually no neon
  magenta fringe on any background. Do not re-litigate despill on a
  naive threshold — define the test against scarf hex ramps.)
- Tomas/Vey 200×324 / 198×324 legacy files confirmed in both
  Presentation and Resources.
- Audio: 123 clips on disk (110 WAV + 13 OGG), registry 123 assets.
  UI: 114 PNG Presentation / 113 Resources / manifest 113;
  Presentation-only file is `west_map_fragment_hd.png`. Ledger stale
  string confirmed verbatim: audio `unit: "clips, 102 wired / 9
  unwired"` vs `owed: "116/123 wired…"`.

## Verdict per set (final promotion)

### Q-4 cast
| Set | Verdict | Why (sub-checks) |
|---|---|---|
| Elyra C hood-off sheet | **FAIL** | Identity S-idle PASS (hood off, white bob, gold halo/ear units, purple scarf-only, red eyes/gems, no blue). Density FAIL: unsplit 6144 > 3072 cap → ~128 PPU on Android, blurriest cast member. Playtest/device NOT RUN. |
| White shards (separate layer) | **FAIL** | Canon separation PASS, white PASS. Unsplit FAIL; 0.5% opaque = worst residency waste. In-engine layering NOT RUN. |
| Nia | **FAIL** (closest) | Split/density PASS — only true-256 cast member. Animation/directions, in-engine, device NOT RUN. |
| Maren, Alba | **FAIL** | Identity/silhouette PASS on contact sheet (staff / lantern readable). Unsplit → 128 effective PPU FAIL. Rest NOT RUN. |
| 6 enemies + BossRemnant | **FAIL + BLOCKED** | Density FAIL (unsplit). Visual consistency BLOCKED: not on any contact sheet in the packet — QC cannot judge what was not shown. Telegraph-shape truth NOT RUN here. |
| 7 enemy/boss FX sheets | **FAIL** | Unsplit; maker reports `CharacterFxFrame` never passes split flag (code grep consistent: no FX split path found). |
| Tomas, Vey | **FAIL** | 128 PPU legacy single-pose beside 256 cast = clearest same-scale failure, visibly coarser clusters + heavier outline on all 4 backgrounds. Marker-only, no interaction/dialogue. |
| Elyra human-look / low-health reveal | **BLOCKED** | Canon/identity gate (Neonyne), not QC's to pass. Correctly not integrated. |

Cast-wide consistency (Art Bible §5): **FAIL today.** Two style
families share the sheet — warm chibi-painterly large-head
(Nia/Maren/Alba/Tomas/Vey) vs Elyra's finer clusters, smaller head
ratio, black/purple. Elyra *should* differ (android protagonist) but
the difference is currently unbounded/undocumented: she is also the
shortest adult (WorldH 1.375 vs Alba 1.45, Maren/Tomas/Vey 1.55) and
dark-on-dark on the dark/field sheets (cloak merges into background;
white bob + halo carry her). Outline language also differs: warm
cast carries a purple-brown selout visible on dark, Elyra near-black.
None of this is a redesign order — it is a *declare the band* order
(see D3). Presents well on white/marble: PASS for all six.

### Q-6 audio / UI
| Set | Verdict | Why |
|---|---|---|
| Audio 116 wired | **FAIL + BLOCKED** | Wiring/LUFS record plausible but proof NOT RUN today: `validate_audio.py` crashes on removed master paths, so 116/123 + LUFS are not re-runnable on the frozen tree. Listening verdict NOT RUN (agents cannot hear). POCO speaker/mix NOT RUN. Sanctuary hum −27.8 / corruption pool −25.3 LUFS audibility risk open. |
| 7 unwired clips | **PASS as exclusion** | Correctly not faked to proxy systems. They are not final assets; each unblocks only with its owner system. |
| Volume UI page | **FAIL** | Exists (good), but UI-family slider, mono, captions/RDR missing vs spec minimum; device proof (thumb target, persistence, master=0) NOT RUN. |
| UI sprites 114 | **FAIL** | Manifest/disk three-way mismatch (114/113/113, verified). Accessibility text-floor validator FAIL (maker-reported). Colour-blind simulation NOT RUN. POCO touch/HUD/safe-area NOT RUN. Palette/filtering direction PASS (navy/gold/white, purple=corruption only, UI screen-space not 256 PPU). |
| Dialogue kit | **BLOCKED** | Validator 14/14 (maker-reported); in-game/device feel NOT RUN. |
| Menu music (Asset Store) | **BLOCKED** | Not integrated, very quiet, licence re-check owed. Correctly excluded from the 123. |

## Ranked defects + exact fix acceptance

**D1 — Density inversion (Q-4, P0).** Protagonist at ~128 effective
PPU on Android while Nia is true 256.
Fix acceptance: Elyra + shards split first (ElyraSprite split-aware,
mirroring `SplitSheetCell`), then Maren/Alba/enemies/boss/FX incl.
FX split-flag bug; every part canvas ≤3072; `Cast256SelfTests`
asserts **every** key incl. Elyra/shards/FX (cell 512×768, PPU 256,
part ≤3072) green on frozen tree; byte-verify split vs source;
Android imported-size evidence per set. Cap stays 3072 (do not raise
to 6144/8192). Residency budget signed off *before* rollout:
resident set ≈103 MiB split, per-encounter cap (≤3 enemy families +
boss XOR, FX only for present families), `DontUnloadUnusedAsset`
audit + unload-on-zone-exit verified; source sheets moved out of
Resources (retained, not deleted — delete is Neonyne gate) so APK
does not double-ship.

**D2 — Tomas/Vey legacy tier (Q-4, P0 for any scene containing them).**
Fix acceptance: re-authored 256 sheets (identity sheet first, keep
silhouette anchors — Tomas cap/green tunic/scoop, Vey navy cloak/red
cross — never upscale), split from birth, interaction + Ch.1 bark
dialogue per maker §6 (no story flags from Millow, no canon reveals),
self-tests gain `cast_tomas/cast_vey`, then §5 rubric + Millow
walk-test. Until then they must be labelled legacy/marker-only
wherever shown; no cast set containing them can pass consistency.

**D3 — Undeclared cast band (Q-4, P1).** Elyra scale/head-ratio/
cluster-size/outline exception is accidental-looking, not declared.
Fix acceptance: identity-sheet addendum declaring per-character
WorldH, head-height ratio band (Elyra exception bounded in numbers),
outline weight/colour, light direction; integrator+QC decision
recorded on Elyra WorldH 1.375 vs ~1.45 (identity-adjacent — if it
changes her read, it is a Neonyne-visible change, not silent);
dark/field readability check at phone size with rim/value lift if
needed (never blue, purple stays scarf-only). Re-shoot contact
sheets on white/marble/dark/field at authored WorldH after D1/D2 —
current sheets mix true-256 and legacy and cannot be the final
consistency evidence.

**D4 — Missing evidence classes (Q-4, P1).** Packet shows S-idle
only: no E/N/W, no walk/idle animation, no enemies/boss/FX, no
portraits, no in-engine captures.
Fix acceptance: cardinal turnaround + walk cols contact evidence,
silhouette-black test at phone size, back-view-no-face, foot-slide
≤8px, direction-row match; real Unity captures (sorting vs
props/doorways, foot-box collision, no clipping) at phone
resolution; POCO proof at Gate 1A-Production. Each row PASS/FAIL/
NOT RUN — any NOT RUN keeps the set candidate.

**D5 — Audio proof not re-runnable (Q-6, P0).** Validator crash +
stale ledger string.
Fix acceptance: `validate_audio.py` paths fixed to Resources copies
(or masters restored by integrator decision), `--lufs` green on
frozen tree with output attached; ledger unit corrected to
116 wired / 7 unwired in same pass; known SPEC deviations (Dual
Blades step-in, boss banner cloth, boss-arena music variant) either
filled or explicitly cut in spec — not carried silently.

**D6 — UI three-way mismatch + accessibility (Q-6, P1).**
Fix acceptance: 114/113/113 reconciled in one integrator pass
(`west_map_fragment_hd.png` shipped-or-stray decided,
`font_atlas…` in manifest, `app_icon_1024` row points at real path
or dropped; docs move 113→114 after); text-floor validator green;
colour-blind + grayscale simulation run and reviewed (state never
colour-alone); chaos-frame clutter check.

**D7 — Device/listening leg (Q-4+Q-6, gate).** Checklist 03 is
adequate as written. Fix acceptance: one frozen-build POCO session,
build/commit/tester recorded, every row PASS/FAIL/NOT RUN, Neonyne
listening verdict per audio set, volume-page + HUD touch/safe-area/
left-handed/text-scale rows included. Only a fully-PASS relevant
subset + D1–D6 closed lets QC promote a set and move the final
count off 10.

## What is genuinely good (keep)
Maker honesty and labelling (candidate everywhere, NOT RUN declared,
unwired clips not faked, FINAL→candidate manifest correction);
foot-line exactness; binary alpha; Elyra identity fidelity on
S-idle; Nia split pilot as the template; benchmark lessons (protect
white bob + gold halo as the phone-size anchor) are sound.

## NOT RUN by this QC
Unity compile/self-tests, Android import on device, in-engine
playtest, POCO anything, listening, colour-blind simulation,
animation/direction review (not in packet), enemy/boss/FX visual
review (not in packet). This QC is a paper + contact-sheet + disk
audit; it promotes nothing.
