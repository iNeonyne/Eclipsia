shader_type spatial;
// Fake lamp light pool — own code, Mobile/Compatibility safe.
// Additive ground disc (UV radial, 0 centre / 1 rim): quantised warm
// rings so it reads as pixel light, not a soft gradient blob. No real
// OmniLight, no screen/depth buffers. Place ~2cm above ground, or use
// render_priority above ground decals. night_strength driven by
// EnvDayNight.register_material() (0 day .. 1 night).
render_mode blend_add, depth_draw_never, cull_disabled, unshaded, fog_disabled;

#include "env_lamp_field.gdshaderinc"

uniform vec4 core_color : source_color = vec4(1.0, 0.74, 0.32, 1.0);
uniform vec4 edge_color : source_color = vec4(0.92, 0.42, 0.10, 1.0);
uniform float strength : hint_range(0.0, 2.0) = 0.38;
uniform int rings : hint_range(2, 8) = 4;

varying vec3 world_pos;

void vertex() {
	world_pos = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	float r = clamp(length(UV - vec2(0.5)) * 2.0, 0.0, 1.0);
	// quantised falloff: hard pixel rings, bright core
	float fall = pow(1.0 - r, 1.15);
	float stepped = ceil(fall * float(rings)) / float(rings); // outer ring stays visible
	stepped = clamp(stepped, 0.0, 1.0);
	// dithered rim so the outer ring breaks up instead of a clean circle
	float dith = env_hash(floor(world_pos.xz * 14.0));
	float rim = smoothstep(1.0, 0.82, r + (dith - 0.5) * 0.10);
	// Shared field (flicker + night fade + rings) so pool, rock and
	// sprite agree; UV shape is the fallback when no lamp data is set.
	float field = env_lamp_field(world_pos, TIME);
	// Field when lamp data exists; UV disc only as no-data fallback,
	// never both (double-count made target rings).
	float shape = (lamp_pos[0].w + lamp_pos[1].w + lamp_pos[2].w + lamp_pos[3].w) > 0.0 ? field * rim : stepped * rim * night_strength;
	vec3 col = mix(edge_color.rgb, core_color.rgb, stepped);
	ALBEDO = col;
	ALPHA = shape * strength;
}
