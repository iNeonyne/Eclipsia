class_name WestLayout
extends RefCounted
## Cycle8 Q2/Q8 — West battlefield -> Briarford layout data (production
## candidate greybox). Pure data + classification so the validator and the
## TileMapLayer builder share one source of truth. Anchors match main.gd
## exactly (spawn/shrine/boss/Briarford) so save/autotest contracts hold
## when the integrator instances WestWorld and drops Main's _draw ground.
##
## Route grammar: one organic eastward road (Catmull-Rom through authored
## control points, varying width), shrine landmark west, gate chokepoint,
## quiet boss arena, corruption-sealed gate, Briarford plaza + sanctuary.
## Materials are noise-patch fields (macro patches, not per-tile confetti)
## with ecotone transition bands (grass_edge / road_worn / ash) wherever
## fields meet, so no flat grid and no single-tile repetition field.

const WORLD_RECT := Rect2(0.0, 0.0, 3400.0, 1500.0)
const SPAWN_POS := Vector2(380.0, 860.0)
const SHRINE_POS := Vector2(620.0, 560.0)
const BRIARFORD_SANCTUARY_POS := Vector2(2920.0, 620.0)
const BOSS_POS := Vector2(2100.0, 700.0)
const GATE_GAP := Rect2(2420.0, 620.0, 60.0, 160.0)
const ROAD_POINTS: Array[Vector2] = [
    Vector2(300.0, 860.0), Vector2(700.0, 780.0), Vector2(1150.0, 700.0),
    Vector2(1550.0, 760.0), Vector2(1850.0, 720.0), Vector2(2100.0, 760.0),
    Vector2(2450.0, 700.0), Vector2(2750.0, 720.0), Vector2(3050.0, 760.0),
]
## Atlas cells in assets/world/west_tileset.png (4x4, 128x64 iso diamonds).
enum Mat { WARM_CRACKED, CRACKED, DIRT_A, DIRT_B, DIRT_C, GRASS,
    GRASS_EDGE, STONE_PATH, SANCTUARY, BOSS_FLOOR, CORRUPTION, CLIFF,
    PLAZA, CORRUPTION_DEEP, ROAD_WORN, ASH }
