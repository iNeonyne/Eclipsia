# Eclipsia Docs Space refresh pack — Blazium rework (parent applies; Scope E, 2026-12-27; master-cycle docs audit refresh, same date)

> **Master directive:** canonical process authority is
> `~/workspace/Eclipsia-Godot/docs/MASTER_AGENT_INSTRUCTIONS.md`
> (Neonyne adopted 2026-12-27, canon §35) + header rulings; canon
> governs story/design. Priorities Foundation > Core > World >
> Chapter 1 > Polish. Improvement docs (`IMPROVEMENT_BACKLOG/LOG`,
> `RESEARCH_LIBRARY`, `TECHNICAL_DEBT`, `KNOWN_ISSUES`) live in
> `~/workspace/Eclipsia-Godot/docs/` — link them, do not duplicate.

Apply to: Eclipsia Docs Space (`eclipsia-docs`). The roadmap lives in Docs —
there is no separate Roadmap Space. Canonical roadmap stays handoff doc 06
(`~/workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/06_ROADMAP_AND_ACCEPTANCE.md`,
edited first, then mirrored to `~/workspace/ruinlight-design/roadmap.md`;
doc 06 wins on conflict; `gdd-canon.md` wins over both on story/design).
This pack is the Space-facing content; it does not edit canon, doc 06, or
the mirror — the parent/coordinator sweeps those first, then refreshes the
Space from them. Refresh again after every cycle digest and after any
docs/roadmap/story change.

## Header / status block (copy verbatim)

- **Eclipsia** — story-driven dark-fantasy action RPG. Open world (canon
  §30): one connected dense compact continent, ordered main-quest chain,
  diegetic soft gating, regional-band scaling, sanctuary-to-sanctuary fast
  travel, streaming as a core design system.
- **Engine:** Blazium Engine + GDScript (MIT Godot 4.8-base fork), chosen by
  Neonyne 2026-12-27, superseding Unity + C# and the same-day Godot choice.
  Unity/Godot trees, proofs, and exports are reference/history only — no
  gate evidence is inherited from them.
- **Art:** pure 2D isometric pixel art, 256 PPU visual-density intent
  for new world-space art (master §2; Blazium texture/sprite/camera
  density, not a literal Unity setting). LibreSprite sprites, Blazium
  `TileMapLayer`/`TileSet` maps (Tiled greybox/reference only),
  Inkscape icons, LMMS/Audacity audio; Sculta/Blender are not the
  production pipeline.
- **Where we are:** Chapter 1 (West) in progress, chapter by chapter —
  later chapters planned only, not built ahead. **Gate 1A 0/2** (neither
  1A-Greybox nor 1A-Production passed); **Chapter 1 not done/shippable**;
  strictly-final assets = **10**, everything else candidate until
  independent QC; no APK published or sent; device proof NOT RUN.
- **ETA:** estimate ~4–8 more cycles to Chapter 1 ready (basis: doc 06
  §1/STATE velocity; estimate, not a date/commitment).
- **Studio:** coordinator + 5 leads (Ground/Level, Combat/VFX,
  Cast/Audio/UI, Performance/Release/Docs, Writer), each spawning maker +
  independent-QC subagents; one digest per cycle; live roster on Studio
  Live (`eclipsia-studio-live`); final assets in `ruinlight-final-assets`.

## Sections the Space must carry (in this order)

1. **Roadmap (doc 06 mirror)** — STATE digest first, then chapter-by-chapter
   plan and Gate 1A acceptance (G1A-G then G1A-P). Engine wording swept to
   Blazium: Q-10 = Blazium import compression, Q-12 = resource/scene
   streaming, Q-14 = save corpus in Blazium headless autotest; Unity-era
   items (Addressables, Unity-encoder ASTC, EditMode) and Godot-era proofs
   labelled history, never live evidence.
2. **Queues Q-10–Q-14** — same Blazium wording and carried statuses as the
   board pack (`board-update.md`): Q-10 in_review NOT locked, Q-11
   in_review (149.1 MiB all-resident FAIL stands), Q-12 FAIL 4/16, Q-13
   blocked/NOT RUN, Q-14 in_review (44-case corpus). No pass inherited
   across engines.
3. **Proof standard** — truth ladder STATIC → AUTOTEST → IMPORTED →
   RUNTIME → BUILT → DEVICE; verdicts PASS / FAIL / BLOCKED / NOT RUN only;
   NOT RUN ≠ PASS; headless PASS ≠ device PASS; makers never self-QC;
   percentages carry denominators; benchmark ≥3 reference games for
   substantial work.
4. **Canon & story** — pointer to `gdd-canon.md` as source of truth and the
   handoff docs 00–07 (Master GDD, Lore, Story, Gameplay, Art, Technical,
   Roadmap, Decisions). Technical doc wording swept to Blazium (the old
   Unity technical design is archive/history). Elyra identity: C Battlefield
   Wanderer, hood off — short white bob, red eyes/gems, gold halo/ear
   units, tattered black cloak, purple scarf/lining only, no blue outfit,
   corruption visually distinct. Dialogue text-only; Chapter 1 dialogue
   authorised, later chapters not yet. Writers may revise canon/story
   within the dark-fantasy vision, recording changes in canon/docs and
   reporting them in the digest; identity/publish/spend gates unchanged.
5. **Rules** — the standing rules summary (`rules-summary.md` in this pack):
   master directive pointer + priorities, local-first GitHub milestone
   mirror with explicit Neonyne approval for every
   push/PR/merge/release/APK upload (no pre-agreed archive exception),
   delete-don't-archive verified non-needed material, QC independence,
   benchmark rule, verdict language, publish/send/spend + canon/identity
   + listening/device + resume-after-stop gates, internal Blazium
   capture mandatory for visual work (screenshots to Neonyne only on
   ask), MCP/network editor services off without security review +
   explicit go, free-assets-only, agents-only development.
6. **Decisions & open items** — mirror of doc 07 / STATE open decisions,
   each with owner and what would close it; decided items stay decided
   (engine = Blazium is closed, not re-litigated per ticket). Retired
   items removed, not left as live queues: Unity licence/Hub/Asset Store
   steps, Godot templates/export proof, DOTween/Addressables replacements
   as named packages (Blazium-native Tween/ResourceLoader instead).

## Sweep checklist before applying (parent/coordinator)

- [ ] Doc 06 swept to Blazium first, mirror second; Space refreshed from
  the swept text, not edited ahead of it.
- [ ] Present-tense Unity/Godot engine claims gone from Space copy;
  historical mentions labelled history (canon/lore mentions stay).
- [ ] No stale identifiers: `com.neonyne.ruinlight*`, "120 ms buffer"
  (200 ms is the implemented figure), strictly-final quoted without its
  candidate context, Godot APK SHA quoted as current proof.
- [ ] Status numbers match doc 06 STATE exactly (Gate 1A 0/2, final = 10,
  Q-10–Q-14 statuses, ETA basis) — the Space never rounds status up.
- [ ] Final Assets Space (`ruinlight-final-assets`) untouched by this
  refresh except with Blazium-QC-promoted finals; Studio Live
  (`eclipsia-studio-live`) updated from `board-update.md`, dashboard-only.
