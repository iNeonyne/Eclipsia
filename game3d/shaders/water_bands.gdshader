shader_type spatial;
// Pixel water bands + shore foam v2 — own code, Mobile safe.
// No depth buffer: shore factor from UV (disc/plane UV, 0 centre,
// 1 edge) or vertex colour R (painted shore distance for rivers).
// v2 foam: noise-eroded main foam edge, lapping foam lines that
// travel toward shore and break into lace, foam speckles, bright
// shallow rim, alpha fade at the very edge into the bank. Bands
// quantised, ripple/lap stepped for the pixel feel.
render_mode blend_mix, depth_prepass_alpha, cull_disabled;

#include "env_common.gdshaderinc"

uniform vec4 shallow_color : source_color = vec4(0.35, 0.75, 0.72, 0.92);
uniform vec4 deep_color : source_color = vec4(0.08, 0.32, 0.52, 0.96);
uniform vec4 foam_color : source_color = vec4(0.95, 0.98, 0.97, 1.0);
uniform float shore_from_uv = 1.0; // 1: UV radial, 0: vertex colour R
uniform float foam_strength : hint_range(0.0, 1.5) = 1.0;
uniform float lap_speed = 0.22; // lapping lines per second toward shore
uniform vec4 day_tint : source_color = vec4(1.0);

varying vec3 world_pos;
varying float shore;

void vertex() {
	world_pos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	float radial = clamp(length(UV - vec2(0.5)) * 2.0, 0.0, 1.0);
	shore = mix(COLOR.r, radial, shore_from_uv);
}

void fragment() {
	float t = env_step_time(TIME, 6.0);
	float ripple = env_noise(world_pos.xz * 1.6 + vec2(t * 0.35, t * 0.2));
	float lace = env_noise(world_pos.xz * 3.4 + vec2(t * 0.12, -t * 0.09));
	float depth01 = clamp(1.0 - shore + ripple * 0.25, 0.0, 1.0);
	float band = floor(depth01 * 4.0) / 3.0;
	vec3 col = mix(shallow_color.rgb, deep_color.rgb, clamp(band, 0.0, 1.0));
	// bright shallow rim just inside the foam
	float rim = smoothstep(0.78, 0.92, shore) * (1.0 - smoothstep(0.90, 0.99, shore));
	col = mix(col, shallow_color.rgb * 1.25, rim * 0.35);
	// main foam edge, eroded by lace noise so it is not a clean ring
	float edge = shore + (lace - 0.5) * 0.12 + ripple * 0.04;
	float foam_main = smoothstep(0.94, 0.985, edge);
	// lapping lines: travel outward to shore, fade as they arrive,
	// broken into lace by noise threshold
	float lap_phase = fract(shore * 2.6 - t * lap_speed);
	float lap_line = smoothstep(0.0, 0.05, lap_phase) * (1.0 - smoothstep(0.05, 0.16, lap_phase));
	float lap_mask = smoothstep(0.35, 0.65, shore) * (1.0 - foam_main);
	float lap_break = step(0.38, lace + ripple * 0.25);
	float foam_lap = lap_line * lap_mask * lap_break * 0.65;
	// foam speckles scattered in the shallows
	float speck = step(0.86, env_noise(world_pos.xz * 7.0 + vec2(0.0, t * 0.4)))
			* smoothstep(0.55, 0.85, shore);
	float foam = clamp(foam_main + foam_lap + speck * 0.5, 0.0, 1.0) * foam_strength;
	col = mix(col, foam_color.rgb, clamp(foam, 0.0, 1.0));
	// sparkle glints, stepped (kept off the foam)
	float glint = step(0.93, env_noise(world_pos.xz * 6.0 + vec2(t * 1.3, 0.0)));
	col += glint * 0.25 * (1.0 - foam);
	ALBEDO = col * day_tint.rgb;
	// fade the last sliver into the bank instead of a hard disc edge
	float edge_fade = 1.0 - smoothstep(0.985, 1.0, shore) * 0.55;
	ALPHA = mix(shallow_color.a, deep_color.a, band) * edge_fade;
	ROUGHNESS = 0.25;
	SPECULAR = 0.4;
}
