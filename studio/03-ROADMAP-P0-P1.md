# 03 — Roadmap: Eclipsia plan (replaces stale P0/P1 body, 2026-12-28)

> **HISTORY / SUPERSEDED (stale-info-audit banner 2026-12-30):** This document is from the Unity / 3D / HD-2D era and is **history/variant only — do not follow where it conflicts** with current truth: final game **2D high top-down, Cainos style anchor, Blazium + GDScript, Unity stopped** (Unity APK stopped by user 2026-12-29), whole-sprite chibi no parts/layers, A-114 one crystal blade, Chapter 1 NOT READY / Gate 1A 0/18. Current authority: `studio/HANDOFF-NEW-MUSE.md` → `studio/WORKFLOW-2026-12-29.md` → `studio/CURRENT.md` truth block. Nothing deleted; kept as variant/history.


> **2026-12-29 locked-style roadmap (candidate, wins on style/camera/scale):** `studio/ROADMAP-STYLE-ARENA-CH1-2026-12-29.md` — arena proof gate to Chapter 1, Playbooks 149-152. Older roadmap below = history/planning input, not current style truth.

> **UNITY WORKFLOW TRUTH 2026-12-29 (user direction, supersedes stale HD-2D/Blazium-first wording below; history preserved, do not follow conflicts):** Eclipsia moves to **Unity** workflow now — proof slice first, then decision gate, no full migration before user look/feel verdict. Chapter 1 first, **grey, no textures, simple layout**, open isometric, mobile Android (POCO X6 Pro class). Art: **3D detailed anime**; 2D kept only for UI/portraits/textures. **Assets kept; Chapter 1 map deleted by user choice, no archive** — rebuild fresh simple in Unity, do not restore/copy old map as active. Characters/mobs: **simple 3D placeholders only; no mob/character 3D models until user says** (Mint CC0 bases are candidate bases only). **MC/Elyra updates only inside hourly studio update**, not separate updates. Gate 1A **0/18**, Chapter 1 **NOT READY**, strictly-final art **0**; device/FPS/touch/listening/playtest/look NOT RUN.
>
> **Clean Unity workflow:** read `workflows/146-unity-unity7.md` first for any Unity task (finder: `python3 workflows/find_playbook.py "unity addressables gltfast humanoid"`). Unity 6.7 LTS compatibility first; **Unity 7 beta feature only if proven better** than 6.7 in recorded test/device proof, labelled beta-risk, with fallback. C# clean structure, data/dialogue/story as text/JSON separate from code, pinned package versions + lockfile, one plugin at a time with proof + licence recorded. Day-1 free stack: URP, Input System, Cinemachine, Addressables, **glTFast (required: Unity cannot import GLB natively; M2 59 + Mint bases are GLB)**, uGUI/TextMeshPro, AI Navigation, Test Framework, Yarn Spinner, DOTween free; UniVRM/MToon only if VRM route (VRM 1.0 only). No paid plugin/purchase without approval.
>
> **Non-negotiables before first Unity build:** **Addressables remote catalog + content-state preservation set up before first build** or small updates never work; durable Android keystore decision; signing break vs Blazium debug APK noted. Small updates = Addressables (GitHub test channel; Play build later = Play Asset Delivery/In-App Updates, self-updater removed). **Humanoid** rig/retarget is the character win (Mint bases unrigged: rig → Humanoid Avatar → retarget proof or honest FAIL).
>
> **Proof tooling (adapted Danm72/ai-gamedev-kit ideas, MIT):** dev-only JSON **bridge** (`get_state`/real input/`screenshot`, localhost, stripped from release/Play), API lookup do-not-guess pinned to exact editor/package versions, **guard** hooks (`tools/unity_guard.py`), **process cap** (`tools/engine_slot.sh`), proof before done (player-camera screenshot at game size, test failed first or independent breaker). CLI stays backbone; Beckett/Unity MCP = live-debug extra only, tested on copy. Independent code QC, makers never self-QC; honest PASS/FAIL/NOT RUN; no push/APK/release without explicit approval for that release; no force-push; Pixel Snapper banned.
>
> **Multi-Muse lanes (user 2026-12-29: include M2 in Unity rewrite; set studio up for two or more Muses):** Lane A (this Muse) = integrator default + Unity proof/core/integration/QC coordination, MC candidate, keep other Muses updated. **M2 (Lane B) now also codes Unity C# in separate claimed files/systems** (Playbook 137 §9 + claim board), plus its Chapter 1 mesh work under the same mesh rules: mesh only, no textures, no mobs/characters, max parallel, do not send/show below 90% QC/reviews, old different = variant keep. Future Muses join as Lane C, D, … by onboarding (137 §9.7), never by editing unclaimed files. One integrator per cycle; disjoint write scopes; interface contracts first; **makers never self-QC code/proof — QC Muse ≠ maker Muse**. Keep M2/other Muses updated with docs only — **never send 3D model files** unless user changes the sharing rule. Hourly studio card on the hour (MC inside it only); hard rule: at 10M tokens left stop everything and upload everything to GitHub.


> **CURRENT TRUTH 2026-12-29 12:00 Asia/Damascus (supersedes stale HD-2D wording below): Chapter 1 first; user does not care about rest yet. Art style: 3D detailed anime. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0. Tokens 152M remaining. Code independent QC route PASS; full suite/device/listening/playtest/look/frozen-tree NOT RUN. Elyra MC merged candidate only, no weapons, hair/face included, not final/integrated; next verdict/retopo/UV/texture/rig. M2: 35 Chapter 1 prop meshes candidate, rest buildings/vegetation/terrain running, mesh only, no textures, no mobs/characters until user says, 90% QC before send. Old different models = variants, do not delete everything old. Playbooks 141 texture, 142 hair, 143 face, 144 rigs/bones, 145 3D animation. Roadmap Space manual update only; this file update does not auto-refresh Space.**
>

