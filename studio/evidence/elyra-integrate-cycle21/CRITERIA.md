# Elyra cycle21 — independent pass criteria (validator / artist / integrated)

Three separate gates. No gate substitutes for another; a PASS in one
never upgrades another. Apply (`integrate_elyra_cycle21.py --apply`)
refuses until all three are PASS **and** Neonyne's asset-adoption go
is given. Per `AGENTS.md` there is **no independent art-QC gate**:
"artist" below = maker conformance checks + Neonyne look/identity
verdict. Code integration gets independent QC (maker ≠ QC).

## 1. Validator gate (machine conformance) — owner: validator lane / QC

PASS requires ALL, run against the finished cycle21 tree (not proxy):

- [ ] `game/tools/sprite_validator.py --tier elyra --master
      --elyra-final --palette <cycle21 palette> <state>/*/*_512x768.png`
      → VERDICT PASS for every state present (idle/walk/attack/hurt
      minimum; any added state likewise).
- [ ] Same without `--master/--elyra-final` on `*_256x384.png` cells
      → VERDICT PASS every state. WARNs itemised with waiver or fix
      (known cycle20 WARN class: idle f3==f1 duplicate ping-pong).
- [ ] `integrate_elyra_cycle21.py --candidate ../elyra-cycle21`
      dry-run: 0 FAIL (8 dirs/state, uniform contiguous frames,
      256×384 cell + 512×768 master per frame, feet bbox bottom in 368±4 band,
      5 layers/frame, layer recomposite == composite exact at master, weapon
      layer empty outside attack, core empty front/side, dir-half
      page ≤2048 both dims).
- [ ] Palette file has exactly 128 colours; 0 off-palette px,
      0 semi-alpha px in candidate's own checks.json (or equivalent).
- [ ] No idle floating crystals/detached components (D24); blue spine
      back-only, no chest core, no ear units (D22/D16 machine subset).

Status at prep time: **NOT RUN** for cycle21 (tree still building when
this lane ran; cycle20 proxy validator logs PASS in
`../elyra-cycle20/validator-*.txt` and do not transfer).

## 2. Artist gate (look/identity) — owner: artist maker + Neonyne

PASS requires ALL:

- [ ] Maker conformance: previews for every state×8dir (dark bg),
      attack/hurt sequences, layers sheet, before/after vs cycle20;
      honest limits stated (derived diagonals? transform-derived
      motion? procedural attack/hurt poses? heuristic layer split?).
- [ ] Identity locks visible: hood-off, variant-C fighting outfit,
      black cloth gloves gold trim, white crystals never purple,
      purple scarf+lining, blue spine back only, halo H0 full ring,
      dual pure-crystal daggers combat-only (D15/D22/D24/D26).
- [ ] **Neonyne look/identity verdict: PASS** (explicit). Until then
      candidate only, strictly-final art = 0, no integration.
- [ ] Decisions recorded (not silently made by integrator):
      D24 idle-crystals vs runtime 12 per-crystal nodes; baked attack
      daggers vs 12-crystal assembly (double weapon?); baked H0 halo
      vs future H0–H4 overlay (double-draw); walk/attack/hurt fps
      (duration changes at kept fps: see dry-run-report.md).

Status at prep time: **NOT RUN** (verdict owed).

## 3. Integrated gate (in-engine, after apply) — owner: integrator + independent QC

PASS requires ALL, on the applied tree (none run in this prep lane):

- [ ] Staged set copied per REPLACE-LIST.md; engine re-import
      regenerates `.import`/`.ctex` for replaced pages (no hand-forged
      uid); import log clean.
- [ ] Code/data edits applied + independently QC'd: controller
      ACTION_SPEC frame counts, planner ELYRA_ACTION_RGBA_MIB (+ cap/S2
      decision), shard_metadata FRAMES_PER_ACTION +
      elyra_shard_forms.json poses for new frame counts, elyra_ch1
      manifest/spec-mirror .tres, test pins (138/246 MiB, 75.0148 MiB,
      376 entries) updated to measured new values.
- [ ] Headless targeted tests PASS: test_elyra_residency_cycle3,
      test_cast8_05_per_crystal_shards, test_hd2d_character_cycle2,
      test_residency_adopt_cycle18, test_cast_residency_cycle12/14,
      residency audit (`game/tools/residency_audit.py`) hard checks.
- [ ] In-engine capture: idle/walk/attack/hurt × 8 dirs in town,
      feet pivot/no pop on action switches, per-crystal poses track
      new frame counts, streamed attack loads/releases, resident
      page/MiB counts match planner arithmetic.
- [ ] Mixed-look states explicitly accepted or replaced: run/dash/
      talk/kneel/death/ultimate/attack_sword/attack_scythe stay on
      current art unless cycle21 adds them (sword/scythe alias dual).
- [ ] Device/playtest/listening: separate verdicts, **NOT RUN**
      unless actually run; no APK/publish without explicit approval.

Status at prep time: **NOT RUN** (no game/ edits made by this lane).

## 4. Remap gate (QC; detail REMAP.md)

- [ ] Frame-count remap option A/B/C + per-action fps recorded;
      dropped frames (B/C) artist-approved.
- [ ] Death option recorded: keep runtime 8dir×4 (121 §3 waiver/
      sync owed) or s-only+fade remap (controller dir-force + fade
      + planner/shard/validator changes). Unremapped s-only death
      = integrated FAIL.
- [ ] Capture death from ≥4 facing sectors at integrated gate.

## Apply sequence (when 1+2 PASS and asset go given)

1. Re-run dry-run against finished cycle21; regenerate REPLACE-LIST.
2. `--stage staged` → pixel-verify PASS.
3. `--apply --stage staged --look-verdict-pass --asset-go
   --criteria-file criteria.json` (all three PASS) copies staged set.
4. Integrator applies code/data edits; independent QC; gate 3 above.
5. Rollback = restore replaced pages/.tres from pre-apply hashes
   (recorded in dry-run-report.json `current_pages`) + revert code
   edits; flag-off legacy whole-page path also requires the whole
   atlas pages, which the staged set replaces in step.
