extends Node
## Perf logger — STAGED CANDIDATE (Stage C device lane, 2026-12-30).
## Not wired into game3d: no autoload, no scene reference. Integrating it
## is a separate, owner-gated step (POCO NOT RUN until owner).
##
## What it does: samples renderer/engine monitors every frame for a fixed
## capture window (default 60 s), then writes a JSON summary + per-second
## CSV to user://perf/. Built for the first POCO X6 Pro capture: draw
## calls, primitives, FPS, frame-time percentiles (p50/p95/p99, 1% low),
## texture/video/buffer memory, node count.
##
## Integration (when owner approves device lane):
##   1. Copy to game3d/scripts/perf/perf_logger.gd (keep this header).
##   2. Add as Autoload "PerfLogger" ONLY in the debug/perf export preset,
##      or instance it from a debug menu. Do not add to release preset.
##   3. Optional CLI: --perf-seconds=60 --perf-label=briarford-640
##      Capture auto-starts on ready; call start_capture(60.0) to re-arm.
##   4. Pull results: adb shell run-as <pkg> ls files/perf/  (debug build)
##      or read user://perf/*.json via the in-game debug screen.
##
## Release strip (defence in depth, all three):
##   a. This script self-disables unless OS.is_debug_build() or the
##      "perf_logger" feature tag is present in the export preset.
##   b. Release preset: no autoload entry + export filter excludes
##      scripts/perf/* so the file is not even packed.
##   c. Verify stripped: unzip -l release.apk | grep perf_logger = empty,
##      and a release run creates no user://perf/ directory.
## Guard (a) alone still ships script text; (b)+(c) are the real strip.

const DEFAULT_SECONDS := 60.0
const OUT_DIR := "user://perf"

var _capturing := false
var _capture_seconds := DEFAULT_SECONDS
var _label := "capture"
var _elapsed := 0.0
var _prev_usec := 0
var _frame_ms: Array[float] = []
var _draw_calls: Array[float] = []
var _primitives: Array[float] = []
var _objects: Array[float] = []
var _fps: Array[float] = []
var _process_ms: Array[float] = []
var _physics_ms: Array[float] = []
var _tex_mem_max := 0.0
var _video_mem_max := 0.0
var _buffer_mem_max := 0.0
var _static_mem_max := 0.0
var _node_count_max := 0
# Per-second buckets: [frames, frame_ms_sum, frame_ms_max, draws_max]
var _seconds: Array = []
var _sec_frames := 0
var _sec_ms_sum := 0.0
var _sec_ms_max := 0.0
var _sec_draws_max := 0.0


func _ready() -> void:
	if not (OS.is_debug_build() or OS.has_feature("perf_logger")):
		set_process(false)
		queue_free()
		return
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--perf-seconds="):
			_capture_seconds = clampf(
				float(arg.trim_prefix("--perf-seconds=")), 1.0, 3600.0)
		elif arg.begins_with("--perf-label="):
			_label = arg.trim_prefix("--perf-label=").validate_filename()
	start_capture(_capture_seconds)


func start_capture(seconds: float) -> void:
	_capture_seconds = clampf(seconds, 1.0, 3600.0)
	_elapsed = 0.0
	_frame_ms.clear()
	_draw_calls.clear()
	_primitives.clear()
	_objects.clear()
	_fps.clear()
	_process_ms.clear()
	_physics_ms.clear()
	_seconds.clear()
	_tex_mem_max = 0.0
	_video_mem_max = 0.0
	_buffer_mem_max = 0.0
	_static_mem_max = 0.0
	_node_count_max = 0
	_reset_second()
	_prev_usec = Time.get_ticks_usec()
	_capturing = true
	set_process(true)
	print("PerfLogger: capture start ", _capture_seconds, "s label=", _label)


func _process(delta: float) -> void:
	if not _capturing:
		return
	var now := Time.get_ticks_usec()
	var ms := float(now - _prev_usec) / 1000.0
	_prev_usec = now
	_elapsed += delta
	# Skip the first frame's bogus delta (prev_usec set at arm time).
	if _frame_ms.is_empty() and ms > 250.0:
		return
	_frame_ms.append(ms)
	# Performance monitors (primary) — same facts lane5 probe read via
	# RenderingServer.get_rendering_info; monitors are the in-game API.
	var draws := Performance.get_monitor(
		Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME)
	_draw_calls.append(draws)
	_primitives.append(Performance.get_monitor(
		Performance.RENDER_TOTAL_PRIMITIVES_IN_FRAME))
	_objects.append(Performance.get_monitor(
		Performance.RENDER_TOTAL_OBJECTS_IN_FRAME))
	_fps.append(Performance.get_monitor(Performance.TIME_FPS))
	_process_ms.append(
		Performance.get_monitor(Performance.TIME_PROCESS) * 1000.0)
	_physics_ms.append(
		Performance.get_monitor(Performance.TIME_PHYSICS_PROCESS) * 1000.0)
	_tex_mem_max = maxf(_tex_mem_max, Performance.get_monitor(
		Performance.RENDER_TEXTURE_MEM_USED))
	_video_mem_max = maxf(_video_mem_max, Performance.get_monitor(
		Performance.RENDER_VIDEO_MEM_USED))
	_buffer_mem_max = maxf(_buffer_mem_max, Performance.get_monitor(
		Performance.RENDER_BUFFER_MEM_USED))
	_static_mem_max = maxf(_static_mem_max, Performance.get_monitor(
		Performance.MEMORY_STATIC))
	_node_count_max = maxi(_node_count_max, int(Performance.get_monitor(
		Performance.OBJECT_NODE_COUNT)))
	_sec_frames += 1
	_sec_ms_sum += ms
	_sec_ms_max = maxf(_sec_ms_max, ms)
	_sec_draws_max = maxf(_sec_draws_max, draws)
	if _sec_frames > 0 and _elapsed >= float(_seconds.size() + 1):
		_seconds.append([_sec_frames, _sec_ms_sum, _sec_ms_max,
			_sec_draws_max])
		_reset_second()
	if _elapsed >= _capture_seconds:
		_finish()


