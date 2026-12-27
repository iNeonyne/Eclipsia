# Q-2 delta-9 disposition (maker recommendation, QC/coordinator decides)

Hashes re-verified this run by `validate_q2_cliff_mesh.py`
(see `validation.log`): all 9 Q-2 repaired prep copies and live
snapshots match `studio-prep/q2-ground-fix2/delta-9-manifest.json`,
all 9 live files are **unchanged since the audit** and all 9
`.meta` exist. Destination for all: `Assets/Resources/Production256/Ground/`.

## 3 cobble frame-breakers — hash-only, canonise LIVE bytes

`decal_cobble_frame_breaker_{a,b,c}.png` — validator re-measured
**0 visible-pixel diffs** live vs Q-2 repaired (byte diff is
transparent-pixel RGB only). Maker recommendation: **keep live
bytes as canonical, update the manifest hashes to live** — zero
live-tree churn for a cosmetic hash. Acceptable alternative per
QC condition 3: adopt Q-2 bytes (`.meta` untouched) for 226/226.
Either way exactly one hash must be truth in
`Docs/GROUND-FIX2-MANIFEST.json` + the 226-manifest afterwards.
Visual read on cobble boundaries in-engine: NOT RUN (unchanged).

| Tile | Live (recommended canonical) | Q-2 repaired |
|---|---|---|
| decal_cobble_frame_breaker_a.png | `ad3e6e3c…8d928` | `351de070…fdaf7` |
| decal_cobble_frame_breaker_b.png | `cad522c9…27c9` | `a567c657…f447` |
| decal_cobble_frame_breaker_c.png | `89279edf…dd07` | `c1ed56fb…dd91` |

## 6 corrupted skirt/trim — adopt NEITHER, retire in place

`skirt_corrupted_{s,sw,w}_a.png`, `trim_corrupted_{e,n,ne}_a.png`
— both versions FAIL-final (QC-VERDICT: Q-2 purple fringe
unchanged; live Q-0 value outlier, geometry-divergent, un-QC'd).
Disposition with the cliff-mesh patch: **superseded** — corrupted
elevation edges no longer reference these names at all
(`GroundField` emits no skirt/trim for corrupted cells), so
neither version needs adopting and the 217/226 hash question for
these 6 becomes moot once the manifest is annotated.

- Do **not** run `--adopt-q2-repaired` for these 6.
- Do **not** delete the live files in this integration (delete
  gate; also the rollback flag needs them for A/B). Label
  candidate/FAIL-final, never final, never Final Assets Space.
- At the next atlas repack **after** cliff-mesh QC, exclude the
  6 from `GroundAtlas` packables (residency), keep files on disk
  until a named delete decision.
- Annotate `Docs/GROUND-FIX2-MANIFEST.json` + 226-manifest:
  `superseded_by: q2-cliff-mesh` for the 6, canonical-live hash
  for the cobble 3 (or adopted-Q2 hash if coordinator chooses).
  Post-integration `--check` expectation: 217 hash-exact +
  3 documented canonical + 6 documented superseded = 226 accounted.

| Tile | Live Q-0 (retire) | Q-2 repaired (do not adopt) |
|---|---|---|
| skirt_corrupted_s_a.png | `0e928f62…0d07` | `78bd877a…d979` |
| skirt_corrupted_sw_a.png | `ce9aa829…ec2a4` | `9c8a5167…cafd` |
| skirt_corrupted_w_a.png | `95a6c1ea…e2a5c` | `c36acfc2…1709` |
| trim_corrupted_e_a.png | `17305a96…5872` | `8d1fc04f…e39b2f` |
| trim_corrupted_n_a.png | `1259775f…52082` | `ca2629b4…ba25f2` |
| trim_corrupted_ne_a.png | `75752072…6183` | `20dceef8…5c6` |

Full hashes: `delta-9-disposition.json` in this directory +
`studio-prep/q2-ground-fix2/delta-9-manifest.json` (sha256
`4d112f75…3fe`). Interim state until mesh QC: whichever version
is live stays labelled candidate/FAIL-final.
