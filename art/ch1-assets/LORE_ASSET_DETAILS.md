# Eclipsia — Lore Asset Detail Pack (all teams)

> **Historical candidate/spec description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Elyra appearance wording below (incl. mechanical gloves/armour dress) is not the current lock.

Date: 2026-12-27 · Writers/continuity support · Status: **working detail
pack, not canon, no entry final, nothing here authorises generation,
building Chapter 2 ahead of Chapter 1, dialogue beyond Chapter 1, or
publishing.**

Sources read: canon `~/workspace/ruinlight-design/gdd-canon.md`
(esp. §7.2.1 Exodus, §7.3.1 regions, §7.5–7.6 West, §9 species,
§10–11 gods/entity/corruption, §13–14 Nia/Maren/church, §16 sanctuaries,
§17.1 Ch.1 boss, §25.1 Gate-Widow, §26 Elyra, §27 forms, §28.4 Nia,
§30 open world, §31 Second Bowl/speaking ledger, §32 shard law);
`ASSET_LIST_CH1.md` incl. its lore look bible (116 entries);
`your_files/ch2-assets/ASSET_LIST_CH2.md` (63 new art entries, prep only);
spot visual audit of on-disk candidates named in §14. Master process
authority remains `~/workspace/Eclipsia-Godot/docs/MASTER_AGENT_INSTRUCTIONS.md`.

## How to read the labels

- **[Canon]** — settled in canon or in the two asset lists' canon-derived
  bible. Do not contradict it in a prompt, sprite, manifest or scene.
- **[Working design]** — material / wear / dressing / staging detail where
  canon is silent. It is a *proposal for how a thing looks*, never a new
  story fact, name, symbol meaning, species trait, reveal or dialogue.
  Any fix in §14 is **[Working design]** unless it simply restores a
  **[Canon]** rule already written in the lists.
- **[Do not]** — a hard visual stop. If a generation produces it, reject
  the generation; do not clean around it or explain it away in lore.

Where this pack and canon conflict, canon wins. Where this pack and an
asset list conflict, flag it to continuity instead of silently picking
one — §14 already lists the known cases.

---

## 1. The one-paragraph world every asset must agree with

**[Canon]** Peoples once lived mixed in Threnos/Center, fled outward
after Aevon's sacrifice and death, built post-Exodus capitals
(Aldenmere West, Kharum South, Karadun East, Lirathen North), then fought
resettlement wars over land, resources, blame and the gods. Species
concentrations are real but **never exclusive** (dragons' Eastern
mountain concentration is the one confirmed exception, still not
absolute); minorities, mixed families and travellers exist everywhere,
and artificial beings — built by ancient humans with divine technology —
are **free people with homes and families, not Elyra's siblings,
predecessors, prototypes or servants**. The eight lesser gods once
worked under Aevon in one order and scattered as individuals; there are
no Protector/Purist armies, uniforms or faction colours. The church
worships **all gods as a pantheon**, grew out of exodus shrine-keeping
(registers, burials, waystation kitchens, truce mediation), and is split
three ways over Elyra only later (protect / hunt / use). Corruption is
the outside entity overwriting the world, not an element. Elyra's
creator/motive truth is finale-gated; nothing in Ch.1–2 art may confirm
it. Death-to-sanctuary is gameplay only and must never be referenced
in-world.

**Visual consequence:** every scene is *shared life, interrupted* —
mixed stonework, repaired shared roads, communal food, tended graves,
minority presence as ordinary neighbours — never a species-pure theme
park, a faction-uniform diorama, or a ruin with nobody living next to it.

---

## 2. Universal symbol, colour, material and wear grammar

### 2.1 Colour law [Canon]

| Colour | Means | Allowed | [Do not] |
|---|---|---|---|
| White | Elyra's crystal shards/core; sanctuary crystal | Shards (countable, §32), sanctuary basin crystal, white flowers, whitewashed plaster, pale marble (warm, weathered — see below) | White crystal emblems on banners/shields/UI faction marks; white as "church purity" mass; purple-tinted "white" crystal |
| Purple / violet (dark, glossy) | Corruption only | Pools, veins, spikes, seams, corrupted growths; Elyra's **cloth** scarf/lining (matte woven read); tiny natural herb flowers, kept small and clearly botanical | Purple roofs, awnings, doors, UI panels for Elyra, purple crystals for Elyra, lush purple flower fields in safe places, purple in Briarford plaza or Alba's home |
| Navy | West/Aldenmere route + heraldry cloth | **One** banner/cloth accent per prop (see §2.2), route-marker paint band (narrow), faded remnant cloth scrap | Navy roofs/walls/awnings/doors, navy as a village colour scheme, navy masses in UI backgrounds presented as West heraldry |
| Red | Danger / life-sign only | Elyra's eyes/gems; telegraphs; the **small heraldic cross** (§2.2); muted terracotta roof plane; small fruit (apples, poppies) | Red decoration, red crystals, red barn paint, saturated red awnings/banners, red "evil" lighting on Veywatch/church |
| Gold | Halo / sanctuary fitting / Radiance edge | Elyra's thin halo + round ear units; sanctuary fittings; thin inlay lines; Dawnbrand white-gold edge | Gold god-sigils, gold sword/star emblems on banners, gold-trimmed church regalia in Ch.1, treasure/loot gold |
| Ember orange | Sword skill/ultimate edge-light only (Ch.2) | Skill arcs, Cinder Halo edge, burning line | Idle Sword colour, crystal colour, corruption, region wash, forge-glow baked into Ch.1 workshop |
| Green | Living nature reclaiming | Clustered grass, ivy, moss, herbs; blue-green shade side of every asset (upper-left light) | Lush green inside corruption pools; green key background for foliage; "poison green" corruption |
| Warm stone / timber / thatch / clay | Ordinary West life | Limestone, fieldstone, whitewash, dark timber, thatch, muted terracotta, brick, clay pots, woven baskets/sacks | Pristine theme-park cottages, plastic-smooth plaster, uniform new timber |

Original colours are kept (Resurrect-64 is a guide, no hard palette
lock). The law above is about **meaning**, not exact hexes: a colour
that reads as the wrong meaning at phone size fails even if its hex
is "close".

**White-marble caution [Working design]:** marble, whitewash, sanctuary
crystal and Elyra's hair are four different whites. Marble = warm pale
stone with veins, cracks and moss seams; whitewash = matte plaster with
patches; sanctuary/Elyra crystal = bright, faceted, luminous-edged;
hair = soft bob masses. If a viewer cannot tell which white they are
looking at, the asset is not done.

### 2.2 Banner law — navy, small red cross, only [Canon + task ruling]

This is the single most-repeated heraldic rule; apply it literally.

- A West/Aldenmere banner is **navy cloth with one small heraldic red
  cross** — a plain upright cross, small (≤2% of the prop's visible
  area; vivid navy ≤10% of a prop), centred or upper-centred on the
  cloth, readable at gameplay size but never a billboard.
- **Maximum one navy banner per prop/building sprite.** A gate, shrine
  or post gets one banner (or one navy cloth accent), not a matched
  pair, not a row. Symmetry is not an exception. (Existing plural-banner
  entries/assets are flagged in §14, C-02/C-03.)
- **[Do not]** put any other device on the cloth: no gold sword, star,
  sun, feather, crystal, halo, god sigil, letter, rune, border pattern
  that reads as writing, or second cross. The cross is the whole device.
