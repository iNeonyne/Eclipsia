shader_type spatial;
// Fake lamp halo — own code, Mobile/Compatibility safe.
// Additive sphere shell around the lamp head: brightness follows
// dot(NORMAL, VIEW) so it is hot at the centre and dies at the rim,
// quantised into pixel bands. No billboard, no bloom pass needed
// (Mobile has none by default), no screen buffers.
// night_strength driven by EnvDayNight.register_material().
render_mode blend_add, depth_draw_never, cull_disabled, unshaded, fog_disabled;

#include "env_common.gdshaderinc"

uniform vec4 glow_color : source_color = vec4(1.0, 0.60, 0.18, 1.0);
uniform vec4 core_color : source_color = vec4(1.0, 0.84, 0.45, 1.0);
uniform float strength : hint_range(0.0, 2.0) = 0.7;
uniform float night_strength : hint_range(0.0, 1.0) = 1.0;
uniform int bands : hint_range(2, 8) = 6;
uniform float flicker : hint_range(0.0, 0.3) = 0.08;

varying vec3 world_pos;

void vertex() {
	world_pos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	float facing = clamp(dot(normalize(NORMAL), normalize(VIEW)), 0.0, 1.0);
	float glow = pow(facing, 1.5);
	float stepped = ceil(glow * float(bands)) / float(bands);
	stepped = clamp(stepped, 0.0, 1.0);
	float t = env_step_time(TIME, 8.0);
	float phase = env_hash(floor(world_pos.xz)) * 40.0;
	float fl = 1.0 - flicker + flicker * sin(t * 7.0 + phase);
	ALBEDO = mix(glow_color.rgb, core_color.rgb, stepped);
	ALPHA = stepped * strength * night_strength * fl;
}
