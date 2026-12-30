# GLB gate + visual regression — self-test evidence

Run 2026-12-30 (Stage B lane 1). Fixtures generated in /tmp by make_fixtures.py, never committed. Khronos glTF-Validator 2.0.0-dev.3.10 (Apache-2.0, npm, ~/workspace/tools/gltf-validator), glTF-Transform 4.5.1 inspect-only (MIT).

## run_selftest.sh (good PASS / bad FAIL / inverted FAIL / visual identical+mutated)

```
fixtures: /tmp/glb_gate_fixtures/good.glb /tmp/glb_gate_fixtures/bad.glb /tmp/glb_gate_fixtures/inverted.glb
== good.glb (expect PASS, exit 0)
GLB GATE /tmp/glb_gate_fixtures/good.glb profile=building budgets tris<=20000 prims<=12 materials<=1 textures<=1
  info extensionsUsed=[] generator=glb_gate make_fixtures (good)
  ok   node contract: COL_* collision present ['COL_body']
  ok   node contract: anchor_* present ['anchor_top']
  ok   node contract: _LOD1 present ['body_LOD1']
  ok   body[0]: UVs inside rect+padding (24 uvs)
  ok   body[0]: signed volume 1 > 0 (closed, outward)
  ok   body[0]: normal agreement 1.000
  info body[0]: tris=12 verts=24 boundary=0 nonmanifold=0 degenerate=0
  ok   body_LOD1[0]: UVs inside rect+padding (24 uvs)
  ok   body_LOD1[0]: signed volume 1 > 0 (closed, outward)
  ok   body_LOD1[0]: normal agreement 1.000
  info body_LOD1[0]: tris=12 verts=24 boundary=0 nonmanifold=0 degenerate=0
  ok   COL_body[0]: UVs inside rect+padding (24 uvs)
  ok   COL_body[0]: signed volume 1 > 0 (closed, outward)
  ok   COL_body[0]: normal agreement 1.000
  info COL_body[0]: tris=12 verts=24 boundary=0 nonmanifold=0 degenerate=0
  info per-LOD render prims={0: 1, 1: 1} tris={0: 12, 1: 12} (file totals prims=3 tris=36; COL_ excluded from draw budget)
  ok   simultaneous primitive count 1 <= 12
  ok   simultaneous triangle count 12 <= 20000
  ok   render materials 1 <= 1
  ok   baseColor textures (atlas) 1 <= 1
  info totals tris=36 verts=72 prims=3 boundary=0 nonmanifold=0 degenerate=0 skins=0 animations=0
  info Khronos glTF-Validator: errors=0 warnings=0 infos=2 hints=0
  ok   Khronos glTF-Validator: 0 errors
  info glTF-Transform inspect (exit 0):  OVERVIEW |  ──────────────────────────────────────────── | ┌────────────────────┬───────────────────────────────┐ | │ key                │ value                         │ | ├────────────────────┼───────────────────────────────┤ | │ version            │ 2.0                           │
PASS good.glb fails=0 warns=0 (mechanical only; not art QC)
== bad.glb (expect FAIL, exit 1)
GLB GATE /tmp/glb_gate_fixtures/bad.glb profile=building budgets tris<=20000 prims<=12 materials<=1 textures<=1
  info extensionsUsed=[] generator=glb_gate make_fixtures (bad exporter)
  FAIL node contract: COL_* collision required by profile/flag, absent
  info node contract: no anchor_* node (not required)
  FAIL node contract: _LOD1 required by profile/flag, absent
  FAIL body[0]: missing NORMAL (exporter bug class: unlit/flat in engine)
  FAIL body[0]: 24/24 UVs outside rect (0.0,0.0)-(1.0,1.0) inset by padding 0.0
  FAIL body[0]: 1 degenerate triangles
  FAIL body[0]: 1 non-manifold edges (>2 faces, welded)
  FAIL body[0]: signed volume -1 <= 0 on closed shell (inverted winding / inside-out)
  info body[0]: tris=13 verts=24 boundary=0 nonmanifold=1 degenerate=1
  FAIL body[1]: missing NORMAL (exporter bug class: unlit/flat in engine)
  FAIL body[1]: 24/24 UVs outside rect (0.0,0.0)-(1.0,1.0) inset by padding 0.0
  WARN body[1]: 3 boundary edges (open shell; signed volume unreliable)
  info body[1]: tris=1 verts=24 boundary=3 nonmanifold=0 degenerate=0
  info per-LOD render prims={0: 2} tris={0: 14} (file totals prims=2 tris=14; COL_ excluded from draw budget)
  ok   simultaneous primitive count 2 <= 12
  ok   simultaneous triangle count 14 <= 20000
  FAIL 2 render materials > 1 (1 material rule; COL_ exempt)
  ok   baseColor textures (atlas) 1 <= 1
  info totals tris=14 verts=48 prims=2 boundary=3 nonmanifold=1 degenerate=1 skins=0 animations=0
  info Khronos glTF-Validator: errors=0 warnings=0 infos=2 hints=0
  ok   Khronos glTF-Validator: 0 errors
  info glTF-Transform inspect (exit 0):  OVERVIEW |  ──────────────────────────────────────────── | ┌────────────────────┬───────────────────────────────────────┐ | │ key                │ value                                 │ | ├────────────────────┼───────────────────────────────────────┤ | │ version            │ 2.0                   
FAIL bad.glb fails=10 warns=1 (mechanical only; not art QC)
== inverted.glb (expect FAIL, exit 1)
GLB GATE /tmp/glb_gate_fixtures/inverted.glb profile=generic budgets tris<=50000 prims<=16 materials<=1 textures<=1
  info extensionsUsed=[] generator=glb_gate make_fixtures (inverted)
  info node contract: no COL_* collision node (not required)
  info node contract: no anchor_* node (not required)
  info node contract: no _LOD1 node (not required)
  ok   body[0]: UVs inside rect+padding (24 uvs)
  FAIL body[0]: signed volume -1 <= 0 on closed shell (inverted winding / inside-out)
  FAIL body[0]: normal agreement 0.000 < 0.90 (0 agree / 12 disagree; winding vs normals flipped?)
  info body[0]: tris=12 verts=24 boundary=0 nonmanifold=0 degenerate=0
  info per-LOD render prims={0: 1} tris={0: 12} (file totals prims=1 tris=12; COL_ excluded from draw budget)
  ok   simultaneous primitive count 1 <= 16
  ok   simultaneous triangle count 12 <= 50000
  ok   render materials 1 <= 1
  ok   baseColor textures (atlas) 1 <= 1
  info totals tris=12 verts=24 prims=1 boundary=0 nonmanifold=0 degenerate=0 skins=0 animations=0
  info Khronos glTF-Validator: errors=0 warnings=0 infos=0 hints=0
  ok   Khronos glTF-Validator: 0 errors
  info glTF-Transform inspect (exit 0):  OVERVIEW |  ──────────────────────────────────────────── | ┌────────────────────┬───────────────────────────────────┐ | │ key                │ value                             │ | ├────────────────────┼───────────────────────────────────┤ | │ version            │ 2.0                               
FAIL inverted.glb fails=2 warns=0 (mechanical only; not art QC)
== visual regression (expect identical PASS diff 0, mutated FAIL diff>0)
PASS diff_pct=0.0000% diff_pixels=0/230400 max_channel_delta=0 threshold_pct=1.0 channel_tolerance=8 size=640x360 (regression evidence only; not a quality score)
diff image: /tmp/glb_gate_fixtures/diff_identical.png
FAIL diff_pct=25.0000% diff_pixels=57600/230400 max_channel_delta=215 threshold_pct=1.0 channel_tolerance=8 size=640x360 (regression evidence only; not a quality score)
diff image: /tmp/glb_gate_fixtures/diff_mutated.png
SELFTEST PASS
```

