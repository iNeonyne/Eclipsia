# Millow / Ford candidate 8-dir idle+talk cycle18 (maker lane, evidence only)

No git/commit/push, no integration, no `game/` or `art/` writes. All output in
`studio/evidence/cast-millow-ford-cycle18/` (builder `build_candidate.py`,
metrics `audit.json`). Candidate art only; **look verdict = Neonyne**;
independent code QC owed (maker never self-QCs).

## Design (per cast-gaps-cycle16 spec)

Identity is **not invented**: front masters are the existing authored sprites
(`art/char-scale-256x384/normalized/{millow_repairer,ford_trader}.png`, from
the cast-elyra-style cut; sha256 in `audit.json`). Cycle16's "no base sprite"
meant no cast8dir set — the single-frame identity art already existed.

- **Millow Repairer** (spec 1.70 m, apron+pack): grey apron over cream shirt,
  tool belt with hanging tools/keys, wrench in right hand, tool satchel,
  green neck scarf, brass ear device, brown hair/boots. No cap (kit spec said
  cap; authored master has none — flagged for look verdict, not redrawn).
- **Ford, Travelling Trader** (spec 1.74 m, pack+scarf): hooded green cloak
  (kit spec: hat + rust cloak — authored master differs, flagged), big
  bedroll/pot pack, brass balance scales in left hand, pouch + blue pendant.
- No black/purple/white-hair (Elyra's, Playbook 31): respected by masters.

Front animation authored procedurally, feet anchored at ground_y 368,
nearest-neighbour row-warp with height falloff (same family method as Alba's
cycle2 bob/sway frames): idle 4f breath (dy 0/-2/-4/-2), talk 6f nod+sway
(dy/dx keys in builder). Opaque dithered contact shadow ellipse (adds no
semi-transparent share). 8-dir reads via cycle3 `directional()` verbatim
(se/e squash+lean+side-shade, ne/n back-graded with flat hair mass, sw/w/nw
mirrored — wrench/scales flip hand on west dirs, known derived-art limit,
same as cycle3–5 sets). `idle_s_0` opaque body pixel-identical to master
(verified in builder).

## Deliverable (cast8dir shape, drop-in when integrator lands it)

Per id: `candidate/frames/<id>/{idle8,talk8}/` 80 frames 256×384
(`idle_<dir>` 4f @6fps + `talk_<dir>` 6f @8fps × 8 dirs, loop),
`candidate/atlases/<id>_cast8dir_atlas.png` 2048×3840 (Millow 642 KB,
Ford 892 KB, 256-colour palette) + `<id>_cast8dir_spriteframes.tres`
(16 anims, integration `res://assets/characters/cast_ch1/` path),
`candidate/contact_sheet.png`, talk_s + rotating-8dir GIFs per id.

Measured (`audit.json`): Millow figure_px **325** (body bbox x42–213, top 43;
spec expectation ≈300–320, +5 over — master kept unrefit, look call),
Ford figure_px **313** (x4–252, top 55; min right pad 3px in talk sway,
left pad 4px). Max bbox bottom 378 (dither shadow below feet line, family
precedent Alba 384).

Integration (integrator, not done): copy atlas+tres to `cast_ch1/`, set
`npc_sprite_layer.gd` SPECS rows `path` to the tres, `figure_px` 325/313,
`facing_mode: "flip"` → `"sector8"`; kit body then hides on bind.

## Validator (honest FAIL, inherited classes only)

`tools/studio/sprite_validator.py <idle8 talk8> --tier npc`, 80 files/id,
exit 1, **VERDICT FAIL both** (`validator-<id>.log`):
- semi-transparent share >5%: 80/80 per id — inherited master fringe
  (Millow master 10.2%, Ford 7.3%; Alba master 15.2% for scale).
- batch: talk dirs beyond {s,se,sw} flagged extra ×6/id — 121 §3 subset vs
  cast8dir runtime contract tension; identical to landed alba/nia/maren sets.
- WARN ×8/id: idle frame1 == frame3 (symmetric breath loop, intentional).
- No padding/feet/opaque/identity-colour FAILs. No new failure class.

## Verdicts

- Candidate sets: **PASS as candidate** (80+80 frames, 16 anims/id, atlas
  2048×3840, s-body identical, spec shape) / **validator FAIL** (inherited
  classes above) / look, in-engine, device, playtest: **NOT RUN**.
- Identity divergences from kit spec (Millow no cap; Ford hood+green cloak
  vs hat+rust) are pre-existing authored-master choices — Neonyne look call.
- Integration: **NOT RUN** (explicitly out of scope this lane).
