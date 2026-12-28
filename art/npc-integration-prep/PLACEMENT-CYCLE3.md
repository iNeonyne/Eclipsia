# Cycle3 — placement proposals: 6 detailed NPCs in Briarford + canon flags

Disjoint prep only. No main/town/cast/project file edited. Companion:
`merge-patch-cycle3.patch` (DRAFT, integrator applies; do not apply
blind — apply gates in §5). Playbooks (finder): 47 ambient NPC town
life, 06 level/town, 42 interaction, 13 dialogue/canon.

The 6 (`npc-detailed-ch1/`, candidate, Neonyne verdict pending):
`shrine_keeper, guard_captain, innkeeper, scout_cartographer, smith,
messenger_boy` — 256×384, 8-dir sector8, figure px 338/352/330/322/
326/258. They are NEW role ids, not canon names (art README agrees).

## 1. Anchors verified read-only (Briarford local metres)

- Plaza/well (0,0), plaza r≈5.2; stalls (model) (7.2,-0.8),
  (-7.6,1.2), (6.0,3.8); shared table (-3.2,7.2); spawn (4,22).
- Interactables: market vendor (3.4,-1.6), repairer vendor
  (-3.6,-2.6), bench (-5.2,-1.2), inn vendor (4.0,2.8), hearth
  (6.2,4.6), Maren vendor (-9.5,-7.5), Alba door (1.8,-6.8) r2.6.
- Staged kits: alba (1.8,-6.8), nia (-3,-4), maren (-4.2,-4.6),
  villager_woman (4,2), villager_man (-6,3), villager_child
  (4.8,2.8) — woman/child sit ON the inn vendor point (crowd bug
  this proposal fixes by re-staging, §3).
- Shrine: ramp corridor x=-12.6, z -4.8..-8.4, only 1.8 m wide
  (ROUTE-01); landing (-12.6,-9.15); sanctuary (-12.2,1.2,-10.6).
  Nothing may stand on ramp/landing/sanctuary (respawn + route).
- Streets: S spawn→plaza, E plaza→ford (20.5,2.2), W orchard lane.
  Keep ≥2.2 m clear lanes (06); no NPC in a doorway/dash lane (47).

## 2. Placement proposals (one vignette each: job + place, 5 s read)

| id | pos (x,0,z) | home facing → | vignette / why there | nearest fixed point |
|---|---|---|---|---|
| shrine_keeper | (-10.8,-3.6) | ramp foot (-12.6,-4.8) | Lamp-lighter/caretaker at shrine-lane mouth, E of ramp apron; visible on plaza→shrine route, off the 1.8 m corridor | ramp foot 2.16 m |
| guard_captain | (11.0,5.2) | ford (20.5,2.2) | Watch post at E road mouth, S verge off ford street centreline; reads as town edge, not plaza crowd | hearth 4.84 m |
| innkeeper | (5.2,2.2) | well (0,0) | Tray in hand at inn/stall front, E of inn vendor point; service read matches `vendor_second_bowl_inn` | inn vendor 1.34 m (intended: keeper at counter) |
| scout_cartographer | (10.8,7.8) | signpost (9.5,8) | Map-mender by SE signpost/junction, 2.61 m from guard = intentional conferring pair at road mouth | signpost 1.32 m |
| smith | (-6.4,-1.6) | bench (-5.2,-1.2) | At repair bench W side, between W stall and bench; mundane-tools read | bench 1.26 m (intended) |
| messenger_boy | (2.2,8.6) | plaza (0,2) | Satchel boy on E verge of S street, entering-town read; clear of spawn lane centre + shared table (5.58 m) | crates (1.8,6.2) 2.43 m |

All pairwise ≥2.61 m; all ≥1.26 m from any fixed point except the
two intended counter/bench adjacencies. Distances machine-checked
(`test_placement_cycle3.py`, PASS). Soft scatter (grass/flowers)
may brush smith/scout feet — exempt in cycle8 dressing test by
design; judge in capture, do not move NPCs for it.

Home facing: layer today faces everyone to plaza (0,0,2), which
kills these vignettes (smith would face away from bench). Patch
adds per-row `home_target` in SPECS; `_face_home` uses it, plaza
remains default. Face-player ≤6 m unchanged.

## 3. Required re-stage (same patch, staging data only)

`villager_woman (4,2)→(1.7,1.2)` (= greybox Marker_NPC_Well),
`villager_child (4.8,2.8)→(2.5,1.9)`: mother+child at well SE rim.
Frees inn front for innkeeper (else 0.72 m overlap), gives plaza
centre life, child 2.72 m from innkeeper. Kit bodies/discs/plates
follow STAGED automatically; no other system reads these two ids.

## 4. Canon flags — ALL SIX ARE PROPOSALS, NONE IS CANON

