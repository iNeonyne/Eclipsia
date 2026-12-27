class_name WestWorld
extends Node2D
## Cycle8 Q2/Q8 — TileMapLayer/TileSet West battlefield -> Briarford
## production-candidate greybox. Integrator contract: instance
## scenes/world/west_battlefield_briarford.tscn under Main's y-sorted
## container (or as Main child), remove Main._draw ground/props/blockers,
## keep actors/save/dialogue in Main. Anchors match main.gd constants;
## call set_boss_cleansed(true) where Main opened its barrier, and read
## `sanctuaries` instead of building shrines in Main.
## Headless proof: run this scene with `-- --world-check`.
## Integrated by Main: set `actor_container` (Main's y-sorted _world)
## before adding to tree so props/houses/sanctuaries/barrier foot-Y sort
## against actors; ground/overlay layers stay here at z -20/-19.

const SanctuaryScene := preload("res://scripts/sanctuary.gd")
const ATLAS_PATH := "res://assets/world/west_tileset.png"
const TILE_SIZE := Vector2i(128, 64)

var ground_layer: TileMapLayer
var overlay_layer: TileMapLayer
var props_root: Node2D
var sanctuaries: Array = []
var barrier: Node2D
var actor_container: Node2D ## Optional: Main _world for foot-Y sorting.
var _barrier_body: StaticBody2D

func _ready() -> void:
    y_sort_enabled = true
    _build_tile_layers()
    if actor_container != null:
        props_root = actor_container
    else:
        props_root = Node2D.new()
        props_root.name = "PropsYSort"
        props_root.y_sort_enabled = true
        add_child(props_root)
    _build_props()
    _build_ground_detail()
    _build_houses()
    _build_blockers()
    _build_barrier()
    _build_sanctuaries()
    _build_labels()
    if "--world-check" in OS.get_cmdline_user_args():
        _run_world_check()

func set_boss_cleansed(cleansed: bool) -> void:
    if is_instance_valid(barrier):
        barrier.visible = not cleansed
    if is_instance_valid(_barrier_body):
        _barrier_body.set_deferred("collision_layer", 0 if cleansed else 1)

func _make_tileset() -> TileSet:
    var ts := TileSet.new()
    ts.tile_shape = TileSet.TILE_SHAPE_ISOMETRIC
    ts.tile_layout = TileSet.TILE_LAYOUT_DIAMOND_DOWN
    ts.tile_size = TILE_SIZE
    var src := TileSetAtlasSource.new()
    src.texture = load(ATLAS_PATH) as Texture2D
    src.texture_region_size = TILE_SIZE
    for y in 4:
        for x in 4:
            src.create_tile(Vector2i(x, y))
            var alt := src.create_alternative_tile(Vector2i(x, y))
            src.get_tile_data(Vector2i(x, y), alt).flip_h = true
    ts.add_source(src, 0)
    return ts

func _build_tile_layers() -> void:
    if not ResourceLoader.exists(ATLAS_PATH):
        return ## Art reset zero: no placeholder ground.
    var ts := _make_tileset()
    ground_layer = TileMapLayer.new()
    ground_layer.name = "GroundLayer"
    ground_layer.tile_set = ts
    ground_layer.z_index = -20
    add_child(ground_layer)
    overlay_layer = TileMapLayer.new()
    overlay_layer.name = "OverlayLayer"
    overlay_layer.tile_set = ts
    overlay_layer.z_index = -19
    add_child(overlay_layer)
    var samples := WestLayout.road_samples()
    # Cell range derived from local_to_map of the grown world-rect
    # corners (iso diamond-down: east anchors need strongly negative cy,
    # a fixed cy>=-4 probe covered only ~61% and missed boss/Briarford).
    var grown := WestLayout.WORLD_RECT.grow(160.0)
    var lo := Vector2i(1 << 30, 1 << 30)
    var hi := Vector2i(-(1 << 30), -(1 << 30))
    for corner in [grown.position, Vector2(grown.end.x, grown.position.y),
            Vector2(grown.position.x, grown.end.y), grown.end]:
        var c := ground_layer.local_to_map(corner)
        lo = Vector2i(mini(lo.x, c.x), mini(lo.y, c.y))
        hi = Vector2i(maxi(hi.x, c.x), maxi(hi.y, c.y))
    for cy in range(lo.y - 2, hi.y + 3):
        for cx in range(lo.x - 2, hi.x + 3):
            var cell := Vector2i(cx, cy)
            var centre := ground_layer.map_to_local(cell)
            if not WestLayout.WORLD_RECT.grow(90.0).has_point(centre):
                continue
            var alt := 1 if WestLayout.hash01(cx, cy, 71) > 0.5 else 0
            ground_layer.set_cell(cell, 0, _atlas(WestLayout.ground_material(centre)), alt)
            var over := WestLayout.overlay_material(centre, samples)
            if over >= 0:
                overlay_layer.set_cell(cell, 0, _atlas(over),
                    1 if WestLayout.hash01(cx, cy, 72) > 0.5 else 0)

