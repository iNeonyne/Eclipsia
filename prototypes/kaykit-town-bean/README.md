# KayKit town + MC bean control — prototype (lean milestone)

Candidate/test only. Nothing published/released. POCO install NOT RUN (owner tests).
LOCKED 0/45, Chapter 1 NOT READY.

![town bean](shots/town-bean960.png)

- Base: no-hex natural terrain town, KayKit CC0 models (Medieval Hexagon +
  Adventurers free packs), Godot 4.8 gl_compatibility, iso ~35°/45°, 960×540.
- Bean MC placeholder: capsule body, lavender hair, purple scarf/cape, gold halo.
- Control: drag left side = virtual joystick (touch), WASD/arrows desktop.
  Iso camera follows bean. Building push-out, river blocked except bridge
  lane, town bounds clamp, walk bob.
- Proof (local, 2027-01-01): import exit 0; render 960×540 exit 0, 67 items,
  108,710 tris, draws 200; simulated joystick moved bean across town.
- Debug APK built locally (32 MB, arm64-v8a, minSdk 24 / targetSdk 36,
  package com.eclipsia.kaykittownbean, debug-signed,
  sha256 3d9cd8b188780ab7c1d8a0326d426f80911b6511c970059beb728ae813b01b05).
  APK is NOT in git (lean rule) and NOT released.

## Lean exclusion (by design)
Raw KayKit pack files are excluded from git. `project/models/` is not
committed; `models-manifest.sha256` lists every model file used with its
hash. To rebuild: download the free KayKit Medieval Hexagon + Adventurers
packs (CC0, https://kaylousberg.itch.io), place the listed files under
`project/models/`, then:
`Godot --headless --path project --export-debug Android ../kaykit-town-bean-debug.apk`
Keystore fields in export_presets.cfg are blanked; use your own debug keystore.
