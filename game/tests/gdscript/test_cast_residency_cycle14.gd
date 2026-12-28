extends AutoworkTest
## Cycle14 maker test: dir-half split geometry contract behind
## tools/page_split.py. Pure arithmetic on planner constants --
## no assets loaded, no shipped behaviour changed. The split
## pages themselves are dry-run copies in
## studio/evidence/residency-cycle14/ (pixel/anim/coverage
## verified by the tool); adoption + flag flip + device proof
## remain NOT RUN, residency/G6 stay FAIL.
## Run: blazium --headless --path . \
##   --aw-file=res://tests/gdscript/test_cast_residency_cycle14.gd

const Planner := preload("res://scripts/world/cast_residency.gd")
const Adapter := preload(
		"res://scripts/world/cast_residency_adapter.gd")

const CELL_W := 256
const CELL_H := 384
const MAX_PAGE := 2048
const DIRS_PER_HALF := 4


## Frames/dir implied by a planner group cost: cost =
## 8 dirs * frames * CELL_MIB. Must be a whole number.
func _frames_for(mib: float) -> int:
	var frames := mib / (8.0 * Planner.CELL_MIB)
	assert_almost_eq(frames, roundf(frames), 0.001,
			"group cost is whole frames/dir")
	return int(roundf(frames))


func test_cast_state_dirhalf_pages_fit_2048_exact_cost() -> void:
	for state: String in Planner.STATE_RGBA_MIB:
		var mib := float(Planner.STATE_RGBA_MIB[state])
		var frames := _frames_for(mib)
		var page_w := frames * CELL_W
		var page_h := DIRS_PER_HALF * CELL_H
		assert_true(page_w <= MAX_PAGE,
				state + " half width " + str(page_w))
		assert_true(page_h <= MAX_PAGE,
				state + " half height " + str(page_h))
		# Zero padding: two halves cost exactly the group.
		var half_mib := float(page_w * page_h * 4) / 1048576.0
		assert_almost_eq(half_mib * 2.0, mib, 0.001,
				state + " halves sum to planner cost")
		assert_almost_eq(
				Planner.group_rgba_mib("cast:x:" + state),
				mib, 0.001, state + " group id cost")


func test_elyra_action_dirhalf_pages_fit_2048_exact_cost() -> void:
	for action: String in Planner.ELYRA_ACTION_RGBA_MIB:
		var mib := float(Planner.ELYRA_ACTION_RGBA_MIB[action])
		var frames := _frames_for(mib)
		var page_w := frames * CELL_W
		var page_h := DIRS_PER_HALF * CELL_H
		assert_true(maxi(page_w, page_h) <= MAX_PAGE,
				action + " half page fits 2048")
		var half_mib := float(page_w * page_h * 4) / 1048576.0
		assert_almost_eq(half_mib * 2.0, mib, 0.001,
				action + " halves sum to planner cost")
	# Form attacks share one group (one split page set).
	assert_eq(Adapter.elyra_group("attack_sword"), "elyra:attack")
	assert_eq(Adapter.elyra_group("attack_scythe"), "elyra:attack")


func test_s2_bound_within_d27_guide_arithmetic() -> void:
	var s2 := Planner.ELYRA_CAP_RGBA_MIB \
			+ Planner.CAST_CACHE_CAP_RGBA_MIB \
			+ Planner.OVERHEAD_RESERVE_RGBA_MIB
	assert_almost_eq(s2, 163.47, 0.001, "S2 = 54+72+37.47")
	assert_true(s2 <= Planner.MAX_SAFE_MIB,
			"S2 within 512 guide (arithmetic only)")
	assert_almost_eq(Planner.MAX_SAFE_MIB, 512.0, 0.001,
			"D27 guide, not hard cap")


func test_worst_encounter_states_fit_cast_cap() -> void:
	# Encounter rule bound from cycle12: attack+walk+idle.
	var worst := float(Planner.STATE_RGBA_MIB["attack"]) \
			+ float(Planner.STATE_RGBA_MIB["walk"]) \
			+ float(Planner.STATE_RGBA_MIB["idle"])
	assert_almost_eq(worst, 51.0, 0.001)
	assert_true(worst <= Planner.CAST_CACHE_CAP_RGBA_MIB,
			"3-archetype worst inside cast cap")
	assert_eq(Planner.MAX_ENCOUNTER_ARCHETYPES, 3)
