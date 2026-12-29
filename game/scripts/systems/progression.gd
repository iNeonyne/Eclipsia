class_name SysProgression
extends RefCounted
## Levels + crystal resonance progression. No gear, ever [Canon]:
## power = level stats (modest, capped) + crystal tier unlocks
## (contract ids for shard_forms) + player skill. Regional-band
## scaling keeps open-world order flexible without trivialising.

var xp: float = 0.0
var resonance: int = 0 # crystal progression currency, story/quest earned


static func xp_to_next(level: int) -> float:
	if level >= int(SysBalance.PROGRESSION["level_cap"]):
		return INF
	return round(float(SysBalance.PROGRESSION["xp_base"])
		* pow(float(maxi(level, 1)), float(SysBalance.PROGRESSION["xp_exponent"])))


static func level_for_xp(total_xp: float) -> int:
	var level := 1
	if not is_finite(total_xp):
		return level
	var remaining := maxf(total_xp, 0.0)
	while remaining >= xp_to_next(level):
		remaining -= xp_to_next(level)
		level += 1
	return level


func level() -> int:
	return level_for_xp(xp)


## Returns levels gained (0+). XP never negative, cap is hard.
func gain_xp(amount: float) -> int:
	var before := level()
	if not is_finite(amount) or amount <= 0.0:
		return 0 ## NaN/INF/negative gain never de-levels or poisons.
	xp = maxf(xp + amount, 0.0)
	return level() - before


func stats() -> Dictionary:
	var p: Dictionary = SysBalance.PROGRESSION
	var lv := level()
	return {
		"level": lv,
		"max_hp": float(p["base_max_hp"]) + float(p["hp_per_level"]) * (lv - 1),
		"dmg_mult": minf(1.0 + float(p["dmg_mult_per_level"]) * (lv - 1),
			float(p["dmg_mult_cap"])),
		"crystal_tier": crystal_tier(),
	}


func crystal_tier() -> int:
	var tier := 0
	var tiers: Array = SysBalance.PROGRESSION["crystal_tiers"]
	for i in tiers.size():
		if resonance >= int(tiers[i]["resonance"]):
			tier = i
	return tier


func crystal_unlocks() -> Array[String]:
	var out: Array[String] = []
	var tiers: Array = SysBalance.PROGRESSION["crystal_tiers"]
	for i in crystal_tier() + 1:
		out.append(String(tiers[i]["unlock"]))
	return out


## Gain resonance; returns newly unlocked contract ids (may be empty).
func gain_resonance(amount: int) -> Array[String]:
	if amount <= 0:
		return [] ## A gain never strips earned crystal unlocks.
	var before := crystal_unlocks()
	resonance = maxi(resonance + amount, 0)
	var fresh: Array[String] = []
	for u: String in crystal_unlocks():
		if u not in before:
			fresh.append(u)
	return fresh


## Enemy stat multiplier for a region band [band_min, band_max]:
## scales toward player level inside the band, clamps outside it.
static func band_scale(player_level: int, band_min: int, band_max: int) -> float:
	var p: Dictionary = SysBalance.PROGRESSION
	var lo := mini(band_min, band_max)
	var hi := maxi(band_min, band_max)
	var effective := clampi(player_level, lo, hi)
	var delta := effective - lo
	return clampf(1.0 + float(p["band_scale_per_level"]) * delta,
		float(p["band_scale_min"]), float(p["band_scale_max"]))


func to_dict() -> Dictionary:
	return {"xp": xp, "resonance": resonance}


func from_dict(d: Dictionary) -> void:
	var raw_v: Variant = d.get("xp", 0.0)
	var raw_xp := float(raw_v) \
			if typeof(raw_v) in [TYPE_INT, TYPE_FLOAT] else 0.0
	xp = maxf(raw_xp, 0.0) if is_finite(raw_xp) else 0.0
	var raw_r: Variant = d.get("resonance", 0)
	resonance = maxi(int(raw_r), 0) \
			if typeof(raw_r) in [TYPE_INT, TYPE_FLOAT] \
			and is_finite(float(raw_r)) else 0
