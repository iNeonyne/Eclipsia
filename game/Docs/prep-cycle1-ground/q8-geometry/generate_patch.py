#!/usr/bin/env python3
"""Q-8 geometry maker pack generator (prep only, never writes live tree).

Reads live Eclipsia sources read-only, writes pristine copy/ + patched/
trees under this prep dir, and q8-geometry.patch (unified diff, a/ b/
paths relative to project root). Fails closed on anchor drift.
Geometry: unified register (studio-prep/q8-west-opening) - lead patch
structure with q8a/unified mouth geometry. Crossing mouths are closure
props IN the border line at the corrected spans (E1 e_3 y34..38,
A2 n_0 x-38..-34, S1 s_3 x40..44, S2 s_0 x-54..-50, E2 e_0 y-44..-41);
rejected lead insets (52,61.2) / (-14,61.2) are NOT used.
"""
import difflib, hashlib, pathlib, re, shutil, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = pathlib.Path.home() / "workspace/Eclipsia"
FILES = [
    "Assets/Data/WestMapLevel.cs",
    "Assets/Data/TiledWestMap.cs",
    "Assets/Data/WestMapSelfTests.cs",
    "Assets/Data/Gate1ALevel.cs",
    "Assets/Data/VisualKeyMap.cs",
    "Assets/Data/VisualKeySelfTests.cs",
    "Assets/Gameplay/Enemies/EnemySelfTests.cs",
    "Assets/Gameplay/Enemies/WestEncounterPlacement.cs",
    "Assets/Gameplay/Enemies/EnemyRole.cs",
    "Assets/Gameplay/Enemies/BossRemnant.cs",
    "Assets/Gameplay/Combat/SaveLosSelfTests.cs",
    "Assets/Core/Combat/TelegraphRules.cs",
    "Tools/validate_west_map.py",
    "Tools/tiled_pipeline.py",
]
PATCHED = {
    "Assets/Data/WestMapLevel.cs",
    "Assets/Data/TiledWestMap.cs",
    "Assets/Data/WestMapSelfTests.cs",
    "Assets/Gameplay/Enemies/WestEncounterPlacement.cs",
    "Assets/Gameplay/Combat/SaveLosSelfTests.cs",
    "Assets/Data/VisualKeyMap.cs",
    "Assets/Data/VisualKeySelfTests.cs",
    "Assets/Gameplay/Enemies/EnemySelfTests.cs",
    "Tools/validate_west_map.py",
}
errs = []

def sub(src, old, new, label):
    if old not in src:
        errs.append(f"ANCHOR MISSING [{label}]: {old[:100]!r}")
        return src
    return src.replace(old, new, 1)

def fmt(v):
    s = f"{v:g}"
    return s + "f"

def prop(pid, x, y, w, h, band, blocking, tall, height, kind, comment=""):
    line = (f'            Prop(level, "{pid}", {fmt(x)}, {fmt(y)}, {fmt(w)}, {fmt(h)}, '
            f'{band}, {str(blocking).lower()}, {str(tall).lower()}, {fmt(height)}, "{kind}");')
    return line + (f" // {comment}" if comment else "")

