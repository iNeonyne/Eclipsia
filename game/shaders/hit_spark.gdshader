shader_type canvas_item;
// Eclipsia Q5/Q9: hard pixel hit spark. One quad, no texture sample.
// White crystal core -> element edge (uniforms set by CombatVfx).
// Red is never used here: red = danger/telegraph only (canon colour law).
// GL Compatibility safe: no derivatives, no loops, alpha hard-stepped
// (pixel look + cheap cutout area on tiled mobile GPUs).
render_mode blend_add, unshaded;

uniform vec4 core_color : source_color = vec4(1.0, 1.0, 1.0, 1.0);
uniform vec4 edge_color : source_color = vec4(1.0, 0.85, 0.45, 1.0);
uniform float alpha_steps : hint_range(2.0, 8.0) = 4.0;

void fragment() {
	// Diamond (manhattan) mask: shard/spark silhouette, not a soft dot.
	vec2 p = abs(UV - vec2(0.5)) * 2.0;
	float d = p.x + p.y;
	float mask = step(d, 1.0);
	// Cross-star arms on the axes so crit/heavy sparks read by shape too.
	float arm = step(max(p.x, p.y), 1.0) * step(min(p.x, p.y), 0.18);
	mask = max(mask, arm * 0.85);
	float core = step(d, 0.42);
	vec3 rgb = mix(edge_color.rgb, core_color.rgb, core);
	// Quantise particle-ramp alpha into pixel steps; peak stays brightest.
	float a = floor(COLOR.a * alpha_steps + 0.5) / alpha_steps;
	COLOR = vec4(rgb * COLOR.rgb, a * mask);
}
