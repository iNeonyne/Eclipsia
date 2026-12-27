shader_type canvas_item;
// Eclipsia Q9: signature hue/contrast guard for shard/sprite flashes.
// Boosts contrast around mid-grey and flashes toward the WHITE crystal
// core without shifting hue (no purple/red can creep into Elyra's
// crystals through a flash). One texture sample. Lead applies it to
// shard sprites if wanted; CombatVfx palette checks live in GDScript.
render_mode blend_mix;

uniform float flash_amount : hint_range(0.0, 1.0) = 0.0;
uniform float contrast_boost : hint_range(1.0, 1.6) = 1.18;
uniform vec4 flash_color : source_color = vec4(1.0, 1.0, 1.0, 1.0);

void fragment() {
	vec4 tex = texture(TEXTURE, UV) * COLOR;
	vec3 rgb = clamp((tex.rgb - vec3(0.5)) * contrast_boost + vec3(0.5), 0.0, 1.0);
	rgb = mix(rgb, flash_color.rgb, flash_amount * tex.a);
	COLOR = vec4(rgb, tex.a);
}
