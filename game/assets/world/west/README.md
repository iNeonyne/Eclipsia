# Ch1 CAST+ENEMIES+VFX+UI — CANDIDATE (not final)
All 43 ASSET_LIST_CH1 ids covered: C1-C10, E1-E7, F1-F12, U1-U14 (73 manifest rows incl. Elyra 16-dir cells, boss phases, test frames, portrait hurt variant, app icon).
- Generated: 4 reference-consistent media.image_gen sheets (Elyra 16-dir / cast+shards / enemies+boss phases / VFX) on #00FF00 key, pixfix chroma + despill/choke, binary alpha, foot-row registered (cast foot y=616/640, enemies 696/720).
- Procedural (exactness): telegraphs F7-F11 (drawn=strike geometry in manifest notes, iso 2:1), UI U1-U5/U10-U14 ink/gold (D14; kit purge owed), portraits U6-U9 identity crops from cast sprites.
- Normal (luminance-gradient derived) + emissive (gold/white/purple extraction) beside cast/enemies/VFX sprites.
- variant: day in manifest.json/csv. Status candidate pending independent QC + in-engine playtest; makers do not self-QC.
Limits: idle = procedural bob TEST frames; walk = 2 generated stride poses cycled TEST, not authored cycles; attack/dash/hurt/down poses not yet authored; direction labels = intended grid order (verify facing in QC, cells 14-15 are stride poses); UI is flat navy/gold vector-style, needs in-engine touch/HUD proof; normals are derived, not authored.
