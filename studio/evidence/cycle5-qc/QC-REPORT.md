# Eclipsia Cycle 5 — INDEPENDENT QC (2026-12-30)

QC made none of this work. Candidates only. **Chapter 1 NOT READY,
Gate 1A 0/18, strictly-final art 0, nothing 100% done** — no lane
evidence proves otherwise. No publish/spend/delete; no maker work fixed.
Sendable = QC ≥90 AND no FAIL rows.

## Verdict summary

| Lane | Score /100 | Sendable | Verdict |
|---|---|---|---|
| 1 Combat | 0 | NO | **BLOCKED / FAIL** — no implementation |
| 2 Music/SFX | 84 | NO | **PASS technical, NOT RUN listening/integration** |
| 3 VFX/UI | 68 | NO | **FAIL visual proof, NOT RUN independent engine tests/device** |
| 4 Art/Map/Docs | 74 | NO | **Mixed PASS pipeline/docs, FAIL scale tier unresolved** |
| 5 Progression | 90 | YES (candidate decision doc only) | **PASS validator+tests independently run** |

Execution note: GDScript/Blazium repo code was **NOT RUN** by QC —
Lane 1 is blocked on a system execution-risk check needing the user's
go-ahead to process the repo, so engine tests/captures are maker-claimed
only and were checked by plain-text + image inspection. The Lane 5
pure-stdlib Python validator/tests were inspected first (no
network/subprocess/file-write) and then run independently. Audio was
checked with ffprobe/sha256 (read-only). Images viewed at 1280×720.

9-element style QC (visual lanes): silhouette, palette, outline,
pixel density, scale, shading/light, detail density, game-size
readability, lock consistency (Cainos / one blade / RED-only).

---

## Lane 1 — Combat: 0/100, BLOCKED/FAIL, not sendable
- No implementation exists to review. Execution-risk block stands;
  user go-ahead needed before any agent processes repo code for combat.
- Consequence: one-blade feel, RED telegraphs, hitstop, Dawnbrand Arc
  numbers (Lane 5), blade SFX sync (Lane 2), VFX hit timing (Lane 3)
  all remain unproven in-game. This is the cycle's biggest blocker —
  three other lanes hang off combat feel that does not exist yet.

## Lane 2 — Music/SFX: 84/100, not sendable (listening owed)
Independently verified PASS:
- ffprobe: all WAV 44.1 kHz 16-bit; music/ambience stereo, 6 blade
  SFX mono; durations match report exactly (town/corruption/stems
  26.6667 s = 8 bars @72 BPM, beds 30/37 s, solo 9 s, SFX 0.45–0.70 s).
- OGG durations match WAV (0.0 ms diff, all six). sha256 manifest:
  all files OK.
- Report internal consistency: LUFS/TP/seam/stem-sum (2 LSB) figures
  match `verify_output.txt`; locks respected (shards on attack only,
  no idle crystal loop, combo ring D6→F#6→A6, own synthesis licence
  record complete, no samples/Suno).
- Waveform overview: no clipping, sensible envelopes, crossfade demo
  shape matches description.
Defects / NOT RUN:
- **Listening NOT RUN** — musical quality, balance, timbre are
  meter-judged only; QC also cannot hear it. Score capped for this.
- Town spectrum dark (1.3% energy >2 kHz, maker-admitted): dullness
  risk against bright Cainos art.
- Synth instruments are approximations; LMMS re-render path exists
  (MIDI) but no `.mmp`.
- Not integrated; in-engine OGG loop, phone speaker, contact-frame
  SFX sync NOT RUN.
User decision owed: listening verdict (leitmotif, town warmth vs
dull, corruption dread, blade ring) — audition pack is ready for
that, but it is not ≥90 sendable-as-done.

## Lane 3 — VFX/UI: 68/100, not sendable
Code inspection PASS: pooled caps in code (220 particles, 6 flashes,
8 spark pairs, 4 pools, rain ≤110, weather off by default, reduced-
flash flag), corruption violet/no red, HUD ≥52px prompt, scale clamp
0.75–1.15, ghost bar, flat parchment/ink. Tests exist (3 tests) and
assert the right clamps/caps — but **independent engine run NOT RUN**
(execution-risk, see above); maker PASS is unconfirmed by QC.
9-element visual (shots 01–03, 1280×720):
- Silhouette FAIL: crystal hit is two tiny white blobs on the actor;
  no slash arc, no blade read. Sparks near-invisible at game size.
- Palette PASS: violet/white crystal, violet corruption, no red
  misuse. (Low-HP bar turns terracotta — red-family; needs a ruling
  vs RED-telegraphs-only lock, or accept as danger-only use.)
