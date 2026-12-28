// SpriteTerrain v9.0 — Godot 4 Living Water Shader (canvas_item)
shader_type canvas_item;

uniform float flow_speed : hint_range(0.0, 3.0) = 1.00;
uniform vec4 shallow_color : source_color = vec4(0.24, 0.81, 0.78, 1.0);
uniform vec4 deep_color : source_color = vec4(0.05, 0.24, 0.41, 1.0);
uniform vec4 glint_color : source_color = vec4(1.0, 0.91, 0.66, 1.0);

float wave_hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float wave_noise(vec2 p) {
  vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(wave_hash(i), wave_hash(i + vec2(1.0, 0.0)), f.x), mix(wave_hash(i + vec2(0.0, 1.0)), wave_hash(i + vec2(1.0, 1.0)), f.x), f.y);
}
void fragment() {
  float t = TIME * flow_speed;
  vec2 distort = vec2(sin(UV.y * 24.0 + t * 2.2), cos(UV.x * 20.0 - t * 1.7)) * 0.004;
  vec4 tex = texture(TEXTURE, fract(UV + vec2(t * 0.05, t * 0.025) + distort));
  float w1 = wave_noise(UV * vec2(18.0, 26.0) + vec2(t * 1.1, t * 0.5));
  float w2 = wave_noise(UV * vec2(15.0, 22.0) - vec2(t * 0.8, t * 0.6) + vec2(4.1, 1.9));
  float caustic = max(0.0, 1.0 - abs(w1 - w2) * 3.6 - 0.54);
  float glint = smoothstep(0.56, 0.66, w1 * w2);
  vec3 col = mix(deep_color.rgb, shallow_color.rgb, tex.g * 0.65 + 0.25) + vec3(0.58, 0.96, 0.88) * caustic * 0.55;
  COLOR = vec4(mix(col, glint_color.rgb, glint * 0.48), tex.a);
}