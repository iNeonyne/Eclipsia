# Third-party material in this skill

Where the ideas in this skill came from, under what licence, and what
must not be reused. The merges recorded here were selective merges on
2026-12-26; licence status is per source listing, not per author —
the same author can appear below as both MIT and unverified for
different skills. The full per-merge ledger — every source, commit or
listing, what was taken, where it went and what was rejected — is in
`THIRD_PARTY_LEDGER.md`; open it when crediting, re-checking, updating
from or reusing a specific source.

## Default rule for every merge

Unless an entry in the ledger says otherwise: distilled ideas only, in
own wording, gaps only. No upstream text, code, art or examples were
copied, and no router, installer, plugin or orchestration machinery
was taken. Eclipsia canon and existing Eclipsia rules win any conflict
with a source. The one exception is the vendored code below.

## Vendored code: awesome-gamedev-agent-skills

The only third-party code in this skill, vendored 2026-12-26
(Eclipsia selective merge graft D).

- Source: local review copy at `~/workspace/gamedev-skills-review/repo`,
  commit `2edd54a2af7234030770e862b155057df79988be` (2edd54a).
- Licence: Apache License, Version 2.0
  (http://www.apache.org/licenses/LICENSE-2.0).
- NOTICE (verbatim from upstream):

  > awesome-gamedev-agent-skills
  > Copyright 2026 Abhishek Barali and the awesome-gamedev-agent-skills contributors
  >
  > This product is licensed under the Apache License, Version 2.0 (see LICENSE).

- Vendored in `scripts/`, each file carrying the licence/NOTICE header
  and a changes note; the only change is that header, no code changes:
  `check_unity_project.py` and `check_test_results.py` (from
  `skills/unity/unity-csharp-scripting/scripts/`) and
  `build_report.py` (from `skills/unity/unity-build-size/scripts/`).
  Audited before vendoring: Python standard library only, read-only,
  no network, subprocess, eval/exec or write paths; fixture-tested on
  synthetic inputs in /tmp (pass/fail/error exit codes as documented).
  Re-audit before updating any of them from upstream.
- Also distilled from it, own wording: template fields in
  `templates/` (asset manifest, encounter behaviour, quest dialogue,
  level-beat-map columns, `playtest-probes.md`, hold-gated
  `prototype-brief.md`); camera/assets/feel/UI and the systems batch
  into `design-specs.md`, `ui-systems-specs.md`,
  `unity-6000.3-notes.md` and `performance-and-packages.md`; and, in
  the sibling `game_making_workflow` skill, proof annotations,
  mutation check and iteration-budget/rethink rules.
- Not taken: router/installer, autonomous game-loop/Ultra/journal
  machinery, anything that builds or publishes, Godot patterns,
  orbit/FPS camera, 3D asset pipeline, Steam disclosure, gear/loot/
  rarity/pity, permadeath, branching-story dialogue, Yarn Spinner or
  a second dialogue system, FMOD/Wwise, NavMesh/behaviour-tree
  adoption, 3D/humanoid material, Unity 6.7-only material,
  store-publish flows, Godot/Unreal/Roblox specifics.

## Licence risk: what constrains reuse

Most sources are MIT or Apache-2.0 and were used for ideas only. The
categories below are the ones that limit what a later session may do;
per-source detail is in the ledger.

- **Copyleft — concepts only, no text or code taken:**
  thedivergentai/Game-Dev-Agentic-Skills (LGPL-3.0, streaming),
  skyfiredao/dreampowers (GPL-3.0, story), ADAM-0S/wayland-m3ta-0s
  (AGPL-3.0, world-building), jablonkai/skills Inkscape/FontForge
  (GPL-3.0, workflow ideas rewritten), Aptabase server (AGPL-3.0;
  SDKs MIT; self-host noted, not adopted), emdashsmoker
  `synth-ventriloquist` (own licence, GPL preset material; generic
  ideas only).
- **Conflicting licence — concepts only, no text:**
  fcsouza/agent-skills (repo MIT per GitHub API 2026-12-26, skill
  listings GPL-3.0). jwynia/agent-skills skills state MIT in
  frontmatter with no repo-level licence: generic ideas only.
- **Licence unverified — generic ideas only, nothing copied.** Do not
  copy text, code or art from these without verifying a licence first:
  TheOneKit (kit repos private), felixarvid2/claude-skills,
  cjdavis62/claude-creative-writing, coreymaypray, MinhLN1234/
  Claude-Cowork-Game-Studio, alpershin, DevForgeUnity/Bear Brown
  refactoring guides, Jakob Christensen sprite-shop, poorvith-mp
  (MIT reported, repo gone), cautiouskurns (both, upstream
  unavailable), aigamedev.ai, acpdk, npbuilds, AbyssalVoid-bit/
  World-Sim (NOASSERTION), TeeGeeDany/apodicticfork (NOASSERTION),
  ShiyangZheng/storyweave, handsomeboy990, klad-app/klad
  (NOASSERTION), ferroxlabs, sethmblack, hadan8977, amey-thakur,
  tykisgod, modsetter, the three combat-gap SkillMD listings
  (gdfsdjj145, rondorkerin `combat-design`, gabrielmoreira
  `tune-enemy-ai` — distinct from their MIT sources in the index),
  downbelowdotxyz, ericrisco `gamedev-pathing`, danicat, codepawl,
  natea, the mengto/dominicbytes batch-3 listings (distinct from
  MengTo MIT and dominicbytes' MIT-stated accessibility listing),
  the batch-1 telemetry/cloud/gamepad SkillMD listings, cutscene and
  VFX SkillMD listings, gustavolr548, eetu (licence null),
  hasbiasyadiq, tinh2, jasonkneen, the 2D-sweep unverified list,
  Yuki001/game-dev-skills (treated as all-rights-reserved), and the
  hit-feel unverified list. Unity-Technologies TMP and RuleTile
  skills: licence unclear/Companion-NOASSERTION, API facts only,
  verify before copying any text.
- **Reviewed and rejected, nothing taken:** stanestane fairness/
  attribution audits (PolyForm Noncommercial, not a free licence for
  this use), trailofbits property-testing (CC-BY-SA-4.0),
  openai/plugins android-performance (no licence),
  jacob-balslev property-testing (NOASSERTION), geekkingcloud
  `eldritch` and Lovecraft-register models, peterbamuhigire
  unity-mobile (duplicate), idocohen560/a5c-ai/datnt-cell
  Cinemachine/Timeline skills, and live-service sources (natea,
  bindaksu liveops) used only to record that multiplayer,
  leaderboards, seasonal/battle passes, FOMO events and live-ops
  calendars are out of scope.
- **Candidates noted, not adopted or imported:** Kenney Input
  Prompts + Pixel (CC0 glyph source), SuperTiled2Unity (MIT
  importer), NVJOB 2D Set (MIT stated, Built-in reference only),
  Sentry Unity SDK (MIT client; hosted SaaS and FSL server
  rejected), GlitchTip (MIT per secondary comparisons; spike
  required), flightbox (Apache-2.0, spike only), ACRA (Apache-2.0,
  reference only), FsCheck/CsCheck (property-testing candidates,
  need a tool-evaluation ticket), Timeline package (not in manifest;
  needs ticket and Neonyne's go). Unapproved or paid Unity packages
  (Wwise, Sentry, UniTask, Animancer, FlowCanvas, MemoryPack,
  PrimeTween, VContainer, Behavior Designer, GAS) need tool
  evaluation and Neonyne's go under the free-only rule.
- **Official docs, facts only, no text copied:** Unity docs
  (6000.0/6000.3, Input System, Cinemachine 3.0 Timeline, custom
  update manager, batching/shader variants), Unity Built-in
  Sprites/Default shader source (MIT notice in header) as contract
  reference, Tiled docs, Android/PGS/Auto Backup docs, Android
  Developers Vulkan/API-36 posts, Xbox Accessibility Guidelines and
  Game Accessibility Guidelines.
- **Local apps pipeline** (`~/workspace/tools/APPS.md`, no skill text):
  inklecate MIT, scrcpy Apache-2.0, gitleaks MIT, spright GPL-3.0
  tool-only, astcenc Apache-2.0, jsfxr Unlicense, uv MIT/Apache-2.0.

## Source index by destination

Licence and short commit where the ledger records one; full entries,
URLs and rejection lists in `THIRD_PARTY_LEDGER.md`. Sources credited
once here fed several merges (scenario-labs, MengTo, claude-dev-suite,
jammyfu, Nice-Wolf, kyh/vibedgames, melodic-software, gabrielmoreira,
bindaksu, 0xheycat, xingfanxia, cmdkvn/gamestack, ericrisco).

- **Design, camera, systems, UI** (`design-specs.md`,
  `ui-systems-specs.md`, `SKILL.md`): awesome-gamedev-agent-skills
  (Apache-2.0, 2edd54a); Serion89/gamedev (MIT, 60c0b9d, screenshot
  iteration method); byandresfe/game-ui-ux-pro-max (MIT, e131cc1;
  frameworks it cites — Hodent, Swink, Game/Xbox Accessibility
  Guidelines — credited as its sources, not reproduced);
  simota/agent-skills `glance` (MIT, e91d5bc); TheOneKit and
  felixarvid2 (unverified, above); Dragoon0x/everything-design-taste
  (MIT, ee524d7); SkillMedev/design-system-builder (MIT, b4cc19b);
  jammyfu/open-game-skills (MIT, cdd133e; also streaming, cloud-save,
  status/enemy/hitstun); kyh/vibedgames onboarding and animation
  (MIT, ba013cd); rondorkerin/gamestack difficulty (MIT, 0419358);
  genex-games/genex-desktop (MIT, 7eb13fa); JosiahSiegel modding
  (MIT, 5a1b112); flxnsee/gamedev-toolkit localization (MIT,
  954a30b, into `localization-merge.md`); tjboudreaux/cc-plugin-
  unity-gamedev (MIT per listings, pooling/profiling/uGUI ideas).
- **Level, streaming, isometric** (level_design skill,
  `isometric-merge.md`): Nice-Wolf-Studio/unity-claude-skills (MIT);
  jammyfu world-streaming (MIT); thedivergentai (LGPL-3.0, concepts
  only); scenario-labs world-building (MIT, 2089362);
  0xheycat/isometric-game-skills (MIT); claude-dev-suite tile-design
  (MIT, fd177d0); faustobdls/pixelfx_iso (MIT, 6ea0fed). Streaming
  material is technical loading only — Eclipsia is linear with
  branches in wide-linear areas, not open world. Tiled is canonical
  map authoring.
- **Lore, story, dialogue, quests** (`lore-writing.md`, text only, no
  voice acting): bybren-llc/story-systems-template (MIT, 849d1e3);
  cmdkvn/gamestack (MIT verified, dialogue review and balance review
  41716ae; supersedes the earlier unverified note);
  simonediroma/claude-ghost-writer (MIT verified);
  xingfanxia/AX-skills (MIT verified); ericrisco/rsc-harness (MIT,
  2a1b254); mtarcure/claude-vibe-squad (MIT, 5392a48);
  magnus919/agent-skills (MIT, 0c4855f); danjdewhurst/story-skills
  (MIT, 3a1615f); arjun988/blender-skills cosmic horror (MIT,
  7b6c2b1); nafiz530/SkillShelf-Labs naming (MIT, fca0630);
  calliope-editor/writing-skills (MIT, 2fad031);
  revfactory/harness-100 game-narrative (Apache-2.0, adcb027);
  plus the unverified/conflicting/copyleft writing sources above.
- **Encounters, combat, balance** (`encounters-balance-merge.md`,
  `gap-skills-merge.md`): MengTo/Skills (MIT, e822e1e);
  bindaksu/gamedev-skills (MIT, 1ec60d3, plus game-feel/campaign
  listings stated MIT); bunhine0452/ai-game-designer (MIT, 44eeda0);
  kyh/vibedgames game-balance (MIT, de5d148); omer-metin/
  skills-for-antigravity combat-design (Apache-2.0, e8dcf4e);
  daphne-capital/OpenGames (MIT); DynamicDevices playtesting (MIT,
  974854c); tipoLi5890/game-studio (MIT, d1870c7); plus unverified
  gap/combat/hit-feel sources above.
- **Pixel art, characters, vegetation, VFX, soundtrack**
  (`model-pixel-merge.md`, `character-design-merge.md`,
  `pixel-design-deep-merge.md`, `vegetation-merge.md`,
  `vfx-deep-merge.md`, `soundtrack-deep-merge.md`,
  `2d-skills-merge.md`): cayden970207/nb3-pixel-character-craft and
  lostheart/pixel-world-hybrid-craft (code/docs MIT, art CC0-1.0;
  demo/sample art excluded); rehan-remade (MIT), SamuelAsherRivello
  (MIT), glt258/anime-character-director (MIT, b64385f),
  aicodedecode/awesome-muse-skills (MIT for originals in `skills/`;
  curated imports keep their own licences), ehartye/agent-sprites
  (MIT), Tolgrim-arch/PixelAI-Tools (MIT, 893a360),
  nativejie/pixel-stack-skill (MIT, 43e034f),
  khalil852/godot-pixel-studio (MIT, 78a2edb), melodic-software
  pixel-art animate/vfx/ui (MIT, f2e8c11), trp27/AbsolutelySkilled
  (MIT, 64c2070), ervareza/agent-skill-pixel-art (MIT, c56b620),
  Gamezxz/pixel-art-studio (MIT, f8c2466), willibrandon/pixel-plugin
  (MIT, dee3506), gabrielmoreira/agent-skills-mirror (MIT, cutscene
  and vegetation), majiayu000/claude-skill-registry music (MIT
  verified), claude-dev-suite 2D tooling/animation/physics/lighting
  (MIT verified), fangdididi/pixel-pass (MIT), TristanUlrich/hashfont
  (MIT; bundled fonts keep their own licences), event4u-app/
  type-design (MIT), twglhk ui-craft (MIT),
  gvastethecreator/build-game-ui-kits (MIT code, art rights separate,
  scripts flagged — audit before running), terminalskills tiled
  (Apache-2.0), 0xDarkMatter isometric-ops (MIT frontmatter); plus
  unverified pixel/vegetation/soundtrack sources above. Paid
  generation (Nano Banana/NB3, Celgrid credits, fal) rejected
  throughout; Sculta/Blender are not the production pipeline.
- **Coding, performance, tech batches** (`coding-skills-merge.md`,
  `performance-and-packages.md`, `unity-6000.3-notes.md`,
  `batch1-tech-merge.md`, `atmosphere-input-audio-merge.md`,
  `cutscene-merge.md`, `device-evidence-and-property-testing-merge.md`):
  scenario-labs/skills (MIT; architecture, mobile 2089362, VFX,
  world-building); IdoCohen560 and devdavv Unity debugging/input
  (MIT); yonatangross/orchestkit (MIT, 75ca054); snapss-dev/
  grotto-skills (MIT verified); adevra unity-shader-agent-skills
  (MIT per repo search, URP parts rejected); Google
  play-games-plugin-for-unity (Apache-2.0 verified);
  ibrohim1234567881717 (MIT declared); android/skills profiler
  (Apache-2.0, c3391a1); nWave-ai/nWave property testing (MIT,
  1b94bac); plus unverified coding/atmosphere/batch-1 sources above.
- **Planning** (`../game_making_workflow/planning-roadmap-merge.md`):
  poorvith-mp and cautiouskurns (unverified, above).
- **Top-shortlist sources** (destinations in ledger): Scenario Labs,
  MengTo, tea-x-random, claude-dev-suite, Nice-Wolf, Firzus (pin
  commit, snapshot moved), ericrisco, JCreatesGH, Donchitos Claude
  Code Game Studios, bilgehandk Unity-GameDev-Skills (@03f38c8) —
  all MIT, no code/assets/router/paid/IAP/ads taken.
- **Final gap audit sources**: jammyfu status/enemy/hitstun (MIT),
  lx-wnk ui-motion (MIT stated), dominicbytes accessibility (MIT
  stated, scripts not run/copied), bbjson component-exposure
  (Apache-2.0 frontmatter, no scripts used), plus unverified
  listings in the ledger.

## Rejected across merges

Recorded so they are not re-proposed as if new: routers, installers
and plugin/orchestration machinery; paid tools, packs, credits and
AI-generation backends; gacha, rarity, loot, pity, monetisation,
IAP, ads, retention/live-ops; gear/inventory-compare and
classes/equipment; permadeath, lock-on, parry, stamina, Souls
lethality, style meters, auto-battle/auto-cast; branching story,
multiple endings, Yarn/Twee/articy or a second dialogue system;
voice acting and synthetic dialogue; FMOD/Wwise; URP/HDRP, Shader
Graph/VFX Graph routes for this Built-in RP project, 3D/humanoid
pipelines, skeletal/IK rigging for the cast; Godot/Unreal/Roblox/
Phaser/RPG Maker specifics; Firebase/GameAnalytics/Unity Analytics
and metered backends (UGS, PlayFab); store-publish and console-cert
flows. Per-source rejections are in the ledger.

## Adding a new source

Record it in `THIRD_PARTY_LEDGER.md` with source, licence as actually
checked (say "unverified" when it is), commit or listing, what was
taken, where it went and what was rejected; then add it to the index
above, and to Licence risk if it is copyleft, conflicting, unverified,
rejected or only a candidate. Anything vendored as code gets its
licence and NOTICE in this file, not only in the ledger.

## Detail Files

- `THIRD_PARTY_LEDGER.md` — full per-merge provenance for all
  2026-12-26 selective merges: every source with licence, commit or
  listing URL, ideas taken, destination file and rejections,
  including superseded notes. Open with `muse.read` when crediting,
  re-checking a licence, updating from upstream, or deciding whether
  a specific source may be copied or reused.

## SkillMD vet 2026-12-27 (Neonyne: take a look at SkillMD)
Own wording, gaps only. No install, npx, MCP, router, scripts or text copied.
- fangdididi/pixel-pass (MIT verified GitHub; SkillMD CAUTION, executes scripts — script not adopted/run): pass-card fields, severity check taxonomy (tick-uneven, loop seam/double, drift, low-read contrast, half-alpha, off-palette nearest), script-vs-visual verdict separation → `2d-skills-merge.md` audit section. Already held: three-way audit, pass ledger.
- edemaistre/unity-2d (licence unverified on SkillMD/upstream; CAUTION, executes scripts + reads secrets — toolkit/scripts rejected): generic ideas only — atlas judged by bound textures/memory not batches, shimmer judged in motion, GUI-editor state read back, upstream URP/mac numbers re-measured before use → `performance-and-packages.md`. URP/platformer/lights wholesale rejected (Built-in RP).
- notque/game-dev (MIT, notque/vexjoy-agent; CAUTION, executes scripts): batch diagnosis branches on exit code, licence exit 198 route, one Editor per project → `unity-6000.3-notes.md`. Rejected: router/bundle, Phaser/GM modes, paid AI sprite/asset backends, Sculta/3D routes; design/pipeline content already covered.
- mkurman/pixel-art-sprites (MIT, SkillMD PASS): no merge — low-res palette/dither/walk-cycle/tileset content already in `pixel-design-deep-merge.md` at Eclipsia's 256 PPU standard; companion-check shell listing + npx install instruction rejected.
- claude-dev-suite/gamedev-2d-art-tools (MIT, docs-only PASS): no merge — tool list already decided (LibreSprite/Tiled/Krita/Inkscape, APPS.md); paid Aseprite/Spine/TexturePacker/Tilesetter and LDtk routes rejected, other claude-dev-suite parts already merged 2026-12-26.
