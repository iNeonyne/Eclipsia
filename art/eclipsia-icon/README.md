# Eclipsia app icon candidates — 2026-12-26 (candidate, not final, not integrated)

Identity: Elyra C Battlefield Wanderer / white crystal. Palette law kept:
white crystal, thin gold halo, red = gem/eyes only, purple = scarf/lining
accent only, near-black ground. Authored on a 128px pixel grid, exported
1024×1024 nearest-neighbour (pixel identity, no smooth upscale).

| Candidate | File | Read |
|---|---|---|
| **A crystal+halo (recommended)** | `icon-A-crystal-halo-1024.png` | Central white shard + 2 side shards, gold halo, red gem. Legible at 36px on white and dark (see sheet). |
| B Elyra bust | `icon-B-elyra-bust-1024.png` | White bob, red eyes/gem, gold ear units, purple scarf, side shards. Most characterful; face detail fades below 48px. |
| C eclipse shards | `icon-C-eclipse-shards-1024.png` | Gold eclipse ring + shard cluster. Strong silhouette; ring may collide with circular launcher masks less well than A. |

`icon-small-size-sheet.png` = A/B/C at 192 + 72/48/36px on white (top)
and dark (bottom). Judgement is Neonyne's (identity gate); final
promotion still needs independent QC + on-device launcher check.

## Adaptive icon spec (Android, from A)
- `adaptive-foreground-1024.png` — transparent foreground; all identity
  inside the centre 66% safe zone (108dp canvas, 72dp visible mask,
  33dp/axis worst-case crop tolerated: halo+shards stay inside).
- `adaptive-background-1024.png` — opaque near-black eclipse-disc ground
  (also usable as flat colour `#121018` if a colour resource is preferred).
- `adaptive-monochrome-1024.png` — single-colour themed-icon layer
  (Android 13+ themed icons), white on transparent.
- Legacy/launcher sizes to generate at integration (from chosen 1024):
  48/72/96/144/192 (mdpi→xxxhdpi), round variants via mask, Play/store
  512×512 if a store channel is ever chosen (separate Neonyne go).
- Unity integration (later ticket, not done here): Player Settings →
  Android icons (adaptive fg/bg + legacy), splash logo reuse of A
  foreground; verify on POCO launcher (circle/squircle/teardrop masks,
  themed icon on/off) before calling final. Icon slots are currently
  empty — default Unity icon would ship today.
