extends AutoworkTest
## Cycle12 maker test: planner wired into loader requests +
## threaded adapter behind flag, encounter <=3 archetypes.
## Run: blazium --headless --path . \
##   --aw-file=res://tests/gdscript/test_cast_residency_cycle12.gd
## Device VRAM / ASTC / flag-on shipped behaviour NOT RUN.

const Planner := preload("res://scripts/world/cast_residency.gd")
const Adapter := preload(
		"res://scripts/world/cast_residency_adapter.gd")
const EnemyLayer := preload(
		"res://scripts/combat3d/enemy_sprite_layer.gd")
const NpcLayer := preload("res://scripts/world/npc_sprite_layer.gd")
# Small real resource for threaded-load mechanics; group cost
# accounting is planner fiction here, load/free is real.
const SMALL_PATH := "res://scripts/world/cast_residency.gd"


func _adapter(budget: float = 80.0, divisor: float = 1.0):
	var a = Adapter.new()
	a.enabled = true
	a.configure(budget, divisor)
	return a


func test_flag_default_on_and_disabled_request_is_noop() -> void:
	# Cycle18 adoption: default ON; disabled instance is noop.
	assert_true(Adapter.DEFAULT_ENABLED)
	var a = Adapter.new()
	a.enabled = false
	var plan: Dictionary = a.request(
			["cast:x:idle"], ["cast:x:idle"],
			{"cast:x:idle": SMALL_PATH})
	assert_false(bool(plan["enabled"]))
	assert_eq((plan["threaded"] as Array).size(), 0)
	assert_false(a.planner.is_resident("cast:x:idle"),
			"flag-off touches no planner state")
	assert_null(a.acquire_blocking("cast:x:idle", SMALL_PATH))


func test_group_builders_match_loader_pages() -> void:
	assert_eq(EnemyLayer.residency_group_for("remnant_soldier"),
			"cast:remnant_soldier:idle")
	assert_eq(EnemyLayer.residency_group_for(
			"pool_acolyte", "walk"), "cast:pool_acolyte:walk")
	assert_eq(Planner.group_rgba_mib(
			EnemyLayer.residency_group_for("husk_runner")), 12.0)
	assert_eq(NpcLayer.residency_group_for("alba"),
			"cast:alba:idle")
	assert_eq(NpcLayer.residency_group_for("alba", "talk"),
			"cast:alba:talk")
	assert_eq(NpcLayer.residency_group_for("shrine_keeper"),
			"page:detailed_npc:shrine_keeper")
	assert_eq(NpcLayer.residency_group_for("villager_man"), "")
	assert_eq(Adapter.elyra_group("attack_scythe"), "elyra:attack")
	assert_eq(Adapter.elyra_group("ultimate"), "elyra:ultimate")


func test_threaded_prefetch_poll_and_evict() -> void:
	var a = _adapter(24.0) # two idle groups fit, third evicts
	var plan: Dictionary = a.request(
			["cast:a:idle", "cast:b:idle"], [],
			{"cast:a:idle": SMALL_PATH,
					"cast:b:idle": SMALL_PATH})
	assert_eq((plan["threaded"] as Array).size(), 2)
	var guard := 0
	while not a.is_held("cast:b:idle") and guard < 200:
		a.poll(2)
		guard += 1
	assert_true(a.is_held("cast:a:idle"))
	assert_true(a.is_held("cast:b:idle"))
	# Touch a, request c: b is LRU victim, held ref dropped.
	a.request(["cast:a:idle"], [])
	plan = a.request(["cast:c:idle"], [],
			{"cast:c:idle": SMALL_PATH})
	assert_true("cast:b:idle" in plan["evict"])
	assert_false(a.is_held("cast:b:idle"))
	assert_true(a.planner.resident_effective_mib() <= 24.0)


func test_acquire_refcount_shares_one_group() -> void:
	var a = _adapter()
	var r1: Resource = a.acquire_blocking(
			"page:full8dir:remnant_soldier", SMALL_PATH)
	var r2: Resource = a.acquire_blocking(
			"page:full8dir:remnant_soldier", SMALL_PATH)
	assert_not_null(r1)
	assert_true(r1 == r2, "shared set, one held resource")
	assert_eq(a.refcount("page:full8dir:remnant_soldier"), 2)
	assert_eq(a.planner.resident_rgba_mib(), 72.0,
			"counted once however many enemies wear it")
	assert_true(a.release("page:full8dir:remnant_soldier"))
	assert_true(a.planner.is_resident(
			"page:full8dir:remnant_soldier"),
			"still displayed by second holder")
	assert_true(a.release("page:full8dir:remnant_soldier"))
	assert_false(a.planner.is_resident(
			"page:full8dir:remnant_soldier"))
	assert_false(a.is_held("page:full8dir:remnant_soldier"))
	assert_false(a.release("page:full8dir:remnant_soldier"))


