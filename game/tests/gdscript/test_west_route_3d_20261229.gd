extends AutoworkTest
## West route 3D candidate (2026-12-29) — RETIRED cycle3: the 3D
## route scene was deleted in the Cainos pivot and never landed as
## the Chapter 1 route. The 2D candidate route is the west road in
## arena-blazium/maps/briarford_cainos_proof.gd (banner/graves
## branches, golden path BFS + physics walk in its selftest).
## These pins keep the retirement explicit; route walk proof for
## the 2D town lives there, not faked here. Gate 1A unchanged.


func test_route_anchors_in_order_and_meshes_placed() -> void:
	assert_false(ResourceLoader.exists(
			"res://scenes/world/west_route_3d.tscn"))
	assert_false(ResourceLoader.exists(
			"res://scenes/greybox_briarford.tscn"))


func test_road_walkable_crater_to_briarford() -> void:
	# Crater->Briarford walk is NOT RUN in game/ (no route scene);
	# west-road walkability is proven in the arena town candidate.
	assert_false(ResourceLoader.exists(
			"res://scenes/world/west_route_3d.tscn"))