const POOLS: Array[Vector2] = [
    Vector2(1050.0, 980.0), Vector2(1650.0, 1040.0), Vector2(1950.0, 460.0),
    Vector2(2300.0, 1020.0), Vector2(520.0, 1180.0),
]
## [path, foot_pos, target_height, foot_box] — foot box only, never sprite.
const PROPS: Array = [
    ["res://assets/props/prop_awakening_crater.png", Vector2(300, 920), 96.0, Vector2.ZERO],
    ["res://assets/props/prop_marble_column_tall.png", Vector2(470, 700), 190.0, Vector2(40, 20)],
    ["res://assets/props/prop_marble_column_ruined.png", Vector2(820, 860), 120.0, Vector2(42, 20)],
    ["res://assets/props/prop_marble_column_fallen.png", Vector2(760, 1060), 56.0, Vector2(110, 24)],
    ["res://assets/props/prop_banner.png", Vector2(700, 700), 150.0, Vector2(26, 16)],
    ["res://assets/props/prop_banner_broken.png", Vector2(1080, 820), 104.0, Vector2(26, 16)],
    ["res://assets/props/prop_war_remains.png", Vector2(560, 1080), 64.0, Vector2(70, 20)],
    ["res://assets/props/prop_spear_cluster.png", Vector2(1020, 1000), 96.0, Vector2(36, 18)],
    ["res://assets/props/prop_tree_dead.png", Vector2(240, 620), 180.0, Vector2(36, 18)],
    ["res://assets/props/prop_corruption_spike.png", Vector2(1120, 560), 118.0, Vector2(44, 20)],
    ["res://assets/props/prop_gate.png", Vector2(1250, 560), 190.0, Vector2(150, 30)],
    ["res://assets/props/prop_wall_broken.png", Vector2(1250, 940), 110.0, Vector2(120, 26)],
    ["res://assets/props/prop_route_marker.png", Vector2(1150, 620), 120.0, Vector2(34, 18)],
    ["res://assets/props/prop_route_marker.png", Vector2(1550, 840), 120.0, Vector2(34, 18)],
    ["res://assets/props/prop_route_marker.png", Vector2(1850, 640), 120.0, Vector2(34, 18)],
    ["res://assets/props/prop_route_marker.png", Vector2(2620, 800), 120.0, Vector2(34, 18)],
    ["res://assets/props/prop_banner.png", Vector2(1400, 640), 150.0, Vector2(26, 16)],
    ["res://assets/props/prop_banner.png", Vector2(1720, 860), 150.0, Vector2(26, 16)],
    ["res://assets/props/prop_banner.png", Vector2(1980, 560), 150.0, Vector2(26, 16)],
    ["res://assets/props/prop_banner.png", Vector2(2280, 880), 150.0, Vector2(26, 16)],
    ["res://assets/props/prop_tree_sage.png", Vector2(1580, 560), 170.0, Vector2(40, 20)],
    ["res://assets/props/prop_rock.png", Vector2(1360, 1020), 52.0, Vector2(48, 20)],
    ["res://assets/props/prop_rubble_large.png", Vector2(1900, 980), 56.0, Vector2(72, 22)],
    ["res://assets/props/prop_gate.png", Vector2(3260, 760), 210.0, Vector2(170, 34)],
    ["res://assets/props/prop_tree_sage.png", Vector2(2680, 920), 170.0, Vector2(40, 20)],
    ["res://assets/props/prop_tree_sage.png", Vector2(3180, 600), 170.0, Vector2(40, 20)],
]
## Boss arena rim columns (quiet centre for telegraph readability).
const ARENA_RIM_ANGLES: Array[float] = [35.0, 95.0, 155.0, 215.0, 275.0, 335.0]
const HOUSES: Array = [
    [Vector2(2780, 460), 210.0, 150.0], [Vector2(3050, 430), 240.0, 165.0],
    [Vector2(2820, 1040), 220.0, 155.0], [Vector2(3100, 1020), 200.0, 145.0],
]
## Diegetic blockers: every rect matches a drawn band/wall. Gate gap and
## chokepoint opening (y 620-780 / 450-980 at x~1250) stay walkable.
const BLOCKERS: Array = [
    [Rect2(0, 0, 3400, 150), "NorthCliff"], [Rect2(0, 1350, 3400, 150), "SouthCorruption"],
    [Rect2(0, 150, 70, 1200), "WestWall"], [Rect2(3330, 150, 70, 1200), "EastGateWall"],
    [Rect2(2420, 150, 60, 470), "ArenaWallNorth"], [Rect2(2420, 780, 60, 570), "ArenaWallSouth"],
    [Rect2(1220, 150, 60, 300), "ChokepointNorth"], [Rect2(1220, 980, 60, 370), "ChokepointSouth"],
]
const SANCTUARIES: Array = [
    [&"western_shrine", "Western Shrine Sanctuary", SHRINE_POS],
    [&"briarford", "Briarford Sanctuary", BRIARFORD_SANCTUARY_POS],
]
const LANDMARKS: Array = [
    ["Western Awakening Battlefield", Vector2(560, 250)],
    ["Corruption seals the Briarford road", Vector2(2450, 560)],
    ["BRIARFORD", Vector2(2960, 300)],
]

static func road_samples() -> Array[Vector2]:
    var pts: Array[Vector2] = []
    var n := ROAD_POINTS.size()
    for i in n - 1:
        var p0 := ROAD_POINTS[maxi(i - 1, 0)]
        var p1 := ROAD_POINTS[i]
        var p2 := ROAD_POINTS[i + 1]
        var p3 := ROAD_POINTS[mini(i + 2, n - 1)]
        for s in 24:
            var t := float(s) / 24.0
            pts.append(0.5 * ((2.0 * p1) + (-p0 + p2) * t
                + (2.0 * p0 - 5.0 * p1 + 4.0 * p2 - p3) * t * t
                + (-p0 + 3.0 * p1 - 3.0 * p2 + p3) * t * t * t))
    pts.append(ROAD_POINTS[n - 1])
    return pts

static func dist_to_road(p: Vector2, samples: Array[Vector2]) -> float:
    var best := 1e9
    for i in samples.size() - 1:
        best = minf(best, _seg_dist(p, samples[i], samples[i + 1]))
    return best

static func _seg_dist(p: Vector2, a: Vector2, b: Vector2) -> float:
    var ab := b - a
    var t := clampf((p - a).dot(ab) / maxf(ab.length_squared(), 0.001), 0.0, 1.0)
    return p.distance_to(a + ab * t)