func test_displayed_group_never_evicted() -> void:
	var a = _adapter(24.0)
	a.acquire_blocking("cast:a:idle", SMALL_PATH)
	# Prefetch pressure: a+b fills budget, c defers; neither
	# can evict displayed a.
	var plan: Dictionary = a.request(
			["cast:b:idle", "cast:c:idle"], [],
			{"cast:b:idle": SMALL_PATH,
					"cast:c:idle": SMALL_PATH})
	assert_true(a.planner.is_resident("cast:a:idle"))
	assert_gt((plan["deferred"] as Array).size(), 0)
	a.release("cast:a:idle")


func test_failed_threaded_load_releases_planner_group() -> void:
	var a = _adapter()
	# Registered path that does not exist: accounting-only
	# failure is recorded, never read as resident texture.
	var plan: Dictionary = a.request(["cast:zz:idle"], [],
			{"cast:zz:idle": "res://assets/no_such_page.png"})
	assert_eq((plan["threaded"] as Array).size(), 0)
	assert_eq(String(a.failures.get("cast:zz:idle", "")),
			"no_registered_path")
	assert_null(a.acquire_blocking(
			"cast:zz:idle", "res://assets/no_such_page.png"))
	assert_false(a.planner.is_resident("cast:zz:idle"),
			"failed acquire leaves no fake resident")


func test_encounter_rule_pure() -> void:
	var ok: Dictionary = Planner.validate_encounter(
			["frontline", "rusher", "frontline", "caster"])
	assert_true(bool(ok["ok"]), "dupes are one resident set")
	assert_eq((ok["distinct"] as Array).size(), 3)
	var bad: Dictionary = Planner.validate_encounter(
			["frontline", "rusher", "caster", "bruiser", "boss"])
	assert_false(bool(bad["ok"]))
	assert_eq(bad["excess"], ["bruiser", "boss"])
	assert_true(bool(Planner.validate_encounter([])["ok"]))


func test_encounter_gate_defers_excess_unless_pinned() -> void:
	var a = _adapter(80.0, 4.0) # ASTC4 arithmetic: budget fits
	var groups := {
		"frontline": ["cast:remnant_soldier:idle"],
		"rusher": ["cast:husk_runner:idle"],
		"caster": ["cast:pool_acolyte:idle"],
		"bruiser": ["cast:battlefield_brute:idle"],
	}
	var paths := {}
	for arch: String in groups:
		paths[groups[arch][0]] = SMALL_PATH
	var plan: Dictionary = a.request_encounter(groups, [], paths)
	assert_false(bool(plan["encounter"]["ok"]))
	assert_eq(plan["encounter"]["excess"], ["bruiser"])
	var reasons: Array = []
	for d: Dictionary in plan["deferred"]:
		reasons.append(String(d["reason"]))
	assert_true("encounter_archetype_cap" in reasons)
	assert_false(a.planner.is_resident(
			"cast:battlefield_brute:idle"))
	# Already-displayed excess loads but is flagged, never
	# silently invisible.
	plan = a.request_encounter(groups,
			["cast:battlefield_brute:idle"], paths)
	assert_true(a.planner.is_resident(
			"cast:battlefield_brute:idle"))
	assert_eq(plan["encounter_violations"], ["bruiser"])


func test_lossless_bound_within_d27_guide() -> void:
	# D27 cycle16: NO hard RAM cap; ~512 MiB sprite guide
	# sprites (was D23 256; 80 hard/64 target before). S2 caps
	# (163.47) and S1 town/combat bounds fit lossless as bound
	# arithmetic -- NOT residency proof: flag is default-off,
	# per-state split pages do not ship, tree not frozen,
	# static 914.23 over guide (WARN, not budget FAIL gate),
	# credit inactive, streaming still required (README).
	var s2 := Planner.ELYRA_CAP_RGBA_MIB \
			+ Planner.CAST_CACHE_CAP_RGBA_MIB \
			+ Planner.OVERHEAD_RESERVE_RGBA_MIB
	assert_eq(Planner.MAX_SAFE_MIB, 512.0)
	assert_eq(Planner.HARD_MIB, 512.0)
	assert_true(s2 <= Planner.HARD_MIB,
			"S2 lossless bound within D27 guide")
	assert_true(s2 / 4.0 <= Planner.TARGET_MIB,
			"ASTC4 arithmetic also fits (not adopted)")