- **[Do not]** add a second red cross elsewhere on the same sprite
  (pediment roundel, door, shield) to "balance" it. One banner, one
  small cross, once.
- Cloth wear tells the place's story **[Working design]**: banner-road
  banners are sun-faded at the fold lines with a frayed hem; battlefield
  banners are torn/snapped; Briarford/Veywatch cloth is mended with
  mismatched undyed linen patches (care, not restoration — the repair
  is the point); Aldenmere gate cloth is faded and dust-greyed, replaced
  only in the Ch.2 post-boss state. The red cross stays legible through
  the wear; a cross worn to invisibility is just navy decoration and
  fails the guidance read.
- Pole/fittings **[Working design]**: weathered timber pole, iron bands,
  rope lashing, small plain finial (wood or dull iron; a gold finial is
  allowed only as a tiny sanctuary-adjacent accent, never a glowing orb).
  No baked ground patch or stone plinth merged into the banner sprite —
  base stones are separate dressing (§14, C-09).

### 2.3 Signs, names and text — blank in art, always [Canon]

- **Every sign, plaque, board, map, tag, grave marker, register, letter,
  recipe note and stall board is blank in the artwork.** No readable
  text, no pseudo-writing squiggles, no runes, no invented alphabet, no
  god sigils, no place-name labels on maps. A blank board with wood
  grain, nail heads, weather streaks and a worn edge is finished; a
  board with "atmospheric" fake letters is a reject.
- Direction is shown by **shape**: arrow boards point, route markers
  carry a carved arrow/notch, map fragments show road/ford/plaza
  shapes and a compass motif only.
- If wording is ever authorised, it is **stamped in code** over the
  blank art (crisp, localisable), never generated into the sprite.
  Chapter 2 wording — including grave names and any stall sign — is
  **not authorised** with Ch.2 dialogue; art teams must not pre-empt it
  by baking names in "so it looks finished".
- Naming beats are story, not signage: Nia names Elyra in Ch.1 before
  the first meal; no asset may show a nameplate, wanted poster, register
  entry or labelled portrait that names Elyra before/without that beat,
  and no journal/codex art may imply knowledge Elyra has not witnessed
  yet (§31 journal rule). UI nameplates are code text over blank frames.

### 2.4 Materials and wear — the four material languages

1. **Capital marble (Aldenmere / old kingdom) [Canon]:** white/pale
   marble, warm cracked limestone, gold sanctuary fittings, classical
   columns/pediments/arches, grand plaza geometry. Aldenmere was built
   copying Threnos's plazas — grief built into architecture. Wear =
   centuries of weather + nature reclaiming: moss in seams, ivy,
   grass in cracks, mourner-polished touch points (smooth, slightly
   darker sheen where hands have touched for generations), fallen
   capitals, sunken setts. **[Do not]** fresh battle scorch everywhere;
   scorch/ash is reserved for crater, arena and corruption fronts.
2. **Village (Briarford / Millow / church villages) [Canon]:**
   whitewashed plaster (patched, hairline cracks, rain streaks under
   eaves), warm fieldstone, dark timber framing, thatch (moss patches,
   uneven ridge) or muted terracotta tile (roof plane only), brick
   chimneys, plank doors with iron bands/rings, clay pots, woven
   baskets/sacks, herb bundles. Hand-repaired and lived-in: a replaced
   plank is a different wood tone, a roof patch is visible, a step is
   worn hollow in the centre. **[Do not]** pristine cottages, matching
   house sets, navy/rose/slate colour variants as "village palette"
   (§14, C-11).
3. **Scavenger reuse (Aldenmere outer districts, Ch.2) [Canon/Derived]:**
   timber lean-tos against marble, patched canvas, rope, crates, relic
   stalls, laundry lines marble-to-timber. People living *in* the ruin
   without owning it. Reuse is competent, not squalid: sorted trays,
   tied loads, mended canvas. **[Do not]** bandit-camp clichés, skulls,
   spikes, loot piles.
4. **Corruption [Canon]:** dark purple/violet glossy pools, veins,
   spikes and seams; unnatural growth, distorted silhouettes, dead/pale
   vegetation at the rim, scorched edge where it meets stone. It
   *overwrites* — marble setts vein and crack, grass dies back, shapes
   stop obeying the place. **[Do not]** elemental reads (fire/ice/
   poison), white/gold/Ember corruption, cute crystals, purple flowers
   as corruption dressing.

**Wear hierarchy [Working design]:** ask "who touched this last, and
did they care?" Tended things (Alba's step, grave stones, sanctuary
steps, shared table) are worn smooth and clean at touch points;
abandoned things (battlefield columns, inner Aldenmere) are weathered
and overgrown; corrupted things are *wrong*, not just old. One asset,
one answer.

### 2.5 Light, shadow, separation [Canon, from both lists]

Upper-left light on every asset, deep blue-green shade right/underside,
neutral midday (not sunset/golden hour). No baked lights, shadows or
ground shadow in the sprite; contact shadow is separate. Each object
is its own transparent PNG; modular parts assemble in-game. Ground
tiles are the only edge-to-edge exception. Elyra ≈112 px tall in game
is the scale anchor; generate large, downscale, never upscale.
`variant: day` is the only manifest variant for now — night/emissive
states are added rows later, not pre-baked glow (normal/emissive *maps*
are a separate production question; see §14, C-12).

---

## 3. Corruption, Seraphine and church — visual limits

| Subject | Show [Canon] | Never show in Ch.1–2 [Do not] |
|---|---|---|
| Corruption / entity | Purple pools/veins/spikes/seams; remnant soldiers replaying the war; distorted growth; dead rim vegetation; cleansing preview = grass/flowers through cracked stone | Entity face/eyes/limbs; Nia-voice/shape mimicry; Aevon corpse; rift "portals" as travel doors in the West; corruption as an element with weakness icons in Ch.1; corruption in Briarford plaza or Alba's home; full-corruption "cure" states (irreversible — severed anchors leave scars) |
| Seraphine (Radiance) | Clues only: warm white-gold light, gold sanctuary fittings, tended white flowers, a slightly-too-warm pool of light at shrines/Alba's table | Seraphine figure, face, wings, feather emblem, labelled shrine to her, star/sun sigil presented as hers, voice/presence effects that confirm protection. Her form/motive/reveal timing are open — art must not close them |
| Church | Ch.1: Alba's quiet village priestess dress + old route banners only; church does not surface. Ch.2: church-village ordinary life in outer districts (houses, neighbours) as dressing | Ch.1: church cast, processions, inquisitor gear, pantheon iconography, hunt orders/posters. Ch.2: hunt pressure, processions, regalia, Selene/Corvin/Vey speaking art (that pressure is Ch.3). Never: single-god church symbols, Supreme-God-only iconography, faction uniforms/colours for protect/hunt/use |
| Gods generally | Domain *traces* in places (Radiance warmth, Ember edge-light on Sword skills); shrine/voice beats belong to later chapters | God figures/faces/brands/hunt-signs in Ch.1–2 (incl. Ashkar noticing Cinder resonance — not a visual beat); invented god sigils on any prop; species = god's property imagery |
| Elyra's origin | Hints: sanctuary resonance, shards answering white-gold light, crater with tiny white crystal flecks | Creator imagery, Aevon likeness, "divine weapon" labelling, design documentation, sibling/prototype artificial beings, human-look low-health reveal (concept candidate only, awaiting Neonyne identity decision — not integrated, not canon) |

