shader_type spatial;
// Wind grass for MultiMesh blades — own code, Mobile safe, 1 draw call
// per MultiMesh. Blade mesh: UV.y 0 at root, 1 at tip. Sway is stepped
// (pixel feel), phase from instance world position, root->tip gradient,
// cloud shadows match env_toon so grass dims with the ground.
render_mode cull_disabled;

#include "env_common.gdshaderinc"

uniform vec4 root_color : source_color = vec4(0.16, 0.32, 0.10, 1.0);
uniform vec4 tip_color : source_color = vec4(0.55, 0.72, 0.28, 1.0);
uniform float wind_strength = 0.14;
uniform vec2 wind_dir = vec2(1.0, 0.35);
uniform float cloud_strength : hint_range(0.0, 1.0) = 0.35;
uniform vec4 day_tint : source_color = vec4(1.0);

varying float height01;
varying vec3 world_pos;
varying float shade_var;

void vertex() {
	height01 = UV.y;
	vec3 origin = (MODEL_MATRIX * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
	float t = env_step_time(TIME, 8.0);
	float phase = origin.x * 0.55 + origin.z * 0.8;
	float gust = 0.6 + 0.4 * sin(t * 0.7 + origin.x * 0.08);
	float sway = sin(t * 2.2 + phase) * wind_strength * gust;
	float bend = height01 * height01;
	VERTEX.x += wind_dir.x * sway * bend;
	VERTEX.z += wind_dir.y * sway * bend;
	world_pos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	shade_var = env_hash(floor(origin.xz * 2.0));
}

void fragment() {
	vec3 col = mix(root_color.rgb, tip_color.rgb, height01);
	col *= 0.85 + shade_var * 0.3;
	float cloud = env_cloud_factor(world_pos, TIME, 0.045, vec2(0.012, 0.004), cloud_strength);
	ALBEDO = col * cloud * day_tint.rgb;
	ROUGHNESS = 1.0;
	SPECULAR = 0.0;
}
