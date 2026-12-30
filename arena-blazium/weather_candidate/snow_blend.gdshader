shader_type canvas_item;
// Snow cover blend: ground autotile crossfade + roof-cap overlay.
// Snow colour is warm off-white in Cainos value tier, never pure white/blue.
uniform float ground_cover : hint_range(0.0, 1.0) = 0.0;
uniform float roof_cap : hint_range(0.0, 1.0) = 0.0;
uniform sampler2D snow_variant : filter_nearest; // same layout, snow autotile
uniform sampler2D cap_mask : filter_nearest; // white = roof top planes/ledges
uniform vec4 snow_tint : source_color = vec4(0.91, 0.89, 0.84, 1.0);

void fragment() {
	vec4 col = texture(TEXTURE, UV);
	vec4 snow = texture(snow_variant, UV);
	vec3 mixed = mix(col.rgb, snow.rgb * snow_tint.rgb, ground_cover);
	float cap = texture(cap_mask, UV).r * roof_cap;
	// Caps keep shingle shading: blend toward tint, don't flatten to white.
	mixed = mix(mixed, snow_tint.rgb * (0.82 + 0.18 * dot(col.rgb, vec3(0.333))), cap * 0.85);
	COLOR = vec4(mixed, col.a);
}
