class_name WestLayout
extends RefCounted
## Cycle8 Q2/Q8 — West battlefield -> Briarford layout data (production
## candidate greybox). Pure data + classification so the validator and the
## 3D greybox builder share one source of truth (px -> metres). Anchors
## (spawn/shrine/boss/Briarford) preserve save/autotest contracts.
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
## Briarford plaza ellipse (canon: corruption NEVER in the plaza).
## Overlay paints stone inside 0.62; the full ellipse is the
## corruption-free guard, with an ash ecotone buffer on the
## corruption approaches (south band / pool field) before it.
const PLAZA_CENTER := Vector2(2960.0, 750.0)
const PLAZA_RADII := Vector2(430.0, 300.0)
const POOLS: Array[Vector2] = [
    Vector2(1050.0, 980.0), Vector2(1650.0, 1040.0), Vector2(1950.0, 460.0),
    Vector2(2050.0, 1160.0), Vector2(520.0, 1180.0),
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
    ["res://assets/props/prop_route_marker.png", Vector2(1740, 600), 120.0, Vector2(34, 18)],
    ["res://assets/props/prop_route_marker.png", Vector2(2540, 860), 120.0, Vector2(34, 18)],
    ["res://assets/props/prop_banner.png", Vector2(1400, 640), 150.0, Vector2(26, 16)],
    ["res://assets/props/prop_banner.png", Vector2(1720, 860), 150.0, Vector2(26, 16)],
    ["res://assets/props/prop_banner.png", Vector2(1920, 470), 150.0, Vector2(26, 16)],
    ["res://assets/props/prop_banner.png", Vector2(2340, 960), 150.0, Vector2(26, 16)],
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

## X-bucketed road distance for per-pixel macro ground painting:
## the road runs eastward, so only segments near p.x can be nearest
## within overlay widths. Full dist_to_road stays for validators.
static func dist_to_road_fast(p: Vector2, samples: Array[Vector2]) -> float:
    var n := samples.size()
    var approx := clampi(int((p.x - samples[0].x)
        / maxf(samples[n - 1].x - samples[0].x, 1.0) * float(n - 1)), 0, n - 2)
    var best := 1e18
    for i in range(maxi(approx - 18, 0), mini(approx + 19, n - 1)):
        var a := samples[i]
        var ab := samples[i + 1] - a
        var t := clampf((p - a).dot(ab)
            / maxf(ab.length_squared(), 0.001), 0.0, 1.0)
        best = minf(best, p.distance_squared_to(a + ab * t))
    return sqrt(best)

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
    var patch := noise(p, 460.0, 21)
    var fine := noise(p, 300.0, 22)
    if p.y > 1358.0 + (noise(p, 240.0, 14) - 0.5) * 36.0:
        if p.x >= 2480.0: # canon: corruption never in Briarford
            return Mat.GRASS_EDGE if patch > 0.45 else Mat.DIRT_B
        if p.x >= 2280.0: # ash ecotone buffer before the village
            return Mat.ASH if patch > 0.4 else Mat.DIRT_B
        return Mat.CORRUPTION_DEEP if noise(p, 200.0, 12) > 0.4 else Mat.CORRUPTION
    # Plaza guard: inside the full plaza ellipse the ground field is
    # plaza stone / reclaiming grass by construction, whatever the
    # zone seams do — corruption cannot enter Briarford's plaza.
    var plaza_e := _ellipse(p, PLAZA_CENTER, PLAZA_RADII.x, PLAZA_RADII.y)
    if plaza_e < 1.0:
        if plaza_e < 0.62:
            return Mat.PLAZA
        return Mat.GRASS if fine > 0.35 else Mat.GRASS_EDGE
    if p.x > 3330.0: # east apron past the gate (incl. beyond the
        # world rect, to the painter's 448u apron): grass fields
        # continue, never black void east of Briarford.
        return Mat.GRASS if fine > 0.35 else Mat.GRASS_EDGE
    if p.x < 70.0:
        return Mat.CRACKED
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
    var plaza := _ellipse(p, PLAZA_CENTER, PLAZA_RADII.x, PLAZA_RADII.y)
    if plaza < 0.62: # ellipse edge is the organic boundary, no x cut.
        return Mat.STONE_PATH if noise(p, 340.0, 31) > 0.86 else Mat.PLAZA
    var arena := _ellipse(p, BOSS_POS, 350.0, 225.0)
    if arena < 0.8:
        return Mat.ASH if noise(p, 360.0, 32) > 0.88 else Mat.BOSS_FLOOR
    if arena < 1.0:
        return Mat.ASH
    if p.x < 2480.0: # pools never enter Briarford (canon)
        for i in POOLS.size():
            var c := POOLS[i]
            var rx := 86.0 + float(i % 3) * 26.0
            var ry := 40.0 + float(i % 3) * 12.0
            var e := _ellipse(p, c, rx, ry)
            if e > 1.55:
                continue
            # Angular lobing: pool outline is an irregular blob, never
            # a rectangle/ellipse stamp at tile or macro scale.
            var ang := atan2((p.y - c.y) / ry, (p.x - c.x) / rx)
            e /= 1.0 + 0.22 * sin(3.0 * ang + float(i) * 1.7) \
                + 0.13 * sin(5.0 * ang - float(i) * 0.9)
            if plaza < 1.3: # ash buffer: pools stop before the plaza
                if e < 1.1:
                    return Mat.ASH
                continue
            # Smooth noise thresholds: lobed organic edge + scorched
            # ecotone, never a hard purple diamond/rectangle.
            var n := noise(p, 105.0, 41 + i)
            var n2 := noise(p, 55.0, 71 + i)
            if e < 0.42 + 0.34 * n:
                return Mat.CORRUPTION_DEEP
            if e < 0.78 + 0.38 * n + 0.10 * n2:
                return Mat.CORRUPTION
            if e < 1.08 + 0.42 * n:
                return Mat.ASH
    var d := dist_to_road_fast(p, samples)
    var width := 46.0 + 16.0 * noise(p, 420.0, 51) # road breathes organically.
    if d < width:
        return Mat.ROAD_WORN if noise(p, 380.0, 52) < 0.14 else Mat.STONE_PATH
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
    # Quiet arena: no route prop inside the rim ellipse (telegraphs).
    for prop in PROPS:
        if _ellipse(prop[1], BOSS_POS, 350.0, 225.0) < 1.05:
            errs.append("prop_in_arena:" + String(prop[0]))
    for pool in POOLS:
        if pool.x >= 2400.0:
            errs.append("pool_in_briarford")
    # Canon sample: no corruption ground/overlay east of the gate.
    for gx in range(2520, 3400, 80):
        for gy in range(200, 1500, 80):
            var gp := Vector2(gx, gy)
            var gm := overlay_material(gp, samples)
            if gm < 0:
                gm = ground_material(gp)
            if gm == Mat.CORRUPTION or gm == Mat.CORRUPTION_DEEP:
                errs.append("corruption_in_briarford")
                gx = 3400
                break
    # Plaza ellipse grid: no corruption ground/overlay anywhere in it.
    for gx in range(int(PLAZA_CENTER.x - PLAZA_RADII.x),
            int(PLAZA_CENTER.x + PLAZA_RADII.x) + 1, 40):
        for gy in range(int(PLAZA_CENTER.y - PLAZA_RADII.y),
                int(PLAZA_CENTER.y + PLAZA_RADII.y) + 1, 40):
            var gp := Vector2(gx, gy)
            if _ellipse(gp, PLAZA_CENTER, PLAZA_RADII.x, PLAZA_RADII.y) >= 1.0:
                continue
            var gm := overlay_material(gp, samples)
            if gm < 0:
                gm = ground_material(gp)
            if gm == Mat.CORRUPTION or gm == Mat.CORRUPTION_DEEP:
                errs.append("corruption_in_plaza")
                gx = int(PLAZA_CENTER.x + PLAZA_RADII.x)
                break
    # East of Briarford (gate wall to the painter's apron edge) is
    # grass field, never void/corruption.
    for gx in range(3340, 3849, 80):
        for gy in range(200, 1301, 80):
            var gp := Vector2(gx, gy)
            var gm := ground_material(gp)
            if gm != Mat.GRASS and gm != Mat.GRASS_EDGE:
                errs.append("east_of_briarford_not_grass")
                gx = 3849
                break
    errs.append_array(validate_village())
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

## --- Greybox metrics (measured from the real controller, level_design
## rule zero: geometry is sized in multiples of these, never eyeballed).
## Elyra: MOVE_SPEED 235, dash 640x0.16=102px, foot ~28x14, visible
## ~75px; camera view 1280x720; telegraph/arena quiet radius 350.
const METRICS := {
    "elyra_foot": Vector2(28, 14), "elyra_speed": 235.0,
    "dash_distance": 102.0, "camera_view": Vector2(1280, 720),
    "main_street_width": 150.0, "alley_width": 84.0,
    "door_clearance": 72.0, "terrace_rise": 36.0, "steps_width": 90.0,
}

## Briarford village composition (organic, not a grid): north houses on
## a raised terrace reached by steps from the sanctuary/plaza, market
## stalls ringing the plaza off the road, south houses on a low rise
## across a looping alley. Each row lists candidate asset ids — the
## manifest loader places the first that exists in assets/, so batch
## assets (cottage_c, tree, well, lamp...) densify the village with no
## code change; a missing slot places nothing (no placeholder/invisible
## wall). foot_half = footprint-diamond half extents (collision only).
static func village_placements() -> Array[Dictionary]:
    return [
        {"slot": "north_cottage", "ids": ["west_house_cottage_a",
            "west_house_cottage_b", "briarford_house"],
            "pos": Vector2(2740, 472), "target_height": 330.0,
            "foot_half": Vector2(148, 46), "foot_frac": Vector2(0.50, 0.88),
            "flip": false, "terrace": "north"},
        {"slot": "north_workshop", "ids": ["west_house_workshop",
            "west_workshop", "briarford_workshop"],
            "pos": Vector2(3132, 458), "target_height": 318.0,
            "foot_half": Vector2(158, 48), "foot_frac": Vector2(0.50, 0.88),
            "flip": false, "terrace": "north"},
        {"slot": "south_cottage", "ids": ["west_house_cottage_b",
            "west_house_cottage_a", "briarford_house"],
            "pos": Vector2(2828, 1096), "target_height": 314.0,
            "foot_half": Vector2(142, 44), "foot_frac": Vector2(0.50, 0.88),
            "flip": true, "terrace": "south"},
        {"slot": "south_workshop", "ids": ["west_house_workshop",
            "west_workshop", "briarford_workshop"],
            "pos": Vector2(3162, 1064), "target_height": 302.0,
            "foot_half": Vector2(150, 46), "foot_frac": Vector2(0.50, 0.88),
            "flip": true, "terrace": "south"},
        {"slot": "plaza_stall_west", "ids": ["west_market_stall",
            "market_stall", "prop_market_stall"],
            "pos": Vector2(2702, 872), "target_height": 168.0,
            "foot_half": Vector2(88, 28), "foot_frac": Vector2(0.50, 0.92),
            "flip": false, "terrace": ""},
        {"slot": "plaza_stall_east", "ids": ["west_market_stall",
            "market_stall", "prop_market_stall"],
            "pos": Vector2(3138, 842), "target_height": 168.0,
            "foot_half": Vector2(88, 28), "foot_frac": Vector2(0.50, 0.92),
            "flip": true, "terrace": ""},
        {"slot": "plaza_tree", "ids": ["west_veg_tree_sage", "west_briarford_tree",
            "briarford_tree", "west_tree_sage", "prop_tree_sage"],
            "pos": Vector2(2600, 612), "target_height": 300.0,
            "foot_half": Vector2(24, 14), "foot_frac": Vector2(0.50, 0.97),
            "flip": false, "terrace": ""},
        {"slot": "south_tree", "ids": ["west_veg_tree_orchard", "west_veg_tree_sage_b",
            "west_briarford_tree", "briarford_tree"],
            "pos": Vector2(3006, 1196), "target_height": 272.0,
            "foot_half": Vector2(24, 14), "foot_frac": Vector2(0.50, 0.97),
            "flip": true, "terrace": "south"},
        {"slot": "plaza_well", "ids": ["west_prop_well", "west_well", "briarford_well",
            "well", "prop_well"],
            "pos": Vector2(3090, 664), "target_height": 112.0,
            "foot_half": Vector2(46, 24), "foot_frac": Vector2(0.50, 0.92),
            "flip": false, "terrace": ""},
        {"slot": "garden_cottage", "ids": ["west_house_inn", "west_house_cottage_c",
            "west_inn", "briarford_inn"],
            "pos": Vector2(2662, 1038), "target_height": 292.0,
            "foot_half": Vector2(134, 46), "foot_frac": Vector2(0.50, 0.88),
            "flip": false, "terrace": "south"},
        {"slot": "east_gate", "ids": ["west_gate_village_east",
            "west_aldenmere_gate_sealed", "prop_gate"],
            "pos": Vector2(3272, 762), "target_height": 250.0,
            "foot_half": Vector2(92, 28), "foot_frac": Vector2(0.50, 0.90),
            "flip": false, "terrace": ""},
        {"slot": "plaza_lamp_west", "ids": ["west_prop_lamp_post",
            "west_prop_lamp_double", "lamp_post"],
            "pos": Vector2(2790, 648), "target_height": 124.0,
            "foot_half": Vector2(12, 8), "foot_frac": Vector2(0.50, 0.98),
            "flip": false, "terrace": ""},
        {"slot": "plaza_lamp_east", "ids": ["west_prop_lamp_post",
            "west_prop_lamp_double", "lamp_post"],
            "pos": Vector2(3152, 698), "target_height": 124.0,
            "foot_half": Vector2(12, 8), "foot_frac": Vector2(0.50, 0.98),
            "flip": true, "terrace": ""},
        {"slot": "garden_fence", "ids": ["west_prop_fence_straight",
            "fence_straight"],
            "pos": Vector2(2620, 942), "target_height": 72.0,
            "foot_half": Vector2(72, 14), "foot_frac": Vector2(0.50, 0.94),
            "flip": false, "terrace": ""},
    ]

## Street grammar: main street (road -> plaza -> east gate), north lane
## (plaza -> steps -> terrace doors), south alley loop (plaza -> south
## houses -> back to plaza; branches loop forward, no dead ends).
static func streets() -> Array[Dictionary]:
    return [
        {"name": "main_street", "width": METRICS["main_street_width"],
            "points": [Vector2(2480, 702), Vector2(2700, 724),
                Vector2(2920, 758), Vector2(3050, 760), Vector2(3180, 760)]},
        {"name": "north_lane", "width": METRICS["alley_width"],
            "points": [Vector2(2950, 700), Vector2(2950, 566),
                Vector2(2950, 522), Vector2(2740, 522), Vector2(3132, 514)]},
        {"name": "south_alley", "width": METRICS["alley_width"],
            "points": [Vector2(2840, 806), Vector2(2900, 920),
                Vector2(2960, 990), Vector2(2960, 1032),
                Vector2(3100, 1018),
                Vector2(3062, 924), Vector2(3006, 812)]},
    ]

## Terraces (verticality): raised north shelf + low south rise. The
## face is a diegetic blocker except at the steps gap, which the north
## lane / south alley cross — drawn face = collision, no invisible wall.
static func terraces() -> Array[Dictionary]:
    return [
        {"name": "north", "rise": METRICS["terrace_rise"],
            "top": [Vector2(2552, 348), Vector2(2740, 306),
                Vector2(2980, 296), Vector2(3220, 320), Vector2(3306, 408),
                Vector2(3296, 548), Vector2(2552, 548)],
            "edge_y": 548.0, "x_range": Vector2(2552, 3296),
            "steps_x": Vector2(2905, 2995), "face_dir": 1.0},
        {"name": "south", "rise": 24.0,
            "top": [Vector2(2520, 1012), Vector2(2800, 992),
                Vector2(3080, 996), Vector2(3306, 1030),
                Vector2(3306, 1290), Vector2(2520, 1290)],
            "edge_y": 1004.0, "x_range": Vector2(2520, 3306),
            "steps_x": Vector2(2915, 3005), "face_dir": -1.0},
    ]

## Footprint diamond (2:1 iso) for a placement, world-space extents.
static func foot_diamond(half: Vector2) -> PackedVector2Array:
    return PackedVector2Array([Vector2(half.x, 0), Vector2(0, half.y),
        Vector2(-half.x, 0), Vector2(0, -half.y)])

static func validate_village() -> Array[String]:
    var errs: Array[String] = []
    var foot_w: float = (METRICS["elyra_foot"] as Vector2).x
    for s in streets():
        if float(s["width"]) < foot_w * 2.5:
            errs.append("street_too_narrow:" + String(s["name"]))
    # Placements inside the world, clear of the road centreline, and
    # footprint cores never overlap (visual roofs may, feet may not).
    var samples := road_samples()
    var cores: Array[Rect2] = []
    for p in village_placements():
        var pos: Vector2 = p["pos"]
        var half: Vector2 = p["foot_half"]
        if not WORLD_RECT.grow(-40.0).has_point(pos):
            errs.append("placement_outside:" + String(p["slot"]))
        if dist_to_road(pos, samples) < half.y + 56.0:
            errs.append("placement_on_road:" + String(p["slot"]))
        if pos.x - half.x <= 2480.0: # village stays east of arena gate
            errs.append("placement_crosses_gate:" + String(p["slot"]))
        var core := Rect2(pos - half * 0.62, half * 1.24)
        for other in cores:
            if core.intersects(other):
                errs.append("footprints_overlap:" + String(p["slot"]))
        cores.append(core)
    # Street centrelines stay out of footprint cores (walkable grammar).
    for s in streets():
        var pts: Array = s["points"]
        for i in pts.size() - 1:
            for step in 17:
                var p: Vector2 = (pts[i] as Vector2).lerp(pts[i + 1],
                    float(step) / 16.0)
                for core in cores:
                    if core.has_point(p):
                        errs.append("street_blocked:" + String(s["name"]))
    # Steps gaps align with the lanes that cross them.
    for t in terraces():
        var steps: Vector2 = t["steps_x"]
        if steps.y - steps.x < float(METRICS["steps_width"]) - 1.0:
            errs.append("steps_too_narrow:" + String(t["name"]))
        if steps.x < (t["x_range"] as Vector2).x \
                or steps.y > (t["x_range"] as Vector2).y:
            errs.append("steps_outside_terrace:" + String(t["name"]))
    # North houses really sit on the north terrace, south on the rise.
    for p in village_placements():
        var pos: Vector2 = p["pos"]
        if String(p["terrace"]) == "north" and pos.y > 548.0:
            errs.append("north_house_off_terrace:" + String(p["slot"]))
        if String(p["terrace"]) == "south" and pos.y < 1004.0:
            errs.append("south_house_off_rise:" + String(p["slot"]))
    return errs
