class_name Hd2dRunDashPose
extends RefCounted
## Run/dash bob+lean pose math for the HD-2D 16-dir rig (cycle-4 stretch).
## Playbooks: 05 §16D.5 (16-dir turn lean), 05 locomotion (run = lean +
## airborne moment, not fast walk; dash = crouch -> burst lean -> brake;
## lean ~12 deg run / 18 deg dash, smoothed ~120 ms by the caller).
##
## Pure logic, no nodes (same pattern as facing16.gd): the controller's
## _pose() currently covers idle/walk/dash only; an integrator adds a RUN
## state by feeding pose() output into the same bone fields. No main or
## controller edit is required to land/test this file.
##
## Intermediate (odd) sectors: with cycle-4 intermediate art landed they
## are real rows, but a slight lean/bob emphasis still sells the in-between
## facing during turns, so odd sectors get lean x1.15 and run bob x0.92
## (foreshortened). Pass odd=false to disable.
##
## Units: bob px on the 640x1024 canvas (negative = up), rotations rad,
## squash = hips scale.y. Feet-pivot compensation stays with the caller:
## hips_y += bob + (1 - squash) * 464 (existing controller formula).

const RUN_BOB_PX := 22.0 ## ~2.2% canvas; walk is 9 px, run reads airborne
const RUN_LEAN_RAD := 0.21 ## ~12 deg at full screen-x facing
const RUN_LEG_RAD := 0.33
const DASH_CROUCH_PX := 12.0
const DASH_BURST_PX := -16.0
const DASH_LEAN_RAD := 0.31 ## ~18 deg burst lean
const ODD_LEAN_GAIN := 1.15
const ODD_BOB_GAIN := 0.92


## Run pose at gait phase (rad, one cycle = 2 steps). screen_x is
## Hd2dFacing16.screen_dir().x (-1 west .. 1 east); residual_lean is
## facing.lean_rad(using_fallback8) so turn lean stacks with run lean.
static func run_pose(phase: float, screen_x: float, residual_lean: float,
		odd_sector: bool) -> Dictionary:
	var bob := -absf(sin(phase)) * RUN_BOB_PX
	var lean := clampf(screen_x, -1.0, 1.0) * RUN_LEAN_RAD \
		+ sin(phase) * 0.02 + residual_lean
	if odd_sector:
		lean *= ODD_LEAN_GAIN
		bob *= ODD_BOB_GAIN
	return {
		"bob": bob,
		"lean": lean,
		"leg_swing": sin(phase) * RUN_LEG_RAD,
		"cloak_swing": -sin(phase - 0.7) * 0.12,
		"squash": 1.0 - absf(cos(phase)) * 0.02,
		"blob_scale": 1.0 - absf(sin(phase)) * 0.12, # tightens in flight
	}


## Dash pose at t in 0..1 over the dash duration: crouch (0-.18, bob
## down, slight back-lean) -> burst (.18-.70, up + forward lean + cloak
## trail) -> brake (.70-1, settle bob, lean decays). Caller smooths lean
## with the existing exp(-12*delta) lerp; bob/squash apply directly.
static func dash_pose(t: float, screen_x: float, residual_lean: float,
		odd_sector: bool) -> Dictionary:
	var bob := 0.0
	var lean := residual_lean
	var squash := 1.0
	var cloak := -0.07
	var sx := clampf(screen_x, -1.0, 1.0)
	if t < 0.18:
		var k := t / 0.18
		bob = DASH_CROUCH_PX * k
		lean += -0.05 * k
		squash = 1.0 - 0.05 * k
	elif t < 0.70:
		var k := (t - 0.18) / 0.52
		var s := sin(k * PI)
		bob = DASH_CROUCH_PX + (DASH_BURST_PX - DASH_CROUCH_PX) * s
		lean += sx * DASH_LEAN_RAD * s
		squash = 0.95 - 0.02 * s
		cloak = -0.28 * s # cloak trails hard in burst
	else:
		var k := (t - 0.70) / 0.30
		bob = 6.0 * sin(k * PI)
		lean += sx * 0.10 * (1.0 - k)
	if odd_sector:
		lean = residual_lean + (lean - residual_lean) * ODD_LEAN_GAIN
	return {
		"bob": bob,
		"lean": lean,
		"leg_swing": 0.24,
		"cloak_swing": cloak,
		"squash": squash,
		"blob_scale": 0.82,
	}


## Phase rate for run: stride-matched like walk (speed / stride cycles).
## Run stride longer than walk_stride_m 1.55; 2.6 m keeps feet planted
## at typical run speed ~5.2 m/s = 2 cycles/s.
static func run_phase_rate(speed_mps: float, stride_m: float = 2.6) -> float:
	return TAU * maxf(speed_mps, 1.2) / stride_m
