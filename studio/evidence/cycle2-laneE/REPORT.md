# Cycle2 Lane E — Environment missing pieces (CANDIDATES ONLY)

Date 2026-12-29. M2 C1/C2 rejected / C5-C7 held — not integrated, not touched.
No spend/credit/publish/push/delete. Pixel Snapper not used. Raw store PNGs stay out of repo;
scene/greyscale proofs contain real Cainos art = **DO-NOT-COMMIT**, local only.

## 1. Inventory (~/workspace/assets-library) vs Chapter 1 needs
| Pack | Have | Covers |
|---|---|---|
| Cainos Basic v1.2.3 | Grass+stone-path tileset 256², stone ground 256², wall 512², Struct (stairs/arch/walls), 48 Props (graves, statues, fountain 94×72, well, crates, doors, signs, pots, rocks), Plant (3 trees ~79–113×120–139, bushes, grass tufts), separate shadows | Briarford ground/walls/ruins/sanctuary props partly |
| Cainos Icons RPG | 107× 32² icons | UI/items only, no env |
| Epic Interiors V1.3 | 869 PNG interiors/furniture/doors | Interiors only |
| Modular Village Houses | roof thatch/wood, wall, door, window, fence, grass, soil, water 32×32 | Briarford houses partly |

**Missing for Ch1:** crater ash/scorched ground + rim, corruption (purple crystal/overlay/crack/tendril/dead tree),
sanctuary shrine/altar (statues/fountain exist, no altar), Briarford gate+sign, market stall, lamp post,
dirt path (only stone path), bridge segment. Those are what was made.

## 2. Free style-fit search first (web, licence verified on page/search result)
Numbered, fit vs Cainos (muted painterly, NO hard outline, near-flat ground, 32px):
1. **STRONG (paid, not taken):** Cainos Pixel Art Top Down – Village, $29.99 (−25% seen) — same author/style, village buildings/props/terrain. https://cainos.itch.io/ — needs user spend approval; likely best Briarford answer.
2. **OK:** Schwarnhild Basic Caves & Dungeons 32×32 — free standard version implied, commercial/edit OK, no redistribute; BUT licence bans AI tools modifying/deriving for redistribution/public sharing — use-as-is only, pipeline risk. Same author as Modular Houses already owned. https://schwarnhild.itch.io/basic-caves-and-dungeons-tileset-32x32-pixels
3. **CLASH:** Sprikel CC0 RPG tileset (emerald/sapphire saturated), TOKURAVE cozy village (commercial OK), Jstn-1g starter (1px dark outline), Digital Googes cozy (commercial OK), VibeForge Cozy World (free tier non-commercial only), Hi-Bit Caves €5.99 paid + hard edges, Canyon Badlands CC0 but $1.80 + red-rock western. All saturated/hard-outline/cozy vs Cainos muted painterly.
Conclusion: no free pack fits well enough to replace making the missing pieces; download none.

## 3. Style sheet — measured from actual Cainos files (exact hexes)
- Grass ramp: `#8B8632 #7F8226 #787B21 #72751B`(dominant, 49k px) `#656C17 #686F16`
- Stone: `#A2A09A #98968E #94928B #878579`(dominant) `#7B766E #665F58 #645E52 #5C5247`
- Wood/brown: `#63412E #593621 #57341F #4F2913` (+`#8A6A4A` stated mix)
- Shadow: `#311512` separate soft blob, offset down, no hard edge
- Accent cyan in props `#53CEE7` (sparse)
- Outline: **none/full painterly** — selout only via darkest ramp step on lower edges. (1px outline rule applies to characters, not Cainos env.)
- Detail density: ground near-flat (one dominant hex), props soft adjacent-step clusters 2–4px. First pass was too grainy → redone ×2 toward this.
- Scale: 32px grid; tree ≈3×4 tiles, fountain 94×72, statue 37×72. New pieces whole/half tiles.
- Purple corruption = measured extension ramp (same value steps/saturation ceiling, hue-shifted):
  `#D8C2EE #B18FE0 #9B7EB8 #7A5C99 #5C4478 #3E2D55 #2A1E3D`. No red (telegraphs only).

## 4. Made (14 candidates, pieces/)
01 crater ash ground 32 tile · 02 corruption crack decal 32 · 03 corruption overlay 32 ·
04 crystal small 32 · 05 crystal large 64 · 06 dead corrupted tree 64×96 · 07 Briarford gate 96×64 ·
08 market stall 64 · 09 lamp post 32×64 · 10 dirt path 32 tile · 11 sanctuary shrine 64 ·
12 bridge segment 64×32 · 13 scorched boulder 32 · 14 tendril decal 32.
Generator: make_pieces.py (seeded, reproducible). Proof: make_proof.py.

## 5. Proof
- proof_numbered_game-size-and-2x.png — numbered 1x + 2x
- proof_scene-mock_1x / _2x / _greyscale _DO-NOT-COMMIT.png — beside real Cainos tree/fountain/statue/crate/grass/stone
- proof_repeat-4x4.png — tiles 01/10/03 repeat (03 overlay reads as repeating blobs if tiled alone — use as scattered decal, not full tile)

## 6. PASS / FAIL / NOT RUN
- Palette exact-hex + stated extension: **PASS** (maker-measured)
- Repeat/seamless 01/10: **PASS** maker check; 03 as full tile **FAIL** (decal use only)
- Greyscale value separation: **PASS** maker check (proof file)
- Fit beside real Cainos: maker self-check **borderline** — palette/values sit, still grainier than Cainos smooth props; stall/shrine weakest, gate/crystals/tree strongest
- Independent QC: **NOT RUN** (maker never self-QCs — parent to assign)
- In-engine integration, device, user look verdict: **NOT RUN / pending** — candidates only, nothing integrated
