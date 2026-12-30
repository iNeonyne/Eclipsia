// Inverted-hull outline, warm brown (never black). Applied as material next_pass
// on houses / trees / character only; ground and tiles get no outline.
shader_type spatial;
render_mode unshaded, cull_front, depth_draw_opaque;

uniform vec4 outline_color : source_color = vec4(0.31, 0.16, 0.075, 1.0); // #4F2913
uniform float outline_width = 0.015;

void vertex() {
	VERTEX += NORMAL * outline_width;
}

void fragment() {
	ALBEDO = outline_color.rgb;
}