static func hash01(x: int, y: int, salt: int) -> float:
    var h := (x * 374761393 + y * 668265263 + salt * 2246822519) & 0x7fffffff
    h = ((h ^ (h >> 13)) * 1274126177) & 0x7fffffff
    return float(h & 0xffff) / 65535.0

## Smooth value noise: macro material patches, no per-tile confetti.
static func noise(p: Vector2, scale: float, salt: int) -> float:
    var g := p / scale
    var i := Vector2i(floori(g.x), floori(g.y))
    var f := g - Vector2(i)
    var u := f * f * (Vector2.ONE * 3.0 - f * 2.0)
    return lerpf(lerpf(hash01(i.x, i.y, salt), hash01(i.x + 1, i.y, salt), u.x),
        lerpf(hash01(i.x, i.y + 1, salt), hash01(i.x + 1, i.y + 1, salt), u.x), u.y)

static func _ellipse(p: Vector2, c: Vector2, rx: float, ry: float) -> float:
    var d := Vector2((p.x - c.x) / rx, (p.y - c.y) / ry)
    return d.length()

## Base ground field (under overlay). Zone identity + noise patches.
static func ground_material(p: Vector2) -> int:
    # Collision-matched bands wobble only slightly; zone seams wobble
    # widely (noise-shifted x) so no straight material seam at
    # x=1100/1800/2480 — ecotone fields interleave across the line.
    if p.y < 142.0 + (noise(p, 240.0, 13) - 0.5) * 36.0:
        return Mat.CLIFF if noise(p, 180.0, 11) > 0.35 else Mat.CRACKED
    if p.y > 1358.0 + (noise(p, 240.0, 14) - 0.5) * 36.0:
        return Mat.CORRUPTION_DEEP if noise(p, 200.0, 12) > 0.4 else Mat.CORRUPTION
    if p.x < 70.0 or p.x > 3330.0:
        return Mat.CRACKED
    var patch := noise(p, 300.0, 21)
    var fine := noise(p, 110.0, 22)
    var zx := p.x + (noise(p, 280.0, 61) - 0.5) * 340.0
    if zx >= 2480.0: # Briarford: reclaiming grass, plaza handled overlay.
        if patch > 0.62:
            return Mat.GRASS_EDGE
        return Mat.GRASS if fine > 0.32 else Mat.DIRT_C
    if zx >= 1800.0: # Arena approach: ash / boss stone / dirt.
        if patch > 0.66:
            return Mat.ASH
        return Mat.BOSS_FLOOR if fine > 0.45 else Mat.DIRT_B
    if zx >= 1100.0: # Banner-road fields.
        if patch > 0.6:
            return Mat.GRASS
        if patch < 0.3:
            return Mat.DIRT_A
        return Mat.GRASS_EDGE if fine > 0.4 else Mat.DIRT_C
    # Battlefield: warm cracked stone, marble patches, reclaiming grass.
    if patch > 0.72:
        return Mat.GRASS
    if patch < 0.18:
        return Mat.CRACKED
    if fine > 0.78:
        return Mat.GRASS_EDGE
    return Mat.WARM_CRACKED if fine > 0.3 else Mat.DIRT_B

