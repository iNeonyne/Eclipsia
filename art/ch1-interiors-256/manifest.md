# Ch1 Interiors/Night — candidate set (64 sprites, 256 PPU)

Status: **candidate, not final** — needs independent consistency QC + in-engine sorting/collision/playtest before any final/Final Assets claim. No level/code files edited.

Groups: {'alba_kitchen': 20, 'alba_kitchen_night': 6, 'alba_bedroom': 13, 'alba_bedroom_night': 2, 'briarford_general': 7, 'briarford_general_night': 1, 'briarford_herb': 3, 'briarford_bakery': 4, 'briarford_bakery_night': 1, 'briarford_smith': 5, 'briarford_smith_night': 1, 'night_overlay': 1}. Variants/states (not new base assets): 27.

Palette: no purple (corruption), no saturated red (danger; flame is orange/amber), no navy (church), no white crystal used. Night = slate-teal darkening + warm lamp/hearth/window light; separate warm-glow overlay included for engine-side light (additive, point-sampled).

| file | group | variant of | px | world units | pivot |
|---|---|---|---|---|---|
| sprites/ENV_AlbaKitchen_StoveUnlit_256.png | alba_kitchen | — | 256x320 | 1.0x1.25 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_StoveLit_256.png | alba_kitchen | ENV_AlbaKitchen_StoveUnlit_256 | 256x320 | 1.0x1.25 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_StoveLitNight_256.png | alba_kitchen_night | ENV_AlbaKitchen_StoveLit_256 | 256x320 | 1.0x1.25 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_HearthUnlit_256.png | alba_kitchen | — | 384x384 | 1.5x1.5 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_HearthLit_256.png | alba_kitchen | ENV_AlbaKitchen_HearthUnlit_256 | 384x384 | 1.5x1.5 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_HearthLitNight_256.png | alba_kitchen_night | ENV_AlbaKitchen_HearthLit_256 | 384x384 | 1.5x1.5 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_TableSet_256.png | alba_kitchen | — | 384x256 | 1.5x1.0 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_TableLampNight_256.png | alba_kitchen_night | ENV_AlbaKitchen_TableSet_256 | 384x256 | 1.5x1.0 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_ChairA_256.png | alba_kitchen | — | 160x256 | 0.625x1.0 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_ChairCushion_256.png | alba_kitchen | ENV_AlbaKitchen_ChairA_256 | 160x256 | 0.625x1.0 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_Bench_256.png | alba_kitchen | — | 320x192 | 1.25x0.75 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_CounterSink_256.png | alba_kitchen | — | 384x288 | 1.5x1.125 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_CounterPrep_256.png | alba_kitchen | ENV_AlbaKitchen_CounterSink_256 | 384x288 | 1.5x1.125 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_PantryShelvesFull_256.png | alba_kitchen | — | 320x384 | 1.25x1.5 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_PantryShelvesSparse_256.png | alba_kitchen | ENV_AlbaKitchen_PantryShelvesFull_256 | 320x384 | 1.25x1.5 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_HangingPots_256.png | alba_kitchen | — | 256x256 | 1.0x1.0 | centre (wall-hung) [0.5, 0.5] |
| sprites/ENV_AlbaKitchen_HerbBundle_256.png | alba_kitchen | — | 128x192 | 0.5x0.75 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_Barrel_256.png | alba_kitchen | — | 192x256 | 0.75x1.0 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_Crates_256.png | alba_kitchen | — | 320x256 | 1.25x1.0 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaKitchen_Rug_256.png | alba_kitchen | — | 384x192 | 1.5x0.75 | foot-centre [0.5, 0.04] |
| sprites/ENV_Alba_WindowDay_256.png | alba_kitchen | — | 256x320 | 1.0x1.25 | centre (wall-hung) [0.5, 0.5] |
| sprites/ENV_Alba_WindowNightLit_256.png | alba_kitchen_night | ENV_Alba_WindowDay_256 | 256x320 | 1.0x1.25 | centre (wall-hung) [0.5, 0.5] |
| sprites/ENV_Alba_WindowNightDark_256.png | alba_kitchen_night | ENV_Alba_WindowDay_256 | 256x320 | 1.0x1.25 | centre (wall-hung) [0.5, 0.5] |
| sprites/ENV_Alba_WallLampOff_256.png | alba_kitchen | — | 160x224 | 0.625x0.875 | centre (wall-hung) [0.5, 0.5] |
| sprites/ENV_Alba_WallLampOn_256.png | alba_kitchen | ENV_Alba_WallLampOff_256 | 160x224 | 0.625x0.875 | centre (wall-hung) [0.5, 0.5] |
| sprites/ENV_Alba_WallLampOnNight_256.png | alba_kitchen_night | ENV_Alba_WallLampOn_256 | 160x224 | 0.625x0.875 | centre (wall-hung) [0.5, 0.5] |
| sprites/ENV_AlbaBedroom_BedMade_256.png | alba_bedroom | — | 448x320 | 1.75x1.25 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaBedroom_BedUnmade_256.png | alba_bedroom | ENV_AlbaBedroom_BedMade_256 | 448x320 | 1.75x1.25 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaBedroom_BedNight_256.png | alba_bedroom_night | ENV_AlbaBedroom_BedMade_256 | 448x320 | 1.75x1.25 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaBedroom_NightstandLampOff_256.png | alba_bedroom | — | 192x256 | 0.75x1.0 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaBedroom_NightstandLampOnNight_256.png | alba_bedroom_night | ENV_AlbaBedroom_NightstandLampOff_256 | 192x256 | 0.75x1.0 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaBedroom_WardrobeClosed_256.png | alba_bedroom | — | 320x448 | 1.25x1.75 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaBedroom_WardrobeOpen_256.png | alba_bedroom | ENV_AlbaBedroom_WardrobeClosed_256 | 320x448 | 1.25x1.75 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaBedroom_DresserMirror_256.png | alba_bedroom | — | 320x384 | 1.25x1.5 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaBedroom_TrunkClosed_256.png | alba_bedroom | — | 320x224 | 1.25x0.875 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaBedroom_TrunkOpen_256.png | alba_bedroom | ENV_AlbaBedroom_TrunkClosed_256 | 320x224 | 1.25x0.875 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaBedroom_Bookshelf_256.png | alba_bedroom | — | 320x384 | 1.25x1.5 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaBedroom_Washbasin_256.png | alba_bedroom | — | 224x288 | 0.875x1.125 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaBedroom_Rug_256.png | alba_bedroom | — | 384x192 | 1.5x0.75 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaBedroom_DeskCandleLit_256.png | alba_bedroom | — | 384x288 | 1.5x1.125 | foot-centre [0.5, 0.04] |
| sprites/ENV_AlbaBedroom_DeskCandleUnlit_256.png | alba_bedroom | ENV_AlbaBedroom_DeskCandleLit_256 | 384x288 | 1.5x1.125 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordShop_CounterScales_256.png | briarford_general | — | 448x288 | 1.75x1.125 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordShop_ShelvesStocked_256.png | briarford_general | — | 320x384 | 1.25x1.5 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordShop_ShelvesEmpty_256.png | briarford_general | ENV_BriarfordShop_ShelvesStocked_256 | 320x384 | 1.25x1.5 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordShop_RegisterClosed_256.png | briarford_general | — | 224x224 | 0.875x0.875 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordShop_RegisterOpen_256.png | briarford_general | ENV_BriarfordShop_RegisterClosed_256 | 224x224 | 0.875x0.875 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordShop_Sacks_256.png | briarford_general | — | 320x224 | 1.25x0.875 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordShop_WindowNightLit_256.png | briarford_general_night | ENV_Alba_WindowDay_256 | 256x320 | 1.0x1.25 | centre (wall-hung) [0.5, 0.5] |
| sprites/ENV_BriarfordShop_HangingSign_256.png | briarford_general | — | 256x256 | 1.0x1.0 | centre (wall-hung) [0.5, 0.5] |
| sprites/ENV_BriarfordHerb_ShelvesBottles_256.png | briarford_herb | — | 320x384 | 1.25x1.5 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordHerb_MortarTable_256.png | briarford_herb | — | 320x256 | 1.25x1.0 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordHerb_DryingRack_256.png | briarford_herb | — | 320x320 | 1.25x1.25 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordBakery_BreadShelfFull_256.png | briarford_bakery | — | 320x384 | 1.25x1.5 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordBakery_BreadShelfSparse_256.png | briarford_bakery | ENV_BriarfordBakery_BreadShelfFull_256 | 320x384 | 1.25x1.5 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordBakery_OvenUnlit_256.png | briarford_bakery | — | 384x384 | 1.5x1.5 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordBakery_OvenLit_256.png | briarford_bakery | ENV_BriarfordBakery_OvenUnlit_256 | 384x384 | 1.5x1.5 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordBakery_OvenLitNight_256.png | briarford_bakery_night | ENV_BriarfordBakery_OvenLit_256 | 384x384 | 1.5x1.5 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordSmith_ForgeUnlit_256.png | briarford_smith | — | 384x320 | 1.5x1.25 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordSmith_ForgeLit_256.png | briarford_smith | ENV_BriarfordSmith_ForgeUnlit_256 | 384x320 | 1.5x1.25 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordSmith_ForgeLitNight_256.png | briarford_smith_night | ENV_BriarfordSmith_ForgeLit_256 | 384x320 | 1.5x1.25 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordSmith_Anvil_256.png | briarford_smith | — | 256x224 | 1.0x0.875 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordSmith_WeaponRack_256.png | briarford_smith | — | 320x320 | 1.25x1.25 | foot-centre [0.5, 0.04] |
| sprites/ENV_BriarfordSmith_QuenchBarrel_256.png | briarford_smith | ENV_AlbaKitchen_Barrel_256 | 192x256 | 0.75x1.0 | foot-centre [0.5, 0.04] |
| sprites/ENV_Interior_GlowWarmOverlay_256.png | night_overlay | — | 384x384 | 1.5x1.5 | foot-centre [0.5, 0.04] |

QC: see manifest.json `qc` + `night_darker_than_day`. Contact sheets: contact-sheet.png (dark), contact-sheet-light.png (light/white presentation check).
Integration notes: import Point/no-filter, 256 PPU, foot-centre pivot + foot-Y sorting for floor props, wall layer for window/lamp/hanging items; stove/hearth/oven/forge lit/unlit and lamp/window states are swap variants of one asset each.
