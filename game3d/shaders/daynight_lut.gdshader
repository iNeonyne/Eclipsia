shader_type canvas_item;
// Day/night grade LUT (analytic, no texture) — own code, Mobile safe.
// Put on a fullscreen ColorRect in a CanvasLayer above the 3D view
// (below UI). day_factor 1 noon / 0.5 dusk / 0 night. Optional colour
// band quantisation toward the 64-colour palette feel.

uniform float day_factor : hint_range(0.0, 1.0) = 1.0;
uniform float quantize_steps = 0.0; // 0 = off, e.g. 24 = banded
uniform sampler2D screen_tex : hint_screen_texture, repeat_disable, filter_nearest;

void fragment() {
	vec3 col = texture(screen_tex, SCREEN_UV).rgb;
	vec3 tint;
	float sat;
	float lift;
	if (day_factor > 0.5) {
		float k = (day_factor - 0.5) * 2.0;
		tint = mix(vec3(1.04, 0.90, 0.84), vec3(1.0), k); // dusk warm
		sat = mix(1.12, 1.0, k);
		lift = mix(0.02, 0.0, k);
	} else {
		float k = day_factor * 2.0;
		tint = mix(vec3(0.72, 0.78, 1.05), vec3(1.04, 0.90, 0.84), k); // night blue
		sat = mix(0.72, 1.12, k);
		lift = mix(0.10, 0.02, k);
	}
	col *= tint;
	float lum = dot(col, vec3(0.299, 0.587, 0.114));
	col = mix(vec3(lum), col, sat);
	col = col * (1.0 - lift) + lift * vec3(0.10, 0.12, 0.25);
	if (quantize_steps > 1.0) {
		col = floor(col * quantize_steps) / quantize_steps;
	}
	COLOR = vec4(col, 1.0);
}
