---
name: combat-frame-data
description: Design, store and tune Eclipsia combat timing as data — startup, active, recovery, cooldown, cancel windows, input buffering, hitstop duration and RED telegraph timing/shape — for Elyra's Chapter 1 crystal blade and enemy attacks. Use when an attack feels sluggish, unresponsive, unfair, spammable or impossible to dodge, when adding/comparing attacks, or when animation, hitbox and balance numbers disagree. Not for hitbox/hurtbox implementation, encounter fairness judgement, or juice effects.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: gameplay-data
  domain: combat
---

# Combat Frame Data

## Purpose

Make every attack's timing explicit, comparable and tunable in one data table instead of scattered animation lengths, timers and magic numbers. If a player asks "could I have dodged that?" or a maker asks "why does this swing feel late?", the answer must be readable from the row: when the telegraph appeared, when harm became possible, when it ended, when each side could act again, and what could cancel into what.

Frame data is the contract between design, animation, code and QC. Animation illustrates the row; it does not silently redefine it. A change to any number is a balance change and is recorded as one.

## When to use

- Adding or rebalancing any player or enemy attack, dash-attack, or special.
- Combat feels sluggish, floaty, unresponsive, unfair, or spammable.
- Animation, hitbox timing and design intent disagree.
- Comparing two attacks (is the heavy actually slower-but-stronger, or just worse?).
- Setting telegraph lead time, dodge windows, or punish windows.
- Before a playtest/device pass, to state the numbers being tested.

Do not use it to implement collision, decide whether an encounter is fair overall, or add screen shake/particles — see ownership below.

## Owns vs adjacent skills

| Concern | Owner |
|---|---|
| **This skill: frame data** — startup/active/recovery/cooldown values, cancel windows, input-buffer window, hitstop *duration* in the table, telegraph *timing fields* and shape+colour encoding, the tuning loop and its measurements | `combat-frame-data` |
| Hitbox/hurtbox architecture, `DamageData`, health, i-frame implementation, enabling/disabling hit shapes | `godot-combat-system` |
| Whether a telegraph/encounter is *fair*: response opportunity, attack tokens, pack composition, boss patterns | `gamedev-craft-encounters` |
| Juice *implementation*: hitstop timescale mechanics, screen shake, squash/stretch, knockback feel, particles/sound triggers | `game-feel` (+ `particles-vfx`, audio skills) |
| Which attack an enemy chooses and when | `game-ai` / `ai-behavior-trees-utility-ai` |
| How enemies move into range / surround | `context-steering-separation` |
| Damage numbers, economy, progression curves | `game-economy-balance-sheet` / `ability-system` |

Boundary rule: this skill writes the numbers and the windows; adjacent skills implement or judge them. If a tuning change needs a new hitbox shape or a new juice effect, hand that part over — do not absorb it here.

## Definitions (use exactly these)

All durations are stored in **seconds** (authoritative) with a 60 fps frame equivalent shown for readability (`frames = round(seconds × 60)`). Seconds survive refresh-rate and physics-tick changes; "frames" alone do not. State the reference rate whenever frames are quoted.

| Phase | Meaning | Player can… | Harm possible? |
|---|---|---|---|
| **Telegraph** (enemies; part of startup) | Warning shown before harm; starts at first perceivable cue | Move, dodge, interrupt if allowed | No |
| **Startup** | Input/decision accepted → first active instant | Only buffered/cancel-listed actions | No |
| **Active** | Hitbox can deal harm (may be several sub-windows) | Nothing except listed cancels | Yes |
| **Recovery** | Last active instant → actor can act freely again | Buffer next input; cancel only in listed window | No |
| **Cooldown** | After recovery (or from a stated anchor) before *this same move* can start again | Other moves, unless locked | No |
| **Cancel window** | Sub-interval of active/recovery where a listed action may interrupt the rest | The listed action only | Per new move |
| **Hitstop** | Brief freeze/slow on a landed hit; duration is data here, effect is `game-feel` | Input still buffered, not eaten | Frozen state |
| **Input buffer** | How early a press is remembered and executed at the first legal instant | Press slightly early without loss | — |

Anchors must be named: cooldown `from_start`, `from_active_end`, or `from_recovery_end` — never an unanchored "2 s cooldown". Total move time = startup + active + recovery. **Advantage on hit/block** = defender's time until they can act − attacker's time until they can act; positive means attacker acts first. Record it for any move meant to be punishable or safe.

## Frame data as data

One row per move, in a single table/resource the game reads (not constants copied into scripts). Minimum columns:

