# PixelLab Elyra test (2026-12-27)

> **Historical candidate/spec description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Elyra appearance wording below (incl. mechanical gloves/armour dress) is not the current lock.

Free trial only, no paid plan/payment. Token used transient via env, not stored here.

- Balance before: 38/40 generations remaining. After: 15/40.
- Spend by this test: 22 generations (character v1 3 + character v2 3 + walk 8 dirs x1 + idle 8 dirs x1).
  One extra generation on the account during the test was a separate job not started here.
- v1 character `392dbd69-90f0-4925-ae85-eea7641e806c`: hood drawn up, ear units missing — rejected for animation.
- v2 character `217fda9c-27e4-42fb-9b14-152c62f34453` ("Elyra v2"): v3, 128x128, 8 directions,
  high top-down, high detail, selective outline. Hood off, white bob, red eyes, thin gold halo,
  gold ear units visible front/side, purple scarf + cloak lining, black armour dress,
  mechanical gloves/boots, few blue-white shards. Brown belt/pouches added by generator (not canon).
- Animations on v2 (pixminimax template, 8 frames/direction, canvas 168x168, diagonals 172x172):
  - walk (walking): 8/8 directions, all 8 frames unique per checked direction, real leg/cloak motion.
  - idle (idle breathing): 8/8 directions, subtle breathing, foot baseline locked.
- Files: `elyra_pixellab_full.zip` (rotations + 128 animation frames + metadata),
  `elyra_pixellab_spritesheet.zip` (sheet PNG + layout JSON), `download_full/`, `download_sheet/`,
  `preview_rotations_v2.png`, `preview_walk_strip.png`, `preview_idle_strip.png`,
  `elyra_pixellab_walk_south.gif`, `elyra_pixellab_idle_south.gif`, `metrics.json`.
- Client: `mcp_client.py` + `animate_elyra.py` (token from PIXELLAB_TOKEN env only).

## Compare vs our Elyra sheets
- Ours: 16 directions, walk 6 frames / idle 4 frames, cell 160x168, shards separate layer,
  normal+emissive, identity C hood-off, transform-derived motion (5 unique poses/6 walk frames).
- PixelLab: 8 directions only, walk/idle 8 frames all unique with real limb/cloak articulation,
  identity consistent across directions/frames, but smaller figure (~120px tall in 168 canvas),
  brown belt added, shards baked in (mostly vanish in walk, flicker in idle), no normal/emissive,
  no separate shard layer, style cleaner/flatter than our cast.
- Verdict: PixelLab animation motion is genuinely better; our sheet wins on directions, shard
  separation, normal/emissive and exact identity. Candidate only — not integrated, not final.
  Remaining 15 free generations could cover e.g. one more 8-dir animation (8) + a character (3),
  not a full cast.

## Implemented in game (2026-12-27, Neonyne directed, 0 extra PixelLab usage)
PixelLab Elyra v2 is now the in-game body: `elyra_pixellab_idle/walk.png` sheets (176px cell,
8 dirs x 8 frames, mapped to the 16 facing names) + `elyra_pixellab_spriteframes.tres`,
wired in `scripts/elyra.gd`. Baked detached shard pixels stripped (idle 2,919px, walk 2,186px)
so shards no longer pop; the existing separate shard layer stays on top. Run/dash alias walk
at higher fps, attack/hurt alias idle with the shard layer showing the action (no PixelLab
attack/hurt animation exists). Proof: Blazium import PASS, autotest PASS, playthrough PASS,
real-renderer capture `elyra_pixellab_in_game.png`.