# ---- Border line: 16 segments, continuous coverage, mouth = closure prop.
# (segment, diegetic class, [(id, x, y, w, h, height, kind, comment)])
BORDER = [
    ("west_edge_n_0", "corruption ridge (A2 mouth x-38..-34)", [
        ("west_edge_n_0_a", -64, 63, 16, 1, 3.5, "crystal", "NW corruption ridge spine"),
        ("west_edge_n_0_b", -48, 63, 10, 1, 2.8, "crystal", ""),
        ("crossing_a2_corruption_seal", -38, 63, 4, 1, 2.6, "crystal", "A2 mouth closure: corruption/resonance seal in border line"),
        ("west_edge_n_0_c", -34, 63, 2, 1, 3.2, "crystal", ""),
    ]),
    ("west_edge_n_1", "Aldenmere marble shelf retaining wall (built, labelled; Phase B cliff)", [
        ("west_edge_n_1_a", -32, 63, 8, 1, 3.5, "wall", "retaining wall, not generic perimeter"),
        ("west_edge_n_1_b", -24, 63, 8, 1, 3.5, "wall", ""),
        ("west_edge_n_1_c", -16, 63, 8, 1, 3.2, "wall", ""),
        ("west_edge_n_1_d", -8, 63, 8, 1, 3.5, "wall", ""),
    ]),
    ("west_edge_n_2", "Aldenmere city precinct wall (A1 gate inside at y54)", [
        ("west_edge_n_2_a", 0, 63, 8, 1, 3.5, "wall", "city wall is the diegetic reason"),
        ("west_edge_n_2_b", 8, 63, 8, 1, 3.5, "wall", ""),
        ("west_edge_n_2_c", 16, 63, 8, 1, 3.5, "wall", ""),
        ("west_edge_n_2_d", 24, 63, 8, 1, 3.2, "wall", ""),
    ]),
    ("west_edge_n_3", "NE watch hills ridge (E1 continuation only; mouth is on e_3)", [
        ("west_edge_n_3_a", 32, 63, 8, 1, 2.8, "rubble", "ridge"),
        ("west_edge_n_3_b", 40, 63, 8, 1, 3.4, "rubble", ""),
        ("west_edge_n_3_c", 48, 63, 8, 1, 2.6, "rubble", ""),
        ("west_edge_n_3_d", 56, 63, 8, 1, 3.2, "rubble", ""),
    ]),
    ("west_edge_s_0", "millrace marsh (S2 mouth x-54..-50)", [
        ("west_edge_s_0_a", -64, -64, 10, 1, 0.05, "pool", "deep marsh, blocking water"),
        ("crossing_s2_deep_marsh", -54, -64, 4, 1, 0.05, "pool", "S2 mouth closure: deep marsh under broken footbridge"),
        ("west_edge_s_0_b", -50, -64, 10, 1, 0.05, "pool", ""),
        ("west_edge_s_0_c", -40, -64, 8, 1, 0.05, "pool", ""),
    ]),
    ("west_edge_s_1", "broken Exodus embankment + graves edge", [
        ("west_edge_s_1_a", -32, -64, 8, 1, 1.8, "rubble", "embankment"),
        ("west_edge_s_1_b", -24, -64, 8, 1, 2.2, "rubble", ""),
        ("west_edge_s_1_c", -16, -64, 8, 1, 1.6, "rubble", ""),
        ("west_edge_s_1_d", -8, -64, 8, 1, 2.0, "rubble", ""),
    ]),
    ("west_edge_s_2", "marsh west flank of S1 (no mouth here; lane x42 is in s_3)", [
        ("west_edge_s_2_a", 0, -64, 8, 1, 0.05, "pool", "marsh flank"),
        ("west_edge_s_2_b", 8, -64, 8, 1, 0.05, "pool", ""),
        ("west_edge_s_2_c", 16, -64, 8, 1, 0.05, "pool", ""),
        ("west_edge_s_2_d", 24, -64, 8, 1, 0.05, "pool", ""),
    ]),
    ("west_edge_s_3", "SE Briar marsh + flooded causeway (S1 mouth x40..44)", [
        ("west_edge_s_3_a", 32, -64, 8, 1, 0.05, "pool", "marsh"),
        ("crossing_s1_flood", 40, -64, 4, 1, 0.05, "pool", "S1 mouth closure: flooded Exodus causeway in border line"),
        ("west_edge_s_3_b", 44, -64, 12, 1, 0.05, "pool", ""),
        ("west_edge_s_3_c", 56, -64, 8, 1, 0.05, "pool", ""),
    ]),
    ("west_edge_w_0", "headwater marsh", [
        ("west_edge_w_0_a", -64, -63, 1, 7.875, 0.05, "pool", "deep marsh"),
        ("west_edge_w_0_b", -64, -55.125, 1, 7.875, 0.05, "pool", ""),
        ("west_edge_w_0_c", -64, -47.25, 1, 7.875, 0.05, "pool", ""),
        ("west_edge_w_0_d", -64, -39.375, 1, 7.875, 0.05, "pool", ""),
    ]),
    ("west_edge_w_1", "wilds ridge / spire foothills cliff", [
        ("west_edge_w_1_a", -64, -31.5, 1, 7.875, 3.0, "rubble", "ridge cliff"),
        ("west_edge_w_1_b", -64, -23.625, 1, 7.875, 2.6, "rubble", ""),
        ("west_edge_w_1_c", -64, -15.75, 1, 7.875, 3.4, "rubble", ""),
        ("west_edge_w_1_d", -64, -7.875, 1, 7.875, 2.8, "rubble", ""),
    ]),
    ("west_edge_w_2", "wilds ridge cliff (north road turns east, no west promise)", [
        ("west_edge_w_2_a", -64, 0, 1, 7.875, 2.8, "rubble", "ridge cliff"),
        ("west_edge_w_2_b", -64, 7.875, 1, 7.875, 3.2, "rubble", ""),
        ("west_edge_w_2_c", -64, 15.75, 1, 7.875, 2.6, "rubble", ""),
        ("west_edge_w_2_d", -64, 23.625, 1, 7.875, 3.0, "rubble", ""),
    ]),
    ("west_edge_w_3", "NW corruption ridge source", [
        ("west_edge_w_3_a", -64, 31.5, 1, 7.875, 3.2, "crystal", "corruption ridge"),
        ("west_edge_w_3_b", -64, 39.375, 1, 7.875, 2.6, "crystal", ""),
        ("west_edge_w_3_c", -64, 47.25, 1, 7.875, 3.5, "crystal", ""),
        ("west_edge_w_3_d", -64, 55.125, 1, 7.875, 2.8, "crystal", ""),
    ]),
    ("west_edge_e_0", "Briar marsh deepening (E2 mouth y-44..-41, south-of-orchard lane)", [
        ("west_edge_e_0_a", 63, -63, 1, 7.875, 0.05, "pool", "deep marsh"),
        ("west_edge_e_0_b", 63, -55.125, 1, 7.875, 0.05, "pool", ""),
        ("west_edge_e_0_c", 63, -47.25, 1, 3.25, 0.05, "pool", ""),
        ("crossing_e2_deep_marsh", 63, -44, 1, 3, 0.05, "pool", "E2 mouth closure: deep marsh beyond broken planks"),
        ("west_edge_e_0_d", 63, -41, 1, 9.5, 0.05, "pool", ""),
    ]),
    ("west_edge_e_1", "briar thicket + drainage ditch (NOT stream; stream is x~50)", [
        ("west_edge_e_1_a", 63, -31.5, 1, 7.875, 0.05, "pool", "ditch water, thicket dressing west"),
        ("west_edge_e_1_b", 63, -23.625, 1, 7.875, 0.05, "pool", ""),
        ("west_edge_e_1_c", 63, -15.75, 1, 7.875, 0.05, "pool", ""),
        ("west_edge_e_1_d", 63, -7.875, 1, 7.875, 0.05, "pool", ""),
    ]),
    ("west_edge_e_2", "east ruin ridge / watch shoulder cliff", [
        ("west_edge_e_2_a", 63, 0, 1, 7.875, 2.6, "rubble", "ridge cliff"),
        ("west_edge_e_2_b", 63, 7.875, 1, 7.875, 3.2, "rubble", ""),
        ("west_edge_e_2_c", 63, 15.75, 1, 7.875, 2.8, "rubble", ""),
        ("west_edge_e_2_d", 63, 23.625, 1, 7.875, 3.4, "rubble", ""),
    ]),
    ("west_edge_e_3", "NE ridge + church cordon (E1 mouth y34..38, postern lane)", [
        ("west_edge_e_3_a", 63, 31.5, 1, 2.5, 3.2, "rubble", "ridge south of E1 mouth"),
        ("crossing_e1_cordon", 63, 34, 1, 4, 2.6, "gate", "E1 mouth closure: church cordon in border line, aligned signpost_vey_east_postern (54,35.5)"),
        ("west_edge_e_3_b", 63, 38, 1, 9.25, 2.8, "rubble", ""),
        ("west_edge_e_3_c", 63, 47.25, 1, 7.875, 3.4, "rubble", ""),
        ("west_edge_e_3_d", 63, 55.125, 1, 7.875, 2.6, "rubble", ""),
    ]),
]

