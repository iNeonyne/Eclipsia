// Candidate: apply to world CanvasLayer only. HUD/telegraph/portraits unshaded above.
// LUT 256x256, 16x16 tiles (blue = tile index). Lerp lut_a->lut_b by cycle t.
shader_type canvas_item;
uniform sampler2D lut_a : filter_linear, repeat_disable;
uniform sampler2D lut_b : filter_linear, repeat_disable;
uniform float blend : hint_range(0.0, 1.0) = 0.0;
vec3 apply_lut(sampler2D lut, vec3 c) {
    float b = clamp(c.b, 0.0, 0.999) * 15.0;
    float b0 = floor(b); float f = b - b0;
    vec2 tile0 = vec2(mod(b0, 16.0), floor(b0 / 16.0));
    vec2 tile1 = vec2(mod(b0 + 1.0, 16.0), floor((b0 + 1.0) / 16.0));
    vec2 rg = clamp(c.rg, 0.0, 0.999) * (15.0 / 256.0) + 0.5 / 256.0;
    vec3 c0 = texture(lut, (tile0 * 16.0) / 256.0 + rg).rgb;
    vec3 c1 = texture(lut, (tile1 * 16.0) / 256.0 + rg).rgb;
    return mix(c0, c1, f);
}
void fragment() {
    vec4 tex = texture(TEXTURE, UV);
    vec3 graded = mix(apply_lut(lut_a, tex.rgb), apply_lut(lut_b, tex.rgb), blend);
    COLOR = vec4(graded, tex.a);
}