**Alba specifically [Canon]:** Sister Alba is a warm, non-political
village priestess of Seraphine. Simple robes + apron, bread/herb basket.
Her kindness is ordinary and practical. **[Do not]** church regalia,
pantheon symbols, halo/star/feather motifs, or a "temple" house. A
house key, herb sprig embroidery or mended apron pocket is
**[Working design]** domestic detail — keep it small and non-symbolic.

---

## 4. Regions — identity guardrails (West now; others are future locks)

Only the West is in production scope (Ch.1, Ch.2 prep). The other
regions are listed so West assets do not accidentally spend their
identity, and so no team pre-builds them.

### 4.1 West — grief and ordinary life [Canon §7.3.1]
Capital Aldenmere (ruined, post-Exodus, white marble/navy banners/
broken plazas, no king); Briarford (Alba, first meal, bread/herb soup);
Millow (farming, feeds Briarford, Tomas trades relic maps for food —
Ch.2 speaking); Veywatch Post (small church scout waystation, not evil,
orders and doubt). Look: warm cracked stone, white marble ruins, navy
banners (§2.2), green nature reclaiming plains/coast/ancient
settlements. Corruption: purple pools + remnant soldiers. Minorities:
beastfolk traders passing through, artificial-being repairers.
After cleansing: grass/flowers through cracked stone — renewal, not
just overgrowth. Full detail in §5–§8.

### 4.2 South — grief is not weakness [Canon; do not build yet]
Kharum Gathering (seasonal clan capital, tents/bones/banners/memory
when clans leave), Thornpaw Camp, Slowriver Hollow, Dustmarket.
Dry badlands + warm forests, amber earth/light, muted river-teal in
water/shade only (never on Elyra). Communal pots, story fires, smoked
fish/spiced roots. Corruption: drought-cracks, thorn beasts.
**West guardrail:** no amber badland wash, clan banners or story-fire
circles in West assets.

### 4.3 East — endurance and pride [Canon; do not build yet]
Karadun Forge-City (terraces, lifts, guild halls, dragon terms at the
high gate — negotiated, never commanded), Emberstep, Liftgate,
Goldspine Roost. Slate stone, ember orange, dragon gold. Corruption:
crystal veins through stone, corrupted dragon-like beings in high
places. **West guardrail:** Ember orange in the West is Sword-skill
edge-light only (Ch.2); no forge-city machinery, guild marks or dragon
imagery in Ch.1–2 West dressing. Ashwing (Ch.3) is a corrupted
grave-wyvern, not a true dragon — no dragon silhouette teasing in Ch.1.

### 4.4 North — memory and letting go [Canon; do not build yet]
Lirathen Archive-City on a frozen lake, Palewood, Exile's Rest,
Tidewatch Shore (human minority presence). Dense forest, snow valleys,
frozen lakes; pale mint/white/deep pine. Preserved berries/fish broth.
Corruption: black ice, memory echoes. **West guardrail:** West pines
(north treeline) are boundary dressing, not North identity; no black
ice, archive or preserved-dead imagery in the West.

### 4.5 Center — personhood and choice [Canon; story-locked]
Threnos, ruined divine capital (original mixed capital), Garden Rows,
Asha's Sanctuary, Crater Market. Ash-white marble, gold, purple;
dead forest, craters, rifts. Mixed survivors incl. artificial-being
families. Ending: memorial/garden, not restored empire.
**West guardrail:** Aldenmere copies Threnos's plazas but is *not*
Threnos — no rifts, dimensional distortion, Aevon imagery or
"divine capital" scale in West assets. The awakening crater is small,
local and unexplained in Ch.1.

---

## 5. West places — what each place must read as

### 5.1 Western Awakening Battlefield [Canon §7.5]
Ancient battlefield near the abandoned kingdom; remains of thousands
implied by reusable non-graphic clusters, never gore. Warm cracked
limestone paving, dirt, broken marble columns/walls, banner poles
(intact on the road, snapped in the field), war remains (rusted
helmets, shield, broken sword in ground, tattered cloth, grass
through), spear clusters, reclaiming grass. Scorch/ash only near
crater, arena and corruption fronts. The crater: cracked warm stone
ring, scorched centre, tiny white crystal flecks, grass reclaiming the
rim — Elyra arrived here, cause unexplained. **[Do not]** fresh corpses,
blood, siege engines, faction shields with invented devices, or a
"battle diorama" of posed skeletons. Grief is in reuse and regrowth.

### 5.2 Sanctuaries — Western Shrine, Briarford shrine, Banner Road point [Canon §16]
White marble + gold fittings + floating **white** crystal over a basin,
**one** navy cloth accent, vines/white flowers; healing/repair/rest/
fast-travel place, safe radius readable at a glance (smooth marble
apron, thin gold inlay rings). Dawnbrand resonance = Radiance
white-gold answering white shards, never purple/red. Western Shrine is
the first sanctuary/resonance place; Briarford's is warmer and tended
daily (flower offerings, lantern hooks, swept steps, no purple).
**[Do not]** blue pool water as the basin read (basin is stone + crystal
light; if water is shown it is clear and still, §14 C-03), star finials,
multiple sigil banners, church-monument scale, respawn/death imagery.
Corrupted sanctuaries exist in canon generally, but Ch.1's two shrines
are safe places; the Ch.2 gate shrine is explicitly **not** a sanctuary
node (no respawn/fast-travel read, ever).

### 5.3 Briarford [Canon]
Alba's village: bread + herb soup, orchard/ford, shared table, ordinary
kindness. Plaza cobbles (warm, foot-polished, moss at edges, **no
purple, no heraldry inlay**), well, market stall (cream + muted rust
awning, bread/herbs/pots/apples — no saturated red mass), inn/common
house (blank hanging sign, wide door, lanterns; travellers/traders, no
tavern excess), cottages, workshop (repair culture, scavenged parts,
no baked forge-glow), east gate (welcoming pillars/lanterns/ivy/white
flowers, one navy cloth — threshold, not fortress), herb gardens,
flower boxes, fences/garden gates. Population is mixed and ordinary;
ambient villagers are silent. **[Do not]** church building as plaza
centrepiece, guard posts, wanted posters, festival bunting in navy/red.

### 5.4 Millow [Canon + §31; Ch.1 branch, Ch.2 Tomas window]
Farming village that **feeds Briarford**: grain, herbs, hay, carts,
repair of scavenged relics. Farmhouse (stone + timber + thatch, grain
sacks, herb drying rack), barn (timber, wide doors, hay loft,
cart-track wear, ivy — **no red barn paint**), wheat, haystacks, repair
bench, handcart route to Briarford. The Millow Repairer is an
artificial-being repairer with a family (Second Bowl, §8) — Millow
must read as *households*, not a single farmhouse prop: **[Working
design]** imply more homes with fences, paths, drying racks, stacked
crates and a second roofline in dressing, within the existing entry
count; do not invent a Millow capital, market square or church.
Tomas Reed trades here but **does not speak in Ch.1 and has no Ch.1
stall/sign asset**; his Ch.2 stall (map table, rolled blank maps,
blank sign board) is prep only. **[Do not]** price boards, map text,
relic-shop signage or a Tomas likeness in Ch.1 dressing.

