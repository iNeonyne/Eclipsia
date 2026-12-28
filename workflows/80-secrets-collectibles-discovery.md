# 80 — Secrets, Collectibles & Discovery Rewards

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: secrets/collectible sets/discovery signalling+rewards; siblings summarise + link. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**80 resolution:** Secrets readable without colour alone; reserved-colour language per PB-D4/PB-D5 (blue/navy allowed, never a secret cue by itself); accessibility IN SCOPE (PB-D11).

## 0. Verdict

Secrets should make the world feel observant, layered and rewarding to explore—not turn Eclipsia into a checklist. A good secret is a small authored discovery: the player notices something unusual, understands enough to investigate, and receives a reward whose value matches the effort.

**Core laws**
- Discoveries are finite, authored and thematically grouped; no infinite collectible grind.
- No missable character power, Dual/Dawnbrand progression, required quest item or main-story truth is hidden behind an optional secret.
- A secret must have a reason to exist in its location and a reward that reinforces the place, character, history or player convenience.
- Discovery is primarily diegetic. Map markers and completion counts never replace world-readable clues.
- Optional secrets may reward mastery and curiosity, but never punish players who prefer the authored main path.

## 1. Taxonomy

Every discovery is assigned one primary type before placement.

| Type | Purpose | Example reward |
|---|---|---|
| Environmental secret | Hidden space, route, overlook or tucked-away room | View, shortcut, cache, small scene |
| Lore fragment | A credible trace of history, a person or a local event | Journal/codex entry with a source and context |
| Character keepsake | Object connected to a named character or relationship | Dialogue beat, memory vignette, personal prop |
| Regional collection | Finite set of objects that express a region's craft/culture | Set scene, cosmetic/world dressing, curated lore |
| Puzzle discovery | Optional puzzle or unusual interaction | Thematic reward, secret route, recipe |
| Resource cache | Small authored cache placed for route exploration | Modest currency or common consumable |
| Landmark discovery | A vista, hidden landmark place (no sanctuary identity seeded — LEDGER D4 pending, 95) or unusual natural feature | Map knowledge, journal sketch, quiet moment |

Do not create a new type for every reward. The type determines discovery language and validation, not a new subsystem.

## 2. Three-distance signalling

A secret should be discoverable without being announced. Use three layers, tuned to the camera and phone screen.

1. **Far signal — curiosity:** silhouette, light, unusual architecture, sound, path gap, repeated motif or a visible destination. It says "something is there" without revealing the interaction.
2. **Near signal — confirmation:** a trail, material change, displaced foliage, footprints, a readable object cluster, a sound that grows clearer, or a sightline that explains access.
3. **Immediate signal — affordance:** the exact climbable edge, interactable, breakable, puzzle noun, opening or inspection point is clear at gameplay zoom.

Rules:
- The far signal may be subtle, but the near/immediate layers must make the route fair.
- Do not hide an interactable solely by placing it under foliage, behind a camera crop or in a colour-only contrast.
- The player should be able to infer a plausible action; avoid invisible pixel-hunts.
- Use environmental storytelling (32), level composition (06), isometric readability (50), interaction prompts (42) and puzzle grammar (75) as appropriate.
- A secret may require only verbs Elyra is guaranteed to have (Dual daggers + Dawnbrand, D26/PB-D2). Paused Sword/Scythe lock nothing, optional secrets included, until a later decision unpauses them — no chapter schedule, no "future form" revisit advertising. Secret access is soft gating only (D28): no border/wall ring or story-flag load gate hides a secret route.

## 3. Placement and pacing

- Place secrets along authored routes, at meaningful detours, behind optional mastery tests, and at landmarks visible from safe viewpoints.
- Avoid uniform spacing, identical alcoves, repeated chest silhouettes and secrets placed only to satisfy a quota.
- Vary discovery effort: some are noticed naturally, some require following a clue, some require a short optional puzzle, and a few reward careful observation.
- Do not stack multiple secrets in one camera view if their signals compete.
- Use 21's POI/travel density and 06's local map grammar. A secret should not make the main route ambiguous.
- A secret may be foreshadowed before it is reachable. If so, its appearance must communicate "later" rather than "broken"; the journal/map may record a discovered clue without marking the exact reward.
- Chapter pacing should alternate discovery with combat, story and quiet traversal. Do not let collection interrupts break an emotional scene.

## 4. Sets and completion

A regional set is a finite authored collection with an explicit theme and a meaningful completion beat.

Each set definition records:
- Stable set ID and region/chapter.
- Theme and in-world reason the objects are distributed.
- Exact finite member IDs and source locations.
- Whether each member is missable, revisitable or state-dependent.
- Reward at partial milestones, if any, and final completion.
- Save key, journal language and any NPC/world reaction.
- Dependencies on quests, guaranteed verbs (never paused Sword/Scythe, PB-D2), streaming cells or chapter states.

Rules:
- Prefer small, curated sets over large counts. Do not set a target before the content/reward budget exists.
- Do not use daily/weekly resets, randomised replacement members or duplicate drops to pad completion.
- Partial progress may be communicated in journal prose; avoid a noisy global percentage UI.
- The player must be able to understand what kind of set they found and why it matters.
- If an item is permanently missable due to a one-time world state, the set cannot gate power, core lore comprehension or a completion-critical outcome. Prefer persistent/revisit-safe placement.

## 5. Reward-value law

Match reward value to discovery effort and narrative importance.

