# Eclipsia — Status & Canon Snapshot (2026-12-27)

> **Historical candidate/spec description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Elyra appearance wording below (incl. mechanical gloves/armour dress) is not the current lock.

Ready-to-apply content for the Eclipsia Docs Space. Suggested placement:
new doc, Progress tab, slug `status-2026-12-27`, above PROGRESS.
Labels: [Confirmed] = Neonyne decision/canon · [Candidate] = integrated,
independent QC/device proof owed · [Unresolved] = open decision.
No canon is changed by this snapshot; sources are `gdd-canon.md`,
handoff docs 00–07, PROGRESS/CHANGELOG as of 2026-12-27.

## What Eclipsia is [Confirmed]

Dark-fantasy, story-driven isometric pixel-action RPG in Unity + C#,
for most mobiles (120 FPS render target; 60 Hz combat simulation).
**Linear story with branches — not open world** (gdd §29): one mandatory
authored story spine, wide-linear areas, optional branches that loop back
or rejoin further forward and never skip story beats. Streaming cells are
a technical loading method only. Text-only dialogue, no voice acting;
Chapter 1 dialogue authorised, later chapters not yet.

## Gate status — honest [Confirmed]

- **Chapter 1 is not done. Gate 1A has not passed** (neither
  1A-Greybox nor 1A-Production). Rough progress estimate ~70–75% of
  Chapter 1; the remainder is integration, independent QC, final
  grading and real-device proof — not content creation.
- **No APK has been published or sent.** Publishing/sending needs
  Neonyne's explicit go each time. Hourly GitHub auto-upload is **OFF**;
  manual big upload only when Neonyne asks, secret-audit first.
- Strictly-final assets: **10 HD props** (independent-QC promotion rule).
  Everything else — Elyra C, cast/enemies/boss, VFX, UI, audio,
  city/world sets, ground — is candidate until QC/playtest/device proof.
- Unity licence currently fixed/active. Game icon: **Icon B
  crystal-eclipse integrated** in all Android icon slots [Candidate —
  on-device launcher check owed].

## Elyra [Confirmed identity, Candidate art]

**C Battlefield Wanderer, hood off/down** — approved by Neonyne
2026-12-26 after rejecting the v3 sprite. Short white bob, red eyes/gems,
thin gold halo + round gold ear units, hood-down tattered black cloak,
purple scarf/lining only, black armour dress, mechanical gloves/boots,
white crystal shards as a separate layer. Palette law: white = crystals
only, purple = corruption/scarf/lining, red = eyes/gems/danger,
navy = church/route. Human-look/low-health robot-reveal remains a
concept awaiting a canon decision — not integrated, not canon.

## Art direction [Confirmed]

Pure 2D isometric pixel art, **256 PPU** for new world-space art
(512×256 ground diamond); no 3D models/renders/3D-to-sprite production
(Blender spatial reference only, Sculta not in the pipeline). Existing
48/128 PPU assets are legacy migration inputs, never blindly upscaled.
Pipeline: LibreSprite sprites, Tiled maps, Inkscape icons, LMMS music,
Audacity clean, ffmpeg capture. Consistent art per character and one
cast-wide style family are hard rules; sprites must read on white/light
screens too. Ground overhaul in progress: continuous illustrated terrain,
material transitions, elevation/depth — candidate until independent
review of real Unity captures.

## Story canon snapshot [Confirmed]

- Supreme God **Aevon** created Elyra to protect the world from the
  outside entity, which wants to consume/overwrite it. Aevon sacrificed
  their body as trap/anchor: dead, consciousness trapped in the corpse
  the entity controls. Elyra learns Aevon created her only in the finale,
  from Aevon. Ending: kill/free Aevon → absorb/destroy corruption to
  push the entity back → Elyra loses powers/crystals → quiet life
  helping people.
- **Nia** dies end of Chapter 3 shielding Elyra from a corrupted
  dragon-like monster; the entity first notices Elyra then.
- **Maren Holt** is a man, travelling healer, only suspects Elyra's
  identity until church scouts name her in Chapter 3; lives into the
  epilogue with a corrupted arm, plant healing instead of magic.
- **Seraphine** (Radiance) protects Elyra secretly. Church worships all
  gods as a pantheon, split over Elyra; successor **Selene** is a warm
  older-sister ally. Eight lesser gods split individually after Aevon's
  sacrifice. Artificial beings are free people built by ancient humans,
  not Elyra's siblings.
- World: five regions (West humans/battlefield, South beastfolk, East
  dwarves/dragons, North elves, Center mixed/artificial + ruined divine
  capital Threnos); Exodus from the Center after Aevon's sacrifice;
  species concentrations never exclusive (dragons East excepted).
- Crystal forms: Dual Blades (Ch.1 Dawnbrand), Sword (Ch.2 Cinder
  Halo), Scythe (Ch.4 Umbral Lance), ultimates Ch.8 Eclipse Requiem;
  each form 3 skills + form-enhancing ultimate, formed from white
  crystal shards. No conventional gear; levels + crystal progression.
- 12-chapter working outline (arcs 1–4 / 5–8 / 9–12), not a hard limit.

## Chapter 1 — Ashes of the West [Candidate]

Spine: crater wake → first fight → meet Nia/Maren → first sanctuary /
Dawnbrand / Dual Blades → naming → resonance gate/causeway → Remnant
boss → Briarford first meal → chapter close. Optional branches: Millow,
Veywatch Post, Banner Road Shrine, graves/corruption-front secrets,
Briarford loops; Aldenmere vista is a forward look, later-chapter gate.
Dialogue v2: 104 lines, validator 14/14. Cast/enemy/boss 256 PPU
8-direction sheets integrated as candidates; known risks: Android
texture-cap downscale on cast sheets (~128 effective PPU), Elyra palette
residue, VFX final grading, repetition families, device proof.

## Roadmap [Confirmed]

Canonical roadmap is handoff doc 06 (mirrored in
`ruinlight-design/roadmap.md`; doc 06 wins on conflict) and lives in
this Docs Space — no separate Roadmap Space. Current gate: Gate 1A,
then Chapter 1 completion, then chapters in spine order. Asset final
status is decided by independent QC, not Neonyne verdict; publish/APK,
spend, delete and canon/identity remain Neonyne gates.

## Open decisions [Unresolved]

- Input buffer: 120 ms (design docs) vs 200 ms (implemented) — confirm.
- Cast-sheet density strategy: split sheets / raise Android cap with
  device proof / accept and document.
- Package-id confirmation, keystore creation, splash — release prep only.
- Final Assets Space fate (keep/empty/repopulate with final only).
- Device proof: needs Neonyne's APK go when ready — not requested yet.