# Apron closure reads + border dressing + cadence pockets. All blocking
# props are visible kinds with height>0; marsh pool border gets reed/
# thicket dressing insets so the blocker never reads as a flat rectangle
# alone (final water/marsh key is Q-2, see INTEGRATION.md).
INSETS = [
    # S1 apron (lane x42, signpost_briar_south 42,-46.5)
    ("gate_s1_causeway_barrier", 40, -62.2, 4, 0.8, 0, True, True, 2.6, "gate", "church barrier on dry north end of flooded causeway"),
    ("banner_s1_a", 39.2, -60.5, 0.3, 0.3, 0, True, True, 2.8, "banner", ""),
    ("banner_s1_b", 44.6, -60.5, 0.3, 0.3, 0, True, True, 2.8, "banner", ""),
    ("signpost_s1_causeway", 38.6, -59.8, 0.3, 0.3, 0, True, True, 1.9, "signpost", ""),
    ("rubble_s1_causeway_w", 38.8, -62, 1, 3, 0, True, False, 0.9, "rubble", "causeway stones west flank"),
    ("rubble_s1_causeway_e", 44.2, -62, 1, 3, 0, True, False, 0.9, "rubble", "causeway stones east flank"),
    # S2 apron (west bank of millrace outflow; stub over deep marsh)
    ("rubble_s2_bridge_stub", -53.2, -61.2, 2.4, 1.2, 0, True, False, 0.9, "rubble", "broken footbridge stub, mouth x-54..-50"),
    ("signpost_s2_ford", -55.5, -58.5, 0.3, 0.3, 0, True, True, 1.9, "signpost", "west-bank apron"),
    ("crystal_s2_tendril", -48.5, -61, 0.8, 0.8, 0, True, True, 2.6, "crystal", "corruption tendril east bank"),
    ("pool_s2_tendril", -49, -59.5, 3, 2, 0, False, False, 0.05, "pool", "non-blocking tendril read"),
    # E1 apron (east-postern ridge lane, mouth y34..38 on e_3)
    ("banner_e1_a", 61.8, 33.4, 0.3, 0.3, 0, True, True, 2.8, "banner", "cordon banner south"),
    ("banner_e1_b", 61.8, 38.3, 0.3, 0.3, 0, True, True, 2.8, "banner", "cordon banner north"),
    ("signpost_e1_postern", 61.5, 32.8, 0.3, 0.3, 0, True, True, 1.9, "signpost", ""),
    # E2 apron (south-of-orchard lane y-44..-41 to e_0 mouth; NOT q8a
    # y-34.5..-31.5 lane through terrace_orchard_east_bank/orchard_fence_e)
    ("rubble_e2_causeway_stub", 60.8, -43.2, 1.8, 1.2, 0, True, False, 0.9, "rubble", "broken causeway planks at E2 mouth"),
    ("signpost_e2_causeway", 57.5, -41.5, 0.3, 0.3, 0, True, True, 1.9, "signpost", "south lane, south of orchard_fence_s"),
    ("bush_e2_marsh_reeds", 61.5, -45.5, 0.9, 0.6, 0, True, False, 1.15, "bush", "marsh reeds south flank"),
    # A2 apron (mouth x-38..-34 on n_0 corruption ridge)
    ("crystal_a2_a", -39.5, 61, 0.8, 0.8, 0, True, True, 2.4, "crystal", "seal flank crystal"),
    ("pool_a2_tendril", -37, 59.5, 3, 2, 0, False, False, 0.05, "pool", "non-blocking corruption density south of seal"),
    ("signpost_a2_aqueduct", -33, 60.5, 0.3, 0.3, 0, True, True, 1.9, "signpost", ""),
    # A1 cordon dressing on vista shelf (gate_aldenmere_vista retained)
    ("banner_a1_cordon_a", 10.5, 52.8, 0.3, 0.3, 1, True, True, 2.8, "banner", "A1 cordon dressing, shelf band 1"),
    ("banner_a1_cordon_b", 21.2, 52.8, 0.3, 0.3, 1, True, True, 2.8, "banner", ""),
    # Border dressing insets (ecotone read, irregular; marsh reeds etc.)
    ("column_border_n3_spur", 40, 60.5, 0.9, 0.9, 0, True, True, 4.0, "column", ""),
    ("rubble_border_n1_a", -24, 60.5, 2.6, 1, 0, True, False, 0.9, "rubble", "retaining-wall foot rubble"),
    ("bush_border_n1_a", -8, 61, 0.9, 0.6, 0, True, False, 1.15, "bush", ""),
    ("bush_border_s3_a", 52, -60.5, 0.9, 0.6, 0, True, False, 1.15, "bush", "marsh reeds"),
    ("bush_border_s2_a", 14, -61, 0.9, 0.6, 0, True, False, 1.15, "bush", "marsh reeds"),
    ("bush_border_s0_a", -60, -60.5, 0.9, 0.6, 0, True, False, 1.15, "bush", "marsh reeds"),
    ("bush_border_w0_a", -61.5, -50, 0.9, 0.6, 0, True, False, 1.15, "bush", "marsh reeds"),
    ("bush_border_e0_a", 60, -52, 0.9, 0.6, 0, True, False, 1.15, "bush", "marsh reeds"),
    ("bush_border_e1_a", 60.5, -18, 0.9, 0.6, 0, True, False, 1.15, "bush", "briar thicket"),
    ("tree_border_e1_a", 60.5, -8, 0.8, 0.8, 0, True, True, 3.0, "tree", "briar thicket"),
    ("tree_border_w1_a", -61.5, -20, 0.8, 0.8, 0, True, True, 3.0, "tree", ""),
    ("crystal_border_w3_a", -61, 52, 0.8, 0.8, 0, True, True, 2.6, "crystal", ""),
    ("pool_border_n0_a", -58, 58, 4, 2.5, 0, False, False, 0.05, "pool", "corruption density gradient"),
    # Q-8d cadence pockets (props; POI kind/name + packs patched separately)
    ("wagon_millow_road_cart", -26.5, -15.5, 2.4, 1.3, 0, True, True, 3.2, "wagon", "herb-cart wreck"),
    ("rubble_millow_road_cart", -22.5, -20.5, 2, 1, 0, True, False, 0.9, "rubble", ""),
    ("marker_millow_road_lore", -23.5, -17, 0.5, 0.5, 0, False, False, 0.7, "marker", "lore glint"),
    ("grave_south_memorial_a", -19.5, -36.5, 0.6, 1, 0, True, False, 0.8, "grave", "south graves memorial"),
    ("grave_south_memorial_b", -16.5, -39.5, 0.6, 1, 0, True, False, 0.8, "grave", ""),
    ("marker_south_memorial_lore", -18, -37.2, 0.5, 0.5, 0, False, False, 0.7, "marker", "lore glint"),
    ("stall_veywatch_scout_camp", 45.5, 19.5, 2.2, 1.2, 0, True, True, 3.2, "stall", "scout camp, non-combat"),
    ("banner_veywatch_scout_camp", 44.8, 22.5, 0.3, 0.3, 0, True, True, 2.8, "banner", ""),
    ("marker_veywatch_scout_lore", 46.5, 21.5, 0.5, 0.5, 0, False, False, 0.7, "marker", "lore glint"),
    ("signpost_north_road_spire", -40.2, 18, 0.3, 0.3, 0, True, True, 1.9, "signpost", "north-road spire pull (Millow->corruption leg)"),
]

