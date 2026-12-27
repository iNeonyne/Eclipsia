shader_type canvas_item;
// Eclipsia Q5/Q9: enemy danger telegraph disc. RED LIVES HERE ONLY
// (plus Elyra's eyes/gems in sprite art). Drawn radius = strike radius:
// CombatVfx builds the polygon at the true radius and this shader's rim
// sits at UV radius 1.0, so the shape cannot drift from the hit area.
// Contrast law: a near-black maroon outline band inside the bright rim
// keeps the boundary readable on white marble AND dark battlefield;
// fill is alpha-capped so up to 3 overlaps never hide the safe lane.
// Shape/pattern encode state beyond colour: dotted boundary while
// charging, solid wide rim + shrinking inner disc as impact nears.
render_mode blend_mix, unshaded;

uniform vec4 fill_color : source_color = vec4(0.85, 0.10, 0.20, 1.0);
uniform vec4 rim_color : source_color = vec4(1.0, 0.30, 0.32, 1.0);
uniform vec4 outline_color : source_color = vec4(0.16, 0.01, 0.03, 1.0);
// 0 = windup start, 1 = strike tick. Driven by combat, never by TIME.
uniform float progress : hint_range(0.0, 1.0) = 0.0;
uniform float pulse_amount : hint_range(0.0, 1.0) = 1.0;

void fragment() {
	vec2 p = UV * 2.0 - 1.0;
	float r = length(p);
	float ang = atan(p.y, p.x);
	float inside = step(r, 1.0);
	// Diagonal hatch (colourblind-safe pattern), alpha-capped so the
	// floor and safe lane stay visible under up to 3 overlaps.
	float hatch = step(0.5, fract((p.x + p.y) * 6.0)) * 0.12;
	// Shrinking inner disc = time-to-impact class, with its own dark
	// edge ring so the shrinking boundary reads on bright floors too.
	float inner_r = mix(0.92, 0.12, progress);
	float inner = step(r, inner_r);
	float inner_edge = step(inner_r - 0.035, r) * inner;
	// Boundary: dotted while charging, solid + wider when imminent
	// (lock snap at progress >= 0.8: rim grows inward, never outward,
	// so drawn shape still equals strike shape).
	float lock = step(0.8, progress);
	float dashes = step(0.45, fract(ang * 4.7746)); // ~30 dashes
	float rim_inner = mix(0.93, 0.88, lock);
	float rim = step(rim_inner, r) * inside;
	rim *= mix(dashes, 1.0, lock);
	// Dark outline band just inside the rim, always solid: this is the
	// contrast anchor on light marble where bright red alone washes out.
	float outline = step(rim_inner - 0.045, r) * step(r, rim_inner) * inside;
	float pulse = 0.5 + 0.5 * sin(TIME * 10.0);
	float rim_a = mix(0.85, 1.0, pulse * pulse_amount * progress);
	vec3 rgb = fill_color.rgb;
	float a = inside * (0.22 + 0.22 * progress + hatch + inner * 0.20);
	rgb = mix(rgb, outline_color.rgb, max(outline, inner_edge * 0.85));
	a = mix(a, 0.92, max(outline, inner_edge * 0.85));
	rgb = mix(rgb, rim_color.rgb, rim);
	a = mix(a, rim_a, rim);
	COLOR = vec4(rgb, a);
}