```text
id, actor, startup_s, active_s, recovery_s, cooldown_s, cooldown_anchor,
telegraph_s, telegraph_shape, cancel_into[], cancel_from_s, cancel_to_s,
buffer_s, hitstop_s, move_speed_mult, turn_allowed, interruptible_by[],
damage_ref, notes, status   # status: candidate | qc-pass | user-approved
```

Rules:

- `telegraph_s ≤ startup_s` for enemies; the telegraph starts no later than `startup_s − telegraph_s` and the shape is fully readable before active begins.
- Multi-hit moves list each active sub-window (`active: [0.10–0.16, 0.24–0.30]` relative to move start), never one long active block that ticks every physics frame — per-hit i-frames are `godot-combat-system`'s side of the contract.
- Movement during a move is data too (`move_speed_mult`, root-motion distance, `turn_allowed`), because a "fast" attack that roots the player feels slow.
- No row ships with `status: candidate` presented as final. Numbers below are starting candidates to tune, not canon.

### Starting candidate table (Chapter 1, tune — do not treat as approved)

| Move | Startup | Active | Recovery | Cooldown | Cancel window | Hitstop | Notes |
|---|---:|---:|---:|---:|---|---:|---|
| Elyra blade slash 1 | 0.12 s (7f) | 0.10 s (6f) | 0.22 s (13f) | 0 | → slash 2 / dash from 0.16 s | 0.04 s | Shards appear only in active (A-114) |
| Elyra blade slash 2 | 0.10 s (6f) | 0.10 s (6f) | 0.24 s (14f) | 0 | → slash 3 / dash from 0.15 s | 0.04 s | Slightly faster chain, longer tail |
| Elyra blade slash 3 (finisher) | 0.16 s (10f) | 0.14 s (8f) | 0.38 s (23f) | 0.30 s from recovery end | → dash only, from 0.34 s | 0.07 s | Committed; punishable if whiffed |
| Elyra dash (reference) | 0.03 s | — (i-frames per combat skill) | 0.12 s | 0.45 s from start | Cancels slash recovery as listed | 0 | Buffer 0.12 s so touch input isn't eaten |
| Enemy light swipe | 0.45 s, telegraph 0.40 s | 0.12 s | 0.55 s | 1.20 s from recovery end | None | 0.03 s | RED wedge telegraph (see below) |
| Enemy heavy slam | 0.80 s, telegraph 0.75 s | 0.16 s | 0.90 s | 2.50 s from recovery end | None | 0.06 s | RED disc telegraph; big punish window |

Sanity checks before playtest: enemy telegraph ≥ ~0.35 s for a first-seen light attack on touch controls; player total slash ≤ ~0.45 s; finisher recovery visibly longer than light recovery; no cooldown so short the best move is always the same button.

## RED telegraphs: shape + colour, never colour alone

Eclipsia lock: enemy harm telegraphs are **RED**. Colour alone is not a readable signal (colour-vision deficiency, bright Briarford backgrounds, small phone screen), so every telegraph also carries a distinct **shape** that matches the actual harm area:

| Harm area | Shape | Encoding |
|---|---|---|
| Directional swipe / cone | Wedge/sector outline pointing the harm direction | RED fill, brighter RED edge, wedge angle = hitbox angle |
| Point/area slam | Disc with shrinking inner ring showing time-to-impact | Ring closes exactly at active start |
| Line / charge path | Rectangle strip along the path, chevrons toward travel | Strip width = hitbox width |
| Ring / nova | Annulus with safe centre clearly unfilled | Inner hole = genuinely safe |

Rules: shape geometry equals harm geometry (a telegraph smaller than the hitbox is a lie); fill alpha ramps or ring closes so *time remaining* is readable, not just area; telegraph is drawn under actors but above ground, readable at game size on the POCO screen; player-owned effects never use RED telegraph shapes, so RED always means "enemy harm here, soon". Whether the resulting window is fair is judged by `gamedev-craft-encounters`; this skill guarantees the timing fields and encoding exist and match the row.

## Cancel windows and buffering

- List cancels explicitly per move (`cancel_into: [slash_2, dash]`); "cancellable" without a target list is not data.
- A cancel window opens no earlier than the active phase has had a chance to connect, unless the move is explicitly a feint.
- Dash-cancel is the player's safety valve: allow it from recovery earlier than attack-cancels, so defence is always at least as responsive as offence.
- Input buffer ~0.10–0.15 s on touch; buffer the *intent*, execute at the first legal instant, and never let hitstop or recovery eat a buffered press.
- Enemies do not cancel out of recovery except by a listed, telegraphed escape; silent enemy cancels read as cheating.

## Hitstop