def border_block():
    lines = [
        "            // ---- Q-8 border/crossing geometry (unified register):",
        "            // 16 segments, continuous blocking coverage, diegetic kind",
        "            // per segment (corruption crystal / retaining+city wall /",
        "            // ridge rubble / deep-marsh pool / cordon gate). Crossing",
        "            // mouths are closure props IN the border line: A2 x-38..-34",
        "            // (n_0), S2 x-54..-50 (s_0), S1 x40..44 (s_3, lane x42),",
        "            // E2 y-44..-41 (e_0, south-of-orchard lane), E1 y34..38",
        "            // (e_3, east-postern lane). A1 is gate_aldenmere_vista",
        "            // inside n_2. Greybox kinds only; final cliff/marsh/water",
        "            // read is Q-2 (pool still renders corruption sprite).",
        "            // Border pools: tall FLAG (blocks band-1 cells) but height",
        "            // 0.05, pool kind = corruption-pool sprite; diegetic marsh",
        "            // read is NOT proven here, it is a Q-2 condition (water/",
        "            // marsh key + dressing). Literal invisible-wall = none.",
    ]
    for seg, cls, props in BORDER:
        lines.append(f"            // {seg}: {cls}")
        for pid, x, y, w, h, height, kind, comment in props:
            lines.append(prop(pid, x, y, w, h, 0, True, True, height, kind, comment))
    lines.append("            // ---- Q-8 crossing aprons + border dressing + cadence pockets")
    for pid, x, y, w, h, band, blocking, tall, height, kind, comment in INSETS:
        lines.append(prop(pid, x, y, w, h, band, blocking, tall, height, kind, comment))
    return "\n".join(lines)

