class_name Hd2dDamageVariant
extends RefCounted
## CAST8-03 (P0) damage-state selection plumbing: HP-fraction
## tiers + variant-anim resolution, shared by Elyra (D1/D2
## left chassis reveal, LEDGER D16 android cues options 1+2:
## tier 0/full health subtle seams, gold ear units, ring
## irises, sternum port; D1 <=50% HP reveal begins; D2 <=25%
## HP reveal progressed; ceramic doll option 3 NOT chosen)
## and enemies (cracked/corruption overlay).
## Pure logic, no nodes, no assets loaded here.
##
## NO runtime damage art exists today (audit cast8dir-cycle3:
## Elyra D1/D2 zero sets, enemy overlay zero sets). This file
## only decides WHICH anim would play IF the art lands, and
## falls back tier-by-tier to the base anim when it has not.
## Nothing here invents art or claims a visual verdict.
##
## Tier contract (one place to change):
##   tier 0 base   : frac >  enter1
##   tier 1 (D1)   : frac <= enter1
##   tier 2 (D2)   : frac <= enter2
## Generic enemies + Elyra: enter 0.50/0.25 (121 s4 enemy
## spec; Elyra reuses until design locks separate integrity
## numbers). Boss: enter 0.66/0.33 (121 s4 boss phases 66/33
## are the damage set, not a second full set) via
## tier_for_boss(); generic callers must not use boss enters.
##
## Hysteresis: crossing DOWN (taking damage) applies at the
## threshold exactly. Crossing back UP (heal/regen) must clear
## threshold + HYSTERESIS, so HP hovering at 50% cannot flicker
## skin<->robotic every tick. Multi-tier jumps apply in one
## call both ways (full -> 10% is tier 2; 10% -> full is 0).
##
## Variant naming contract for the art tickets:
##   anim  : "<state>_<dir>_d1" / "<state>_<dir>_d2"
##           (enemy: in the core8dir set or a merged
##           <id>_damage_spriteframes.tres overlay set;
##           Elyra: built from the body page below)
##   page  : Elyra body "atlas/elyra_<action>_body_d1.png"
##           (same 256x384 cell grid / row order as base;
##           shard layer is NEVER variant-swapped: exactly
##           12 crystals invariant; Elyra's head halo is
##           separate art too -- LEDGER D17 halo arc H0-H4,
##           story-permanent humanity progress, NEVER
##           heal-repaired, orthogonal to this HP tier:
##           a future halo resolver (CAST8-03-style seam,
##           save stage flag) composes with, and must not
##           be driven by, damage tier. D18: armoured
##           legs/thigh boots kept, soft cloth-leg NOT
##           chosen.)
## A variant state counts present only when ALL 8 dirs carry
## it with >=1 frame; a partial variant is treated as absent
## so facing changes can never pop between variant and base.

const TIER_BASE := 0
const TIER_D1 := 1
const TIER_D2 := 2
const TIER1_ENTER := 0.50 ## <=50% HP enters D1 / overlay 1
const TIER2_ENTER := 0.25 ## <=25% HP enters D2 / overlay 2
const BOSS_TIER1_ENTER := 0.66 ## boss phase 2 / damage 1 (121 s4)
const BOSS_TIER2_ENTER := 0.33 ## boss phase 3 / damage 2 (121 s4)
const HYSTERESIS := 0.05 ## heal must clear enter + this to drop


## HP fraction in [0,1]. Invalid input (max <= 0, NaN/inf)
## reads as full: never claim damage art on bad numbers.
static func frac_of(hp: float, max_hp: float) -> float:
	if not is_finite(hp) or not is_finite(max_hp) \
			or max_hp <= 0.0:
		return 1.0
	return clampf(hp / max_hp, 0.0, 1.0)


## Tier for an HP fraction, given the tier currently shown
## (hysteresis on the way back up only, see header). NaN frac
## keeps the current tier; out-of-range frac clamps.
static func tier_for(frac: float, current: int = TIER_BASE,
		enter1: float = TIER1_ENTER,
		enter2: float = TIER2_ENTER,
		hysteresis: float = HYSTERESIS) -> int:
	var cur := clampi(current, TIER_BASE, TIER_D2)
	if is_nan(frac):
		return cur
	var f := clampf(frac, 0.0, 1.0)
	var h := maxf(hysteresis, 0.0)
	# Raw tier ignoring hysteresis (damage direction).
	var raw := TIER_BASE
	if f <= enter2:
		raw = TIER_D2
	elif f <= enter1:
		raw = TIER_D1
	if raw >= cur:
		return raw
	# Healing: step down only past enter + hysteresis. The
	# loop lets a big heal drop both tiers in one call while
	# a small heal inside the band holds the shown tier.
	var tier := cur
	while tier > raw:
		var enter := enter2 if tier == TIER_D2 else enter1
		if f <= enter + h:
			break
		tier -= 1
	return tier


