# Game Sprite Production

## Lock the look before building sets

- Lock one good keyframe first and get the user's look approval on it before producing direction sets, action sets or a full cast in that style. Copy the approved keyframe's style into later work instead of redoing full sets each cycle.

- Anchor a character front facing first, as the identity master for proportions, outfit, palette and outline, in a neutral standing pose on a shared foot baseline, with no weapon or floating effects in idle unless the design lock says otherwise. Dynamic action poses break walk and direction derivation, so never anchor a set from one.

- Derive cardinal directions from the anchor before diagonals, keep shared landmark rows for head, eyes, shoulders, waist and foot baseline identical across directions, and mirror a side family only where the design is symmetric. A back view carries no face.

- Show the keyframe at the actual in-game cell size and in the game scene, beside existing approved art at the same scale, not only as a large concept image. Fine detail that reads in a large concept can vanish at game size, and style fit can only be judged in context.

- Offer two or three variants side by side when the user is choosing a direction, outfit, weapon or pose. Name what changed visually since the last version they saw, in one or two lines.

- Treat the user's look verdict as final. Artist review agents and validators inform the decision and never overrule it, and look or identity stays NOT RUN in every report until the user gives a verdict.

- Keep design locks in the project documents and re-read them before each batch, including camera angle, art source, tool bans and reversals, and the current quality bar. A lock, ban or bar from an earlier direction is stale until you confirm it still stands, so never carry one forward silently.

- When a lock the team set itself, such as a colour count, a memory budget or a banned colour, starts hurting quality, say plainly that it is a chosen limit and raise or remove it rather than degrading the art to fit it.

## Source art in the right order

- Check for an existing or downloaded asset that fills the role with small changes before commissioning custom art, and use or edit it when it fits the style, scale and licence. Name the base asset and its licence in the batch manifest.

- Follow the project's art source lock. When image generation is the locked source, generate the art and keep scripts to cleanup, palette locking, quality checks, proof composites and integration. Script-drawn, procedural or hand-built placeholder art is not a candidate under that lock.

- Make custom assets context first. Design for the exact plot, neighbours, elevation, door and path, collision, draw order, scale, palette and light the asset will sit in, and prove it in place at game size before calling it a candidate.

- Start settlement and level layouts from a natural reference layout and adapt it to the project's canon and height, then redraw it in the production map tool. A grid or arena skeleton reads as empty and flat even when every tile is correct, so do not build the layout from one.

- Attach a pixel grid guide at the target logical resolution when generating, and use a fixed canvas guide with one action family per sheet for idle and attack keyframes, keeping wide slash trails and effects out of the body sheet. A guide is not proof, so measure the returned art rather than trusting the model followed it.

- Treat generated pixel-like art as prototype only until it is cleaned. Uneven pixel sizes, anti-aliased edges and smooth shading fail beside real pixel art, so palette lock to the approved ramps, keep binary alpha and a one pixel outline at game size, scale by nearest neighbour only, and proof beside approved art at game size and in greyscale before showing it.

- Normalise animation frames in a fixed order. Generate on a chroma background in a colour the design does not use, remove it, correct height to the anchor, anchor feet on the shared baseline rather than each frame's bounding box while keeping intentional bob, then slice, register, palette lock and clean. When deriving walk cycles from generated video, pick about 8 to 12 clean contact and passing frames with near and far leg alternation, check the loop seam, and regenerate a duplicated half cycle instead of shipping it.

## Produce in small verifiable batches

- Work one keyframe or one direction set per batch, small enough that a FAIL costs one batch and not a whole set. Keep swappable parts separate only when the project lock calls for parts, and follow the lock when it calls for whole sprites instead.

- Ship each batch with a manifest that lists every file with its dimensions and hash, its source and licence, plus the checks the maker ran. Report each check as PASS, FAIL or NOT RUN with the defect named by file, and never upgrade a check that did not run.

- Attach the actual image files and the manifest in any handoff to a reviewer who cannot open local or unpushed paths. A path alone does not reach a reviewer who only has repository read access, so their checks must run on the files themselves.

- Ask a reviewing lane or collaborator which tools it actually has before assigning it checks. Route validator exit codes, engine captures and other checks it cannot run back to the producing lane, and record them as NOT RUN on the reviewing side.