- Outline/density FAIL: proof scene is flat vector cones/house/trees,
  not Cainos pixel art — style fit to real town is unproven.
- Scale/readability: HUD PASS (clean, legible, objective chip,
  prompt); VFX FAIL (hit does not read as the game's core verb).
- Detail: corruption pool PASS (dark disc, violet rim, motes read
  well); rain PASS sparing; cloud shadows invisible in shot 02.
- Lock consistency: 12 shard pips in HUD vs A-114 one blade/shards-
  on-attack — unexplained resource; flag for user/integrator.
Defects: shot 03 is not clean (pool + toast carry over, maker-
admitted); HUD duplicates CompactHud (integrator must pick one);
not integrated, device FPS/touch NOT RUN; perf numbers are estimates.
Fix direction for maker (not done by QC): bigger slash-arc hit with
white core, recapture in real Cainos town at game size, clean shot 03.

## Lane 4 — Art/Map/Docs: 74/100, not sendable
Verified PASS:
- Elyra candidates independently measured: game150 80×160 and native
  123×253, both 24 opaque colours, binary alpha {0,255}, zero
  transparent-RGB — pipeline metrics in `pipeline_qc.json` are true.
- SVG fix real: diff shows exactly 2× `&`→`&amp;`; XML parses PASS.
- 9 overrides: all 9 md5 distinct, skill-specific locks present
  (spot-checked particles-vfx + economy).
- Shot 05 (private DO-NOT-COMMIT, correctly outside repo): marker
  unoccluded, Remnant visible. Still shows debug objective/HP text,
  lone gate post, oversized touch buttons, Elyra small vs houses.
- No raw Cainos store art found in repo proofs; shot 05 containment
  correct. BUT provenance gap: shots 02/03 env/Remnant sprites come
  from `your_files/env-town-fix-cycle3` + `char-fix-cycle3` via the
  build script with no licence/provenance record in the lane — the
  "own/generated only" claim is undocumented for those pieces.
9-element visual:
- Elyra variant 3: silhouette/palette/outline PASS at 150px (white
  hair, red eyes, purple cloak, gold halo read; outline-fix works);
  at 48–64px detail collapses (maker-admitted heavy outline).
- Scale FAIL (unresolved, maker-honest): gate 96/stall 80/lamp 64/
  shrine 80/tree 112 all shorter than 150px Elyra. Options A–D
  proofed clearly; B (redraw env at 150-tier) is the only lock-safe
  option and it costs a redraw. **User ruling owed.**
- Map vignette: spine/districts/loops/soft borders legible as a plan;
  houses are flat placeholders, river/ford geography conflicts with
  town scene (west river not continuous; gate/Remnant order differs)
  — **user/director geography ruling owed** before rebuild.
  Walk/collision/Y-sort/integration NOT RUN; BFS claim is data-only
  (JSON inspected, edges/spine consistent).
- Docs PASS. Integration test rerun is maker-claimed (NOT RUN by QC).

## Lane 5 — Progression: 90/100, sendable as candidate decision doc
Independently run PASS:
- `validate_progression.py` → PASS (exit 0).
- `python3 -m unittest` → **20/20 tests OK** (0.008 s). Maker's
  NOT RUN is now superseded by QC run.
- Locks PASS: Ch.1 exactly one blade, no tree, no XP/grind currency,
  filler (+2%, skill-slot tiers) banned by validator and proven
  rejected by tests; idle crystals rejected; later weapons parked
  data rows; economy sinks named, resonance/XP conflicts flagged
  honestly against existing `progression.gd`/`shard_forms.gd`.
Defects / owed (no FAIL rows):
- Not integrated; existing XP/resonance/dual-first code still live —
  integrator must retire/gate it or the slice contradicts the model.
- Dawnbrand Arc numbers (150°, 2 hits, 5 s) are untested feel data;
  combat lane (blocked) owns them.
- User decisions owed: blade+Arc enough or add traversal verb; keep
  name; later weapon list/order/chapters + choice permanence;
  resonance/XP retire vs hidden; authored-only choice cost.

## Blockers & user decisions owed (priority order)
1. **Lane 1 execution-risk go-ahead** — combat cannot start without it;
   Lanes 2/3/5 integration all wait on combat feel.
2. Scale-tier ruling A/B/C/D (Lane 4) — blocks all env art sizing.
3. Gate/Remnant geography order (Lane 4) — blocks town rebuild.
4. Listening verdict (Lane 2) + Elyra look verdict (Lane 4).
5. Progression choices (Lane 5 list above); HUD pick + 12-pips +
   low-HP terracotta rulings (Lane 3).
6. Device/FPS/touch, playtest, in-town integration: NOT RUN everywhere.

Gate 1A remains 0/18. Nothing here is final or 100% done.
