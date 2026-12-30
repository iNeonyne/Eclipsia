// Inverted-hull outline, warm brown (never black). REVERSED-winding variant for briar street GLBs (Python-exported, winding flipped): hull culls geometric front. Street only (load_glb reversed_winding=true);
// character/Elyra hull stays inverted_hull_outline.gdshader (cull_front).
shader_type spatial;
render_mode unshaded, cull_back, depth_draw_opaque;

uniform vec4 outline_color : source_color = vec4(0.31, 0.16, 0.075, 1.0); // #4F2913
uniform float outline_width = 0.015;

void vertex() {
	VERTEX += NORMAL * outline_width;
}

void fragment() {
	ALBEDO = outline_color.rgb;
}
