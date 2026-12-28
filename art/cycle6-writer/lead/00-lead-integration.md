# Eclipsia Cycle 6 — Writer lead integration (candidate)

Skills: `eclipsia_game_dev` (canon) + `game_making_workflow`
(story team: canon check → writer → continuity → integrator →
playtest). Gate 0/2. Text only, no VO, Ch.1 dialogue only.
**Candidate, not integrated, not final. Independent continuity QC
is a separate later pass — maker ≠ checker; this lead note does
not self-QC or promote anything.** No live canon edits made;
findings below are recorded here only.

Base: Cycle 5 writer PASS candidate; canon gdd §32 (shard-assembled
weapons identity law, Neonyne Cycle 5), §27 (forms/ultimate),
§3.4 (ultimate self-damage), §31 (Second Bowl/speaking ledger/
play-window/journal), §26 (white shards).

## The ≤3 polish items (work items, disjoint team scopes)

1. **Main dialogue — §32 shard wording** (`../main/`): 5 deltas
   (`ch1_sanc_009/011`, `ch1_boss_002/005`, `ch1_close_005`) +
   3 carried Cycle 5 deltas on the 122-line Cycle 4 base; IDs,
   speakers, triggers, order, line count unchanged. Lead check:
   validator re-run by lead, 12/12 PASS [ran]. Nia's kept
   `ch1_boss_009` "Blades. Whatever." is silhouette naming per
   §32.1, not an owned-weapon claim — accepted, flagged for QC.
2. **Side quest — Second Bowl** (`../side/`): one Ch.1 quest only
   (`sq_west_second_bowl`), 8 order/ageing/knowledge deltas,
   Tomas/Vey silent, ledger 2/2, `play_window: ch1`, reward =
   knowledge + world change only. Lead re-run: validator 15/16,
   one real FAIL — Alba bark `bark_..._alba_active_02` "Cart comes
   home when it is fed, child." (Cycle 5 delta) trips the
   unsaid-sentence vocab ban (home). Side writer/QC to resolve:
   exempt literal cart-home with recorded rationale, or reword;
   lead does not edit the disjoint side pack. Hands-on-pot staging (shards
   orbit, §32) needs combat/integrator confirmation — no number
   changed by text.
3. **Lore strings** (`../lore/strings.json`): env/codex strings,
   `play_window: ch1`, no weapon/ultimate vocabulary. Lead
   re-run after pack landed: validator 37/37 PASS [ran]
   (env=22, codex=7, shard codex states white/gaps/scatter/
   not-held).

Deferred, not rejected: any further Ch.1 line polish, aged/Ch.2+
text (needs C2 authorisation), Tomas dialogue, second side quest.

## Canon consistency — shard weapons (§32) + ultimate (§27/§3.4)

| Rule | Ch.1 text verdict |
|---|---|
| Shards are the weapon; Elyra owns/equips/sheathes none (§32.1) | PASS candidate — "my shards", shards hold shape/sing in formation; no grip/hilt/sheath/forge/loot string in main/side/lore player text |
| Visibly forming, gaps countable (§32.2/§32.3/§32.6) | PASS candidate — sanc_009 stage now instructs separated segments + gaps; sanc_011 "in pieces" |
| Dual Blades Ch.1 only; Sword Ch.2, Scythe Ch.4 (§27.2) | PASS — no Sword/Scythe/Cinder Halo/Umbral Lance in Ch.1 player text |
| Ultimate Ch.8 Eclipse Requiem, form-enhancing, locks form 12 s, shared gauge (§27.1–27.2) | PASS by absence — correctly unnamed/unhinted in Ch.1; do not foreshadow |
| Ultimate self-damage: balanced, never punishing, never below 1 HP, no permanent loss, repair beat, upgrades reduce it (§3.4) | PASS by absence in Ch.1. Binding for later writing: never write it as a price/sacrifice/hoard-worthy cost; body-damage + crystal repair only |
| Separate resources: HP / crystal integrity / repair energy / ult gauge / cooldowns (§27 supersession) | No Ch.1 string merges them; keep it that way in tutorials |
| White shards, purple = corruption only (§26/§32.6) | PASS — boss_005 white-in-formation vs purple |

Recorded loose-wording risks (no live canon edit; §32.5 already
supersedes): §27.3 "Two short white crystal blades" / "One long
white crystal sword" and §3.4 "original divine weapon design
becomes visible / original purpose as a divine weapon" are
internal canon shorthand only. The §3.4 phrasing must never reach
player-facing text before the finale reveal (creator/purpose
confirmation is finale-only); ultimate visuals (phantom blades,
shard wings, greatblade) are shard arrangements per §32.4, never
a solid summoned weapon. Recommend a future recorded canon
tidy of §27.3/§3.4 wording — coordinator/Neonyne gate, not done here.

## Validator template

`validator_template.py` (this folder): reusable, config-at-top
checker for future writer packs — unique IDs, speaker allowlist,
box contract (≤90 chars / ≤15 words), forbidden early-reveal and
solid-weapon phrases, required anchors, play_window presence.
Copy per cycle, edit CONFIG, never weaken a check to go green;
a red validator is a finding, not a nuisance. It complements,
never replaces, independent continuity QC + ink recompile +
early-arrival matrix + phone-box (all NOT RUN, integrator-owed).

## Blockers / handoff

Independent continuity QC; side-pack Alba-home FAIL resolution;
ink/string patch, dialogue validator, early-arrival
matrix, recompile, phone-box; Docs Space refresh after any
integration; C2 authorisation for Tomas/aged text. Canon
changes this cycle: none proposed, none made.
