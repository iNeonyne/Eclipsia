# Elyra anim cycle 1 (candidate, not integrated)

Source: copy of `vroid-elyra-base/elyra_v10_gameplay.blend` (read-only; never written back).
**Finding: source idle/walk/dash actions were EMPTY** (zero pose deviation at every frame),
so they were re-authored here too. All clips in-place, code motion (Playbook 05 §16C),
24 fps, hands conduct shards (open, no grip, Playbook 70 §7.2); 12 shards/sockets untouched
(unskinned orbit objects — shard motion is code). Loop flag = `_loop` suffix + `loop`
custom property on each Blender action (glTF has no loop flag; set loop mode in Blazium).

| Clip | Frames | Dur | Loop | Contact | Control-return |
|---|---|---|---|---|---|
| idle | 1–60 | 2.50 s | yes | – | – |
| walk | 1–30 | 1.25 s | yes | – | – |
| run_loop | 1–17 (16f cycle) | 0.67 s | yes | – | – |
| dash | 1–24 | 1.00 s | no | – | 625 ms |
| dual_light_1 | 1–12 | 0.50 s | no | f5 / 167 ms | 333 ms |
| dual_light_2 | 1–12 | 0.50 s | no | f5 / 167 ms | 333 ms |
| dual_light_3 | 1–16 | 0.67 s | no | f7 / 250 ms | 458 ms |
| form_switch | 1–8 | 0.33 s | no | readable f4 | 250 ms |
| hurt | 1–10 | 0.42 s | no | recoil f2 | 292 ms |
| death | 1–36 | 1.50 s | no | – | – |
| talk_loop | 1–72 | 3.00 s | yes | – | – |
| sanctuary_kneel | 1–48 | 2.00 s | no | enter+bow+hold | – |

Timing seeds from Playbook 25 §3 (Dual startup 60–90 ms is below 24 fps key
resolution — contact at 167 ms; retime in data/Blazium, clip is pose source)
and 70 §6.1 (switch readable ≤150 ms target, actionable 250 ms, settle 333 ms).
200 ms input buffer / cancel windows are gameplay data, not clip data.

## Files
- `elyra_anim_cycle1.glb` 11.29 MB — 74 meshes, 226 nodes, 23 materials,
  1 skin / 149 joints, 72,462 indexed tris, 12 animations (447 channels each,
  exporter bakes all joints), 12 shard nodes present.
- `elyra_anim_cycle1.blend` — same clips as actions with loop/timing props.
- `contact_sheet.png` + `shots/` — Cycles CPU key poses (Workbench/EEVEE crash headless).
- `author_anims.py` — reproducible authoring (rerun from a fresh source copy;
  note its trailing Workbench sheet section crashes after save/export — use Cycles).

## Honest defects
- Rig still 149 joints (2.1× the ~72 cap, Playbook 05 §16C.6): clips key 24 main
  bones; hair/skirt/sleeve secondary bones unkeyed, so cloak/scarf move as a
  rigid slab and clip legs in run/dash/death. Prune/rename ticket still required
  before ship; look/quality-first per Neonyne, recorded not blocking.
- Death = collapsed slump, cloak covers body, likely ground penetration (no
  floor in capture); kneel shins/boots read as tubes, hands near but not clasped.
- Attack amplitude modest; slash read depends on shard assembly/trails (code).
- Shards hover in standing orbit in death/kneel captures — code must disperse.
- GLB tris 72k > gameplay 51.5k audit figure: export_apply=False exports base
  mesh (decimate modifiers not applied). Decide density in integration ticket.
- NOT RUN: Blazium import, in-engine iso/dialogue capture, foot-skate vs capsule
  speed, device FPS/touch, Neonyne look verdict, independent QC.

## Next ticket
ANIM-02: rig prune to ≤72 + cloak/scarf secondary keys + sanctuary rise +
Sword/Scythe basics; then Blazium import proof (PC1–PC3).
