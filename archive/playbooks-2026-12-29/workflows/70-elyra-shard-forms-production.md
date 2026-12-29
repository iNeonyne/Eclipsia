# 70 — Elyra Weapon Forms (Dual Daggers Live; 12-Shard System Paused)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: Elyra weapon-form presentation: Dual short pure-crystal daggers (D26, 0 idle crystals D24); 12-shard assembly/Sword/Scythe paused/spec-ready below. 07 rules, 48 numbers, 15 VFX construction, 123 production. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = roles/04 + roles/08; unblock = body evidence.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D26 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

**70 resolution (D24–D26):** idle **0 floating crystals**; Dual = short pure-crystal daggers (white, never purple) on a separate combat-only layer (123 owns production, 121 layering); Sword/Scythe and the 12-shard assembly/orbit system below are **paused/spec-ready**, not Ch1 production and not a lock. Black cloth gloves with gold trim kept, damage robotics per D16. Telegraphs **RED**; purple never danger/self-damage.

## 0. Core verdict (read this first)

> **Scope of §0–§14 below:** the 12-shard orbit/assembly system and
> Sword/Scythe are **paused/spec-ready only** (D24/D26, PB-D2) —
> retained so a later unpause decision starts from a spec, never
> Ch1 production, never a lock, no chapter schedule. The only live
> weapon is Dual short pure-crystal daggers held on a separate
> combat-only layer, idle hidden, **0 floating crystals**.

1. **The count is the contract.** `[Proposal]` There are always exactly 12 shard instances, each in exactly one named state, and every form, skill and ultimate is an *allocation of those 12* — nothing spawns, despawns, duplicates or hides inside a hilt. A freeze-frame must let a reviewer count separate crystals forming the shape `[Canon test, 15 §8/25 §3]`.
2. **Three presentation states, not two.** `[Proposal]` Orbit (explore/ idle) → **Ready** (form assembled, combat idle) → Strike (slots animated through an attack). Without Ready, every basic attack would pay a full assembly inside a 60–260 ms startup `[Sourced, 25 §3]` and either feel laggy or cheat by teleporting shards.
3. **Assembly is anticipation, never a tax.** `[Sourced, 25 §1]` Elyra is instant: press → visible shard motion next frame, contact on the data timeline. Assembly overlaps startup/active; it never gates the input, never eats the 200 ms buffer, and the player is actionable before the last shard settles.
4. **Silhouette separates the forms; colour does not.** `[Sourced, 15 §8.2]` All three forms are white-gold. Dual = two separated clusters, Sword = one long line, Scythe = one wide crescent with empty centre. If a greyscale phone-size capture cannot name the form, fix arrangement/arc — never brightness.
5. **(Paused system) 12 separate 2D crystal sprites, never MeshInstance3D.** `[Proposal, paused]` If ever unpaused, each white crystal shard would be its own 2D sprite so count/assembly stay readable — this is not the live Dual route (held daggers, separate combat layer, 123) and authorises no shard production now.
6. **Shards are visual only.** `[Sourced, 60 §7.3]` No shard bodies, no per-shard Areas, no collision. One hitbox/query per attack; thrown shards strike as one swept group query. Orbiting shards must never block movement or catch on doorframes.
7. **Nothing here is proven (HEAD reality, 2026-12-28, HEAD 6dff073).** Prototype code exists but is **non-conforming**: `game/scripts/combat3d/shard_rig.gd` implements 12 shards as one `MultiMeshInstance3D` of 3D octahedra, and `elyra_hd2d_controller.gd` has a single AnimatedSprite3D shard layer — neither is the chosen route (12 separate `Sprite3D` sprites, 12 draws worst case, shared atlas/material). No conforming capture, device run or playtest is evidenced; every gate in §17 is **NOT RUN** and no PASS is claimed. Replacing the MultiMesh prototype is implementation work, not a reason to restate the route as 1-draw.

## 1. Decision questions + kill thresholds

Per 44 (decision-first research): this file exists to answer, in order —

| # | Question | Kill / rework threshold |
|---|---|---|
| Q1 | Can 12 countable shards read as three distinct forms at phone zoom, locked pitch −35.264°? | Greyscale capture: form not nameable in 1 s → arrangement rework, not VFX |
| Q2 | Can assembly/switch feel instant inside 25's frame data? | Press→first shard motion >1 frame, or switch delays first hit → staging rework |
| Q3 | Can shards stay readable without hiding Elyra, enemy wind-ups or telegraphs (≤3)? | Any worst-case capture (§17) where a telegraph edge/wind-up is covered → cut trail/arc/opacity first |
| Q4 | Does the system fit the BOUNDARIES PB-D15 draw budget / 60 FPS design on device? | Measured shard cost exceeds the budgeted 12 Sprite3D draws + 1 trail, or measurable frame cost in worst fight → rework (§13) |
| Q5 | Can Ch1 ship forms in stages without placeholder shards? | A stage that needs a solid weapon mesh or fake extra shards → cut the stage, never fake the count |

Research method `[Sourced, 44]`: owner Playbooks read first (07, 15, 25, 31, 48, 49, 60, 61, BOUNDARIES); ≥3 reference games with take/adapt/reject (§3, incl. failure readings); Godot docs for implementation claims, each marked `[Verify]` for Blazium 0.9.149 because the docs read are Godot 4.0–stable, not the fork.

## 2. Inputs (summary + link; owners govern — Sword/Scythe rows paused/spec-ready)

- **Form jobs** `[Sourced, 48 §5.1/07 §7.1]`: Dual Blades = fast single-target pressure + mobility, short reach, low break/hit; Sword = balanced reach, precision/counter, stable boss performance; Scythe = wide arcs, pull/grouping, high break/burst, slow commitment. No form wins every axis;
- **Slot jobs** `[Sourced, 49 §4.3]`: Skill 1 = reliable form expression (short cooldown), Skill 2 = utility break/mobility/AoE/control, Skill 3 = form-defining big shape/setup/payoff, Ultimate = enhancement window + burst at HP cost. Shared slot cooldowns are 49/48's preferred model `[Proposal there]`;
- **Frame data seeds** `[Sourced, 25 §3]`: startup Dual 60–90 ms, Sword 110–150, Scythe 180–260 (ceiling, filled with assembly motion); recovery is the price, ender recovery longest on Scythe; hitstop/ trauma tiers per form. This file stages shards *inside* those windows; it does not retime them.
- **Telegraph language** `[Sourced, 07 §2.2/15 §2]`: enemy danger = RED ground fill (exact area) + bright edge + pose/audio, ≥2 channels; Elyra's skills = white-gold shard geometry/arcs, never the danger colour, player aim indicator white-gold and gone on release.
- **Enemy side** `[Sourced, 61 §7]`: enemies separate by silhouette/value, no enemy uses white hair/halo/scarf-purple/floating white shards; worst case = 6 bodies + 3 telegraphs + thumbs/HUD masked. Shard staging is judged in that frame, not in an empty arena.
- **Collision** `[Sourced, 60 §7]`: hitbox/hurtbox Areas, one hit per target per activation, ultimate self-damage routed through Elyra's health with HP floor 1, never through a dodgeable hitbox.