### 5.5 Veywatch Post [Canon]
Small church scout waystation linked to Captain Vey's later hunt:
**not evil, not a fortress, orders and doubt.** Stone watch
platform/tower, **one** navy banner with small red cross, lantern,
supply crates. Captain Vey does not speak in Ch.1 (or Ch.2 prep); no
scout cast, register, hunt orders or cordon art in Ch.1. **[Working
design]** wear = maintained-but-thin: mended banner cloth, swept
steps, stacked supplies, a bench and cooking pot implying people who
wait and doubt, not a garrison that threatens. **[Do not]** palisade,
spikes, red lighting, inquisitor gear, prison cage, oversized banner,
or inn-like cosiness that erases the watch function (§14, C-07).
The retired `sq_west_veywatch_register` quest gates nothing — do not
build register/banner-mending quest states from it.

### 5.6 Aldenmere — vista/sealed gate (Ch.1), outer/inner districts (Ch.2 prep) [Canon]
Ch.1: vista + sealed grand gate only; diegetic story lock with visible
cause. Marble gate, **one** faded navy banner with small red cross
(§2.2 — plural-banner wording/assets flagged §14), corruption staining
only at the base, mourner offerings at the threshold (Ch.2 state).
Distant silhouette: marble towers/broken domes/plazas in haze,
backdrop only, no walkable detail, no palace glamour, no king imagery.
Ch.2 prep: outer districts *used* (scavengers, church villages, relic
traders, grave rows, lean-tos, stalls), inner streets *held* (remnant
soldiers, corruption pools, marble setts, arcade, townhouse shells,
dome hall kept civic — no god sigils, no labelled temple identity).
Gate-Widow aftermath: statue laid down as grave marker, not looted;
scavengers stop selling gate relics (tray/stall states must show the
absence). **[Do not]** functioning-city crowds, royal banners, throne/
crown motifs, loot glints on statues/relics.

### 5.7 Ford, orchard, graves, banner road [Canon/Derived]
Ford: clear blue-green stream over pebbles, foam flecks, wet gravel,
reeds/cattails, trader pack cart — clean life-giving water, no purple
sheen. Orchard: small apple trees (red = fruit only, small), ladder,
grass. Graves secret: tended rounded headstones, white flowers, small
lantern — gentle mourning, never spooky/horror, **blank name panels**
in art. Banner road: route guidance by banner poles (§2.2), route
markers (narrow navy paint band + carved arrow/notch, moss base),
signposts (blank arrow boards). Guidance is diegetic first; optional
marker/compass is a UI toggle, not world dressing.

---

## 6. Buildings and structures — per-type detail

Pivot = bottom-front footprint; no baked ground patch/plinth beyond the
building's own step/threshold; upper-left light; one navy accent max.

| Type | Materials / colours | Wear / culture detail [Working design unless noted] | [Do not] |
|---|---|---|---|
| Sanctuary shrine | White marble, gold fittings, white crystal, one navy cloth, vines/white flowers | Swept steps, flower offerings, lantern hooks (Briarford), broken pediment + reclaiming ivy (Western) | Star/sun finial, sigil banners, blue pool, church monument |
| Cottage A/B | Whitewash + warm stone, terracotta tile or thatch, brick chimney, plank door | Flower boxes, ivy, patched plaster, firewood, herb bundles by Alba's door; Alba's house is the warmest read in Ch.1 | Rose/slate/navy colour variants, matching sets, pristine plaster |
| Inn / common house | Timber-framed upper floor, stone base, blank hanging sign, lanterns | Wide welcoming door, bench, crates; travellers/traders implied | Tavern excess, readable sign, brewery/barrel-yard read |
| Workshop | Stone ground floor, wide timber doors, shingles, dormer | Dark interior + bench silhouette, herb bundles, scavenged parts, cart wheel | Baked forge-glow, weapon racks, gear-crafting read (no conventional gear) |
| Chokepoint gate | Weathered stone, broken wall, heavy timber doors ajar, one faded navy banner/small red cross | Rubble at foot, visible cause for blocking | Portcullis/fortress read, second banner/cross |
| Village east gate | Stone pillars, lanterns, timber lintel, ivy/white flowers, one navy cloth | Open doors, worn threshold | Fortress gate, guard post |
| Broken wall / terrace wall / steps | White marble (kingdom) or flagstone (village repair), moss, worn lip/treads | Centre polished by feet; hand-laid repair tones differ from original stone | Invisible-wall substitutes with no visible cause |
| Millow farmhouse / barn | Stone + timber + thatch; timber barn, hay loft | Grain sacks, herb rack, cart-track wear, ivy | Red barn paint, silo/modern farm, single-building "village" |
| Veywatch Post | Stone platform, timber, one navy banner/small red cross, lantern, crates | Mended cloth, swept steps, waiting-place domestic traces | Fortress/evil read, hunt gear, register props |
| Aldenmere gate / vista | Marble, faded navy banner(s→one, §2.2), corruption stain at base only | Mourner offerings, haze silhouette, broken domes | Pristine gold doors, palace glamour, multiple crosses |
| Ch.2 ruin shells / arcade / dome hall | Marble/plaster facades, arched windows, broken pediments, ivy | Collapsed corner, scavenger canvas patch + lantern hook states | Temple identity, god sigils, intact city frontage |
| Ch.2 lean-to / relic stall / church-village house | Timber + patched canvas vs marble; stall counter/awning/blank tags/scales/locked chest; village language inside marble shell | Laundry line, cooking pot, sorted trays; post-boss gate-relic absence | Bandit camp, readable tags/prices, church regalia |
| Ch.2 Tomas stall (Millow) | Map table, rolled blank maps, grain sacks, blank sign board | Grave-map displayed → gone state; shame is in staging, not signage | Any baked wording, Ch.1 placement/speaking read |

**Ground (all teams):** warm cracked limestone (battlefield), pale
marble with gold-vein remnant (ruin/shrine pockets only, never village
street), packed dirt with wheel ruts (Millow grain carts), dark garden
soil, clustered grass with white/yellow wildflowers (Briarford living
green), grass-over-stone ecotone (the West in one tile), worn flagstone
road + broken shoulder, plaza cobbles, sanctuary marble with thin gold
rings, ash-stone arena floor with quiet centre for telegraphs, grey ash
transition, cliff-top stratified rock, glossy purple corruption +
near-black deep centre, organic wobbly material seams (no grid edges),
clear stream + wet ford gravel. Ch.2 adds grand-plaza marble, inner
setts with drainage edge, outer track over buried paving, boss road
with old impact pits, grave-row earth (tended/disturbed/restored
states), gate pool + drained aftermath, pool ecotone over marble,
cistern water **[Proposal]**. **[Do not]** heraldry inlay in plaza/
medallion, readable inscriptions in paving, purple in village ground,
lush green in pools.

**Vegetation:** great sage tree (gnarled trunk/roots, clustered leaf
masses, yellow-green top-left, blue-green shade — older than the
village), orchard apple, north pine (colder/darker boundary), dead tree
(corruption front only), flowering bush, herb garden (dark soil rows,
clustered herbs, tiny white/purple natural flowers kept small, plank
edging, watering can), grass tufts, wildflower patches, ivy overlays
(transparent gaps, modular), reeds/cattails, golden wheat + poppies.
No ground patch baked into vegetation sprites. **[Do not]** purple
flower masses, dead trees in safe places, berry/fern/plain variants
spending other regions' identity without a list entry (§14, C-11).

---

## 7. Props — per-group detail

