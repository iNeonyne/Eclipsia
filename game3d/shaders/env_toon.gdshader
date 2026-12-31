shader_type spatial;
// Eclipsia environment toon — own code, Mobile/Compatibility safe.
// Hard light bands, coloured (not black) shadow band, procedural cloud
// shadows in world space, vertex-colour + texture albedo, day/night tint
// driven by env_daynight.gd. No screen depth/normal buffers.

#include "env_lamp_field.gdshaderinc"

uniform vec4 albedo : source_color = vec4(1.0);
uniform sampler2D albedo_texture : source_color;
uniform bool use_vertex_color = true;
uniform int cuts : hint_range(2, 6) = 3;
uniform vec4 shadow_tint : source_color = vec4(0.45, 0.42, 0.62, 1.0);
uniform float shadow_floor : hint_range(0.0, 1.0) = 0.38;
uniform float cloud_strength : hint_range(0.0, 1.0) = 0.35;
uniform float cloud_scale = 0.045;
uniform vec2 cloud_speed = vec2(0.012, 0.004);
uniform vec4 day_tint : source_color = vec4(1.0);

varying vec3 world_pos;
varying vec4 vcolor;

void vertex() {
	world_pos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	vcolor = COLOR;
}

void fragment() {
	ALBEDO = albedo.rgb * texture(albedo_texture, UV).rgb;
	if (use_vertex_color) {
		ALBEDO *= vcolor.rgb;
	}
	ALBEDO *= day_tint.rgb;
	// Same lamp field as pool + sprite: rock/ground warm near a lamp.
	float warm = env_lamp_field(world_pos, TIME);
	ALBEDO = min(ALBEDO * mix(vec3(1.0), vec3(1.30, 1.02, 0.62), warm), vec3(0.98));
	ROUGHNESS = 1.0;
	SPECULAR = 0.0;
}

void light() {
	float ndl = dot(NORMAL, LIGHT) * 0.5 + 0.5;
	float cloud = 1.0;
	if (LIGHT_IS_DIRECTIONAL) {
		cloud = env_cloud_factor(world_pos, TIME, cloud_scale, cloud_speed, cloud_strength);
	}
	float amount = clamp(ndl * ATTENUATION * cloud, 0.0, 1.0);
	float stepped = floor(amount * float(cuts)) / float(cuts - 1);
	stepped = clamp(stepped, 0.0, 1.0);
	vec3 band = mix(shadow_tint.rgb * shadow_floor, vec3(1.0), stepped);
	DIFFUSE_LIGHT += ALBEDO * LIGHT_COLOR * band / PI;
}