## Overlay field: -1 = none. Road, pools, sanctuary, plaza, arena, with
## irregular edges (noise-wobbled thresholds) and transition bands.
static func overlay_material(p: Vector2, samples: Array[Vector2]) -> int:
    for s in SANCTUARIES:
        var e := _ellipse(p, s[2], 190.0, 104.0)
        if e < 0.72:
            return Mat.SANCTUARY
        if e < 1.0:
            return Mat.PLAZA
    var plaza := _ellipse(p, Vector2(2960, 750), 430.0, 300.0)
    if plaza < 0.62: # ellipse edge is the organic boundary, no x cut.
        return Mat.PLAZA if noise(p, 150.0, 31) > 0.3 else Mat.STONE_PATH
    var arena := _ellipse(p, BOSS_POS, 350.0, 225.0)
    if arena < 0.8:
        return Mat.BOSS_FLOOR if noise(p, 160.0, 32) > 0.35 else Mat.ASH
    if arena < 1.0:
        return Mat.ASH
    for i in POOLS.size():
        var c := POOLS[i]
        var ang := atan2(p.y - c.y, p.x - c.x)
        var wobble := 0.78 + 0.34 * hash01(i, int((ang + PI) * 4.0), 41)
        var e := _ellipse(p, c, (86.0 + float(i % 3) * 26.0) * wobble,
            (40.0 + float(i % 3) * 12.0) * wobble)
        if e < 0.62:
            return Mat.CORRUPTION_DEEP
        if e < 1.0:
            return Mat.CORRUPTION
        if e < 1.22:
            return Mat.ASH # scorched ecotone, never hard purple rectangle.
    var d := dist_to_road(p, samples)
    var width := 46.0 + 16.0 * noise(p, 420.0, 51) # road breathes organically.
    if d < width:
        return Mat.STONE_PATH if noise(p, 130.0, 52) > 0.28 else Mat.ROAD_WORN
    if d < width + 34.0:
        return Mat.ROAD_WORN
    if d < width + 78.0:
        return Mat.GRASS_EDGE if p.x > 1000.0 else Mat.DIRT_C
    return -1

## --- Validator (parse-source + layout invariants) -------------------------
static func validate_layout() -> Array[String]:
    var errs: Array[String] = []
    if SANCTUARIES.size() != 2:
        errs.append("sanctuary_count")
    if not GATE_GAP.has_point(Vector2(2450, 700)):
        errs.append("gate_gap_closed")
    for b in BLOCKERS:
        if (b[0] as Rect2).intersects(GATE_GAP):
            errs.append("blocker_seals_gate:" + String(b[1]))
    # Road must curve: max deviation from spawn->end chord.
    var a := ROAD_POINTS[0]
    var b := ROAD_POINTS[ROAD_POINTS.size() - 1]
    var dev := 0.0
    for p in road_samples():
        dev = maxf(dev, _seg_dist(p, a, b))
    if dev < 60.0:
        errs.append("road_too_straight")
    # Road centreline walkable: no blocker / prop foot box on it (barrier
    # at gate excluded by design; it opens on boss cleanse).
    for p in road_samples():
        for bl in BLOCKERS:
            if (bl[0] as Rect2).grow(-6.0).has_point(p):
                errs.append("road_blocked:" + String(bl[1]))
                return errs
    for prop in PROPS:
        var foot: Vector2 = prop[3]
        if foot != Vector2.ZERO and (foot.x > 190.0 or foot.y > 40.0):
            errs.append("foot_box_oversized:" + String(prop[0]))
    if SPAWN_POS.distance_to(SHRINE_POS) < 200.0:
        errs.append("spawn_shrine_too_close")
    # Overlay anchors: road/plaza/arena/sanctuary fields present.
    var samples := road_samples()
    for p in samples:
        if overlay_material(p, samples) < 0:
            errs.append("road_overlay_gap")
            break
    if overlay_material(Vector2(2960, 750), samples) < 0:
        errs.append("plaza_missing")
    if overlay_material(BOSS_POS, samples) < 0:
        errs.append("arena_missing")
    return errs

## Parse-source check: required wiring tokens + road curvature read from
## the source text itself, so editing the file wrong fails validation.
static func validate_source(text: String) -> Array[String]:
    var errs: Array[String] = []
    for token in ["western_shrine", "briarford", "GATE_GAP", "ROAD_POINTS",
            "overlay_material", "ground_material", "SANCTUARIES"]:
        if token not in text:
            errs.append("missing_token:" + token)
    var start := text.find("ROAD_POINTS")
    var end := text.find("\n]", start) # not Array[Vector2] bracket
    if start < 0 or end < 0:
        errs.append("road_block_unparseable")
        return errs
    var block := text.substr(start, end - start)
    var re := RegEx.new()
    re.compile("Vector2\\(([0-9.]+),\\s*([0-9.]+)\\)")
    var pts: Array[Vector2] = []
    for m in re.search_all(block):
        pts.append(Vector2(m.get_string(1).to_float(), m.get_string(2).to_float()))
    if pts.size() < 5:
        errs.append("road_points_too_few")
        return errs
    var dev := 0.0
    for p in pts:
        dev = maxf(dev, _seg_dist(p, pts[0], pts[pts.size() - 1]))
    if dev < 40.0:
        errs.append("source_road_too_straight")
    return errs