| Group | Detail |
|---|---|
| Crater, columns, rubble, rocks | §5.1/§2.4 marble language; fallen drum = long footprint obstacle/cover; moss tops, cracked rings, grass tufts |
| Banner pole / broken banner | §2.2 exactly; broken = snapped pole, torn navy cloth trailing, splintered wood — route memory fading |
| War remains / spear cluster | Non-graphic: rusted helmets, shield (no invented device; faded navy scrap allowed small), broken sword in ground, tattered undyed/navy pennant strips, grass through. Thousands implied by reuse |
| Corruption spike | Dark purple crystal erupting from cracked earth, violet glow cracks; never white crystal, never a "resource node" with loot read |
| Route marker / signpost | Narrow navy paint band + carved arrow/notch (marker); two blank arrow boards + lantern hook (signpost). No crystal glyph, no text (§14, C-01) |
| Well / fence / garden gate / lamp post | Stone well, timber posts, shingled cap, rope/bucket, moss, clean water glint; uneven fence posts/rails (hand-made, not palisade); garden gate ajar + white flowers (welcome); iron lamp, amber glass (emissive separate later), stone base |
| Market stall / crates-barrels / cart / haystack | Cream + muted rust awning, bread/herbs/pots/apples, sacks; iron-banded barrels, patched crates, grain sack, clay amphora; handcart hay+sacks (Millow→Briarford food route); golden haystack + pitchfork |
| Grave stone | Rounded headstone, **blank** panel, white flowers, small lantern; gentle, tended |
| Shared table / carry pot | §8 — emotional centre; simple handmade food, steam separate |
| Repair bench | Tools, cart wheel, scavenged relic parts, oil lamp; mending culture, not gear-crafting; artificial-being repairer context (§9) |
| Trader cart | Covered goods, hanging herbs, scales, sacks; ford trader presence normal |
| Ch.2 mourner offerings / fallen masonry / grave markers / plinths / fallen statue / Widow laid down | White flowers, candle jars (unlit in day variant), folded cloth, touch-stones; cracked marble blocks graded to telegraph shadow; named markers individual but **blank in art**, carried in cloth sling; empty plinths with mourner polish; fallen statue rests (contrast with Widow), no loot glint; Widow laid down with flowers/navy cloth/fading stain, not looted/trophy |
| Ch.2 relic tray / scavenger cart / camp cooking / laundry / map table / crystal pouch | Sorted fragments + blank tags, gate-relic subset distinct so absence reads; marble-loaded cart matching rut ground; tripod pot/bread/bowls at camp scale; undyed/cream laundry, one navy piece max; blank parchment maps + compass motif only; crystal pouch flagged §14 C-14 |

**Prop culture rule [Working design]:** every prop answers "whose hands,
what work, what meal, what mourning?" A prop that could sit in any
fantasy village unchanged (generic barrel cluster, generic ruin cluster,
generic storage pile) is dressing filler — it must either gain West
specifics (herb bundles, grain sacks, mended navy scrap, marble reuse,
ford/Millow traces) or be cut from the count (§14, C-11).

---

## 8. Food and the Second Bowl [Canon §31]

**Canon shape:** `sq_west_second_bowl` opens in Ch.1 after the first
meal + West opening; it is the one Ch.1 side quest. Alba fed Elyra
before knowing whether she would stay; Elyra carries food to two doors
— the artificial-being repairer family at Millow and the beastfolk
trader at the ford — because the Millow cart is stuck and two
households would miss supper. Naming precedes the meal. The pot is
heavy; care is made physical. No dialogue is drafted in this pack.

**Asset detail:**
- **Shared table (`west_prop_shared_table`)**: long wood table, herb
  soup pot, bread loaves, bowls, benches. Simple, hot, handmade.
  **[Do not]** feast/banquette read: no meat banquet, wine bottle,
  salad-bar spread, fine plates or tavern excess (§14, C-08). Bowls are
  plain wood/clay; bread is round loaves; herbs are green flecks in
  soup and a small bundle, not a garnish display. Steam = separate
  sprite. Ch.2 state: more bowls, Nia's herb pouch, blank recipe-note
  board, mended bench — home continuing.
- **Carry pot (`west_prop_carry_pot`)**: heavy lidded pot, cloth
  handles/wraps, soot-darkened iron, worn rim. It must read *heavy* at
  small size (low, wide, thick lid) — not a cauldron, not a magic item,
  no glow, no emblem. Steam wisp separate; dropping/leaving returns it
  to Alba's kitchen (staging state, not a second pot asset).
- **Two doors**: Millow repairer household (repair bench + family
  presence implied by dressing — extra bowl, small stool, mended tools;
  **[Working design]** do not invent named family members or a second
  speaking character) and ford trader (pack cart, scales, hanging
  herbs). Delivery read = pot + bowl at a threshold, not a quest-marker
  icon in-world.
- **Stuck cart**: the existing handcart needs a stuck/tilted state or
  staging (wheel in rut/mud, load shifted, handles down) **[Working
  design]**; a pristine hay cart does not tell the quest. Completion
  persists table set, trader cart parking, repairer meal placement.
- **Speaking ledger**: Repairer and Trader are the two unnamed newly
  speaking role figures in Ch.1 (quest-scene only, no repeat-bark arc,
  no separate art batch beyond their character entries). Ambient
  villagers stay silent; Tomas/Vey do not speak in Ch.1.

---

## 9. Characters — identity, materials, culture

Same style family/scale for the whole cast; per-character consistency
is a hard rule; side-by-side check on light/dark/battlefield at actual
size before any batch is called production. Sprite set = idle/walk
4-direction + action poses as one manifest entry (Ch.1 list); a single
front pose is a candidate still, not a set (§14, C-10).

- **Elyra [Canon §26/§32]:** C Battlefield Wanderer, hood off/down
  (hood never covers head/face/hair/halo/ear units), short white bob,
  red eyes/gems only, thin gold halo, round gold ear units, tattered
  black cloak, purple scarf/lining only (matte cloth), black armour
  dress, mechanical gloves/boots. Shards are a **separate layer**:
  exactly 12 in the pool (4 large/5 medium/3 small, stable identity);
  Dual Blades = 4+4 arrangements + 4 orbit; Sword (Ch.2) = 7 blade +
  2 guard cluster + 3 orbit; idle-white, Ember edge on skills only.
  Hands guide, never grip; no hilt/grip/solid blade/scabbard; freeze-
  frame countable shards with visible gaps or it fails. **[Do not]**
  blue outfit, red/purple/gold crystals, hood-up, porcelain-mourner/
  A3/v2/v3 history designs, human-look reveal states.
- **Nia [Canon]:** brave, stubborn village girl; practical Briarford
  clothes, herb pouch, expressive poses. She names Elyra; her want is
  to be trusted with the Millow herb run / earn a healer's place
  (shown Ch.1, advanced Ch.2 small risk, Ch.3 shielding — art must not
  pre-stage her death). **[Do not]** princess/church dress, damsel
  posing, matching Elyra palette, adult proportions.
- **Maren Holt [Canon]:** travelling healer **man**, worn coat, herb
  satchel, staff, kind tired face. Suspects from forbidden texts,
  confirms nothing in Ch.1; **no corrupted arm yet** (that permanent
  cost is later, with loss of healing magic and plant-healing after).
  **[Working design]** staff = plain travelling staff with herb bundle/
  pouch ties; satchel = herbs, cloth, small bottles kept mundane.
  **[Do not]** bone/skull staff top, glowing potions, wizard robe,
  youthful pretty-boy read that erases "kind tired", any corruption
  marking in Ch.1–2 (§14, C-10).
- **Sister Alba [Canon]:** §3. Warm village priestess, simple robes +
  apron, bread/herb basket poses. Age/warmth read is **[Working
  design]** within identity lock once approved — keep portrait, sprite
  and Ch.2 house/table states the same person.
