shader_type canvas_item;
// Briarford small-area ground (screenshot frame only). Continuous
// material fields, NOT iso diamond tiles: the old tile art carries a
// dark diamond edge, so any tiled field reads as a grid. Here grass /
// worn path / plaza apron / corruption soil are noise-wobbled fields
// with dithered ecotones, sampled on a 4px cluster grid for pixel feel.
// mode 0 = ground field, 1 = terrace flagstone top, 2 = terrace face.
render_mode blend_mix;

uniform float mode = 0.0;

varying vec2 wp;

void vertex() {
	wp = VERTEX;
}

float hash(vec2 p) {
	return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453);
}

float vnoise(vec2 p) {
	vec2 i = floor(p);
	vec2 f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), f.x),
		mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), f.x), f.y);
}

float fbm(vec2 p) {
	return vnoise(p) * 0.55 + vnoise(p * 2.13 + 7.0) * 0.30
		+ vnoise(p * 4.31 + 13.0) * 0.15;
}

float seg_dist(vec2 p, vec2 a, vec2 b) {
	vec2 ab = b - a;
	float u = clamp(dot(p - a, ab) / dot(ab, ab), 0.0, 1.0);
	return length(p - (a + ab * u));
}

// Worn path SW entrance -> terrace steps (mirrors briarford_small_area.gd).
float path_dist(vec2 p) {
	float d = seg_dist(p, vec2(90.0, 790.0), vec2(300.0, 645.0));
	d = min(d, seg_dist(p, vec2(300.0, 645.0), vec2(470.0, 548.0)));
	d = min(d, seg_dist(p, vec2(470.0, 548.0), vec2(580.0, 492.0)));
	d = min(d, seg_dist(p, vec2(580.0, 492.0), vec2(652.0, 448.0)));
	d = min(d, seg_dist(p, vec2(652.0, 448.0), vec2(702.0, 408.0)));
	return d;
}

float ellipse_d(vec2 p, vec2 c, vec2 r) {
	return length((p - c) / r);
}

