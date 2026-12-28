# Elyra from VRoid base — candidate start build

> **Historical candidate description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Wording below (incl. any skin-hands mention) describes this older candidate, not the current lock.

Downloaded 2026-12-28, no paid/signup.

## Licence log
- VRoid Base Female (`downloads/Base_Female.vrm`, from OpenGameArt `base_female.zip`): VRM metadata `licenseName: CC0`, author VRoid Project, allowed/commercial/modification/redistribution = Allow. 14,804 tris, 83 Blender bones (54 humanoid), 15 blendshape groups. SHA-256 `1995f174f6c8f2211f3c56c9e5fe4f9daf27ee5e648f129479582a259238149b`.
- Sendagaya Shibu (Darkness) (`downloads/Darkness_Shibu.vrm`, madjin/vrm-samples mirror of pixiv beta sample): VRM metadata `licenseName: CC0`, allowed/commercial/modification = Allow. 33,758 tris, 149 Blender bones (54 humanoid + hair/skirt spring bones), 15 blendshape groups. SHA-256 `0b50573d2d054d98c0a6fc5a5ce872e1b2c8bff8718476ff72a9a68c48674fd8`.
- pixiv FAQ lists base models + beta AvatarSamples under CC0 models. Caveat: general VRoid Studio guidelines say current provided base content is not CC0; these specific older sample files carry CC0 metadata. Keep this log with the assets; re-verify before commercial release.

## Elyra build
Built on Darkness (black-dress/hair quality), Base Female kept as clean cast template.
- Recoloured textures: white/silver bob, red iris, black-violet dress with violet/gold floral, black stockings/shoes, skin hands/face kept.
- Added: black cloak + purple lining (chest/hips gradient weights), purple scarf + tails, gold halo, gold ear units, red chest gem, pauldrons, boot trim, 12 separate white crystal shards.
- Rig retained: 149 bones. Added idle/walk/dash actions (arms-down pose).
- Export: `elyra_vroid_base.glb` 9.5 MB, 38,148 tris, 28 meshes, 1 skin/149 joints, 15 images, animations dash/idle/walk. GLB JSON parse verified.
- Source: `elyra_vroid_base.blend`, reproducible `build_elyra.py`.

## Limits (candidate, not final)
Dress floral pattern still visible; scarf/pauldrons chunky; boot trim rings float; no damage state; no cloth/spring tuning in Blazium; height ~1.65 m (scale to Elyra later); texture count/size not mobile-optimised; Blazium import, in-engine capture, device/FPS NOT RUN. Neonyne look verdict pending.

## v4 improvement cycles (2026-12-28, concept = goal, Playbook 02 clothing/hair/VRoid)
Design + technical + independent reviewer agents critiqued v1; maker iterated v2→v3→v4.
- Floral dress repainted void-black armour; skirt/sleeves slimmed, skirt fold ripple geometry.
- Cloak: two asymmetric folded panels, tattered hem, purple lining offset surface, gold eclipse back emblem, purple back ribbon.
- Scarf: 3 wraps + long folded tattered tails. Pauldrons: layered plates + gold studs (was balls).
- Armour: bone front panel + gold trim/bands/diamond, belt, tassets, chest plates, arm guards + gold bands, thigh boot shafts/cuffs/knee plates/seams.
- Segmented thin gold halo, smaller ear units + red gems, blue eyelash/eyeline/brow materials cleaned to dark.
- 12 faceted white crystal shards (elongated octahedra, separate nodes), scaled to ~1.79 m.
- Dialogue density: `elyra_dialogue.glb` (= v4) 96,638 tris, 79 meshes, idle/walk/dash, 149-bone skin.
- Gameplay density: `elyra_gameplay.glb` 51,507 tris (decimate 0.45 hair/body, 0.55 rest; face/shards intact), idle/walk/dash.
- Scripts: `improve_v2.py`, `improve_v3.py`, `improve_v4.py`, `make_gameplay.py`. Previews `elyra_v4_preview_*.png`, contact sheet `elyra_v4_contact_sheet.png`.
- Limits: candidate not final; scarf still high, cloak back still slab-like, dress still A-line vs concept fitted/slit, shards pale on light bg; Blazium import/in-engine/device/FPS NOT RUN; licence re-verify before commercial release.

## v5-v9 shape-first cycles + textures (2026-12-28)
- Playbooks 02/12/31/41: concept exact goal, canon white shards. Design + independent reviewer: v4 FAIL texture, v6 FAIL/HOLD (torso/scarf/cloak/arms).
- Shape cycles v5-v8: fitted waist/slit, bare upper arms + detached sleeves, small gold shoulder ornaments, asymmetric scarf (one back tail), narrower folded cloak/lining inside, pointed bone panel, slimmer thigh boots/heels, asymmetric bob/jaw, segmented halo, faceted 12 white shards.
- v9 textures after shape cycles (candidate, shape gate not independently passed): self-generated cloak/scarf/armour/bone/crystal/gold textures + bump, dress gold filigree, hair strands.
- Dialogue `elyra_v9_dialogue.glb` 100,642 tris; gameplay `elyra_v9_gameplay.glb` 53,790 tris; both idle/walk/dash, 12 shards, 21 images. Source `elyra_v9_textured.blend`, scripts improve_v6/v7/v8_shape.py, texture_v9.py, make_gameplay_v9.py.
- NOT RUN: Blazium import/in-engine/device/FPS, walk/dash deformation review, Neonyne look verdict. Candidate not final.

## v10 texture pass (2026-12-28, concept palette, Playbooks 04/54/30)
- Palette-locked self-generated textures (concept hex Bone/Void/Purple/Scarf/Gold/Eye; canon white shards). No external/free texture used: generic CC0 photo textures clash with pixel style/palette, self-generated is licence-clean and better fitting.
- Cloak void-black violet shadow bands + sparse stars; scarf/lining deep violet weave/fold bands (checker removed); armour panel seams + sparse gold diamond filigree; bone ceramic warm bone + gold motif; gold brushed ramp; white crystal lavender facet edges + stronger emissive; hair slick strand bands lavender-grey shadow to white; dress void + gold filigree/purple gems; shoes gold trim; iris red ramp saturated.
- Closest sampling on ElyraTex, clustered texels, roughness/metallic/emissive finish per material.
- Dialogue `elyra_v10_dialogue.glb` 100,642 tris; gameplay `elyra_v10_gameplay.glb` decimated; source `elyra_v10_textured.blend`, scripts `texture_v10.py`, `make_gameplay_v10.py`, textures in `textures_v10/`, previews `elyra_v10_preview_*.png`, contact `elyra_v10_contact_sheet.png`.
- Candidate not final; shape defects remain (hair helmet/slick team separate, scarf/cloak simple, shards pale on light bg). NOT RUN: Blazium import/in-engine/device/FPS, deformation review, Neonyne look verdict.