- **Millow Repairer [Canon role]:** unnamed, quest-scene only, work
  apron + tools, artificial-being repairer — free person, family/work
  life implied. **[Working design]** artificial-being read must be
  *person-first*: ordinary clothes, apron, hands/face with subtle
  constructed joints/seams at most, family/domestic traces at Millow.
  **[Do not]** robot-servant, Elyra-sibling likeness (no white bob/halo/
  ear units/red gems), exposed machinery spectacle, uniform.
- **Ford Trader [Canon role]:** unnamed, quest-scene only, travel
  cloak/pack/scales; Second Bowl household is a **beastfolk trader**
  (side-quest canon) — species read should be settled in the identity
  sheet, not left as generic "minority" (§14, C-06). Ordinary trader,
  not exotic merchant cliché; no price text.
- **Ambient villagers [Canon]:** woman/man/child, village dress/work
  clothes/simple tunic, basket/tool/bucket/play poses, silent.
  Mixed population dressing across Briarford/Millow/ford: beastfolk
  traders, artificial-being repairers and human villagers as neighbours.
  **[Do not]** region-uniform costumes, species-sorted streets, extra
  speaking figures, children as quest props.
- **Ch.2 prep cast:** Elyra Sword poses (hands guide), Nia Ch.2 poses
  (ordinary life / risk step-in / shielded brace — frightened, not
  passive / relief), Tomas Reed (travel-worn coat, map tubes, coin
  pouch; patter/evasive/carrying/planting poses; **art only, text
  quarantined**), outer scavengers (mixed-species silhouettes, work/
  scatter, silent), relic trader + church-village neighbour (silent,
  no regalia). No Vey/Selene/Corvin/Seraphine/Ashkar figures.

**Species culture guardrails [Canon]:** elves = magical scholars,
dwarves = master engineers, beastfolk = tribal warriors are broad
cultural identities, not per-individual uniforms. In the West, minority
presence is ordinary work/family/travel — never a "token stall" with
exotic goods, never species-exclusive streets or costumes.

---

## 10. Enemies and bosses

Pivot feet centre; purple corruption distinct from white crystal;
telegraph floor ≥0.45 s, ≤6 live, ≤3 telegraphs; drawn shape = strike
shape. Enemy role→family mapping is still unrecorded (doc 06 Q-0) —
roles below are what code/canon name; do not invent families silently.

- **Swarm husk:** small hunched corrupted husk, dark purple growths,
  fast scuttle. Corruption overwriting a living thing; never white
  crystal, never cute.
- **Remnant soldier:** front-line remnant endlessly replaying the war —
  rusted armour, shield + sword, purple seams in cracks, faded navy
  cloth remnant small (shield device, if any, is only the small red
  cross on navy, §2.2 — preferably blank/rusted). Grief as enemy.
- **Rusher:** lean, elongated limbs, lunge poses. Red only as
  telegraph/danger accent in VFX, **not** a red body marking (§14, C-05).
- **Shield remnant:** heavy, tower shield of fused marble/armour, slow
  advance — Aldenmere defence replaying forever. Marble shield carries
  no sigil.
- **Caster:** corrupted caster, floating **dark purple** shards (never
  white, never Elyra-like orbit/halo read), cast poses. **[Do not]**
  hooded church/inquisitor silhouette, gold regalia, Elyra-mirror
  composition (§14, C-10). Corruption mimicking power wrongly should
  read *wrong* — uneven shard sizes, veins into cloth/skin, distorted
  posture — not a rival mage class.
- **Bruiser:** large, purple crystal-plated arms, slam poses, readable
  silhouette; monstrous transformation, not a bigger soldier.
- **Ch.1 boss — corrupted battlefield remnant [Canon §17.1]:** towering
  fused armour/banners/spears, dark purple core, 66%/33% damage states,
  signature attack. Exact design not canon-locked. Banners in the fusion
  obey §2.2 (navy, small red cross, torn) or are undyed scraps — no
  invented standard. The war itself refusing to rest.
- **Ch.2 prep — Gate-Widow [Canon §25.1]:** monumental marble
  gate-warden statue, **face worn smooth by mourners' hands**
  (featureless, polished — no features to read), purple pool-veins,
  cracked bell-rope in one hand, masonry brought down from above.
  Dormant/toll/call/sweep/stagger/laid-down states; phase cracks deepen,
  veins brighten — never gore, never loot. Not a god/dragon/remnant copy.
- **Ch.2 new families [Proposal shapes]:** marble gate husk
  (shield/front-line) and pool crawler (swarm) — shapes are working
  design, family mapping must be recorded at brief. Ember-weak tuning
  is a proposal, never a visual requirement (no orange weak-point paint).

**[Do not]** for all enemies: white crystals, gold holy armour, church
heraldry beyond §2.2, elemental colour-coding (fire/ice/poison bodies),
loot glints, gore, species caricature (corrupted beastfolk/dwarf/elf
bodies must not read as "that species is monstrous" — corruption is the
wrongness, not the people it overwrote).

---

## 11. VFX and telegraphs — symbol discipline

Separate transparent PNGs, no baked ground shadow; player VFX never
obscures enemy telegraphs; readable by shape/value/motion at phone
size with grayscale-safe backup cue.

