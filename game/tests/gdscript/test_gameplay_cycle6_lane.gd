extends AutoworkTest
## Gameplay cycle6 lane: main-path telegraph BUDGET prep (07 §2.4,
## 17 §8.1). Arena enforces <=3 telegraph TOKENS (bruiser/boss
## cost 2) with 0.3 s grant spacing; main_3d._tick_enemy counts
## heads and its same-tick recount (maxi(windups, 1)) lets every
## eligible enemy grant on one frame. Integrator applies
## docs/cycle6_telegraph_budget_main.patch (after cycle5 lane
## patch); this lane pins the contract it must match: constants
## parity, token costs (phase-invariant), exact budget
## combinations, the draft grant accounting simulated on real
## attack_params (no overshoot, spacing, no starvation), and the
## live arena sequence boss(2)+fodder(1)=3 with a third waiting.
## No main/UI/town touched.

const STEP := 1.0 / 60.0
const ROSTER: Array[String] = ["boss", "bruiser", "frontline",
		"rusher", "caster", "frontline"]


func _params(archetype: String) -> Dictionary:
	var d := Combat3DRemnantDummy.new()
	add_child(d)
	d.configure(archetype)
	var p := d.attack_params()
	# free() not queue_free(): off-tree test roots never flush the
	# deletion queue before Autowork counts orphans (whole subtree).
	d.free()
	return p


func test_budget_constants_parity_main_arena() -> void:
	assert_eq(RegionAuthoring.MAX_TELEGRAPHS, 3)
	assert_eq(Combat3DArena.MAX_TELEGRAPHS,
			RegionAuthoring.MAX_TELEGRAPHS,
			"main and arena share one token budget")
	assert_eq(RegionAuthoring.MAX_AGGRO, Combat3DArena.MAX_ENEMIES)
	assert_almost_eq(Combat3DArena.GRANT_SPACING, 0.3, 0.001)
	# Spacing is shorter than every windup, so a second grant can
	# start while the first still telegraphs (sequential impacts,
	# never same-frame stacking).
	for arch in Combat3DRemnantDummy.ARCHETYPES:
		assert_true(float(_params(arch)["telegraph"])
				> Combat3DArena.GRANT_SPACING, arch)


func test_token_costs_by_archetype_and_boss_phase() -> void:
	var expect := {"frontline": 1, "rusher": 1, "caster": 1,
			"bruiser": 2, "boss": 2}
	for arch in expect:
		assert_eq(int(_params(arch)["token_cost"]),
				int(expect[arch]), arch)
	# Phase-invariant: a boss swap mid-windup (cycle5) cannot
	# change what its live windup costs the budget.
	var boss := Combat3DRemnantDummy.new()
	add_child(boss)
	boss.configure("boss")
	for ph in [1, 2, 3]:
		boss.phase = ph
		assert_eq(int(boss.attack_params()["token_cost"]), 2,
				"boss phase %d" % ph)
	boss.free()


## Exhaustive subsets of a full 6-roster: the draft predicate
## (tokens + cost <= MAX_TELEGRAPHS) admits a set iff its token
## sum fits; heads alone never decide (boss+bruiser = 2 heads
## but 4 tokens, refused; three fodder = 3 heads, admitted).
func test_budget_admits_exactly_token_combinations() -> void:
	var costs: Array[int] = []
	for arch in ROSTER:
		costs.append(int(_params(arch)["token_cost"]))
	var max_heads := 0
	for mask in 1 << ROSTER.size():
		var tokens := 0
		var heads := 0
		for i in ROSTER.size():
			if mask & (1 << i):
				tokens += costs[i]
				heads += 1
		if tokens <= RegionAuthoring.MAX_TELEGRAPHS:
			max_heads = maxi(max_heads, heads)
			assert_true(heads <= 3, "heads cap implied by tokens")
	# boss(2) + bruiser(2) never co-windup; boss + one fodder
	# exactly fills the budget, any third grant is refused.
	assert_true(costs[0] + costs[1]
			> RegionAuthoring.MAX_TELEGRAPHS)
	assert_eq(costs[0] + costs[2], RegionAuthoring.MAX_TELEGRAPHS)
	assert_eq(max_heads, 3, "three fodder still co-windup")