## 3. Reference games — take / adapt / reject

- Take/adapt/reject verdicts retained as headings; research essay trimmed: 3.1 Alabaster Dawn / CrossCode (Radical Fish) — the switch-flow benchmark; 3.2 Hades (Supergiant) — the iso-identity benchmark; 3.3 Devil May Cry 5 (Capcom) — the complexity ceiling (failure reading); 3.4 Final Fantasy XV — Armiger (Square Enix) — the floating-arsenal ultimate; 3.5 NieR: Automata (PlatinumGames) — floating weapons, honest gap; 3.6 Kingdom Hearts III — Formchange (Square Enix) — transformation staging.
- Sources: 0 pre-trim URL(s) (2026-12-27), not retained — re-verify before quoting (44).

## 4. The 12-shard accounting system (the count never lies)

### 4.1 Shard identity

`[Proposal]` Shards have persistent identity so transitions can be choreographed instead of shuffled:

| Class | IDs | Count | Role in arrangements |
|---|---|---|---|
| Anchor (large) | A1, A2 | 2 | Base/centre of a form; nearest the guiding hand; last to leave, first to lock |
| Medium | M1–M4 | 4 | Edge/spine structure; carry the silhouette line |
| Small | S1–S6 | 6 | Tip, fan and filler; fastest movers, lead thrown/flight beats |

- One shared crystal sprite family, three scale bands via per-sprite transform scale `[Proposal]`; 2–3 sprite variants maximum, each shard stays a separate 2D sprite (never MeshInstance3D/MultiMesh). Facet/pixel- texture treatment is 30/04/54's; this file only requires a dark facet plane + pale-gold edge so white reads on white marble (§11.3).
- Identity is for choreography/debug, never gameplay: no shard has its own damage, cooldown or health. Losing a shard is not a mechanic `[Proposal]` — story beats that scatter/dim shards (death, sanctuary) return all 12, visibly.
- Size must not lie about power: a small shard striking is not a weaker hit. Hit tiers come from the move data (25), shown by arc/flash/ hitstop, not by which crystal touched the enemy.
### 4.2 States and the invariant

`[Proposal]` Every shard is in exactly one state at all times; the director (§13) asserts the sum in debug builds every frame:

| State | Meaning | Visible? |
|---|---|---|
| `ORBIT` | In an orbit slot around Elyra (§5) | Yes |
| `READY` | Locked in a form slot, combat idle (§7) | Yes |
| `TRANSIT` | Flying between slots (assembly/switch/recall) | Yes, with trail |
| `STRIKE` | In a form slot animated through an attack arc | Yes |
| `FLIGHT` | Thrown/projectile beat of a skill (§9) | Yes, with trail |
| `FIELD` | Lingering placed beat (ring/field skills) | Yes, dimmed |
| `RETURN` | Streaming back to orbit/ready after a beat | Yes, with trail |

Invariant: `ORBIT+READY+TRANSIT+STRIKE+FLIGHT+FIELD+RETURN = 12`, always. Banned states: hidden, despawned, inside-hilt, duplicated-echo. Ultimate "echoes" `[Sourced example, 07 §7.1]` may exist only as translucent arc/ghost-trail residue that no viewer could mistake for a crystal — if a freeze-frame reviewer counts it as a shard, it is cut `[Proposal]`.

### 4.3 Form allocations (Ready state)

`[Proposal]` Starting allocations — tune arrangement, never the total:

| Form | Allocation | Arrangement read |
|---|---|---|
| **Dual Blades** | 6 + 6 (each: 1A + 2M + 3S) | Two short clusters, one per hand side, tips forward-down; clear gap between clusters and between each anchor and its hand |
| **Sword** | 10 blade (2A + 4M + 4S) + 2S counterweight orbit at the off-shoulder | One long aligned line; the 2 orbit shards stay visibly *off* the blade line so the blade count reads as one weapon, not a fan |
| **Scythe** | 9 crescent (1A + 4M + 4S) + 3 inner counter-arc (1A + 2S) near the guiding hand | Wide curved crescent, empty centre (negative space is the read); no shaft — the inner arc implies the grip point without a pole/hilt |

Rules: anchors sit at the structural base of each cluster; tips are small shards (fastest visual point); no allocation may place shards in a straight line *through* Elyra's body; form bounding shapes are §7.1. Skill allocations (§9) temporarily re-split these 12 and must return to the form allocation or orbit by beat end — a skill may never end with a shard unaccounted for.

### 4.4 Assignment: which shard goes to which slot

`[Proposal]` Deterministic, side-preserving assignment so transitions never cross the body randomly:

