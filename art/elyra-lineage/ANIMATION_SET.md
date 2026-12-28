# Elyra animation set — plan + status (candidate, not final)

Rig: 64 joints, sockets socket_halo / socket_shard_orbit / socket_back / socket_hand_l/r.
Shards are unskinned separate nodes — shard assembly/orbit is engine-side (socket_shard_orbit +
hand sockets), clips animate the body only. Secondary cloak/scarf/hair bones are hand-keyed in
clips; springs only after Blazium SpringBoneSimulator3D proof, hand keys must pass springs-off.

## In this candidate
| Clip | Frames @24fps | Status |
|---|---|---|
| idle_loop | 60 | preserved from v9 (pruned/renamed channels) |
| walk_loop | 30 | preserved from v9 (crude: legs + arm sway only) |
| dash | 24 | preserved from v9 |
| run_loop | 25 (loop) | NEW key poses: stride, knee lift, arm pump, cloak stream, hips bob |
| hurt | 18 | NEW: recoil twist → recover |
| death | 36 | NEW: stagger → fall back, ground settle (dissolve hides clip) |
| talk_loop | 48 (loop) | NEW: head turns/nods, alternating hand gestures |
| dualblades_contact | 24 | NEW: windup → crossed contact hold → recover (shard form engine-side) |

All new clips are key-pose starts, not final animation: no foot IK, no contact polish,
no secondary follow-through tuning, deformation not reviewed in engine.

## Priority queue (next, in order)
1. Combat core: dualblades combo 1/2/3 + sword swing set + scythe swing set (contact poses first,
   per form), cast/skill gestures ×9, ultimate (halo brighten + self-damage flinch).
2. Locomotion polish: walk/run contact frames at code speed (foot plant, no skate), dash
   start/end, turn-in-place, strafe/backpedal if design needs.
3. Reactions: hurt variants (light/heavy/launch), knockdown/get-up, block/parry, dodge roll.
4. Story/dialogue: talk variants, sanctuary pray/kneel, sit, interact/pickup, cooking/crafting.
5. Face: blink/talk morphs wired (42 shape keys preserved), expression set for dialogue.
6. Secondary pass: cloak/scarf/hair follow-through per clip, spring tuning if proven in Blazium.

Acceptance per clip (Playbook 05): iso gameplay camera in Blazium, no candy-wrapper, cloak/scarf
clear of arms/ground, halo/ear rigid, plates don't bend. NOT RUN for all clips in this lane.