## Draft accounting, simulated exactly as the patch writes it:
## count live tokens once, per entry in roster order grant iff
## cooldown done + spacing expired + tokens+cost fits, then
## update the running total on start/resolve. Real telegraph/
## cooldown/cost per archetype; recovery (0.8 s) is subsumed by
## every cooldown (>= 1.3 s). All six stay in range and aggroed
## for 30 s: budget never overshoots, grants never stack inside
## the spacing, and no roster slot starves in any order.
func test_draft_grant_model_never_overshoots_or_starves() -> void:
	var orders: Array = [ROSTER,
			["frontline", "rusher", "caster", "frontline",
					"bruiser", "boss"],
			["frontline", "frontline", "frontline",
					"frontline", "frontline", "frontline"]]
	for roster in orders:
		var n: int = roster.size()
		var tel: Array[float] = []
		var cd: Array[float] = []
		var grants: Array[int] = []
		var params: Array = []
		for arch in roster:
			params.append(_params(arch))
			tel.append(0.0)
			cd.append(0.0)
			grants.append(0)
		var grant_left := 0.0
		var starts: Array[float] = []
		var max_tokens := 0
		for k in 1800: # 30 s
			grant_left = maxf(grant_left - STEP, 0.0)
			var tokens := 0
			for i in n:
				if tel[i] > 0.0:
					tokens += int(params[i]["token_cost"])
			for i in n:
				if tel[i] > 0.0:
					tel[i] -= STEP
					if tel[i] <= 0.0:
						tokens -= int(params[i]["token_cost"])
						cd[i] = float(params[i]["cooldown"])
					continue
				cd[i] = maxf(cd[i] - STEP, 0.0)
				if cd[i] <= 0.0 and grant_left <= 0.0 \
						and tokens + int(params[i]["token_cost"]) \
								<= RegionAuthoring.MAX_TELEGRAPHS:
					tel[i] = float(params[i]["telegraph"])
					tokens += int(params[i]["token_cost"])
					grant_left = Combat3DArena.GRANT_SPACING
					grants[i] += 1
					starts.append(float(k) * STEP)
			max_tokens = maxi(max_tokens, tokens)
			assert_true(tokens <= RegionAuthoring.MAX_TELEGRAPHS,
					"tokens %d frame %d" % [tokens, k])
		assert_eq(max_tokens, 3, "budget actually fills")
		assert_true(starts.size() >= 12, "pressure actually ran")
		for i in range(1, starts.size()):
			assert_true(starts[i] - starts[i - 1]
					>= Combat3DArena.GRANT_SPACING - STEP,
					"grant spacing %.3f"
					% (starts[i] - starts[i - 1]))
		for i in n:
			assert_true(grants[i] >= 3,
					"slot %d (%s) grants %d, no starvation"
					% [i, roster[i], grants[i]])


## Live arena sequence the main patch must reproduce: boss (2)
## grants first, one fodder (1) fills the budget after the
## spacing, the second fodder waits although eligible (cooldown
## done, in range) until a strike frees tokens. Never three
## markers at once in this roster, tokens never above 3.
func test_arena_boss_plus_fodder_fills_budget_third_waits() -> void:
	var arena := Combat3DArena.new()
	add_child(arena)
	arena.build()
	for d in arena.dummies:
		d.take_damage(999.0) # clear adds (pending respawn)
	var boss := arena.spawn_boss(Vector3(0, 0, -2.5))
	var fodder_a := arena.spawn_enemy("frontline",
			Vector3(-2, 0, 0))
	var fodder_b := arena.spawn_enemy("frontline",
			Vector3(2, 0, 0))
	assert_not_null(boss)
	assert_not_null(fodder_a)
	assert_not_null(fodder_b)
	arena.player.global_position = Vector3(0, 0.1, 0)
	for i in range(3, 6):
		arena._cooldowns[i] = 0.0
	arena._grant_left = 0.0
	var grant_order: Array[int] = []
	var grant_frames: Array[int] = []
	var prev: Array[bool] = [false, false, false]
	var max_tokens := 0
	var third_waited_full := false
	for k in 180: # 3 s, before cleared adds respawn
		arena.player.hp = Combat3DPlayerProto.MAX_HP
		arena.tick(STEP)
		max_tokens = maxi(max_tokens, arena.tokens_used())
		assert_true(arena.tokens_used()
				<= RegionAuthoring.MAX_TELEGRAPHS)
		var live := 0
		for j in 3:
			var active: bool = arena._telegraphs[3 + j].active
			if active:
				live += 1
			if active and not prev[j]:
				grant_order.append(j)
				grant_frames.append(k)
			prev[j] = active
		assert_true(live <= 2,
				"boss+fodder roster: never 3 markers")
		if arena.tokens_used() == 3 \
				and not arena._telegraphs[5].active:
			third_waited_full = true
		if grant_order.size() == 3:
			break
	assert_eq(grant_order, [0, 1, 2],
			"roster order: boss, fodder A, fodder B")
	assert_eq(max_tokens, 3, "boss(2)+fodder(1) fills budget")
	assert_true(third_waited_full,
			"third waited while budget was full")
	for i in range(1, grant_frames.size()):
		assert_true(float(grant_frames[i] - grant_frames[i - 1])
				* STEP >= Combat3DArena.GRANT_SPACING - STEP,
				"grant spacing frames %d"
				% (grant_frames[i] - grant_frames[i - 1]))
	arena.free()
