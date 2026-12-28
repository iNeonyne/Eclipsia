# Artist re-review cycle19 — Elyra merge18 + Millow/Ford + cast fix

Date: 2026-12-28. Scope: read-only review of cycle18 evidence; only writes are
this folder (`studio/evidence/artist-cycle19/`, report + validator logs).
No integration, no git/commit/push, no `game/`/`art/`/`workflows/` writes.
Per AGENTS.md there is **no independent art-QC gate**: this is an artist
re-review (conformance + craft notes); **Neonyne look/identity verdict is
owed and NOT RUN**, and strictly-final art remains **0** — nothing below is
"final", however clean its validator result.

Previews actually viewed: Elyra `preview_merge_before_after_dark`,
`preview_candidates_8dir_dark`, `preview_spine_detail_3x`,
`preview_layers_checkerboard`, `preview_halo_damage`,
`preview_portraits_before_after`, `preview_underpaint_offset`;
Millow/Ford `candidate/contact_sheet`; cast-fix `candidate/contact_sheet`.
Validator re-run independently this cycle (logs in `logs/`).

## Verdict table

| set | candidate | final | validator (re-run) | look |
|---|---|---|---|---|
| Elyra merge18 static (front/back/side master+cell+layers) | **PASS** | FAIL (not final) | PASS, 0 WARN | NOT RUN |
| Elyra merge18 idle/walk candidates | **PASS as palette propagation only** | FAIL | PASS w/ inherited WARNs (maker log) | NOT RUN |
| Elyra merge18 portraits | **PASS** | FAIL (not final) | n/a (not sprite tier) | NOT RUN |
| Millow repairer idle/talk 8-dir | **CONDITIONAL PASS** (s/se/sw/e/w) | FAIL | **FAIL** (80 files) | NOT RUN |
| Ford trader idle/talk 8-dir | **CONDITIONAL PASS** (s/se/sw/e/w) | FAIL | **FAIL** (80 files) | NOT RUN |
| Cast fix enemies attack/hurt/death 8-dir ×4 | **PASS** | FAIL (not final) | **PASS full batch, all 4 sets** | NOT RUN |

## 1. Elyra merge cycle18

What reads well on the dark previews:

- The merge actually merges: crimson eyes now read at cell scale front and
  side (no magenta residue visible), purple scarf is deep violet and no
  longer fights the gold halo/trim, black dress separates from the dark bg
  via the cool rim without a sticker outline, leg gold is bronze/thinner and
  stops shouting. Front/back/side are one character, one palette.
- Spine: faceted orbs are a clear win over the rejected cyan bar — discrete
  blue orbs with gaps, gold prongs, back-only (front/side core empty).
  At 3× they are regular/mechanical (identical sparkle placement, perfect
  ovals) vs the softer painted layers16 orbs, but at cell scale that
  regularity reads as "android hardware", which suits her. Artist call:
  keep, optionally break sparkle symmetry on 2–3 orbs.
- Scarf shortening (static): front tail to ~hip, back tail no longer to the
  calves, side white tip gone. Silhouette is tidier in all three views.
- Layers/underpaint: checkerboard + offset preview show no transparent
  holes; skirt/scarf fragments are clean, halo H0–H3 damage progression is
  legible front and back.
- Portraits: grade is subtle (eyes were already red; purple slightly cooler)
  — expressions untouched, no posterization. Subtle is correct here.

Defects / fixes, priority order:

1. **P0 — static vs anim scarf mismatch.** Idle/walk candidates got palette
   only: their scarf tails still run to knee/calf (see 8-dir preview, idle
   A s/n, walk S/N) while static ends at hip/mid-thigh. If Neonyne approves
   the shortened scarf, per-frame shortening + rim + leg-gold thinning must
   be propagated before any adoption; until then the set is two looks.
2. **P0 — feet/height unification still owed** (cycle17 blocker 3): idle/walk
   bbox bottom 374–378 vs static 368, body height 365–367 vs 300–364 band.
   Visible as Elyra standing ~8px lower in anim than in static.
3. **P1 — diagonal squash.** se/sw/ne/nw idle+walk are narrow derived reads
   (figure ~60% width, scarf compressed); acceptable candidate derivation,
   not final-quality 8-dir. Same family limit as cast sets.
4. **P1 — side body carries a long black streaming shape** (checkerboard,
   side body layer) under the purple scarf layer; offset preview shows it
   reads as a second dark scarf tail. Decide: repaint as dress train/shadow
   with clearer separation, or trim with the scarf.
5. **P2 — halo H4 back** leaves a faint grey smudge ring on the hair
   (front H4 is cleanly gone). Either fully remove or make it deliberate
   ash; currently reads as artifact.
6. **P2 — purple saturation cost**: scarf/skirt lining is now indigo-dark;
   on a bright town bg it may read near-black and lose the purple identity
   accent. Check on light bg before look verdict (previews are dark-only).
7. Core-glow is opaque/binary now: runtime glow needs engine tint/additive;
   flag for integrator, not an art defect.

Validator re-run: static masters `--elyra-final` + palette **PASS (3)**,
cells **PASS (3)**, no WARNs — confirms maker claim. checks.json claims
(exact reconstruction, 0 off-palette, 128 palette, feet 736) consistent
with previews; builder code QC still owed (not this lane).

