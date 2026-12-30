// Eclipsia env shader common — own code, Mobile/Compatibility safe.
// No depth/normal screen buffers (Forward+ only), no textures required.
// Procedural value noise for cloud shadows / water / grass variation.

float env_hash(vec2 p) {
	p = fract(p * vec2(123.34, 456.21));
	p += dot(p, p + 45.32);
	return fract(p.x * p.y);
}

float env_noise(vec2 p) {
	vec2 i = floor(p);
	vec2 f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	float a = env_hash(i);
	float b = env_hash(i + vec2(1.0, 0.0));
	float c = env_hash(i + vec2(0.0, 1.0));
	float d = env_hash(i + vec2(1.0, 1.0));
	return mix(mix(a, b, f.x), mix(c, d, f.x), f.y);
}

float env_fbm(vec2 p) {
	float v = 0.0;
	float amp = 0.55;
	for (int i = 0; i < 3; i++) {
		v += amp * env_noise(p);
		p = p * 2.03 + vec2(17.3, 9.1);
		amp *= 0.5;
	}
	return v;
}

// Drifting cloud-shadow factor: 1 = full sun, lower = in cloud shade.
// World-space so it slides over ground/roofs/characters alike.
float env_cloud_factor(vec3 world_pos, float time, float scale, vec2 speed, float strength) {
	vec2 uv = world_pos.xz * scale + speed * time;
	float n = env_fbm(uv);
	float shade = smoothstep(0.52, 0.78, n);
	return 1.0 - shade * strength;
}

// Stepped time for pixel-art feel (animation quantised to N fps).
float env_step_time(float time, float fps) {
	return floor(time * fps) / fps;
}
