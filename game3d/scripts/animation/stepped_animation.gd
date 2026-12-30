class_name SteppedAnimation
extends RefCounted
## Stepped (quantized) animation helper — 8-12 fps pose jumps so motion
## reads pixel-to-pixel instead of crawling/shimmering at low internal res.
## Use for: character walk/attack pose time, foliage sway, water/cloud
## scroll phases, lamp flicker. Do NOT use for camera (texel snap handles
## that) or UI (native-res layer stays smooth).
##
## Usage:
##   var step := SteppedAnimation.new(10.0)  # fps, clamped 1..24
##   var t := step.time(elapsed)             # quantized seconds
##   var swing := sin(t * 7.0) * 0.55
##   if step.advanced(elapsed): play_footstep()  # true once per new step

var fps: float
var _last_index: int = -1

func _init(p_fps: float = 10.0) -> void:
	fps = clampf(p_fps, 1.0, 24.0)

## Quantized time: floor(t*fps)/fps. Same input window -> same pose.
func time(t: float) -> float:
	return floor(t * fps) / fps

## Integer step index (for frame selection / event-on-step checks).
func index(t: float) -> int:
	return int(floor(t * fps))

## Phase within the current step, 0..1 (rarely needed; poses hold).
func phase(t: float) -> float:
	var x := t * fps
	return x - floor(x)

## True exactly once when t crosses into a new step (stateful).
func advanced(t: float) -> bool:
	var i := index(t)
	if i != _last_index:
		_last_index = i
		return true
	return false

## Stateless one-liners for call sites without an instance.
static func quantized(t: float, p_fps: float = 10.0) -> float:
	return floor(t * clampf(p_fps, 1.0, 24.0)) / clampf(p_fps, 1.0, 24.0)

static func swing(t: float, speed: float, amplitude: float, p_fps: float = 10.0) -> float:
	return sin(quantized(t, p_fps) * speed) * amplitude