Duration lives in the row (light ~0.03–0.04 s, heavy/finisher ~0.06–0.08 s, kill slightly longer). Implementation (timescale, who freezes, overlap handling) is `game-feel`. Data rules: hitstop applies on landed hits only, never on whiff; attacker and victim freeze together or the victim only — pick per move and record it; total frozen time per combo stays under ~0.25 s or responsiveness dies; buffered input survives hitstop.

## Workflow

1. **State the intent in one line** per move: role (poke / finisher / punishable heavy), who it threatens, what the correct response is.
2. **Write the row** from the candidate table or a comparable existing move; name cooldown anchor, cancels, telegraph shape.
3. **Check the arithmetic**: totals, advantage on hit/whiff, telegraph vs startup, cancel opening vs active end. Fix impossible rows on paper.
4. **Wire data → game**: one source table read at runtime; animation length matched to startup+active+recovery, hitbox enabled only in active windows (implementation via `godot-combat-system`).
5. **Measure, don't vibe**: run the tuning loop below; change one variable per iteration.
6. **Record**: update the row, note what changed and why, set `status` honestly; independent QC scores it (maker ≠ QC).

## Tuning loop (device-measured)

Desktop feel lies: touch latency, screen size and refresh rate on the target phone change every window. Loop:

1. Pick one question ("can a fresh player dodge the swipe after seeing the wedge?").
2. Baseline: record current row + a short capture at game size.
3. Change **one** number by a meaningful step (±0.05 s, not ±0.005 s).
4. Test on device (POCO X6 Pro class) when available: 10 attempts, count successes, note input method. Headless/desktop runs are pre-checks, labelled as such.
5. Keep, revert, or step again based on counts, not impressions. Log the result next to the row.
6. Stop when the intent line is true for a fresh player, not only for the maker who knows the timing.

Measure input-to-active latency end-to-end at least once per input method (touch button, virtual joystick + button); if latency eats >⅓ of a telegraph, lengthen the telegraph rather than blaming the player.

## Eclipsia locks (override generic advice)

- **A-114 combat canon (user, 2026-12-29): Chapter 1 = one crystal blade. Shards appear on attack only — no idle floating crystals.** Dual / Sword / Scythe forms are later chapters; do not add frame rows, cancels or telegraphs for them in Chapter 1. Shard visuals exist inside the active window (plus a brief, listed fade), never as a permanent idle element.
- Enemy telegraphs are RED with shape encoding as above; no other colour telegraphs.
- Chapter 1 first, simple layout, high top-down 2D presentation; timing must read at game size on a phone, not in a zoomed editor.
- Blazium + GDScript, Android, POCO X6 Pro 5G (12 GB) class target; touch is a first-class input, so buffer/cancel generosity is tuned for touch first.
- **QC ≥ 70 to pass, maker ≠ QC** (independent reviewer scores timing/readability against the intent line). **Candidate ≠ done**: a row is done only after QC pass, integration, device proof and the user's verdict. Until device testing actually runs, report **device NOT RUN** — never imply phone feel from desktop runs.
- No paid tools, no script-bearing installs for this skill; docs-only, free.

## Pitfalls

- **Animation-defined timing**: retiming an animation silently rebalances combat. Data is authority; animation follows.
- **Unanchored cooldowns** and totals nobody computed — the classic "why can it spam?" bug.
- **Telegraph shorter than reaction + touch latency**, or shape smaller than the hitbox: reads as unfair even when numbers look fine.
- **Colour-only telegraphs**: invisible to some players, washed out on bright ground.
- **Cancel windows that open before active connects**: optimal play becomes cancelling every swing; damage and feel both break.
- **Hitstop on whiff / stacked hitstop**: mushy, unresponsive combat.
- **Tuning by maker feel**: the maker anticipates their own telegraphs. Fresh-player counts or it didn't happen.
- **Frame counts without a reference rate**, or seconds in one row and frames in another.
- **Scope creep into parked forms** (Dual/Sword/Scythe) before Chapter 1's single blade is proven.

## Proof

A frame-data change is proven when all applicable items are shown, with PASS / FAIL / NOT RUN stated plainly:

- [ ] Row(s) in the single data table, arithmetic checked (totals, advantage, telegraph ≤ startup, anchors named).
- [ ] In-game capture at game size showing telegraph shape+colour, active moment, and recovery, matching the row.
- [ ] Dodge/punish test counts (e.g. 8/10 fresh-player dodges) for enemy moves; combo/cancel test for player moves.
- [ ] Independent QC score ≥ 70 from someone other than the maker, against the intent line.
- [ ] Device run on POCO-class hardware with touch input — or explicitly **device NOT RUN**.
- [ ] User verdict before anything is called done; until then it is a candidate.
