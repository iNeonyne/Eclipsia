# Eclipsia reference-game studies and implementation ledger

This is the single durable record of game-reference research and the Eclipsia-specific lessons we have actually tested. References are learning material, not design templates. Do not copy proprietary art, code, characters, levels, music, dialogue or distinctive motifs.

## How to use this file

For each substantial task, first read skills/eclipsia_game_dev/reference-game-benchmarking.md and the relevant domain skill. Select three or more references where meaningful (one direct, one adjacent, one contrast), research independently, record observed facts vs interpretation vs hypothesis, prototype the smallest useful adaptation, test against the current Eclipsia baseline, and record adopt / iterate / reject / watch with evidence.

A source's publication date is not the date of the game build it describes. Record the platform/version and gameplay timestamp whenever available. Store facts with source URLs; do not rely on memory or generic "this game feels better" claims.

## Starting reference portfolio

| Game | Similarity to Eclipsia | Strongest study areas | Guardrails |
|---|---|---|---|
| Children of Morta | **Direct** — isometric pixel-art action RPG | pixel art and animation pipeline, biome identity, enemy/arena readability, Unity tooling, narrative/gameplay integration | Do not copy roguelite structure or assume pixel art is cheap; Eclipsia's world is authored and its scope is different |
| CrossCode | **Close systems reference** — 2D pixel action RPG | responsive action combat, movement, ranged/melee interplay, puzzle verbs, elemental interaction, dungeon pacing and progression | Camera/art perspective differs; do not import its large puzzle/gear system wholesale |
| Hyper Light Drifter | **Close feel/world reference** — top-down pixel action adventure | hit feedback, enemy role differentiation, combat fairness, regional palettes, landmarks, environmental storytelling and atmosphere | It is not isometric; do not copy its palette, sprites, motifs or minimal-story presentation |
| UNSIGHTED | **Close exploration reference** — 2D pixel action adventure in a ruined city | interconnected urban navigation, shortcuts, alternate routes, weapon/tool reuse and city discovery | Its ticking-life-force mechanic is not approved for Eclipsia; do not import it |
| Eastward | **Adjacent pixel-world reference** | layered towns, strong local identity, character density, decay/rebirth through place and visual storytelling | Not an isometric action-combat model; do not imitate its specific style or narrative |
| Breath of the Wild | **Macro-world reference** | landmark network, route legibility, readable geography and player-led discovery | Use principles only; its world scale and systemic scope are not Eclipsia targets |
| Elden Ring | **Macro-world reference** | regional identity, topographic composition, authored vertical layering and reward sightlines | 3D/large-scale game; adapt only principles, not its production or world size |

## First-pass research notes

These are source-backed hypotheses to guide hands-on study; they are not yet all validated by direct Eclipsia playtests.

### Children of Morta — closest production comparator

The developer's postmortem describes a high-detail pixel-art approach with varied background palettes, lighting/post effects and detailed animation. It also discusses a short 2D art pipeline, bespoke Unity editor tooling (including hierarchical state machines), asset/resource management, and a custom rendering pipeline. The same postmortem explicitly warns that high-resolution, hand-keyed animation and large character/boss counts created substantial art workload, and that UX clarity was noticed late and caused repeated redesign. Sources:
- Developer-authored postmortem (Nov 2, 2020): https://www.gamedeveloper.com/design/postmortem-children-of-morta
- Official store overview and genre/platform facts: https://store.steampowered.com/app/330020/Children_of_Morta/

**Eclipsia hypotheses to test**
- Build reusable Unity editor authoring tools only where repeated content/state complexity justifies the cost; begin with a small encounter/state authoring slice rather than an entire bespoke framework.
- Make animation effort a budgeted resource: hero/enemy/boss animation priorities should be tied to combat readability and character identity, not raw frame count.
- Validate HUD, skill feedback, onboarding and interaction comprehension with non-developers early instead of saving UX for polish.
- Keep environmental lighting restrained and test it at native pixel scale; do not let post-processing blur or overpower 2D pixel clusters.
- Preserve Eclipsia's open-world structure (canon §30, superseding §29 linear-with-branches): ordered main-quest chain inside one connected continent, diegetic soft gating; do not copy the game's roguelite/procedural room loop.

### Hyper Light Drifter — combat feel and storytelling through space

The game's creative director describes a combat goal of fast, hard-hitting but fair encounters, with responsive control/visual/audio feedback and enemies with distinct tactical roles. The same developer article describes regions using distinct palettes, landmarks, reactive wildlife and architecture to build atmosphere and convey buried history. Source (developer article hosted by PlayStation Blog, Mar 14, 2014): https://blog.playstation.com/?p=126359