func _atlas(mat: int) -> Vector2i:
    return Vector2i(mat % 4, mat / 4)

func _add_prop(path: String, pos: Vector2, target_h: float, foot: Vector2) -> Node2D:
    var holder := Node2D.new()
    holder.position = pos
    holder.y_sort_enabled = true
    props_root.add_child(holder)
    if ResourceLoader.exists(path):
        var sprite := Sprite2D.new()
        sprite.texture = load(path) as Texture2D
        var tex_h := sprite.texture.get_size().y
        sprite.scale = Vector2.ONE * (target_h / maxf(tex_h, 1.0))
        sprite.offset = Vector2(0, -tex_h * 0.5) # bottom edge on foot line
        holder.add_child(sprite)
    if foot != Vector2.ZERO:
        holder.add_child(_foot_body(foot))
    return holder

func _foot_body(foot: Vector2) -> StaticBody2D:
    var body := StaticBody2D.new()
    body.name = "FootBox"
    var shape := CollisionShape2D.new()
    var rect := RectangleShape2D.new()
    rect.size = foot
    shape.shape = rect
    shape.position = Vector2(0, -foot.y * 0.5 + 4.0)
    body.add_child(shape)
    return body

func _build_props() -> void:
    for prop in WestLayout.PROPS:
        _add_prop(prop[0], prop[1], prop[2], prop[3])
    for deg in WestLayout.ARENA_RIM_ANGLES:
        var a := deg_to_rad(deg)
        _add_prop("res://assets/props/prop_marble_column_ruined.png",
            WestLayout.BOSS_POS + Vector2(cos(a) * 360.0, sin(a) * 230.0),
            120.0, Vector2(42, 20))
    for y in [260.0, 420.0, 580.0, 860.0, 1040.0, 1220.0]:
        _add_prop("res://assets/props/prop_wall_broken.png",
            Vector2(2450, y), 110.0, Vector2(110, 26))

## Non-blocking grass tufts on grass fields: habitat detail that breaks
## whole-diamond material edges. Deterministic hash, varied scale/flip.
func _build_ground_detail() -> void:
    var samples := WestLayout.road_samples()
    var placed := 0
    for cell in ground_layer.get_used_cells():
        var centre := ground_layer.map_to_local(cell)
        var mat := WestLayout.ground_material(centre)
        if mat != WestLayout.Mat.GRASS and mat != WestLayout.Mat.GRASS_EDGE:
            continue
        if WestLayout.overlay_material(centre, samples) >= 0:
            continue
        var h := WestLayout.hash01(cell.x, cell.y, 83)
        if h > 0.22:
            continue
        var jitter := Vector2((WestLayout.hash01(cell.x, cell.y, 84) - 0.5) * 72.0,
            (WestLayout.hash01(cell.x, cell.y, 85) - 0.5) * 30.0)
        var holder := _add_prop("res://assets/props/prop_grass_tuft.png",
            centre + jitter, 30.0 + h * 90.0, Vector2.ZERO)
        var sprite := holder.get_child(1) as Sprite2D
        if sprite and WestLayout.hash01(cell.x, cell.y, 86) > 0.5:
            sprite.flip_h = true
        placed += 1
    print("WORLD ground_detail_tufts=", placed)

