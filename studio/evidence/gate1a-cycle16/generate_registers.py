# SUPERSEDED by D28 (2026-12-28): border FAIL rows below are
# historical; do not regenerate as current verdicts. See
# studio/evidence/gate-softgate-cycle18/ + LEDGER D28.
#!/usr/bin/env python3
"""Gate 1A cycle16 register generator (maker, C2-PLACE-01 advance).

Parses C16 rows from logs/01-test_gate1a_cycle16.log (live headless
enumeration) and writes the G2/G3/G9/G10 registers beside this file.
Placeholder rows are curated below; every `where` path is checked to
exist in the repo so the inventory cannot silently go stale.
Re-run: python3 generate_registers.py   (from this directory)
Honest scope: registers/heatmap/matrix are maker artefacts. They
pass no criterion: marker-off human leg, uncoached diary, device
and Neonyne verdicts are NOT RUN; Gate 1A stays 0/2.
"""
import csv
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
LOG = os.path.join(HERE, "logs", "01-test_gate1a_cycle16.log")


def rows(prefix):
    out = []
    with open(LOG) as f:
        for line in f:
            line = line.strip()
            if line.startswith("C16 " + prefix + " "):
                out.append(line[len("C16 " + prefix + " "):])
    return out


def kv(text):
    return dict(re.findall(r"(\w+)=([^\s]+)", text))


def write_csv(name, header, data):
    path = os.path.join(HERE, name)
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(data)
    print(f"{name}: {len(data)} rows")
    return path