**Eclipsia hypotheses to test**
- Every attack needs clear anticipation, impact confirmation, recovery and meaningful audiovisual feedback.
- Enemy groups should combine complementary roles, not just increase enemy count or HP.
- Give each Eclipsia region a deliberate value/palette identity and a few unmistakable landmarks.
- Use remains, props, architecture and landscape changes to communicate the aftermath of the divine war without long exposition.
- Preserve Eclipsia's more explicit story/cast structure; visual storytelling supplements dialogue rather than replacing canon.

### CrossCode — action-RPG verbs and puzzle/combat overlap

Radical Fish Games describes CrossCode as a 2D action RPG combining fast combat and physics with puzzle mechanics, character growth and a broad range of action options. Source: https://www.radicalfishgames.com/presskit/sheet.php?p=crosscode

**Eclipsia hypotheses to test**
- Prefer combat and exploration verbs that share rules: a crystal skill can have combat, traversal or environmental uses only when its telegraph and affordance remain obvious.
- Teach one mechanic safely, then combine it with enemy pressure and terrain in a later encounter.
- Build puzzle/arena spaces around clear feedback, precise collision and readable line-of-sight.
- Avoid adding puzzle complexity that does not deepen the current crystal-shard combat identity.

### UNSIGHTED — connected city and route discovery

The official store description highlights a ruined city, alternate route/shortcut discovery, above/below map layers, and reusing familiar weapons/tools in new ways. It also describes its real-time life-force countdown, which is **not** an Eclipsia design requirement. Source: https://store.steampowered.com/app/1062110/UNSIGHTED/

**Eclipsia hypotheses to test**
- Every optional route should have a visible promise and meaningful payoff.
- Settlements should connect districts, vertical layers, gates, underpasses, sanctuaries and outlying routes into a comprehensible network.
- Reuse unlocked traversal/combat abilities to reveal new routes only when the ability is already part of approved Eclipsia progression.
- Do not import a ticking NPC/player life clock or its associated urgency.

### Eastward — settlement character and environmental storytelling

Pixpil's co-founder describes Eastward's visual direction as a world of dense, distinctive places, urban decay and renewal, unique characters and colourful life despite a threatening environment. Nintendo's official developer interview (Nov 2, 2021): https://www.nintendo.com/en-ca/whatsnew/how-the-developers-began-making-then-remaking-eastward/

**Eclipsia hypotheses to test**
- Every town/district should have a reason to exist, a local visual grammar and details that show daily life, history and current pressure.
- A ruined place should show both the cause of decay and signs of adaptation/recovery.
- Population, architecture, trade routes and public spaces should vary by culture and geography; the world is not human-only.
- Maintain Eclipsia's darker atmosphere and combat readability; don't fill every screen with detail.

## Implemented lesson ledger

No new Eclipsia mechanic or production system is marked as adopted solely because a reference game uses it. Start recording completed studies below, with the exact Eclipsia revision and evidence before changing status to **adopted**.

| Study ID | Area | Reference(s) | Eclipsia adaptation | Status | Proof / revision | Revisit trigger |
|---|---|---|---|---|---|---|
| RG-001 | Combat feedback | Hyper Light Drifter, CrossCode, Children of Morta | Pending controlled comparison against current combat baseline | Watch | Not yet tested in Eclipsia | Next combat-feel/playtest task |
| RG-002 | Region and city morphology | Children of Morta, UNSIGHTED, Eastward, BotW/Elden Ring | Pending route/city benchmark against current West greybox | Watch | Not yet tested in Eclipsia | Next region/settlement task |
| RG-003 | Pixel-art animation effort | Children of Morta | Pending animation priority and readability audit | Watch | Not yet tested in Eclipsia | Next hero/enemy animation batch |
| RG-004 | Environmental storytelling | Hyper Light Drifter, Eastward | Pending battlefield/town visual-story pass | Watch | Not yet tested in Eclipsia | Next environment dressing task |
| RG-005 | Open-world scope/phasing (dense compact continent) | Genshin Impact, BotW, Elden Ring, Children of Morta, Hades | Density-math region budget, anchor:field ratio, West-template→replication sequencing, per-region device gates — see `~/workspace/your_files/studio-roadmap-benchmark/BENCHMARK.md` (2026-12-27) | Watch | Research only; no Eclipsia prototype yet, Gate 1A not passed | Planner ratification + West greybox dead-time/seam/device tests |

## Study record template

For each new study, append a row to the ledger and add a compact evidence block:

- **Study ID / date / Eclipsia revision:**
- **Problem and baseline:**
- **Reference games / version / platform:**
- **Primary sources and direct gameplay observations (timestamps where available):**
- **Observed facts:**
- **Interpretations and limitations:**
- **Eclipsia hypothesis:**
- **Smallest prototype / files and systems touched:**
- **Acceptance metrics / guardrails locked before comparison:**
- **Independent review and playtest results:**
- **Decision:** adopt / iterate / reject / watch
- **What changed in Eclipsia and why:**
- **Evidence path / commit / screenshot / test result:**
