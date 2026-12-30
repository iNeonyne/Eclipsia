class_name ModularBuilder
extends RefCounted
## Interface stub for runtime modular builders (houses/terraces/scatter).
## Contract every builder must honour (see procedural/README.md):
##   build(seed, params) -> { root: Node3D, collision: Array[Shape3D],
##                           anchors: Dictionary, stats: Dictionary }
## stats must report tris + draw_calls + outline_passes for budget QC.
## No builder may exceed budgets silently; return stats, let QC judge.

func build(_seed_value: int, _params: Dictionary) -> Dictionary:
	push_warning("ModularBuilder.build is a stub — subclass per asset class.")
	return {"root": null, "collision": [], "anchors": {},
		"stats": {"tris": 0, "draw_calls": 0, "outline_passes": 0}}