## Elyra concept4 model2, read-only, --profile character

Owner verdict 2026-12-30: REJECTED (not Elyra yet). Mechanical result below is evidence only and does not change that. Geometry cross-check: gate per-LOD tris {0: 6850, 1: 3536}, boundary/non-manifold/degenerate 0 — matches maker stats.json exactly. Single FAIL: anchors exist only in external anchors.json, no anchor_* nodes in the GLB. 19 WARNs: untextured prims (no TEXCOORD_0/atlas yet).

```
GLB GATE /home/hatch/workspace/side-chats/3c398d6c-981e-48d3-b70d-02e26326563d/.home/workspace/batch47/elyraconcept4model2/elyra_concept4model2.glb profile=character budgets tris<=15000 prims<=12 materials<=1 textures<=1
  info extensionsUsed=[] generator=m2_elyraconcept4model2 python
  ok   node contract: COL_* collision present ['COL_capsule']
  FAIL node contract: anchor_* required by profile/flag, absent
  ok   node contract: _LOD1 present ['LOD1_legs_boots', 'LOD1_torso_capelet', 'LOD1_arms_hands', 'LOD1_scarf', 'LOD1_head_face', 'LOD1_hair', 'LOD1_halo', 'LOD1_petals', 'LOD1_cape']
  info legs_boots[0]: tris=672 verts=2016 boundary=0 nonmanifold=0 degenerate=0
  info torso_capelet[0]: tris=1212 verts=3636 boundary=0 nonmanifold=0 degenerate=0
  info arms_hands[0]: tris=776 verts=2328 boundary=0 nonmanifold=0 degenerate=0
  info scarf[0]: tris=546 verts=1638 boundary=0 nonmanifold=0 degenerate=0
  info head_face[0]: tris=724 verts=2172 boundary=0 nonmanifold=0 degenerate=0
  info hair[0]: tris=1084 verts=3252 boundary=0 nonmanifold=0 degenerate=0
  info halo[0]: tris=480 verts=1440 boundary=0 nonmanifold=0 degenerate=0
  info petals[0]: tris=756 verts=2268 boundary=0 nonmanifold=0 degenerate=0
  info cape[0]: tris=600 verts=1800 boundary=0 nonmanifold=0 degenerate=0
  info LOD1_legs_boots[0]: tris=360 verts=1080 boundary=0 nonmanifold=0 degenerate=0
  info LOD1_torso_capelet[0]: tris=654 verts=1962 boundary=0 nonmanifold=0 degenerate=0
  info LOD1_arms_hands[0]: tris=404 verts=1212 boundary=0 nonmanifold=0 degenerate=0
  info LOD1_scarf[0]: tris=282 verts=846 boundary=0 nonmanifold=0 degenerate=0
  info LOD1_head_face[0]: tris=484 verts=1452 boundary=0 nonmanifold=0 degenerate=0
  info LOD1_hair[0]: tris=608 verts=1824 boundary=0 nonmanifold=0 degenerate=0
  info LOD1_halo[0]: tris=216 verts=648 boundary=0 nonmanifold=0 degenerate=0
  info LOD1_petals[0]: tris=308 verts=924 boundary=0 nonmanifold=0 degenerate=0
  info LOD1_cape[0]: tris=220 verts=660 boundary=0 nonmanifold=0 degenerate=0
  info COL_capsule[0]: tris=12 verts=36 boundary=0 nonmanifold=0 degenerate=0
  info per-LOD render prims={0: 9, 1: 9} tris={0: 6850, 1: 3536} (file totals prims=19 tris=10398; COL_ excluded from draw budget)
  ok   simultaneous primitive count 9 <= 12
  ok   simultaneous triangle count 6850 <= 15000
  ok   render materials 1 <= 1
  ok   baseColor textures (atlas) 0 <= 1
  info totals tris=10398 verts=31194 prims=19 boundary=0 nonmanifold=0 degenerate=0 skins=0 animations=0
  info Khronos glTF-Validator: errors=0 warnings=0 infos=11 hints=0
  ok   Khronos glTF-Validator: 0 errors
  info glTF-Transform inspect (exit 0):  OVERVIEW |  ──────────────────────────────────────────── | ┌────────────────────┬───────────────────────────────┐ | │ key                │ value                         │ | ├────────────────────┼───────────────────────────────┤ | │ version            │ 2.0                           │
FAIL elyra_concept4model2.glb fails=1 warns=19 (mechanical only; not art QC)
```

## Visual regression on real proof PNGs

```
lane1 golden/boot.png vs output/boot.png:    PASS diff_pct=0.0000% diff_pixels=0/921600 size=1280x720 exit=0
lane1 golden/boot.png vs output/mutated.png: FAIL diff_pct=25.1086% diff_pixels=231401/921600 size=1280x720 exit=1
elyra proof_640x360_day.png vs itself:       PASS diff_pct=0.0000% diff_pixels=0/230400 size=640x360 exit=0
elyra proof_640x360_day.png vs mutated copy: FAIL diff_pct=6.2500% diff_pixels=14400/230400 size=640x360 exit=1
```