func _reset_second() -> void:
	_sec_frames = 0
	_sec_ms_sum = 0.0
	_sec_ms_max = 0.0
	_sec_draws_max = 0.0


func _finish() -> void:
	_capturing = false
	set_process(false)
	if _sec_frames > 0:
		_seconds.append([_sec_frames, _sec_ms_sum, _sec_ms_max,
			_sec_draws_max])
		_reset_second()
	var summary := {
		"schema": "eclipsia.perf_capture/v1",
		"label": _label,
		"engine_version": Engine.get_version_info().get("string", ""),
		"rendering_method": RenderingServer.get_current_rendering_method(),
		"display_server": DisplayServer.get_name(),
		"window_size": str(DisplayServer.window_get_size()),
		"os": OS.get_name() + " " + OS.get_version(),
		"model": OS.get_model_name(),
		"debug_build": OS.is_debug_build(),
		"capture_seconds_requested": _capture_seconds,
		"frames": _frame_ms.size(),
		"frame_ms": _stats(_frame_ms),
		"fps_monitor": _stats(_fps),
		"draw_calls": _stats(_draw_calls),
		"primitives": _stats(_primitives),
		"objects_in_frame": _stats(_objects),
		"process_ms": _stats(_process_ms),
		"physics_ms": _stats(_physics_ms),
		"texture_mem_max_mib": _tex_mem_max / 1048576.0,
		"video_mem_max_mib": _video_mem_max / 1048576.0,
		"buffer_mem_max_mib": _buffer_mem_max / 1048576.0,
		"static_mem_max_mib": _static_mem_max / 1048576.0,
		"node_count_max": _node_count_max,
		"note": "Device numbers only if run on device; headless/editor "
			+ "captures are NOT POCO FPS.",
	}
	DirAccess.make_dir_recursive_absolute(OUT_DIR)
	var stamp := Time.get_datetime_string_from_system().replace(":", "-")
	var base := OUT_DIR + "/perf_" + _label + "_" + stamp
	var jf := FileAccess.open(base + ".json", FileAccess.WRITE)
	if jf == null:
		push_error("PerfLogger: cannot open " + base + ".json")
		return
	jf.store_string(JSON.stringify(summary, "\t"))
	jf.close()
	var cf := FileAccess.open(base + ".csv", FileAccess.WRITE)
	if cf != null:
		cf.store_line("second,frames,frame_ms_avg,frame_ms_max,draws_max")
		for i in _seconds.size():
			var s: Array = _seconds[i]
			var avg := float(s[1]) / maxf(1.0, float(s[0]))
			cf.store_line("%d,%d,%.3f,%.3f,%d" % [
				i, int(s[0]), avg, float(s[2]), int(s[3])])
		cf.close()
	print("PerfLogger: wrote ", base, ".json frames=", _frame_ms.size(),
		" draws_max=", int(_stats(_draw_calls).get("max", 0)),
		" frame_ms_p95=", snappedf(
			float(_stats(_frame_ms).get("p95", 0.0)), 0.01))


func _stats(values: Array[float]) -> Dictionary:
	if values.is_empty():
		return {"count": 0}
	var sorted := values.duplicate()
	sorted.sort()
	var sum := 0.0
	for v in sorted:
		sum += v
	var n := sorted.size()
	# 1% low FPS equivalent: mean of worst 1% frame times, as ms.
	var worst := maxi(1, int(ceil(float(n) * 0.01)))
	var worst_sum := 0.0
	for i in range(n - worst, n):
		worst_sum += sorted[i]
	return {
		"count": n,
		"min": sorted[0],
		"max": sorted[n - 1],
		"avg": sum / float(n),
		"p50": _percentile(sorted, 0.50),
		"p95": _percentile(sorted, 0.95),
		"p99": _percentile(sorted, 0.99),
		"worst_1pct_avg": worst_sum / float(worst),
	}


func _percentile(sorted: Array[float], q: float) -> float:
	if sorted.is_empty():
		return 0.0
	var idx := clampi(int(floor(q * float(sorted.size()))),
		0, sorted.size() - 1)
	return sorted[idx]
