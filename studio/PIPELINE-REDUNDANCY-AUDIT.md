# Pipeline redundancy audit 2026-12-31
Rule one owner one gate, stages not pipelines, GitHub centre, QC85 below85 text, money excluded.
|Area|Verdict|Owner|Gate|Boundary|
|Coding/Gameplay|KEEP|Mue1|tests/CI/Slice|systems incl combat/save/quest code|
|Environment incl Props|MERGE props+env+level greybox|Mue2 maker Mue1 gate|layout+1080 sprite IQC85 POCO|layout/props/dressing/scatter/collision placement; PROPS-ENV is its method doc not separate pipeline|
|Art Direction|DEMOTE gate not pipeline|Mue1 accountable|style bible style85 owner|palette/value/texel rules applied by env/character/UI, no separate production|
|Character MC+NPC|KEEP|Mue1|concept85 owner build IQC85 POCO|story-concept is stage1, animation/VFX character stage|
|Game Design|KEEP|Mue1 Mue3 research|owner fresh-player|JRPG beats/quests/combat design; code in Coding, enemy art Character/Env|
|Audio|KEEP|Mue1|owner listen|music/SFX wiring|
|UI/UX|KEEP|Mue1 runtime Mue2 skin|POCO readability85|HUD/dialogue skin, accessibility checklist inside|
|QC/Playtest|KEEP|Mue3|calibration POCO fresh|independent only, performance evidence here|
|Tools/Build/GitHub|KEEP|Mue1|CI PR merge verified|tools/updater/release prep, reporting inside GitHub|
|Reporting/Space|PARK merged Tools/GitHub|Mue1|PR text|Space deleted rebuild later separate decision|
|Combat/Enemy,Quest,Level,Animation,VFX,Save,Performance,Marketing,Lore|NOT pipelines|stage owners above|stage gates|combat design+code, quest design+code, level env stage, anim character/env, VFX coding+art gate, save coding, perf QC, marketing parked, lore design|
Result 8 active pipelines: Coding, Env/Props, Character, Design, Audio, UI, QC, Tools/GitHub. No duplicate production lane.