- **Dawnbrand Arc / Dual slash / dash / hit spark:** golden-white
  Radiance, discrete white shard segments even in motion; dash =
  white shard streak (purple scarf echo, if kept, is a faint matte
  cloth ribbon clearly attached to Elyra's silhouette — §14, C-05).
  Enemy-hit variant keeps purple corruption flecks separate from white.
- **Sanctuary resonance / cleanse-heal:** rising white motes, white-gold
  burst; corruption dissolving toward petal/grass sparkle — renewal,
  not holy explosion, not Seraphine figure/light-being.
- **Corruption pulse:** purple glow creep/tendrils, animated; never
  elemental, never in safe plaza dressing.
- **Telegraphs circle/cone/line/ring/signature:** danger red/purple
  fill + bright edge + shape cue; drawn = strike; safe centre
  unmistakable (ring); signature = largest unique shape/colour cue.
  No decorative red elsewhere diluting them. Falling-masonry set
  (Ch.2): shadow disc = strike, block + dust read as one threat,
  learned before the Nia-protection beat uses it.
- **Ch.2 Sword/Ember + form-switch:** white core always, Ember-orange
  edge only; Cinder Halo = 9 weapon shards leaving into a ring (+3
  orbit), shield dome read over Elyra + protected ally; morph travel
  countable in every frame (0.35 s); switch-denied cue HUD-readable,
  not a punishment flash. Bell-toll ring = dust/pressure shape cue,
  never Ember-orange or white-crystal.

---

## 12. UI, portraits and icons — symbols without lore leaks

Screen-space, readable on light/dark, touch-size safe, `variant: day`.

- **HUD/skill/action/joystick:** crystal-shard motif in white/gold;
  form icon = orbiting white shards, **never solid weapon silhouette**;
  locked skill = not yet resonated (no fake element colours for later
  forms; Form button hidden until Ch.2, debuts as Ch.2 U1). Navy panel
  backgrounds, if used, are UI chrome — **[Working design]** keep them
  desaturated/near-black so they do not read as West heraldry mass or
  spend the banner colour (§14, C-05).
- **Dialogue box/nameplate:** parchment + pale marble frame, thin gold
  rule, advance indicator; name/text are code over blank art. No
  portrait likeness leaks (no Seraphine/god/church-leader portraits in
  Ch.1–2 sets).
- **Portraits:** identity-locked to sprites (Elyra neutral+hurt, Nia,
  Maren, Alba; Ch.2 Tomas/Nia range prep). Same face/hair/clothes
  family; expression range within character, not new designs.
- **Journal/codex:** parchment/marble + gold; quest/codex icons small
  (bread/herb/table, grave-marker/flower/map/bell in Ch.2). Journal is
  memory, not loot log; art must not imply unwitnessed knowledge.
  Bestiary (Ch.2 prep): silhouettes + weakness icon language,
  region/named spawn areas, never pinpoint, no defeat counts;
  weakness icons are tuning proposals until recorded (§14, C-14).
- **Map/markers:** West/Aldenmere fragment shapes in warm stone/green
  with navy route line; discovered-only markers, optional main-quest
  marker/compass toggle, white crystal = sanctuary, navy = route.
  **No readable place-name text in art, no icon vomit.** A flat
  geometric placeholder map is not production (§14, C-10).
- **Sanctuary menu:** rest/repair/reset/fast-travel in white/gold
  crystal language; functions in-world, death-respawn never referenced.
- **Title/icon/splash:** crystal eclipse — white crystal + dark disc +
  thin gold, Eclipsia name (title text is the one authorised wordmark;
  it does not license text elsewhere). No purple crystal, no entity
  face, no red cross in the logo (heraldry stays in-world). App icon
  and title/splash are one entry (U14) — separate duplicate files are
  flagged §14, C-11.

---

## 13. Team checklists (copy into briefs)

**Art / generation:** banner §2.2? signs blank §2.3? colour meaning
§2.1? material language + wear answer §2.4? upper-left light, no baked
shadow/ground patch? one navy accent? shards countable/separate?
species/minority ordinary? no Seraphine/church/god leak §3? key colour
recorded, cut validated fringe/interior = 0, dark/light previews?

**Level / composition:** diegetic gating with visible cause (never
invisible wall)? grief + ordinary life in the same view? Millow reads
as households, Veywatch as waiting post, Aldenmere as warning? route
guidance by landmarks/banners/road before markers? corruption kept out
of plaza/Alba's home, dead vegetation only at fronts? sorting/collision
walk-test at phone size?

**Gameplay / VFX:** telegraph drawn = strike, ≥0.45 s, shape/value/
motion + grayscale cue? player VFX not obscuring telegraphs? form
freeze-frame countable? no gear/loot read on props/rewards? enemy
family mapping recorded, not assumed?

**UI:** blank frames, code text? no unwitnessed-knowledge icons? form/
skill icons shard-based, locked states honest? map discovered-only,
no baked names? portraits identity-locked?

**Continuity / QC (makers never self-QC):** label Canon vs Working
design in the manifest; hash-check duplicates before creating; count
against chapter caps (Ch.1 116 vs ≤100 proposal — P2 defer pool; Ch.2
63 art + 13 audio reserve = 76/80, 4 contingency); status words honest
(candidate ≠ final; final = independent QC + playtest, device where
applicable); screenshots internal real-renderer, to Neonyne only on ask.

---

## 14. Contradiction register — existing assets and lists

Severity: **Blocker** = contradicts canon/list law, must fix before the
asset can be called production candidate. **Major** = misreads lore or
spends scope/caps. **Minor** = naming/count hygiene that will compound.
Every fix is **[Working design]** (restoring an existing canon/list rule
or proposing dressing), **not a canon change**. No fix below invents a
name, symbol meaning, reveal or dialogue. Spot-audit evidence is from
filenames and the images named; a full pixel audit of all ~876 PNGs on
disk under `ch1-assets/` was not done and remains QC work.

### C-01 — Route marker "crystal glyph" (Blocker, list-internal)
Ch.1 P10 description says "crystal glyph"; its own lore look says
carved arrow/notch, and §2.1/§2.3 forbid crystal emblems/invented
sigils on route furniture. On-disk `props/west_prop_route_marker.png`
shows arrows (good) but the navy paint band covers roughly a third of
the prop, far over the vivid-navy ≤10% rule.
**Fix [Working design]:** amend P10 description to arrow/notch only;
repaint marker with a narrow navy band (≤10%), carved arrow, moss base
as separate dressing. Owner: props + continuity (list edit).

### C-02 — Banner device wrong: gold sword sigil, no red cross (Blocker, asset)
`props/west_prop_banner.png` and identical-hash
`batch10/west_banner_pole.png` show a large gold sword-like sigil on
navy, gold border/finial orb, and **no red cross** — direct breach of
§2.2 and of Ch.1 P5's own lore look. This is the banner-road hero prop;
every route read inherits the error.
**Fix [Working design]:** regenerate/repaint as navy cloth, one small
plain red cross, frayed hem, plain finial, no border device; keep one
canonical copy under the list name `west_prop_banner`, delete the
duplicate hash-verified per master ruling (reported, not archived).
Owner: props.

### C-03 — Plural banners + invented star sigils at shrine/gate (Blocker, asset + list)
`buildings/west_shrine_western.png` carries three navy banners with
gold star sigils, a star finial, blue basin pool and purple-tinted
crystals; `buildings/west_aldenmere_gate_sealed.png` carries two
banner crosses plus a third pediment cross, pristine gold doors, and
purple floral masses at the base that read as corruption flowers.
List wording enables part of this: Ch.1 B15/Ch.2 B1 say "banners"
plural against the lists' own max-one-banner rule.
**Fix [Working design]:** one navy cloth/banner per sprite with one
small red cross (shrine cloth may be plain navy accent without cross
only if continuity records it as cloth, not banner — default is §2.2);
remove star finial/sigils; basin = stone + white crystal light, clear
still water only if shown; gate doors weathered marble/timber with
corruption stain at base only, no purple flowers; amend B15/B1 wording
to singular. Owner: buildings + continuity.

### C-04 — Veywatch banner right, building read wrong (Major, asset)
`buildings/west_veywatch_post.png` correctly shows one navy banner with
small red cross — keep that — but the building reads as a cosy
balconied inn/house on a baked stone platform, with no watch-platform
read. §5.5 requires small scout waystation, orders and doubt.
**Fix [Working design]:** raise watch platform/lantern sightline,
reduce domestic balcony cosiness, add supply/waiting traces, separate
platform/ground dressing from the building sprite. Owner: buildings/level.

### C-05 — Colour-meaning leaks in list entries (Major, list)
(a) E3 rusher "red danger accent" on the body vs red = eyes/gems/
telegraph/cross/roof/fruit only. (b) F3 dash "faint purple scarf echo"
risks corruption read at speed. (c) U1 "dark navy panel" spends heraldry
navy as UI mass. (d) V6/Ch.2 V6 purple herb flowers vs purple =
corruption only (lists already caveat "natural, small" — keep the
caveat, enforce size/botanical read). (e) G2 "faint gold vein" is fine
as marble remnant but must not become gold inlay decoration in village
ground.
**Fix [Working design]:** rusher red moves to telegraph VFX only; dash
echo becomes matte cloth ribbon tied to silhouette or is cut; UI panels
desaturate toward near-black; herb purple capped tiny with green
botanical context; gold vein only in ruin/sanctuary marble. Owner:
enemies/VFX/UI/vegetation + continuity list notes.

### C-06 — Second Bowl households under-specified (Major, list)
Canon households are the artificial-being repairer **family** at Millow
and the **beastfolk** trader at the ford. Ch.1 C6 is a single repairer
with unspecified artificial-being read; C7 is a generic "minority"
trader; no family dressing, stuck-cart state, doorstep delivery state
or bowl prop is listed. Risk: robot-servant repairer, generic trader,
quest reads as fetch-pot.
**Fix [Working design]:** identity sheets settle repairer person-first
read (§9) and trader beastfolk read; add dressing states within
existing entries (extra bowl/stool at Millow, cart stuck tilt, pot at
threshold) rather than new speaking characters; record any new sprite
against the Ch.1 cap/defer pool honestly. Owner: cast/props/level.

### C-07 — Millow/Veywatch scale vs canon (Major, list + level)
Ch.1 scope calls Millow/Veywatch "major POI/outpost, not full
settlements" while canon calls Millow a farming village and Veywatch a
small waystation; listed buildings are farmhouse+barn and one post.
Placed alone, Millow reads as one farm, Veywatch as one house.
**Fix [Working design]:** composition dressing implies households/
waiting post (§5.4–5.5) without new settlement entries; level brief
states the read explicitly so greybox does not shrink them further.
No canon change: scope wording should say "village/waystation,
represented at POI scale in Ch.1". Owner: level + continuity.

### C-08 — Shared table feast read + stray cut fragment (Major, asset)
`props/west_prop_shared_table.png` includes bottle, salad/spread bowls
and fine plates (feast/tavern read vs §8 simple bread/herb soup), plus
a stray cloth fragment at the bottom edge (cut artifact). Carry pot
(`west_prop_carry_pot.png`) is correct in read — keep as reference.
**Fix [Working design]:** repaint table to soup pot + loaves + plain
bowls + benches only, steam separate; re-cut with fringe/interior
validation and edge-fragment check. Owner: props.

### C-09 — Baked ground/platform patches (Major, assets)
Banner stone base, route-marker/signpost grass patches, Veywatch
platform, shrine stepped plinth merging building+ground: these breach
separate-sprite/modular rules and will fight ground tiles, sorting and
re-dressing (Ch.2 states especially).
**Fix [Working design]:** split bases/patches into dressing sprites or
remove; shrine steps stay only as the building's own threshold, apron
ground remains G11. Apply the same check to every building/prop before
QC. Owner: buildings/props/level.

### C-10 — Candidate stills vs listed sets; identity drifts (Major, assets)
Cast/enemy/UI folders hold single front stills where lists require
sprite sets (idle/walk/action, expressions, phase states); Elyra holds
16-direction stills where Ch.1 lists 4-direction sets. Spot drifts:
Maren reads young with bone-like staff top and glowing bottles;
caster reads hooded/gold-regalia with stray edge fragments;
`char_elyra_shards.png` shows 8 shards with stray brown fragments at
top — Dual allocation is 4+4+4 orbit (12 pool), so orbit shards and
clean cut are missing; `ui_map_west.png` is flat geometric shapes, not
production map art; Alba's key/leaf details are unrecorded dressing.
**Fix [Working design]:** label all as candidate stills, not sets;
identity sheets (§9) before batch completion; Maren staff/bottles
mundane, caster de-regalia'd, shards re-cut showing full allocation
for the pose, map repainted to §12 or demoted to placeholder-labelled
greybox. Owner: cast/enemies/UI + independent QC.

### C-11 — Unlisted variants, duplicates and cap spend (Major, disk vs lists)
On disk beyond the 116 Ch.1 entries: banner cream/rust variants,
market-stall sage, cottage wall-rose/roof-slate, Millow wall-rose,
fence corner/end/weathered, lamp double, barrel/crates/storage/ruin/
battlefield clusters, signpost short, rock flowers, vegetation
berry/fern/plain, ground worn/full/flip sets, building flip/corner/end
sets, `ui_app_icon` separate from U14, extra VFX resonance-burst/
hit-spark-enemy, batch10 duplicates under non-list names
(`west_banner_pole`, `west_sanctuary_shrine`, `west_village_gate`,
`west_house_cottage`, `west_well`, `west_orchard_tree`…). Ch.1 list is
already 116 vs doc 06 ≤100 proposal; unlisted variants spend the cap
silently and break one-canonical-copy.
**Fix [Working design]:** inventory every on-disk sprite against list
IDs; each variant is either (i) a recorded state inside its entry,
(ii) promoted against cap/contingency with a cut elsewhere, or
(iii) deleted hash/reference-verified and reported. Colour variants
(cream/rust/sage/rose/slate) default to (iii) — they spend colour
meaning (§2.1). Rename survivors to list names. Owner: integrator/QC.

### C-12 — Variant/emissive wording conflict (Minor, list)
Lists say `variant: day` only, night/emissive later; Ch.1 build order
also says "normal + emissive where lit", and disk already holds
`_normal`/`_emissive` maps per cast/enemy/VFX sprite. Maps ≠ night
variants, but briefs will conflate them.
**Fix [Working design]:** list note distinguishing production maps
(normal/emissive) from manifest variants (day only); no baked glow in
day sprites regardless of maps. Owner: continuity/tech art.

### C-13 — Alba's house "candidate" and shrine-point ambiguity (Minor, list)
B5 is "Alba's house candidate"; scope mentions a Banner Road shrine
point while buildings list two shrines; Ch.2 B3 sanctuary is
decision-gated (Banner Road demote vs grandfather). Art/level cannot
lock composition while identity of Alba's home and sanctuary count float.
**Fix [Working design]:** coordinator records Alba's house = B5 (or
names the alternative) and the sanctuary path before B3/Banner Road
work starts; until then label placements candidate. This is a
production decision record, not a canon change. Owner: coordinator.

