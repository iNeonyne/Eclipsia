# Cycle 5 QC pass (adversarial; same agent as maker — see roster note)

**Verdict: PASS-candidate-prep for checker-parity fix + drawn=strike
verification. FAIL-final stands for Q-3/Q-9/Q-5. Independent-agent QC
still owed** (depth 2/2, can_spawn=no — maker/QC were sequential
passes, not separate agents; do not record maker≠QC as satisfied).

## Checked

- Parity defect is real, not a metric artefact: Bayer ranks 0–4
  (Light/Standard on-sets) all sit on even `(x+y)` cells, so the
  cycle-4 dark branch was unreachable for two tiers. Reproduced by
  simulation before fixing; cycle-5 test FAILs the cycle-4 copy.
- Fix honesty: coverage counts per tier unchanged (48/80/160/192
  on-texels), alpha unchanged (on 1.0 / off 0.22, cap 0.62), only
  tone assignment moved. Dark share 33–60%, every 4×4 window both
  tones minor ≥1/3 — no local single-tone patch at 0.25u scale.
  Pattern is tile-periodic (x period 2, y period 4, tile 16) so
  Repeat wrapping is seamless; negative-coordinate parity/indexing
  is safe in C# (`& 3`, arithmetic `>>`) though the view only
  builds texels 0..15.
- Mean fill luminance drops for Light/Standard (dark cells now
  exist). Alpha/hue family unchanged, edge untouched, but
  "dark cell reads as hole/safe" is a human-read risk — NOT RUN.
- Drawn=strike: mismatch confined to ≤0.0019u of an outline edge
  (chord sagitta bound 0.00241u); cone point-blank disc, ring hole,
  line square corners all match `Contains` semantics. Fill
  triangulation sampled exact (ring strip/cone fan/clipped fan
  0/60000). Wall-clip drawn-vs-strike remains a communicated
  exception (strike wall-stops), not sampled as equality.
- Mutations: two initially GREEN (self-test pin wording, Bayer
  threshold) were caught, pins strengthened to exact strings, final
  6/6 RED. Brace/paren balance clean on all 3 files; Unity compile
  NOT RUN.
- Q-9/Q-5/ultimate re-runs green, unchanged scope. No live
  integration; live hashes unchanged (`a9ce09ea…`, `e4e1c221…`).

## Send-back triggers for independent QC

Phone-size checker reads as noise/moiré or dark cells read as safe
holes; mean-luminance drop hurts Light-tier read on dark grounds;
Signature dark-magenta cells confuse with corruption purple;
any in-engine sorting/occlusion/wall-clip regression; C# parity
self-test fails in-engine (would mean view/Core drift).
