#!/usr/bin/env python3
"""NO-PLACEHOLDERS gate: Ch1 runtime must not reach placeholder/rejected art.

Checks: no Resources/Placeholder, no PlaceholderArt loader, every
VisualKeyMap prop/tile key resolves to an HD prop / HD tile /
HD character / shrine / tree in ProductionArt, the HD files exist
with hard alpha, and every Production256/cast256 sheet runtime code
can load (ProductionArt CharSpec Sheet/FxSheet, ElyraSprite body/
shard, CityWorld256 keys) exists in the Resources-only
Production256 tree with 256-PPU metas and manifest registration
(any PNG in the deleted Presentation pair tree is a stale-copy
fail, never a required pair)
(shared scan: production256_scan.py; pixel alpha/palette QC for
those sheets is validate_ch1_art256.py). Candidate != final; this
only proves placeholder reachability is zero in code+Resources
(baked Addressable cells must be regenerated separately and are
checked by scene grep if present).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import production256_scan as scan256
ROOT = os.path.join(os.path.dirname(__file__), "..")
fails = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)

check(not os.path.exists(os.path.join(ROOT, "Assets/Resources/Placeholder")),
      "Resources/Placeholder absent")
check(not os.path.exists(os.path.join(ROOT, "Assets/Gameplay/PlaceholderArt.cs")),
      "PlaceholderArt.cs absent")
check(not os.path.exists(os.path.join(ROOT, "Assets/Presentation/Placeholder")),
      "Presentation/Placeholder absent (deleted, recoverable trash)")
check(not os.path.exists(os.path.join(ROOT, "Assets/Presentation/ElyraPlaceholderSprite.cs")),
      "ElyraPlaceholderSprite.cs absent (renamed ElyraSprite)")
check(not os.path.exists(os.path.join(ROOT, "Assets/Data/PlaceholderVisualMap.cs")),
      "PlaceholderVisualMap.cs absent (renamed VisualKeyMap)")

code = ""
for base, _, files in os.walk(os.path.join(ROOT, "Assets")):
    if "Placeholder" in base: continue
    for f in files:
        if f.endswith(".cs"):
            code += open(os.path.join(base, f), errors="ignore").read()
import glob as _glob
# Resources/Production/Environment was the rejected PPU48 folder;
# the Env256 integrator reused the name for 256-PPU candidates
# (ENV_Env256*, EnvVfx256.EnvPrefix). Blanket-absent is a false
# FAIL now; blanket-allowed would let the rejected set back in.
# Truthful rule: only ENV_Env256* PNGs with 256-PPU metas may live
# there (mutation-tested in test_validators.py).
_env_files, _env_fails = scan256.scan_rejected_environment(ROOT)
check(not _env_fails,
      f"Resources/Production/Environment holds only Env256 256-PPU "
      f"candidates ({len(_env_files)} files, rejected PPU48 absent) "
      f"{_env_fails}")
check(not os.path.exists(os.path.join(
    ROOT, "Assets/Resources/Production/elyra_production_sheet.png")),
    "legacy Elyra v3 Resources sheet absent (Elyra C 256 is runtime)")
check(not _glob.glob(os.path.join(
    ROOT, "Assets/Resources/Production/sanctuary_shrine_v3*.png")),
    "replaced shrine v3 Resources set absent")
check('"Production/Environment/"' not in code
      and not re.findall(r'"Production/Environment/(?!ENV_Env256)',
                         code),
      "no PPU48 Environment loader path in runtime code "
      "(only EnvVfx256 ENV_Env256 prefix allowed)")
check("generic villager" not in code
      and 'default: return "enemy_frontline"' not in code,
      "no silent cast/enemy substitution (unknown = loud magenta)")
check('"prop_banner_torn"' in code and '"prop_column_broken"' in code
      and "ContactShadow" in code,
      "HD torn/broken variants + HD contact shadow wired")

check('Resources.Load<Texture2D>("Placeholder/' not in code
      and "PlaceholderArt." not in code
      and "ElyraPlaceholderSprite" not in code
      and "PlaceholderVisualMap" not in code
      and '"placeholder:ch1_' not in code,
      "no placeholder loader/class/label references in runtime code")

prod = open(os.path.join(ROOT, "Assets/Gameplay/ProductionArt.cs")).read()
hd_props = set(re.findall(r'\{ "(prop_[a-z_]+)", new HdPropSpec', prod))
hd_tiles = set(re.findall(r'\{ "(tile_[a-z_]+)",\s*"tile_hd_', prod))
chars = set(re.findall(r'\{ "((?:cast|enemy|boss)_[a-z_]+)", new CharSpec', prod))
env_keys = set(re.findall(r'\{ "((?:tile|prop)_[a-z_]+)", new Vector2', prod))

vmap = open(os.path.join(ROOT, "Assets/Data/VisualKeyMap.cs")).read()
prop_keys = set(re.findall(r'return "((?:prop|cast|boss)_[a-z_]+)"', vmap))
tile_keys = set(re.findall(r'return (?:hash % \d+ == 0 \? )?"(tile_[a-z_]+)"', vmap))
tile_keys |= set(re.findall(r'\? "(tile_[a-z_]+)"', vmap))
tile_keys |= set(re.findall(r': "(tile_[a-z_]+)"', vmap))

special = {"prop_sanctuary_shrine", "prop_tree"}
uncovered_props = sorted(k for k in prop_keys
                         if k not in hd_props and k not in chars
                         and k not in special)
check(not uncovered_props,
      f"all {len(prop_keys)} prop keys HD/character covered {uncovered_props}")
uncovered_tiles = sorted(k for k in tile_keys if k not in hd_tiles)
check(not uncovered_tiles,
      f"all {len(tile_keys)} tile keys HD covered {uncovered_tiles}")

# HD files exist + hard alpha
try:
    from PIL import Image
    files = re.findall(r'File = "([a-z0-9_]+)"', prod)
    files += ["tile_hd_crater", "tile_hd_graves", "cliff_strata_hd",
              "navy_banner_torn_hd", "marble_column_broken_hd",
              "contact_shadow_small_hd", "contact_shadow_large_hd",
              "form_dual_blades_hd", "form_sword_hd", "form_scythe_hd",
              ]
    missing, semi = [], []
    for f in sorted(set(files)):
        p = os.path.join(ROOT, "Assets/Resources/Production", f + ".png")
        if not os.path.exists(p):
            p = os.path.join(ROOT, "Assets/Resources/Production/VFX", f + ".png")
        if not os.path.exists(p): missing.append(f); continue
        with Image.open(p) as _im:
            a = _im.convert("RGBA").getchannel("A")
            # Exact semi-alpha test via histogram (no per-pixel
            # Python iteration over large sheets).
            hist = a.histogram()
        # vfx + soft contact-shadow decals are semi-alpha by design.
        if not f.startswith(("vfx_", "contact_shadow")) and any(hist[1:255]): semi.append(f)
    check(not missing, f"HD files present {missing}")
    check(not semi, f"HD files hard-alpha {semi}")
except ImportError:
    print("SKIP PIL checks")

# --- Production256 / cast256 reachability (2026-12-27 code pass):
# every sheet runtime code can load must exist in the
# Resources-only Production256 tree (single-tree, A3-1 2026-12-27;
# a resurrected Presentation pair copy fails stale), 256-PPU meta,
# manifest-registered, with the 8-direction geometry its wiring
# declares. Previously only the
# two Elyra sheets were pair-checked and CharSpec Sheet/FxSheet
# stems were never existence-checked at all (the File= regex only
# sees legacy HD stems), so a missing cast256 sheet would have
# passed this gate and shown loud magenta at runtime.
_p256 = scan256.scan(ROOT)
check(not _p256["fails"],
      f"Production256 scan: {len(_p256['runtime_stems'])} runtime-wired "
      f"sheets in Resources-only tree/256PPU/registered, "
      f"{len(_p256['scan_entries'])} disk sheets covered "
      f"{_p256['fails']}")
_sheet_chars = {k: v for k, v in _p256["characters"].items() if v["sheet"]}
_legacy_chars = {k: v for k, v in _p256["characters"].items()
                 if v["legacy_file"]}
check(len(_sheet_chars) >= 10,
      f"cast256 8-dir character keys wired {sorted(_sheet_chars)}")
print("NOTE legacy single-pose HD character keys (no 256 sheet yet, "
      "candidate, not placeholder):", sorted(_legacy_chars))
check(_p256["elyra"] is not None and _p256["elyra"]["rows"] == 8
      and _p256["elyra"]["sheet"] in _p256["res_disk"]
      and _p256["elyra"]["shard_sheet"] in _p256["res_disk"],
      f"Elyra C hood-off + white-shard 256 sheets wired "
      f"{_p256['elyra']}")

# --- UI wiring (2026-12-26 code pass): candidate UI sprites must
# be reachable from runtime code, not just loadable. Button state
# variants resolve dynamically via HudState.ButtonTexture.
import glob as _g
_ui_files = sorted(os.path.basename(x)[:-4] for x in _g.glob(
    os.path.join(ROOT, "Assets/Resources/Production/UI/*.png")))
_dyn = set()
for _base in ("btn_basic", "btn_dash", "btn_skill1_dawnbrand",
              "btn_skill2", "btn_skill3", "btn_ultimate",
              "btn_repair", "btn_form"):
    for _suf in ("", "_locked", "_pressed", "_disabled"):
        _dyn.add(_base + _suf)
_wired = [u for u in _ui_files if u in code or u in _dyn]
_unwired = [u for u in _ui_files if u not in _wired]
# No live system yet (honest remainder, not placeholders):
# app icon, font atlas, material icons, analysis/freeze/slow
# status (sim has burn/mark only), crystal-tree nodes,
# interact pressed/disabled.
_allowed_unwired = {
    "app_icon_1024", "font_atlas_liberation_sans_regular",
    "icon_material_core", "icon_material_filament",
    "icon_material_shards", "status_analysis", "status_freeze",
    "status_slow", "tree_node_available", "tree_node_locked",
    "tree_node_owned", "btn_interact_pressed",
    "btn_interact_disabled",
}
check(len(_wired) >= 100,
      f"UI sprites wired {len(_wired)}/{len(_ui_files)}")
check(set(_unwired) <= _allowed_unwired,
      f"unwired UI only no-system remainder {_unwired}")
for _name in ("bar_boss_frame", "boss_nameplate",
              "bar_hp_shield_overlay", "bar_repair_ghost",
              "bar_ult_ghost", "bar_enemy_frame",
              "damage_numbers_atlas", "dialogue_backlog_panel",
              "icon_backlog", "icon_auto", "icon_pause",
              "sanctuary_menu_panel", "marker_enemy_pack",
              "marker_fast_travel", "marker_secret",
              "cooldown_overlay", "ready_flash_ring"):
    check(_name in code, f"UI wired in code: {_name}")
check("UnitSprite" not in code and "DiamondSprite" not in code
      or "IsoDiamondSprite" in code,
      "legacy Unit/Diamond sprite names retired")
check("GreyboxLevelBuilder.UnitSprite" not in code
      and ".DiamondSprite" not in code.replace(
          ".IsoDiamondSprite", ""),
      "no legacy procedural sprite call sites")

# Enemy role art: placed Ch1 roles have cast256 candidate sheets
# (Caster/Bruiser integrated 2026-12-26); any future role without
# art must be explicitly owed (loud magenta, no substitution).
_placed_roles = set(re.findall(
    r'Add\(packs, "[a-z_]+", "[a-z_]+", EnemyRole\.(\w+)', open(os.path.join(
        ROOT, "Assets/Gameplay/Enemies/WestEncounterPlacement.cs")
        ).read()))
_placed_roles.discard("X")  # header comment example
_art_roles = {"Swarm", "Rusher", "Shield", "FrontLine", "Caster", "Bruiser"}
_owed_roles = set()
check(_placed_roles <= _art_roles | _owed_roles,
      f"placed enemy roles art-covered or owed {sorted(_placed_roles)}")
print("NOTE enemy art owed (loud magenta in optional packs):",
      sorted(_placed_roles & _owed_roles))

print("RESULT:", "PASS" if not fails else f"FAIL {len(fails)}")
sys.exit(1 if fails else 0)
