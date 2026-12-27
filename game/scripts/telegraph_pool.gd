class_name TelegraphPool
extends RefCounted
## Telegraph token pool extracted from main.gd (bounded extraction,
## B-04): at most MAX simultaneous telegraphs (canon cap 3). Pure
## logic, no nodes owned; Main delegates try_acquire/release/count
## so its public contract (autotest/greybox) is unchanged.

const MAX_SIMULTANEOUS := 3

var _holders: Array[Node] = []


func try_acquire(requester: Node) -> bool:
	_holders = _holders.filter(
		func(h: Node) -> bool: return is_instance_valid(h))
	if requester in _holders:
		return true
	if _holders.size() >= MAX_SIMULTANEOUS:
		return false
	_holders.append(requester)
	return true


func release(requester: Node) -> void:
	_holders.erase(requester)


func active_count() -> int:
	return _holders.size()