**Verdict: candidate PASS (static strongest set of the three lanes);
final FAIL** — blockers 1–2 + Neonyne look verdict.

## 2. Millow / Ford cycle18

What reads well: front masters are genuinely authored, detailed, and
distinct from Elyra (no black/purple/white-hair). Millow's apron/tool belt/
wrench/ear device and Ford's pack/scales/pendant read instantly at cell
scale; s/se/sw are presentable today. `idle_s_0` body identical to master.

Defects / fixes, priority order:

1. **P0 — back dirs (ne/n/nw) are flat silhouettes.** Heads/hood are a single
   dark mass with no hair/hood detail; Ford's hood+pack merge into one blob.
   On the contact sheet these read as shadow puppets next to the detailed
   fronts — the weakest art in this review. Needs authored back detail
   (hair strands/hood folds, pack straps/bedroll separation), not just
   back-grading. This alone blocks final.
2. **P0 — validator FAIL both, confirmed re-run** (80 files each): semi-
   transparent share >5% on 80/80 (inherited master fringe) + talk batch
   extra dirs {e,n,ne,nw,w} ×6 (subset-rule tension, same as landed sets).
   Fix path: hard-alpha clean of masters (cast-fix `clean()` method is the
   proven recipe) then rebuild; talk-subset is a contract decision upstream,
   not art. Also bbox bottom 378 WARN (dither shadow below feet 368) —
   the dither reads as barcode stripes under back-view feet; replace with
   engine shadow or hard ellipse at 368.
3. **P1 — scale inversion:** Millow figure 325px (spec 1.70 m) stands taller
   than Ford 313px (spec 1.74 m). Visible side by side. Refit one master
   (Millow to ~305–315 or Ford up) — look call, but spec and pixels disagree.
4. **P1 — e/w squash + hand flip:** side reads are very narrow; wrench/scales
   flip hand on west dirs (derived-art limit). Acceptable candidate, not final.
5. **P1 — Ford edge padding:** body x4–252, min right pad 3px in talk sway;
   any wider sway clips. Re-centre pack/scales or accept and freeze sway.
6. **Identity spec divergences owed to Neonyne** (pre-existing masters, not
   redrawn): Millow has no cap; Ford is hooded green cloak vs kit hat+rust.
   Artist note: authored versions look good and coherent — recommend
   amending kit spec to match masters rather than redrawing, Neonyne decides.

**Verdict: candidate CONDITIONAL PASS (front-facing dirs); final FAIL** —
back-dir art, validator FAIL, scale inversion, look verdict owed.

## 3. Cast fix cycle18 (enemies)

What reads well: hard-alpha attack/hurt are cleaner, slash arc thinner but
present, hurt white-flash silhouette solid; death now reads
dissolve → ash mound → remains heap, grounded at the feet line in all four
sets. No baked glow/shadow fringe visible.

**Validator finding (corrects maker prediction):** maker expected full-batch
FAIL on death-direction subset and death-s PASS. Independent re-run shows
the **inverse**: full 112-file batch **PASS for all four sets**
(pool_acolyte, standard_remnant, battlefield_brute: 0 WARN;
corrupted_remnant_boss: PASS with feet-centre WARNs on 74 files, cape-hem
cause, accepted), while death-s alone batch-FAILs (missing other 7 dirs,
per-file PASS). So the validator as-is accepts 8-dir death; **no subset
waiver/amendment is owed for this set**, and the maker's contract-tension
note should be retired for enemy death (it still applies to NPC talk, §2).

Defects / fixes, priority order:

1. **P0 — set is incomplete as a final:** idle/walk frames untouched (same
   semi/shadow classes), atlases/`.tres` not rebuilt. Apply same `clean()`
   to idle/walk, rebuild atlas/tres, re-validate whole set before adoption.
2. **P1 — death3/4 heaps are very dark/flat** on dark bg (brute heap is
   mostly purple crystal; acolyte/remnant heaps near-silhouette). Add a
   rim/value lift pass on remains so the final frame reads as remains, not
   a dark smudge — check on light bg too.
3. **P1 — standard_remnant banner stays upright/planted** through death4
   while the body is a heap; reads odd (flag planted in ash). Artist call:
   topple/tilt banner in death2–4 or sink it with the body.
4. **P2 — boss feet-centre WARNs** (cx 94–158): inherent cape silhouette,
   do not "fix" by shifting/cutting. Boss `--tier boss` 384×512 cell gap
   pre-existing, still owed if boss tier is wanted.

**Verdict: candidate PASS (validator-cleanest lane; full-batch PASS ×4
confirmed); final FAIL** — idle/walk + atlas rebuild + look verdict owed.

## Cross-lane notes

- Dark-bg previews only, everywhere. Elyra indigo, enemy heaps, and NPC
  back silhouettes all need one light/town-bg check before Neonyne verdict.
- Derived-diagonal squash is the shared ceiling: Elyra, Millow, Ford all
  ship narrow se/sw/ne/nw. Fine for candidate; final 8-dir needs authored
  diagonals or an explicit Neonyne acceptance of derived reads.
- Nothing integrated; in-engine/device/playtest NOT RUN for all three.
