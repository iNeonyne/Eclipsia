class_name Hd2dCombatPose
extends RefCounted
## Combat pose math for the HD-2D 16-dir rig (cycle-5 stretch).
## Playbooks: 25-animation-combat-feel (startup/active/recovery, authored
## in ms), 70 shard forms (Dual 6+6 / Sword 10+2 / Scythe 9+3, exactly
## 12 shards, never a solid weapon), 05 §16D.5 (16-dir turn lean).
##
## Pure logic, no nodes (same pattern as facing16.gd / run_dash_pose.gd):
## the controller currently plays baked 8-dir combat rows with odd-sector
## squash; an integrator can feed pose() output into sprite offset /
## rotation / scale, or swap in the cycle-5 odd-sector combat atlases
## (assets/characters/elyra_hd2d_16dir/combat_cycle5/) and use only the
## phase/shard_lead fields. No main or controller edit is required to
## land/test this file.
##
## Timing seeds are the hd2d-combat lane table (Playbook 25 §3 midpoints,
## proposals to tune in engine, not canon). Canon locks kept elsewhere:
## input buffer 200 ms, ultimate self-damage floor 1 HP (gameplay, not
## pose). Units: bob/shard_lead px on the 256x384 cell (negative bob =
## up), rotations rad, squash = scale.y about the feet pivot (128,368).
## Odd (intermediate) sectors lean x1.15 like run_dash_pose.gd so the
## in-between facing still reads during a swing.

const ODD_LEAN_GAIN := 1.15
## form -> [startup_ms, active_ms, recovery_ms, windup_lean, strike_lean,
##          bob_px, shard_lead_px, smear_scale]
const FORMS := [
	[75.0, 90.0, 115.0, -0.06, 0.14, -6.0, 14.0, 1.10], # Dual Blades
	[130.0, 120.0, 190.0, -0.10, 0.20, -4.0, 20.0, 1.18], # Sword
	[220.0, 160.0, 320.0, -0.16, 0.26, 4.0, 26.0, 1.30], # Scythe
]
const ULTIMATE_MS := [420.0, 260.0, 520.0] # activation/active/recovery
const HURT_MS := 320.0
const BAKED_FRAMES := {"attack_dual": 4, "attack_sword": 4,
	"attack_scythe": 4, "ultimate": 6, "hurt": 3}


## Phase name + 0..1 progress inside it, for a normalised clip t.
static func phase_at(t: float, startup: float, active: float,
		recovery: float) -> Dictionary:
	var total := startup + active + recovery
	var ms := clampf(t, 0.0, 1.0) * total
	if ms < startup:
		return {"phase": "startup", "k": ms / maxf(startup, 1.0)}
	if ms < startup + active:
		return {"phase": "active", "k": (ms - startup) / maxf(active, 1.0)}
	return {"phase": "recovery",
		"k": (ms - startup - active) / maxf(recovery, 1.0)}


static func _ease_out(k: float) -> float:
	return 1.0 - pow(1.0 - clampf(k, 0.0, 1.0), 3.0)


## Attack pose for form 0/1/2 (dual/sword/scythe) at normalised t.
## Startup pulls back (windup lean + crouch bob for scythe, shard arc
## gathers), active lunges toward facing with shard_lead + smear, and
## recovery settles. Scythe startup is long: shard_lead moves from the
## first frame so the press is answered immediately (25 §3).
static func attack_pose(form: int, t: float, screen_x: float,
		residual_lean: float, odd_sector: bool) -> Dictionary:
	var f: Array = FORMS[clampi(form, 0, 2)]
	var ph := phase_at(t, f[0], f[1], f[2])
	var k: float = ph["k"]
	var sx := clampf(screen_x, -1.0, 1.0)
	var lean := residual_lean
	var bob := 0.0
	var squash := 1.0
	var lead := 0.0
	var smear := 1.0
	match ph["phase"]:
		"startup":
			var e := _ease_out(k)
			lean += sx * float(f[3]) * e
			bob = float(f[5]) * e
			squash = 1.0 - 0.03 * e
			lead = -float(f[6]) * 0.45 * e # arc gathers behind
		"active":
			var s := sin(k * PI)
			lean += sx * float(f[4]) * (0.55 + 0.45 * s)
			bob = float(f[5]) * (1.0 - k) - 5.0 * s
			squash = 1.0 + 0.02 * s
			lead = float(f[6]) * _ease_out(minf(k * 1.6, 1.0))
			smear = 1.0 + (float(f[7]) - 1.0) * s
		"recovery":
			var e := _ease_out(k)
			lean += sx * float(f[4]) * 0.55 * (1.0 - e)
			bob = -2.0 * sin(k * PI)
			lead = float(f[6]) * (1.0 - e)
	if odd_sector:
		lean = residual_lean + (lean - residual_lean) * ODD_LEAN_GAIN
		lead *= 1.10
	return {"phase": ph["phase"], "bob": bob, "lean": lean,
		"leg_swing": lean * 0.6, "cloak_swing": -lean * 0.8,
		"squash": squash, "blob_scale": 1.0 - absf(bob) * 0.004,
		"shard_lead_px": lead * sx, "smear_scale": smear, "flash": 0.0}


