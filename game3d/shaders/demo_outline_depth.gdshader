shader_type spatial;
// Fallback (Mobile/Compatibility, no normal texture): depth silhouette only.
render_mode unshaded, depth_test_disabled, depth_draw_never, cull_disabled;
uniform sampler2D screen_tex : hint_screen_texture, repeat_disable, filter_nearest;
uniform sampler2D depth_tex : hint_depth_texture, repeat_disable, filter_nearest;
uniform vec3 line_color : source_color = vec3(0.07, 0.05, 0.06);
void vertex() { POSITION = vec4(VERTEX.xy, 1.0, 1.0); }
float eye_depth(vec2 uv) { return (1.0 - textureLod(depth_tex, uv, 0.0).r) * 160.0; }
void fragment() {
	vec2 px = 1.0 / VIEWPORT_SIZE;
	vec3 col = texture(screen_tex, SCREEN_UV).rgb;
	float dc = eye_depth(SCREEN_UV);
	float dl = eye_depth(SCREEN_UV + vec2(-px.x, 0.0));
	float dr = eye_depth(SCREEN_UV + vec2(px.x, 0.0));
	float du = eye_depth(SCREEN_UV + vec2(0.0, -px.y));
	float dd = eye_depth(SCREEN_UV + vec2(0.0, px.y));
	float jump = max((dl + dr) * 0.5 - dc, (du + dd) * 0.5 - dc);
	col = mix(col, line_color, step(0.06, jump));
	ALBEDO = col;
}
