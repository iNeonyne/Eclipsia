# QC cycle2 — frozen-tree proof checklist (Eclipsia Ch1, 2h loop)

> **Historical candidate description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Wording below (incl. any skin-hands mention) describes this older candidate, not the current lock.

Independent QC, no fixes (defects → lane owner). Prepared 2026-12-28 while lanes
(ortho9/HD2D/town/UI) were still running — **nothing heavy was run for this prep**:
idle check found 2 lane Blazium captures live, so no duplicate launch.
Playbooks (finder): 58 QC, 27 QA/playtest, 41 asset pipeline, 30 art direction,
40 GDScript testing, 52 rendering/draws; role 11-test-qc. Baseline: `../README.md`
(Gate 1A 0/2, 0/18 PASS; B1 ortho12/landscape, B2 HD2D unwired, B3 Autowork 26 fails
on moving tree, B4 placeholders, B5 Elyra identity). Roadmap: `../../ch1-2h-coordinator/ROADMAP_STATUS.md`.

**Run order at freeze (minute ~100–115):** coordinator declares freeze → confirm no
Blazium process → `./run_cycle2_qc.sh --execute` (sequential, one Blazium at a time) →
inspect captures (§7) → fill verdict table (§8). Dry-run first any time:
`./run_cycle2_qc.sh` = light static preflight + plan only.
Locks judged: **ortho 9, Elyra dialogue portrait v3 (asset/UI art — NOT a portrait
viewport; gameplay viewport stays project phone landscape, currently 1280×720,
unless Neonyne says otherwise), Elyra 256×384 8-dir core (16 stretch),
12 white 2D crystals, no 3D MC, draws ≤150** (design ≤120).

## 0. Freeze / idle gate
- [ ] `pgrep -af BlaziumEditor` empty before start; script refuses (exit 3) otherwise.
- [ ] Freeze manifest written (`logs/<ts>/freeze-manifest.sha256`, scripts/scenes/tests/data
      + project.godot; no .git exists) and **re-hash diff empty** after run, else VOID.
- [ ] Preflight locks PASS: `CAMERA_ORTHO_SIZE=9`, HD2D referenced in
      `main_3d.gd`/`main.tscn`, and **Elyra dialogue portrait v3 asset/UI check**:
      portrait art present (`assets/ui/ui_portrait_elyra.png` and/or
      `assets/ui/portraits/portrait_elyra.png`, sizes + sha256 recorded in summary)
      and referenced by dialogue/HUD UI (`scripts/dialogue.gd` portrait slot `portraits/portrait_%s.png` /
      `ui_portrait_%s.png`, `scripts/hud.gd`/`ui/compact_hud.gd`/`ui/cast_catalog.gd`
      `portraits/portrait_elyra.png`).
      Viewport is **reported only** (project phone landscape, currently 1280×720) —
      H>W is NOT a lock and must never block. If FAIL: B1/B2 still open — heavy
      numbers are diagnostic only (`--collect-anyway`), never quotable as gate evidence.
      Prep-time reading (dry-run 04:44 UTC, tree moving): ortho **9.0 landed**, HD2D
      refs in main **11** (wiring landing). Ruling 2026-12-28: "portrait v3" = Elyra
      dialogue portrait art, not viewport orientation; the old H>W block is removed.
      Preflight proves presence+wiring only — that the art IS v3 / matches Elyra
      identity is judged visually in C5 (§7), not by filename.

## 1. Import
- [ ] `Blazium --headless --path Eclipsia-Godot --import` exit 0, no parse errors,
      HD2D classes registered. Any `SCRIPT ERROR: Parse Error` = FAIL.

## 2. Autowork rerun (truth gate, closes B3 only if green)
- [ ] `Blazium --headless --path . --aw-dir=res://tests/gdscript` (600 s timeout).
- [ ] PASS = `Failing Asserts: 0` **and** no parse errors. Record Tests Run /
      Passing / Failing verbatim; explain count vs baseline 356 tests / 19,092 pass /
      26 fail (drift 296/291/356 must be accounted, not hand-waved).
- [ ] Leaked-instance/RID warnings at exit noted as minor, not PASS-blocking alone.

## 3. Route walk
- [ ] `Blazium --headless --path . -s tools/playthrough_ch1_3d.gd` →
      `PLAYTHROUGH PASS` + `no_teleport_max_step_lt_0.5m PASS` (record max_step_m;
      baseline 0.397 m, 34 beats spawn→shrine→boss→meal→Second Bowl→close).
- [ ] Confirm the walked body is the HD2D Elyra (preflight + capture), not 3D/capsule —
      baseline walk PASS was the wrong body.
- [ ] Limits printed with verdict: persist OFF, dialogue finished programmatically,
      boss death dealt directly, HP topped up ⇒ route proof only, **not** combat-balance,
      reading, or fresh-human playthrough (G1 stays NOT RUN).

## 4. Draws — ortho 9, project viewport (phone landscape)
- [ ] `xvfb-run Blazium --path . --resolution <tree viewport> -s tools/perf_worst_view.gd`
      (real renderer; headless draws=0 ⇒ NOT RUN, never PASS).