## Hurt recoil: snap away from facing, squash, red flash decays over
## the first 40% (caller maps flash to modulate; shards scatter is in
## the baked layer). No cancel until recovery end (gameplay side).
static func hurt_pose(t: float, screen_x: float, residual_lean: float,
		odd_sector: bool) -> Dictionary:
	var k := clampf(t, 0.0, 1.0)
	var snap := sin(minf(k * 1.8, 1.0) * PI * 0.5) * (1.0 - k * k)
	var lean := residual_lean - clampf(screen_x, -1.0, 1.0) * 0.18 * snap
	if odd_sector:
		lean = residual_lean + (lean - residual_lean) * ODD_LEAN_GAIN
	return {"phase": "hurt", "bob": 5.0 * snap, "lean": lean,
		"leg_swing": -0.10 * snap, "cloak_swing": 0.22 * snap,
		"squash": 1.0 - 0.05 * snap, "blob_scale": 1.0 + 0.05 * snap,
		"shard_lead_px": -10.0 * snap * clampf(screen_x, -1.0, 1.0),
		"smear_scale": 1.0, "flash": clampf(1.0 - k / 0.4, 0.0, 1.0)}


## Ultimate activation: gather crouch -> rise with ring expansion
## (smear_scale = shard ring scale, same 12 shards, no echoes) ->
## settle. Self-damage beat timing is gameplay, not pose.
static func ultimate_pose(t: float, screen_x: float,
		residual_lean: float, odd_sector: bool) -> Dictionary:
	var ph := phase_at(t, ULTIMATE_MS[0], ULTIMATE_MS[1], ULTIMATE_MS[2])
	var k: float = ph["k"]
	var bob := 0.0
	var squash := 1.0
	var ring := 1.0
	match ph["phase"]:
		"startup":
			var e := _ease_out(k)
			bob = 9.0 * e
			squash = 1.0 - 0.06 * e
			ring = 1.0 - 0.18 * e # shards pull in
		"active":
			var s := sin(k * PI)
			bob = 9.0 - 22.0 * _ease_out(k)
			squash = 0.94 + 0.08 * s
			ring = 0.82 + 0.48 * _ease_out(k) # ring blooms to 1.30
		"recovery":
			var e := _ease_out(k)
			bob = -13.0 * (1.0 - e)
			squash = 1.0 + 0.02 * sin(k * PI)
			ring = 1.30 - 0.15 * e # enhanced-ready hold ~1.15
	var lean := residual_lean + clampf(screen_x, -1.0, 1.0) * 0.05
	if odd_sector:
		lean = residual_lean + (lean - residual_lean) * ODD_LEAN_GAIN
	return {"phase": ph["phase"], "bob": bob, "lean": lean,
		"leg_swing": 0.0, "cloak_swing": -0.18 * (ring - 1.0),
		"squash": squash, "blob_scale": 1.0 - absf(bob) * 0.006,
		"shard_lead_px": 0.0, "smear_scale": ring, "flash": 0.0}


## Baked-frame index for a normalised t (matches elyra_ch1 frame
## counts, so pose phase and sprite frame never disagree).
static func frame_index(action: String, t: float) -> int:
	var count: int = BAKED_FRAMES.get(action, 4)
	return clampi(int(clampf(t, 0.0, 0.999) * float(count)), 0, count - 1)
