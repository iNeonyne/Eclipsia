shader_type canvas_item;
// Eclipsia Q5/Q9: corruption pool. Purple/black WRONG GROWTH: irregular
// tendril edge, slow pulse, sparse eye-specks, residue core. Never white
// crystal, never red (red = danger only), never a clean halo/arc shape
// (that is how it stays distinct from Void and from Elyra's shards).
// UV is authored 0..1 across the pool disc by CombatVfx. No texture
// samples; 2-octave value noise from hash, hard alpha steps (pixel look).
render_mode blend_mix, unshaded;

uniform vec4 deep_color : source_color = vec4(0.10, 0.03, 0.22, 1.0);
uniform vec4 rim_color : source_color = vec4(0.48, 0.16, 0.85, 1.0);
uniform vec4 eye_color : source_color = vec4(0.78, 0.45, 1.0, 1.0);
uniform float seed : hint_range(0.0, 64.0) = 1.0;
uniform float pulse_amount : hint_range(0.0, 1.0) = 1.0;
// 0 = full corruption, 1 = cleansed (dull fragments, then gone).
uniform float cleanse : hint_range(0.0, 1.0) = 0.0;

float hash(vec2 p) {
	return fract(sin(dot(p, vec2(127.1, 311.7)) + seed * 17.0) * 43758.5453);
}

float vnoise(vec2 p) {
	vec2 i = floor(p);
	vec2 f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), f.x),
			mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), f.x), f.y);
}

void fragment() {
	vec2 p = UV * 2.0 - 1.0;
	float r = length(p);
	float ang = atan(p.y, p.x);
	// Irregular tendril boundary: angular lobes + noise, asymmetric.
	float lobes = 0.10 * sin(ang * 3.0 + seed) + 0.06 * sin(ang * 7.0 - seed * 2.0);
	float n = vnoise(p * 3.0 + seed) * 0.65 + vnoise(p * 7.0 - seed) * 0.35;
	float edge = 0.86 + lobes + (n - 0.5) * 0.22;
	// Slow breathing pulse; wraps via sin(TIME) so no precision growth.
	float pulse = 0.5 + 0.5 * sin(TIME * 1.6 + seed);
	edge += (pulse - 0.5) * 0.03 * pulse_amount;
	// Cleanse eats the pool from the rim inward, leaving dull fragments.
	float dissolve = cleanse * 1.15 + (n - 0.5) * 0.35;
	float inside = step(r + dissolve * 0.55, edge);
	float rim = step(edge - 0.14, r + dissolve * 0.55) * inside;
	// Sparse eye-specks: hashed cells, only deep inside the pool.
	vec2 cell = floor(p * 6.0 + seed);
	float eye = step(0.93, hash(cell)) * step(r, 0.55) * inside;
	eye *= step(0.55, pulse) * pulse_amount;
	vec3 rgb = mix(deep_color.rgb, rim_color.rgb, rim * (0.65 + 0.35 * pulse));
	rgb = mix(rgb, eye_color.rgb, eye);
	// Cleansed remainder goes dull grey-violet: fragments, not sparkle.
	rgb = mix(rgb, vec3(0.32, 0.28, 0.38), cleanse * 0.8);
	float a = inside * mix(0.88, 0.55, cleanse);
	// Dark separation halo just outside the tendril edge: keeps the
	// pool boundary readable on bright marble and dark battlefield
	// alike (contrast anchor, still inside the authored disc radius).
	float rr = r + dissolve * 0.55;
	float halo = step(edge, rr) * step(rr, edge + 0.07) * (1.0 - cleanse);
	rgb = mix(rgb, deep_color.rgb * 0.5, halo);
	a = mix(a, 0.55, halo);
	COLOR = vec4(rgb, a);
}