### C-14 — Ch.2 proposals that must not harden into canon (Major, Ch.2 list)
(a) P13 crystal-material pouch of white shards risks reading as
Elyra's body shards as loot/currency against §32 pool law. (b) E1
Ember-weak + U7 weakness icons are tuning proposals. (c) B7 dome hall
and G8 cistern are **[Proposal]** places — keep civic/ordinary, no
temple identity. (d) E1/E2 enemy shapes are **[Proposal]** families.
(e) Grave-marker names / Tomas sign wording are unauthorised text —
blank art only (§2.3). (f) B10/C6 church-village presence must stay
ordinary-life dressing, not church surfacing.
**Fix [Working design]:** pouch reads as dull crystal *material*
fragments in cloth, visually distinct from Elyra's bright countable
shards, or is replaced by a non-crystal reward dressing if QC cannot
separate them; weakness/dome/cistern/family entries keep [Proposal]
labels in every brief/manifest; no baked names/sign wording. Owner:
Ch.2 prep teams + continuity.

### C-15 — Signpost correct, keep as reference (Pass, asset)
`props/west_prop_signpost.png`: blank arrow boards, lantern hook, no
text/sigil — exactly §2.3 (grass patch at base still splits per C-09).
Veywatch banner (§2.2) and carry pot (§8) likewise pass their lore
read. Record passes so regenerations do not "improve" them into
violations. Owner: QC reference set.

---

## 15. What this pack does not do

No dialogue drafted beyond Chapter 1 authorisation (none drafted here
at all); no new names, places, factions, symbol meanings or reveals;
no canon edits; no generation, integration, publishing or GitHub action.
Proposed fixes are working design for the owning teams and independent
QC. If a team believes a fix needs a canon change, stop and route it
through writers/continuity and the Neonyne gates (canon/identity,
publish/send, spend) instead of baking it into an asset.
