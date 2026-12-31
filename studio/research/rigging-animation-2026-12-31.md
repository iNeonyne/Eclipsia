# Rigging + Animation Research — resolved synthesis (2026-12-31)

Owner order: "Look more into rigging and animation making".
Base SHA read remotely: `2bce9abd83f96924dd88cb861b1e5027b3c94baa`
(main after PR #47; task brief said `ae2ca0d9` PR #46 — main had moved,
re-verified before work). Centre read: `studio/GITHUB-CENTER.md`.
Sources (local, not uploaded raw): `rigging-animation-research/README.md`,
`IQC.md`, `lane-a-rigging.md`, `lane-b-animation.md`,
`lane-c-tools-licence.md`, prototype metrics. This doc is the resolution
record; where a lane file contradicts this doc, **this doc wins** and the
lane text is superseded — do not build from a lane file alone.

## Honest verdicts (independent QC, maker never self-QC)

| Item | Verdict |
|---|---|
| Research as decision input (with resolutions below) | **PASS (paper only)** |
| Research quality vs 85 bar | **FAIL — 81/100** (A 88, B 90, C 74, README synthesis 70) |
| Prototype visual / style vs 85+85 | **FAIL — 48 / 38** (block figure, identity anchors absent; text only, do not show owner as art) |
| Palette hysteresis method | **PASS — mean only** (see §3) |
| Foot contact / ground lock | **FAIL** (lowest-foot range 7px front, 6px side; FK floats, no IK/foot-lock) |
| Blender rig, 8-dir bake, in-engine, POCO, owner look | **NOT RUN** |
| Chapter 1 / Slice Proof / final art | **NOT READY / NOT PASSED / 0** — unchanged |

Candidate, not done. Nothing here locks art or changes the locked
128px / 4-head / 160-cell / 8-dir no-mirror sprite standard.

## 1. Rig route — custom skeleton primary, Rigify NOT default

- **Adopted (Lane A, confirmed): our own custom minimal skeleton,
  exactly 40 deform bones** (A's tree counts to 40 including CapeRoot;
  the "40–41" wording double-counted CapeRoot — pinned at **40**),
  script-generated from parametric landmarks, same hierarchy/names for
  Elyra + NPCs, Godot `SkeletonProfileHumanoid` subset naming.
  Lane B's "~20–28 deform bones" estimate is **superseded** (it omitted
  cape/scarf/halo/hair chains).
- Control layer is non-exported: leg IK for foot plants (the prototype
  foot-contact FAIL is exactly what FK-only produces), arm FK + IK
  switch for grips/parry. Rigid hard parts (halo, gloves, boots, weapon,
  spine cores); skinned soft parts (body, cape, scarf; clothes copy
  weights); max 4 influences.
