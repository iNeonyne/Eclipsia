# Game Sprite Production

## Lock the look before building sets

- Lock one good keyframe first and get the user's look approval on it before producing direction sets, action sets or a full cast in that style. Copy the approved keyframe's style into later work instead of redoing full sets each cycle.

- Show the keyframe at the actual in-game cell size and in the game scene, not only as a large concept image. Fine detail that reads in a large concept can vanish at game size, and the user can only judge what they can see at the size it will be used.

- Offer two or three variants side by side when the user is choosing a direction, outfit, weapon or pose. Name what changed visually since the last version they saw, in one or two lines.

- Treat the user's look verdict as final. Artist review agents and validators inform the decision and never overrule it, and look or identity stays NOT RUN in every report until the user gives a verdict.

- Keep design locks in the project documents and re-read them before each batch. When a lock the team set itself, such as a colour count, a memory budget or a banned colour, starts hurting quality, say plainly that it is a chosen limit and raise or remove it rather than degrading the art to fit it.

## Produce in small verifiable batches

- Work one keyframe or one direction set per batch, small enough that a FAIL costs one batch and not a whole set. Keep weapons and other swappable parts on their own layers so later variants do not force a redraw.

- Ship each batch with a manifest that lists every file with its dimensions and hash, plus the checks the maker ran. Report each check as PASS, FAIL or NOT RUN with the defect named by file, and never upgrade a check that did not run.

- Attach the actual image files and the manifest in any handoff to a reviewer who cannot open local or unpushed paths. A path alone does not reach a reviewer who only has repository read access, so their checks must run on the files themselves.

- Ask a reviewing lane or collaborator which tools it actually has before assigning it checks. Route validator exit codes, engine captures and other checks it cannot run back to the producing lane, and record them as NOT RUN on the reviewing side.

- Test a new cleanup, slicing or palette tool on one sprite and show the before and after comparison before running it over a set. Respect a tool the user has rejected and do not reintroduce it in a later batch.

- Handle tool choice yourself. Search for, install and configure needed free tools without asking the user to decide, and ask first only for paid tools or exceptionally large installs.

## Keep proof honest

- Call an asset done only when it has a validator PASS, an independent conformance or artist review, integration in the game, and the user's own verdict. A candidate, however many cycles it survived, is never shown as done, and update cards show only assets that meet this bar.

- Keep makers from checking their own code. Independent review covers code and measurable conformance such as dimensions, palette membership, transparency and layer reconstruction.

- Prove performance and playability in the real renderer and on a walked playthrough without teleports or direct triggers. A static validator pass does not establish draw counts, frame rate, touch behaviour or route reachability, and device proof stays NOT RUN until it runs on a device.

- Target the user's actual device class without assuming the whole device budget is available. Prefer optimisation and streaming over a hard residency cap, and report measured numbers rather than a budget the team invented.

## Run the parallel studio

- Present research findings and workflow changes to the user first with a clear recommendation, and apply them only after the user chooses. Outside advice is input to weigh against the project, not a change to adopt silently.

- Split parallel work into named lanes with one owner each, such as sprite production and review or playbook work, and claim tasks on one shared roadmap so lanes do not duplicate each other. Update the roadmap every cycle.

- Keep handoffs short and complete. State the task ID, the current revision, what changed in a few bullets, the evidence files, the PASS or FAIL or NOT RUN verdicts with defects, and the next claimed task.

- Start the maximum number of independent lanes the work supports, and keep improvement loops running across cycles instead of stopping after one pass. When several subagent spawns fail to dispatch at once, check what is actually running before respawning, so a retry does not duplicate work that already started.

- Report progress as visible proof, not activity. Lead with the image, build or result, then gate status, what each cycle did, blockers, and an honest ETA for the milestone or chapter, including weeks when that is the truth.

- Include token use for the cycle and what remains in scheduled updates only when those numbers are actually measured. Say the figure is unavailable rather than estimating it.