func _build_houses() -> void:
    for h in WestLayout.HOUSES:
        var pos: Vector2 = h[0]
        var w: float = h[1]
        var ht: float = h[2]
        var holder := Node2D.new()
        holder.position = pos
        holder.y_sort_enabled = true
        props_root.add_child(holder)
        var walls := Polygon2D.new()
        walls.polygon = PackedVector2Array([Vector2(-w / 2, 0), Vector2(w / 2, 0),
            Vector2(w / 2, -ht * 0.62), Vector2(-w / 2, -ht * 0.62)])
        walls.color = Color(0.78, 0.68, 0.55)
        holder.add_child(walls)
        var roof := Polygon2D.new()
        roof.polygon = PackedVector2Array([Vector2(-w * 0.58, -ht * 0.62),
            Vector2(w * 0.58, -ht * 0.62), Vector2(w * 0.3, -ht), Vector2(-w * 0.3, -ht)])
        roof.color = Color(0.32, 0.2, 0.16)
        holder.add_child(roof)
        var door := Polygon2D.new()
        door.polygon = PackedVector2Array([Vector2(-16, 0), Vector2(16, 0),
            Vector2(16, -52), Vector2(-16, -52)])
        door.color = Color(0.2, 0.13, 0.1)
        holder.add_child(door)
        holder.add_child(_foot_body(Vector2(w, 30)))

func _build_blockers() -> void:
    for b in WestLayout.BLOCKERS:
        var rect: Rect2 = b[0]
        var body := StaticBody2D.new()
        body.name = String(b[1])
        body.position = rect.get_center()
        var shape := CollisionShape2D.new()
        var r := RectangleShape2D.new()
        r.size = rect.size
        shape.shape = r
        body.add_child(shape)
        add_child(body)

func _build_barrier() -> void:
    barrier = Node2D.new()
    barrier.name = "CorruptionBarrier"
    barrier.position = Vector2(2450, 780)
    barrier.y_sort_enabled = true
    props_root.add_child(barrier)
    var poly := Polygon2D.new()
    poly.polygon = PackedVector2Array([Vector2(-34, 0), Vector2(34, 0),
        Vector2(24, -160), Vector2(6, -118), Vector2(-8, -176), Vector2(-26, -128)])
    poly.color = Color(0.42, 0.12, 0.68, 0.88)
    barrier.add_child(poly)
    _barrier_body = StaticBody2D.new()
    var shape := CollisionShape2D.new()
    var rect := RectangleShape2D.new()
    rect.size = Vector2(60, 160)
    shape.shape = rect
    shape.position = Vector2(0, -80)
    _barrier_body.add_child(shape)
    barrier.add_child(_barrier_body)

func _build_sanctuaries() -> void:
    for s in WestLayout.SANCTUARIES:
        var node = SanctuaryScene.new()
        node.sanctuary_id = s[0]
        node.display_name = s[1]
        node.position = s[2]
        props_root.add_child(node)
        sanctuaries.append(node)

func _build_labels() -> void:
    for l in WestLayout.LANDMARKS:
        var label := Label.new()
        label.text = String(l[0])
        label.position = (l[1] as Vector2) - Vector2(200, 14)
        label.size = Vector2(400, 28)
        label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
        label.add_theme_font_size_override("font_size", 22)
        label.add_theme_color_override("font_color", Color(1, 0.9, 0.6, 0.9))
        label.add_theme_color_override("font_shadow_color", Color(0, 0, 0, 0.9))
        label.z_index = 30
        add_child(label)

