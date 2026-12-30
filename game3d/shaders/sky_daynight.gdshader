shader_type sky;
// Banded cel sky + sun/moon disc + stars — own code, Mobile safe.
// day_factor 1 = noon, 0.5 = dusk, 0 = night (env_daynight.gd drives).

uniform float day_factor : hint_range(0.0, 1.0) = 1.0;
uniform vec4 day_top : source_color = vec4(0.30, 0.55, 0.85, 1.0);
uniform vec4 day_horizon : source_color = vec4(0.85, 0.90, 0.88, 1.0);
uniform vec4 dusk_top : source_color = vec4(0.25, 0.22, 0.48, 1.0);
uniform vec4 dusk_horizon : source_color = vec4(0.85, 0.58, 0.45, 1.0);
uniform vec4 night_top : source_color = vec4(0.03, 0.05, 0.14, 1.0);
uniform vec4 night_horizon : source_color = vec4(0.12, 0.16, 0.30, 1.0);

float sky_hash(vec3 p) {
	return fract(sin(dot(p, vec3(12.9898, 78.233, 37.719))) * 43758.5453);
}

void sky() {
	float h = clamp(EYEDIR.y, -0.05, 1.0);
	float band = floor(pow(max(h, 0.0), 0.55) * 5.0) / 4.0;
	vec3 top;
	vec3 horizon;
	if (day_factor > 0.5) {
		float k = (day_factor - 0.5) * 2.0;
		top = mix(dusk_top.rgb, day_top.rgb, k);
		horizon = mix(dusk_horizon.rgb, day_horizon.rgb, k);
	} else {
		float k = day_factor * 2.0;
		top = mix(night_top.rgb, dusk_top.rgb, k);
		horizon = mix(night_horizon.rgb, dusk_horizon.rgb, k);
	}
	vec3 col = mix(horizon, top, clamp(band, 0.0, 1.0));
	// sun disc (LIGHT0 = directional sun) + warm glow at dusk
	float sun_dot = dot(EYEDIR, LIGHT0_DIRECTION);
	float disc = smoothstep(0.9993, 0.9997, sun_dot);
	float glow = pow(max(sun_dot, 0.0), 24.0) * (1.0 - abs(day_factor - 0.5) * 2.0);
	col += disc * vec3(1.0, 0.9, 0.7) * day_factor;
	col += glow * vec3(0.9, 0.45, 0.2) * 0.6;
	// stars fade in at night, quantised cells
	vec3 cell = floor(EYEDIR * 90.0);
	float star = step(0.998, sky_hash(cell)) * smoothstep(0.35, 0.05, day_factor);
	col += star * vec3(0.9, 0.93, 1.0) * smoothstep(0.02, 0.25, h);
	COLOR = col;
}
