shader_type spatial;
// Eclipsia sprite tint — own code, Mobile/Compatibility safe.
// Pixel sprite on a Fixed-Y billboard quad (mesh/Sprite3D supplies
// the billboard; this shader supplies the light) lit by the SAME lamp field as the ground
// pool and env/rock (env_lamp_field.gdshaderinc): warm near a lamp, cool
// ambient away from it, readability floor so the sprite never goes muddy
// black at night. Engine fog stays ON (no fog_disabled) so sprites sit in
// the same fog as the diorama; extra height-fog band fades feet into low
// mist. Unshaded: billboard normals are meaningless, tint is the light.
render_mode blend_mix, depth_draw_opaque, cull_disabled, unshaded;

#include "env_lamp_field.gdshaderinc"

uniform sampler2D albedo_texture : source_color, filter_nearest;
uniform vec4 day_tint : source_color = vec4(1.0);
uniform vec4 cool_ambient : source_color = vec4(0.62, 0.68, 0.88, 1.0);
uniform float tint_floor : hint_range(0.0, 1.0) = 0.35;
uniform float warm_strength : hint_range(0.0, 2.0) = 0.85;
uniform float alpha_cutoff : hint_range(0.0, 1.0) = 0.5;
uniform vec4 mist_color : source_color = vec4(0.55, 0.60, 0.72, 1.0);
uniform float mist_height : hint_range(0.0, 4.0) = 0.55;
uniform float sprite_half_height : hint_range(0.0, 2.0) = 0.8;
uniform float mist_strength : hint_range(0.0, 1.0) = 0.35;

varying vec3 world_pos;
varying vec3 origin_pos;

void vertex() {
	world_pos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	origin_pos = MODEL_MATRIX[3].xyz;
}

void fragment() {
	vec4 tex = texture(albedo_texture, UV);
	if (tex.a < alpha_cutoff) {
		discard;
	}
	// Field sampled at sprite origin (feet), not per-pixel: whole sprite
	// warms/cools together, no gradient slicing through the character.
	float warm = env_lamp_field(origin_pos, TIME);
	vec3 ambient = mix(vec3(1.0), cool_ambient.rgb * 0.82, night_strength);
	// Hue shift toward warm, not gain: gain clipped hair to white.
	vec3 tint = ambient * mix(vec3(1.0), vec3(1.22, 0.96, 0.58) * warm_strength, warm);
	tint = min(tint, vec3(0.98));
	float lum = dot(tint, vec3(0.299, 0.587, 0.114));
	if (lum < tint_floor) {
		tint *= tint_floor / max(lum, 0.001);
	}
	vec3 col = tex.rgb * day_tint.rgb * tint;
	// Low mist: feet fade toward mist colour, head stays clear.
	float feet_y = origin_pos.y - sprite_half_height;
	float mist = smoothstep(mist_height, 0.0, world_pos.y - feet_y)
		* mist_strength * night_strength;
	col = mix(col, mist_color.rgb, mist * 0.6);
	ALBEDO = col;
	ALPHA = tex.a;
}