## --- Headless world check (--world-check) ---------------------------------
func _run_world_check() -> void:
    await get_tree().physics_frame
    await get_tree().physics_frame
    var failures: Array[String] = []
    var check := func(label: String, ok: bool) -> void:
        print("WORLD CHECK ", label, ": ", "ok" if ok else "FAILED")
        if not ok:
            failures.append(label)
    var layout_errs := WestLayout.validate_layout()
    check.call("layout_valid", layout_errs.is_empty())
    if not layout_errs.is_empty():
        print("WORLD layout errors: ", layout_errs)
    var src := FileAccess.get_file_as_string("res://scripts/world/west_layout.gd")
    check.call("source_valid", WestLayout.validate_source(src).is_empty())
    # Mutation-fail: straightened road / deleted sanctuary must be caught.
    var straight := src.replace("Vector2(700.0, 780.0)", "Vector2(700.0, 845.0)") \
        .replace("Vector2(1150.0, 700.0)", "Vector2(1150.0, 838.0)") \
        .replace("Vector2(1550.0, 760.0)", "Vector2(1550.0, 831.0)") \
        .replace("Vector2(1850.0, 720.0)", "Vector2(1850.0, 826.0)") \
        .replace("Vector2(2100.0, 760.0)", "Vector2(2100.0, 822.0)") \
        .replace("Vector2(2450.0, 700.0)", "Vector2(2450.0, 816.0)") \
        .replace("Vector2(2750.0, 720.0)", "Vector2(2750.0, 810.0)")
    check.call("mutation_straight_road_fails",
        not WestLayout.validate_source(straight).is_empty())
    check.call("mutation_no_sanctuary_fails",
        not WestLayout.validate_source(src.replace("briarford", "xxxx")).is_empty())
    # Tile layers populated, material diversity, no dominant repetition.
    var counts := {}
    for layer in [ground_layer, overlay_layer]:
        for cell in layer.get_used_cells():
            var key: Vector2i = layer.get_cell_atlas_coords(cell)
            counts[key] = int(counts.get(key, 0)) + 1
    var total := 0
    var top := 0
    for k in counts:
        total += counts[k]
        top = maxi(top, counts[k])
    print("WORLD cells total=", total, " ground=", ground_layer.get_used_cells().size(),
        " overlay=", overlay_layer.get_used_cells().size(),
        " materials=", counts.size(), " top_share=", float(top) / maxf(total, 1))
    check.call("cells_populated", ground_layer.get_used_cells().size() > 800
        and overlay_layer.get_used_cells().size() > 200)
    check.call("material_diversity", counts.size() >= 12)
    check.call("no_repetition_field", float(top) / maxf(total, 1) < 0.34)
    for anchor in [WestLayout.SPAWN_POS, WestLayout.SHRINE_POS,
            WestLayout.BOSS_POS, Vector2(2450, 700),
            WestLayout.BRIARFORD_SANCTUARY_POS, Vector2(2960, 750),
            Vector2(3260, 760)]:
        var acell := ground_layer.local_to_map(anchor)
        check.call("anchor_covered_%d_%d" % [int(anchor.x), int(anchor.y)],
            ground_layer.get_cell_source_id(acell) >= 0)
    check.call("tileset_isometric", ground_layer.tile_set.tile_shape
        == TileSet.TILE_SHAPE_ISOMETRIC
        and ground_layer.tile_set.tile_size == TILE_SIZE)
    check.call("y_sort", y_sort_enabled and props_root.y_sort_enabled
        and sanctuaries[0].y_sort_enabled)
    check.call("sanctuaries_2", sanctuaries.size() == 2
        and sanctuaries[0].sanctuary_id == &"western_shrine"
        and sanctuaries[1].sanctuary_id == &"briarford")
    check.call("anchors_match_main",
        sanctuaries[0].position == Vector2(620, 560)
        and sanctuaries[1].position == Vector2(2920, 620))
    # Foot collision physics: prop foot + north cliff hit, road centre free.
    var space := get_world_2d().direct_space_state
    var hit := func(p: Vector2) -> bool:
        var q := PhysicsPointQueryParameters2D.new()
        q.position = p
        return not space.intersect_point(q).is_empty()
    check.call("foot_collision_prop", hit.call(Vector2(470, 694)))
    check.call("foot_collision_cliff", hit.call(Vector2(1700, 80)))
    check.call("road_centre_walkable", not hit.call(Vector2(1550, 760))
        and not hit.call(Vector2(380, 860)))
    check.call("barrier_seals_gate", hit.call(Vector2(2450, 700)))
    set_boss_cleansed(true)
    await get_tree().physics_frame
    await get_tree().physics_frame
    check.call("barrier_opens_on_cleanse", not hit.call(Vector2(2450, 700))
        and not barrier.visible)
    if failures.is_empty():
        print("WORLD PASS")
        get_tree().quit(0)
    else:
        print("WORLD FAIL: ", ", ".join(PackedStringArray(failures)))
        get_tree().quit(1)