POI_SUBS = [
    ('Poi(level, "millow_road", "Millow Road", "road", -24f, -18f, "west_wilds");',
     'Poi(level, "millow_road", "Millow Road Cart", "secret", -24f, -18f, "west_wilds"); // Q-8d minor (was road micro)'),
    ('Poi(level, "south_graves_road", "South Graves Road", "road", -18f, -38f, "west_wilds");',
     'Poi(level, "south_graves_road", "South Graves Memorial", "secret", -18f, -38f, "west_wilds"); // Q-8d minor'),
    ('Poi(level, "veywatch_road", "Veywatch Road", "road", 42f, 22f, "banner_road");',
     'Poi(level, "veywatch_road", "Veywatch Scout Camp", "landmark", 42f, 22f, "banner_road"); // Q-8d minor, non-combat'),
]

def patch_west(src, label):
    old = "\n".join(l for l in src.splitlines() if '"west_edge_' in l and "Prop(level" in l)
    if old.count("west_edge_") != 16:
        errs.append(f"{label}: expected 16 west_edge lines, found {old.count('west_edge_')}")
    else:
        src = src.replace(old, border_block(), 1)
    for old_p, new_p in POI_SUBS:
        src = sub(src, old_p, new_p, f"{label} poi")
    # Vista open pre-boss: checkpoint becomes open arch + split pylons so
    # the arch footprint does not clip the lane; city gate A1 stays locked.
    src = sub(src,
        'Prop(level, "gate_aldenmere_checkpoint", 14f, 48f, 4f, 0.6f, 0, true, true, 2.6f, "gate");',
        'Prop(level, "gate_aldenmere_checkpoint", 14f, 48f, 4f, 0.6f, 0, false, true, 2.6f, "gate"); // Q-8b open cordon arch (vista teaser pre-boss); pylons below carry collision\n'
        '            Prop(level, "column_checkpoint_pylon_w", 13.7f, 48f, 0.6f, 0.6f, 0, true, true, 2.6f, "column");\n'
        '            Prop(level, "column_checkpoint_pylon_e", 17.7f, 48f, 0.6f, 0.6f, 0, true, true, 2.6f, "column");',
        f"{label} checkpoint arch")
    return src