Global rule until writers/Neonyne name them: **unnamed ambient,
no nameplate (47: villagers anonymous), no dialogue, no portrait
use, public-tier knowledge only** (Alba rule: never shards,
Dawnbrand, creator, entity, respawn). Role id ≠ name; do not
invent names in code/UI. Candidate art, look verdict pending.

| id | flag | conflict / guardrail |
|---|---|---|
| shrine_keeper | AMBER | Alba is Briarford's priestess of Seraphine (canon). Keeper must read lay caretaker/lamp-lighter, NOT clergy/church authority; no sanctuary mechanics (respawn is gameplay-only, never explained). |
| guard_captain | AMBER-RED title | "Captain" collides with Captain Vey (church scout, Ch3 hunt). Small village + organised guard is uncanon. Keep id internal; any display label = "Watch Captain"/ford warden pending writers; no authority over Elyra, no hunt/church knowledge. |
| innkeeper | GREEN-AMBER | Supported: `balance_tables` already has keeper `npc_innkeeper` for `vendor_second_bowl_inn`. But Second Bowl/soup/kitchen is ALBA's — innkeeper must not own quest, recipe, or first meal. |
| scout_cartographer | AMBER | Tomas Reed (Millow, Ch2+) is the relic-map trader; church scouts are Vey's. This scout = public-road surveyor/map-mender only: no relic maps, no battlefield secrets, not church. |
| smith | AMBER | Duplicates Millow repairer (Second Bowl, must stay Millow→Briarford by quest staging flags, never teleported) and Branka (East, crystal repair). Briarford smith = mundane tools only, NEVER crystal/shard repair; `vendor_briarford_repairer` service already exists independent of body. |
| messenger_boy | AMBER | Child NPC beside Nia/Pip canon: no naming/shield/death parallel, no Nia-debt read (Pip guardrail), no delivery quest duplicating Second Bowl. Unnamed ambient only. |

Service independence: inn/repairer vendor interactables work with
or without these bodies, so a missing sprite never breaks a
service or quest. That is what makes Option A (§5) safe.

## 5. Merge shape (patch draft) + apply gates

**Option A (recommended, in patch):** positions in a new
`NpcStaging.DETAILED_STAGED` const (NOT `STAGED` — build() would
try kit bodies, pollute `missing`, break 8-body/disc tests in
cycle4/5/8). Layer `_ground(id)` reads STAGED ∪ DETAILED_STAGED.
No kit fallback, no contact disc (baked AO + cast shadow; point-6
double-shadow decision stays open), no nameplate. If frames are
missing the ambient NPC is simply absent + warning — acceptable
ONLY while unnamed/ambient (§4). **Option B** (kit BODY_SPECS
fallback for all 6, 14 bodies/discs, test counts 8→14) becomes
mandatory if any of the six gets a canon name, dialogue, or a
quest/service dependency. Integrator/coordinator picks; patch
drafts A only.

Asset root: y368 `.tres` ext_paths assume `res://assets/`
directly (`assets/sprites_y368/…`, `assets/portraits/…`) — do NOT
copy into the assets root (generic `portraits/` collision risk)
and do NOT use the layer's old `assets/characters/…` guess.
Copy to `assets/npc_detailed_ch1/{sprites_y368,spriteframes_y368,
portraits}/`, then one sed rewrite of the 6 tres (in patch header).
Patch repoints 6 SPECS rows to
`res://assets/npc_detailed_ch1/spriteframes_y368/npc_<id>_spriteframes.tres`,
`ground_y=368` (route A re-anchor, frozen baseline).

**APPLY GATES (checked 2026-12-28 ~08:05, parallel lane moving):**
1. y368 set: COMPLETE 6/6 at final check (198 sprites_y368 files,
   6 spriteframes_y368 tres; parallel lane finished during this
   prep). Patch enables all 6. Still never pair ground_y=368 with
   378 art (feet sink 10·pixel_size) or vice versa; integrator
   re-verifies counts at apply time.
2. display_height_m lock (1.8/2.07/2.9) still open — parametric,
   bind takes Elyra's value; scale judgement waits for lock.
3. Canon naming (§4) not required to place unnamed ambient;
   required before nameplate/dialogue/portrait.
4. Capture at ortho 9 beside Elyra: feet planted, sector dirs
   screen-relative as assumed, guard/scout pair read, inn front
   uncrowded after re-stage, shrine lane clear. NOT RUN here.
5. Headless import + Autowork (VM idle): expect bind status
   3 cast bound + 6 detailed bound + 5 kit `no_detailed_sprite`;
   cycle4/5/8 staging asserts unchanged (8 kits/discs);
   cycle8 keep-clear extended to DETAILED_STAGED in patch.

## 6. Proof status

Placement distances: PASS (script). Everything else NOT RUN:
no project files touched, no import/capture/device/playtest,
Neonyne look + canon verdicts pending. Status: **ready for
integrator review**, gated as §5.
