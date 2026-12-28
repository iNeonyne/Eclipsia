class_name TelegraphPool
extends RefCounted
## Telegraph token pool extracted from main.gd (bounded extraction,
## B-04): at most MAX_SIMULTANEOUS telegraph TOKENS (canon cap 3).
## Main-parity token budget: a major (bruiser/boss) windup costs 2
## tokens, others 1 — so major+minor fills the budget and three
## majors can never stack (that would be 6 tokens). Pure logic, no
## nodes owned; Main delegates try_acquire/release/count so its
## public contract (autotest/greybox) is unchanged. active_count()
## counts holders; tokens_used() counts the budget actually spent.

const MAX_SIMULTANEOUS := 3 ## token budget, not shape count
const TOKEN_COST_MINOR := 1
const TOKEN_COST_MAJOR := 2

var _holders: Array[Node] = []
var _costs: Dictionary = {} ## instance_id -> token cost


func try_acquire(requester: Node, token_cost: int = TOKEN_COST_MINOR) -> bool:
	_prune()
	if requester == null or token_cost < 1 \
			or token_cost > MAX_SIMULTANEOUS:
		return false ## null / free / impossible-cost telegraphs refused
	var id := requester.get_instance_id()
	if requester in _holders:
		# Re-acquire is idempotent at the same/lower cost; upgrading
		# (minor -> major) must re-check the budget, never overshoot.
		var held := int(_costs.get(id, TOKEN_COST_MINOR))
		if token_cost <= held:
			return true
		if tokens_used() - held + token_cost > MAX_SIMULTANEOUS:
			return false
		_costs[id] = token_cost
		return true
	if tokens_used() + token_cost > MAX_SIMULTANEOUS:
		return false
	_holders.append(requester)
	_costs[id] = token_cost
	return true


func release(requester: Node) -> void:
	if requester == null:
		return
	_holders.erase(requester)
	_costs.erase(requester.get_instance_id())


func active_count() -> int:
	_prune()
	return _holders.size()


func tokens_used() -> int:
	_prune()
	var total := 0
	for holder: Node in _holders:
		total += int(_costs.get(holder.get_instance_id(),
				TOKEN_COST_MINOR))
	return total


func _prune() -> void:
	# Manual loop: a typed filter lambda cannot receive a freed
	# holder at all (conversion error), wedging the prune.
	var kept: Array[Node] = []
	for h: Variant in _holders:
		if is_instance_valid(h):
			kept.append(h)
	_holders = kept
	var live: Dictionary = {}
	for holder: Node in _holders:
		var id := holder.get_instance_id()
		live[id] = int(_costs.get(id, TOKEN_COST_MINOR))
	_costs = live