def main():
    src = {}
    for rel in FILES:
        p = ROOT / rel
        if not p.exists():
            errs.append(f"MISSING live file {rel}")
            continue
        src[rel] = p.read_text()
        for tree in ("copy", "patched"):
            dst = HERE / tree / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(p, dst)
    if errs:
        print("\n".join(errs)); return 1
    out = dict(src)

    out["Assets/Data/WestMapLevel.cs"] = patch_west(src["Assets/Data/WestMapLevel.cs"], "west")
    out["Assets/Data/TiledWestMap.cs"] = patch_west(src["Assets/Data/TiledWestMap.cs"], "tiled")
    # West-only stale comment truth (vista sealed -> open arch).
    w = out["Assets/Data/WestMapLevel.cs"]
    w = sub(w, "    ///  4. Aldenmere vista precinct is sealed pre-boss: the approach road",
               "    ///  4. Aldenmere vista precinct is OPEN pre-boss (Q-8b teaser): the approach road", "west hdr1")
    w = sub(w, "    ///     but the vista sits in a walled precinct whose only entry is\n    ///     the checkpoint gate \"gate_aldenmere_checkpoint\", keyed to\n    ///     remnant_broken; the city gate line runs pylon-to-precinct-wall\n    ///     so the city side stays unreachable in Ch.1.",
               "    ///     and the vista shelf is reachable through the open checkpoint\n    ///     arch \"gate_aldenmere_checkpoint\" (non-blocking, split pylons);\n    ///     the city gate line (A1) runs pylon-to-precinct-wall so the\n    ///     city side stays unreachable in Ch.1.", "west hdr2")
    out["Assets/Data/WestMapLevel.cs"] = w

    enc = src["Assets/Gameplay/Enemies/WestEncounterPlacement.cs"]
    packs = """
            // Q-8d content-cadence packs (west_wilds 0.25 connective zone
            // had no pack: Sanctuary->Millow / Briarford->Millow legs were
            // empty walking). Threat 8 / 9 (standard 8-12), 5 live each
            // (<=6 cap), <=2 same role, existing roles only. Ch.1 attack
            // token cap is 1 (TelegraphRules.AttackTokensChapter1), so
            // simultaneous telegraphs <=1 <=3 by construction. Static
            // homes: no patrol system exists (leash only).
            Add(packs, "millow_road_ambush", "west_wilds", EnemyRole.FrontLine, -27f, -18f);
            Add(packs, "millow_road_ambush", "west_wilds", EnemyRole.FrontLine, -21f, -14f);
            Add(packs, "millow_road_ambush", "west_wilds", EnemyRole.Rusher, -24f, -19f);
            Add(packs, "millow_road_ambush", "west_wilds", EnemyRole.Swarm, -28f, -15f);
            Add(packs, "millow_road_ambush", "west_wilds", EnemyRole.Swarm, -20f, -17f);
            Add(packs, "south_graves_patrol", "west_wilds", EnemyRole.FrontLine, -20f, -38f);
            Add(packs, "south_graves_patrol", "west_wilds", EnemyRole.FrontLine, -15f, -41f);
            Add(packs, "south_graves_patrol", "west_wilds", EnemyRole.Shield, -17f, -37f);
            Add(packs, "south_graves_patrol", "west_wilds", EnemyRole.Swarm, -22f, -41f);
            Add(packs, "south_graves_patrol", "west_wilds", EnemyRole.Swarm, -14f, -38f);
"""
    enc = sub(enc, "\n            return packs;", packs + "\n            return packs;", "enc packs")
    out["Assets/Gameplay/Enemies/WestEncounterPlacement.cs"] = enc

    val = src["Tools/validate_west_map.py"]
    val = sub(val, 'check(len(edge_segments) == 16,',
              'check(len(edge_segments) == 61,  # Q-8: 16 segments, diegetic sub-props (mouths are crossing_* props)', "val edge count")
    val = sub(val, 'f"boundary walls authored per streaming cell: {len(edge_segments)} segments")',
              'f"boundary sub-props authored per streaming cell: {len(edge_segments)}")\n'
              'for _cid in ("crossing_a2_corruption_seal", "crossing_s2_deep_marsh",\n'
              '             "crossing_s1_flood", "crossing_e2_deep_marsh",\n'
              '             "crossing_e1_cordon", "gate_aldenmere_vista"):\n'
              '    check(_cid in prop_ids, f"Q-8 crossing closure present: {_cid}")\n'
              '_generic_wall = [p["id"] for p in props if p["id"].startswith("west_edge_")\n'
              '                 and p["kind"] == "wall"\n'
              '                 and not p["id"].startswith(("west_edge_n_1", "west_edge_n_2"))]\n'
              'check(not _generic_wall,\n'
              '      f"Q-8 no generic perimeter wall outside retaining/city n_1/n_2: {_generic_wall}")',
              "val edge msg + crossings")
    val = sub(val, 'check(all(not p["blocking"] for p in props if p["kind"] == "pool"\n          and p["id"] not in WATERCOURSE),',
              'check(all(not p["blocking"] for p in props if p["kind"] == "pool"\n          and p["id"] not in WATERCOURSE\n          and not p["id"].startswith(("west_edge_", "crossing_"))),  # Q-8 border marsh pools block', "val pool")
    val = sub(val, '''check(leg(fresh, "aldenmere_gate_vista") is None
      and leg(pre_boss, "aldenmere_gate_vista") is None,
      "Aldenmere vista sealed pre-boss (checkpoint gate; Veywatch and "
      "corruption roads reach the approach, not the precinct)")
d = bfs(poi_at["veywatch_post"], True, False).get(poi_at["aldenmere_gate_vista"])
check(d is None, "Veywatch -> vista impossible pre-boss")''',
              '''check(leg(fresh, "aldenmere_gate_vista") is not None
      and leg(pre_boss, "aldenmere_gate_vista") is not None,
      "Q-8b Aldenmere vista open pre-boss (teaser shelf); city gate A1 locked")''', "val vista")
    val = sub(val, '''check(pre_boss.get((16, 53)) is None and post_boss.get((16, 53)) is not None,
      "vista shelf sealed pre-boss, reachable post-boss")''',
              '''check(pre_boss.get((16, 53)) is not None and post_boss.get((16, 53)) is not None,
      "Q-8b vista shelf reachable pre- and post-boss")''', "val shelf")
    val = sub(val, "check(len(packs) == 5 and len(homes) == 23,\n"
              '      f"encounter packs/homes authored: {len(packs)} packs, "\n'
              '      f"{len(homes)} homes")',
              "check(len(packs) == 7 and len(homes) == 33,  # Q-8d +2 cadence packs\n"
              '      f"encounter packs/homes authored: {len(packs)} packs, "\n'
              '      f"{len(homes)} homes")\n'
              'check(any(h["zone"] == "west_wilds" for h in homes),\n'
              '      "Q-8d west_wilds (0.25 connective) holds cadence packs")', "val packs")
    # combat-zone coverage: west_wilds 0.25 is below the >=0.30 rule; assert its packs explicitly
    out["Tools/validate_west_map.py"] = val

    selft = src["Assets/Data/WestMapSelfTests.cs"]
    selft = sub(selft, '''            if (checkpoint == null || !checkpoint.Blocking)
                failures.Add("Aldenmere checkpoint gate missing or non-blocking");''',
                '''            if (checkpoint == null || checkpoint.Blocking)
                failures.Add("Q-8b Aldenmere checkpoint arch missing or blocking (vista open pre-boss)");
            PropDef pylonW = FindProp(level, "column_checkpoint_pylon_w");
            PropDef pylonE = FindProp(level, "column_checkpoint_pylon_e");
            if (pylonW == null || !pylonW.Blocking || pylonE == null || !pylonE.Blocking)
                failures.Add("Q-8b checkpoint pylons missing or non-blocking");
            string[] crossings =
            {
                "crossing_a2_corruption_seal", "crossing_s2_deep_marsh",
                "crossing_s1_flood", "crossing_e2_deep_marsh",
                "crossing_e1_cordon",
            };
            for (int i = 0; i < crossings.Length; i++)
            {
                PropDef closure = FindProp(level, crossings[i]);
                if (closure == null || !closure.Blocking)
                    failures.Add("Q-8 crossing closure missing/non-blocking: "
                                 + crossings[i]);
            }''', "selftest vista+crossings")
    selft = sub(selft, '''            if (edgeSegments != 16)
                failures.Add("boundary wall segments != 16: " + edgeSegments);''',
                '''            if (edgeSegments != 61)
                failures.Add("Q-8 boundary sub-props != 61: " + edgeSegments);''', "selftest edge count")
    out["Assets/Data/WestMapSelfTests.cs"] = selft

    save = src["Assets/Gameplay/Combat/SaveLosSelfTests.cs"]
    save = sub(save, '''            // Checkpoint gate the flag opens must exist in West data
            // (blocker + occluder share the id; bootstrap toggles both).
            LevelDef west = WestMapLevel.Build();
            Check(f, "aldenmere checkpoint gate occludes",
                LevelLineOfSight.Build(west)
                    .Find(WestMapLevel.AldenmereCheckpointGateId) != null);''',
               '''            // Q-8b: checkpoint is an open arch (non-blocking, no
            // occluder; ElyraController/bootstrap toggles are null-safe
            // no-ops). The locked city gate A1 must still occlude.
            LevelDef west = WestMapLevel.Build();
            Check(f, "aldenmere city gate occludes (A1 locked)",
                LevelLineOfSight.Build(west)
                    .Find("gate_aldenmere_vista") != null);
            Check(f, "aldenmere checkpoint arch does not occlude (Q-8b open)",
                LevelLineOfSight.Build(west)
                    .Find(WestMapLevel.AldenmereCheckpointGateId) == null);''', "savelos checkpoint")
    out["Assets/Gameplay/Combat/SaveLosSelfTests.cs"] = save

    # QC fix round findings 2+4: explicit VisualKeyMap cases (preferred
    # over id renames; ids are new). Lore markers -> existing small
    # white-crystal glint key; corruption-ridge border crystals ->
    # existing prop_crystal_corruption (ProductionArt registry), never
    # Elyra-white prop_white_crystal_cluster.
    vk = src["Assets/Data/VisualKeyMap.cs"]
    vk = sub(vk, """                case "crystal":
                    if (id.IndexOf("secret", StringComparison.Ordinal) >= 0)
                        return "prop_white_crystal_secret";
                    return zoneId == "corruption_front"
                        || id.IndexOf("corruption", StringComparison.Ordinal) >= 0
                        ? "prop_crystal_corruption"
                        : "prop_white_crystal_cluster";""",
             """                case "crystal":
                    if (id.IndexOf("secret", StringComparison.Ordinal) >= 0)
                        return "prop_white_crystal_secret";
                    // Q-8 corruption-ridge border crystals sit outside
                    // the corruption_front zone rect: key them purple
                    // explicitly, never Elyra-white.
                    return zoneId == "corruption_front"
                        || id.IndexOf("corruption", StringComparison.Ordinal) >= 0
                        || id.StartsWith("west_edge_n_0", StringComparison.Ordinal)
                        || id.StartsWith("west_edge_w_3", StringComparison.Ordinal)
                        || id.StartsWith("crystal_a2", StringComparison.Ordinal)
                        || id == "crystal_s2_tendril"
                        || id == "crystal_border_w3_a"
                        ? "prop_crystal_corruption"
                        : "prop_white_crystal_cluster";""", "visualkey crystal")
    vk = sub(vk, """                    if (id.IndexOf("secret", StringComparison.Ordinal) >= 0
                        || id.IndexOf("cache", StringComparison.Ordinal) >= 0)
                        return "prop_white_crystal_secret";""",
             """                    if (id.IndexOf("secret", StringComparison.Ordinal) >= 0
                        || id.IndexOf("cache", StringComparison.Ordinal) >= 0)
                        return "prop_white_crystal_secret";
                    // Q-8 lore glints (cadence pockets): small crystal
                    // glint, same 0.7u key as secret/cache markers.
                    if (id.IndexOf("_lore", StringComparison.Ordinal) >= 0)
                        return "prop_white_crystal_secret";""", "visualkey lore marker")
    out["Assets/Data/VisualKeyMap.cs"] = vk

    # QC finding 1: deleted west_edge_n_0 expectation -> surviving wall
    # sub-props + new crossing/corruption/lore coverage assertions.
    vkt = src["Assets/Data/VisualKeySelfTests.cs"]
    vkt = sub(vkt, '            ExpectProp(failures, west, "west_edge_n_0", "prop_wall_marble");',
              """            // Q-8: generic west_edge_n_0 deleted (corruption ridge
            // sub-props); wall read survives only on n_1/n_2.
            ExpectProp(failures, west, "west_edge_n_2_a", "prop_wall_marble");
            ExpectProp(failures, west, "west_edge_n_1_a", "prop_wall_marble");
            // Q-8 corruption-ridge crystals are purple, not Elyra-white.
            ExpectProp(failures, west, "west_edge_n_0_a",
                "prop_crystal_corruption");
            ExpectProp(failures, west, "west_edge_w_3_a",
                "prop_crystal_corruption");
            ExpectProp(failures, west, "crossing_a2_corruption_seal",
                "prop_crystal_corruption");
            ExpectProp(failures, west, "crystal_a2_a",
                "prop_crystal_corruption");
            ExpectProp(failures, west, "crystal_s2_tendril",
                "prop_crystal_corruption");
            ExpectProp(failures, west, "crystal_border_w3_a",
                "prop_crystal_corruption");
            // Q-8 lore markers resolve (no null/grey fallback).
            ExpectProp(failures, west, "marker_millow_road_lore",
                "prop_white_crystal_secret");
            ExpectProp(failures, west, "marker_south_memorial_lore",
                "prop_white_crystal_secret");
            ExpectProp(failures, west, "marker_veywatch_scout_lore",
                "prop_white_crystal_secret");
            // Q-8 crossing closures (marble-gate key for cordon/barrier
            // is labelled Q-2/Phase-B read debt, see INTEGRATION.md).
            ExpectProp(failures, west, "crossing_e1_cordon",
                "prop_gate_marble");
            ExpectProp(failures, west, "gate_s1_causeway_barrier",
                "prop_gate_marble");
            ExpectProp(failures, west, "crossing_s1_flood",
                "prop_corruption_pool");
            ExpectProp(failures, west, "crossing_s2_deep_marsh",
                "prop_corruption_pool");
            ExpectProp(failures, west, "crossing_e2_deep_marsh",
                "prop_corruption_pool");""", "visualkey selftests q8")
    out["Assets/Data/VisualKeySelfTests.cs"] = vkt

    # QC finding 3: packs 5 -> 7 (Q-8d cadence packs).
    est = src["Assets/Gameplay/Enemies/EnemySelfTests.cs"]
    est = sub(est, "            Check(failures, packs.Count == 5,",
              "            Check(failures, packs.Count == 7, // Q-8d +2 cadence packs",
              "enemy selftests packs")
    out["Assets/Gameplay/Enemies/EnemySelfTests.cs"] = est


    if errs:
        print("FAIL closed, patched tree NOT written:")
        for e in errs: print(" ", e)
        return 1

    patch_parts = []
    for rel in FILES:
        if rel not in PATCHED:
            continue
        (HERE / "patched" / rel).write_text(out[rel])
        diff = difflib.unified_diff(
            src[rel].splitlines(keepends=True), out[rel].splitlines(keepends=True),
            fromfile=f"a/{rel}", tofile=f"b/{rel}")
        patch_parts.append("".join(diff))
    (HERE / "q8-geometry.patch").write_text("".join(patch_parts))
    for rel in FILES:
        h = hashlib.sha256(src[rel].encode()).hexdigest()[:12]
        print(f"{rel} live sha256:{h} {'PATCHED' if rel in PATCHED else 'copy-only'}")
    print(f"border sub-props west_edge_*={sum(1 for _,_,ps in BORDER for p in ps if p[0].startswith('west_edge_'))} "
          f"mouth closures={sum(1 for _,_,ps in BORDER for p in ps if p[0].startswith('crossing_'))} insets={len(INSETS)}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