- **Rigify is NOT the default and NOT the primary route.** Lane C's
  pipeline steps 1–2 ("Rigify metarig → generated rig", "default
  humanoid rig generator") are **superseded in full** by Lane A's
  rejection: 246–400+ bones, poor chibi fit, B-Bone glTF deviation, no
  secondary chains — a film-grade control rig we would strip back down.
  Anyone reading Lane C alone would build the rejected rig; that is why
  this resolution exists. Rigify may be revisited only as a named
  experiment with a chibi-fit test, never silently as pipeline default.
- Also rejected as primary: Mixamo auto-rig/final motion (adult
  proportions, no secondary chains), rigid-part-only hierarchy (doll
  joints at 128px), live cloth, shape-key cape, paid Cascadeur etc.
  (money excluded entirely, free/open/ours only).
- Secondary chains pinned (A's chains + B's halo clamp): cape 3 chains
  × 3 (one per tongue, exactly 3 tongues, no centre panel), scarf tail
  3, halo rigid with lag spring **clamped 3–5°** (B's clamp wins over
  A's unclamped ζ~0.7). Deterministic springs, baked to keyframes with
  preroll + loop-wrap before sprite bake and before GLB export.
- Proportions: locked **4 heads** wins. Lane A assumed ~3.6 heads;
  its spec survives but joint spacing / weight-bleed / stride numbers
  must be re-checked at 4 heads before the build lane trusts them.
- Rest pose vs retarget is **unresolved**: A specs A-pose,
  BoneMap/`SkeletonProfileHumanoid` assumes T-pose. Lane C's "shared
  AnimationLibrary path" is therefore not plug-and-play; the Blazium
  retarget/GLB import test is owed and may force a rest-pose revisit.
- Authoring home: Blender authoring + script generation (A's
  recommendation) is the provisional pick, still **unratified**;
  parametric pose dicts are FAIL as the production system (no
  deformation, no foot planting, no timing discipline).

## 2. Animation method

- **Dead Cells pose-to-pose**: stepped blocking, holds first,
  interpolation frames before/after key poses, never mushy in-betweens;
  VFX sells impact. One authored clip per action baked × 8 yaws under
  iso ~35° elevation / 45° yaw; procedural gait is a **seed only** for
  walk/run extremes, hand-keyed signature motion is ours.
- Full set stays locked: idle 4 / walk 8 / run 8 / attack 6 / cast 6 /
  hurt 2 / death 6 = 40/dir × 8 = 320 diffuse + 320 normal frames.
  Prototype idle was 8 frames — it did **not** test the locked 4-frame
  idle.
- **Holds are an unratified candidate, not fact.** Lane B proposes and
  the README stated as revised fact; corrected here to candidate
  pending coordinator/owner ratification against combat frame-data
  canon: idle 14,10,14,10; walk 3,2,2,3,3,2,2,3;
  run 2,2,1,2,2,2,1,2 (run cycle 0.50→0.58s, +17% — ground-speed /
  speed_scale consequence); attack 2,1,1,3,3,4 with strike at 125ms;
  cast 3,3,2,3,4,5 (player/enemy split); hurt 2,4;
  death 2,3,3,5,7,12+hold. Attack timing especially needs ratification.

## 3. Bake: supersample vs exact-size A/B is owed and critical

This contradiction is **not resolved by assertion** — it is the
critical path before any production bake:

- Lane B defaults to exact-size 160×160, no AA, supersample only after
  A/B (its §11 even lists supersampled bake under Reject).
- The prototype and prior research used **4× supersample + palette
  temporal hysteresis**, and hysteresis as implemented (keep previous
  colour if supersampled source distance < 42) **has no exact-size
  equivalent** — there is no sub-pixel source distance at exact size.
- Therefore current state cannot claim both. Owed: **exact-size vs
  4×SS+hysteresis A/B on one walk row**, then either adopt
  supersample+hysteresis (amend B §11) or re-derive hysteresis for
  exact-size and re-measure. Pin the flicker gate (mean vs max, churn
  thresholds) against that bake, not before it.
- Hysteresis result so far, **mean-only PASS**: palette flicker mean
  walk-front 1.37→0.51%, walk-side 2.87→1.12%, idle 1.28→0.32%
  (2.6–3.9×). **Max barely moves** on walk-front (1.94→1.66%); "2.5–4×"
  must never be quoted without "mean". No flicker gate is pinned yet,
  so PASS means "method works", not "passes gate". Idle changed-%cell
  max 2.48% would fail a <2% gate if the gate means max.
- Pin one ground baseline before the real bake: script ground row 148,
  idle feet 149, Lane B spec y144 — three ground truths; every
  validator inherits the drift until one is pinned. Height instability
  also measured: bbox height 122–127px front (locked 128).
- Keep: silhouette outline, material-ID cleanup pass, normal map per
  frame, 100% on-palette / binary alpha / 0 orphans verified in
  prototype metrics (19–23 colours/frame).

## 4. Tools and licences — guardrails

- **$0 stack**: Blender + NLA (layer base + additive, bake to one
  Action per clip), glTF keyframes only (IK/constraints/NLA baked
  before export; blending lives in AnimationTree, not glTF), Blazium
  Skeleton3D/BoneMap retarget test owed. Blender output is ours;
  **published bpy scripts must be GPL-compliant** — output ≠ script;
  decide script licensing before first push of rig-generation scripts.
- **Mixamo / CMU: reference/seed only, never final hero motion.**
  Lane C's "best free clip library", auto-rigger and priority-2 motion
  source are **demoted** (A/B route wins: hand-keyed ours). Adult
  proportions do not fit a 4-head chibi; cleanup exceeds keyframing
  7 short clips.
- **Baked-derivative public-repo risk (highest, previously
  unaddressed):** baking does not erase a source licence. Raw
  Mixamo/CMU files must never enter the public repo — and **baked
  sprite frames derived from Mixamo/CMU clips committed to the public
  repo are equally grey** (is that raw redistribution?). Rule until
  cleared in writing: hero motion hand-keyed ours; any library-derived
  clip and its baked derivatives stay local/gitignored.
- **Provenance ledger before any download, not after**: source, URL,
  download date, licence version/text archived, raw-file location
  (local/gitignored), where used, baked or runtime, credit line.
  Mixamo terms were verified only via secondary quotation — re-read
  the official FAQ at first download and archive date/text; no AI
  training, team-only sharing, no asset-pack release.
- **Quaternius: HOLD.** Pack pages say CC0; site licence reportedly
  changed to QAL v1.0 forbidding asset redistribution. Lane B's "best
  free seed library / CC0" adopt is superseded: treat as not-CC0 until
  the licence file inside a specific download is archived. Same
  verify-at-download for KayKit free tier.
- CC BY sources (ACCAD 3.0, 100STYLE 4.0) and CMU acknowledgement
  (NSF EIA-0196217) must land in credits + ledger or adoption is
  non-compliant.
- **Parked, not adopted**: Rokoko Starter (cloud upload, 30s/month
  quota, sublicensable right over uploaded content — uploading Elyra
  performances is a rights grant) and AccuRIG (Windows-only, studio is
  Linux; ambiguous EULA grant wording). Neither enters the adopted
  stack without an owner-visible reason.
- NC rejects stand and are consistent: AMASS, LAFAN1 (CC BY-NC-ND),
  Bandai Namco dataset, Cascadeur free (non-commercial), DeepMotion
  freemium. Paid tiers rejected under money-excluded.

## 5. Next steps, in order

1. Exact-size vs 4×SS+hysteresis A/B on one walk row; pin flicker gate
   (mean vs max) and single ground baseline y from that bake.
2. Pin remaining single specs in the build brief: 40 deform bones,
   cape 3×3 / scarf 3 / halo clamp 3–5°, authoring home
   (Blender + script generation), rest pose pending retarget test.
3. Ratify holds candidate (esp. attack strike 125ms, run 14 ticks)
   with combat canon.
4. Create provenance ledger + baked-derivative repo rule **before**
   any library download.
5. Build custom skeleton script + idle/walk proof subset (108 frames)
   before the full 320-frame set; leg IK/foot-lock is mandatory
   (prototype foot contact FAIL).
6. Blazium retarget/GLB import in-engine test; custom billboard lamp
   shader prototype (normal assumption broken, prior research).
7. Independent QC 85+85 + owner look verdict + POCO proof before any
   lock. All currently NOT RUN.

Chapter 1 NOT READY · Slice Proof NOT PASSED · final art 0 ·
LOCKED 0/45 · POCO NOT RUN. Candidate ≠ done.
