shader_type spatial;
// FAKE godray shaft — own code, Mobile/Compatibility safe.
// Additive quad, labelled fake (not volumetric, no shadow-map or
// depth sampling). UV.x across the shaft, UV.y along it (0 = source
// end, 1 = far end). Use crossed/trapezoid quads for a lamp cone,
// long slanted quads for sun shafts through trees/roofs. Streaks
// scroll in stepped time for the pixel feel. Modulate strength by
// time/weather in code (off at night for sun, on for lamps).
render_mode blend_add, depth_draw_never, cull_disabled, unshaded, fog_disabled;

#include "env_common.gdshaderinc"

uniform vec4 ray_color : source_color = vec4(1.0, 0.85, 0.55, 1.0);
uniform float strength : hint_range(0.0, 1.0) = 0.30;
uniform float streak_scale = 3.0; // streaks across the shaft
uniform float streak_speed = 0.05;
uniform float head_fade = 0.12; // fade in from source end
uniform float tail_power = 1.4; // fade out toward far end

varying vec3 world_pos;

void vertex() {
	world_pos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	// across: soft pixel edge, quantised so it does not look airbrushed
	float across = sin(UV.x * PI);
	across = floor(pow(across, 1.5) * 5.0) / 4.0;
	across = clamp(across, 0.0, 1.0);
	// along: bright at source, dying tail
	float along = smoothstep(0.0, head_fade, UV.y) * pow(1.0 - UV.y, tail_power);
	// drifting dust streaks, stepped
	float t = env_step_time(TIME, 6.0);
	float streak = env_noise(vec2(UV.x * streak_scale + world_pos.x * 0.15,
			UV.y * 1.5 - t * streak_speed));
	streak = 0.55 + 0.45 * smoothstep(0.35, 0.85, streak);
	ALBEDO = ray_color.rgb;
	ALPHA = across * along * streak * strength;
}
