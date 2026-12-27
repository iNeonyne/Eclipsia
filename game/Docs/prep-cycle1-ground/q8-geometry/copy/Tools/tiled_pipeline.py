#!/usr/bin/env python3
"""Tiled map pipeline for Eclipsia (West / Chapter 1).

Tiled is the map authoring tool; Unity runtime data stays LevelDef C#.

  export : Assets/Data/Gate1ALevel.cs + WestMapLevel.cs
           -> Maps/west.tmx (+ Maps/eclipsia_ground.tsx + tileset sheet)
  import : Maps/west.tmx -> Assets/Data/TiledWestMap.cs (generated)
  validate: TMX == authored C# == generated C# (ids, order, rects, flags)

Coordinate contract (documented in Docs/TILED-PIPELINE.md):
  game: x east, y north, Rect2 = min corner + size, bounds (-64,-64,128,128)
  Tiled: isometric, 128x128 tiles, tile 96x48 (Tier A, PPU 48 standard)
         tile col tx = gx + 64          (west -> east)
         tile row ty = 64 - gy_top      (north -> south)
  Object pixel x = tx*48, y = ty*48, width = w*48, height = h*48
  (Tiled iso object space: 48px per tile on both axes; verified with
  tmxrasterizer bbox test 2026-12-26).
  Import inverts exactly that. Sub-unit footprints survive because object
  rects are float pixels, not tile cells.

What is NOT in the TMX (separate migration surfaces, never silently
dropped): encounters (WestEncounterPlacement), dialogue/chapter triggers,
sanctuary registration, road centrelines (VisualKeyMap), candidate
placements, baked Addressables cells. Moving geometry in Tiled requires
re-validating those; see Docs/TILED-PIPELINE.md.
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import quoteattr

ROOT = Path(__file__).resolve().parent.parent
MAPS = ROOT / "Maps"
TMX = MAPS / "west.tmx"
TSX = MAPS / "eclipsia_ground.tsx"
SHEET = MAPS / "eclipsia_ground_tiles.png"
GENERATED = ROOT / "Assets/Data/TiledWestMap.cs"
TILE_W, TILE_H = 96, 48
OBJ_PX = 48  # Tiled isometric object pixels per tile, both axes
BOUNDS = (-64.0, -64.0, 128.0, 128.0)
# Tier A production tiles, fixed order = gid-1 index. Regenerated sheet,
# never the stale ch1_environment_tiles_sheet.png.
TILES = ["tile_grass", "tile_grass_b", "tile_field", "tile_dirt_path",
         "tile_dirt_path_b", "tile_road", "tile_stone", "tile_stone_b",
         "tile_crater", "tile_sanctuary_floor", "tile_sanctuary_floor_b",
         "tile_village_plaza", "tile_graves_ground", "tile_corruption_ground"]
ZONE_TILE = {"crater": "tile_crater", "approach": "tile_stone",
             "sanctuary": "tile_sanctuary_floor", "causeway": "tile_stone",
             "clearing": "tile_grass", "banner_road": "tile_grass",
             "briarford": "tile_village_plaza", "millow": "tile_field",
             "veywatch": "tile_village_plaza",
             "aldenmere_approach": "tile_stone_b", "graves": "tile_graves_ground",
             "corruption_front": "tile_corruption_ground",
             "west_wilds": "tile_grass"}
PROP_KINDS = {"wall", "column", "shrine", "banner", "pool", "rubble",
              "crystal", "marker", "boss", "gate", "house", "tree", "grave",
              "signpost", "wagon", "bush", "well", "stall"}
ANCHORS = ["shrine", "gate_resonance", "gate_aldenmere_checkpoint",
           "remnant_boss", "marker_nia", "marker_maren", "marker_alba"]
REMOVED = ["sanct_wall_e", "clear_wall_n", "crater_rim_s", "crater_rim_w"]


def num(s):
    return float(s.rstrip("f"))


PROP_RE = re.compile(
    r'(?m)^\s+Prop\(level,\s*(?:"([^"]+)"|ResonanceGateId),\s*([-\d.]+)f?,'
    r'\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*(\d+),'
    r'\s*(true|false),\s*(true|false),\s*([-\d.]+)f?,\s*"([^"]+)"\)')
TERRACE_RE = re.compile(
    r'(?m)^\s+Terrace\(level,\s*"([^"]+)",\s*([-\d.]+)f?,\s*([-\d.]+)f?,'
    r'\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*(\d+)\)')
STAIR_RE = re.compile(
    r'(?m)^\s+Stair\(level,\s*"([^"]+)",\s*([-\d.]+)f?,\s*([-\d.]+)f?,'
    r'\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*(\d+),\s*(\d+),\s*"([xy])"\)')
ZONE_RE = re.compile(
    r'(?m)^\s+Zone\(level,\s*"([^"]+)",\s*([-\d.]+)f?,\s*([-\d.]+)f?,'
    r'\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*"([^"]+)",'
    r'\s*(?:"([^"]*)"|ResonanceFlag)\)')
EDGE_RE = re.compile(
    r'(?m)^\s+Edge\(level,\s*"([^"]+)",\s*"([^"]+)",'
    r'\s*(?:"([^"]*)"|ResonanceFlag)\)')
POI_RE = re.compile(
    r'(?m)^\s+Poi\(level,\s*"([^"]+)",\s*"([^"]+)",\s*"([^"]+)",'
    r'\s*([-\d.]+)f?,\s*([-\d.]+)f?,\s*"([^"]+)"\)')


def parse_authored():
    gate = (ROOT / "Assets/Data/Gate1ALevel.cs").read_text()
    west = (ROOT / "Assets/Data/WestMapLevel.cs").read_text()

    def props(src):
        return [dict(id=m.group(1) or "gate_resonance", x=num(m.group(2)),
                     y=num(m.group(3)), w=num(m.group(4)), h=num(m.group(5)),
                     band=int(m.group(6)), blocking=m.group(7) == "true",
                     tall=m.group(8) == "true", height=num(m.group(9)),
                     kind=m.group(10)) for m in PROP_RE.finditer(src)]

    def zones(src):
        return [dict(id=m.group(1), x=num(m.group(2)), y=num(m.group(3)),
                     w=num(m.group(4)), h=num(m.group(5)),
                     intensity=num(m.group(6)), beat=m.group(7),
                     grants=m.group(8) if m.group(8) is not None
                     else "dawnbrand_resonance")
                for m in ZONE_RE.finditer(src)]

    def edges(src):
        return [dict(frm=m.group(1), to=m.group(2),
                     requires=m.group(3) if m.group(3) is not None
                     else "dawnbrand_resonance")
                for m in EDGE_RE.finditer(src)]

    removed = re.findall(r'(?m)^\s+RemoveProp\(level,\s*"([^"]+)"\)', west)
    level = dict(
        id="west_region_greybox", bounds=BOUNDS, spawn=(-3.0, -3.0),
        start_zone="crater", goal_zone="clearing",
        props=[p for p in props(gate) if p["id"] not in removed] + props(west),
        terraces=[dict(id=m.group(1), x=num(m.group(2)), y=num(m.group(3)),
                       w=num(m.group(4)), h=num(m.group(5)),
                       band=int(m.group(6)))
                  for m in TERRACE_RE.finditer(gate + west)],
        stairs=[dict(id=m.group(1), x=num(m.group(2)), y=num(m.group(3)),
                     w=num(m.group(4)), h=num(m.group(5)),
                     frm=int(m.group(6)), to=int(m.group(7)),
                     axis=m.group(8))
                for m in STAIR_RE.finditer(gate + west)],
        zones=zones(gate) + zones(west),
        edges=edges(gate) + edges(west),
        pois=[dict(id=m.group(1), name=m.group(2), kind=m.group(3),
                   x=num(m.group(4)), y=num(m.group(5)), zone=m.group(6))
              for m in POI_RE.finditer(west)],
    )
    return level


# --- coordinate transforms -------------------------------------------------
def rect_to_tiled(x, y, w, h):
    return ((x - BOUNDS[0]) * OBJ_PX, (BOUNDS[1] + BOUNDS[3] - (y + h)) * OBJ_PX,
            w * OBJ_PX, h * OBJ_PX)


def rect_from_tiled(px, py, pw, ph):
    w, h = pw / OBJ_PX, ph / OBJ_PX
    return (px / OBJ_PX + BOUNDS[0],
            BOUNDS[1] + BOUNDS[3] - py / OBJ_PX - h, w, h)


def point_to_tiled(x, y):
    return ((x - BOUNDS[0]) * OBJ_PX, (BOUNDS[1] + BOUNDS[3] - y) * OBJ_PX)


def point_from_tiled(px, py):
    return (px / OBJ_PX + BOUNDS[0], BOUNDS[1] + BOUNDS[3] - py / OBJ_PX)


def fmt(v):
    return str(int(v)) if float(v) == int(v) else repr(round(float(v), 4))


def props_xml(pairs):
    out = ["   <properties>"]
    for name, value in pairs:
        if isinstance(value, bool):
            out.append(f'    <property name={quoteattr(name)} type="bool" '
                       f'value="{str(value).lower()}"/>')
        elif isinstance(value, int):
            out.append(f'    <property name={quoteattr(name)} type="int" '
                       f'value="{value}"/>')
        elif isinstance(value, float):
            out.append(f'    <property name={quoteattr(name)} type="float" '
                       f'value="{fmt(value)}"/>')
        else:
            out.append(f'    <property name={quoteattr(name)} '
                       f'value={quoteattr(str(value))}/>')
    out.append("   </properties>")
    return out


def export():
    level = parse_authored()
    MAPS.mkdir(exist_ok=True)
    # Regenerate tileset sheet from individual production PNGs (PIL packer).
    from PIL import Image
    cols = 7
    rows = (len(TILES) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * TILE_W, rows * TILE_H), (0, 0, 0, 0))
    for i, name in enumerate(TILES):
        src = (ROOT / "Assets/Presentation/Production/Environment"
               / f"{name}.png")
        im = Image.open(src)
        assert im.size == (TILE_W, TILE_H), (name, im.size)
        sheet.paste(im, ((i % cols) * TILE_W, (i // cols) * TILE_H))
    sheet.save(SHEET)
    TSX.write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<tileset version="1.10" tiledversion="1.12.2" name="eclipsia_ground" '
        f'tilewidth="{TILE_W}" tileheight="{TILE_H}" tilecount="{len(TILES)}" '
        f'columns="{cols}">\n'
        f' <image source="eclipsia_ground_tiles.png" '
        f'width="{cols * TILE_W}" height="{rows * TILE_H}"/>\n'
        + "".join(f' <tile id="{i}"><properties>'
                  f'<property name="key" value="{name}"/></properties></tile>\n'
                  for i, name in enumerate(TILES))
        + "</tileset>\n")

    # Ground layer: editor reference by zone (runtime ground still comes
    # from VisualKeyMap until ground-painting migration).
    def zone_at(x, y):
        best, area = "west_wilds", 1e18
        for z in level["zones"]:
            if z["x"] <= x < z["x"] + z["w"] and z["y"] <= y < z["y"] + z["h"]:
                if z["w"] * z["h"] < area:
                    best, area = z["id"], z["w"] * z["h"]
        return best

    gids = []
    for ty in range(128):
        gy = 63.5 - ty
        for tx in range(128):
            gids.append(TILES.index(ZONE_TILE[zone_at(tx - 63.5, gy)]) + 1)
    csv = ",\n".join(",".join(str(g) for g in gids[r * 128:(r + 1) * 128])
                     for r in range(128))

    oid = [0]

    def obj(name, typ, px, py, pw, ph, pairs):
        oid[0] += 1
        lines = [f'  <object id="{oid[0]}" name={quoteattr(name)} '
                 f'type={quoteattr(typ)} x="{fmt(px)}" y="{fmt(py)}" '
                 f'width="{fmt(pw)}" height="{fmt(ph)}">']
        lines += props_xml(pairs)
        lines.append("  </object>")
        return lines

    layers = []
    # props
    body = []
    for i, p in enumerate(level["props"]):
        body += obj(p["id"], p["kind"], *rect_to_tiled(p["x"], p["y"], p["w"], p["h"]),
                    [("order", i), ("band", p["band"]),
                     ("blocking", p["blocking"]), ("tall", p["tall"]),
                     ("heightUnits", p["height"]), ("kind", p["kind"])])
    layers.append(("props", body))
    body = []
    for i, t in enumerate(level["terraces"]):
        body += obj(t["id"], "terrace", *rect_to_tiled(t["x"], t["y"], t["w"], t["h"]),
                    [("order", i), ("band", t["band"])])
    layers.append(("terraces", body))
    body = []
    for i, s in enumerate(level["stairs"]):
        body += obj(s["id"], "stair", *rect_to_tiled(s["x"], s["y"], s["w"], s["h"]),
                    [("order", i), ("fromBand", s["frm"]), ("toBand", s["to"]),
                     ("axis", s["axis"])])
    layers.append(("stairs", body))
    body = []
    for i, z in enumerate(level["zones"]):
        body += obj(z["id"], "zone", *rect_to_tiled(z["x"], z["y"], z["w"], z["h"]),
                    [("order", i), ("intensity", z["intensity"]),
                     ("beat", z["beat"]), ("grantsFlag", z["grants"])])
    layers.append(("zones", body))
    zc = {z["id"]: (z["x"] + z["w"] / 2, z["y"] + z["h"] / 2)
          for z in level["zones"]}
    body = []
    for i, e in enumerate(level["edges"]):
        px, py = point_to_tiled(*zc[e["frm"]])
        body += obj(f'{e["frm"]}->{e["to"]}', "edge", px, py, 0, 0,
                    [("order", i), ("from", e["frm"]), ("to", e["to"]),
                     ("requiresFlag", e["requires"])])
    layers.append(("edges", body))
    body = []
    for i, p in enumerate(level["pois"]):
        px, py = point_to_tiled(p["x"], p["y"])
        body += obj(p["id"], p["kind"], px, py, 0, 0,
                    [("order", i), ("displayName", p["name"]),
                     ("kind", p["kind"]), ("zoneId", p["zone"])])
    layers.append(("pois", body))
    px, py = point_to_tiled(*level["spawn"])
    layers.append(("spawn", obj("spawn", "spawn", px, py, 0, 0, [])))

    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<map version="1.10" tiledversion="1.12.2" orientation="isometric" '
           'renderorder="right-down" width="128" height="128" '
           f'tilewidth="{TILE_W}" tileheight="{TILE_H}" infinite="0" '
           f'nextlayerid="{len(layers) + 2}" nextobjectid="{oid[0] + 1}">']
    out += props_xml([("levelId", level["id"]), ("startZone", level["start_zone"]),
                      ("goalZone", level["goal_zone"]),
                      ("bounds", "-64,-64,128,128")])
    out.append(' <tileset firstgid="1" source="eclipsia_ground.tsx"/>')
    out.append(' <layer id="1" name="ground" width="128" height="128">')
    out.append('  <data encoding="csv">')
    out.append(csv)
    out.append('  </data>\n </layer>')
    for li, (name, body) in enumerate(layers, start=2):
        out.append(f' <objectgroup id="{li}" name="{name}">')
        out += body
        out.append(' </objectgroup>')
    out.append('</map>')
    TMX.write_text("\n".join(out) + "\n")
    print(f"exported {TMX}: {len(level['props'])} props, "
          f"{len(level['zones'])} zones, {len(level['edges'])} edges, "
          f"{len(level['pois'])} POIs, {len(level['terraces'])} terraces, "
          f"{len(level['stairs'])} stairs")


def read_tmx():
    root = ET.parse(TMX).getroot()
    assert root.get("orientation") == "isometric", root.get("orientation")

    def properties(el):
        d = {}
        for p in el.findall("./properties/property"):
            v, t = p.get("value", ""), p.get("type")
            d[p.get("name")] = (v == "true" if t == "bool" else
                                int(v) if t == "int" else
                                float(v) if t == "float" else v)
        return d

    mp = properties(root)
    layers = {g.get("name"): g for g in root.findall("objectgroup")}

    def objects(name):
        items = []
        for o in layers[name].findall("object"):
            if o.get("rotation") not in (None, "0"):
                raise ValueError(f"rotated object not representable: {o.get('name')}")
            if o.find("polygon") is not None or o.find("ellipse") is not None:
                raise ValueError(f"non-rect object not representable: {o.get('name')}")
            items.append((o, properties(o)))
        items.sort(key=lambda it: it[1].get("order", 0))
        return items

    def rect(o):
        return rect_from_tiled(float(o.get("x")), float(o.get("y")),
                               float(o.get("width", 0)),
                               float(o.get("height", 0)))

    level = dict(id=mp["levelId"], bounds=tuple(float(v) for v in mp["bounds"].split(",")),
                 start_zone=mp["startZone"], goal_zone=mp["goalZone"],
                 props=[], terraces=[], stairs=[], zones=[], edges=[], pois=[])
    for o, p in objects("props"):
        x, y, w, h = rect(o)
        level["props"].append(dict(id=o.get("name"), x=x, y=y, w=w, h=h,
                                   band=p["band"], blocking=p["blocking"],
                                   tall=p["tall"], height=p["heightUnits"],
                                   kind=p["kind"]))
    for o, p in objects("terraces"):
        x, y, w, h = rect(o)
        level["terraces"].append(dict(id=o.get("name"), x=x, y=y, w=w, h=h,
                                      band=p["band"]))
    for o, p in objects("stairs"):
        x, y, w, h = rect(o)
        level["stairs"].append(dict(id=o.get("name"), x=x, y=y, w=w, h=h,
                                    frm=p["fromBand"], to=p["toBand"],
                                    axis=p["axis"]))
    for o, p in objects("zones"):
        x, y, w, h = rect(o)
        level["zones"].append(dict(id=o.get("name"), x=x, y=y, w=w, h=h,
                                   intensity=p["intensity"], beat=p["beat"],
                                   grants=p["grantsFlag"]))
    for o, p in objects("edges"):
        level["edges"].append(dict(frm=p["from"], to=p["to"],
                                   requires=p["requiresFlag"]))
    for o, p in objects("pois"):
        x, y = point_from_tiled(float(o.get("x")), float(o.get("y")))
        level["pois"].append(dict(id=o.get("name"), name=p["displayName"],
                                  kind=p["kind"], x=x, y=y, zone=p["zoneId"]))
    spawn = layers["spawn"].find("object")
    level["spawn"] = point_from_tiled(float(spawn.get("x")),
                                      float(spawn.get("y")))
    return level


def fnum(v):
    s = fmt(v)
    return s + "f" if "." in s else s + "f"


def import_tmx():
    level = read_tmx()
    L = ["using Eclipsia.Core;",
         "",
         "namespace Eclipsia.Data",
         "{",
         "    /// <summary>GENERATED from Maps/west.tmx by",
         "    /// Tools/tiled_pipeline.py import. Do not hand-edit: edit the",
         "    /// map in Tiled, re-import, run validate_tiled_map.py.",
         "    /// One line per item, same authoring format as Gate1ALevel,",
         "    /// so headless validators can parse it.</summary>",
         "    public static class TiledWestMap",
         "    {",
         "        public static LevelDef Build()",
         "        {",
         "            var level = new LevelDef",
         "            {",
         f'                Id = "{level["id"]}",',
         f'                GroundBounds = new Rect2({fnum(level["bounds"][0])}, '
         f'{fnum(level["bounds"][1])}, {fnum(level["bounds"][2])}, '
         f'{fnum(level["bounds"][3])}),',
         f'                Spawn = new Vec2({fnum(level["spawn"][0])}, '
         f'{fnum(level["spawn"][1])}),',
         f'                StartZone = "{level["start_zone"]}",',
         f'                GoalZone = "{level["goal_zone"]}"',
         "            };"]
    for z in level["zones"]:
        L.append(f'            Zone(level, "{z["id"]}", {fnum(z["x"])}, '
                 f'{fnum(z["y"])}, {fnum(z["w"])}, {fnum(z["h"])}, '
                 f'{fnum(z["intensity"])}, "{z["beat"]}", "{z["grants"]}");')
    for e in level["edges"]:
        L.append(f'            Edge(level, "{e["frm"]}", "{e["to"]}", '
                 f'"{e["requires"]}");')
    for t in level["terraces"]:
        L.append(f'            Terrace(level, "{t["id"]}", {fnum(t["x"])}, '
                 f'{fnum(t["y"])}, {fnum(t["w"])}, {fnum(t["h"])}, {t["band"]});')
    for s in level["stairs"]:
        L.append(f'            Stair(level, "{s["id"]}", {fnum(s["x"])}, '
                 f'{fnum(s["y"])}, {fnum(s["w"])}, {fnum(s["h"])}, '
                 f'{s["frm"]}, {s["to"]}, "{s["axis"]}");')
    for p in level["props"]:
        L.append(f'            Prop(level, "{p["id"]}", {fnum(p["x"])}, '
                 f'{fnum(p["y"])}, {fnum(p["w"])}, {fnum(p["h"])}, {p["band"]}, '
                 f'{str(p["blocking"]).lower()}, {str(p["tall"]).lower()}, '
                 f'{fnum(p["height"])}, "{p["kind"]}");')
    for p in level["pois"]:
        L.append(f'            Poi(level, "{p["id"]}", "{p["name"]}", '
                 f'"{p["kind"]}", {fnum(p["x"])}, {fnum(p["y"])}, '
                 f'"{p["zone"]}");')
    L += ["            return level;",
          "        }",
          "",
          "        private static void Prop(LevelDef level, string id, float x, float y, float w, float h,",
          "                                 int band, bool blocking, bool tall, float heightUnits, string kind)",
          "        {",
          "            level.Props.Add(new PropDef(id, new Rect2(x, y, w, h), band, blocking, tall, heightUnits, kind));",
          "        }",
          "",
          "        private static void Terrace(LevelDef level, string id, float x, float y, float w, float h, int band)",
          "        {",
          "            level.Terraces.Add(new Terrace(id, new Rect2(x, y, w, h), band));",
          "        }",
          "",
          "        private static void Stair(LevelDef level, string id, float x, float y, float w, float h,",
          "                                  int fromBand, int toBand, string axis)",
          "        {",
          "            level.Stairs.Add(new Stair(id, new Rect2(x, y, w, h), fromBand, toBand, axis == \"x\"));",
          "        }",
          "",
          "        private static void Zone(LevelDef level, string id, float x, float y, float w, float h,",
          "                                 float intensity, string beat, string grantsFlag)",
          "        {",
          "            level.Zones.Add(new ZoneDef(id, new Rect2(x, y, w, h), intensity, beat, grantsFlag));",
          "        }",
          "",
          "        private static void Edge(LevelDef level, string from, string to, string requiresFlag)",
          "        {",
          "            level.Edges.Add(new EdgeDef(from, to, requiresFlag));",
          "        }",
          "",
          "        private static void Poi(LevelDef level, string id, string name, string kind,",
          "                                float x, float y, string zoneId)",
          "        {",
          "            level.Pois.Add(new PoiDef(id, name, kind, new Vec2(x, y), zoneId));",
          "        }",
          "    }",
          "}"]
    GENERATED.write_text("\n".join(L) + "\n")
    print(f"imported {TMX} -> {GENERATED}")


def close(a, b):
    return abs(float(a) - float(b)) < 1e-4


def compare(a, b, label):
    errors = []
    for key in ("id", "start_zone", "goal_zone"):
        if a[key] != b[key]:
            errors.append(f"{label} {key}: {a[key]!r} != {b[key]!r}")
    if not all(close(x, y) for x, y in zip(a["bounds"], b["bounds"])):
        errors.append(f"{label} bounds differ")
    if not all(close(x, y) for x, y in zip(a["spawn"], b["spawn"])):
        errors.append(f"{label} spawn differ")
    for key in ("props", "terraces", "stairs", "zones", "edges", "pois"):
        if len(a[key]) != len(b[key]):
            errors.append(f"{label} {key} count {len(a[key])} != {len(b[key])}")
            continue
        for i, (x, y) in enumerate(zip(a[key], b[key])):
            for k in x:
                vx, vy = x[k], y[k]
                ok = close(vx, vy) if isinstance(vx, (int, float)) and not isinstance(vx, bool) else vx == vy
                if not ok:
                    errors.append(f"{label} {key}[{i}].{k}: {vx!r} != {vy!r}")
                    break
    return errors


def parse_generated():
    src = GENERATED.read_text()
    level = dict(
        id=re.search(r'Id = "([^"]+)"', src).group(1),
        bounds=tuple(num(v) for v in re.search(
            r'GroundBounds = new Rect2\(([^)]+)\)', src).group(1).split(",")),
        spawn=tuple(num(v.strip()) for v in re.search(
            r'Spawn = new Vec2\(([^)]+)\)', src).group(1).split(",")),
        start_zone=re.search(r'StartZone = "([^"]+)"', src).group(1),
        goal_zone=re.search(r'GoalZone = "([^"]+)"', src).group(1),
        props=[dict(id=m.group(1), x=num(m.group(2)), y=num(m.group(3)),
                    w=num(m.group(4)), h=num(m.group(5)),
                    band=int(m.group(6)), blocking=m.group(7) == "true",
                    tall=m.group(8) == "true", height=num(m.group(9)),
                    kind=m.group(10)) for m in PROP_RE.finditer(src)],
        terraces=[dict(id=m.group(1), x=num(m.group(2)), y=num(m.group(3)),
                       w=num(m.group(4)), h=num(m.group(5)),
                       band=int(m.group(6)))
                  for m in TERRACE_RE.finditer(src)],
        stairs=[dict(id=m.group(1), x=num(m.group(2)), y=num(m.group(3)),
                     w=num(m.group(4)), h=num(m.group(5)),
                     frm=int(m.group(6)), to=int(m.group(7)),
                     axis=m.group(8)) for m in STAIR_RE.finditer(src)],
        zones=[dict(id=m.group(1), x=num(m.group(2)), y=num(m.group(3)),
                    w=num(m.group(4)), h=num(m.group(5)),
                    intensity=num(m.group(6)), beat=m.group(7),
                    grants=m.group(8) or "")
               for m in ZONE_RE.finditer(src)],
        edges=[dict(frm=m.group(1), to=m.group(2),
                    requires=m.group(3) or "")
               for m in EDGE_RE.finditer(src)],
        pois=[dict(id=m.group(1), name=m.group(2), kind=m.group(3),
                   x=num(m.group(4)), y=num(m.group(5)), zone=m.group(6))
              for m in POI_RE.finditer(src)],
    )
    return level


def validate():
    errors = []
    authored = parse_authored()
    tiled = read_tmx()
    generated = parse_generated()
    errors += compare(authored, tiled, "authored-vs-tmx")
    errors += compare(tiled, generated, "tmx-vs-generated")
    ids = [p["id"] for p in tiled["props"]]
    if len(set(ids)) != len(ids):
        errors.append("duplicate prop ids")
    for anchor in ANCHORS:
        if anchor not in ids:
            errors.append(f"anchor prop missing: {anchor}")
    for gone in REMOVED:
        if gone in ids:
            errors.append(f"removed opening prop resurrected: {gone}")
    bad = sorted({p["kind"] for p in tiled["props"]} - PROP_KINDS)
    if bad:
        errors.append(f"unknown prop kinds: {bad}")
    zone_ids = {z["id"] for z in tiled["zones"]}
    for p in tiled["pois"]:
        if p["zone"] not in zone_ids:
            errors.append(f"POI {p['id']} zone missing: {p['zone']}")
    for s in tiled["stairs"]:
        if s["frm"] == s["to"]:
            errors.append(f"stair {s['id']} equal bands")
    if errors:
        print("FAIL tiled pipeline:")
        for e in errors[:40]:
            print(" -", e)
        return 1
    print(f"PASS tiled pipeline: {len(ids)} props, {len(tiled['zones'])} zones, "
          f"{len(tiled['edges'])} edges, {len(tiled['pois'])} POIs, "
          f"{len(tiled['terraces'])} terraces, {len(tiled['stairs'])} stairs "
          f"round-trip authored == TMX == generated")
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "validate"
    if cmd == "export":
        export()
    elif cmd == "import":
        import_tmx()
    elif cmd == "validate":
        raise SystemExit(validate())
    else:
        print(__doc__)
        raise SystemExit(2)
