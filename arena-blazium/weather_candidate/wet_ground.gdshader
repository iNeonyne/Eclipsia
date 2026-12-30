shader_type canvas_item;
// Wet ground/roof: darken + fake specular streaks under static lights.
// No extra PointLight2D: specular mask is authored (puddle/roof planes),
// strength driven by WeatherSystem.wet_uniforms(). Candidate, device NOT RUN.
uniform float wet_darkening : hint_range(0.0, 0.5) = 0.0;
uniform float specular_strength : hint_range(0.0, 1.0) = 0.0;
uniform vec4 spec_tint : source_color = vec4(0.78, 0.80, 0.72, 1.0); // warm-grey, Cainos tier
uniform sampler2D specular_mask : filter_nearest; // white = puddle/roof plane

void fragment() {
	vec4 col = texture(TEXTURE, UV);
	float mask = texture(specular_mask, UV).r;
	// Wet surfaces darken and saturate slightly; keep hue (Cainos olive/warm).
	vec3 wet = col.rgb * (1.0 - wet_darkening);
	float lum = dot(wet, vec3(0.299, 0.587, 0.114));
	wet = mix(vec3(lum), wet, 1.12);
	// Streak specular: vertical smear of mask, only where mask authored.
	float streak = mask * specular_strength;
	wet += spec_tint.rgb * streak * 0.35;
	COLOR = vec4(wet, col.a);
}