- [ ] PASS = renderer **worst ≤150** across spawn/plaza/ford/alba_door at ortho 9
      at the project viewport **with HD2D Elyra + 12 2D crystals + cast billboards in main**;
      121–150 = OVER-DESIGN (target missed, note it); ≤120 = design.
      Baseline for contrast only: worst 135 @ ortho12 landscape, no HD2D cast.
- [ ] Record per-spot draws + plaza decomposition (main/shadow/UI); shadow share named.
- [ ] llvmpipe numbers = submission counts, **never device FPS** (POCO NOT RUN).
      All-resident total (baseline 496) reported separately — not the worst-view verdict.

## 5. Save/load/respawn + 3 forms (in-suite legs)
- [ ] Save/load/respawn: `test_save01_slots`, `test_save02_main_death`, `test_save_game`,
      `test_narrative_objectives_save_slots` green inside §2 (3 slots, death→sanctuary,
      death-without-save restore, refused-death slot safety). Suite red ⇒ FAIL, not NOT RUN.
- [ ] 3 forms: `test_shard_forms` green — pool = 12, Dual/Sword/Scythe × 3 skills,
      ult self-damage floored at 1 HP (never raises HP/resurrects), 200 ms input buffer,
      countable shard layouts/morph separation.
- [ ] Visual leg (§7 captures): each form assembled from 12 separate 2D crystals in-scene;
      3D shard rig not visible alongside. Phone readability / touch = NOT RUN.

## 6. Placeholder scan (main route spawn→ford→shrine→plaza/Alba)
Static scan auto-written to `logs/<ts>/placeholder-scan.txt`; capture sweep (§7) decides.
- [ ] Elyra: no `elyra_hq.glb`/capsule body visible; wired set cells **256×384**
      (640×1024 `elyra_hd2d_8dir` as wired body = FAIL vs lock; lane3_256/ch1 set judged).
- [ ] Enemies: no capsule protos / `Combat3DRemnantDummy` capsules on route; boss phases read.
- [ ] NPCs: no capsule/cone staging, no `Label3D` nameplates on plaza route.
- [ ] Greybox underlay: no leaked labels/prefixes, no checker-diamond ground read,
      no black void in frame, no purple corruption in plaza, no rectangular pools.
- [ ] Scope: Ch2/Ch3–12 spawns/quests not reachable in Ch1 slice (chapter-gated, verified).
- [ ] Any surviving placeholder listed as declared slice limit ⇒ placeholder-zero stays
      FAIL (G9/G1A-P1) until replaced/hidden; do not relabel as final.

## 7. Capture inspection list (real renderer, ortho 9, project phone-landscape viewport, internal only)
Send to Neonyne only on ask. Open every file; a capture not inspected = NOT RUN.
| # | Capture (tool) | Inspect for |
|---|---|---|
| C1 | Town whole + plaza (`capture_town`) | Briarford reads at ortho 9; no void/labels/plaza corruption; roofs don't hide Elyra on main street; ground contact, no flat checker read |
| C2 | HD2D hero/idle/walk/dash (`capture_hd2d_ch1`) | 8-dir facing correct, feet pivot stable, contact shadow, no billboard/paper-plane read, scale vs well/stall/door |
| C3 | HD2D sword/scythe (+dual if present) | 12 white crystals countable + faceted, assemble per form, no 3D shards, telegraph/form read at gameplay size |
| C4 | Elyra identity close (C2/C3 crop) | White bob, red eyes, thin gold halo, ear units read, hood off, **purple scarf/lining only**, black armour dress (no white panel), skin hands at full health |
| C5 | UI + dialogue portrait v3 (`capture_ui_phone` @ project viewport) | HUD not covering play, HP/objective/touch cluster legible, safe area, dialogue advances with **Elyra portrait v3 art shown** (identity: white bob, red eyes, gold halo/ear units, purple scarf/lining only; not placeholder/old art, not stretched/clipped), pause/save slots |
| C6 | Main/title→gameplay (`capture_main`) | Boot→new game clean, first frame = intended spawn framing |
| C7 | Boss/ford combat (from C1–C3 set or lane capture, if present) | Enemy/boss sprites not capsules, telegraphs readable, hit/death feedback visible |
- [ ] Each capture: PASS/FAIL/NOT RUN + one-line defect → lane owner. Identity/look
      verdict remains Neonyne's; QC promotes 0 final.

## 8. Verdict table (fill at freeze; do not pre-fill PASS)
| Item | PASS/FAIL/NOT RUN | Evidence (log/capture path + number) |
|---|---|---|
| Freeze + locks preflight | | |
| Import | | |
| Autowork (tests/asserts) | | |
| Route walk (max_step_m) | | |
| Draws worst @ortho9 project viewport | | |
| Save/load/respawn (in-suite) | | |
| 3 forms + ult floor (in-suite + visual) | | |
| Placeholder zero (route) | | |
| Captures C1–C7 inspected | | |
| Device/touch/FPS/listening/fresh-player/Neonyne | NOT RUN | Neonyne-gated; print beside any promotion |

Gate 1A stays **0/2** unless the 18-criteria table in `../README.md` is re-scored on
this frozen evidence; this harness alone cannot pass device/playtest criteria.
