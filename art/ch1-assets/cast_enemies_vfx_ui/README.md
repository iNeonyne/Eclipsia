# Ch1 CAST+ENEMIES+VFX+UI — CANDIDATE (not final)
All 43 ASSET_LIST_CH1 ids covered: C1-C10, E1-E7, F1-F12, U1-U14 (73 manifest rows incl. Elyra 16-dir cells, boss phases, test frames, portrait hurt variant, app icon).
- Generated: 4 reference-consistent media.image_gen sheets (Elyra 16-dir / cast+shards / enemies+boss phases / VFX) on #00FF00 key, pixfix chroma + despill/choke, binary alpha, foot-row registered (cast foot y=616/640, enemies 696/720).
- Procedural (exactness): telegraphs F7-F11 (drawn=strike geometry in manifest notes, iso 2:1), UI U1-U5/U10-U14 navy/gold, portraits U6-U9 identity crops from cast sprites.
- Normal (luminance-gradient derived) + emissive (gold/white/purple extraction) beside cast/enemies/VFX sprites.
- variant: day in manifest.json/csv. Status candidate pending independent QC + in-engine playtest; makers do not self-QC.
Limits: idle = procedural bob TEST frames; walk = 2 generated stride poses cycled TEST, not authored cycles; attack/dash/hurt/down poses not yet authored; direction labels = intended grid order (verify facing in QC, cells 14-15 are stride poses); UI is flat navy/gold vector-style, needs in-engine touch/HUD proof; normals are derived, not authored.

FIX cycle B (2026-12-27): debris/sliver components removed; child rescaled 260->306px (58% adult, foot row 616); sage_b/deep canopy leaf-bridge; bushes saturation grade + 0.86 iso squash; market_stall_sage canopy-only recolour (wood/produce restored); fence_end re-derived from fence_straight bay (scale/style, no crop); vista slate grade; caster strays removed; shield emissive redo (purple cracks only); boss phase progression dormant->66->33 purple 508/5222/19341px. Binary alpha, fringe0 on base sprites (normal-map magenta hues are legit normals). Candidate, independent QC pending.
Elyra style unify: see manifest style_unify_note (identity locked; unify via shared grade/outline at integration, not recolour).
- FIX cycle C alpha decision: VFX glow/telegraph (14 files) and UI sheets
  (14 files) keep soft alpha under documented exemption in manifest
  (`alpha_policy: soft_alpha_exempt...`, with nonbinary_alpha_px);
  binarising would harden halos and break telegraph fill opacity.
  Cast/enemies remain binary alpha. Output sha256 + source_prompt
  (backfilled, provenance labelled; procedural where known) in manifest.

CUT REDO (2026-12-27, Neonyne BAD verdict): all 34 cast/enemy/Elyra-16dir base sprites re-cut from raw green sheets (whole-sheet component extraction), per-asset key by OKLAB subject-hue absence (Elyra/enemies green #00FF00 - purple subjects; cast/shards magenta #FF00FF - herbs/teal/pale skin; cyan rejected, eats pale skin at tol 0.25), pixfix chroma tol 0.12 + despill/choke, enclosed speckle-hole fill (legit negative space kept), stray-component clean, binary alpha. Canvas/bbox/foot registration preserved. Normal+emissive regenerated (emissive alpha unified to base alpha). Synced to project assets/world/west/{cast,enemies}; manifests updated. Elyra action sheets: enclosed speckle holes <=6px filled, normal/emissive alpha synced, synced to assets/characters/elyra. Candidate, independent QC pending.
