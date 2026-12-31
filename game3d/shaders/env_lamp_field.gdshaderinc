// Eclipsia shared lamp field — own code, Mobile/Compatibility safe.
// ONE field drives ground pool, env/rock warm-up and sprite tint, so a
// character standing in a pool is lit by the same data that drew the pool
// (Sunset research: pane+pool one cue, sprite tint same field, floor 0.35).
// No real OmniLights, no screen/depth buffers. Lamp data is pushed by
// EnvDayNight.set_lamps() / register_material(): xyz = lamp head world
// position, w = pool radius in metres. Unused slots have w <= 0.
#include "env_common.gdshaderinc"

uniform vec4 lamp_pos[4];
uniform vec4 lamp_color : source_color = vec4(1.0, 0.72, 0.34, 1.0);
uniform float night_strength : hint_range(0.0, 1.0) = 1.0;
uniform float lamp_height : hint_range(0.5, 6.0) = 3.0;
uniform float lamp_flicker : hint_range(0.0, 0.3) = 0.06;

// Warm factor 0..1 at a world point: quantised rings (pixel light, not a
// soft blob), height falloff so tall props catch less than the ground,
// stepped flicker with per-lamp phase. Max over lamps, never summed past 1.
float env_lamp_field(vec3 world_pos, float time) {
	float best = 0.0;
	float t = env_step_time(time, 8.0);
	for (int i = 0; i < 4; i++) {
		vec4 lamp = lamp_pos[i];
		if (lamp.w <= 0.0) {
			continue;
		}
		float d = length(world_pos.xz - lamp.xz) / lamp.w;
		float fall = clamp(1.0 - d, 0.0, 1.0);
		fall = pow(fall, 1.35);
		float rings = mix(fall, floor(fall * 4.0 + 0.5) / 4.0, 0.55);
		float base_y = lamp.y - lamp_height;
		float height = clamp(1.15 - max(world_pos.y - base_y, 0.0) / lamp_height * 0.55, 0.45, 1.0);
		float phase = env_hash(floor(lamp.xz)) * 40.0;
		float fl = 1.0 - lamp_flicker + lamp_flicker * sin(t * 7.0 + phase);
		best = max(best, rings * height * fl);
	}
	return clamp(best, 0.0, 1.0) * night_strength;
}