> ****Elyra locked design (Neonyne, 2026-12-28, cycle 15, LEDGER D25):** locked refs `~/workspace/elyra-res/front-fixed-512x768-128c.png` + `back-fixed-512x768-128c.png` + `side-nocore-512x768-128c.png` (512×768 masters). White bob, full gold halo, NO ear units; **purple scarf wrap + single long tail KEPT** (resolves D22 scarf ambiguity; purple = scarf + inside lining, <15%); black variant-C combat gown, high slits, long side panels, bare arms/clean seams, black cloth gloves gold trim, armoured thigh boots gold knee diamonds/bands; dress gold minimal. **Core: no chest core (front), no core in side profile, blue segmented spine core on the back upper-back→waist gold-framed (8 orb segments as drawn in back-fixed — supersedes D22 short/3-segment wording, flagged for look verdict).** **Crystals 0 in idle (D24 ditched/paused; refs' floating shards are pre-ditch residue, removed in previews; weapon-form assembly OPEN, combat not redesigned).** Dark-town previews 1x/2x in `studio/evidence/elyra-final-cycle15/previews/`; **user look verdict NOT RUN**; nothing integrated/final.**
>
> **Crystal companion/shards DITCHED/PAUSED for now (Neonyne, 2026-12-28, cycle 14, LEDGER D24):** no floating crystals in Elyra idle design (idle crystal expectation **0**); the 6 faceted white variant-B proposal is **ditched/paused, not a lock**. Existing candidates with floating idle crystals are **non-conforming** for idle — rebuild owed, none final/integrated. **Weapon-form implications OPEN user decision:** Dual/Sword/Scythe shard assembly (keep / redesign / replace) is undecided; combat is **not redesigned** by this update and existing shard code stands as-is pending that decision, not as endorsed final design. `workflows/` sync owed (not edited by this lane).

> Filename kept so existing links survive. This is the whole-game plan
> from the honest baseline at HEAD `6dff073` plus uncommitted cycle-2
> lanes. It does not overwrite canon/story truth, `CURRENT.md` (current
> state), `GATE-MAP.md` (Gate 1A ↔ phase criteria of record),
> `LEDGER.md` (metrics + decision queue D1–D25), or
> `DECISION-PROPOSALS-CYCLE2-2026-12-28.md` (D1/D12 proposals).
> Companions: `04-GATES-AND-QC.md`, `05-TICKET-SYSTEM.md`,
> `tickets/P0-P1-TICKETS.md` (§Cycle 2 tickets C2-*).
> **No invented dates.** Order is by entry/exit gates, not calendar.
> Sizes are relative (S/M/L) until a phase measures real unit costs.
> Every claim is **PASS / FAIL / NOT RUN / BLOCKED** on an identified
> tree; internal/headless checks are never "Chapter 1 ready".

## Locks and standing rules (Neonyne; not re-litigated per cycle)

- **HD-2D:** detailed 2D cast **256×384 runtime cell (masters 512×768 authored in-cell, D23), 8-dir guaranteed / 16-dir
  stretch**, isometric **3D town** (Blender for town/props only),
  **mobile-only Android**, **Blazium 0.9.149 / GDScript**,
  **crystal companion/shards DITCHED/PAUSED (D24): 0 floating
  crystals in idle; 6 faceted white variant-B ditched/paused;
  weapon-form shard assembly OPEN user decision, combat not
  redesigned**, **black cloth gloves with gold trim kept
  (replaces skin-hands lock)**. **Elyra fighting outfit variant C
  direction (2026-12-28, LEDGER D15):** combat gown, high-slit
  layered skirt, thigh boots, light armour, less arm armour; ~~white
  crystals~~ **crystals ditched, 0 in idle (D24)**. Candidate reference only: `~/workspace/imagine_media/media-generation-edit-the-first-image-keep-elyr-0-b92ef05b-18de-4000-846a-a60d31ce266f.webp`
  — not integrated, not approved as final sprite; earlier pixel
  sprite candidate rejected. **Pixel-sprite direction APPROVED
  2026-12-28 (LEDGER D19):** `~/workspace/imagine_media/media-generation-true-hd-2d-pixel-art-sprite-of-0-b36d87e5-aca0-4351-8390-7edc2c548d0d.webp` (true black, purple <15%, white hair, ~~crystals~~ **0 crystals D24**, crimson eyes, antique gold sparse (**dress gold minimal per D22**), contained silhouette, dark background; black cloth gloves gold trim, armoured legs/thigh boots, variant C combat gown). Direction approved only;
  final verdict on the authored 256×384 true-pixel master
  (`studio/evidence/elyra-pixel-master-cycle10/`, candidate in
  evidence, QC owed, not integrated into shipping assets).
  Previous detailed candidate FAIL by 2 artist reviews — do not use it. **Idle poses + black hems APPROVED 2026-12-28 (LEDGER D20):** idle poses **A regal still / B ready stance / C gentle human ALL approved** as context idles (A exploration, B combat, C dialogue) with humanity progression A→C alongside D17 halo damage; **black hems lock** (no white/grey lining); B authored first (cycle-10 master), A/C owed to same spec; pose×halo matrix in cycle-10 evidence README. **Elyra D22 as superseded by D25 locked design (cycle 15): NO ear units; purple scarf KEPT + purple inside lining (<15%, scarf ambiguity resolved); dress gold minimal; no centre panel; blue allowed per D21; core = no chest core, none in side profile, blue segmented spine core on the back upper-back→waist (8 orb segments in back-fixed, superseding D22 short/3-segment).** **Final palette = locked refs (D25), user look verdict NOT RUN.** Android cues (LEDGER D16 as amended by D22/D25; options 1+2 combined): at full health subtle seams, ring irises, blue spine core (back only); when hurt, left chassis damage reveal. Ceramic doll option 3 NOT chosen. CAST8-03 mapping: tier 0 / full health = subtle seams, ring irises, blue spine core (back), no ear units, purple scarf + inside lining; D1 (≤50% HP) = left chassis reveal begins; D2 (≤25% HP) = left chassis reveal progressed / further exposed. No D1/D2 art exists yet; selection falls back to base honestly.
- **RAM/budget guide (D27, cycle16): NO hard RAM cap — target 12 GB RAM class first (user's phone), do not use it all, leave headroom; resident sprites ~512 MiB guide, full game ~1.5–2 GB guide. Guides for optimization/streaming, not hard gates: residency over guide is WARN/optimization debt, never a FAIL gate solely on budget. Streaming/optimization still required.** Supersedes D23 256 MiB max-safe budget; masters 512×768 in 256×384 cell stand, never resident.
- **Blue allowed (D21): no-blue rule REMOVED, navy no longer a violation, stop navy-as-violation purges, residual navy no longer FAIL.** D14 heraldry (warm ink-black field + red cross/accents + gold trim, applied cycle-9) stands and is not reverted; blue elsewhere/in new work is allowed. Historical candidate names in registries are inventory, not approval.
- Halo arc (Neonyne, 2026-12-28, LEDGER D17): Elyra starts with a FULL halo; it gets more damaged/cracked as she becomes more human and breaks completely at the end — halo damage = humanity progress (story arc), story-permanent and monotonic, never repaired by healing/rest/sanctuary/death-respawn, and distinct from the D16 battle-damage left-chassis reveal (HP-based, reversible by heal). Stage plan H0 full → H1 hairline crack → H2 cracked → H3 fractured/missing segment → H4 broken/absent (finale/epilogue); endpoints + permanence are canon, the chapter/beat mapping is proposal (state table in `studio/evidence/elyra-halo-arc-cycle9/`). Halo is a separate sprite layer (stage flag in save; crystals ditched D24, no crystal layer in idle; orthogonal to CAST8-03 damage tier), so body frames are not re-authored per stage. Halo H0–H4 layer/composite candidates A/B/C exist cycle13 (maker PASS, composites D22-non-conforming — rebuild + re-composite owed), none integrated/final; look verdict Neonyne's (D3). Not to be confused with the Cinder Halo skill. Legs (Neonyne, 2026-12-28, LEDGER D18): armoured legs / thigh boots KEPT; the soft cloth-leg variant is NOT chosen. Less arm armour + black cloth gloves with gold trim stay (D15; dress gold minimal + no ear units per D22).
- **3D Elyra is stopped** (historical reference only). **3D town stays
  in scope.** Strictly-final art: **0** — all art is candidate.
- **Pixel Snapper banned. Unfaker allowed and installed** (v1.4.0,
  Track B fake-pixel cleanup; Elyra cast is Track A, no Unfaker run
  on her). Installed local tool set: Blazium, Blender (+addons/config),
  Git LFS, **JDK 17, Android SDK + adb (SDK licences PENDING — APK
  export NOT proven), ImageMagick, gitleaks, Unfaker, Tiled**, plus the
  `~/workspace/tools/bin` CLI set (gdtoolkit, spritepacker, oxipng,
  pngquant, gltfpack, glTF-Transform, KTX/toktx, rfxgen, actionlint,
  shellcheck, pre-commit). Muse searches/chooses/installs/configures
  free tools without asking; paid or exceptionally large installs ask
  first.
- **QC:** independent code QC only — makers never self-QC code/proof.
  **No independent art-QC gate:** maker conformance checks + Neonyne
  look/identity verdict.
- **Approvals (Neonyne, each time):** publish/send/spend, canon/identity
  look, listening/device verdicts, resume-after-stop, and every
  release/APK publish/send. **Push rule (Neonyne, 2026-12-28):
  push everything to GitHub is allowed, 2D/3D assets included** —
  integrator-claimed/executed per `studio/TWO-MUSE-CLAIM-BOARD.md`
  §Push rules, superseding older zero-assets/per-asset-approval
  wording. **No APK publish/send** under this rule. No force-push.
- **Cadence:** max-parallel disjoint lanes with one integrator;
  **this roadmap is updated every cycle** (baseline numbers, phase
  verdicts, lane map, decision queue); **user update every 30
  minutes** while loops run; **improvement loops run continuously** —
  studio cycles, Playbook review/fix (`workflows/`, separate lane),
  and tool search/install loops do not stop after one pass. One status
  digest, no per-agent spam.

---

## 1. Honest baseline (HEAD `6dff073` + cycle-2 lanes uncommitted)

**Chapter 1: NOT READY. Gate 1A: 0/2 (0/11 G1A-G, 0/7 G1A-P PASS).**
Phases A–G (§2): A FAIL (D13 applied cycle 9, G6 still FAIL), B 0/11 + 0/7, C/D partial,
E NOT RUN (debug APK PASS local, device NOT RUN), F partial, G not started (old P0–P6
vocabulary retained in `GATE-MAP.md` for traceability only). Cycle 1
was committed as `123a049` with zero assets pushed; cycle-2 lanes +
integrator wiring are uncommitted, integrated by the integrator, and
await independent QC as a whole + frozen-tree rerun. Playbook
counts on disk (synced 2026-12-28): 146 topics / 16 roles / 28 tool
files / 160 routes.

### What is proven (and exactly how far it goes)

| Proof | Verdict | Scope/caveats |
|---|---|---|
| Ch1 route walk wake→boss→meal→Second Bowl→ch2 | **PASS** headless, scripted | 35/35, no-teleport (`max_step_m=0.397 < 0.5`); dialogue/boss programmatic, HP topped, boss combat in-route NOT RUN |
| Combat balance probe | **PASS** headless | Teleport-staged; form rows now real after integrator `debug_unlock_all` fix (Dual 23.6 s, Sword 20.3 s, Scythe 29.1 s boss TTK) |
| Independent code QC, cycle-1 lanes | **PASS** (code only) | Passes no gate by itself; cycle-2 independent QC owed (makers/integrator do not self-QC) |
| Autowork full suite (cycle 2) | **PASS 520 tests / 37,890 asserts / 0 fail / 0 SCRIPT ERROR** | After integrator wiring, HEAD + uncommitted lanes (moving tree, diff-hash bound; frozen rerun owed). Supersedes interim release-lane **516 tests / 15 failing asserts** (lane-interaction fails reproduced targeted, fixed — not order dependence) and cycle-1 frozen 408/1 stale pin. 249 ObjectDB exit leaks remain |
| Draw estimate | **PASS** headless (static) | Worst ≈80–82, design tier ≤120; renderer draws NOT RUN |
| Town collision (cycle 2) | **PASS** headless | 136 Briarford placements capsule-cast; authored dressing + region fallback fixed after FAIL; route re-walk PASS scripted |
| Elyra runtime cell/dirs/shards (cycle 2 audit) | **PASS** metadata | 256×384, 8-dir, 96 anims body+shards, 12 shards ids 0–11; shard countability FAIL (closest pair 1.43 px, 34 centres clipped); black-glove/variant-C identity check NOT RUN; look verdict pending |
| Audio registry emitters (cycle 2) | **PASS** headless, wired in main | 19→80 events, 79/79 one-shot cues; audio lane tests ran in a **scratch harness** (real-tree NOT RUN by that lane), then integrator wired `emit_event`/`emit_enemy`/`emit_boss` into `main_3d` (21-row table; no-flow rows honestly unwired) and full real-tree suite PASSes; listening NOT RUN |
| UI settings/abandon (cycle 2) | **PASS** headless, wired | text_speed interface, stick-only opacity, abandon initiation + `quest_abandon_requested` consumer in `main_3d`, volume persistence; device touch NOT RUN. C2-AUDIO-01/C2-UI-01/C2-QUEST-01 done headless |

### What is failing

- **Truth ladder / residency: FAIL.** Frozen-tree rerun on `ead539c`:
  worst resident **1,368.15 MiB pre-import / 2,063.85 MiB post-import
  vs 80 MiB hard / 64 target** (7/13, then 7/15 after audit hardening;
  cycle-2 character audit 8/15, worst still 2,063.85 MiB). Offenders:
  alternate Elyra sets co-shipped (~1,012 MiB), 49 mipmapped 2D pages,
  52–72 pages >2048, duplicate waste 123.23 MiB, preview/capture
  sheets shipped (74.55–95.23 MiB RGBA). Town/registry textures are
  small (4.19 + 2.44 MiB) — streaming is not the offender. The 63
  missing `.import` files had generated sidecars sitting
  **untracked** at cycle 2 — D13 decided cycle 9 (below). **Cycle 9 D13 applied** (`evidence/d13-apply-cycle9/`): export-excludes/mips-off landed, worst resident 2,063.85 → **914.23 MiB**, audit 8/15 → **11/15 PASS**, local debug APK 139.2 MiB (not sent); maker only, independent QC owed. **G6 stays FAIL** (914.23 vs 80 hard).
- **Navy elsewhere: no longer FAIL (D21).** Former audit inventory: runtime Elyra 0.01% body, shrine_keeper 27.83%, standard_remnant banner 15.96%, messenger_boy 8.53%, remnant_soldier 5.08%, elyra_hd2d_8dir 4.48% of opaque pixels — blue/navy is now allowed, so these are inventory, not violations, and **no navy purge is owed** (C2-NAVY-01 obsolete, retirement owed). **Cycle 9 D14 applied** (`evidence/d14-heraldry-cycle9/`): banner + HUD panel recoloured navy→warm ink-black, greybox `C_INK` — that heraldry work stands and is **not reverted**; look verdict NOT RUN.
- **Cast/enemy 8-dir wiring: FAIL at HEAD `6dff073`.** Alba/Maren/Nia runtime sets are
  `idle`/`talk` only (8-dir gens exist, unwired); enemy spriteframes
  have no dirs and no script references them (8-dir sets exist,
  unwired). NPC detailed sets PASS metadata. Wiring exists in local
  commit `bcce1f9` (cycles 2–8, see cycle-10 sync below) — **awaiting
  execution-risk go-ahead, NOT pushed**, so no gate claim moves.
- **APK export: cycle-2 FAIL (config) superseded locally cycle 9:**
  D13 lane built a local debug APK (139.2 MiB, export exit 0, moving
  tree, size proof only, **not sent/published**). Install/smoke and
  device verdicts **NOT RUN**; frozen-tree C2-BUILT-01 read-back owed.
- **Integrator list: complete** (audio emitters, abandon consumer,
  story-unlock sync, `skill_milestones` read, balance-probe rows,
  save_confirm gating) — remaining honest gaps are no-flow audio
  rows, ShardForms milestone read, and independent QC/frozen rerun.

### What has never run

**NOT RUN:** device/FPS/touch/thermal, listening, fresh-player
playtest, Neonyne visual/playtest verdicts, EF1–EF9 (EF9 A/B ranking
pack not yet produced), FPS-equivalence, renderer draws, fresh-save
human playthrough (G1), any-order West proof (Q-8), APK install/
smoke (export itself FAIL config, above). **BLOCKED:** Q-13
lower-tier device — claim stays POCO-class-only, itself NOT RUN.
D1/D12/D13/D14 are **DECIDED and applied cycle 9** (evidence below;
maker PASS targeted, independent QC owed) — they no longer block as
decisions; their QC/device/look legs remain NOT RUN.

### Cycle 1 + 2 code fixes already landed (maker lanes, uncommitted where noted)

Gate 1A code blockers; story-unlock enforcement (Ch1 Dual-only, Sword
ch2, Scythe ch4, ultimate ch8, S2/S3 locked fail-closed); settings
consumers; Alba defer/abandon/reaccept routing; telegraph token-cost
budget (major = 2, cap 3); streaming/save guards; UI dp floors (48dp
targets); HD-2D env-fit code (sorting/contact ellipse/zone tint,
headless metrics PASS, door measured 0.90H vs EF6 1.15–1.35H); audio
wiring/ducking + cycle-2 emitter registry and death double-duck fix
(−15 dB stacked → −10 dB); cycle-2 combat recovery/telegraph fixes,
systems save/streaming pin fixes, town collision/occlusion fixes, UI
text_speed/opacity/abandon initiation + integrator consumer,
per-crystal metadata code prep for true 12-shard sorting (merged
sheet still needs the metadata populated), consumable candidates
behind `consumable_model_override` flag (cycle-2 state; superseded
cycle 9 by D1 flask live) and `skill_milestones` save field +
`story_unlocks` read (cycle-2 state; D12 grant path applied cycle 9). None of this passes a gate until independently QC'd and
re-proven on a frozen tree.

---

## 2. Phases (entry gate → work → exit gate; owners by role)

Phases overlap by lane (§3) but **exit gates are sequential claims**:
a phase is done only when every exit criterion is PASS on an
identified/frozen tree. NOT RUN/BLOCKED on a required item = not
passed. Old P-phase mapping: P0/P1 → Phases A–B inputs; P2 → Phase F;
P3 → Phases C–D; P4 → G1A-G verdict (Phase B/D); P5–P6 → G1A-P
verdict (Phase E). `GATE-MAP.md` owns the criterion-by-criterion map.

### Phase A — Residency & truth (unblocks everything; Size M)

**Entry:** baseline above; D13 decision pack ready (C2-RES-01).
**Owners:** performance/release lead (residency audit), character-art
lead (shipping-set inventory), coordinator (decision pack), Neonyne
(approval), independent QC (frozen rerun verification).
**Work:** pick the one shipping Elyra/cast set; export-exclude
alternate sets, previews/captures; decide the untracked `.import`
sidecars (commit or exclude); mipmaps off for 2D pages, page splits
≤2048, dedupe (123.23 MiB); per-action streaming and/or VRAM
compression (ASTC/ETC2) only with approval + A/B evidence; then
C2-TRUTH-02 frozen-tree truth rerun on the new HEAD (full Autowork,
residency, exit-leak count).
**Asset staging:** pushing assets (incl. `.import` sidecars) is
allowed under the 2026-12-28 push-everything rule; staging/
committing/excluding assets or changing export presets/shipping
sets is still integrator-claimed work with QC — lanes prepare
packs and numbers, they do not stage assets on their own, and
look/integration verdicts are unchanged.
**Exit gate (D27):** no hard RAM cap — streaming/optimization
working set toward ~512 MiB sprite guide / ~1.5–2 GB game guide
on 12 GB class with headroom (over-guide alone does not FAIL
the gate, but must be named optimization debt with a streaming
path); truth ladder green or every remaining FAIL named with
owner on frozen tree; full suite rerun recorded in `LEDGER.md`.
**Proof today:** D13 cycle9, D23 master-512 cycle13, D27 guide
cycle16; residency **914.23 MiB over guide = WARN** (audit
12/15 hard + guide 3/5; S1 town/combat + S2 bounds within
guide arithmetic, credit inactive, oversize/dedupe owed);
adapter flag-off; suite green headless moving tree; frozen
truth rerun **NOT RUN**; QC owed. Phase A NOT PASS.

### Phase B — Gate 1A proof (G1A-G, then G1A-P; Size L, spans C–E)

**Entry:** Phase A exit for G6; criteria of record doc06 §5 via
`GATE-MAP.md` (11 G + 7 P items).
**Owners:** coordinator (gate bookkeeping), test/QC lead (proof
ladder), gameplay/combat, level/town, UI/UX, audio leads (criterion
owners), Neonyne (look/listening/playtest verdicts).
**Work:** close each criterion with evidence, not adjectives —
fresh-save human playthrough any-order West (G1/G2/G10, Q-8),
every-prop collision matrix (G3, cycle-2 headless PASS is input, not
the matrix verdict), phone telegraph readability (G4 remainder),
save/sanctuary §8 suite (G5: S-10 PASS/S-12 NOT PASS, QC12 PASS as-stated), APK BUILT + install/smoke (G7, needs
SDK licences + C2-BUILT-01, no send without go), device touch layout
(G8), placeholder inventory + uncoached diary (G9, C2-PLACE-01),
Q-14 corpus + Q-9 Signature (G11 NOT PASS: pose/cue/phone/D4; stale-pin suite fails fixed cycle13).
G1A-P additionally: placeholder-zero shipped sets listed, listened
audio, one-cast-family readability at phone size, device proof §9,
Q-9/Q-10/11/12/14 device legs, Q-13 or downgraded claim, Neonyne
POCO playtest verdict.
**Exit gate:** G1A-G 11/11 PASS → Chapter 1 alpha claim; G1A-P 7/7
PASS → Chapter 1 ready claim. Nothing weaker is reported as ready.
**Proof today:** **0/11, 0/7**; G6 + G1A-P item 1 **FAIL**, G5/G11
**NOT PASS**, rest **NOT RUN**; Q-13 **BLOCKED** (see `GATE-MAP.md`).
Suite green headless cycle13 + QC12 PASS pass no criterion.

### Phase C — HD-2D sprite cast production (Size L)

**Entry:** EF9 A/B ranking (C2-EF9-01, real renderer) **before** mass
repaint/rescale — EF1 density (128 px/m proposal, cast:town 1.45
measured in band) and EF6 H-ratio (door 0.90H measured vs 1.15–1.35H)
change every town surface and door; building before EF9 ranks means
building twice. Elyra look verdict (D3) before finalising her set.
**Owners:** character-art lead (cast), environment/town lead (3D town
fit), UI/UX (phone-size readability), Neonyne (look/identity),
maker conformance checks (no art-QC gate), independent QC (loading/
sorting/animation code only).
**Work:** wire Alba/Maren/Nia + enemy 8-dir sets into runtime (or
regenerate to contract); per-crystal metadata so 12 shards sort
truly; shard countability fix (spacing/clipping); black-cloth-glove
(gold trim, dress gold minimal D22) / variant-C outfit identity check incl. D22 rebuild (short blue spine core upper back/3 segments, no chest core, no ear units, purple inside lining only — scarf ambiguity flagged, no centre panel); no navy purge (D21, D14 heraldry stands); 16-dir only as stretch after
8-dir cast is complete; sprite lighting (SL1–SL8) as EF7/EF8
dependency; measured unit cost per character/enemy recorded.
**Exit gate:** one cast family readable at phone size (G1A-P item 3
input), EF9 visual ranking + Neonyne look verdict recorded, shipped
set = Phase A set with residency working set toward ~512 MiB guide (D27, not a hard gate; over-guide = named optimization debt); masters authored 512×768 in 256×384 cell, never resident at 512.
**Proof today:** Elyra metadata **PASS**; cast/enemy wiring **FAIL**;
navy elsewhere no longer FAIL (D21); A/B/C + halo H0–H4 candidates
exist (maker PASS, D22-non-conforming, rebuild + re-composite owed;
8-dir turnaround spec only); glove/variant-C/D22 identity, EF1–EF9/look
verdict **NOT RUN**.

### Phase D — Chapter 1 playable (Size L)

**Entry:** Phases A–C inputs; D1/D12 decided + applied cycle 9
(flask live in code; S2/S3 grant path live, canon nodes unnamed so
Ch.1 grants nothing).
**Owners:** gameplay/combat lead, level/town lead, narrative/dialogue
lead, systems/save lead, audio lead, integrator (single merge point),
independent QC per lane.
**Work:** integrator wiring list is **complete** cycle 2 (audio
emitters, abandon consumer, story-unlock sync, slot summary);
consumable enablement done cycle 9 (D1 flask, C2-CONSUME-01 maker
PASS, QC owed); S2/S3 grant path done cycle 9 (D12, C2-S23-01 maker
PASS, QC owed; canon progression nodes still unnamed/owed); Briarford
plaza/shrine/orchard/ford complete at Phase C
quality; boss encounter playable in-route (not programmatic);
dialogue beats Nia/Maren/Alba; sanctuary/save/settings complete;
placeholder inventory driven to zero for shipped content.
**Exit gate:** fresh-save human playthrough wake→boss→meal→Second
Bowl unguided (G1), any-order West (G2/G10), G1A-G verdict taken.
**Proof today:** scripted route + town collision **PASS** headless;
full suite green headless cycle13 (maker, QC owed, moving tree);
human playthrough, boss in-route **NOT RUN**; D1 flask + D12 grant
path applied cycle 9 (flask legs QC10/QC12 PASS; remaining cycle-9
QC owed).

### Phase E — Device proof (Size M; Neonyne-gated verdicts)

**Entry:** APK BUILT from identified tree (C2-BUILT-01; **first
install build-tools 36.1.0 + accept SDK licences** — cycle-2 export
FAILed config on exactly this; export read-back: package
id/version/size/hash). Building ≠ sending/publishing — D10 go
required for any send.
**Owners:** performance/release lead, test/QC lead, UI/UX (touch),
audio lead (listening pack), Neonyne (device/listening/playtest
verdicts on POCO-class hardware).
**Work:** install/smoke (G7); touch layout/safe-area/mirror both
rotations (G8); sustained warm FPS/thermal/streaming soak §9 with
full reporting format (device/SoC/RAM/Android/renderer/preset/scale/
route/duration/cold-warm/median-p95-p99/battery/PSS — a bare FPS
number is not proof); EF9 device leg; listening on phone speaker;
camera pitch (D5) and renderer (D6) A/Bs decided from device data;
Q-13 lower-tier or claim stays POCO-class-only.
**Exit gate:** G1A-P device items PASS; Neonyne POCO verdict recorded.
**Proof today:** everything device **NOT RUN**; local debug APK
built cycle 9 (not sent), install/smoke NOT RUN; Q-13 **BLOCKED**.

### Phase F — Vertical slice (Size L; decision tool, cut content never quality)

**Entry (sequencing note):** do **not** wait for Phases C–E to
complete. Run a **constrained slice in parallel with Phases C/D**
(street → plaza edge → shrine approach, one NPC beat, sanctuary,
full combat encounter, death→respawn; bounds locked by coordinator)
specifically to **measure unit costs early** — forecast/cut decisions
need those numbers before mass production, and Phase E device
evidence then validates the same slice. Exit gate below still
requires the device/fresh-finish legs; parallel start does not
weaken it.
**Owners:** coordinator (bounds/cut calls), all craft leads,
independent QC, Neonyne (look/play verdict).
**Work:** near-final-quality continuous route; fresh players finish
unguided; measured unit costs (building module, prop, NPC, enemy,
street segment, animation — including rework/QC) recorded in
`LEDGER.md`; Chapter 1 forecast rebuilt from measured costs; §6-style
cut order fires here if the forecast doesn't fit, before more
production. Unit-cost measurement is the parallel constrained
slice's first deliverable, recorded per module/prop/NPC/enemy/
segment/animation including rework/QC, and re-measured after EF9/
Phase C changes rather than treated as final.
**Exit gate:** fresh finish + readability + sustained device budget +
unit costs + recorded proceed/rework/pivot decision.
**Proof today:** slice **partial**; fresh finish, device perf, unit
costs **NOT RUN**.

### Phase G — Chapters & release (Size L per chapter; outline until Ch1 proven)

**Entry:** G1A-P PASS (Chapter 1 ready) for Chapter 2 production;
release entry additionally needs Neonyne publish go per action.
**Owners:** coordinator, narrative lead (12-chapter outline, 5
regions — outline/design exploration only until Ch1 gate passes, and
only with spare capacity), craft leads per chapter, performance/
release lead (store-readiness preparation), Neonyne (canon, publish,
spend).
**Work:** chapter production reusing Phase C/D pipelines and Phase F
unit costs; form unlocks per story (Sword ch2, Scythe ch4, ultimate
ch8; S2/S3 per D12); release preparation (signing, store listing,
privacy) as preparation only — publish/send/APK distribution each
need explicit approval (GitHub push of everything incl. assets is
allowed per the push rule and is not a release); milestone archive
mirror per `MIRROR.md` rules, never force-push.
**Exit gate per chapter:** same proof ladder as Chapter 1 (route,
truth, device, playtest, Neonyne verdict) — no chapter inherits
Chapter 1's verdicts.
**Proof today:** chapters 2+ production **NOT RUN** (not started);
release **NOT RUN**, not authorised.

---

## 3. Per-cycle lane map (parallel, disjoint scopes, one integrator)

Every cycle: lanes run in parallel on disjoint files, makers never
self-QC, independent code QC reviews each lane, integrator merges,
roadmap + `CURRENT.md` + `LEDGER.md` updated, user digest every 30
minutes. Blocked lanes report BLOCKED with the decision they wait on;
they do not invent around it.

| Lane (owner role) | Cycle focus until gate moves | Feeds |
|---|---|---|
| Residency/truth (performance/release) | D13 pack → approved shipping set → frozen truth rerun | Phase A, G6 |
| Character/cast (character-art) | 8-dir wiring audit/fix, shard metadata, Elyra D22 rebuild (spine core/no ear/purple inside lining only/dress gold minimal/no centre panel) | Phase C |
| Town/env-fit (level/town) | EF9 A/B ranking pack, collision matrix, door rescale inputs | Phases B–C, EF9 |
| Combat (gameplay/combat) | Form TTK rerun, telegraph readability inputs, boss in-route | Phases B, D |
| Systems/save/quest (systems) | Save §8 suite, D1/D12 implementation when unblocked | Phase D, G5 |
| UI/touch (UI/UX) | Settings completion, abandon flow, dp/safe-area evidence | G8, Phase E inputs |
| Audio (audio) | Emitter wiring support, listening pack preparation | G1A-P item 2 inputs |
| Release/build (performance/release) | SDK licences, C2-BUILT-01 export read-back (no send) | G7, Phase E |
| Design/roadmap + docs/continuity | This roadmap, GATE-MAP/LEDGER/CURRENT consistency, decision packs | All phases |
| Playbook review/fix (`workflows/` lane) | Continuous improvement loop; roadmap lane reads, never edits | Process |
| Tool search/install | Continuous loop; free tools auto, paid/large ask | All lanes |
| Independent QC (test/QC) | Code/proof verification per lane; frozen-tree reruns | Every exit gate |
| Integrator | Single merge point; cycle-2 wiring list; no asset staging without D13 go | Phases A, D |

Next cycle's ranked queue (from `CURRENT.md`, tickets C2-*):
C2-RES-01 → C2-TRUTH-02; build-tools 36 + licences → C2-BUILT-01;
C2-EF9-01; C2-PLACE-01; retire C2-NAVY-01 (purge obsolete per D21);
constrained-slice unit costs (Phase F parallel). Done headless
cycle 2: C2-AUDIO-01, C2-UI-01, C2-QUEST-01, integrator list.
C2-CONSUME-01 / C2-S23-01 applied cycle 9 (D1/D12 decided; independent QC owed).

---

## 4. Decision queue (user vs internal; defaults hold until decided)

### Neonyne (user) decisions — studio prepares packs, never invents

| # | Decision | Default until decided | Blocks |
|---|---|---|---|
| D1 | **Decided + applied cycle 9:** capped refillable flask (cap 3 Ch.1, 40% max HP over 2.0 s, drink lock 1.2 s, refill sanctuary/meal/death-respawn only; potion model deleted) — `evidence/d1-flask-cycle9/`, maker PASS targeted (8/148), independent QC owed, full suite NOT RUN by lane, device NOT RUN | Flask live in code; QC + device legs owed | C2-CONSUME-01 QC, slice, G1 fairness |
| D12 | **Decided + applied cycle 9 (engineering shape B):** idempotent once-only `grant_milestone_beat` path + `skill_milestones` tiers + ShardForms read — `evidence/d12-beats-cycle9/`, maker PASS targeted, independent QC owed. Canon progression nodes/beats still unnamed in every doc, none invented; Ch.1 grants nothing, S2/S3 locked throughout Ch.1 | Grant path live; canon nodes + QC owed | C2-S23-01 QC, progression ticket |
| D13 | **Decided + applied cycle 9:** shipping set + 35 export-exclude patterns + 2D mips off — `evidence/d13-apply-cycle9/`; worst resident 914.23 MiB, local APK 139.2 MiB not sent; maker only, QC owed. Asset deletion/LFS/history/APK send NOT approved, none done | Residency 914.23 over ~512 guide (D27 WARN, not budget FAIL gate), audit 12/15 hard+guide 3/5; G6 NOT PASS; streaming/dedupe/ASTC path owed | Phase A, C2-TRUTH-02 |
| D14 | **Decided 2026-12-28:** warm ink-black field + red cross/accents + gold trim; banner/panel/greybox applied cycle-9 and stands (not reverted); residual navy no longer FAIL, no purge owed (D21) | Heraldry ink/red/gold as applied; blue/navy allowed elsewhere; look verdict Neonyne's | banner/stall dressing; C2-NAVY-01 retirement |
| D3 | Elyra candidate pick + look/identity verdict (black-glove/variant-C + D16/D22 android-cues + D17 halo-arc + D18 armoured-legs visual check rides here); direction approved (D19), current A/B/C D22-non-conforming so verdict is on rebuilt candidates | No body integrated as final; candidates only | Phase C, G1A-P item 1 |
| D15 | **Decided 2026-12-28 (Neonyne): fighting outfit variant C direction** — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); black cloth gloves with gold trim kept, replacing skin-hands lock. Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected | New Elyra work follows variant C + gloves; look verdict still Neonyne's (D3) | Phase C cast production |
| D16 | **Decided 2026-12-28 (Neonyne): Elyra android cues, options 1+2 combined, as amended by D22** — full health: subtle seams, ring irises, **short BLUE spine core upper back, 3 segments (no chest core)**; hurt: left chassis damage reveal (CAST8-03 D1 begins / D2 progressed). Ceramic doll option 3 NOT chosen. ~~Chest core / dress gold reduced / ear pending (D21)~~ superseded by D22: **NO ear units (resolved none); purple inside lining only (scarf ambiguity flagged); dress gold minimal; no centre panel; final palette pending** Neonyne verdict. With D15 variant C, black cloth gloves gold trim, white crystals never purple | New Elyra work follows D15+D16+D22, palette candidate only; current candidates non-conforming/rebuild owed; no asset integrated/final; look verdict Neonyne's (D3) | Phase C cast production, CAST8-03 D1/D2 art |
| D17 | **Decided 2026-12-28 (Neonyne): Elyra halo arc** — FULL halo at start, more damaged/cracked as she becomes more human, breaks completely at the end; halo damage = humanity progress, story-permanent/monotonic, never repaired by healing/rest; distinct from D16 HP-based left-chassis reveal. H0 full → H1 hairline → H2 cracked → H3 fractured/missing segment → H4 broken/absent; beat mapping proposal (evidence state table). Halo = separate layer like shards + save stage flag + CAST8-03-style resolver seam | Ch.1 art = H0 full halo; no halo-stage art integrated/final; look verdict Neonyne's (D3) | Phase C cast production, halo H0–H3 layer art, save/resolver seam |
| D18 | **Decided 2026-12-28 (Neonyne): armoured legs / thigh boots KEPT** — soft cloth-leg variant NOT chosen; less arm armour + black cloth gloves gold trim stay (D15) | New Elyra work keeps armoured legs/thigh boots; no asset integrated/final; look verdict Neonyne's (D3) | Phase C cast production |
| D19 | **Approved 2026-12-28 (Neonyne): Elyra pixel-sprite direction** — `~/workspace/imagine_media/media-generation-true-hd-2d-pixel-art-sprite-of-0-b36d87e5-aca0-4351-8390-7edc2c548d0d.webp` (true black, purple <15%, white hair, ~~crystals~~ **0 crystals D24**, crimson eyes, antique gold sparse (**dress gold minimal per D22**), contained silhouette, dark background; black cloth gloves gold trim, armoured legs/thigh boots, variant C combat gown); previous detailed candidate FAIL by 2 artist reviews, do not use | Direction approved only; authored 256×384 true-pixel master candidate in `studio/evidence/elyra-pixel-master-cycle10/` for QC + Neonyne look, not integrated into shipping assets; final verdict Neonyne's (D3) | Phase C cast production |
| D20 | **Approved 2026-12-28 (Neonyne): Elyra idle poses **A regal still / B ready stance / C gentle human ALL approved** as context idles (A exploration, B combat, C dialogue) with humanity progression A→C alongside D17 halo damage; **black hems lock** (no white/grey lining)** | B ready-stance master authored cycle-10 (evidence candidate); A regal/C gentle owed; context idles + A→C humanity progression with D17 halo stages; verdict Neonyne's (D3) | Phase C cast production |
| D21 | **Decided 2026-12-28 (Neonyne): no-blue rule REMOVED — blue incl. navy allowed, stop navy purges, residual navy no longer FAIL; D14 heraldry stands, not reverted.** ~~Elyra chest core / dress gold reduced / ear pending~~ superseded by D22; final palette still PENDING | Blue/navy allowed; Elyra new work per D22; no asset integrated/final; look verdict D3 | Phase C cast production; C2-NAVY-01 RETIRED cycle11, validator D21 QC owed |
| D22 | **Decided 2026-12-28 (Neonyne, cycle 13): Elyra short BLUE SPINE core on the upper back, 3 segments (no chest core); NO ear units (ear choice resolved none); purple inside lining only (purple scarf now out on a literal reading — scarf ambiguity flagged, replacement not invented); dress gold minimal; no centre panel; blue allowed per D21** | Rebuild A/B/C (+ back dirs showing 3-segment spine core) to D22; scarf treatment awaits Neonyne clarification, do not invent; palette candidate only; no asset integrated/final; look verdict D3 on rebuilt candidates | Phase C cast production, 8-dir turnaround, CAST8-03 D1/D2 art |
| D23 | **Budget superseded by D27 (no hard cap, ~512 guide); master-size stands. Decided 2026-12-28 (Neonyne, cycle 13): sprite residency budget 256 MiB max-safe** (was 80 hard/64 target); **masters 512×768 authored in 256×384 runtime cell** (validators `--master`; runtime cells stay 256, masters never resident — resident masters ⇒ S2 541.47 FAIL). Audit/model/planner thresholds =256 maker-applied, QC owed | Superseded on budget by D27 below (914.23 over ~512 guide WARN; S1/S2 within guide arithmetic; G6 NOT PASS frozen/FPS/credit); streaming/dedupe still needed, ASTC D8 pending | Phase A/C, G6, D8 |
| D24 | **Decided 2026-12-28 (Neonyne, cycle 14): crystal companion/shards DITCHED/PAUSED — 0 floating crystals in idle; 6 faceted white variant-B ditched/paused, not a lock; weapon-form shard assembly OPEN, combat not redesigned** | Idle crystal expectation 0 (validators enforce); candidates with floating idle crystals non-conforming/rebuild owed; look verdict D3 | Phase C cast production, D3, combat forms |
| D25 | **Decided 2026-12-28 (Neonyne, cycle 15): Elyra locked design = front-fixed / back-fixed / side-nocore refs (512×768)** — purple scarf kept + purple inside lining <15% (D22 ambiguity resolved), no ear units, no chest/side core, blue segmented spine core back upper-back→waist (8 orbs as drawn, supersedes D22 short/3), dress gold minimal, **crystals 0 idle (D24)**; dark-town previews 1x/2x `evidence/elyra-final-cycle15/previews/` | New Elyra work follows locked refs; **user look verdict NOT RUN**; nothing integrated/final | Phase C cast production, D3, 8-dir turnaround |
| D26 | **Decided 2026-12-28 (Neonyne, cycle 15): Dual = short pure-crystal daggers, glowing white cracks, separate combat-only layer; Sword/Scythe PAUSED** | Candidate `evidence/elyra-final-cycle15/weapon-dual/` validator PASS/WARN; **look NOT RUN**; nothing integrated/final | Phase C, D3, combat forms |
| D27 | **Decided 2026-12-28 (Neonyne, cycle 16): NO hard RAM cap — target 12 GB RAM class first, do not use it all, leave headroom; resident sprites ~512 MiB guide / full game ~1.5–2 GB guide, guides not hard gates; optimize/stream still required** (supersedes D23 budget; master 512 in 256 cell stands) | 914.23 over guide WARN, audit 12/15 hard + guide 3/5; S1 town 274.47/combat 358.47 + S2 163.47 PASS arithmetic within guide, credit inactive; residency not a FAIL gate solely on budget, G6 NOT PASS (frozen/FPS/credit); QC owed, device NOT RUN; evidence `evidence/budget-cycle16/` | Phase A/C/E, G6, D8/D9 |
| EF9 | Env-fit A/B look verdict — **capture PASS cycle10 (56/56, 6/6 sheets), look NOT RUN** (Neonyne); device leg in Phase E | No mass repaint/rescale; 64 px/m + 128×160 proposals superseded | Phase C mass production |
| D9/D10 | Lower-tier device (Q-13, D27: 12 GB class first, leave headroom); publish/send/APK/spend, each time (GitHub push of everything incl. assets allowed 2026-12-28, integrator-executed, no APK publish, no force-push) | Claim 12 GB-class-first; push authorised as stated, publish/APK/spend not | G1A-P item 6, Phase G |

### Internal decisions (coordinator/studio; evidence-driven, recorded in LEDGER)

| # | Decision | Default / next step |
|---|---|---|
| D2 | CF-1 scope closure confirmation (Dual-only Ch1 already enforced in code) | Coordinator confirms; G4 then hinges on phone readability NOT RUN |
| D4 | Sanctuary IDs (`sanctuary_banner_road` vs shrine) | Cycle-11 corpus seeded on doc06 #13 default (candidate); formal ruling owed |
| D5/D6 | Camera pitch −35.264° vs −30°; renderer Mobile vs Compatibility | Working locks hold; decided by Phase E device A/B |
| D7/D8 | Fast-travel scope; Q-10 compression per page class | Sanctuary-to-sanctuary; uncompressed/lossless, **ASTC4 pending Neonyne** (D27: not arithmetic-required for S1/S2 within ~512 guide; headroom/device/look, LEDGER D8) |
| — | Integrator wiring (audio/abandon/story-unlocks/slot summary) | **Complete cycle 2**; independent QC + frozen rerun owed |
| — | Android build-tools 36.1.0 install + SDK licence acceptance (Java TCP/adb block) | Tool/release lane; APK export **FAIL config** until installed and export reruns |

---

## 5. Risks (review top-3 at every gate)

| # | Risk | Trigger (observable) | Response |
|---|---|---|---|
| R1 | Residency over ~512 MiB guide (D27, no hard cap) + streaming credit inactive → optimization debt; G6 NOT PASS on frozen/FPS/credit (not budget alone) blocks readiness claims | Worst resident 914.23 MiB over guide WARN; S1/S2 bounds within guide arithmetic; split/dedupe/ASTC/frozen not yet landed | Stream/optimize toward guide with headroom on 12 GB class; exact sets/numbers each cycle; stage assets only under an integrator claim (push-everything rule) |
| R2 | EF9 ranking late → town repaint/rescale built twice, or cast/town readability fails at phone size | Phase C-style mass content before EF9 pack; door 0.90H unaddressed | EF9 pack ranked next; freeze mass repaint until verdict; greybox/code inputs continue |
| R3 | Headless PASS mistaken for playable/ready (scripted route, teleport-staged balance, static draws) | Status language drops caveats; % complete without denominator | PASS/FAIL/NOT RUN with scope on every claim; gate verdicts only per GATE-MAP |
| R4 | Device reality (thermal/FPS/touch/listening) invalidates headless tuning | First POCO soak misses budget or telegraphs unreadable | Smoke early (C2-BUILT-01), budgets as proposals until measured, scaling tiers pre-agreed |
| R5 | Cast production volume (8-dir × cast/enemies/boss, 16-dir stretch) exceeds capacity | Unit costs at Phase F forecast beyond capacity after cuts | 8-dir guaranteed first, 16-dir stretch only; cut quantity at same quality; Neonyne scope call |
| R6 | Identity drift across parallel makers (stale chest-core / ear-disc / purple-scarf locks vs D22) | Maker adds chest core or ear disc, keeps purple scarf, omits spine core in back dirs, or reverts D14 heraldry | D22 in LEDGER/CURRENT/roadmap + model sheet/spec; maker conformance + Neonyne verdict (scarf/palette/look); `workflows/` sync owed |
| R7 | Decision queue (D3/EF9/palette; D1/D12/D13/D14 decided cycle 9) starves lanes into inventing canon/assets | Lane builds around a BLOCKED default | BLOCKED reported honestly; lanes pivot to unblocked queue; defaults are safe states |
| R8 | Parallel uncommitted lanes diverge; integration/QC becomes the bottleneck | Cycle diff grows without integrator pass; suite fails in other lanes' files | One integrator, disjoint scopes, frozen-tree rerun each cycle, QC staffed as a lane |
| R9 | Chapter/region scope pull before Chapter 1 gate passes | Ch2 production starts pre-G1A-P | Outline/exploration only with spare capacity; Phase G entry gate enforced |
| R10 | APK/publish boundary crossed by momentum (asset push itself is allowed) | Sending/publishing an APK without named go, force-push, or unclaimed push over the other Muse's tree | Claim-board §Push rules; integrator-claimed push only, gitleaks + read-back before push/send |

## 6. Honest unknowns

No measured unit costs yet (Phase F); no device envelope (Phase E);
EF9 density/scale verdict open; D1/D12/D13/D14 decided+applied
cycle 9 (QC/device/look legs open), Elyra look + final palette
pending (§4); boss in-route difficulty for a fresh
player unmeasured; distribution route undecided and Neonyne-gated.
This roadmap is updated every cycle as evidence replaces unknowns —
a number here that disagrees with `CURRENT.md`/`LEDGER.md` means the
roadmap update is owed, not that the newer claim wins silently.

## Cycle update — Playbook fix wave (2026-12-28, counts synced)

On-disk counts cited in this roadmap (synced 2026-12-28): **146
topics (01–148 excl. cut 11/36) / 16 roles / 28 tool files / 160
finder routes**. Studio counts/pointers re-synced to disk in this
change; counts alone do not decide LEDGER D1/D12/D13/D14. NOT RUN: device/FPS/
touch/thermal, listening, playtest, user art verdict; APK export
FAIL (config, build-tools 36 missing). Next: loop re-review → fix →
re-verify → roadmap update each cycle; game lanes continue Gate
1A/Chapter 1 proof.

## Cycle update — Playbook loop cycle 2 (2026-12-28)

Re-review found remaining majors; fixes applied: blue/heraldry/shard-mesh/ultimate/cell/renderer/desktop contradictions, 54 HD-2D, shard draw truth (12 Sprite3D draws worst case), 41 vs 121 contract (121 wins), cooking/healing single truth, art-QC wording, tool/command truth, finder fences/routes, validator checks, PB-D namespace (Ledger D = studio queue), sprite validator navy threshold + tests. Verified: validator PASS (then 119/16/27, 132-route finder), finder/studio/sprite tests PASS. Debug APK export PASS per BOUNDARIES/evidence; device/release/Play NOT RUN. Next loop: re-review, fix, re-verify, roadmap update.

## Cycle update — Playbook loop cycle 3 (2026-12-28, pushed da1f408)

Re-review + leftovers fixed and pushed to main (`da1f408`, remote
verified, 42 workflows files, zero assets): DMG0–DMG4 single model
(31 design authority / 121 production, 293 body frames + 71 overlays
= 364, DMG4 pulse-only); Elyra lock change — black cloth gloves with
gold trim KEPT superseding skin-hands, light armour/less arm armour,
white crystals never purple; user approvals LEDGER D1 flask / D12
S2/S3 / D13 residency / D14 heraldry replacement recorded DECIDED in
BOUNDARIES (APK publish, asset deletion, history rewrite NOT
approved); local decision IDs renamed <topic>-Q<n> (PB-D = BOUNDARIES
locks only); bloat trims 41/58/50/53/45; historical snapshots
labelled; counts then 119 topics / 16 roles / 27 tool files / 132-route finder.
Verified: validator PASS, finder tests 18/18, gitleaks clean,
independent QC PASS after fix-and-recheck. NOT RUN: device/FPS/touch,
listening, playtest, user art verdict. Next loop: re-review, fix,
re-verify, roadmap update.

## Cycle update — Playbook loop cycle 4 (2026-12-28, pushed 8ae8d92)

Leftovers resolved, pushed (`8ae8d92`, remote verified, 8 workflows
files, zero assets): Ch1 forms canon reconciled in 70/49 (Dual +
Dawnbrand Ch1 only; LEDGER D12 = S2/S3 source decided, locked
throughout Ch1, granting nodes unnamed); 121 DMG-overlay validator
stated NOT YET IMPLEMENTED honestly (implementation + two-validator
drift are studio-owned leftovers); art-gate wording, 58 header, roles
dead paths fixed. Validator PASS, finder 18/18, gitleaks clean,
independent QC PASS. Next loop: re-review, fix, re-verify, roadmap
update.

## Cycle update — Playbook loop cycle 5 (2026-12-28, pushed 70a43cc)

Deep re-review all slices, pushed (`70a43cc`, remote verified,
zero assets): header exact-pointer normalized; stale
presets/tris/AA/density numbers corrected to single-source;
localisation/monetization excluded-scope fenced; cooking/flask
single truth; Ch1 form leaks fixed; future gates DEFERRED/BLOCKED,
NOT RUN date-stamped; roles/tools tool truth. Validator PASS,
finder 18/18, gitleaks clean, QC PASS after narrow fix. Open user
decision: fast-travel origin 46-Q1 (sanctuary-only vs anywhere-safe).
Next loop continues.

## Cycle update — Playbook loop cycle 6 (2026-12-28, pushed 57d9d54)

Gate-inflation + finder cycle, pushed (`57d9d54`, remote
verified, zero assets): 57 future gate legs DEFERRED/BLOCKED tagged
(BOUNDARIES rule 8), duplicate criteria merged to owners with IDs
retained (~773 gate definitions audited); finder ranking/fences
fixed (navy removal routes, navy use fenced; flask/DMG/gloves/fast
travel/residency/cooking), 28 golden tests. Validator PASS,
gitleaks clean, QC PASS. Open user decisions: 46-Q1 fast-travel
origin, 72 clock model. Next loop continues.

## Cycle update — roadmap/status sync cycle 10 (2026-12-28)

Verified state synced from cycle-9 evidence (maker lanes; independent
QC owed on each, makers never self-QC): **D1 flask done**
(`evidence/d1-flask-cycle9/`, targeted PASS 8/148, full suite NOT RUN
by lane), **D12 S2/S3 grant path done** (`evidence/d12-beats-cycle9/`,
targeted PASS, canon nodes unnamed/owed, Ch.1 grants nothing),
**D13 residency apply done** (`evidence/d13-apply-cycle9/`, worst
914.23 MiB, audit 11/15, **G6 FAIL**, local APK not sent), **D14
heraldry done** (`evidence/d14-heraldry-cycle9/`, banner/panel/greybox
ink/red/gold, residual navy then-**FAIL**, superseded by D21 — no longer FAIL, look verdict NOT RUN).
**Local commit `bcce1f9`** ("Studio cycles 2-8", 173 files, zero
2D/3D asset files, parent HEAD `6dff073`, on no branch) is **awaiting
execution-risk go-ahead — do not push**; HEAD remains `6dff073`,
`origin/main` is 5 Playbook commits ahead. Elyra locks: black cloth
gloves gold trim, armoured legs/thigh boots, white crystals never
purple, halo arc H0–H4, idles A/B/C approved, ~~no chest core~~ (superseded by D21 below),
**final palette pending** Neonyne verdict. **Gate 1A: 0/2** (0/11
G1A-G, 0/7 G1A-P). Device/FPS/touch/thermal, listening, playtest:
**NOT RUN**. This sync edited `studio/*.md` only; no git
add/commit/push, `workflows/` untouched.

## Cycle update — Playbook loop cycle 7 (2026-12-28, pushed c1a719a)

Bloat tier 2 + cross-reference integrity, pushed (`c1a719a`,
remote verified, zero assets): 12/41/44/31/48/40 trimmed -807 lines
(URLs/gate IDs/budgets preserved); dead section refs retargeted,
canon attribution explicit. Validator PASS, finder 28/28, gitleaks
clean, QC PASS. Next loop continues; open user decisions 46-Q1,
72 clock.

## Cycle update — blue rule / D21 (2026-12-28)

Neonyne decision recorded as LEDGER **D21**: **no-blue rule removed,
blue (incl. navy) allowed, navy-as-violation purges stop, residual
navy no longer FAIL**; D14 ink-black/red/gold heraldry stands and is
not reverted; C2-NAVY-01 purge obsolete (ticket retirement owed).
Elyra: **small glowing BLUE chest core approved direction**
(supersedes no-chest-core lock), **dress gold reduced**, **ear-unit
choice PENDING (disc / fin / none)**, **final palette still
PENDING**. This sync edited `studio/*.md` + the two named Elyra
cycle-10 evidence docs only; no git add/commit/push, `workflows/`
untouched (Playbook sync owed). No asset integrated/final; look
verdict Neonyne's (D3).

## Cycle update — Playbook loop cycle 8 (2026-12-28, pushed f625023)

Blue lock + consistency, pushed (`f625023`, remote verified,
zero assets): no-blue rule removed — blue allowed, navy no longer
violation, Elyra small glowing blue chest core (supersedes navy
ruling); numeric claims reconciled; narrative aligned to canon §36.
Finder 28/28, gitleaks clean, QC PASS. BLOCKER: studio
validate_studio.py + sprite_validator.py still enforce old navy rule
— studio update owed before they gate anything. Next loop continues.

## Cycle update — Playbook loop cycle 9 (2026-12-28, pushed fb0ddf8)

Renderer/gate wording, pushed (`fb0ddf8`, remote verified,
zero assets): 52 single-renderer gl_compatibility protocol, BR3 legs
split. Finder 28/28, gitleaks clean, QC PASS. Studio validator navy
check still stale. Next loop continues.

## Cycle update — Playbook loop cycle 10 (2026-12-28, pushed a36572a)

Usability, pushed (`a36572a`, remote verified, zero assets):
summary cards complete, finder meta routing, README index titles.
Finder 29/29, gitleaks clean, QC PASS. Next loop continues.

## Cycle update — roadmap/GATE-MAP sync cycle 12 (2026-12-28)

Cycle-10/11 evidence synced into roadmap/CURRENT/STATUS/LEDGER/
GATE-MAP (studio `*.md` only; no git add/commit/push, `workflows/`
untouched). **Gate 1A: 0/2 (0/11 G1A-G, 0/7 G1A-P); Chapter 1 NOT
READY; strictly-final art 0; device/listening/playtest NOT RUN.**

- **Independent QC cycle 10: PASS targeted** (`evidence/qc-cycle10/`):
  flask-refusal fix (save02 3/34, d1-flask 8/148; assert gap noted) +
  Elyra Idle A metrics (256×384/43 colours/purple 7.71%/12 crystals/
  blue core). Full suite/frozen rerun NOT RUN by QC; no gate passes.
- **EF9: capture PASS, look NOT RUN** (`evidence/ef9-recapture-cycle10/`):
  56/56 shots, 6/6 sheets, NPC parse error not reproduced. EF9/D14
  look verdict Neonyne's; Phase C mass repaint/rescale still waits on it.
- **Elyra A/B/C candidates:** A cycle-10 (QC metrics PASS), B ready +
  C gentle cycle-11 maker/validator PASS (`elyra-pixel-bc-cycle11/`,
  B feet-centre WARN only; dress gold −63%, blue core, 12 crystals
  each). None final/integrated; palette/ear pending; earlier B master
  reconcile/retire at D3 look verdict (NOT RUN); cycle-11 QC owed.
- **Validator D21 cycle 11 maker PASS, QC owed**
  (`evidence/validator-cycle11/`): navy/blue FAIL/WARN removed both
  validators (metrics only), candidate PASS, C2-NAVY-01 RETIRED.
  `workflows/` PB-D4 sync owed to Playbook loop.
- **Residency model + ASTC recommendation pending Neonyne**
  (`evidence/residency-cycle10/`, `residency-cycle11/`): audit FAIL
  11/15, 914.23 MiB vs 80/64, **G6 FAIL**. Neither lever alone closes
  it; per-state caps + ASTC4 = 40.87, honest mixed = 56.59 PASS-T
  (arithmetic, not proof). Recommend ASTC 4×4 cast/Elyra/enemy/boss
  gated on Neonyne approval + POCO A/B + look (D8/Q-10); ETC2 primary
  and ASTC6/8 cast rejected. No `.import` flipped; planner wiring,
  page-split, audit credit owed; device NOT RUN. Phase A exit still
  residency ≤80 hard on frozen tree — not met.
- **Gate 1A G5/G11 progress, blockers named**
  (`evidence/gate1a-cycle10/`, `gate1a-cycle11/`): cycle-10 route PASS
  headless scripted, suite 602/44,157/1 pre-fix (fix QC PASS above),
  APK BUILT sub-leg PASS local/not sent. Cycle-11 maker (QC owed):
  **G5 NOT PASS** — §8 S-1…S-14 enumerated headless-green except
  S-10 autosave ruling + S-12 repair/reset unbuilt; **G11 NOT PASS**
  — Q-14 12-case corpus seeded (candidate, D4 ruling owed) + Q-9
  Signature ring drawn=strike headless, blockers pose/cue/phone/QC/
  frozen. Next: Neonyne EF9/Elyra/ASTC verdicts, cycle-11 QC, frozen
  rerun, G5 rulings/build, G11 pose/cue candidates.

## Cycle update — Playbook loop cycle 11 (2026-12-28, pushed c7478c8)

Token economy, pushed (`c7478c8`, remote verified, zero
assets): header boilerplate compressed, -3,951 words, no decision
loss. Finder 29/29, gitleaks clean, QC PASS. Validator navy fails
down to 32 (studio updating). Next loop continues.

## Cycle update — Playbook loop cycle 12 (2026-12-28, pushed 13bfc47)

Audit sample grade B→B+, pushed (`13bfc47`, remote verified,
zero assets). Finder 29/29, gitleaks clean, QC PASS. Next loop:
second tables, stripped sources, thin 108. Loop continues.

## Cycle update — Playbook loop cycle 13 (2026-12-28, pushed 44fc6aa)

Single-source/sources/thin-file, pushed (`44fc6aa`, remote
verified, zero assets). Finder 29/29, gitleaks clean, QC PASS after
narrow fix. Next loop continues.

## Cycle update — roadmap sync cycle 13 + decision pack (2026-12-28)

Cycle-12 evidence synced into roadmap/CURRENT/STATUS/LEDGER (studio
`*.md` only; no git add/commit/push, `workflows/` untouched).
**Gate 1A: 0/2 (0/11 G1A-G, 0/7 G1A-P); Chapter 1 NOT READY;
strictly-final art 0; device/listening/playtest/look NOT RUN.**
HEAD `6dff073`, `origin/main` 12 Playbook commits ahead; local
`bcce1f9` (cycles 2–8, 173 files, zero asset files) diverged at
`6dff073` — **awaiting execution-risk go-ahead, do not push**.

- **Independent QC cycle 11: PASS targeted** (`evidence/qc-cycle11/`):
  fast-travel guard, Q-9 Signature, residency planner, validator D21,
  Elyra B/C metrics. Pose/cue/phone/D4/frozen legs open; G5/G11/Gate 1A
  NOT PASS. QC caught the cycle-12 adapter compile break mid-drift;
  that lane fixed it and reran targeted green.
- **Gate 1A cycle 12 maker, QC owed** (`evidence/gate1a-cycle12/`):
  flask assert gap closed (3/40); **S-10 autosave/manual separation
  PASS headless** (throttle/combat-gating/backup owed); **S-12
  repair/skill-reset NOT PASS** (no allocation state, no 3D integrity
  pool, stub UI unreachable live). **G5 NOT PASS.**
- **Residency cycle 12 maker, QC owed** (`evidence/residency-cycle12/`):
  planner/adapter wired into loaders **default-off**, encounter
  ≤3 archetypes, audit **14/20 FAIL** (914.23 vs 80/64; credit
  inactive; ASTC4 arithmetic 40.87). Full suite 634/44,617/12
  telegraph-combat fails, moving tree. **G6 FAIL, Phase A not met.**
- **Decision pack cycle 13 ready for Neonyne**
  (`DECISION-PACK-CYCLE13-2026-12-28.md`, `evidence/decisions-cycle13/`):
  1 ASTC4 (D8), 2 palette, 3 ear unit, 4 EF9/D14 look, 5 Elyra A/B/C
  look (D3), 6 `bcce1f9` execution-risk push (D10), 7 device session
  (Phase E). Defaults hold until each go; no `.import` flip, mass
  repaint, sprite integration, APK send, or push is authorised by
  preparing the pack.
- Next internal: cycle-12 QC, frozen rerun, 12 full-suite fails owned,
  S-12 allocation/integrity build, per-state page split.

## Cycle update — Playbook loop cycle 14 (2026-12-28, pushed 25d5f6d)

Audit sample B+→A-, pushed (`25d5f6d`, remote verified, zero
assets). Finder 29/29, gitleaks clean, QC PASS. Next loop continues.

## Cycle update — Elyra D22 lock (2026-12-28, cycle 13)

Neonyne decision recorded as LEDGER **D22**: **short BLUE SPINE core on the upper back, 3 segments (no chest core); NO ear units (ear choice resolved none); purple inside lining only (purple scarf now out on a literal reading — scarf ambiguity flagged, replacement not invented); dress gold minimal; no centre panel; blue allowed per D21**.
Supersedes D21/D16 chest core, dress-gold-reduced, and ear-pending;
blue-allowed (D21) and D14 heraldry stand. ⚠ **Scarf ambiguity:**
"purple inside lining only" recorded exactly — purple scarf is not
inside lining, so on a literal reading purple scarf is now out;
Neonyne to confirm scarf recolour/removal/other, studio invents no
replacement. Current Elyra A/B/C, earlier B master, and halo
composites are **non-conforming** (chest core / ear disc / purple
scarf; dress-gold-minimal + centre panel to re-check) — **rebuild
owed** (incl. back directions showing the 3-segment upper-back spine
core; front directions show no chest core), none final/integrated,
D3 look verdict on rebuilt candidates, final palette still pending.
This sync edited `studio/*.md` + Elyra evidence model-sheet/spec/
candidate READMEs only; no git add/commit/push, no art integration,
`workflows/` untouched (**sync owed to Playbook loop**).

## Cycle update — Playbook loop cycle 15 (2026-12-28, pushed 9d541d2)

Audit sample B→A-, pushed (`9d541d2`, remote verified, zero
assets). Finder 29/29, gitleaks clean, QC PASS. Next loop continues.

## Cycle update — Playbook loop cycle 16 (2026-12-28, pushed cb2d648)

Audit sample B→A-, pushed (`cb2d648`, remote verified, zero
assets). Finder 29/29, gitleaks clean, QC PASS after narrow fix.
Next loop continues.

## Cycle update — budget D23 (2026-12-28, cycle 13)

Neonyne decision recorded as LEDGER **D23**: **sprite residency
budget 256 MiB max-safe** (supersedes 80 hard / 64 target, target
retired); **master sprites 512×768 authored in a 256×384 runtime
cell**. Applied maker-only (QC owed): audit/model/planner
thresholds =256, both sprite validators `--master` (loose PNGs,
geometry ×2, `.tres` rejected; 512 without `--master` still
FAILs runtime cell) + tests 20+15 PASS, residency GDScript
6/29 + 9/51 PASS, model 18/18, audit mutations PASS. Evidence
`evidence/budget-cycle13/`.

**Honest re-evaluation: residency still FAIL, G6 FAIL.** Static
914.23 MiB vs 256 (658.23 over), audit **15/20 FAIL** (only S2
lossless bound flips PASS). Bounds (RGBA arithmetic, overhead
incl., not residency proof): S1 town **274.47 FAIL**, S1 combat
**358.47 FAIL**, S1 boss 184.47 PASS, **S2 per-state caps
163.47 PASS lossless** (92.53 headroom; flag default-off,
per-state split pages + frozen rerun owed, credit inactive),
S2 ASTC4 40.87 / mixed 56.59, S0 ASTC4 228.56 PASS arithmetic
(ASTC6/8 table PASSes are rejected-quality, not usable).
Streaming/per-state split + dedupe (36 pages >2048, 48.54 MiB
duplicate waste) still needed; ASTC (D8) no longer
arithmetic-required for S2 but still pending for S1/headroom +
device/look, no `.import` flipped. Resident-master guard: 512
masters resident ⇒ S2 **541.47 FAIL** — author at 512, ship
256 cells. Phase A exit is now residency ≤256 on frozen tree —
not met. Decision-pack item 1 numbers superseded; `workflows/`
sync owed to Playbook loop (not edited by this lane). No git
add/commit/push, no asset/`.import` change by this lane.

## Cycle update — roadmap sync cycle 14 (2026-12-28)

Cycle-13 evidence synced into roadmap/CURRENT/STATUS/LEDGER/
GATE-MAP/decision pack (studio `*.md` only; no git add/commit/push,
`workflows/` untouched — sync owed to Playbook loop). **Gate 1A:
0/2 (0/11 G1A-G, 0/7 G1A-P); Chapter 1 NOT READY; strictly-final
art 0; device/listening/playtest/look NOT RUN.** HEAD `6dff073`;
local `bcce1f9` still **awaiting execution-risk go-ahead, do not
push**.

- **Full suite GREEN headless (maker, QC owed)**
  (`evidence/suite-cycle13/`): **634 tests / 44,640 passing /
  0 failing / 0 SCRIPT ERROR**, superseding 634/44,617/12. The 12
  fails were stale pre-Signature phase-3 pins in 2 tests (circle/
  r3.0 vs intentional Q-9 Signature ring r3.8/1.05s/token3);
  test-only fix, +23 asserts, none removed/weakened, production
  unchanged. Moving tree, not frozen — C2-TRUTH-02 frozen rerun
  owed; orphan/exit-leak warnings unchanged. Passes no gate.
- **Independent QC cycle 12: PASS as-stated** (`evidence/qc-cycle12/`):
  adapter wiring/compile fix + flag-off legacy PASS, S-10 separation
  PASS headless, flask PASS, S-12 NOT PASS honestly reported, audit
  reproduced 14/20 FAIL as measured pre-D23. Confirms residency/G6
  FAIL + G5 NOT PASS, upgrades nothing; full suite NOT RUN by QC;
  flag-flip observations recorded (request_encounter flag-off,
  prefetched-group linger, `main_3d` call sites, S-12 in_combat gap).
- **D22 spine core stands** (short BLUE spine core upper back,
  3 segments, no chest core; NO ear units; purple inside lining
  only, scarf ambiguity flagged; dress gold minimal; no centre
  panel) and **D23 budget stands** (256 MiB max-safe, masters
  512×768 in 256×384 cell, never resident at 512; 914.23 still
  FAIL vs 256, audit 15/20, S2 163.47 PASS lossless bound
  arithmetic, G6 FAIL; maker, QC owed). Decision-pack item 1
  synced to D23 numbers this cycle.
- **Elyra halo H0–H4 candidates A/B/C** (`evidence/elyra-halo-cycle13/`):
  15 layers + 15 composites, maker conformance PASS, validator PASS
  sampled (B feet WARN), 8-dir turnaround spec PASS spec-only (no
  turnaround art). Composites D22-non-conforming — rebuild bodies,
  re-composite, then Neonyne look (pattern/poses/palette/scarf).
  None final/integrated; no art-QC gate.
- Next internal: cycle-13 QC (suite + budget), frozen rerun,
  S-12 allocation/integrity build, per-state page split + dedupe,
  D22 rebuild. Next Neonyne: decision pack items 1/2/4/5/6/7
  (item 3 ear resolved none — do not re-ask).

### Playbook loop cycle 17 (2026-12-28) — pushed d00c4f4
Audit sample seed 17 (topics 47/33/84/18/26/17/112/79, roles 10/02/01) grade B→A−. Ch1-kit scope (Dual+Dawnbrand only), token pool 1/2/3 staged alignment, town_situation rename, DEFERRED fast-travel legs, role Gates headers all 16, 71 materials fix. Finder 29/29, gitleaks clean, independent QC PASS (4 minors fixed). Validator blue-check blocker unchanged (studio-owned).

### Playbook loop cycle 18 (2026-12-28) — pushed (see remote main)
Audit sample seed 18 (113/105/65/38/22/12/115/43, roles 18/03/09) grade C+→B. Ch1-kit/token-pool/fast-travel/heraldry/HD-2D stale text fixed in roles, gate inflation DEFERRED/BLOCKED, 12 dead 3D-cast residue, 43 hero interiors=3, 113 MS2 FAIL honest. Finder 29/29, gitleaks clean, independent QC PASS no defects.

## Cycle update — Elyra locked design D25 + dark-town previews (2026-12-28, cycle 15)

**Elyra locked design (Neonyne, 2026-12-28, cycle 15, LEDGER D25):** locked refs `~/workspace/elyra-res/front-fixed-512x768-128c.png` + `back-fixed-512x768-128c.png` + `side-nocore-512x768-128c.png` (512×768 masters). White bob, full gold halo, NO ear units; **purple scarf wrap + single long tail KEPT** (resolves D22 scarf ambiguity; purple = scarf + inside lining, <15%); black variant-C combat gown, high slits, long side panels, bare arms/clean seams, black cloth gloves gold trim, armoured thigh boots gold knee diamonds/bands; dress gold minimal. **Core: no chest core (front), no core in side profile, blue segmented spine core on the back upper-back→waist gold-framed (8 orb segments as drawn in back-fixed — supersedes D22 short/3-segment wording, flagged for look verdict).** **Crystals 0 in idle (D24 ditched/paused; refs' floating shards are pre-ditch residue, removed in previews; weapon-form assembly OPEN, combat not redesigned).** Dark-town previews 1x/2x in `studio/evidence/elyra-final-cycle15/previews/`; **user look verdict NOT RUN**; nothing integrated/final.

- Previews: `evidence/elyra-final-cycle15/previews/preview_elyra_locked_darktown_1x.png` (1280×720, front/back/side) and `_2x.png` (2560×1440 exact NEAREST upscale); town = existing `ef9-recapture-cycle10/town_plaza_wide.png` graded dark (not an in-game night capture). Crystal-free alpha cutouts + build script + metrics alongside. Maker conformance only; **user look verdict NOT RUN**; no git/commit/push, `workflows/` untouched (sync owed).
- Supersessions recorded, not silently rewritten: D22 purple-inside-lining-only → purple scarf + lining (D25); D22 short 3-segment spine core → back spine core as drawn in back-fixed, 8 orb segments upper-back→waist (D25, flagged for verdict); 12/6 floating crystals → 0 idle (D24). Weapon-form shard assembly remains OPEN (D24).

### Playbook loop cycle 19 (2026-12-28) — pushed 356638f
Audit sample seed 19 (67/06/81/95/47/105/46/115, roles 14/06/10) B+→A−, 7 files. Heraldry #14101C, sole battlefield Ch1 sanctuary (Briarford seeding removed), token pool, texel 128, interiors 3, deletion RACI Neonyne-A. Finder 29/29, gitleaks clean, QC PASS (2 minors fixed).

### Playbook loop cycle 20 (2026-12-28) — pushed (remote main)
Audit sample seed 20 (96/73/68/81/79/93/109/13, roles 04/16/06) B−→A− + residual heraldry fixes 69/61/astcenc/07/64. RED hue locked (no configurable telegraph colours), bark <8, COR gate rename, role04 HD-2D/Ch1-kit. Finder 29/29, gitleaks clean, QC PASS no defects.

### Playbook loop cycle 21 (2026-12-28) — pushed aa05606
Audit sample seed 21 (111/33/69/62/16/42/88/117, roles 18/14/10) C+→B + 20/46 sanctuary fixes. QC FAIL caught invented sanctuary ID + settled-shrine overstatement vs LEDGER D4; fixed (no seeded sanctuary ID corpus-wide, shrine=proposal pending D4), re-QC FAIL on one 42 line, fixed before push. Finder 29/29, gitleaks clean.

## Cycle update — roadmap sync cycle 16 (2026-12-28)

- **Decisions D24/D25/D26 stand:** D24 crystal companion/shards
  ditched/paused, **0 floating idle crystals** (6-faceted-B not a lock);
  D25 locked refs front-fixed/back-fixed/side-nocore (purple scarf kept +
  lining <15%, no ear units, no chest/side core, blue segmented spine
  core back upper-back→waist, 8 orbs as drawn superseding D22 short/3);
  D26 Dual only = short pure-crystal daggers, glowing white cracks,
  separate combat-only layer; **Sword/Scythe PAUSED**, later decision.
- **Elyra sheet/layers candidate** (`evidence/elyra-final-cycle15/layers/`):
  `model_sheet_elyra_cycle15.png`; front/back/side 512×768 masters +
  256×384 cells, shared 128-colour palette, body/scarf-skirt/halo
  H0–H4/core-glow (back-only) disjoint layers reconstructing master;
  maker checks + sprite validator **PASS with WARNs** (height 730–738
  vs 600–728, feet 749–754 vs 736, feet-centre off). Heuristic
  segmentation, **not hand-authored**; look NOT RUN, none final/integrated.
- **Idle candidate** (`.../idle8/`): A/B/C × s/w/n × f0–f3 = 36
  composites / 144 layers (master+cell), 0 crystals, core n-only, full
  halo. **Artist FAIL/limits:** only 3 dirs authored (not 8-dir art),
  transform-derived motion not hand poses; hand A/B/C + cleanup owed.
- **Walk candidate** (`.../walk/`): S/N/W/E 8f each master+runtime,
  body/skirt/scarf sway layers, GIFs/contact sheets, 0 crystals —
  built PASS. **Artist FAIL:** hand-authored final quality FAIL/not
  claimed (procedural warp, displacement legs/arms); diagonals
  SE/SW/NE/NW NOT RUN (plan only); validator/in-engine NOT RUN.
- **Combat candidate** (`.../combat/`): Dual/Sword/Scythe/hurt-death
  pose sheets, 5 frames each on 768×768 (wide swings exceed 512 cell),
  0 floating crystals. Placeholder weapons in sheets imply no source;
  imperfections flagged (hidden/short Dual blade, Sword length/halo
  overlap, collapse reads crouch-fall). Candidate poses only.
- **Weapon-dual candidate** (`.../weapon-dual/`, D26): standalone
  daggers 512/256, glow g0/g1/g2 + crack variants, 11 attack frames
  composite + separate weapon + trail layers; validator **PASS**
  master+cell, WARN lunge/crouch height+feet-centre; remnant
  placeholder tips / rear-grip artefacts flagged. Look NOT RUN.
- **Validator candidate** (`.../validator/`): shared-128 palette +
  idle-0/detached-crystal/ear-token/spine-core checks; maker tests
  green, QC13 rerun 26+26. Independent QC of cycle15 validator owed.
  Shipped manifest still **FAIL expected** (32 idle entries carry 12≠0,
  `evidence/crystals-cycle14/`). Previous detailed candidate remains
  **FAIL by 2 artist reviews — do not use**.
- **Independent QC13: PASS as-stated** (`evidence/qc-cycle13/`):
  suite test-pin fix PASS, **full suite GREEN 638 tests / 44,710
  asserts / 0 failing / 0 SCRIPT ERROR** on moved tree (maker run
  634/44,640/0; +4 tests from parallel lanes), budget D23 PASS
  as-stated, halo metrics 88/88 PASS. Confirms, upgrades nothing.
- **Residency FAIL, G6 FAIL:** cycle14 per-state split pipeline PASS
  on copies only (plan/split/verify, Python 12/12, GDScript 4/68,
  model 18/18; `evidence/residency-cycle14/`); audit still **15/20
  FAIL, 914.23 MiB vs 256 max-safe D23**, 36 oversize pages, 48.54
  MiB dup waste, credit inactive. Ship split + remove whole/idle8dir
  pages + dedupe + frozen/device proof owed; QC owed.
- **Gate 1A still 0/2, Chapter 1 NOT READY, strictly-final art 0;
  device/listening/playtest/look NOT RUN.** Decision pack:
  `DECISION-PACK-CYCLE15-2026-12-28.md` (supersedes cycle13 pack
  items on scarf/weapon/QC). `workflows/` sync owed, untouched here.

### Playbook cycles 22-23 + lanes B-E (2026-12-28) — pushed (remote main)
5 parallel lanes: seed22+seed23 audit samples, plaza no-combat/role09 pointer/111 bake owner, tools audit A- (18+8+1 status), finder fences (37 tests). QC-A/QC-B FAIL minors fixed (ffmpeg cmd, 03 plaza, 97 threshold, bare mouse fence). Zero assets.

## Cycle update — budget D27, no hard RAM cap (2026-12-28, cycle 16)

Neonyne decision recorded as LEDGER **D27**: **NO hard RAM cap.
Target 12 GB RAM class first (user's phone), do not use it all,
leave headroom; resident sprites ~512 MiB guide, full game
~1.5–2 GB guide — guides, not hard gates.** Optimize/stream
still required. Supersedes D23 256 MiB max-safe budget only;
**masters 512×768 in 256×384 cell stand, never resident**
(resident-master S2 541.47 over guide). Applied maker-only
(QC owed): audit/model/planner/adopt thresholds =512 guide
(guide checks WARN, compat names kept), tests updated — model
18/18, GD residency 6/29+9/51+4/68, python page-split/adopt
PASS. Evidence `evidence/budget-cycle16/`.

**Honest re-evaluation:** static **914.23 MiB over guide**
(+402.23, 1.79×) = **WARN, not a FAIL gate solely on budget**;
audit **12/15 hard PASS + guide 3/5 within** (hard FAILs:
36 oversize pages, 48.54 MiB duplicate waste, runtime credit
inactive). Bounds arithmetic within guide: S1 town **274.47
PASS**, S1 combat **358.47 PASS**, S1 boss 184.47 PASS, **S2
163.47 PASS lossless** (348.53 headroom; flag default-off,
split/frozen/credit owed). Streaming/optimization + dedupe
still required; ASTC (D8) pending headroom/device/look, no
`.import` flipped. **G6 NOT PASS** (frozen Q-1 + FPS NOT RUN,
credit inactive), Phase A NOT PASS, Gate 1A 0/2, Chapter 1
NOT READY, device NOT RUN. `workflows/` sync owed (not edited
by this lane). No git add/commit/push, no asset/`.import`
change by this lane.

### Playbook gap audit (2026-12-28) — pushed (remote main)
New 122 portrait production, 123 weapon layer (D24-D26 conflict flagged), 124 12GB budget proposal, 125 chapter ETA, 126 art review, 127 Pixelorama sheets + tools/pixelorama, 128 HD-2D fit (scale conflict flagged). Token 10M hard rule in 74/BOUNDARIES. 126 topics / 139-route finder / 28 tools (then). Finder 37/37, QC FAILs fixed.

### Playbook cycle 24 + identity sweep (2026-12-28) — pushed (remote main)
Seed24 audit (65/22/81/48/113/117/111/114 roles06/12/17), identity conflict flag in 23 files, no identity settled. Finder 37/37, gitleaks clean, QC PASS. Residual: roles/README counts/coverage 122-128, unflagged incidental identity in 41/59/28/56.

### Playbook cycle 25 (2026-12-28) — pushed (remote main)
Seed25 B+→A-, roles/README coverage 61-128, identity flags 41/59/28/56. Finder 37/37, QC FAIL minors fixed (role01/05 headers, 21 summary).

### Playbook cycle 26 (2026-12-28) — pushed (remote main)
Seed26 audit, role03 shrine stale fix, thin 111/113/114/117 expanded, finder secret-scan route + test (38 tests). QC PASS, gitleaks clean, zero assets.

## Cycle update — roadmap sync cycle 17 (2026-12-28)

Cycle-16 all lanes synced into roadmap/CURRENT/STATUS/LEDGER/
GATE-MAP/decision pack (studio `*.md` only; no git add/commit/push,
`workflows/` untouched — sync owed). **Gate 1A: 0/2 (0/11 G1A-G,
0/7 G1A-P); Chapter 1 NOT READY; strictly-final art 0; device/
listening/playtest/look NOT RUN.**

- **D27 budget guide stands:** no hard RAM cap, 12 GB class first,
  leave headroom, sprites ~512 MiB / game ~1.5–2 GB guides not hard
  gates; 914.23 MiB over guide WARN, audit 12/15 hard + guide 3/5,
  S1/S2 bounds within guide arithmetic, G6 NOT PASS (frozen/FPS/
  credit). Residency-adopt dry-run PASS 19/19, cast+Elyra-body
  scope recommended (46 groups/88 PNG+46 .tres), **nothing adopted**
  — go + baked-shard retire/keep + audit-semantics lossless-credit
  decisions owed (`evidence/residency-adopt-cycle16/`).
- **QC15 FAIL → idlefix:** independent QC15 FAIL as stated (idle
  tear 18/36 detached 18,051–40,600 px + 3 README misstatements;
  validator PASS 26+26, weapon/walk metrics PASS, `--elyra-final`
  FAIL off-palette). Idlefix maker: detached 0–60 px, plain PASS
  36+36, `--elyra-final` FAIL sole off-palette, corrections in
  place; independent QC + shared-palette remap owed.
- **Artist FAILs / candidates:** Elyra colour fixes crimson eyes/
  purple/scarf/black/gold-legs/spine (9-seg channel candidate vs
  D25 8 orbs), layers registration/`--elyra-final` PASS no WARNs
  (heuristic, not hand-authored; colour↔layers merge owed); 8-dir
  idle/walk derived candidates PASS (hand turnaround owed);
  portraits candidate with scarf/halo/choker/face limits; walk
  hand-final FAIL, idle transform-derived, previous detailed
  candidate FAIL by 2 artist reviews — do not use. Cast-gap
  candidate 448 frames validator FAIL inherited all 4 sets;
  Millow/Ford art FAIL spec-only. Look NOT RUN throughout.
- **EF9/Gate1A/UI/audio maker, QC owed:** EF9 cycle16 capture PASS
  56/56, 7/7 sheets, D25 true-scale composite labelled (in-engine
  pre-D25 crystals=12), look NOT RUN; registers G2/G3/G9/G10 NOT
  PASS (POI p90 6.20 s + every-prop 4-dir matrix headless PASS,
  `GAP-BRIDGE-PLAIN`/`GAP-VISTA-FALLBACK` FAIL legs, PH-01…PH-20,
  diary NOT RUN); UI sanctuary reachable + S-10 labels + dp PASS
  headless, S-12 NOT PASS, device NOT RUN; audio Signature unique
  cue candidate wired (82/94/113, scratch PASS), G11 pose/listening
  NOT RUN.
- **Decision pack cycle 17 ready**
  (`DECISION-PACK-CYCLE17-2026-12-28.md`, supersedes cycle-15 pack):
  Elyra look/merge/spine/portraits/8-dir/Dual glow, residency
  adoption, border ruling, Millow/Ford, cast waiver, EF9/D14,
  ASTC4, push, device. Defaults hold; no integration/`.import`
  flip/mass repaint/push authorised by preparing the pack.

## Cycle update — roadmap sync cycle 18 (2026-12-28)

Cycle-17 Elyra integration prep + QC16/QC17 synced into roadmap/
CURRENT/STATUS/LEDGER/GATE-MAP (studio `*.md` only; no git
add/commit/push, `workflows/` untouched — sync owed). **Gate 1A:
0/2; Chapter 1 NOT READY; strictly-final art 0; device/listening/
playtest/look/adoption NOT RUN.**

- **QC16 FAIL minor, substantive PASS** (`evidence/qc-cycle16/`):
  cycle-16 colour/layers/idlefix/UI/audio/gate/budget claims
  reran exact; sole FAIL audio "zero endpoints" wording
  (telegraph 2,2 / strike −262,−262). Core-glow must be
  additive/separate at playback; cell-crimson counts
  threshold-defined. S-12/G2/G3/G9/G10/G6 NOT PASS unchanged.
- **Integration prep cycle17, NOT adopted**
  (`evidence/elyra-integrate-cycle17/`): manifest 41 anims/211
  frames, proposed atlas/VRAM (57.0 resident 1-pose / 16.5
  streamed / 105.5 all MiB RGBA8+mips), loader prototype
  evidence-only. Wiring gated on Neonyne look + adoption go,
  colour↔layers merge, registration unification (374–378 vs
  368 pivot), palette remap, halo separation, weapon/dir
  coverage — no integration authorised by the prep.
- **QC17 FAIL as stated** (`evidence/qc-cycle17/`, 28/35):
  manifest data PASS exact (1,015 entries/1,000 paths hashes/
  dims/bbox, atlas/VRAM/framing, loader simulation per pose);
  FAIL loader fail-closed contract + malformed-manifest crash +
  `_validate` gap, dry-run 47/47 not a loader simulation,
  residency field all-poses vs 1-pose VRAM, shard blocker stale
  vs D24 (0 idle, weapon OPEN), GDScript log banner-only.
  Maker fixes + independent re-QC owed before any wiring.

### Playbook cycle 27 (2026-12-28) — pushed (remote main)
Seed27 audit, art status blockout/candidate/production aligned 58/roles14/02, finder gitleaks route (140-route finder then, 39 tests). QC PASS.

### Playbook cycle 28 (2026-12-28) — pushed (remote main)
Seed28 audit, thin 96/115/98/119 expanded, role09 numbers pointer, header flag de-blockquote. Finder 39/39 QC PASS.

### Playbook cycle 29 (2026-12-28) — pushed (remote main)
Seed29 audit, header sweep flags plain + tool status normalized incl tools/, finder secret-history route. Finder 39/39 QC FAIL fixed.

### Playbook cycle 30 (2026-12-28) — pushed (remote main)
Seed30 A-, strictly-final sweep 23 files, finder credential routing. Finder 39/39 QC PASS.

### Playbook cycle 31 (2026-12-28) — pushed (remote main)
Seed31, thin 79/77/82/101, finder 40 tests, gitleaks doc corrections. QC PASS.

### Playbook cycle 32 (2026-12-28) — pushed f766fde (remote main verified)
Seed32 audit B+ (topics 10/92/117/108/127/63/89/12, roles 18/01/13, PB-D PASS 11/11; 123-Q1 identity conflict flagged, not settled). Finder UV-graphics vs uv-python disambiguation (plurals/channel/set/stretching/packer, use/using precedence, uvx + bare-uv routing), gitleaks .gitleaksignore fingerprint mode/path honesty, stale counts/dates sweep (28 tool files + pixelorama index row + guard test, topics 20/45/50/60/61 dates), thin expansion 103/116/110/106 (+231 lines, gates NOT RUN), link/summary fixes 71/125/128/03/06/04. 19 files, zero assets. Finder 42/42, gitleaks clean, independent QC FAIL x2 fixed-and-rechecked PASS.

### Playbook cycle 33 (2026-12-28) — pushed (remote main verified)
Seed33 audit (47/111/54/119/78/81/124/34, roles 06/12/11): 54 trim re-derived 128 px/m two 256 sheets, 34 PB-D9 cooking/healing + PB-D11 accessibility + RED telegraphs, 124 caps/update-delta, 111 agent_height, role path fixes. Thin 90/107/99/100 appends (107 no sanctuary ID, D4 open). Finder UV-graphics top-route 03/04/12. 16 files zero assets, finder 42/42, gitleaks clean, independent QC FAIL(1 space) fixed-rechecked PASS.

### Playbook cycle 34 + user decisions (2026-12-28) — pushed (remote main verified)
User decisions recorded BOUNDARIES/31/121/113/06/82/126/67: Elyra approve (look PASS, 123-Q1/defects not settled), residency go (MS2 FAIL until re-measured), no borders verbatim scope owed, design Millow/Trader authorised, fix cast art authorised, push go zero assets. Seed34 audit 70/48/77/04/110/31/118/115 roles14/06/02, thin 118/92/91/87. 20 files zero assets finder42/42 gitleaks clean independent QC PASS.

### Playbook cycle 35 (2026-12-28) — pushed (remote main verified)
Seed35 audit 44/15/70/106/69/16/84/109 roles11/08/05: 15 purple telegraph/vignette/ultimate -> RED/dark-red PB-D5, 70-Q7 ribbon resolved gl_compatibility, 69 BOM 74/K10 DEFERRED, 16 localisation creep removed, decisions scoped in roles. Thin 112/105/109/95 (95 D4 open SN4 BLOCKED). 13 files zero assets finder42/42 gitleaks clean QC PASS.

## Cycle update — roadmap sync cycle 19 (2026-12-28)

Cycle-18 lanes synced into roadmap/CURRENT/STATUS/LEDGER +
decision pack cycle 19 (studio `*.md` only; no git
add/commit/push, `workflows/` untouched — sync owed). **Gate 1A:
0/2; Chapter 1 NOT READY; strictly-final art 0; device/listening/
playtest/look NOT RUN.** Maker claims only; independent QC owed
for every cycle-18 lane.

- **D28 no borders — open soft gating** (Neonyne, LEDGER D28;
  `evidence/gate-softgate-cycle18/`, border-prep
  `gate1a-cycle18/` superseded): traversal open, soft gating only
  (story locks/quest refusal/band scaling); border FAIL legs
  removed as G2/G10 legs, vista fallback reclassified G3
  collision debt, empty plain content debt; streaming
  proximity-only, non-dormant eligible regardless of story
  flags. Test PASS 4/45 + regressions headless; human/device/
  full suite NOT RUN; **G2/G3/G9/G10 NOT PASS** — no criterion
  passes by this decision.
- **Residency adoption EXECUTED** (`evidence/residency-adopt-cycle18/`):
  cast+Elyra-body scope on Neonyne go — 88 PNG+46 .tres split
  pages placed hash-verified, engine `.import`, export excludes,
  per-state loader rewire, flag on, lossless credit coded;
  targeted suites PASS. Audit **FAIL overall** 14/15 hard +
  guide 3/5 (duplicate 12.54 MiB FAIL, static 731.23 WARN vs
  D27 ~512 guide, S2 163.47 within guide); **G6 NOT PASS**.
  Owed: duplicate fix, baked-shard retire/keep, spawn-idle cap
  hole, ASTC Q-10, QC/device/full suite.
- **Elyra merge candidate** (`evidence/elyra-merge-cycle18/`):
  colour fixes applied per registered layer, detailed 9-orb
  spine restored (cyan bar rejected), scarf shortened
  static-only, one 128-colour palette, validator PASS
  (inherited feet WARNs on anim f0). Look/identity verdict,
  anim scarf shortening, registration unification (374–378 vs
  368), integration/device/QC NOT RUN/owed; not final.
- **Cast: Millow/Ford + enemy fix candidates.**
  Millow/Ford 8-dir idle+talk from existing authored masters
  (`cast-millow-ford-cycle18/`, 80+80 frames) PASS as candidate,
  validator FAIL inherited semi-transparent/talk-subset classes,
  look divergences flagged (Millow no cap; Ford hood+green vs
  hat+rust), integration NOT RUN. Enemy fix
  (`cast-fix-cycle18/`) 448 frames 0 per-file FAILs, batch FAIL
  on death 8-dir subset rule only (contract tension, no waiver),
  independent validator NOT RUN, idle/walk untouched.
- **Push prep BLOCKED** (`evidence/push-prep-cycle18/`): plan
  ready, snapshot stale/live tree — regenerate counts, hold-file
  review and final gitleaks after lane freeze; zero-assets push
  go given, integrator executes, no force-push. This sync lane
  did no git.
- **Decision pack cycle 19 ready**
  (`DECISION-PACK-CYCLE19-2026-12-28.md`, supersedes cycle-17
  pack): Elyra merged look, Millow/Ford look+integration, cast
  validator subset rule, baked-shard retire/keep, duplicate
  scope, EF9/D14, ASTC4, push-after-freeze, device. Resolved —
  do not re-ask: D27 guide, D28 no borders, residency adoption
  go/scope, ear none, scarf kept.

### Playbook cycle 36 (2026-12-28) — pushed (remote main verified)
Seed36 audit 15/08/99/03/96/76/91/90 roles11/17/02: 15/76 purple=corruption identity RED danger, 08 gl_compatibility/mobile-only override fence. Thin 85/89/86/102. 7 files zero assets finder42/42 gitleaks clean QC FAIL residual fixed-rechecked PASS.

## Cycle update — roadmap sync cycle 20 (2026-12-28)

Cycle-19+20 lanes synced into roadmap/CURRENT/STATUS/LEDGER +
handoff `handoffs/2026-12-28-cycle20-roadmap-sync.md` (studio
`*.md` only; no git, `workflows/` untouched — sync owed).
**Gate 1A: 0/2 (0/11 G1A-G, 0/7 G1A-P); Chapter 1 NOT READY;
strictly-final art 0; device/listening/playtest/look NOT RUN.**
Maker claims only except QC19/artist re-review as stated;
independent QC owed for cycle-20 lanes.

- **Cast integrated cycle19** (`evidence/cast-integrate-cycle19/`,
  `qc-cycle19/`, `artist-cycle19/`): Millow/Ford + enemy split
  pages placed (120 split), verify PASS 0 fails, QC19 checks
  fails=0; artist candidate PASS/conditional, final FAIL all.
  Push snapshot (`push-cycle19/`) 581 stable-include/10 hold,
  point-in-time — regenerate after freeze, no push claimed here.
- **Residency cycle20** (`evidence/residency-gate-cycle20/`):
  duplicate 12.54→1.29 MiB fixed, audit 15/15 hard PASS
  frozen-window, guide 3/5, static 947.98 WARN vs D27 ~512 guide,
  S2 163.47; G6 NOT PASS (Q-1/FPS/device/QC NOT RUN,
  `test_npc_lazybind_cycle4` FAIL).
- **Cast cycle20** (`evidence/cast-cycle20/`): Millow/Ford
  candidate validator PASS both, integration NOT RUN; enemy
  death structural PASS 8/8, atlas-alpha FAIL (quantization),
  older-4 sets art FAIL; villager/boss-phase/damage gaps remain.
- **Elyra cycle20 candidates** (`evidence/elyra-cycle20/`,
  `portrait-weapon-cycle20/`): 8-dir idle/walk/attack/hurt +
  portraits/dual-dagger, validator PASS, derived/procedural
  limits stated; look/integration NOT RUN, not final.
- **Town/systems cycle20** (`evidence/town-cycle20/`,
  `systems-cycle20/`): recapture PASS 42/42, D28 proofs PASS,
  EF9 look NOT RUN; audio/UI targeted PASS, full suite
  INCOMPLETE (900 s timeout; import + quiet rerun owed).

## Cycle update — non-art 2026-12-29 (lazybind/atlas-code/QC/import enforcement)

Non-art lanes synced into roadmap/CURRENT/STATUS (no art
edited, no push, no APK; art cycles after cycle 20 not synced
by this lane; `workflows/` sync owed). Moving tree, HEAD
`1feeca80`. **Gate 1A: 0/2 (0/11 G1A-G, 0/7 G1A-P); Chapter 1
NOT READY; strictly-final art 0; G6 NOT PASS;
device/listening/playtest/look NOT RUN.** This update passes
no gate and moves no phase exit.

- **Lazybind FAIL fixed, PASS** (`evidence/lazybind-atlas-code-2026-12-29/`,
  independent QC `evidence/qc-nonart-2026-12-29/` **PASS**):
  root cause 13 cycle-19 split pages never imported (missing
  `.ctex`) + stale pins. `--import` PASS, 0 missing `.ctex`
  (120 split PNGs), 14 `.import` uid-only diffs; pins 5 named
  NPCs / 10 pages / 60.0 MiB (QC: faithful to SPECS design);
  `test_npc_lazybind_cycle4` PASS 4/83 (far 60.000/10 → plaza
  127.500/184), `test_cast8_01_enemy_sprite` PASS 15/464,
  residency/softgate regressions PASS. Removes the cycle-20
  lazybind FAIL from the G6 blocker list; G6 still NOT PASS
  (Q-1 frozen/FPS/device owed, full suite NOT RUN below).
- **Atlas alpha: guard PASS, shipped pixels FAIL.**
  `page_split.py` refuses palette-quantized sources
  (alpha254 > alpha255) unless explicitly overridden; 16/16
  python tests, real tree refuses 24 sources/writes nothing
  (QC PASS). Alpha-exact rebuild of shipped atlases remains
  an art-lane FAIL/owed item — roadmap cast phase unchanged.
- **Systems hardening + Playbook validator PASS** (QC):
  `test_systems_hardening_20261229` 8 tests, combined targeted
  27/578/0; `validate_studio.py` exit 0 (146 topics / 16 roles
  / 28 tool files / 160 routes), finder tests 53 OK. QC notes:
  unguarded `neighbours` cast, `main_3d` save-slot reliance on
  upstream sanitiser (non-blocking, ticket-worthy).
- **Import-before-autotest enforced**
  (`evidence/import-before-autotest-2026-12-29/`, maker;
  independent QC PASS `evidence/qc-import-before-autotest-2026-12-29/`): `game/tools/run_blazium.sh` autowork/autotest/
  playthrough/run import first and fail closed (no skip flag,
  `all` imports once); `game/tools/proof_ladder.sh` blocks
  AUTOTEST/RUNTIME/BUILT as NOT RUN when IMPORTED fails.
  Stub-binary tests 7/7 PASS; real-tree import/full suite
  NOT RUN by this lane. Standing rule for every later lane:
  direct `--aw-*` runs must import first on the same tree —
  a pre-import suite measured 672 tests / 33,016 failing
  asserts from the missing-`.ctex` cascade alone.
- **Full Autowork suite NOT RUN:** QC attempt OOM-killed
  (exit 137 at `test_integrator_cycle2`, ~520 script-sections,
  0 FAIL lines before kill). Next: quiet-tree/frozen full
  suite via the enforcing runner (memory-aware), C2-TRUTH-02/
  Q-1 frozen rerun, atlas alpha-exact rebuild. (Runner
  enforcement independent QC PASS 2026-12-29.)

## Cycle update — non-art 2026-12-29 (Gate 1A proof QC PASS + chunk guard)

Non-art sync into roadmap/CURRENT/STATUS only (no art/code/
assets edited by this lane, no push, no APK; art after cycle 20
not synced here; `workflows/` sync owed). Moving tree, HEAD
`1feeca80` + uncommitted lanes. **Gate 1A: 0/18 criteria
(0/11 G1A-G, 0/7 G1A-P; sub-gates 0/2); Chapter 1 NOT READY;
strictly-final art 0; G6 NOT PASS.** This update passes no gate
criterion and moves no phase exit — it closes scripted-proof
caveats, not human/device legs.

- **Gate 1A route proof PASS, independent QC PASS**
  (`evidence/gate1a-route-proof-2026-12-29/` maker;
  `evidence/qc-chunk-delta-gate1a-2026-12-29/` QC rerun):
  `game/tools/run_blazium.sh gate1a` (import first enforced,
  isolated save-slot prefix, fail-closed) **PASS 46/46 checks,
  exit 0, 0 FAIL, 0 SCRIPT ERROR**, maker run 6 and QC rerun
  with identical numbers. Closes the baseline walk's caveats:
  boss killed in-route through real Input only (no direct
  damage/HP top-up/teleport; TTK 22.8 s sim, 42 hits, phases
  [1,2,3], HP 100→34 min/end, max_walk_step 0.275 m,
  max_step 0.537 m dash/knockback); fresh-save persist ON
  (empty-slot claim, autosave after boss outro, reload into
  second Main3D); branch any-order leg Ford-before-Millow
  (reverse of baseline) with cart-early refusal +
  cart-after-both; chapter 2 reached. Baseline playthrough
  PASS 35/35; targeted `test_ch1_playthrough` PASS 3/41
  (incl. no-cheat-legs pin). Dialogue still finished
  programmatically — reading/human legs NOT proven.
- **Chunk activation delta guard PASS (20 §10.4), QC-fixed:**
  `ChunkStreaming.update()` no longer proposes activation with
  deltas pending (deferred `deltas_not_applied`, incl. cache
  hits), `mark_deltas_applied()` refuses pre-marks outside
  LOADED/DORMANT, coordinator shows/enables only via guarded
  `activate_chunk()`, threaded instances land hidden+disabled.
  Independent QC found + fixed 3 residual holes in
  `streaming_coordinator.gd`: tick deferral never emitted
  `chunk_deltas_requested` (now emits + forces stale instance
  off), threaded completion left pre-existing node simulating
  (now forced off), `already_active` exemption removed.
  Guard suite **PASS 9 tests / 68 asserts / 0 failing**;
  regressions `test_systems_streaming_lane` 10/113,
  `test_systems_cycle2` 8/90, `test_ch1_playthrough` 3/41,
  import first before every run. Flagged, not fixed: auto-mode
  cache hit creates no instance (fails closed; re-instantiation
  is an integrator contract hole) and resident `auto=false`
  activation semantics (design call owed).
- **Studio validator PASS:** `tools/studio/validate_studio.py`
  exit 0 — 146 topics / 16 roles / 28 tool files, 160 finder
  routes, 0 missing targets (rerun by this sync lane after
  doc edits; see report).
- **Still NOT RUN / next:** human fresh-save playthrough (G1),
  marker-off/any-order human (G2/G10), device/FPS/touch,
  listening, Neonyne look verdict, frozen-tree rerun, full
  Autowork suite. Next ranked non-art: frozen/quiet full suite
  via enforcing runner, gate-verdict packet for G1A-G using
  this proof as scripted evidence (human legs still owed),
  cache-hit re-instantiation contract fix.

## Cycle update — non-art 2026-12-29 (full suite PASS + QC PASS)

Non-art sync into roadmap/CURRENT/STATUS only (no art/code/
assets edited by this lane, no push, no APK; art after cycle 20
not synced here; `workflows/` sync owed). Moving tree, HEAD
`1feeca80` + uncommitted lanes. **Gate 1A: 0/18 criteria
(0/11 G1A-G, 0/7 G1A-P; sub-gates 0/2); Chapter 1 NOT READY;
strictly-final art 0; G6 NOT PASS.** This update passes no gate
criterion and moves no phase exit.

- **Full Autowork suite PASS:** **722 tests / 45,697 asserts /
  0 failing**, independent QC **PASS**. Supersedes the earlier
  2026-12-29 full-suite NOT RUN (QC attempt OOM-killed exit
  137, 0 FAIL lines before kill) and cycle-20 INCOMPLETE
  (900 s timeout) as the current full-suite verdict; those
  attempts stay recorded above as history.
- **Studio validator PASS:** `tools/studio/validate_studio.py`
  exit 0 — 146 topics / 16 roles / 28 tool files, 160 finder
  routes, 0 missing targets (rerun by this sync lane after
  doc edits; see report).
- **Still NOT RUN / next:** human fresh-save playthrough (G1),
  marker-off/any-order human (G2/G10), device/FPS/touch,
  listening, Neonyne look verdict, frozen-tree rerun. Next
  ranked non-art: frozen-tree full-suite rerun, gate-verdict
  packet for G1A-G (human legs still owed), cache-hit
  re-instantiation contract fix, atlas alpha-exact rebuild.

## Two-Muse sync protocol (2026-12-28, lane 3)

Two Muse instances (A and B) work Eclipsia in parallel. This section
is the sync contract between them; it changes no gate verdict.
**Honest state at writing (cycle-20 sync, moving tree; local HEAD
`1feeca80` on `main` with uncommitted lanes): Gate 1A 0/2
(0/11 G1A-G, 0/7 G1A-P), Chapter 1 NOT READY, strictly-final art 0,
device/listening/playtest/look NOT RUN.** The MC (Elyra) cycle-20
8-dir/portrait/weapon set is a **candidate only** — validator PASS,
derived/procedural limits stated, look/integration NOT RUN, **not
final, not integrated**; no sync, card, or Space refresh may present
it (or any candidate) as final.

### Single source of truth

- The **authoritative local checkout** (`~/workspace/Eclipsia`) is
  the source of truth. GitHub is an archive mirror only; chat, the
  hourly card, and every Space are derivatives and never outrank
  the repo.
- Within the repo, one owner per fact: `studio/CURRENT.md` =
  current state (wins on conflict with summaries); `GATE-MAP.md` =
  Gate 1A criteria of record; `LEDGER.md` = metrics + decision
  queue; this roadmap = plan, phases, and cycle updates;
  `studio/evidence/<lane>/` = the proof behind every claim;
  `STATUS.md` = pointer + headline only, no history appended.
- **Claim board:** `studio/TWO-MUSE-CLAIM-BOARD.md` is the one
  canonical board (exists since 2026-12-28; no
  `studio/CLAIM-BOARD.md` — do not create a second board). Lane
  claims, write scopes, and push execution are claimed there
  before work starts (137 §3); handoffs link their board row.
- Every claim is PASS / FAIL / NOT RUN / BLOCKED **bound to the tree
  it ran on** (HEAD + dirty scope, or frozen-window manifest).
  A claim with no evidence path and no tree binding does not sync.

### Who updates what

- **Muse A — production + evidence.** Game/art/systems lanes,
  evidence bundles, maker claims with exact scope/caveats, and the
  draft cycle facts (what changed, evidence paths, FAIL/NOT RUN
  legs). A never QCs its own code/proof and never upgrades a maker
  claim to a verdict.
- **Muse B — QC verdicts + Playbook.** Independent QC of A's code/
  proof (verdicts as-stated: PASS targeted / FAIL / NOT RUN, never
  silently widened), and the Playbook loop in `workflows/`
  (review/fix, counts, finder/routes). B does not edit production
  files to make QC pass; defects go back to A as tickets.
- **Art:** no art-QC gate for either Muse — maker conformance
  checks (A) + Neonyne look/identity verdict. B may record
  conformance/QC facts but cannot pass look.
- **Shared studio docs** (`CURRENT.md`, `STATUS.md`, this roadmap,
  `LEDGER.md`, handoffs): exactly **one designated sync writer per
  cycle**, named in the cycle handoff. The other Muse supplies
  inputs (A: production evidence; B: QC verdicts + Playbook state)
  and re-reads the result; it does not edit the same files in
  parallel. QC verdicts are incorporated verbatim in scope — the
  sync writer may summarise, never soften a FAIL or drop a NOT RUN.
- **Push everything is allowed (Neonyne, 2026-12-28), 2D/3D
  assets included**, as integrator-claimed work per the claim
  board's §Push rules (one pusher, HEAD/tree check, gitleaks,
  no force-push). **No APK publish/send** and no other
  publish/release without Neonyne's explicit go; sync lanes are
  docs-only unless their ticket says otherwise.

### Cycle sync cadence

1. **Cycle start:** both re-read `CURRENT.md`, `STATUS.md`, this
   roadmap's latest cycle update, `LEDGER.md` decision queue, the
   claim board (`studio/TWO-MUSE-CLAIM-BOARD.md`), and the latest
   handoff; record HEAD, branch, and dirty scope before writing
   anything. Disjoint lane scopes claimed on the board + sync
   writer named.
2. **Mid-cycle:** sync only blockers, Neonyne decisions, and
   verdict-changing FAILs. No headline changes on partial evidence.
3. **Cycle end (before the digest):** lanes freeze or are labelled
   moving-tree; A hands over evidence paths + maker claims, B hands
   over QC verdicts + Playbook state; the sync writer updates
   `CURRENT.md` first, then the `STATUS.md` headline, then a dated
   cycle update in this roadmap, then `LEDGER.md`/handoff. The
   other Muse re-reads the diff before the digest goes out.
4. **User updates:** one digest, no per-agent spam; 30-minute
   updates while loops run use only already-synced facts. The
   hourly card (below) is the fuller snapshot, not a second truth.

### Conflict / HEAD mismatch resolution

- On any mismatch (different HEAD, branch, or overlapping dirty
  files; contradictory verdicts), **both stop writing shared docs**
  and record: each side's HEAD, branch, dirty paths, evidence tree
  binding, and timestamp. No merge/rebase/reset/force-push to
  "fix" it, and never pick a winner by timestamp alone.
- Resolution order: (1) evidence + independent QC verdict beat any
  summary claim; (2) `CURRENT.md` beats `STATUS.md`/roadmap
  headlines on current state; (3) `GATE-MAP.md` beats both on gate
  criteria; (4) the local checkout beats GitHub, card, and Space.
- A claim proven on one tree is **stale, not false**, on another:
  it syncs as "PASS on `<HEAD>` + scope; NOT RUN on current tree"
  until rerun. Gate counts (e.g. Gate 1A 0/2) change only on
  evidence + QC on an identified tree, never by reconciliation.
- The coordinator/integrator names the resolution and the single
  writer who applies it; the other Muse re-reads the resolved
  files and confirms HEAD + headline match before lanes resume.

### Hourly card inputs

The card is assembled only from synced repo facts; a missing input
is shown as NOT RUN/unknown, never filled from memory or chat:

- Timestamp (with timezone), cycle number, HEAD + branch + dirty
  scope (moving tree vs frozen window stated).
- Headline: Gate 1A count with G1A-G/G1A-P split, Chapter 1
  readiness, strictly-final art count — currently **0/2 (0/11,
  0/7), NOT READY, 0**.
- MC/art status per candidate: evidence path, validator/conformance
  result, look/integration verdict — currently Elyra cycle-20
  **candidate, validator PASS, look/integration NOT RUN, not final**.
- A-side: production lanes finished this hour, evidence paths,
  maker PASS/FAIL/NOT RUN with scope (e.g. full suite INCOMPLETE,
  `test_npc_lazybind_cycle4` FAIL, G6 NOT PASS — as last synced).
- B-side: QC verdicts issued/owed (makers never self-QC) and
  Playbook state (cycles pushed, counts, finder/routes).
- Standing NOT RUN legs (device/listening/playtest/look until
  actually run), Neonyne decisions needed, next ranked lanes,
  push status (push everything incl. assets allowed,
  integrator-executed; APK publish never under that rule), and
  Space refresh status/time (below).

### Manual Space refresh

- Spaces do **not** auto-sync from the repo. After each cycle sync
  that changes the roadmap or headline, the designated sync writer
  **manually refreshes the Eclipsia Docs Space** (the roadmap lives
  there; there is no separate Roadmap Space): current roadmap
  content + headline, stamped with cycle, HEAD, and date.
- Refresh is done only when the rendered Space page has been
  checked against the repo files; the handoff/card records who
  refreshed and when. Until verified, the Space is labelled stale
  and the repo wins on any conflict — never claim "Space updated"
  on intent or on an unverified edit.
- The Final Assets Space is separate: only final/production assets
  go there. Candidates — including the MC cycle-20 set — are
  excluded until Neonyne's look verdict + integration make them
  final, which has not happened (strictly-final art: 0).