| Effort | Suitable reward | Avoid |
|---|---|---|
| Noticed naturally | Small resource, environmental vignette, journal note | Major power spike |
| Followed a clear clue | Useful cache, keepsake, optional lore | Required progression item |
| Solved optional puzzle | Distinctive keepsake, recipe, shortcut, curated lore | Mandatory skill/Dual-Dawnbrand progression |
| Difficult optional mastery | Cosmetic/world recognition, rare authored lore, satisfying cache | Exclusive combat power or missable ending |

Reward rules:
- Character power and mandatory Dual/Dawnbrand progression follow the main authored progression and their owning systems (49/70); secrets do not bypass their balance.
- Key items and inventory data follow 71. A collectible should not be disguised as an ordinary item if its meaning is unique.
- Currency and consumable rewards are budgeted against chapter income and economy rules (19/48); no farm loop.
- Lore rewards must respect canon, knowledge tiers and reveal caps (13/59). A collectible never reveals a central mystery earlier than the story permits.
- Cosmetics or keepsakes may be optional, but do not imply a monetisation or paid unlock system.
- A secret with no meaningful reward should be an environmental detail, not a collectible entry.

## 6. Player communication

- No forced tutorial explaining that every unusual object is collectible.
- Use consistent visual grammar for the same discovery type, but do not make every secret glow.
- On discovery, give immediate, restrained feedback: a small sound/animation and a concise label only when the item identity is not self-evident.
- Journal/map records only what the player has actually learned. Do not reveal hidden locations through a completion map before discovery.
- Optional hints should be diegetic: NPC rumour, environmental clue, journal wording or companion observation. Do not silently add an omniscient radar.
- Respect touch readability: interaction target must be tappable without pixel precision; if multiple targets overlap, use the standard interaction priority (42/77).

## 7. Data, save and streaming

A collectible/discovery definition (56/71) should include:
`id, type, region, chapter, set_id?, source_location, discovery_condition, interaction_id?, reward_id?, lore_entry_id?, visibility_state, revisit_policy, missable_flag, save_flag`.

Validation:
- IDs are stable, unique and referenced by the owning quest/item/lore registry.
- Set membership references existing IDs; no duplicate member or phantom completion.
- Discovery and reward flags persist through save/load, death and streaming unload/reload.
- Re-entering a cell cannot duplicate a one-time reward.
- A discovery requiring a quest state is reachable in the authored order; no discovery requires paused Sword/Scythe (PB-D2).
- A missable item cannot own mandatory progression, combat power, a required story flag or a reveal prerequisite.
- Reward references resolve and obey economy, inventory and canon rules.
- Streaming boundaries do not unload a secret's visible clue while leaving an impossible interaction state.

## 8. Anti-patterns

- Infinite collectible counts, farming, daily resets or repeated random drops.
- Global map full of icons, omniscient radar or completion percentage as the main motivation.
- Hidden power, required Dual/Dawnbrand progression, mandatory lore or ending access behind optional secrets; any secret gated by paused Sword/Scythe.
- Pixel-hunts, colour-only cues, invisible interactions or unfair camera occlusion.
- Repeated chest-in-corner placement with no location-specific meaning.
- Lore fragments that contradict canon or reveal protected mysteries early.
- Collectibles that exist only to increase playtime.
- Permanently missable set pieces with a completion reward that players cannot reasonably recover.

## 9. Gates (all NOT RUN)
**Gates (2026-12-28): NOT RUN;** owner = 80 playbook maker (this file); checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

- **80 SC1 Taxonomy:** every discovery has one type, purpose and owning system.
- **80 SC2 Signal fairness:** representative secrets show far/near/immediate clues and are discoverable at phone gameplay zoom.
- **80 SC3 Reward value:** reward effort/value reviewed by design and economy owners; no optional secret grants mandatory power.
- **80 SC4 Set integrity:** finite member registry, no duplicates/phantom members; partial and complete states tested.
- **80 SC5 Persistence:** save/load, death, streaming unload/reload and repeated interaction do not lose or duplicate rewards.
- **80 SC6 Narrative safety:** lore and keepsake rewards pass canon/knowledge-tier/reveal review; no missable critical information.

## 10. Chapter 1 scope

Chapter 1 should prove the discovery language with a small number of high-quality examples, not mass content:
- One visible clue to an optional secret reachable with guaranteed verbs only (Dual/Dawnbrand, PB-D2) — no "future form"/paused-weapon revisit advertising, if level pacing supports it.
- One short environmental detour with a useful modest cache.
- One optional Dual/environment puzzle reward that follows 75's rules — scope is Dual + Dawnbrand only; Sword/Scythe are paused (PB-D2), so no Sword/Scythe-gated secret in any chapter until unpaused.
- One character- or place-specific keepsake with a short authored reaction.
- A few purely environmental secrets that are not collectible UI entries.

The exact count and rewards remain [Proposal] until the Briarford route and economy budget are reviewed. Keep central Divine War/Aevon/outside-entity mysteries behind their established story reveal schedule.

## 11. Ticket checklist

- [ ] Discovery type, purpose and location-specific meaning stated.
- [ ] Far/near/immediate signals are legible at gameplay zoom.
- [ ] Route/action is fair; no pixel-hunt or colour-only cue.
- [ ] No secret gated by paused Sword/Scythe (PB-D2) or by a border/story-flag load gate (D28); secret routes never block the main path.
- [ ] Set is finite, thematic and has stable unique member IDs.
- [ ] Reward effort/value approved by 19/48 and 71 as relevant.
- [ ] No optional secret gates mandatory power, required lore or ending.
- [ ] Journal/map reveals only what the player has learned.
- [ ] Save/death/streaming/re-entry cannot lose or duplicate rewards.
- [ ] Lore/keepsake passes canon and reveal-tier review.
- [ ] Gates 80 SC1–SC6 recorded with evidence; otherwise NOT RUN.