def main():
    # --- G2/G10 POI cadence + heatmap -------------------------------
    pois = []
    for r in rows("POI"):
        m = re.match(r"(\S+) pos=([-\d.]+),([-\d.]+) nn=(\S+) "
                     r"nn_m=([\d.]+) nn_s=([\d.]+)", r)
        assert m, r
        pois.append([m.group(1), float(m.group(2)), float(m.group(3)),
                     m.group(4), float(m.group(5)), float(m.group(6))])
    summary = kv(rows("POI_SUMMARY")[0])
    assert int(summary["n"]) == len(pois), (summary, len(pois))
    assert float(summary["p90_nn_s"]) <= 45.0
    write_csv("poi-cadence.csv",
              ["poi", "x_m", "z_m", "nearest_poi", "nn_m", "nn_s_at_5.2mps"],
              pois)

    # Heatmap: 10 m bins, x -70..70, z -50..50. Cell = POI count,
    # '.' = empty (cadence desert candidate if on a walk line).
    bins = {}
    for name, x, z, *_ in pois:
        key = (math.floor(x / 10) * 10, math.floor(z / 10) * 10)
        bins.setdefault(key, []).append(name)
    heat = []
    for z in range(-50, 50, 10):
        row = [z]
        for x in range(-70, 70, 10):
            row.append(len(bins.get((x, z), [])))
        heat.append(row)
    write_csv("poi-cadence-heatmap.csv",
              ["z_bin_m"] + [f"x{x}" for x in range(-70, 70, 10)], heat)
    with open(os.path.join(HERE, "poi-cadence-heatmap.md"), "w") as f:
        f.write("# POI cadence heatmap (G2/G10, cycle16 maker)\n\n"
                f"Unique POIs n={len(pois)} (3 coincident aliases "
                "deduped in test), NN p90 "
                f"{summary['p90_nn_s']} s, max NN "
                f"{summary['max_nn_s']} s at 5.2 m/s authored speed "
                "(geometry proxy for POI p90 <= 45 s; marker-off "
                "human leg NOT RUN).\n\n"
                "10 m bins; digit = POIs in bin, `.` = none. "
                "Rows z=-50 (north) to z=40 (south), cols x=-70..60.\n\n```\n")
        for row in heat:
            f.write(f"z={row[0]:>4} " + "".join(
                str(c) if c else "." for c in row[1:]) + "\n")
        f.write("```\n\nBins with POIs:\n\n")
        for (x, z), names in sorted(bins.items()):
            f.write(f"- x{x}..{x+10}, z{z}..{z+10}: "
                    + ", ".join(names) + "\n")
        f.write("\nReading: POIs cluster on the Briarford/ford/"
                "shrine triangle; the two sealed gates (veywatch "
                "48,-36; aldenmere 64,0) are the cadence edge "
                "(NN 6.2 s / 6.8 s) and the battlefield rusher "
                "(-30,-14) is the western edge. No NN desert "
                ">45 s exists in the authored set; empty bins "
                "north/south of town are dressing/outskirts, not "
                "authored POI space. Whether a marker-off player "
                "*finds* these is the uncoached probe (NOT RUN).\n")
    print("poi-cadence-heatmap.md written")

    # --- G2/G10 border register -------------------------------------
    borders = []
    for r in rows("BORDER"):
        m = re.match(r"(\S+) kind=(\S+) state=(\S+) flag=(\S*) "
                     r"pos=([-\d.]+),([-\d.]+) radius=([\d.]+)", r)
        assert m, r
        borders.append([m.group(1), m.group(2), m.group(3),
                        m.group(4), m.group(5), m.group(6),
                        m.group(7), "registry"])
    gaps = [
        ["GAP-BRIDGE-PLAIN", "border_gap", "FAIL", "", "95", "0",
         "", "ModelStreaming bridge plain 1100x1100 m walkable, no "
         "enclosing diegetic border body in Ch1; sealed gates can "
         "be walked around on the plain (game/scripts/world/"
         "model_streaming.gd _bridge_ground)"],
        ["GAP-VISTA-FALLBACK", "border_gap", "FAIL", "", "58", "-20",
         "", "west_aldenmere_vista fallback box foot 18.50x28.37 m "
         "h=9.54 (shrunk AABB x0.8) = large invisible-wall volume "
         "east of town, off-route (town-cycle2 flag, still open)"],
        ["west_ch1 (streamed ring town)", "dormant_region",
         "refused", "PH-01", "-190", "0", "82",
         "force_load refused, loads_started=0 asserted; no authored "
         "content inside dormant ground (RegionAuthoring.validate)"],
        ["flag_region_west_open", "story_gate", "meal_gated", "",
         "", "", "", "set only with flag_first_meal_done on "
         "ch1_briarford finish; boss/outro never sets it "
         "(quest_second_bowl.gd); any-order human proof NOT RUN"],
        ["marker_mode=Off", "setting", "selectable", "", "", "",
         "", "Off selectable in Main3D; marker-off legibility "
         "human leg NOT RUN"],
    ]
    write_csv("q8-border-register.csv",
              ["id", "kind", "state", "story_flag", "x_m", "z_m",
               "radius_m", "note"],
              borders + gaps)

    # --- G3 every-prop matrix ---------------------------------------
    props = []
    for r in rows("PROP"):
        m = re.match(r"(\S+) class=(\S+) h=([\d.]+)"
                     r"(?: foot=([\d.]+)x([\d.]+) "
                     r"W:(\w+) E:(\w+) N:(\w+) S:(\w+) shapes=(\d+))?",
                     r)
        assert m, r
        props.append([m.group(1), m.group(2), m.group(3),
                      m.group(4) or "", m.group(5) or "",
                      m.group(6) or "", m.group(7) or "",
                      m.group(8) or "", m.group(9) or "",
                      m.group(10) or ""])
    ps = kv(rows("PROP_SUMMARY")[0])
    assert int(ps["rows"]) == len(props) == 136
    assert int(ps["unblocked_dirs"]) == 0
    write_csv("g3-prop-matrix.csv",
              ["placement", "class", "height_m", "foot_x_m",
               "foot_z_m", "approach_W", "approach_E", "approach_N",
               "approach_S", "collision_shapes"], props)
    dressing = []
    for r in rows("DRESSING"):
        m = re.match(r"(\S+) class=(\S+) placements=(\d+)", r)
        assert m, r
        dressing.append([m.group(1), m.group(2), m.group(3)])
    ds = kv(rows("DRESSING_SUMMARY")[0])
    assert int(ds["solid"]) == sum(int(d[2]) for d in dressing
                                    if d[1] == "solid")
    write_csv("g3-dressing-matrix.csv",
              ["dressing_id", "class", "placements"], dressing)
    catalog = []
    for r in rows("CATALOG"):
        d = kv(r)
        catalog.append([d["disposition"], d["count"]])
    write_csv("g3-region-catalog.csv", ["disposition", "count"],
              catalog)

    # --- G9 placeholder inventory -----------------------------------
    # id, item, where (repo-relative, must exist), status,
    # on_main_route, replaced_by / exit, gate
    inv = [
        ["PH-01", "Elyra capsule proto body (fallback visual)",
         "game/scripts/combat3d/player_proto.gd", "placeholder",
         "yes-fallback", "HD-2D 256x384 cast, Neonyne look verdict",
         "G9/G1A-P1"],
        ["PH-02", "Enemy capsule protos + crystal dressing",
         "game/scripts/combat3d/remnant_dummy.gd", "placeholder",
         "yes-fallback", "detailed 2D cast sprites (candidate)",
         "G9/G1A-P1"],
        ["PH-03", "Code-drawn placeholder body fallbacks (2D)",
         "game/scripts/elyra.gd", "placeholder", "fallback",
         "final sprites; keep fallbacks until then", "G9"],
        ["PH-04", "Code-drawn fallback shrine",
         "game/scripts/sanctuary.gd", "placeholder", "fallback",
         "candidate shrine sprite/model", "G9"],
        ["PH-05", "Spec-stub skill behaviours (8 of 9 skills "
         "candidate-labelled, 1 real; cycle16 pin)",
         "game/scripts/shard_forms.gd", "spec-stub", "yes",
         "per-skill real behaviour + independent QC", "G9/G4"],
        ["PH-06", "3D-proto skill working labels, forms exposed "
         "from spawn on 3D path",
         "game/scripts/combat3d/form_kit.gd", "candidate", "yes",
         "canon ids/behaviour + unlock gating on 3D path", "G9/G4"],
        ["PH-07", "Greybox Briarford geometry (replaced/hidden "
         "where models land; streets/plaza/ford stay)",
         "game/scripts/world/greybox_briarford.gd", "greybox",
         "yes-partial", "iso 3D town candidate set + EF9 verdict",
         "G9/G1A-P1"],
        ["PH-08", "Dormant streamed west ring town (PH-01 ruling)",
         "game/scripts/world/region_authoring.gd", "dormant",
         "no", "stays dormant; Briarford is the Ch1 town", "G9/G10"],
        ["PH-09", "Consumable model undecided (data contract only)",
         "game/scripts/systems/balance_tables.gd", "undecided",
         "no", "Neonyne decision (charges/items/none)", "G9"],
        ["PH-10", "Ch2 dialogue absent (sequence_id null, flagged)",
         "game/data/dialogue_index.json", "absent", "no",
         "authorised Ch2 dialogue", "G9"],
        ["PH-11", "Cast catalogue candidate_not_final (portraits "
         "+ static single-frame NPC bodies, animation owed)",
         "game/scripts/ui/cast_catalog.gd", "candidate", "yes",
         "final cast family + Neonyne look verdict", "G9/G1A-P1"],
        ["PH-12", "Candidate audio wiring (listening NOT RUN)",
         "game/scripts/audio/audio_wiring.gd", "candidate", "yes",
         "production audio listened on POCO", "G9/G1A-P2"],
        ["PH-13", "Candidate combat VFX / telegraph presentation",
         "game/scripts/combat/combat_vfx.gd", "candidate", "yes",
         "phone-size readability proof", "G9/G4"],
        ["PH-14", "Authored dressing candidate GLBs (42 solid + "
         "187 soft placements, cycle16 matrix)",
         "game/scripts/world/authored_dressing.gd", "candidate",
         "yes", "final town set after EF9 ranking", "G9/G3"],
        ["PH-15", "Briarford model town candidate set (136 "
         "placements, cycle16 matrix; GLB door scale EF6 pending)",
         "game/scenes/world/briarford_models.gd", "candidate",
         "yes", "EF9 A/B + asset rescale approval", "G9/G3"],
        ["PH-16", "Sanctuary service stub UI (repair/skill-reset, "
         "unreachable from live interact, cycle12)",
         "game/scripts/ui/service_screen.gd", "stub", "no",
         "live UI reachability ruling + playtest", "G9/G5"],
        ["PH-17", "Map/objective/journal data-bound stub screen",
         "game/scripts/ui/map_objective_journal_screen.gd", "stub",
         "yes", "final UI kit pass + device touch proof", "G9/G8"],
        ["PH-18", "NPC low-poly staging bodies (candidate)",
         "game/scripts/world/npc_staging.gd", "candidate", "yes",
         "detailed 2D NPC sprites (candidate, look verdict)",
         "G9/G1A-P1"],
        ["PH-19", "Ch1 dialogue candidate text",
         "game/data/dialogue_ch1_main.json", "candidate", "yes",
         "writer final pass", "G9"],
        ["PH-20", "Region catalog candidate models (324 placed / "
         "194 lod1 / 17 state_alternate / 15 texture / 4 excluded)",
         "game/scripts/world/region_models.gd", "candidate",
         "partial", "shipped-set final list (residency lane)",
         "G9/G1A-P1"],
    ]
    for row in inv:
        path = os.path.join(REPO, row[2])
        assert os.path.exists(path), f"inventory path missing: {row}"
    write_csv("placeholder-inventory.csv",
              ["id", "item", "where", "status", "on_main_route",
               "replaced_by_exit", "gate"], inv)
    on_route = sum(1 for r in inv if r[4].startswith("yes"))
    print(f"placeholder rows={len(inv)} on_main_route={on_route} "
          "strictly_final=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