- Stop all lanes when the user says stop, and confirm what stopped and what is preserved. Publish no build, release or asset push without the user's approval for that specific push, and never force-push.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Generate a detailed concept for portraits and dialogue separately from the gameplay sprite, since the two are judged at very different sizes and one asset rarely serves both well.

- Compare direction counts and camera angles with a rendered example in the actual scene before committing, because the right choice depends on how the sprite reads against the environment.

- Reuse a free base mesh or an existing approved asset as a starting point when hand-building from nothing is the bottleneck, and say so plainly when a direction is not improving.


## Eclipsia override: AI character pipeline (adopted 2026-12-29, user-approved)

Source method: YouTube `ftWQpHyWcVQ` "Create 2D Game Characters Using AI" — free method parts only. No paid VibeGameDev skills, no signup, no credit spend adopted. This section wins over generic/upstream text where they conflict. Coverage check: existing skills already had master/keyframe lock, 8 directions, chroma key, palette tools and image-to-video; the gaps added here are south-anchor order, neutral pose, pixel-grid guide, 5x2 canvas guide, frame-pick ratio and normalisation order. No duplicate skill created.

1. **South anchor first.** Generate/approve one south-facing (front, high top-down) anchor per character before any direction/action set. It is the identity master: proportions (~3.5 heads Elyra variant 3), outfit, palette, outline. User look verdict on the anchor before sets; candidate until then.
2. **Neutral pose rule.** Anchor in neutral standing pose: feet together-ish on one baseline, arms relaxed visible, no weapon, no floating crystals/shards in idle (A-114: one crystal blade, shards on attack only), cape/scarf settled. Dynamic poses break walk derivation — never anchor from an action pose.
3. **Pixel-grid guide.** Attach a black-and-white pixel-grid guide image at the target logical resolution when generating, to enforce pixel discipline. Grid is a guide, not proof: measure the returned art, never trust the model followed it.
4. **Directions NEWS then 8.** Derive N/E/W/S from the south anchor, then diagonals to 8 directions (mirror E/W family where design is symmetric; Elyra is symmetric). Shared landmark rows (head top, eyes, shoulders, waist, foot baseline) identical across directions; north view has no face.
5. **Idle/attack sheets: 5x2 canvas guide.** Use a 5 columns x 2 rows canvas guide for idle and attack keyframe sheets, one action family per sheet, wide slash trails/VFX kept out of the body sheet.
6. **Walk via image-to-video, frame-pick.** When a video route is approved: one clip per action/direction from the anchor, pick 8-12 clean frames from ~90, check loop seam, contact/pass phases, NEAR/FAR leg alternation. A duplicated half-cycle means regenerate, not ship.
7. **Normalisation pipeline (mandatory order).** Chroma background (magenta default; green/blue if design has purple/pink — Elyra purple: use green) -> background removal -> height correction to anchor height -> foot anchoring on shared baseline/root (never per-frame bbox bottom; keep intentional bob) -> slice/register -> palette-lock -> clean.
8. **Mixels warning.** AI "pixel-like" art (mixels, uneven pixel sizes, AA) is prototype-only. Beside Cainos it fails. Mandatory before candidate: Cainos palette-lock/clean — exact Cainos hex ramps (see studio style sheet), 1px outline at game size, binary alpha, no AA, nearest-neighbour only, proof beside real Cainos props at game size + greyscale. **Pixel Snapper banned** (Unfaker allowed).
9. **Credit routes gated.** fal.ai/Seedance, PixelLab, GPT Image, Nano Banana, Spriterrific etc.: exact cost + explicit user approval for that spend first. A configured API key is NOT consent. Free/local deterministic tools on existing frames first.
10. **Done bar unchanged.** Validator PASS + independent QC/artist review + integration + user look verdict. Makers never self-QC. Whole-sprite chibi, no parts/layers for Elyra/cast unless user reverses.
