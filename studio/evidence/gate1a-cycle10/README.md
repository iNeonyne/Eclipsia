# Gate 1A proof — cycle 10 (2026-12-28, maker lane)

> **Gate 1A: 0/2. G1A-G 0/11 PASS, G1A-P 0/7 PASS. Chapter 1 NOT READY.**
> No criterion passes or upgrades here. Headless sub-legs are labelled
> as such. Device / playtest / listening / Neonyne verdicts: **NOT RUN**
> (none claimed). No git add/commit/push; `workflows/` untouched; no
> asset edits. **Independent QC owed** — maker ≠ QC; this lane also
> made the one code fix below, so it cannot QC it.
>
> **Lock change applied (Neonyne, 2026-12-28): no-blue rule removed.
> Blue/navy is allowed and is NOT counted as a FAIL anywhere below.**
> Prior navy-purge FAILs (GATE-MAP, gate1a-cycle3, CURRENT) are retired
> as gate blockers; D14 heraldry work stands as shipped art direction,
> not a purge obligation. Roadmap/GATE-MAP/CURRENT text still stating
> "navy is a violation" is stale and owed an integrator update (not
> edited by this lane).

## Tree identity (moving tree — parallel lanes throughout)

HEAD `6dff073a0a612b55d4e4bc957342e6c9b0c0ee6a`; dirty entries
550 → 554 during the run; `git diff HEAD -- game/` sha256
`c197b8a4…` (start, `logs/00-env.txt`) → `81920667…` (end,
`logs/05-env-after.txt`, includes this lane's fix). Blazium
0.9.149.release. **Not a frozen tree** — every number below is
moving-tree evidence; frozen rerun (C2-TRUTH-02) still owed.

## Proof run this cycle

| Proof | Verdict | Evidence |
|---|---|---|
| Ch1 route walk wake→boss→meal→Second Bowl→ch2 | **PASS headless, scripted** 35/35, no-teleport `max_step_m=0.397<0.5`, 0 SCRIPT ERROR. Dialogue/boss programmatic, HP topped; boss combat in-route, fresh-save human, any-order West NOT RUN | `logs/02-route-walk.log` |
| Autowork full suite | **FAIL by 1 assert**: 602 tests / 44,157 passing / **1 failing** / 0 SCRIPT ERROR; 252 ObjectDB exit leaks. Failing: `test_save02_main_death::test_death_refused_no_wipe_surfaced_slot_safe` — live ult_debt 12.0, expected 0.0. Up from cycle-2 520/37,890/0 (more tests, not a regression count) | `logs/03-autowork-full.log` |
| Residency audit | **FAIL**: 11/15 PASS, worst resident **914.23 MiB vs 80 hard / 64 target** (always 907.60 + briarford 4.19 + west_ch1 2.44; all shipped 934.78). Matches d13-apply-cycle9 after-state exactly. Failing legs: worst>hard, worst>target, 36 pages >2048, duplicate waste 48.54 MiB RGBA. Mipmaps-off-2D, no preview/capture shipped, streaming bounds PASS | `logs/01-residency.log` (exit 1) |
| Targeted fix re-runs | **PASS**: `test_save02_main_death` 3 tests/34 asserts, `test_d1_flask_cycle9` 8/148, 0 failing | `logs/04-fix-*.log` |
| APK BUILT (prior cycles, not re-run) | **PASS sub-leg**: debug export + read-back cycle3 (`apk-cycle3/`, 248 MiB), rebuilt smaller cycle9 after D13 excludes (`d13-apply-cycle9/`, 139.2 MiB, local only, not sent). Install/smoke NOT RUN | cited dirs |
| Q-14 corpus slice | **PASS headless sub-leg**: `test_save_corpus.gd` (21 tests, cycle-8 Blazium-native slice) ran inside the full suite; the suite's only failing assert was save02. 44-case corpus-of-record seeding + D4 sanctuary-ID resolution still owed | `logs/03-autowork-full.log` |

## Code fix (game/ only, clearly scoped)

The 1 failing assert was a D1×SAVE-02 semantic collision: D1 flask
work made `clear_ult_debt()` also refill the flask and main stopped
calling it on a refused respawn ("must not refill anything"), but a
refused respawn still wakes in-session at full HP, so ult_debt
survived a full restore (flask ceiling inconsistent with HP).
Fix preserves both intents — debt clears, flask does not refill:

- `game/scripts/systems/recovery.gd`: `clear_ult_debt(refill: bool = true)`;
  refill only when true. Default keeps D1 death-respawn behaviour.
- `game/scripts/main_3d.gd`: `_clear_ult_debt(refill := true)` pass-through;
  refused-respawn branch calls `_clear_ult_debt(false)` + flask-HUD refresh.
  Disk state still untouched on refusal (test asserts byte-identical).

Verified targeted only (above). **Full-suite green is NOT claimed**:
expected 602/44,158/0 must be re-proven by independent QC / frozen
rerun. No other code touched; no asset/`.import`/preset edits.

## G1A-G (greybox, 11) — 0/11 PASS

| ID | Verdict | Why / evidence |
|---|---|---|
| G1 fresh-save playthrough, any-order West | NOT RUN | Route PASS scripted sub-leg (above); human fresh-save, any-order, boss in-route NOT RUN. D1 flask now decided/implemented (d1-flask-cycle9), removing the fairness-decision blocker |
| G2 open-region proof Q-8 | NOT RUN | No border register / cadence heatmap / uncoached probe found |
| G3 collision/camera every prop | NOT RUN | 136 Briarford placements in route/suite logs (headless sub-leg); every-prop-type × camera matrix + device NOT RUN |
| G4 combat scope/telegraphs | NOT RUN | Dual-only scope + ult floor/buffer in suite PASS sub-legs; phone-size telegraph readability NOT RUN |
| G5 save/sanctuary §8 suite | NOT RUN | Save/sanctuary/corpus tests PASS inside suite; §8 acceptance not enumerated 1:1 as a suite |
| G6 truth ladder frozen | **FAIL** | Residency 914.23 vs 80 MiB (11/15); suite 1 failing pre-fix on moving tree; FPS-equivalence NOT RUN; 252 exit leaks. D13 excludes applied cycle9 (−1,150 MiB) — remaining bound is the wired shipping set (cast/enemy atlases 72 MiB ×4 at top), needs streaming/ASTC/page-split path, not more excludes. Blue/navy not a factor |
| G7 APK BUILT + install/smoke | NOT RUN | BUILT sub-leg PASS (cycle3+cycle9, above) — old "FAIL (config, build-tools 36)" is superseded; install/smoke on device NOT RUN, nothing sent |
| G8 touch layout/safe-area/mirror | NOT RUN | dp/safe-area/mirror code PASS headless sub-legs; device touch NOT RUN |
| G9 placeholder inventory + diary | NOT RUN | Neither artefact exists; diary needs fresh human |
| G10 Q-8 West-opening exit | NOT RUN | Same missing register/heatmap/crossings as G2 |
| G11 Q-14 corpus + Q-9 Signature | NOT RUN | Q-14 Blazium slice PASS headless (above; was FAIL stale pins cycle3 — pins now run, seeding/D4 owed); Q-9 drawn=strike + readability unmeasured |

## G1A-P (production, 7) — 0/7 PASS

| Item | Verdict | Why |
|---|---|---|
| 1 placeholder-zero, shipped sets listed | **FAIL** | Strictly-final art 0, all candidate; Elyra pixel master candidate awaiting Neonyne look (elyra-pixel-master-cycle10). **Blue/navy explicitly not counted** (lock change). Cast/enemy now wired/bound in suite logs; per-crystal shards QC PASS logic cycle8, look owed |
| 2 production audio listened | NOT RUN | Registry wired headless; listening is Neonyne/device gate |
| 3 readability one cast family phone-size | NOT RUN | EF9 look pack prepared cycle9 (56 captures), verdict owed; EF1–EF9 NOT RUN |
| 4 device proof §9 | NOT RUN | No device run; residency FAIL headless already |
| 5 Q-9 final/Q-10/11/12/14 device legs | NOT RUN | Q-14 headless slice PASS; device legs + Q-10 decision NOT RUN |
| 6 Q-13 lower-tier or downgrade | BLOCKED | No G99-class device; claim POCO-class-only, itself NOT RUN |
| 7 Neonyne POCO playtest verdict | NOT RUN | Neonyne gate; no build sent |

## Smallest closable criteria (ranked)

None closes on headless work alone except possibly G5/G11; the rest
each retain a human/device leg. Cheapest real progress:

1. **G5** — enumerate §8 bullets 1:1 (S-1…S-n), fill gaps
   (interrupted write, corrupt+backup already partly covered), run on
   frozen tree. Only G-item plausibly closable fully headless.
2. **G11** — Q-9 drawn-vs-strike measurement headless/rendered +
   D4 ruling + corpus seeding; readability leg may still need phone.
3. **G9 inventory half + G2/G10 artefacts** — placeholder inventory,
   Q-8 border register + POI cadence heatmap from current layout
   (C2-PLACE-01). Pure maker work; diary/probe legs wait for device.
4. **G3 matrix enumeration** headless (prop types × approach × camera).
5. **G6** is the critical path but not small: wired-set residency
   914→≤80 MiB needs per-action streaming of cast/enemy atlases
   and/or ASTC + page splits ≤2048 (36 oversize) — asset-adjacent,
   Neonyne approval per change; then freeze + C2-TRUTH-02 + FPS-equiv.
6. **G7/G8/G1/G2-probe/G9-diary** collapse into one device +
   fresh-player session once an APK is installed on POCO (BUILT
   already PASS) — highest gate-items-per-session, needs Neonyne go
   for the exact build; nothing sent by this lane.

## Owed / stale

- Independent QC of this lane's fix + full suite; frozen-tree rerun.
- Integrator: update roadmap/GATE-MAP/CURRENT for (a) blue allowed,
  navy FAILs retired, (b) G7 BUILT PASS superseding config FAIL,
  (c) G11 Q-14 slice PASS, (d) suite 602/44,157/1 + fix, (e) D1/D12/
  D13/D14 decided/applied states.
- NOT RUN unchanged: device/FPS/touch/thermal, listening, playtest,
  Neonyne look/play verdicts, EF1–EF9, FPS-equivalence, renderer draws.
