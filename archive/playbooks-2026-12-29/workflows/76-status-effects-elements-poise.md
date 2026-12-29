# 76 — Status Effects, Elements & Poise/Stagger

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: status-effect taxonomy/stacking, elemental application & reactions, poise/stagger/interrupt system. 07 owns combat rules, 48 owns numbers/dominance math, 49 owns skill nodes, 61 owns which…. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**76 resolution:** Status/danger language: RED = danger/telegraph, purple = corruption (plus Elyra's matte scarf/lining, PB-D5 — never a status/danger cue), white = Elyra/sanctuary; every status readable without colour alone (accessibility).

## 0. Verdict

Keep the system small enough to read on a phone in iso: **few statuses,
each with one job, one icon, one colour/shape language, and a visible
buildup before it triggers.** [Proposal] Chapter 1 ships at most
**4 player-applied statuses + corruption (73) + stagger**; new
statuses are added only when an enemy/skill cannot be expressed with
the existing set. Complexity lives in combinations the player chooses
(Dual dagger + skill — the only live form, D26; Sword/Scythe
paused/spec-ready, idle 0 floating crystals D24), not in a
spreadsheet of debuffs.

## 1. Taxonomy (one job each)

| Class | Job | Eclipsia examples [Proposal] | Never |
|---|---|---|---|
| Damage-over-time | reward sustained Dual use (D26) | burn (Cinder), bleed/sever | two DoTs same source stacking silently |
| Control | create a window | stagger (poise break), root/slow, interrupt | hard stun chains on player |
| Vulnerability | reward setup | exposed (defence down), marked | invisible % with no icon |
| Resource | change decisions | skill-charge gain/drain, cooldown shift (legacy `shard-charge` naming is paused/spec-ready only, D24/D26) | hidden economy (19) |
| Corruption | story system (73) | corruption stages on enemies/places | generic poison reskin |
| Buff (Elyra) | Dual identity | Dual-enhanced states, meal buffs (78); paused-form buffs spec-ready only (D26) | permanent stacking buffs |

Every status definition is data (56): `id, class, buildup_rate,
threshold, duration, tick, stack_rule, cleanse_rule, icon, vfx_id,
sfx_id, immune_tags, boss_rule`. No status exists only in code.

## 2. Buildup before trigger (fairness)

[Sourced pattern] Separate the immediate hit reaction from a buildup
gauge: light hits flinch, sustained pressure breaks poise. Applied to
statuses: most statuses **build up** (visible arc/bar over enemy,
icon filling) and trigger at threshold — the player sees it coming
and can choose to push or switch. Instant-apply is reserved for
weak, short effects (slow) and Elyra buffs.

- Buildup decays after a quiet window [Proposal 4 s]; decay is shown
  (bar drains), never silent.
- Threshold scales by enemy class (61): regular / elite / boss.
  Bosses resist control duration, never become immune to the whole
  system — a build must never be fully dead (48 viability).
- Player-side statuses: telegraphed application (≥0.45 s [Canon]),
  one control status at a time on Elyra, cleanse by dash/sanctuary/
  item per definition. No stun-lock: post-control immunity window.

## 3. Stacking & refresh law

One rule per status, declared in data, from this closed set:
`refresh` (duration resets) · `stack_intensity` (cap N, shown as pips)
· `stack_duration` (cap total) · `independent` (rare, DoT only) ·
`replace_stronger`. Default is `refresh`. Caps are hard; UI pips show
the cap so players stop wasting application. Same-status from two
sources (skill + environment) follows the same rule — source is
recorded for telemetry (23), not for special cases.

## 4. Elements & reactions

- Weakness/resistance multipliers are 48 §5.4's numbers (ordinary preference 1.15–1.25× / 0.80–0.90×; 1.35/0.65 major counter only, stacking cap there). This file owns application logic:
  which hits carry an element, buildup rates, reaction table.
- [Proposal] Reactions are **pairwise and few**: at most one reaction
  per element pair, with a per-enemy reaction cooldown (~1 s
  [Sourced pattern]) so rotations matter and effects don't chain
  into unreadable bursts. Reaction consumes the weaker status —
  stated in the skill tooltip (49/16), never hidden.
- The Dual crystal daggers are **not** element-coded by colour (30:
  silhouette/motion/value only; white crystal + glowing white cracks,
  D26, never purple/gold-metal). Element comes from skills/nodes
  (49), shown by icon + hit VFX shape, so weapon identity stays clean.
  Paused Sword/Scythe element rows are spec-ready only.
- Early-visited region (D28): statuses apply at band-scaled values
  and remain cleansable there; no status, buildup, or cleanse source
  is story-flag load-gated or border-locked — gating is quest
  refusal / `sealed_by_story` interactables only.
- Environment can apply elements (brazier = burn source, ford =
  wet/slow) only where 06/53 authored it and the noun reads clearly
  (75 affordance law).

## 5. Poise / stagger / interrupt

Two axes [Sourced]: **reaction tier** (immediate: flinch < stagger <
knockback < down) vs **poise gauge** (sustained pressure → break).

- Each attack declares `reaction_tier` + `poise_damage` (25 frame
  data carries timing; values tuned with 48). Each enemy declares
  `resist_tier`, `poise_max`, `break_duration`, `break_vuln`.
- Hyper-armour windows are authored per enemy attack (18/61), shown
  by a consistent tell (stance/glow shape, not colour alone), and
  declare what they ignore: flinch / stagger / everything.
- Break: enemy interrupted, vulnerable window [Proposal 3–5 s
  regular, shorter boss], gauge resets, **post-break immunity**
  prevents stun-lock loops. Break is a reward beat: distinct sound,
  icon flash, brief slow emphasis only if 25 feel budget allows.
- Elyra poise: generous; heavy hits interrupt skills only where 07
  declares, dash always escapes control after the immunity window.
  Ultimate self-damage [Canon] never triggers her own stagger.
- Interruptible enemy casts get the interrupt tell (icon/shape);
  uninterruptible casts look different. Never both on one animation.

## 6. Readability budget (phone iso)

- Max **3 status icons** shown per enemy (priority: control >
  vulnerability > DoT); the rest still tick but don't render icons.
  Boss frame may show all (16).
- Icon = shape + fill state; colour supports, never carries alone
  (51). Buildup arc uses the icon's shape language.
- Damage numbers, if any, are 16's call; status ticks aggregate
  (one number per second per status) to avoid number soup.
- VFX per status: one looping tell + one trigger burst, pooled (15)
  inside the D27 resident guides (over-guide = WARN debt, no hard
  RAM cap);
  corruption purple never reused for generic poison (30/73).

## 7. Production & testing

- StatusDef/ElementDef/PoiseDef schemas + validator (56): unknown
  icon/vfx, missing cleanse rule, uncapped stacking = build error.
- Simulation tests (40/48): time-to-trigger per live Dual rotation (paused-form rotations excluded, D26),
  break cadence per enemy class, reaction uptime, degenerate loops
  (permanent control, infinite resource) audited like 48 builds.
- Greybox arena test (60): one enemy per class, scripted rotations,
  capture at phone size for icon/arc readability (58).

## 8. Anti-patterns

Status soup · hidden multipliers · boss fully immune to a build ·
stun-lock either direction · reaction chains nobody can read ·
colour-only element coding · DoT that out-damages active play ·
cleanse with no source · poise bar on every fodder enemy (clutter).

## 9. Gates (all NOT RUN)
**Gates (2026-12-28): NOT RUN;** owner = 76 playbook maker (this file); checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

- ST1 taxonomy closed; Ch1 ≤4 player statuses + corruption + stagger.
- ST2 buildup visible/decay shown; trigger predictable in playtest.
- ST3 stacking caps enforced by validator; UI pips match data.
- ST4 reaction table pairwise, cooldown enforced, tooltip-accurate (DEFERRED leg: reactions involving later-form statuses — burn/exposed/slow, §11; Ch1 leg = sever-bleed/corruption/stagger pairs only).
- ST5 poise: break cadence measured per class; no stun-lock in
  simulation or playtest; hyper-armour tells readable greyscale.
- ST6 phone capture: ≤3 icons/enemy readable at gameplay zoom.

## 10. Sources

[Sourced] Reaction tiers vs groggy gauge, post-down immunity:
https://devcol.net/blog/2026-11-17-pseudo-hit-reactions-groggy-break-fall
Stagger gauge + reaction cooldown pattern (reference game wiki):
https://arknightsendfield.wiki/news/combat-system-overview/
Poise component feature set (hyper-armour levels, break immunity):
https://www.fab.com/listings/b788d5c9-01de-42ba-a153-5a50f467f724
Eclipsia counts/timings are [Proposal] until ST gates run.

## 11. Worked Chapter 1 slice [Proposal]

Player statuses in Ch1: sever-bleed (Dual crystal daggers, D26)
+ corruption (73) + stagger. Burn (Cinder), exposed (Sword) and
slow (Scythe) are taxonomy rows for **paused/spec-ready forms
(D26)** — not Ch1 slice content, not Ch1 icons, and not scheduled
to a chapter until Neonyne un-pauses those forms. Enemy-applied: corruption buildup, slow root from
one elite, nothing else in Ch1. Boss: poise break window is the
exam reward; control durations halved, never immune. Ch1 icons: sever-bleed + corruption + stagger,
all shape-distinct at phone size (later-form icons with their forms).

## 12. Ticket checklist

- [ ] StatusDef complete: class, buildup, threshold, stack rule,
      cleanse, icon, vfx/sfx, immunities, boss rule
- [ ] Buildup/decay visible; trigger predictable in capture
- [ ] Stacking cap in data and UI pips; validator rejects uncapped
- [ ] Reaction pair + cooldown declared; tooltip matches data
- [ ] Poise values per enemy class; hyper-armour tell authored
- [ ] Post-break/post-control immunity prevents stun-lock (sim)
- [ ] ≤3 icons per enemy in populated phone capture
- [ ] Degenerate-loop audit with 48; gates ST1–ST6 stated