- Test a new cleanup, slicing or palette tool on one sprite and show the before and after comparison before running it over a set. Respect a tool the user has rejected, and check whether a rejection was later reversed before treating it as still banned or as newly allowed.

- Handle tool choice yourself. Search for, install and configure needed free tools without asking the user to decide, and ask first only for paid tools, credit spend or exceptionally large installs. Use free local tools on existing frames before credit routes, state the exact cost before any credit spend, and treat a configured key as no consent to spend.

## Keep proof honest

- Run independent quality control and a style fit check in context before showing any candidate to the user or relaying another lane's work as progress. Name the maker, state known defects up front, and send basic defects such as floating parts, wrong scale or a style clash back for fixing instead of letting the user find them first.

- Score candidates against the project's current quality bar and treat a style fit failure as a blocker even when the total score passes. A passing score on an isolated asset does not establish that it belongs in the scene.

- Call an asset done only when it has a validator PASS, an independent conformance or artist review, integration in the game, and the user's own verdict. A candidate, however many cycles it survived, is never shown as done, and update cards show only assets that meet this bar.

- Keep makers from checking their own code or art. Independent review covers code and measurable conformance such as dimensions, palette membership, transparency and layer reconstruction.

- Prove performance and playability in the real renderer and on a walked playthrough without teleports or direct triggers. A static validator pass does not establish draw counts, frame rate, touch behaviour or route reachability, and device proof stays NOT RUN until it runs on a device.

- Target the user's actual device class without assuming the whole device budget is available. Prefer optimisation and streaming over a hard residency cap, and report measured numbers rather than a budget the team invented.

- Keep old versions that differ from new ones as variants instead of deleting them. Park superseded directions and assets as history, and delete only verified duplicates with no references, or what the user explicitly approves deleting.

## Price pivots before redirecting lanes

- When a direction change is proposed, such as engine, dimension, camera or art style, price it before moving lanes. State what it costs in time and tokens, what it keeps as a variant, what it parks, and the smallest visible proof that would lock it.

- Protect the current playable slice from churn. Keep the milestone that proves the game works moving while a pivot is tested on one proof, and do not rebuild the whole studio around an unproven direction.

- Push back plainly when an instruction, a linked tool or skill, or a parallel burst would waste time or tokens without moving the milestone. Show the comparison, recommend the better way, and check whether existing skills or assets already cover the need before adding more.

- Check remaining token budget before an expensive parallel burst and warn the user when a burst could cross a limit they set. Report measured token use and what remains, and say the figure is unavailable rather than estimating it.

## Run the parallel studio

- Present research findings and workflow changes to the user first with a clear recommendation, and apply them only after the user chooses. Outside advice, including videos and linked skills, is input to weigh against the project, not a change to adopt silently.

- Split parallel work into named lanes with one owner each, such as sprite production and review or playbook work, and claim tasks on one shared roadmap so lanes do not duplicate each other. Update the roadmap every cycle.

- Keep handoffs short and complete. State the task ID, the current revision, what changed in a few bullets, the evidence files, the PASS or FAIL or NOT RUN verdicts with defects, and the next claimed task.

- Start the maximum number of independent lanes the work supports, and keep improvement loops running across cycles instead of stopping after one pass. When several subagent spawns fail to dispatch at once, check what is actually running before respawning, so a retry does not duplicate work that already started.

- Report progress as visible proof, not activity. Lead with the image, build or result, then gate status, what each cycle did, blockers, and an honest ETA for the milestone or chapter, including weeks when that is the truth. Summarise in the report instead of showing report files, and raise blockers, verdicts and approvals immediately rather than waiting for the next report.

- Stop all lanes when the user says stop, and confirm what stopped and what is preserved. Publish no build, release or asset push without the user's approval for that specific push, and never force-push.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Generate a detailed concept for portraits and dialogue separately from the gameplay sprite, since the two are judged at very different sizes and one asset rarely serves both well.

- Compare direction counts and camera angles with a rendered example in the actual scene before committing, because the right choice depends on how the sprite reads against the environment.

- Reuse a free base mesh or an existing approved asset as a starting point when hand-building from nothing is the bottleneck, and say so plainly when a direction is not improving.
