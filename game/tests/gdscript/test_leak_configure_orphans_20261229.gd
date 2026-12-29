extends AutoworkTest
## Leak triage 2026-12-29: Combat3DRemnantDummy.configure() rebuilt
## presentation with queue_free()+remove_child(), orphaning ~12 nodes
## per configure for off-tree/headless roots (top orphan owner:
## test_gameplay_cycle4_lane 1,716). Rebuild must free immediately.


func _orphans() -> int:
	return int(Performance.get_monitor(
			Performance.OBJECT_ORPHAN_NODE_COUNT))


func test_configure_rebuild_does_not_orphan_presentation() -> void:
	var d := Combat3DRemnantDummy.new()
	add_child(d)
	d.configure("frontline") # warm: first presentation built
	var before := _orphans()
	for arch in ["rusher", "caster", "bruiser", "boss", "frontline"]:
		d.configure(arch)
	assert_eq(_orphans(), before,
			"5 presentation rebuilds orphan no nodes")
	d.free()


func test_sprite_layer_unbind_does_not_orphan() -> void:
	var layer := EnemySpriteLayer.new()
	add_child(layer)
	layer.bind("frontline")
	var before := _orphans()
	layer.unbind()
	# <= : spr/blob themselves leave the orphan count when freed.
	assert_true(_orphans() <= before, "unbind orphans no nodes")
	layer.free()