1. Slots are authored per form/skill with class tags (A/M/S) and side tags (L/R/centre). Assignment matches class first, then minimises travel distance from current positions, then prefers same-side.
2. Anchors move least: A1/A2 keep their form-base roles across switches where possible (Dual↔Sword: A1 stays lead-hand base).
3. Assignment is computed once at beat start from a snapshot — never re-solved mid-flight (re-solving causes visible mind-changing).
4. Same input state → same assignment (replayable/debug, after 07's deterministic target-selection pattern `[Sourced]`). No RNG in choreography; variation comes from authored stagger/phase offsets.

## 5. Orbit / idle choreography

### 5.1 Orbit geometry

`[Proposal]` Orbit is a broken halo arc, not a full ring — a full ring collides with Elyra's full gold halo `[Canon, D25]` and puts crystals in front of her face.

- 12 slots on a tilted ellipse behind/around the shoulders: radius ~0.55–0.75 m from body axis, height band shoulder-to-head-top, front sector (±50° around facing) kept empty in idle.
- Slot spacing uneven by design (golden-angle phase offsets) so the arc reads as a constellation, not a UI ring; anchors sit lowest/nearest the shoulders, small shards highest.
- Slow drift: whole arc rotates ≤10°/s in exploration idle, counter- bob per shard (amplitude ≤3 cm, period 2–3 s, phase-offset). Idle sparkle rare and dim `[Sourced, 15 §8.1]` — idle never competes with a telegraph.
- Shard orientation: long axis tangent to the ellipse, tips outward; slow self-rotation only in sanctuary/dialogue beats, never in combat (rotation noise hides form changes).
### 5.2 Context states

`[Proposal]` One orbit system, parameterised per context; transitions blend parameters, never snap slots:

| Context | Radius/height | Motion | Emissive (§11) |
|---|---|---|---|
| Exploration | Wide, high | Drift + bob, lag behind movement (spring, §13.3) | Low |
| Combat (no form ready / between fights) | Tight, shoulder height | Drift stops; shards orient tips toward facing | Medium |
| Village/dialogue | Low, behind back, wide | Near-still, slow bob only | Lowest — Elyra reads without shards `[Sourced, 31 §6]` |
| Sanctuary | Converge to a slow vertical ring around Elyra | Rising motes are 15's; shards brighten + re-form | Warm peak, then settle |
| Dash | Tuck close, streamlined behind cloak line | Trails streak; silhouette = speed `[Sourced, 15 §8.1]` | Medium flare on dash-through i-frames |
| Low HP / hurt | Droop: height −15%, drift slows | No scatter (scatter = death only) | Dimmed, red gem pulse is Elyra's, not shards' |
| Death | Scatter outward + dim, then sanctuary pull `[Sourced, 15 §7.3]` | All 12 accounted in scatter + return | Fade to sanctuary white-gold |
| Cutscene | Director-authored slots per beat (55 owns staging) | Scripted, skippable beats must end in a legal state | Per beat |

Facing rule: orbit is authored relative to Elyra's facing, but slot *world* positions spring toward targets — on a fast turn, shards sweep around her instead of teleporting with the facing flip. Front-sector emptiness is judged in screen space at locked pitch −35.264°: a shard crossing the face/torso centre in idle capture = FAIL (§17).

### 5.3 Movement coupling

`[Proposal]` Orbit pivot follows Elyra's root with lag (critically damped spring, §13.3); shards trail opposite acceleration like the cloak `[Sourced, 25 §4 follow-through]`, overshoot ≤6 cm, settle ≤300 ms. At sprint/dash speed the arc streams behind; it never lags so far that shards leave the readable cluster around Elyra or cross a telegraph marker she is standing beside.

## 6. Assembly / disassembly / switch transitions

### 6.1 Transition catalogue

`[Proposal]` Five transitions cover everything; skills reuse them (§9):

| Transition | From → To | Total presentation | Readable silhouette by | Actionable |
|---|---|---|---|---|
| Assemble | Orbit → Ready | 300–420 ms | 140–180 ms | Immediately (attack may start; shards finish during startup) |
| Switch | Ready A → Ready B | 180–280 ms (25 §3 owner total; trail settle may follow through to ≤420 ms, §6.3) | 110–150 ms | Per 25 cancel matrix; first hit uses new form's startup |
| Disperse | Ready → Orbit | 350–500 ms | n/a (identity leaving) | Immediately; never blocks movement/dash |
| Recall | Flight/Field → Ready/Orbit | 250–400 ms | n/a | Skill data governs (49/07) |
| Ultimate enhance | Ready → Enhanced Ready | 350–500 ms staged beat (§10.4) | 200 ms | Ultimate data governs; cost beat inside it |

### 6.2 Path and timing craft

`[Proposal]`, inside 15 §8.1 (curved paths, ease-out, overshoot/settle, lock glint) and 25 §3 (switch 180–280 ms class):

- Paths are quadratic curves bowing *outward* from the body (never through Elyra/enemies where avoidable); stagger 12–25 ms per shard by travel distance, anchors first out / last in.
- Ease: fast departure, ease-out arrival, overshoot ≤4 cm, settle wobble one cycle ≤80 ms. Linear flight reads cheap `[Sourced, 15 §1.3]`; excessive overshoot reads as loss of control.
- Lock moment: small glint + grouped chime (2–3 chimes per assembly, never 12 — §10.2). The glint marks "form ready" for the player and for capture review.
- Trails during transit: short ribbon streaks (§11.1), dying on lock; a transit trail must not draw the *next* form's arc before it exists.
- Interruption: dash/hurt/new switch/ultimate re-targets shards from current transforms with current velocities — never snap back to a transition start. Latest intent wins (buffer discipline, 25 §7); a queued switch pressed during assembly replaces the target form.
- Form persistence: Ready holds through a fight; Disperse only after combat ends (no enemy aggro for 2.5–4 s `[Proposal]`, tune with 07 encounter pacing) or on dialogue/sanctuary entry. Dispersing between every swing is banned — it taxes readability and frame data.
### 6.3 Reconciling 15 vs 25 timings

`[Proposal]` 15's 0.25–0.45 s is *full settle*; 25's 180–280 ms is *switch-as-verb*. Both hold if: silhouette readable ≤150 ms, gameplay actionable at the cancel point, last shard settles ≤420 ms as pure follow-through. Any implementation that makes the player wait for settle before acting fails Q2 regardless of how pretty it is.

## 7. Form silhouettes at phone zoom / iso pitch

### 7.1 Screen-space targets

`[Proposal]` Author and judge in screen space at shipped ortho size, render scale 0.67 Medium preset `[Sourced, BOUNDARIES/52]`, locked pitch −35.264°, landscape phone frame with thumbs/ HUD masked `[Sourced, 61 §7.5]`. Elyra height on screen = 1.0 unit:

| Form | Bounding read | Key separations |
|---|---|---|
| Dual Blades | Two clusters, combined width ~1.1–1.3, each cluster length ~0.55–0.7 | Cluster-to-cluster gap ≥0.18; anchor-to-hand gap visible; clusters at different heights in idle Ready (asymmetry = speed) |
| Sword | One line length ~1.25–1.45, diagonal at rest (~35–50° to horizontal in screen space) | Blade line never vertical (merges with halo/body) nor horizontal (merges with ground/telegraphs); counterweight pair clearly off-line |
| Scythe | Crescent diameter ~1.3–1.5, arc opening toward facing | Empty centre ≥0.45 across; crescent tips at clearly different heights; inner counter-arc inside the opening, not closing it |

- Minimum shard screen size: small shards ≥6 px long axis at 1080p-wide render before scaling `[Proposal, Verify on device]`; below that, countability is fiction. Minimum inter-shard gap in Ready ≥2 px so crystals separate instead of fusing into a solid weapon `[Canon]`.
- Diagonal facings are the collapse case `[Sourced, 25 §12]`: capture 8 facings × 3 forms at locked pitch −35.264° only; north-facing (away) forms compress, south-facing (toward camera) forms occlude Elyra — arc meshes and slot heights compensate, limb pose alone does not.
- Greyscale + desaturate-shrink test `[Sourced, 15 §1.1/31 §5]`: form nameable, Elyra findable (white bob + scarf band + cloak mass), shards separable from hair (hair is a cap mass; shards are discrete points with gaps — never arrange shards as a second hair-like arc directly above the head).
### 7.2 Pose coupling (hands guide, never grip)

`[Proposal]` Elyra's arms/hands *conduct* the shards: open gloved hands (black cloth gloves with gold trim), palms toward anchor shards, visible air gap at all times. No fist-around-hilt pose in any form, skill or ultimate — a gripping pose implies a hilt the canon forbids. Per form: Dual = both arms active, alternating lead; Sword = lead arm extended, off-arm counterbalances with the 2 orbit
shards; Scythe = both arms conduct the crescent from inside its
opening, guiding hand near the inner counter-arc, never on a shaft.

### 7.3 Ready idle per form

`[Proposal]` Ready is not frozen: Dual clusters micro-orbit (±2 cm, opposite phase — restless); Sword line breathes (tip sway ≤3 cm, slow); Scythe crescent slowly precesses (≤5°/s) like a held threat. Motion amplitudes stay below telegraph-pose salience: a Ready form must never look like an enemy wind-up or like Elyra is attacking when she is not.

## 8. Basic combos — presentation beats

`[Proposal]` staging inside 25 §3 frame data and 07 §7.1 combo character (Dual 4-hit branching, Sword 3-hit, Scythe 3-hit wide). Combo rules/branches are 07's; this is what the shards do:

| Form | Beat pattern per hit | Shard behaviour |
|---|---|---|
| Dual Blades | Alternating cluster strikes; 4th hit = both clusters cross | Striking cluster streaks (trail + arc), other cluster counter-swings small; shards re-space within cluster per cut, never fully disperse; ender: clusters cross and hold 80–120 ms (readable X) |
| Sword | Wide arc → reverse arc → thrust/overhead ender | Blade line holds through arcs (slots rotate as a rigid-ish line with tip lag); ender compresses spacing toward tip (gather read) then releases |
| Scythe | Sweep → back-sweep → full spin ender | Crescent rotates around Elyra, inner arc counter-rotates; ender = 360° ring arc, longest trail residue `[Sourced, 15 §6.2 ≤~0.35 s]` |

- First hit from Orbit: nearest 4–6 shards (lead cluster/blade section) arrive by contact; the rest complete the form during active/recovery. Contact never waits for all 12 `[Proposal, from 25 §1]`.
- Whiff vs hit must differ `[Sourced, 25 §15]`: whiff = whoosh + arc only; hit = contact flash/sparks/hitstop tier. Shards do not slow on whiff (no fake resistance) and do not pass through enemies on hit without the flash marking contact point.
- Dash-attack: shards tuck during dash (§5.2), strike cluster leads out of the tuck; i-frame end rule is 07/25's, staging shows it by trail flare ending at strike start.

## 9. Per-skill presentation beats (3 slots × 3 forms)

Skill jobs/limiters are 49's, questions/examples 07 §7.1's `[Proposal there]`; working labels below are presentation shorthand, **not canon names**.

### 9.1 Dual Blades skills (speed/mobility expression)

| Slot | Working beat | Allocation during strike | Presentation notes |
|---|---|---|---|
| S1 reliable | Gap-close flurry: Elyra dashes through target line, clusters strike in passing | 5+5 clusters, 2S lead in flight ahead | Lead shards mark the path before Elyra moves (aim read); afterimage ghosts are 15's, capped; ends behind target in Ready |
| S2 utility | Cross-slash AoE around Elyra | 6+6 cross through centre, X hold at contact | X silhouette distinct from basic ender by wider radius + ground dust arc (15); never a ground fill (telegraph confusion, §12) |
| S3 defining | Counter-step: shards form a fan before Elyra; on trigger, fan collapses into a piercing line | 8 fan (2A+3M+3S) + 4 guard orbit → 12 line | Fan = readable "waiting" state, dimmed; collapse is the loudest Dual beat; whiff/timeout returns fan to Ready without strike flash |

### 9.2 Sword skills (precision/break expression)

| Slot | Working beat | Allocation during strike | Presentation notes |
|---|---|---|---|
| S1 reliable | Arc wave: blade swings, a white-gold wave leaves the tip | 10 blade + 2 counterweight; wave is arc mesh, not shards | Wave must not contain crystal shapes (count law); wave edge = hitbox edge (60/07 dimensions) |
| S2 utility | Guard-break thrust: shards compress to a point, gold flare, line strike | 12 converge to one spear-line, anchors at rear | Compression gather is long enough to read as break intent; impact = ring pulse + heavy spark tier (15 §7.1); shield enemies show clang/spark cue if resisted (61 shield job) |
| S3 defining | Rising launch: blade under-swings, shards fan upward at contact | 10 blade → 7 blade + 5 upward fan | Fan marks launch direction; enemy airborne read is enemy animation's (05/61), shards return before enemy lands |

### 9.3 Scythe skills (reach/control expression)

| Slot | Working beat | Allocation during strike | Presentation notes |
|---|---|---|---|
| S1 reliable | Sweep clear: wide crescent sweep, knockback | 9 crescent + 3 inner, as Ready | Widest basic-class arc; ground dust arc sells radius; recovery pose holds crescent open (commitment read, 25) |
| S2 utility | Pull-in: crescent hooks outward, shards stream inward dragging enemies | 6 hook arc flight + 6 anchor arc at Elyra | Inward stream direction is the information: trails point *toward* Elyra; pulled enemies' motion is 60/17's, shard stream must not cover their telegraphs (§12) |
| S3 defining | Ground ring: shards plant in a ring around Elyra, pulse once, return | 12 ring `FIELD`, evenly spaced, dimmed | Ring is discrete crystals + thin etched line, **never** a filled disc (that is enemy-telegraph language); pulse = edge brightening travelling around, then recall |

### 9.4 Skill staging rules (all nine)

- `[Proposal]` Gather duration scales with slot: S1 80–140 ms, S2 140–220 ms, S3 220–340 ms, inside startup data (25 owns the numbers; if data and gather disagree, data wins and gather compresses).
- Aim indicators (where area-targeted) show during Gather only, die at Commit `[Sourced, 15 §2.3]`; soft-aim target bracket never covers the enemy's own telegraph.
- Refusal (cooldown/no resource) answers quietly <100 ms `[Sourced, 25 §7]`: icon pulse + shards micro-flinch toward Gather then settle — never a half-assembly that looks like a cast.
- Interrupted skill (hurt/dash-cancel per 25 matrix): shards return from current positions; no strike flash, no contact audio. The player must be able to tell "cancelled" from "missed" by presentation alone.

## 10. Ultimates, sync points, audio

### 10.1 Ultimate presentation (enhancement, not a fourth form)

`[Canon]` Ultimate enhances the current form and damages Elyra (floor 1 HP); 48 owns cost/cadence, 49 owns slot rules. Staging `[Proposal]`:

| Form ultimate | Enhanced allocation | Beat |
|---|---|---|
| Dual Blades | 6+6 clusters re-spaced wider, tips gold-edged; flurry ring of arcs around Elyra | Speed read: cluster micro-orbit doubles, trails lengthen slightly `[Sourced, 15 §8.1]`, combo arcs leave ghost residue (non-crystal) |
| Sword | 12 blade (counterweight pair joins the line — longest Sword read) | Reach read: extended line + wave finishers on enders; gather compression faster, flare brighter |
| Scythe | 10 crescent + 2 inner; crescent diameter +20% | Ring read: giant crescent sweeps + lingering shard field is `FIELD` allocation of real shards, counted, dimmed |

Enhancement must be readable at a glance vs normal Ready (spacing + gold edge + halo brightening + one ground ring pulse on activation `[Sourced, 15 §8.1]`) and must end visibly: gold edge fades over 300–500 ms, spacing relaxes to Ready — no pop, no sudden dim mid-swing. Duration/cooldown presentation (HUD) is 16's; shard spacing is the in-world timer backup.

### 10.2 Sync-point template (animation + VFX + audio)

`[Proposal]` staging on 25 §11 / 15 §1.4 contact timeline. One contact moment, many layers; data timers trigger, animation tracks only add flavour `[Sourced, 25 §13]`:

| Time | Shards/animation | VFX (15 builds) | Audio (14 builds) |
|---|---|---|---|
| Press (t−startup) | First shard motion next frame; conducting pose starts | Trail emitters wake | Whoosh begins, rises with swing |
| Gather/lock | Lock glint on anchor shards | Small convergence sparkle, capped | Grouped crystal chime (2–3 notes, form-pitched) |
| Contact (t=0) | Strike cluster at full extension; hitstop tier starts | Contact flash + directional sparks at exact point | Transient crack on the frame; body 5–15 ms after |
| t+40–140 ms | Follow-through overshoot; cloak/scarf lag | Ring/dust; knockback as hitstop releases | Tail ring/decay, form family |
| Settle | Slots relax to Ready spacing | Embers fade ≤250 ms total | Silence — next cue owns the ear |

Form audio identity `[Sourced, 25 §3/§11]`: Dual bright short ticks, Sword mid clean ring, Scythe low whoosh/deep body — distinguishable eyes-closed (25 Gate F6). Assembly chimes pitch by form (Dual highest, Scythe lowest) so a switch is audible muted-screen; telegraph cues and Elyra-hurt sting duck shard audio, never the reverse.

### 10.3 Ultimate activation beat (cost must read)

`[Proposal]` Sequence, total 350–500 ms, inside ultimate data:

1. **Preview** (before press): HP ghost segment shows cost `[Sourced, 49 §4.4]` — UI, 16 owns; shards idle-normal, no pre-glow that implies free power.
2. **Commit** (press): shards pull inward tight (gather), halo dims for ~80 ms — a held breath; input answered immediately.
3. **Cost paid**: HP bar drains to the paid amount at the same frame as a dark-red fracture flash across shard edges + low sting; Elyra flinches small (not a hurt reaction — no knockback, no mercy i-frame confusion). HP-actually-paid scaling/debt display is 48/16's;
4. **Enhance**: shards burst to enhanced spacing, gold edge on, ground ring pulse once, music/VFX tier up (14/15). First enhanced strike may begin during this beat per data — enhancement is not a cutscene.
5. **End**: §10.1 fade; if Elyra is at 1 HP, shards droop-dim briefly (danger read) without implying death.
### 10.4 Ultimate cost colour: RED (resolved)

15 §8.1 stages self-damage as dark-red crackle on Elyra, 25 §3 as red pulse. Colour law `[Canon]`: purple = corruption + scarf; blue = Elyra's blue segmented spine core on back (no chest core) (blue/navy allowed, PB-D4) — shards stay white, never purple, and never take the core's blue. `[Proposal]` Interim staging in §10.3 uses dark-red (danger family) so the cost reads as *harm to Elyra*, not corruption touching her — a story distinction writers may not want blurred. Resolved dark-red (70-Q1); owners (15/25/30) stage to that ruling —
no open colour decision remains;

## 10A. Transformation staging (2026-12-27 research)

Transformation = form switch + ultimate enhancement. Existing timings govern (§6.1 catalogue, §10.3 ultimate beat); this section adds the staging beats inside them. Cinematic routine form-changes are **rejected**: no camera cut/zoom, slow-motion, body swap or i-frames on a routine switch;

### 10A.1 Three-beat structure `[Sourced pattern]`

Anticipation → main peak → dissipation (§15 §1.3 in 15-vfx). Peak brightness/size lands on the swap/contact frame; dissipation never competes with the peak. First visible response <100 ms from press so input feels simultaneous `[Sourced]`.

### 10A.2 Routine switch beats `[Proposal, inside §6.1 180–280 ms]`

1. **Anticipation 0–90 ms:** shards detach, pull inward, white edge brightens (15 §16.3 tier); Elyra keeps moving — switch never roots her (speed factor is 07/25 data, staging must not imply a stop).
2. **Main 90–150 ms:** 1–2-frame white silhouette flash of the *weapon only* (never Elyra's body), shards lock into the new silhouette (readable by 110–150 ms per §6.1), small ring + 24–40 sparks (15 §11 budget).
3. **Dissipation to ≤320 ms:** halo/trails fade while attack/dash input is already accepted (buffer 200 ms `[Canon]`).
Cancel/commit: before the flash, dash cancels the switch (no cooldown penalty implied by staging); after the flash the form is committed, dash cancels recovery, attack buffers. Re-switch lockout ~350 ms `[Proposal staging seed only — swap lockout/cooldown model is owned by 48 §5.2/49/07, 70-Q4; do not author data from this number]` prevents shard-state thrash; movement is never locked. Interruption re-targets from current transforms (§6.2).

### 10A.3 Ultimate transformation `[Canon §10.3 governs]`

The 350–500 ms cost/enhance beat stands — research's longer 900–1,200 ms staging is rejected as cutscene creep; first enhanced strike may begin during the beat.

### 10A.4 Gates — all NOT RUN
**Gates (2026-12-28): NOT RUN;** owner = roles/04 + roles/08; checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

| Gate | Proof |
|---|---|
| TR1 | Frame-counted switch: response <100 ms, silhouette ≤150 ms, actionable per §6.3 |
| TR2 | Cancel matrix capture: pre-flash dash-cancel, post-flash commit, buffered attack |
| TR3 | Ultimate beat: cost frame = red pulse frame = HP drain frame (§10.3) |
| TR4 | Worst case: switch/ultimate under 3 telegraphs hides no edge/wind-up (§12) |

## 11. Trails, material, emissive discipline

Construction recipes/budgets are 15's (§6 trails, §11 budgets); this section is the shard-specific discipline those recipes must satisfy.

### 11.1 Trails

- `[Proposal]` One batched ribbon system for all shard trails (§13.4), not 12 `GPUParticles3D` emitters. Trail lifetime 0.12–0.25 s shard streaks, ≤~0.35 s Scythe residue `[Sourced, 15 §6.2]`; taper + fade both; white core → pale-gold edge; trail never brighter than the shard head; trails die with their beat and clear on teleport/recall.
- Swing arcs are authored arc meshes matching hitbox sweep `[Sourced, 15 §6.1]`, pooled (≤2 alive: current + fading previous). Arc opacity capped so enemies/telegraphs behind the arc stay readable (§12); arc leading edge brightest, tail fades — direction is information.
- Trail width in screen terms: streak ≤ shard length; a trail wider than the crystal fuses shards into a solid ribbon weapon `[Canon risk]` and fails the count test.
### 11.2 Material

- `[Proposal]` One shared crystal material for all 12 shards, all forms, all states. Per-shard variation via per-shard sprite data (emissive phase/amount) only — no per-shard unique materials, no per-shard lights `[Sourced, 15 §8.1]`.
- Pixel-texture facets `[Canon style]`: flat facet planes with painted value steps, nearest-filter discipline per 04/54; no smooth glass/realistic refraction (gl_compatibility cost + style break). Transparency: shards are opaque. Translucent crystal over telegraphs is an occlusion/readability failure and a sorting/overdraw cost;
### 11.3 Emissive tiers (white reserved)

`[Proposal]` Emissive is a state signal with a ceiling, inside 24's lighting look and 15's value hierarchy (brightest = most important):

| Tier | When | Read |
|---|---|---|
| E0 dim | Dialogue/village, `FIELD` lingering | Present, quiet; Elyra/enemies outrank shards |
| E1 idle | Orbit exploration | Soft white, gold edge faint |
| E2 ready | Combat Ready/Strike | Clear white core, gold edge; below telegraph edge brightness |
| E3 peak | Contact frame, lock glint, ultimate activation (≤120 ms) | Brief peak, then decay — never sustained |
| E4 enhanced | Ultimate window | Gold edge sustained, core at E2 (edge, not core, carries enhancement) |

White-on-white: Briarford marble/sanctuary/snow backgrounds must not swallow shards — dark facet plane + gold edge + contact shadow carry separation `[Proposal]`; capture test on bright plaza stone `[Sourced, 31 §5 three-background]`. Night: shard emission rises via global quality/lighting value `[Sourced, 15 §10]` but telegraph edge rises more — danger always outranks beauty.

## 12. Hit readability vs telegraphs (the fairness interface)

`[Canon]` ≤3 simultaneous telegraphs, ≥0.45 s floor. Shard presentation is the largest white moving object in the fight; it must never spend the player's telegraph attention. Rules `[Proposal]`, enforcing 07/15:

1. **Ground belongs to danger.** Elyra's effects never paint a filled ground shape. Player areas read as discrete shards, thin etched lines, arcs in the air, or aim indicators that die at commit. Sanctuary rings (white-gold, slow) are the one ground exception and never appear mid-telegraph as a combat effect.
2. **Occlusion budget.** In worst-case capture (ultimate + 3 telegraphs + 6 enemies), shard/arc/trail pixels may not cover: any telegraph edge segment, any enemy wind-up silhouette, Elyra's body centre. Fix order: arc opacity → trail length → spark count → shard spacing. Never fix by dimming telegraphs.
3. **Value order.** Telegraph edge > contact flash > shard core (E2) > trails > ambient. If a screenshot's brightest object is a trail, the frame fails `[Sourced, 15 §1.1]`.
4. **Motion separation.** Enemy wind-ups are pose + filling marker; Elyra's gathers are inward shard convergence. A gather must not mimic a wind-up silhouette (no rearing crystal mass above an enemy) and shard flight paths must not cross *through* a telegraph marker in a way that hides its fill progress.
5. **Hit attribution.** Contact flash/sparks at the exact contact point, directional spray along hit vector `[Sourced, 15 §7.1]`; multi-target Scythe hits flash per enemy but hitstop applies once, highest tier `[Sourced, 25 §5]`. Damage numbers small/peripheral or off — numbers masking hazards is a known failure `[Sourced, 15 §1.3]`.
6. **Elyra hurt vs Elyra hitting** must differ in colour, screen response and sound `[Sourced, 15 §7.2]`: red spray + vignette + sting when hurt; white-gold sparks, no vignette, when hitting. Ultimate cost beat (§10.3) is a third, distinct signature — smaller than hurt, never confused with enemy damage.
7. **Boss phases 66/33** `[Canon]`: phase transition is a grace beat `[Sourced, 25 §10]`; shards return to Ready during it (no lingering `FIELD` ring under the boss), ultimate duration pause/refund rules are 48's — staging never shows enhancement expiring *because* of a transition the player could not control.

## 13. Implementation architecture (Blazium/GDScript)

Craft owners: coding architecture 40, content data 56, engine facts 28, VFX pooling 15 §12, collision 60. This section is the shard-specific shape those owners implement inside. All engine API claims `[Verify]` in Blazium 0.9.149 — docs read are Godot 4.x (Sources).

### 13.1 Node shape

`[Proposal]`

```text
Elyra (CharacterBody3D, 60 owns body/capsule)
├── Visual (Node3D)                  # detailed HD-2D Elyra sprite 256×384, 8-dir (05/25/121)
│   └── ElyraSprite                  # 2D sprite in 3D town; facing/pivot anchors read-only (§13.2)
├── ShardDirector (Node3D)           # orbit pivot; owns all shard state
│   ├── ShardSprites ×12             # 12 separate 2D crystal sprites, never MeshInstance3D
│   ├── ShardTrails                  # pooled VFX trails (15 builds)
│   └── ArcPool                      # pooled arc VFX (15 builds)
├── HitboxComponent (Area3D, 60 §7)  # one per attack, never per shard
└── HurtboxComponent (Area3D, 60 §7)
```

- Shards are **not** baked into Elyra's sprite and not children of her visual node: the director is a pivot sibling to the visual, so shard transforms are authored/simulated in Elyra-local space and never inherit sprite-frame accidents. Each shard remains a separate 2D sprite at all times (count law).
- Hand/facing anchors are read from Elyra's current sprite facing + authored anchor offsets (§7.2) — there is no skeleton/bone attachment for the HD-2D cast. Shards spring toward slots defined relative to anchors/facing; they are never parented to the sprite (parenting would snap shards to frame changes and break transit).
### 13.2 Data model

`[Proposal]` Resources authored as data (56 schemas/IDs), tuned without code edits `[Sourced, 07 Step 1]`:

```text
FormDef        id, allocation[12]{class,side}, ready_slots[12]{pos,rot,scale},
               ready_idle params, audio family, arc mesh ids
SkillPresDef   skill_id (49), gather/strike/return allocations + timings,
               arc id, vfx id, audio id, sync offsets
UltimatePresDef form_id, enhanced slots, activation beat timings, end fade
OrbitDef       context params (§5.2): radius, height, drift, emissive tier
```

Slot transforms are authored in Elyra-local space (facing = −Z or project convention, 60/50 own axes) and validated: 12 slots, class counts match §4.1, no slot inside body capsule, min inter-slot gap (§7.1), front- sector rule for orbit. Validator runs in CI/headless (57) — a form def with 11 slots fails the build, not playtest.

### 13.3 Director update

`[Proposal]`

- Fixed 12-slot state arrays (preallocated packed arrays: position, velocity, target slot, state, phase). Per frame: compute target transforms from current beat (orbit/ready/strike curve), integrate critically-damped springs / curve blends, write 12 `Sprite3D` transforms (shared atlas/material; 12 draws worst case)
- Presentation update in `_process` (visual), gameplay timers on physics delta with explicit timescale `[Sourced, 25 §13]`; hitstop freezes strike-slot animation + Elyra/enemy actors locally, telegraph timers keep running `[Sourced, 25 §5 proposal — Gate F3 decides]`. Shard springs must not advance during local freeze or contact poses smear.
- Deterministic assignment (§4.4) + seeded phase offsets only; no RNG in update. Debug overlay: state counts (assert =12), slot gizmos, freeze/step, form/skill id, emissive tier — debug builds only, stripped in release `[Sourced pattern, 60 §13.1]`.
### 13.4 Rendering choices

- **Shards:** 12 separate 2D sprites `[2026-12-28 lock]`, one `Sprite3D` node per crystal, transforms/emissive-tier driven by ShardDirector. Never MeshInstance3D, never MultiMesh, never merged into one mesh/sprite. **Chosen shard route (consistent 41/52/69/70; contract 121): 12 separate `Sprite3D`/`AnimatedSprite3D` shard nodes, worst case 12 draws, sharing one atlas + one material (shared atlas/material cuts texture binds/state changes, not draws). No 1-draw claim for this route** — a 1-draw claim would require an evidenced MultiMesh/quad-mesh route, which is not the chosen separate-sprite route (PB-D2/121). 12 draws is budgeted inside BOUNDARIES PB-D15 (pointer only).
- **Trails:** custom ribbon mesh rebuilt per frame from ring-buffered shard positions, all 12 ribbons in one surface/draw. `ImmediateMesh` is designed for simple geometry that changes often and is inefficient for complex geometry `[Sourced, Godot docs]` — 12 ribbons × ≤16 points is the intended scale; preallocate buffers, cap points `[Sourced, 15 §6.1]`.
- **Arcs/sparks/rings:** pooled via VfxManager `[Sourced, 15 §12]`; prewarm + shader-compile at load/area entry so first assembly/ultimate never hitches. Pool exhaustion logs loud in dev; never steal a telegraph or Elyra's form shards `[Sourced, 15 §12.1]`.
- **Hit detection:** one hitbox Area or shape query per attack, thrown shards one swept group query `[Sourced, 60 §7.2/§7.3]`. Shard transforms never drive damage; a shard visually touching an enemy outside the active window deals nothing, and the arc/hitbox agreement test (§17) keeps that from feeling like a lie.
### 13.5 Performance cost (budget, not measurement)

`[Proposal]` starting caps inside BOUNDARIES totals; 08/52 own proof:

| Item | Draw calls | Tris | Notes |
|---|---|---|---|
| 12 shard sprites | **12 draws worst case** (one `Sprite3D` per shard; shared atlas/material cuts binds, not draws) | n/a — 2D sprites, no tris | Separate from Elyra's 256×384 body sprite; never merged/baked; no 1-draw claim |
| Trail ribbons | 1 | ≤1k | Transparent: overdraw-capped by width/lifetime (§11.1) |
| Swing arc (pooled) | 1 (2 peak) | ≤0.5k | Additive, short-lived |
| Sparks/flash/ring (pooled, 15) | 1–3 | particle caps 15 §11 | Worst frame = ultimate + 6 enemies + 3 telegraphs |
| **Shard system typical / peak** | **typical 13 (12 shards + 1 trail); peak 18 (12 + 1 trail + 2 arc + 3 sparks/flash/ring)** | **≤4k** | Inside BOUNDARIES PB-D15 budget (pointer only); CPU: 12 springs + ribbon rebuild, measure — target <0.2 ms `[Verify]` |

Quality scaling order `[Sourced, 15 §11]`: spark counts → trail points → arc residue → emissive/glow → render scale (52). Never: shard count, form silhouette, telegraphs, hit-flash. Low tier = same game, plainer.

## 14. Failure modes (what bad looks like, how to detect it)

| Failure | Cause | Detection / fix order |
|---|---|---|
| Solid weapon read | Slots too tight, trails too wide, arc too opaque | Freeze-frame count test → widen gaps → narrow trails → cut arc opacity |
| Shards occlude Elyra face/torso | Orbit front sector filled; south-facing form slots | 8-facing capture → bias slots back/side, raise/lower bands |
| Shards hide enemy wind-up/telegraph | Arc/trail/spark coverage in worst frame | §12 occlusion capture → opacity/length/count cuts, never telegraph dimming |
| Visual noise / everything white | E3 peak sustained; idle sparkle; ambient competing | Value-order screenshot → emissive tiers → ambient duck in combat (15) |
| Form unnameable | Allocations too similar; bounding shapes overlap | Greyscale name test → arrangement (§7.1), not brightness/colour |
| Switch feels laggy | Waiting for settle; assembly before startup | Frame-step press→motion→contact → §6.3 staging |
| Shard count lies | Echo crystals, wave with crystal shapes, hidden shard | Accounting assert + freeze count → cut echo/wave shapes |
| Trail line across arena | Teleport/recall without history clear | Respawn/fast-travel test → clear ring buffers (15 §6.2) |
| All shards flash together | Shared material uniform instead of instance data | Two-shard test → per-shard sprite data (§11.2) |
| First ultimate hitches | Shader compile / pool instance on first use | First-use profile → prewarm (15 §12) |
| Shards cull at screen edge | Sprite visibility bounds too small | Edge-of-screen capture → widen bounds (§13.4) |
| Ultimate cost invisible / confusing | Cost beat merged with hurt feedback; purple read as corruption | Naive tester: "what did that cost you?" → §10.3/§10.4 |
| Scythe reads as corruption | Crescent + purple-adjacent staging; ground fill ring | Colour audit: scythe stays white-gold `[Sourced, 15 §8.2]`; ring = discrete shards (§9.3) |
| Dual clusters merge into one blob | Clusters too close at diagonal facing | Diagonal capture → cluster gap/height asymmetry (§7.1) |

## 15. Chapter 1 / vertical-slice scope

Live availability: **Dual daggers + Dawnbrand (S1) in Ch1 only** (D26). Sword/Scythe are **PAUSED — no Ch2/Ch4 (or any chapter) unlock schedule** until a later Neonyne decision unpauses them; Cinder Halo/Umbral Lance story beats do not schedule a form. S2/S3 milestone source is DECIDED (studio LEDGER D12, BOUNDARIES approvals record), but the canon nodes/beats that grant S2/S3 are still unnamed and no Ch1 grant exists — S2/S3 stay locked throughout Ch1 in current data. The table below is therefore **paused/spec-ready staging material** `[Proposal]`, not a production order and not player availability — do not build VS-A–VS-D/full-kit stages while paused:

| Stage | Build | Proves |
|---|---|---|
| VS-A | Orbit (all contexts §5.2) + Sword Ready + basic combo + assemble/disperse | Count, silhouette, gap rule, 12-separate-2D-sprite architecture, capture harness |
| VS-B | Dual Blades Ready/basic + Switch Sword↔Dual + dash tuck | Switch staging, assignment, cancel integration (25) |
| VS-C | Scythe Ready/basic + S1 skills all forms | Third silhouette, gather grammar, telegraph coexistence |
| VS-D | S2/S3 skills all forms + Sword ultimate (cost beat) | Full beat catalogue, ultimate staging, worst-case frame |
| Full-kit staging complete | All 3 forms, 3 skills + ultimate each staged, sanctuary/death/dialogue orbit states (player unlocks still follow canon chapters above) | Complete staged kit; remaining ultimates reuse §10.1 pattern |

Cut order if time squeezes `[Proposal]`: paused-form material is cut first (it is already paused, D26) — never cut live Dual dagger readability to fund Sword/Scythe staging. A paused form that exists only as spec text is not "in" — say so in the digest instead of implying coverage.

## 16. Anti-patterns (ban list — instant review flags)

- Solid weapon mesh, hilt, grip pose, or shards fused by glow/trail into one silhouette `[Canon]`.
- Spawning/despawning/duplicating shards; echo crystals; crystal shapes inside waves/projectiles that inflate the count.
- Per-shard nodes with own materials/lights/particles; per-shard hitboxes; shard collision blocking movement `[Sourced, 60 §7.3]`.
- Assembly gating input, eating the 200 ms buffer, or dispersing to orbit between swings.
- Colour-coding forms (elemental tints) or purple/red/blue form identity — reserved palette `[Canon]` (blue is Elyra's back spine core (no chest core), not a form tint); form = silhouette + rhythm + audio.
- Filled ground shapes for Elyra's areas; lingering white rings that read as sanctuary/telegraph; trails brighter than shard heads.
- Sustained E3 emissive, bloom-dependent readability, translucent shards over telegraphs.
- RNG choreography, mid-flight re-assignment, snap-to-start on interrupt, teleporting orbit slots on facing flip.
- Authoring/checking forms in Blender front view or editor zoom only; beauty captures as proof `[Sourced, 15 §13/25 §12]`.
- Quoting this file's `[Proposal]` numbers as proven, or owners' numbers from here instead of from 07/15/25/48/49.

## 17. QC gates — all NOT RUN
**Gates (2026-12-28): NOT RUN;** owner = roles/04 + roles/08; checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

Independent QC decides code/proof claims only; makers never self-QC code/proof, art status is `blockout / candidate / production` (58 §11A.1) and the look verdict is Neonyne's — no independent art-QC gate (PB-D14) `[Canon master ruling]`. Internal real-Blazium-renderer capture is mandatory for visual work; screenshots go to Neonyne only on ask. Until a gate runs with evidence in the ticket, its status is **NOT RUN** — not "basically done".

| Gate | Criterion | Status |
|---|---|---|
| SH1 Count | Live leg: idle/dialogue freeze-frames show **0 floating crystals** (D24), combat shows held Dual daggers only. Paused leg (DEFERRED until unpause): 12-crystal count/accounting assert | NOT RUN |
| SH2 Form identity | Greyscale phone-size captures, 8 facings × Ch1 Dual daggers + Dawnbrand S1 (Sword/Scythe legs DEFERRED/paused, no chapter schedule — §15) at locked pitch: form named ≤1 s, Elyra findable, face/torso unoccluded | NOT RUN |
| SH3 Instant response | Frame-step (live Dual): press→first dagger-layer motion ≤1 frame; contact on data timeline ±1 frame at 60 fps. Switch leg DEFERRED/paused | NOT RUN |
| SH4 Telegraph coexistence | Worst frame (ultimate + 6 enemies + 3 telegraphs; DEFERRED leg: night + rain — 72 decision/fixed Ch1 day): §12 occlusion/value rules hold; telegraph edge = damage edge (07/15 tests) | NOT RUN |
| SH5 Arc/hitbox agreement | Arc edge vs hitbox edge stand-tests per form/skill; whiff/hit presentation differ; no shard-touch damage outside active window | NOT RUN |
| SH6 Ultimate cost read | Naive tester states cost + enhancement unprompted; cost beat distinct from hurt; 1 HP cast staging matches 48 paid/debt rule | NOT RUN |
| SH7 Audio identity | Eyes-closed Dual combo naming; muted-phone visual twins complete (25 F6). Sword/Scythe/switch chimes DEFERRED/paused | NOT RUN |
| SH8 Performance | Device (12 GB RAM class first, D27 guides/WARN debt, no hard RAM cap): live Dual dagger layer measured in capture, frame time holds in worst fight, no first-use hitch, 10-min thermal check (08 owns method). 12-shard draw budget DEFERRED/paused | NOT RUN |
| SH9 Interrupt robustness | Scripted dash/hurt/switch/ultimate interrupts at every beat phase: no snap, no lost shard, no stale trail, buffer behaviour per 25 F4 | NOT RUN |
| SH10 Context states | Village/dialogue/sanctuary/death/respawn: Elyra reads with 0 floating crystals and daggers hidden outside combat (DEFERRED leg: fast-travel — no Ch1 network, 95); trail history cleared | NOT RUN |

## 18. Open decisions

> Namespace: local decisions in this file are **70-Q<n>** (renamed from this file's former local PB-D<n> labels, Playbook cycle 3); **PB-D<n>** alone always means the BOUNDARIES locks PB-D1–PB-D15.

| # | Decision | Owner / needed by |
|---|---|---|
| 70-Q1 | Ultimate cost-beat colour: RESOLVED dark-red (RED danger language); purple = corruption + scarf/inside lining (<15%, D25) only | 15/25/30 |
| 70-Q2 | Camera pitch: RESOLVED −35.264° locked | 50/01 |
| 70-Q3 | RESOLVED: Ch1 = Dual + Dawnbrand only, full kit staged per §15 but unlocked by canon chapter; remaining open = which canon nodes/beats grant S2/S3 (LEDGER D12 source decided, nodes unnamed) | 49/progression; before S2/S3 data authoring |
| 70-Q4 | Shared slot cooldowns confirmation (presentation assumes no refresh flash on switch) | 48/49/07; before skill data authoring |
| 70-Q5 | Disperse delay after combat (2.5–4 s seed) + manual disperse input existence | 07/16; VS-A tuning |
| 70-Q6 | Shard shadow casting on/off; emissive tier values in shipped lighting | 24/15 + capture proof; VS-A |
| 70-Q7 | RESOLVED route: batched custom ribbon (here/15 §6.1); GPUParticles trails are unavailable on locked `gl_compatibility` (PB-D6, 15 §4) and are not a contest option — only ribbon cost/points remain to measure | 15 + prototype measure; VS-A |
| 70-Q8 | Skill working beats §9 vs final skill designs/names (07/49/writers) | Lead B; beats re-staged if jobs change |
| 70-Q9 | Local vs global hitstop effect on shard springs | 25 Gate F3; before feel lock |

## 19. Checklist (copy into the ticket)

Per form/skill/ultimate beat:

- [ ] Allocation sums to 12; class/side tags valid; validator green
- [ ] Gather → Commit → Strike → Return beats staged; return ends in Ready allocation or Orbit, nothing unaccounted
- [ ] Silhouette nameable greyscale at phone zoom, locked pitch, diagonal facings; gaps (§7.1) hold; anchor-to-hand gap visible
- [ ] Press answered next frame; contact sync (flash/sparks/audio/ hitstop) on data timeline; whiff ≠ hit; refusal quiet <100 ms
- [ ] Arc edge = hitbox edge; no filled ground shape; occlusion/value rules (§12) hold in worst-case capture
- [ ] Trail/emissive inside §11 tiers; white-gold only; no purple/red except ruled cost/hurt beats; Low tier read unchanged
- [ ] Interrupt paths (dash/hurt/switch) re-target without snap; trail history cleared on teleport/recall
- [ ] Draw calls/tris inside §13.5; pooled VFX prewarmed; no per-frame allocation in director update
- [ ] Capture set attached (15 §13.1); gate rows claimed honestly PASS/FAIL/NOT RUN; independent reviewer named
Per release of this system: SH1–SH10 evidence or explicit NOT RUN list in the digest; BOUNDARIES/ROUTER/index sync is the integrator's same- change duty `[Canon standing rule]` — this file landing alone is not "synced".

## 20. Sources (accessed 2026-12-27; URLs verbatim from search results)

- Sources: 6 pre-trim URL(s) (2026-12-27), not retained — re-verify before quoting (44).
