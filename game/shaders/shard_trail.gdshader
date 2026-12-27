shader_type canvas_item;
// Eclipsia Q5/Q9: crystal shard trail ribbon (Line2D).
// Fade/taper come from the Line2D gradient + width curve in CombatVfx
// (guaranteed), this shader only quantises alpha into pixel steps and
// adds hard facet bands so the trail reads as crystal, not a smooth
// gradient ribbon. Core stays white; edge carries the element hue.
render_mode blend_add, unshaded;

uniform vec4 core_color : source_color = vec4(1.0, 1.0, 1.0, 1.0);
uniform vec4 edge_color : source_color = vec4(1.0, 0.85, 0.45, 1.0);
uniform float alpha_steps : hint_range(2.0, 8.0) = 5.0;
uniform float facet_bands : hint_range(2.0, 24.0) = 10.0;

void fragment() {
	// COLOR.a is the authored tail->head gradient; UV.x (0 tail, 1 head
	// on Line2D) is the reliable head factor (capture-verified: gradient
	// alpha alone left the head dull tan instead of white crystal).
	float head = clamp(max(COLOR.a, UV.x * 0.95), 0.0, 1.0);
	vec3 rgb = mix(edge_color.rgb, core_color.rgb, step(0.5, head));
	// Facet banding along the ribbon; UV.x runs along the line.
	float band = step(0.5, fract(UV.x * facet_bands));
	rgb = mix(rgb, edge_color.rgb, band * 0.35 * (1.0 - head));
	// Across-width edge (UV.y): outer facets drop to a darker element
	// tint so the white core keeps a readable silhouette on bright
	// marble instead of washing out as a smooth additive smear.
	float across = abs(UV.y - 0.5) * 2.0;
	rgb = mix(rgb, edge_color.rgb * 0.55, step(0.85, across) * 0.8);
	float a = floor(head * alpha_steps + 0.5) / alpha_steps;
	COLOR = vec4(rgb, a);
}
