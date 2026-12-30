shader_type spatial;
// t3ssel8r-style own implementation: 3-band toon + hard cloud shadows.
render_mode diffuse_lambert, specular_disabled;
uniform vec4 albedo : source_color = vec4(1.0);
uniform sampler2D albedo_tex : source_color, filter_nearest, repeat_enable;
uniform float use_tex = 0.0;
uniform float cloud_strength = 0.32;
uniform vec2 cloud_offset = vec2(1.7, 0.6);
varying vec3 world_pos;
float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float vnoise(vec2 p) {
	vec2 i = floor(p); vec2 f = fract(p); f = f * f * (3.0 - 2.0 * f);
	return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x),
			mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y);
}
float cloud(vec2 p) {
	float n = vnoise(p * 0.16) * 0.65 + vnoise(p * 0.42 + 7.3) * 0.35;
	return smoothstep(0.54, 0.63, n);
}
void vertex() { world_pos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
void fragment() {
	vec4 c = albedo * COLOR;
	if (use_tex > 0.5) c *= texture(albedo_tex, UV);
	ALBEDO = c.rgb;
	ROUGHNESS = 1.0;
}
void light() {
	float ndl = clamp(dot(NORMAL, LIGHT), 0.0, 1.0);
	float band = ndl < 0.35 ? 0.45 : (ndl < 0.75 ? 0.75 : 1.0);
	float cl = 1.0 - cloud(world_pos.xz + cloud_offset) * cloud_strength;
	DIFFUSE_LIGHT += LIGHT_COLOR * band * ATTENUATION * cl;
}