## Boss tier for an HP fraction: phase thresholds 66/33 are
## the damage-variant enters (121 s4), same hysteresis rule
## (heal must clear 0.71 / 0.38 to step back down). Generic
## enemies/Elyra stay on tier_for() 50/25.
static func tier_for_boss(frac: float,
		current: int = TIER_BASE) -> int:
	return tier_for(frac, current, BOSS_TIER1_ENTER,
			BOSS_TIER2_ENTER)


static func suffix(tier: int) -> String:
	match clampi(tier, TIER_BASE, TIER_D2):
		TIER_D1:
			return "_d1"
		TIER_D2:
			return "_d2"
	return ""


## "d0" / "d1" / "d2" label for status strings.
static func label(tier: int) -> String:
	return "d%d" % clampi(tier, TIER_BASE, TIER_D2)


## Complete 8-dir variant for one state? dirs is the caller's
## sector order (both layers use s,se,e,ne,n,nw,w,sw).
static func has_variant_state(frames: SpriteFrames,
		state_name: String, tier: int, dirs: Array) -> bool:
	if frames == null or tier <= TIER_BASE:
		return false
	for dir_name: String in dirs:
		var anim := StringName(state_name + "_" + dir_name
				+ suffix(tier))
		if not frames.has_animation(anim) \
				or frames.get_frame_count(anim) == 0:
			return false
	return true


## Highest tier <= requested whose variant state is complete
## in frames; TIER_BASE when none is (clean base fallback).
static func tier_used_for(frames: SpriteFrames,
		state_name: String, tier: int, dirs: Array) -> int:
	var t := clampi(tier, TIER_BASE, TIER_D2)
	while t > TIER_BASE:
		if has_variant_state(frames, state_name, t, dirs):
			return t
		t -= 1
	return TIER_BASE


## Resolve "<state>_<dir>" at a damage tier against what the
## set actually carries. Returns {anim, tier_used, fell_back}:
## anim is the variant anim when present, else the next lower
## tier's, else the base anim. fell_back = tier_used < tier
## (status strings must say so; never silently claim D1/D2).
static func resolve_state_anim(frames: SpriteFrames,
		state_name: String, dir_name: String, tier: int,
		dirs: Array) -> Dictionary:
	var used := tier_used_for(frames, state_name, tier, dirs)
	return {
		"anim": StringName(state_name + "_" + dir_name
				+ suffix(used)),
		"tier_used": used,
		"fell_back": used < clampi(tier, TIER_BASE, TIER_D2),
	}


## Honest one-line status for a resolved selection:
##   "d0:base:idle"                no damage tier requested
##   "d1:variant:idle"             D1 art present and playing
##   "d2:fallback_d1:idle"         D2 absent, D1 playing
##   "d1:fallback_base:idle"       no variant art, base playing
static func status_for(state_name: String, tier: int,
		tier_used: int) -> String:
	var want := clampi(tier, TIER_BASE, TIER_D2)
	var used := clampi(tier_used, TIER_BASE, TIER_D2)
	if want == TIER_BASE:
		return "d0:base:" + state_name
	if used == want:
		return label(want) + ":variant:" + state_name
	if used == TIER_BASE:
		return label(want) + ":fallback_base:" + state_name
	return label(want) + ":fallback_" + label(used) \
			+ ":" + state_name


## Copy complete *_d1/*_d2 anims from an overlay SpriteFrames
## into dst (enemy <id>_damage_spriteframes.tres route, Elyra
## overlay route). Only variant anims are copied, only when
## the overlay carries the full 8 dirs for that state+tier,
## and existing dst anims are never overwritten. Frame speed,
## loop and per-frame durations are preserved. Returns the
## number of anims copied (0 = no usable variant art).
static func merge_variant_anims(dst: SpriteFrames,
		src: SpriteFrames, dirs: Array) -> int:
	if dst == null or src == null:
		return 0
	var copied := 0
	var states := {}
	for anim: StringName in src.get_animation_names():
		var name := String(anim)
		for tier in [TIER_D1, TIER_D2]:
			var suf := suffix(tier)
			if not name.ends_with(suf):
				continue
			var stem := name.trim_suffix(suf) # <state>_<dir>
			var cut := stem.rfind("_")
			if cut > 0:
				states[stem.substr(0, cut) + ":" + str(tier)] = true
	for key: String in states:
		var parts := key.split(":")
		var state_name := parts[0]
		var tier := int(parts[1])
		if not has_variant_state(src, state_name, tier, dirs):
			continue # partial variant: absent, never half-merged
		for dir_name: String in dirs:
			var anim := StringName(state_name + "_" + dir_name
					+ suffix(tier))
			if dst.has_animation(anim):
				continue
			dst.add_animation(anim)
			dst.set_animation_speed(anim,
					src.get_animation_speed(anim))
			dst.set_animation_loop(anim,
					src.get_animation_loop(anim))
			for i in src.get_frame_count(anim):
				dst.add_frame(anim,
						src.get_frame_texture(anim, i),
						src.get_frame_duration(anim, i))
			copied += 1
	return copied