void fragment() {
	// 4px pixel clusters: all field sampling on the quantized grid.
	vec2 q = floor(wp / 4.0) * 4.0;
	vec2 cell = floor(wp / 4.0);
	float speck = hash(cell);
	float patch = fbm(q * 0.006);
	float fine = fbm(q * 0.022 + 31.0);
	vec3 col;

	if (mode > 1.5) {
		// Terrace front face: earth/stone strata, root streaks, damp base.
		float band = fbm(vec2(q.x * 0.01, q.y * 0.055));
		col = mix(vec3(0.30, 0.22, 0.15), vec3(0.45, 0.36, 0.25), band);
		col = mix(col, vec3(0.52, 0.47, 0.40),
			step(0.72, vnoise(vec2(q.x * 0.045, q.y * 0.008))));
		float streak = vnoise(vec2(q.x * 0.09, q.y * 0.006));
		col *= 0.82 + 0.30 * streak;
		col = mix(col, vec3(0.20, 0.16, 0.11), smoothstep(392.0, 428.0, q.y) * 0.55);
		col = mix(col, vec3(0.24, 0.36, 0.18),
			step(0.86, speck) * smoothstep(400.0, 424.0, q.y));
	} else if (mode > 0.5) {
		// Terrace top: large irregular flagstones (cellular edges),
		// warm pale stone, moss only in cracks, worn bright centre.
		vec2 g = q / 74.0;
		vec2 ip = floor(g);
		float f1 = 8.0;
		float f2 = 8.0;
		float id = 0.0;
		for (int j = -1; j <= 1; j++) {
			for (int i = -1; i <= 1; i++) {
				vec2 c = ip + vec2(float(i), float(j));
				vec2 pt = c + vec2(hash(c), hash(c + 19.0));
				float d = length(pt - g);
				if (d < f1) { f2 = f1; f1 = d; id = hash(c + 7.0); }
				else if (d < f2) { f2 = d; }
			}
		}
		col = mix(vec3(0.72, 0.64, 0.50), vec3(0.84, 0.76, 0.60), id);
		col = mix(col, vec3(0.66, 0.58, 0.46), fine * 0.45);
		float crack = 1.0 - smoothstep(0.015, 0.075, f2 - f1);
		col = mix(col, vec3(0.34, 0.30, 0.22), crack * 0.85);
		col = mix(col, vec3(0.30, 0.44, 0.22), crack * step(0.55, fine) * 0.8);
		float wear = 1.0 - smoothstep(0.0, 300.0, length(q - vec2(750.0, 320.0)));
		col += vec3(0.07, 0.05, 0.02) * wear;
		col = mix(col, vec3(0.55, 0.48, 0.38), step(0.965, speck) * 0.7);
	} else {
		// --- grass field: layered greens, dry patches, blade speckle ---
		col = mix(vec3(0.16, 0.34, 0.15), vec3(0.27, 0.47, 0.20), patch);
		col = mix(col, vec3(0.40, 0.58, 0.24), smoothstep(0.58, 0.85, fine) * 0.7);
		col = mix(col, vec3(0.48, 0.52, 0.25),
			smoothstep(0.62, 0.9, fbm(q * 0.004 + 53.0)) * 0.55); // dry reclaim
		col = mix(col, vec3(0.12, 0.26, 0.13),
			smoothstep(0.35, 0.05, patch) * 0.6); // damp hollows
		if (speck > 0.90) col = mix(col, vec3(0.52, 0.70, 0.30), 0.65);
		if (speck < 0.06) col = mix(col, vec3(0.10, 0.22, 0.11), 0.6);
		// Bare earth under the west wall / tree line.
		float bare = ellipse_d(q, vec2(250.0, 330.0), vec2(230.0, 130.0));
		col = mix(col, mix(vec3(0.42, 0.33, 0.20), vec3(0.52, 0.42, 0.26), fine),
			(1.0 - smoothstep(0.55, 1.0, bare + (patch - 0.5) * 0.5)) * 0.75);
		// --- corruption soil SE: ash ring -> stained earth -> dark core ---
		float corr = ellipse_d(q, vec2(1170.0, 600.0), vec2(330.0, 215.0));
		corr += (fbm(q * 0.008 + 71.0) - 0.5) * 0.45;
		vec3 ash = mix(vec3(0.36, 0.32, 0.28), vec3(0.44, 0.38, 0.34), fine);
		vec3 stain = mix(vec3(0.23, 0.16, 0.20), vec3(0.34, 0.18, 0.38), fine);
		vec3 core = mix(vec3(0.13, 0.08, 0.16), vec3(0.24, 0.10, 0.32), patch);
		col = mix(col, ash, 1.0 - smoothstep(0.92, 1.12, corr));
		col = mix(col, stain, 1.0 - smoothstep(0.62, 0.92, corr));
		col = mix(col, core, 1.0 - smoothstep(0.30, 0.62, corr));
		if (corr < 0.8 && speck > 0.93) col = mix(col, vec3(0.55, 0.30, 0.85), 0.8);
		// --- plaza apron south of terrace steps ---
		float apron = ellipse_d(q, vec2(700.0, 450.0), vec2(210.0, 105.0));
		apron += (patch - 0.5) * 0.35;
		vec3 apron_col = mix(vec3(0.62, 0.52, 0.36), vec3(0.74, 0.63, 0.44), fine);
		col = mix(col, apron_col, (1.0 - smoothstep(0.6, 1.0, apron)) * 0.9);
		// --- worn path: breathing width, dithered grass fringe ---
		float d = path_dist(q) + (fbm(q * 0.012 + 91.0) - 0.5) * 44.0;
		float width = 54.0 + 20.0 * vnoise(q * 0.004 + 3.0);
		vec3 path_col = mix(vec3(0.58, 0.45, 0.29), vec3(0.72, 0.58, 0.38), fine);
		path_col = mix(path_col, vec3(0.80, 0.68, 0.47),
			1.0 - smoothstep(0.0, width * 0.55, d)); // pale worn centre
		if (speck > 0.94) path_col = mix(path_col, vec3(0.62, 0.60, 0.55), 0.8);
		if (speck < 0.05) path_col = mix(path_col, vec3(0.40, 0.31, 0.20), 0.7);
		float fringe = 1.0 - smoothstep(width, width + 30.0, d);
		// Checker dither in the fringe band only: organic, not a hard edge.
		float dither = step(fract((cell.x + cell.y) * 0.5), fringe);
		col = mix(col, path_col, max(step(d, width), dither * step(width, d)));
		col = mix(col, vec3(0.30, 0.44, 0.20),
			fringe * step(0.82, speck) * step(width - 6.0, d)); // grass reclaiming edge
		// NW bank shade + warm clearing value (macro planes, no flat field).
		col *= 0.88 + 0.12 * smoothstep(0.0, 520.0, q.y);
		float warm = 1.0 - smoothstep(0.0, 560.0, length(q - vec2(720.0, 360.0)));
		col += vec3(0.045, 0.03, 0.0) * warm;
	}
	COLOR = vec4(col, 1.0);
}
