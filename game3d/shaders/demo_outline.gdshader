shader_type spatial;
// Forward+ only: depth silhouette + normal crease + convex highlight, 1px @640.
render_mode unshaded, depth_test_disabled, depth_draw_never, cull_disabled;
uniform sampler2D screen_tex : hint_screen_texture, repeat_disable, filter_nearest;
uniform sampler2D depth_tex : hint_depth_texture, repeat_disable, filter_nearest;
uniform sampler2D normal_tex : hint_normal_roughness_texture, repeat_disable, filter_nearest;
uniform vec3 line_color : source_color = vec3(0.07, 0.05, 0.06);
uniform vec3 hi_color : source_color = vec3(1.0, 0.96, 0.88);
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
	float silhouette = step(0.06, jump);
	vec3 nc = textureLod(normal_tex, SCREEN_UV, 0.0).xyz * 2.0 - 1.0;
	vec3 nr = textureLod(normal_tex, SCREEN_UV + vec2(px.x, 0.0), 0.0).xyz * 2.0 - 1.0;
	vec3 nd = textureLod(normal_tex, SCREEN_UV + vec2(0.0, px.y), 0.0).xyz * 2.0 - 1.0;
	float ndiff = max(1.0 - dot(normalize(nc), normalize(nr)),
			1.0 - dot(normalize(nc), normalize(nd)));
	float same = 1.0 - step(0.12, abs(dr - dl) + abs(dd - du));
	float crease = step(0.35, ndiff) * same * (1.0 - silhouette);
	float convex = crease * step(0.45, nc.y);
	col = mix(col, line_color, max(silhouette, crease * (1.0 - convex)));
	col = mix(col, hi_color, convex * 0.55);
	ALBEDO = col;
}
