# 86 — Wildlife & Ambient Animals

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: this file owns ambient wildlife/reactions (61 enemies, 17 AI, 47 town life). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 86 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Animals are life-signals, not loot or combat filler.
Small authored sets per region (birds, orchard hens, ford fish
shadows, battlefield crows, sanctuary doves), cheap shared 2D sprite/frame
sets + shader motion, flee/ignore reactions only. No hunting system, no
pet system, no animal drops in Chapter 1.

## 1. Rules
- Each species: silhouette readable at iso phone size, 2–3 motions
  (idle, move, flee), one sound at most (14), region-true (59).
- Corruption tells through animals first: birds go silent/leave,
  crows gather — never purple animals in Briarford plaza [Canon
  plaza ban]; corrupted creatures are enemies (61), not wildlife.
- Budget: instanced/batched sprite sets inside the D27 resident
  guides (~512 MiB sprite guide, over-guide = WARN debt, **no hard
  RAM cap**; the ≤24 visible cap below is a readability/design cap,
  not a RAM gate), no per-animal skeletal
  rig (ambient animals are 2D sprites like the cast, 121 medium;
  any cutout-part technique is 05 §16D, not a 3D skeleton); cap visible ambient animals per screen [Proposal ≤24],
  pooled spawns tied to chunk/phase (20/72), despawn off-screen.
  Pooling is proximity-only (D28): wildlife in an early-visited
  region is present regardless of story flags — no species set is
  story-flag load-gated or border-locked; phase (72) may vary the
  set, story flags may only swap authored variants.
- Reactions: flee from combat (Dual daggers drawn, D26)/dash,
  ignore walking Elyra (idle 0 floating crystals, D24 — animals
  never react to orbiting shards that do not exist), gather at
  food/rest spots (78) — Elyra learning ordinary life includes
  animals trusting her; scripted beats only for named animals.
- Animals never block paths, doors, telegraphs or interact prompts;
  no collision with Elyra.
- Fishing/hunting: rejected for Chapter 1 (minigame cost, tone);
  ingredients come from vendors/gathering authored nodes (71/82).

## 2. Chapter 1 slice
Exactly 5 ambient sets: crows over battlefield (silence at corrupted
pocket), hens + 1 cat in Briarford, fish shadows at ford, doves at
shrine. One scripted beat: cat follows Elyra to Second Bowl door, then leaves.

## 3. Ticket checklist
Species list per region · sprite/anim budget · flee radius tuning ·
phase/weather table (72) · audio cap · chunk pooling · plaza-ban check.

## 4. Gates (NOT RUN)
Owner: 86 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
WL1 each of 5 Ch1 sets identifiable in phone-size capture · WL2 ≤24 visible, perf cap on device · WL3 0 path/telegraph blocks in sweep · WL4 (BLOCKED on 27 cohort pool/method definition) ≥4/5 testers in the 27 playtest cohort read bird-silence as danger cue · WL5 (BLOCKED on 72 clock/phase decision; Ch1 sky is fixed daytime, 108 §2) phase table matches day/night log · WL6 0 corrupted/purple animals in plaza capture.

## 5. Worked example — the 5 Chapter 1 sets on one walk [Proposal]

Walk the §2 slice through §1; animals signal the state of a
place before any UI does:

| Set | Authored behaviour | Player experience / system truth |
|---|---|---|
| Battlefield crows | gather over the battlefield; silence at the corrupted pocket (§2) | corruption tell arrives through animals first (§1): quiet where crows should be — readable without a purple animal anywhere |
| Briarford hens + 1 cat | hens ambient in town (also 89 market-morning); cat's one scripted beat follows Elyra to the Second Bowl door, then leaves (§2) | ordinary life trusting Elyra (§1); scripted beats only for named animals, ambient sets stay ambient |
| Ford fish shadows | shadows in the ford shallows, flee/ignore only | the crossing reads as living water; fish never block the wade route, prompts, or telegraphs (§1) |
| Shrine doves | gather at the shrine/rest spot (78) | sanctuary-adjacent calm; white = Elyra/sanctuary colour law (PB-D5) is not spent on decoration elsewhere |
| Any set, combat starts | flee from combat/dash, ignore walking Elyra (§1) | reactions clear the fight space instead of cluttering it; no collision with Elyra, ever |

Pass reading: each set is identifiable by silhouette at iso
phone size, costs a shared 2D sprite/frame set (121 medium,
PB-D1 cast contract) plus shader motion, and pays out in
place-reading — never loot, drops, or a hunting/pet system (§0).

## 6. Failure modes & recovery

- **Path/telegraph block:** an animal body, shadow, or flee
  path covers a door, prompt, or RED telegraph (PB-D5) → WL3
  defect; animals have no collision with Elyra (§1) — move the
  spawn/pool anchor (20/72), never shrink the telegraph.
- **Plaza-ban breach:** corrupted/purple animal dressing appears
  in Briarford plaza → WL6/[Canon] defect; corrupted creatures
  are enemies (61), not wildlife (§1).
- **Cap/perf breach:** visible ambient animals exceed the
  `[Proposal ≤24]` cap (§1) or break the device perf cap → WL2
  defect; pool/despawn off-screen per chunk/phase (20/72),
  never add per-animal skeletal rigs to fix readability.
- **Unreadable silence:** bird-silence at the corrupted pocket
  does not read as a danger cue → WL4 stays BLOCKED on the 27
  cohort pool/method definition (§4); do not claim the tell
  works until that cohort reads it.
- **Phase mismatch:** species appear against the day/night log
  → WL5 stays BLOCKED on the 72 clock/phase decision; Ch1 sky
  is fixed daytime (108 §2), so no night set is authored early.
- **Loot/system creep:** animal drops, hunting, fishing, or pet
  mechanics sneak in as "small" additions → §0/§1 defect;
  ingredients come from vendors/gathering nodes (71/82).
- **Region-foreign species:** a set contradicts 59 region truth
  or needs more than its 2–3 motions / one sound (§1, 14) to
  read → cut or re-author the set; silhouette first, detail last.

## 7. Evidence bundle (what unblocks WL1–WL6) — NOT RUN

Filed together per claim: phone-size capture per set showing
each of the 5 Ch1 sets identifiable (WL1); on-device capture/
profiler record at the visible-animal cap (WL2); sweep log
with path/telegraph blocks counted (WL3); 27-cohort playtest
record for the bird-silence cue (WL4 — BLOCKED until the 27
cohort pool/method is defined); phase table checked against
the day/night log (WL5 — BLOCKED on the 72 clock/phase
decision); plaza capture with corrupted/purple animals counted
(WL6). Name the build/commit each log/capture came from;
captures run under `gl_compatibility` (PB-D6); telegraphs
remain RED (PB-D5). Independent QC covers code/logs only —
no independent art-QC gate (PB-D14); look verdict is the
user's. Pixel Snapper is banned (PB-D13) and forms no part of
this evidence. Until that bundle exists for a gate, its verdict
stays **NOT RUN** (§4).
