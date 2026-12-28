# Eclipsia — Chapter 2 Asset List (The Marble Ruin)

> **Historical candidate/spec description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Elyra appearance wording below (incl. mechanical gloves/armour dress) is not the current lock.

Date: 2026-12-27 · Status: **PREP ONLY — list, no generation, no entry final,
nothing here authorises building Ch.2 ahead of Chapter 1 / Gate 1A**
(master directive: Ch.1 first; roadmap doc 06 §7: C2 OUTLINE-ONLY).
Dialogue for Ch.2 is **not authorised** — no dialogue is drafted in this
list; speaking-cast entries are art/staging prep only, text stays quarantined
until Neonyne authorises it at the C1 gate-pass digest (doc 06 §11 #12).

Sources: master `~/workspace/Eclipsia-Godot/docs/MASTER_AGENT_INSTRUCTIONS.md`
(+ reconciliation rulings); canon `~/workspace/ruinlight-design/gdd-canon.md`
§7.3.1 West, §22.6 Ch.2, §25.1 Gate-Widow, §27 Sword/Ember + Cinder Halo,
§28.1/§28.4 form/Nia staging, §30 open world, §31 Second Bowl/Tomas window,
§32 shard law; handoff docs 01 (West/Aldenmere), 02 (Ch.2 beat), 03
(forms/skills/enemy roles), 06 (§6 caps, §6.1 POI budget, §7 C2, CF-3, AB-2);
Ch.1 list `your_files/ch1-assets/ASSET_LIST_CH1.md` (format + asset rules,
reused below); side-quest scope `ruinlight-design/content/
side-quests-and-environment.md` (`sq_west_names_tomas_sold`, Ch.2 window —
quest structure only, no lines reproduced or drafted here).

Labels: **[Canon]** settled in canon/handoff · **[Derived]** asset implied
by canon · **[Proposal]** working design direction where canon is silent
(materials/wear/dressing/enemy-family shape) — never a new story fact, name,
symbol meaning or reveal. No canon changes are proposed in this list.

**Chapter 2 scope [Canon]:** West again, deeper. Aldenmere's diegetic story
lock opens; Elyra explores the ruined post-Exodus capital's outer districts
(scavengers, church villages, relic traders) and inner streets (remnant
soldiers, corruption pools), villages and ordinary shared life continue
(Nia's place in Briarford shown, not told; Nia takes a small risk for
someone else, §28.4). Boss: **the Gate-Widow of Aldenmere** — corrupted
marble gate-warden statue, face worn smooth by mourners' hands, animated by
corruption pooled in the gate shrine; it tolls a cracked gate bell and
brings masonry down on the road. **Sword (Ember) assembles mid-fight**;
**Cinder Halo's first success is shielding Nia from anticipated falling
masonry** — brief, local, anticipated, its limit taught in the same fight.
Form-switching is learned in the aftermath. Aftermath: statue laid down as
a grave marker, not looted; scavengers stop selling gate relics. Side quest
window: `sq_west_names_tomas_sold` opens Ch.2 (the West's second and last
side quest; ≤1 newly unlocked/chapter). Expected level at chapter end ≈9
(mechanics tuning data).

## Asset rules — inherited from Ch.1 list, apply to EVERY entry

- **Keep sprites separate.** Each object its own transparent PNG. **Don't
  bake lights or shadows; leave the ground shadow out** (runtime/contact
  shadow is separate). Consistent **upper-left light**, deep blue-green
  shade right/underside. Manifest `variant: day` only for now; night/
  emissive = added rows later, not a restructure.
- **Key background colour per asset (recorded in every row below):** clean
  plain key opposite/absent from the subject. White only when the subject
  has no white/pale parts (never for white crystal/marble/hair); magenta
  never where purple corruption/scarf must survive; green never for
  foliage; black only when the subject has no dark cloak/roof. Cut route =
  Ch.1 default: pixfix chroma-key (asset's key hex, tolerance ~0.25) +
  despill/choke pass, binary-alpha trimmed PNG, fringe + interior key-colour
  counts validated to 0 on dark/light/saturated previews.
- **Quality: HIGH / production only** — no placeholders, no flat/geometric/
  low-detail sprites, crisp pixel edges, clustered hand-painted masses,
  neutral midday daylight upper-left (not sunset/golden hour), rich
  saturated colour. Modular parts assembled in-game; hash-check before
  creating, one canonical copy, no duplicate packs.
- Palette semantics: white = Elyra crystal/sanctuary only; purple =
  corruption only (Elyra's scarf/lining cloth excepted, must read cloth);
  navy + small heraldic red cross = West route/heraldry (vivid navy ≤10%
  of a prop, max one banner per prop, red cross ≤2%); red = eyes/gems/
  telegraphs/heraldic cross/muted roof only; gold = halo/sanctuary/
  Radiance edge; **Ember orange = Sword skill/ult edge-light only, idle
  Sword white** (§27.3) — never a crystal colour, never corruption, never
  a region wash. No blue outfit on Elyra. Original colours kept
  (Resurrect-64 guide only, no hard palette lock).
- Scale anchor: Elyra ≈112 px tall in game. Generate large (≥1024 px
  subject), downscale in conversion, never upscale. Pivot = bottom-front
  footprint point unless stated. Lossless PNG, no mipmaps. No readable
  text/runes/invented god sigils on signs, maps or plaques (blank boards;
  text stamped in code if ever authorised).
- Audio is **not** in this art list (as Ch.1), but the chapter cap ledger
  below reserves its sub-cap so the art count cannot silently eat it.

**Priority:** P0 = main-quest spine, cannot ship Ch.2 without it ·
P1 = districts/side quest/form depth · P2 = dressing/density, deferrable
and first cut pool.

## Cap ledger (doc 06 §6 — C2 ceilings, counted here)

| Category | C2 cap | This list | Verdict |
|---|---:|---:|---|
| New production manifest entries | ≤80 | **63 art (below) + 13 audio reserve (1 music + 12 SFX sub-cap) = 76** | Inside; **4 contingency** for promoted variants |
| Env prop/tile families | ≤12 families | 40 env sprites grouped in **12 families** (see family map under Counts) | Inside as families; sprites ≠ families |
| VFX sets | ≤4 sets | **4 sets** (F1–F4, effects are set members) | At cap — no 5th set in C2 |
| Music / SFX | 1 / 12 | Reserved, not listed (audio list is separate work) | Reserved in the 76 |
| Enemy families | ≤2 new base | **2** (E1 marble gate husk, E2 pool crawler — both [Proposal] shapes) + 1 boss | Inside; boss is not a family |
| Bosses | ≤1 main, ≤1 optional unlock | 1 main (Gate-Widow), 0 optional | Inside |
| Side quests newly unlocked | ≤1 | 1 (`sq_west_names_tomas_sold`) | Inside; West total then 2/2, full |
| Newly speaking characters | ≤2 | **1** (Tomas Reed, demoted one-scene) — 1 slot deliberately unspent | Inside; no ambient-speaker exception |
| Settlements | ≤1 new; ≤4/region | Aldenmere counts in C2 (Ch.1 ledger disposition); outer camp = district, not a settlement | Inside; West named 4/4 then closed |
| Sanctuaries | ≤2 new; 3/region | **1 proposed** (B3 Aldenmere approach) — *decision-gated*, see note | Inside only under doc 06 §6.2 grandfather path |
| POIs (West completion) | +15–30 across C2–C3 → 32–47 | Greybox plan adds **+12 in C2** (prep report), leaving ≥+3 for C3 | On plan; ratio repair in prep report |

Counting honesty (doc 06 §6): 1 manifest entry = 1 authored deliverable
(set/family/VFX set/UI element). **Variations** in the rows below are
frames/states inside that deliverable (e.g. intact→cracked→laid-down).
A standalone palette/material variant promoted to its own production PNG
consumes 1 of the 4 contingency entries — variations must not be used to
evade the cap. Reused Ch.1 assets (table at the end) are not new entries;
re-dressing one with new authored art is.

Sanctuary note: West already has 2 built sanctuaries against a 3/region
cap, and doc 06 §6.2 leaves the Banner Road decision open (demote to
shrine POI, or grandfather 2 with C2 ≤1 new + C3 = 0). B3 is therefore
**P1 decision-gated**: if Banner Road is demoted, B3 is the West's 3rd
sanctuary; if grandfathered, B3 is still the 3rd and C3 adds none. Either
way C2 adds at most 1 — but the coordinator must record which path before
B3 starts. The corrupted **gate shrine** (B4) is never a sanctuary node:
no respawn/fast-travel there, ever.

## Lore look bible — Chapter 2 / Aldenmere (canon-derived, every entry)

- **Aldenmere is a fallen capital, not a functioning city [Canon]:**
  post-Exodus majority-human capital, white marble, navy banners, broken
  plazas, no king. Outer districts are *used* (scavengers, church
  villages, relic traders); inner streets are *held* (remnant soldiers,
  corruption pools). It is a destination and a warning. Grandeur is
  classical and weathered — columns, pediments, arches, grand plaza
  geometry — ruined by centuries + nature reclaiming, not fresh scorch;
  scorch/ash stays reserved for corruption fronts and the boss road.
- **Two material languages, readable at a glance:** *capital marble*
  (pale warm white, gold-vein remnant, moss seams, mourner-polished touch
  points) vs *scavenger reuse* (timber lean-tos against marble, patched
  canvas, rope, crates, relic stalls — people living *in* the ruin
  without owning it). Village language (Briarford/Millow) is unchanged
  from Ch.1: whitewash, fieldstone, dark timber, thatch/terracotta,
  hand-repaired. Never pristine theme-park, never navy roofs/walls.
- **Grief + ordinary life, city scale:** mourners' offerings at the gate,
  named grave rows, tended flowers — beside market stalls, soup, laundry,
  children, repair work. The Gate-Widow's face worn smooth by mourners'
  hands is the chapter in one detail: the city is mourned by people who
  still live next to it. Never pure grimdark, never cosy with the war
  erased.
- **Gate-Widow [Canon §25.1]:** a gate-warden *statue* of the capital —
  marble, monumental, face worn smooth (no features to read, and that is
  the horror), animated by corruption pooled in the gate shrine. It tolls
  a cracked gate bell; its weapon is the road itself — masonry brought
  down from above. Not a god, dragon or remnant copy. No loot state:
  laid down as a grave marker afterwards.
- **Ember / Sword [Canon §27.3, §32]:** one long segmented arrangement of
  Elyra's flying white shards — 7 blade + 2 guard cluster + 3 orbit = 12,
  visible gaps, floating telekinetic grip, **never a physical hilt**,
  idle-white; Ember-orange edge glow on skills/ult only. Cinder Halo =
  the 9 weapon shards visibly leaving the arrangement into a ring, then
  reassembling. Freeze-frame test: countable discrete white shards or it
  fails. Ashkar notices the Cinder resonance (doc 03) — **no Ashkar
  figure, face, brand or hunt-sign art in Ch.2**; the notice is not a
  visual beat this chapter.
- **Seraphine [Canon]:** secret protection, clues only (warm light,
  tended white flowers). No figure/face/wings/feather emblem/labelled
  shrine — same rule as Ch.1.
- **Corruption [Canon §11]:** dark purple/violet glossy pools, veins,
  spikes, seams in the gate shrine and inner streets; remnant soldiers
  replaying the war. Not an element, never white/gold/Ember-orange,
  never in Briarford plaza or Alba's home. Cleansing preview = grass/
  flowers through cracked marble, not a holy explosion.
- **People [Canon]:** minorities are rooted and normal (beastfolk
  traders, artificial-being repairers as free people with families — not
  servants, not Elyra's siblings); species concentration never exclusive;
  no region-uniform costumes. Scavengers/relic traders are working people,
  not bandit clichés; church-village presence in the outer districts is
  ordinary-life dressing, **not** the church surfacing as an antagonist —
  no hunt orders, processions or inquisitor gear in Ch.2 (that pressure
  is Ch.3). Captain Vey does not speak in Ch.2 prep; Tomas is the one
  newly speaking figure and his text is quarantined (see header).

## Counts

| Category | New entries |
|---|---:|
| Ground | 8 |
| Buildings / structures | 12 |
| Props | 14 |
| Vegetation | 6 |
| Characters | 6 |
| Enemies / boss | 5 |
| VFX sets | 4 |
| UI / portraits / icons | 8 |
| **Total new art entries** | **63** |
| Audio reserve (not listed) | 13 |
| **Chapter manifest total vs ≤80 cap** | **76 (4 contingency)** |

Priority split: **P0 31 · P1 24 · P2 8** (= 63, counted from rows).

Env family map (12 families for the sub-cap; ground+buildings+props+
vegetation = 40 sprites): ① Aldenmere marble ground (G1,G2,G5) ② plaza/
road ground (G3,G4,G8) ③ corruption ground (G6,G7) ④ gate complex
(B1,B2,B4,P1,P2) ⑤ capital ruin shells (B5,B6,B7,P5,P6) ⑥ outer-district
reuse (B8,B9,B10,P9,P10,P11) ⑦ sanctuary (B3) ⑧ grave rows / mourning
(P3,P4,P7) ⑨ relic trade (P8,P12,P13) ⑩ domestic ordinary life
(B11,B12,P14) ⑪ reclaim vegetation (V1–V6) ⑫ heraldry/route dressing
(reuse-led; new work only as B1/B2 banner states). A 13th family starting
in C2 is a cap breach, not a naming choice.

---

## 1. Ground (8) — seamless 512×256 diamonds, pivot centre, no key (edge-to-edge)

| # | Asset | Lore look | Variations | Key | Where / priority |
|---|---|---|---|---|---|
| G1 | `aldenmere_ground_marble_plaza` | Grand-plaza marble paving [Canon]: large pale warm-white slabs in formal geometry, gold-vein remnant, moss in seams, mourner-worn polish on the processional centre line, cracks radiating from old impacts. Capital grandeur at foot level; brighter and more ordered than any Ch.1 ground. | Clean / cracked / grass-in-seams states; plaza-centre medallion ring as separate decal state, no heraldry inlay, no readable inscription | — (tile) | Broken plazas, gate approach · **P0** |
| G2 | `aldenmere_ground_marble_street` | Inner-street marble setts [Derived]: smaller worn setts, cart-polished wheel lines, drainage channel edge, dust and rubble grit in joints. A street that was maintained by a city and now isn't. | Intact / sunken / rubble-strewn; drain-channel edge strip | — (tile) | Inner streets · **P0** |
| G3 | `aldenmere_ground_outer_track` | Outer-district packed earth over buried paving [Derived]: pale dirt, marble slab corners breaking through, cart ruts, straw/ash flecks from camp life. Scavenger reuse written into the ground. | Dry / rutted / slab-breaking-through | — (tile) | Outer districts, Tomas cart-rut route · **P0** |
| G4 | `aldenmere_ground_boss_road` | Gate road under the Widow [Canon beat]: formal marble road, quiet desaturated centre so falling-masonry telegraphs own the colour, radial cracks, old impact pits from previous falls, dust fans. The road is the weapon; the floor must say so before the fight. | Pre-fight (old pits) / post-fight (fresh debris field, dust settled) | — (tile) | Gate-Widow arena road · **P0** |
| G5 | `aldenmere_ground_grave_rows` | Named grave-row earth [Canon quest]: dark tended soil in ordered rows, pale marker-stone bases, white/yellow flower flecks, grass between rows. Ordered mourning, not a spooky graveyard; no purple. | Tended rows / disturbed rows (stones prised, soil churned) / restored rows (flowers planted) — quest states | — (tile) | Grave rows, outer districts · **P0** |
| G6 | `aldenmere_ground_gate_pool` | Gate-shrine corruption pool surface [Canon]: glossy dark purple, lighter violet swirls, marble rim stained and cracked, scorched edge where pool meets shrine stone. The pool that animates the Widow; overwriting, not magic water. | Full pool / drained-aftermath (stained marble, dead violet residue, grass first shoots) | — (tile) | Gate shrine · **P0** |
| G7 | `aldenmere_ground_inner_pool_edge` | Inner-street pool ecotone [Derived]: corruption creeping over marble setts, violet veins in joints, dead grass wisps, transition band to clean street. Distinct from Ch.1 battlefield pools by the marble it is eating. | Creep edge / deep centre (near-black purple, violet veins) | — (tile) | Inner streets · P1 |
| G8 | `aldenmere_ground_cistern_water` | Capital cistern/drain water [Proposal]: clear blue-green still water over marble bed, foam flecks, fallen leaves, light shaft sheen. Ordinary-life water infrastructure the outer districts still use; clean, no purple sheen. | Still / rippled; marble bed visible / leaf-covered | — (tile) | Cistern court, drain channel · P2 |

## 2. Buildings / structures (12) — pivot bottom-front footprint

| # | Asset | Lore look | Variations | Key | Where / priority |
|---|---|---|---|---|---|
| B1 | `aldenmere_gate_grand_open` | The grand gate, lock opened [Canon]: Ch.1 sealed gate (B15) now passable — marble arch, faded navy banners with small red crosses, corruption staining only at base, one door leaf fallen/ajar, mourner offerings at the threshold. Diegetic lock with a visible cause, opened by story, never an invisible wall. | Sealed (Ch.1 reuse state) / opened / post-boss (offerings renewed, banners replaced) | Magenta `FF00FF` (marble/navy, no purple subject) | Aldenmere entrance · **P0** |
| B2 | `aldenmere_gate_bell_tower` | Cracked gate bell in its marble bell-frame [Canon]: monumental bell, visible crack, frayed rope, pigeon roosts, navy cloth remnant. The Widow tolls it; the bell must read as landmark from the outer districts (navigation) and as threat in the arena. | At rest / tolling swing frames / post-boss silent (rope cut/tied, flowers) | Magenta | Gate complex landmark · **P0** |
| B3 | `aldenmere_sanctuary_approach` | Approach sanctuary [Derived, decision-gated — see ledger]: Ch.1 sanctuary language (white marble, gold, floating white crystal over basin, one navy cloth) set into a capital wall niche, tended by outer-district hands, white flowers. Safe radius readable at a glance; Seraphine warmth as light only. | Untended (arrival) / tended (discovered/rested) | Magenta (white crystal/marble, no purple) | Outer-district approach · P1 |
| B4 | `aldenmere_gate_shrine_corrupted` | Gate shrine, corruption-pooled [Canon]: small marble shrine structure at the gate, basin filled with purple pool (G6), violet veins up the columns, mourner offerings pushed back from the stain. Explicitly **not** a sanctuary node. | Pooled/animated / drained aftermath (stained, offerings returned) | Green `00FF00` (purple must survive) | Gate shrine, boss arena edge · **P0** |
| B5 | `aldenmere_ruin_townhouse_shell` | Capital townhouse shell [Derived]: two-storey marble/plaster facade, arched windows, broken pediment, ivy, roof partly fallen, interior darkness. Modular shell for inner-street frontage; grandeur at domestic scale. | Intact facade / collapsed corner / scavenger-occupied (canvas patch, lantern hook) | Magenta | Inner streets · **P0** |
| B6 | `aldenmere_ruin_arcade` | Broken plaza arcade [Derived]: repeating marble arches, some fallen, vines, rubble at foot, walkable shade line. Plaza circulation + combat cover; tiles end to end as a run. | Standing run / broken run / end pier | Magenta | Broken plaza · P1 |
| B7 | `aldenmere_ruin_dome_hall` | Domed hall shell [Proposal]: cracked marble dome, oculus light shaft, column ring, grass floor inside. Interior-exterior threshold space; no god sigils, no labelled temple identity (canon silent — keep it civic). | Exterior / interior-facing cut state | Magenta | Inner district landmark · P1 |
| B8 | `aldenmere_outer_lean_to` | Scavenger lean-to against marble [Derived]: timber + patched canvas against a capital wall, rope, crates, cooking pot, laundry line. Reuse language: people sheltering in the ruin without owning it. | Occupied / packed-up (post-boss, gate relics gone) | Magenta | Outer camp · **P0** |
| B9 | `aldenmere_outer_relic_stall` | Relic-trader stall [Canon presence]: counter, awning, sorted relic trays (blank tags, no readable text), scales, locked chest. Trade in the capital's remains — ordinary work, not villainy. | Gate relics displayed / post-boss (gate-relic tray empty/removed — canon aftermath) | Magenta | Outer market · **P0** |
| B10 | `aldenmere_outer_church_village_house` | Church-village house, outer districts [Canon presence]: village language (whitewash, timber, terracotta) built against/inside marble shell, herb bundles, tended step. Ordinary-life dressing only; no church regalia, hunt gear or procession props. | Lived-in / shuttered | Magenta | Outer districts · P1 |
| B11 | `briarford_house_alba_ch2_state` | Alba's house, Ch.2 ordinary-life state [Derived]: Ch.1 thatched cottage (B5) re-dressed — herb garden fuller, shared table set for more than two, Nia's things by the door. Nia's place in Briarford shown, not told. Re-dress of a Ch.1 entry = new entry only for the new authored dressing set. | Morning (table set) / evening (lantern hooks lit, emissive later) | Magenta | Briarford hub · P1 |
| B12 | `millow_tomas_stall` | Tomas Reed's Millow stall [Canon quest]: map table, rolled road maps (blank), relic-map board, grain sacks, hand-painted sign board (**blank** in art; any wording is code-stamped only if dialogue/text is authorised). Priced-roads trade, shame underneath. | Grave map displayed / post-quest (grave map gone, sign board changed) | Magenta | Millow · **P0** |

## 3. Props (14) — pivot bottom-front centre unless stated

| # | Asset | Lore look | Variations | Key | Where / priority |
|---|---|---|---|---|---|
| P1 | `aldenmere_prop_mourner_offerings` | Gate mourner offerings [Canon]: white flowers, small candles in jars (unlit in day variant), folded cloth, smooth touch-stones at the gate threshold. The hands that wore the Widow's face smooth, made visible. | Fresh / weathered / post-boss renewed | Magenta | Gate threshold · **P0** |
| P2 | `aldenmere_prop_fallen_masonry` | Fallen masonry block set [Canon beat]: cracked marble blocks, dust fans, broken cornice piece — the Widow's ammunition, pre-placed as arena dressing and spawned as strike debris. Sizes graded so telegraph shadow + block read as one threat. | Small / large / cornice; resting / fresh-fallen dust state | Magenta | Boss road, inner streets · **P0** |
| P3 | `aldenmere_prop_grave_marker_named` | Named grave marker stone [Canon quest]: rounded pale stone, carved name panel (**blank** in art), white flowers at base. One stone = one person; the quest is about names, so stones must read individual, not generic. | Upright tended / prised-out fallen / restored with flowers | Magenta | Grave rows · **P0** |
| P4 | `aldenmere_prop_grave_marker_carried` | Carried marker stone [Derived]: same stone as P3 in carry presentation (cloth sling, dust) for the return verb; heavy, awkward, respectful. Quest item sprite, pivot centre. | Slung / set-down | Magenta | Tomas quest carry · P1 |
| P5 | `aldenmere_prop_statue_plinth_empty` | Empty statue plinths [Derived]: marble plinths whose statues are gone/fallen, mourner polish on edges, ivy. The capital's missing wardens; foreshadows the one that still stands. | Clean empty / rubble-strewn / offering-topped | Magenta | Plaza, gate approach · P1 |
| P6 | `aldenmere_prop_fallen_statue` | Fallen warden statue (not the Widow) [Proposal]: broken marble figure lying in grass, face intact but weathered, flowers in the crook of an arm. Contrast piece: this one rests; the Widow doesn't. No loot glint. | Grass-grown / recently disturbed | Magenta | Inner plaza · P2 |
| P7 | `aldenmere_prop_widow_grave_marker` | The Widow laid down [Canon aftermath]: the statue at rest as grave marker — monumental marble figure laid along the road edge, face smooth, flowers, navy cloth, pool stain fading. Not looted, no trophy presentation. Post-boss world-state swap for the boss sprite. | Fresh-laid (dust, rope marks) / tended (flowers, swept) | Green (fading purple stain must survive) | Gate road aftermath · **P0** |
| P8 | `aldenmere_prop_relic_tray` | Sorted relic tray [Derived]: tray of capital fragments — marble chips, gold fittings, banner cloth scraps, blank tags. What scavengers sell; gate-relic subset visually distinct (gate-marble + navy) so its post-boss absence reads. | Full tray / gate relics removed | Magenta | Relic stalls · P1 |
| P9 | `aldenmere_prop_scavenger_cart` | Scavenger handcart [Derived]: loaded with marble fragments, rope, tools, canvas cover; wheel ruts match G3. The Tomas quest's rut trail ends at carts like this. | Loaded / empty / abandoned (confrontation scatter state) | Magenta | Outer districts, grave rows · P1 |
| P10 | `aldenmere_prop_camp_cooking` | Outer-camp cooking set [Derived]: tripod pot, bread board, bowls, bench — shared-table language at camp scale. Ordinary life in the ruin; food simple and handmade. | Cold / steaming (steam separate sprite) | Magenta | Outer camp · P2 |
| P11 | `aldenmere_prop_laundry_line` | Laundry line between columns [Derived]: undyed/cream cloth, one navy piece maximum, strung marble-to-timber. Domestic claim on monumental space; gentle motion frames. | Still / breeze frames | Magenta | Outer districts · P2 |
| P12 | `aldenmere_prop_map_table` | Road-map table [Derived]: table with blank parchment maps, compass rose motif only (no readable text, no invented place names), weights, rolled maps. Tomas's trade made physical. | Maps spread / rolled/packed | Magenta | Millow, outer market · P1 |
| P13 | `aldenmere_prop_crystal_material` | Crystal material reward [Derived]: small white crystal shards in a cloth pouch — Tomas's hoarded crystal material given up as quest reward. White = Elyra's crystal language; countable shards, no gem-loot sparkle cliché. | Pouch closed / open | Green (white shards + cloth; magenta would fringe white) | Quest reward, inventory-adjacent · P1 |
| P14 | `briarford_prop_shared_table_ch2` | Shared table, Ch.2 state [Derived]: Ch.1 table (P23) with more bowls, Nia's herb pouch, recipe note board (blank), mended bench. The home/table want, one chapter on. | Set for meal / cleared with recipe board | Magenta | Alba's / Briarford · P1 |

## 4. Vegetation (6) — pivot trunk/base front, no ground patch

| # | Asset | Lore look | Variations | Key | Where / priority |
|---|---|---|---|---|---|
| V1 | `aldenmere_veg_plaza_tree` | Plaza tree through marble [Derived]: great gnarled tree rooted in cracked plaza paving, clustered leaf masses, yellow-green top-left, blue-green shade, roots lifting slabs. Nature reclaiming the capital's formal geometry. | Full canopy / sparse | Magenta (foliage — never green key) | Broken plaza · **P0** |
| V2 | `aldenmere_veg_column_ivy` | Capital ivy overlay [Derived]: climbing ivy/vine piece sized for marble columns/arches, leaves + tendrils, transparent gaps, white flower flecks. Modular overlay, Ch.1 V9 language at capital scale. | Dense / sparse / flowering | Magenta | Ruin shells, arcade · P1 |
| V3 | `aldenmere_veg_grave_flowers` | Grave-row flowers [Canon quest]: white/yellow flower clusters, planted rows, small stones. Planting verb + restored state; gentle, tended, never spooky. | Planted row / single cluster / scatter | Magenta | Grave rows · **P0** |
| V4 | `aldenmere_veg_pool_dead_reeds` | Corruption-edge dead vegetation [Derived]: pale dead reeds/grass at pool rims, violet-stained bases. Life withdrawn at the pool edge; lush green never inside corruption. | Reed cluster / dead grass tuft | Green (violet stain must survive; subject mostly pale) | Pool rims · P1 |
| V5 | `aldenmere_veg_cistern_moss` | Cistern moss/fern [Proposal]: moss cushions and ferns on wet marble, dripping edge. Capital water infrastructure still alive. | Moss cushion / fern cluster | Magenta | Cistern court · P2 |
| V6 | `aldenmere_veg_herb_garden_ch2` | Herb garden, Ch.2 growth [Derived]: Ch.1 herb bed (V6) fuller — clustered herbs, tiny white/purple natural flowers (small, not corruption), plank edging, watering can, Nia's tended row marked by a small stone. Her healer's-place want (§28.4) shown in work. | Spring growth / harvested row | Magenta | Alba's garden · P1 |

## 5. Characters (6) — identity-locked, same style family/scale, pivot feet centre

Sprite sets = idle/walk 4-direction + action poses as one entry each.
Per-character consistency is a hard rule; side-by-side check before batches.
Existing Ch.1 sets (Elyra body, Nia, Maren, Alba, Repairer, Trader,
villagers) are reused — only new pose/state sets are listed.

| # | Asset | Lore look | Variations | Key | Priority |
|---|---|---|---|---|---|
| C1 | `char_elyra_sword_poses` | Elyra Sword-form pose set [Canon §27/§32]: C Battlefield Wanderer hood-off identity lock (white bob, red eyes/gems, thin gold halo, round gold ear units, tattered black cloak, purple scarf/lining only, black armour dress, mechanical gloves/boots) in wide-arc Sword basics, Cinder Halo release/reassemble, Emberfall/Forgeheart poses. **Shards not baked in** (C2). Hands guide, never grip. | Basic 3-hit poses / Cinder release / shield-dome stance / hurt/down (reuse Ch.1 where identical) | Green (purple scarf + white hair must survive) | **P0** |
| C2 | `char_elyra_shards_sword` | Sword shard arrangement set [Canon §32]: countable discrete white shards — 7 blade + 2 guard cluster + 3 orbit, visible gaps, idle-white, Ember-orange edge-light frames for skills only; morph travel frames Dual↔Sword (break apart → orbit → reassemble, 0.35 s); Cinder ring state (9 in ring + 3 orbit). Freeze-frame countable or it fails; never solid blade/hilt. | Idle arrangement / swing arcs / morph frames / Cinder ring / reassemble | Green (white shards; magenta fringes white) | **P0** |
| C3 | `char_nia_ch2_poses` | Nia Ch.2 pose set [Canon §28.4]: brave village girl, practical Briarford clothes, herb pouch — ordinary-life poses (carrying, gardening, market), small-risk pose (stepping in for someone else), shielded-under-masonry pose for the Cinder beat (frightened, not passive: braced, holding someone/something). No princess/church dress; she is not a damsel prop. | Ordinary life / risk step-in / shielded brace / relief | Magenta | **P0** |
| C4 | `char_tomas_reed` | Tomas Reed [Canon, demoted one-scene]: Millow relic-map trader, priced-roads patter cracking into shame — travel-worn coat, map tubes, coin pouch, evasive idle, confession slump, stone-carrying and flower-planting poses for the quest. The chapter's one newly speaking figure; **art only, text quarantined**. | Stall patter / evasive / carrying stone / planting | Magenta | **P0** |
| C5 | `char_scavenger_outer` | Outer-district scavenger, silent ambient [Derived]: work clothes, rope, pry bar, marble-dust apron; mixed-species variants within the set (human + beastfolk + artificial-being repairer silhouettes — minorities normal, free people). No speaking role; scatter/flee poses for the grave-row confrontation (they scatter, no required fight). | 3 silhouettes / work / scatter | Magenta | P1 |
| C6 | `char_relic_trader_outer` | Relic trader, silent ambient [Derived]: stall-keeper with scales, tag bundle, locked-chest key; church-village neighbour variant in simple robes/apron (ordinary life, no regalia). No speaking role in Ch.2 prep. | Trader / church-village neighbour | Magenta | P2 |

## 6. Enemies / boss (5) — pivot feet centre, purple corruption distinct from white crystal

Cap: ≤2 new base families. E1/E2 shapes are **[Proposal]** (canon fixes
roles/threat/telegraph law, not these bodies); family mapping must be
recorded at brief so Ch.1's unmapped role→family debt (doc 06 §6.2 Q-0)
is not repeated. Reused Ch.1 families (remnant soldier, husk, rusher,
shield, caster, bruiser as mapped) fill packs; ≤6 live, ≤3 telegraphs,
attack tokens 2 standard, telegraph floor 0.45 s, drawn = strike.

| # | Asset | Lore look | Variations | Key | Priority |
|---|---|---|---|---|---|
| E1 | `enemy_marble_gate_husk` | **New family 1 — shield/front-line** [Proposal]: remnant soldier fused into cracked gate-marble armour, tower-shield slab of plaza marble, purple seams in the cracks, faded navy cloth remnant small. Teaches wide Sword arcs + Cinder knockback/interrupt; slow advance, masonry-slam telegraph. Ember-weak / Radiance-neutral tuning proposal (weakness play rewards the new form, never requires it). | Advance / slam windup / staggered (interrupt) / death dissolve; rare variant state (subtle glow + shape cue, no marker) | Green (purple seams) | **P0** |
| E2 | `enemy_pool_crawler` | **New family 2 — swarm** [Proposal]: low corrupted crawler from inner-street pools, glossy purple carapace, marble-chip shell plates, fast scuttle, lunge telegraph. Teaches Cinder Halo's defensive AoE against being surrounded; pack filler under threat budget (≤2 same-answer). | Scuttle / lunge windup / death; rare variant state | Green | P1 |
| E3 | `boss_gate_widow` | **Gate-Widow of Aldenmere** [Canon §25.1]: monumental corrupted marble gate-warden statue, **face worn smooth by mourners' hands** (featureless, polished), purple pool-veins up the legs/torso, cracked bell-rope in one hand, other hand raised to bring masonry down. Poses: dormant shrine statue, toll, masonry-call, sweep, stagger, laid-down transition (→ P7). Phase damage states 66%/33% (cracks deepen, veins brighten — never gore, never loot). Not a god/dragon/remnant copy. | Dormant / toll / call-masonry / sweep / stagger / phase states | Green (purple veins + pale marble) | **P0** |
| E4 | `enemy_remnant_inner_variant` | Inner-street remnant variant [Derived]: Ch.1 remnant soldier re-dressed for Aldenmere — marble-dust armour, plaza-banner cloth remnant, pool-stained greaves. Variant entry (counts against contingency if promoted standalone; family = Ch.1 remnant, not new). | Inner-street dress / pool-stained | Green | P1 |
| E5 | `vfx_boss_falling_masonry` | Falling-masonry strike set [Canon beat]: telegraph shadow disc (drawn = strike), falling block frames, impact dust burst, debris settle. Anticipated, readable, ≥0.45 s floor (big-hit band 39–60 ticks); the Nia-protection beat uses this exact language so the player learns it before it matters. Counted here as boss deliverable, not a 5th VFX set. | Shadow telegraph / fall / impact / settle; single + volley | Green (danger red/purple telegraph) | **P0** |

## 7. VFX sets (4 — at sub-cap) — separate transparent PNGs, no baked ground shadow

Telegraph rule: drawn shape = strike shape, shape/value/motion readable at
phone size, grayscale-safe backup cue, ≥0.45 s floor; player VFX never
obscures enemy telegraphs (budget per form, §27.4).

| # | Asset set | Lore look / members | Variations | Key | Priority |
|---|---|---|---|---|---|
| F1 | `vfx_sword_ember` | Sword/Ember set [Canon §27.3]: wide basic slash arcs (white shard trails, Ember-orange edge only), **Cinder Halo** ring (9 discrete white shards, orange edge, knockback burst, shield dome read over Elyra + protected ally), Emberfall Cleave cone + burning line (3 s), Forgeheart Aegis shard dome (2.2u, burst on break/expiry). White core always; orange is edge-light, never crystal colour. | Basic arcs ×3 / halo ring + burst / cleave + burn line / aegis dome + burst | Green (orange/white; magenta fringes white) | **P0** |
| F2 | `vfx_form_switch` | Form-switch set [Canon §27.1/§32]: morph travel streaks Dual↔Sword (shards break apart, orbit, reassemble, 0.35 s), switch-denied cue (cooldown/ult-lock — HUD-readable, not a punishment flash), unlock assembly burst for the mid-fight Sword birth (shards leave for halo, reassemble into Sword). Countable shards in every frame. | Morph streaks / denied cue / unlock burst | Green | **P0** |
| F3 | `vfx_gate_widow` | Gate-Widow set [Canon]: bell-toll shockwave ring (shape cue, not colour alone), corruption pool surge/tendrils at shrine, masonry-call dust from above, stagger crack burst, laid-down settle dust + pool drain. Purple = corruption; bell ring is dust/pressure, never Ember-orange, never white-crystal. | Toll ring / pool surge / call dust / stagger / settle | Green | **P0** |
| F4 | `vfx_aldenmere_ambient` | Aldenmere ambient set [Derived]: dust motes in plaza light, pool pulse/tendril overlay (inner streets), cleansing sparkle (corruption dissolving toward petal/grass), sanctuary resonance reuse-state for B3, grave-flower plant sparkle (small, earthy). Renewal, not holy explosion. | Dust / pool pulse / cleanse / plant | Green (purple members) / magenta (dust-only frames) — record per frame | P1 |

## 8. UI / portraits / icons (8) — screen-space, key n/a, still `variant: day`

| # | Asset | Lore look | Variations | Key | Priority |
|---|---|---|---|---|---|
| U1 | `ui_form_button_sword` | Form button, first real appearance [Canon §27.1]: orbiting white shards icon (never solid weapon silhouette), Dual/Sword state faces, 1.0 s switch-cooldown sweep, denied state. Hidden until Ch.2 unlock — this entry is its debut. | Dual face / Sword face / cooldown / denied | n/a (direct transparent) | **P0** |
| U2 | `ui_skill_icons_sword` | Sword skill icons [Canon]: Cinder Halo (shard ring), Emberfall Cleave (cone + burn line), Forgeheart Aegis (shard dome); locked states for S2/S3 until AB-2 milestones; cooldown sweeps. Ember-orange accent on dark panel, white shard motif. | S1/S2/S3 + locked + cooldown | n/a | **P0** |
| U3 | `ui_unlock_card_sword` | Sword/Cinder unlock presentation card [Derived]: shard-assembly motif, form name plate (text in code), protection-read composition (ring over a sheltered silhouette — no Nia likeness required). Staging only; no dialogue text in art. | Card frame / shard motif | n/a | P1 |
| U4 | `ui_portrait_tomas` | Tomas Reed portrait [Derived]: identity-locked to C4, patter + shame expression range. Portrait art only; no lines authorised. | Neutral / evasive / ashamed | n/a | P1 |
| U5 | `ui_portrait_nia_ch2` | Nia portrait Ch.2 range [Derived]: identity-locked to Ch.1 C3 — ordinary-life warmth, risk, frightened-brace, relief. Same face/clothes family as Ch.1. | 4 expressions | n/a | P1 |
| U6 | `ui_map_aldenmere` | Aldenmere map fragment [Derived]: outer districts, gate, broken plaza, inner streets, grave rows in warm marble/green/navy route language; discovered-only markers, no icon vomit, no readable place-name text in art. | Fragment / discovered-marker states | n/a | P1 |
| U7 | `ui_bestiary_gate_widow` | Bestiary entries Ch.2 [Derived]: Gate-Widow, marble gate husk, pool crawler silhouettes + weakness/resistance icon language (Ember/Radiance), region + named spawn areas (never pinpoint, no defeat counts — Q190/Q191). Outside-combat only. | 3 entries | n/a | P2 |
| U8 | `ui_quest_icons_ch2` | Quest/journal icons Ch.2 [Derived]: grave-marker, flower, map, bell motifs small; journal is memory, not loot log. No text in art. | 4 motifs | n/a | P2 |

---

## Reused from Chapter 1 (not new entries — re-dress only as listed above)

Ground G1–G20 (battlefield/village/pool/stream families), buildings
B1–B14 (shrines, Briarford/Millow/Veywatch), props P1–P26 (columns,
banners, war remains, village dressing, shared table, carry pot), vegetation
V1–V11, characters C1–C10 base sets, enemies E1–E6 families (as mapped by
Q-0), VFX F1–F12 members (Dawnbrand, dash, hit, sanctuary, telegraph
circle/cone/line/ring/signature, cleanse), UI U1–U14 (HUD, dialogue box,
portraits Elyra/Maren/Alba, journal, West map, sanctuary menu, title/icon).
Aldenmere vista (Ch.1 B16) is **retired as backdrop** once the city is
walkable — replaced by B1/B2/B5–B7 geometry, not kept as a second copy.
Sealed gate (Ch.1 B15) becomes B1's sealed state, one canonical asset.

## Not in Chapter 2 (do not make yet)

Scythe/Void (Ch.4), Umbral Lance, ultimates/Eclipse Requiem (Ch.8),
Corruption Severance (Ch.3), Ashwing (Ch.3/Ch.9 optional), church hunt
cast/Vey speaking art (Ch.3 pressure), Selene/Corvin, Seraphine figure,
Ashkar figure/brand/hunt-sign, South/East/North/Center sets, Aldenmere
deep-inner/royal interiors beyond B7 shell, night/emissive variants
(manifest rows later), side-camera art (parked), any Ch.2 dialogue text,
portrait dialogue staging, or journal/codex wording (not authorised).

## Build order (prep only — nothing generated, Ch.1 gate first)

1. **Paper first (allowed now):** AB-2 Skill 2/3 progression spec, C2
   chapter brief + cap ledger freeze, enemy role→family mapping (Q-0
   debt), sanctuary decision (B3), greybox plan (prep report).
2. P0 spine when C2 production is authorised: G1–G6, B1/B2/B4/B5/B8/B9/B12,
   P1–P3/P7, V1/V3, C1–C4, E1/E3/E5, F1–F3, U1/U2.
3. Convert each: per-asset key colour (row above), combined pixfix chroma
   + despill/choke, trimmed transparent PNG, pivot, `variant: day`
   manifest row, lossless import, sorting walk-test, freeze-frame
   countable-shard check for C2/F1/F2, telegraph drawn=strike check E5/F3.
4. Compose Aldenmere greybox→art in Blazium, real-renderer capture,
   independent QC (makers never self-QC). P1/P2 only after P0 look passes.
   Screenshots to Neonyne only on ask (master ruling 1).
