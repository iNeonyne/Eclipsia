# Eclipsia Asset Catalog — used vs not used (2026-12-27)
Method: res:// + filename/audio-relative references in scripts/scenes/data/export presets; SHA-256 across project+packs.
## Project (Blazium, 259 asset files)
- Used: 192 files
- Unused in project: 67 files (candidate256 HD cast/forms/ground, source256 sheets, elyra_parts, vfx sheets, .qc captures, 1 shader, boss tile)
- ⚠️ Final-10 HD props sit in assets/candidate256/ground_props/: unused in code AND export-excluded — final ≠ in game yet.
- Audio: 98 wav + 13 ogg referenced via audio_wiring (candidate, listening NOT RUN)
- Full list: project-assets.csv
## Candidate packs (not in game unless copied+referenced)
- your_files: 2981 asset files, 601 MiB
- studio-prep: 4383 asset files, 358 MiB
- Unique hashes across all: 3815; duplicate groups 1403; extra copies 3832 (mostly cycle-pack copies/frames — kept as cycle evidence/provenance, not blindly deleted)
## Deleted duplicates (hash-identical to used project assets)
26 files, 9278 KiB freed.
- /home/hatch/workspace/your_files/cycle7-cast/dash-portraits/portraits/portrait_elyra.png
- /home/hatch/workspace/studio-prep/cycle2-cast3/portraits/portrait_elyra.png
- /home/hatch/workspace/studio-prep/cycle3-cast/q6-ui/portraits/portrait_elyra.png
- /home/hatch/workspace/your_files/cycle7-cast/dash-portraits/portraits/portrait_nia.png
- /home/hatch/workspace/studio-prep/cycle2-cast3/portraits/portrait_nia.png
- /home/hatch/workspace/studio-prep/cycle3-cast/q6-ui/portraits/portrait_nia.png
- /home/hatch/workspace/your_files/cycle7-cast/dash-portraits/portraits/portrait_maren.png
- /home/hatch/workspace/studio-prep/cycle2-cast3/portraits/portrait_maren.png
- /home/hatch/workspace/studio-prep/cycle3-cast/q6-ui/portraits/portrait_maren.png
- /home/hatch/workspace/studio-prep/cycle2-ground2/d1d2-registration/copy/Assets/Presentation/Production/CastHD/alba_hd.png
- /home/hatch/workspace/studio-prep/cycle2-ground2/d1d2-registration/copy/Assets/Resources/Production/alba_hd.png
- /home/hatch/workspace/studio-prep/cycle2-ground2/d1d2-registration/copy/Assets/Presentation/Production/CastHD/alba_hd_idle.png
- /home/hatch/workspace/studio-prep/cycle2-ground2/d1d2-registration/copy/Assets/Resources/Production/alba_hd_idle.png
- /home/hatch/workspace/studio-prep/cycle2-ground2/d1d2-registration/copy/Assets/Presentation/Production/CastHD/maren_hd.png
- /home/hatch/workspace/studio-prep/cycle2-ground2/d1d2-registration/copy/Assets/Resources/Production/maren_hd.png
- /home/hatch/workspace/studio-prep/cycle2-ground2/d1d2-registration/copy/Assets/Presentation/Production/CastHD/maren_hd_idle.png
- /home/hatch/workspace/studio-prep/cycle2-ground2/d1d2-registration/copy/Assets/Resources/Production/maren_hd_idle.png
- /home/hatch/workspace/studio-prep/cycle2-ground2/d1d2-registration/copy/Assets/Presentation/Production/CastHD/nia_hd.png
- /home/hatch/workspace/studio-prep/cycle2-ground2/d1d2-registration/copy/Assets/Resources/Production/nia_hd.png
- /home/hatch/workspace/studio-prep/cycle2-ground2/d1d2-registration/copy/Assets/Presentation/Production/CastHD/nia_hd_idle.png
- /home/hatch/workspace/studio-prep/cycle2-ground2/d1d2-registration/copy/Assets/Resources/Production/nia_hd_idle.png
- /home/hatch/workspace/your_files/cycle7-cast/dash-portraits/dash/CHAR_ElyraCHoodOff_Dash_Sheet_P0_256.png
- /home/hatch/workspace/studio-prep/cycle2-cast3/dash/CHAR_ElyraCHoodOff_Dash_Sheet_P0_256.png
- /home/hatch/workspace/studio-prep/cycle3-cast/q4-dash/CHAR_ElyraCHoodOff_Dash_Sheet_P0_256.png
- /home/hatch/workspace/studio-prep/cycle2-cast3/dash/CHAR_ElyraCHoodOff_Dash_Sheet_P1_256.png
- /home/hatch/workspace/studio-prep/cycle3-cast/q4-dash/CHAR_ElyraCHoodOff_Dash_Sheet_P1_256.png