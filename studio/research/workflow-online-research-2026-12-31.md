# Online workflow research — games, tools, skills (2026-12-31)

Owner: look online to improve workflow, skills online too. Research
similar games first, free only, money excluded, cherry-pick needed/not
covered, licence checked, no whole packs. Base SHA `8f909f34`.
Nothing installed in this lane; script-bearing finds need audit first.
Chapter 1 NOT READY, Slice NOT PASSED, final art 0, POCO NOT RUN.

## Adopt — games/workflow lessons (gap layer only)

1. **Per-map look preset + sprite readability floor** (Octopath per-map
   post, Live A Live emissive-to-lit sprite ratio + per-map brightness,
   blob shadows indoors). One versioned preset per map/state
   (sunset/day/night/interior): sun, ambient, fog, exposure, grade,
   vignette, glow threshold, sprite brightness floor. QC: 3 fixed
   captures per map at game size, sprite never muddy/blown.
2. **Parametric style-kit JSON for props** (packsmith pattern, MIT;
   Blender Geometry Nodes GPL fallback, output ours). One style.json
   (palette ramps, facets, chunkiness, roof pitch, trim, glow) + seed
   regenerates whole Briarford kit variants + collider + contact sheet.
   Cherry-pick idea into own Marmor/ArrayMesh generators; audit/pin
   before any dependency, no CDN build dependency.
3. **Billboard contract** (Octopath paper problem): Y-billboard, feet
   pivot, alpha-scissor shaped shadow, locked texel density, tested
   camera yaw/pitch envelope. QC at envelope extremes, sunset backlight.
4. **Fake tilt-shift first on Mali**: narrow FOV, raised tiers, warm
   fog, vignette, emissive windows; real DOF/glow A/B behind POCO gate.
   Order: fog/vignette/grade, emissive+blob, glow low, DOF last.
5. **Interior sprite-size compensation + tiered maps**: same screen
   sprite size indoors/outdoors (±5% QC), back tiers raised.
6. **Eastward split-pieces as generator contract**: roof/wall/trim/
   glow/sign/clutter layers, auto-normal from geometry, warm-shadow
   ramp (indigo/teal/plum, never dead grey). Reject hand bump/6yr cost.
7. **CrossCode data/height separation**: visual diorama vs clean
   authored walkable height with ledge/stair/bridge tags; data resources
   async per map. Prevents pretty-but-unclimbable steps.
8. **Sea of Stars irritant pruning checklist** per system before build;
   reject 5yr custom lighting cost.
9. **Hyper Light fairness**: dumb individual enemy, puzzle group,
   silhouette tells, resource recharged by risky verb.
10. **Chained Echoes combine-early**: playable combined build early,
    reference from memory not copy, temporal proof per feature.
11. **Learning loop upgrade**: every QC fail ends in validator check,
    calibration example, style-kit parameter change, or explicit
    taste-only owner verdict; blind A/B candidate vs reference.
12. **hd2d-game-workflow templates audit only** (MIT): Y-billboard/
    normal/rim shader ideas rewritten own way; reject whole import and
    AI-video asset route. HD-2D is Square Enix trademark, descriptive
    use only, no branding.

## Adopt — free tools (fills real gap)

| Tool | Licence | Gap / integration |
|---|---|---|
| gdtoolkit gdlint/gdformat | MIT | GDScript lint gate in Lefthook/CI, format --check only |
| actionlint | MIT | workflow YAML errors before push, shellcheck run blocks |
| Khronos glTF-Validator | Apache-2.0 | mechanical GLB gate JSON report before QC |
| glTF-Transform | MIT | inspect/dedup/prune audit; no Draco/KTX2/meshopt output until Blazium import proven |
| oxipng | MIT | lossless PNG on export copies, avoid --alpha |
| Godot Universal SpritePacker | MIT | atlas to native AtlasTexture/SpriteFrames; disable trim for 160-cell characters |
| Material Maker | MIT | parametric prop material families, version graph, regenerate variants |

**Blazium CI warning:** stock Godot CI images/actions ship Godot
editor/templates, wrong for Blazium pin. Borrow workflow shape only;
pin Blazium editor + matching export templates, run gdUnit via pinned
binary. https://blazium.app/migrate

Trial: SpriteFusion Sprite Normals (MIT, batch normals vs Laigter A/B,
young v0.1.0), ProtonScatter (MIT addon, demo textures not
redistributable, bake MultiMesh, POCO proof), godot-stagehand (MIT,
running-game automation/screenshot-diff, beta, verify Blazium 0.9,
dev-only localhost, exclude exports), FuncGodot+TrenchBroom deferred.

Reject: GUT duplicate, paid TexturePacker/SpriteIlluminator/Aseprite,
free-tex-packer unmaintained, gltfpack overlap, Gaea fights authored
settlements, Holo Forge CAD overkill, SpriteKiln GPL heavy ComfyUI
duplicate, extra normal web tools.

## Adopt — skills online (cherry-pick, audit first)

Local coverage checked: 55 custom skills, blazium-* x10, sprite/QC/
playtest deep and Eclipsia-specific; generic online skills weaker.

- **fangdididi/pixel-pass** (MIT, script-bearing Python stdlib, audit
  first): adopt checks into art-qc/sprite validator — loop-double
  frames, tick timing 24fps judder, near-twin colours, pre-scaled
  blocks, speckle, silhouette contrast, SHIP/FIX/BLOCK.
- **NHTanvir/godot-game-skills tscn_check.py** (MIT, script-bearing,
  audit first): scene paths/ids/parents/signals text integrity into
  blazium-testing CI. Reject rest as duplicate/below bar.
- **GodotPrompter localization** (MIT, markdown): park until EN+AR
  decision, then cherry-pick for Arabic RTL gap.
- **awesome-gamedev-agent-skills** (Apache-2.0): only game-ai and
  godot-tilemap if triggered; reject pack/router duplicates.

Reject: vl4dt/shihabshahrier/t0nn1x generic Godot skills duplicate
blazium-*, PixelForge procedural scripts overlap, Aseprite MCP wrong
editor, browser/Three.js QA wrong platform, duplicate testing skills.

## Order

1. CI gates gdlint+actionlint, Blazium-pinned CI shape.
2. GLB gate validator+inspect before QC.
3. SpritePacker no-trim + oxipng, Sprite Normals A/B, pixel-pass and
   tscn_check audit lanes.
4. Per-map look preset + style-kit JSON + billboard contract proofs.
5. Material Maker/ProtonScatter/stagehand trials with POCO proof.

Sources: links in lane reports; key: packsmith
https://github.com/maku85/packsmith , hd2d-game-workflow
https://github.com/oldthiefofwf-sys/hd2d-game-workflow , gdtoolkit
https://github.com/Scony/godot-gdscript-toolkit , glTF-Validator
https://github.com/KhronosGroup/glTF-Validator , glTF-Transform
https://github.com/donmccurdy/glTF-Transform , oxipng
https://github.com/oxipng/oxipng , SpritePacker
https://github.com/Donitzo/godot-universal-spritepacker ,
pixel-pass https://github.com/fangdididi/pixel-pass/ ,
godot-game-skills https://github.com/NHTanvir/godot-game-skills .
Licences re-verify at install, pin versions, retain notices.
