shader_type spatial;
// Yagmurun yere carpmasi: yayilan halka (yatik) ve kucuk tac (dik). Benzetim yok.
render_mode unshaded, cull_disabled, depth_draw_never, skip_vertex_transform, shadows_disabled;
uniform vec3 alt; uniform vec3 ust; uniform vec3 hucre = vec3(9.0); uniform float guc = 1.0; uniform vec3 ortam : source_color = vec3(0.30, 0.36, 0.45);
uniform int isikN = 0; uniform vec4 isik[6]; uniform vec4 renk[6];
varying float yas; varying float tur; varying vec3 rk; varying float sol;
float kar(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
void vertex() {
	vec4 c = INSTANCE_CUSTOM; tur = step(0.62, c.z); float sure = mix(tur > 0.5 ? 0.16 : 0.38, tur > 0.5 ? 0.24 : 0.62, c.w); float z = TIME / sure + c.w * 17.0; float n = mod(floor(z), 997.0); yas = fract(z);
	vec3 kam = (inverse(MODEL_MATRIX) * vec4(CAMERA_POSITION_WORLD, 1.0)).xyz; vec2 ha = min(hucre.xz, ust.xz - alt.xz); vec2 o = clamp(kam.xz, alt.xz + ha * 0.5, ust.xz - ha * 0.5);
	vec2 h = vec2(kar(c.xy + n * 0.013), kar(c.yx + n * 0.017 + 3.1)); vec2 y = o + mod(h * ha - o, ha) - ha * 0.5; vec3 p = vec3(y.x, alt.y + 0.006, y.y);
	vec4 m = VIEW_MATRIX * MODEL_MATRIX * vec4(p, 1.0); vec2 k = UV - 0.5; float d = max(0.05, -m.z);
	if (tur < 0.5) { float b = mix(0.015, 0.13, sqrt(yas)) * mix(0.35, 1.15, c.x * c.y); VERTEX = m.xyz + mat3(VIEW_MATRIX) * mat3(MODEL_MATRIX) * vec3(k.x * b, 0.0, k.y * b); }
	else { float b = 0.055 * mix(0.7, 1.3, c.x); vec3 yk = mat3(VIEW_MATRIX) * vec3(0.0, 1.0, 0.0); VERTEX = m.xyz + vec3(1.0, 0.0, 0.0) * k.x * b + yk * (1.0 - UV.y) * b; }
	NORMAL = vec3(0.0, 0.0, 1.0); sol = smoothstep(hucre.z * 0.55, hucre.z * 0.25, d);
	rk = ortam; for (int i = 0; i < isikN; i++) { vec3 u = isik[i].xyz - p; rk += renk[i].rgb * renk[i].a * 0.7 / (1.0 + dot(u, u) * isik[i].w); }
}
void fragment() {
	float a; if (tur < 0.5) { float r = length(UV - 0.5) * 2.0; a = (smoothstep(0.80, 0.92, r) * smoothstep(1.0, 0.93, r) + 0.45 * smoothstep(0.44, 0.54, r) * smoothstep(0.64, 0.55, r)) * (1.0 - yas) * (1.0 - yas) * 0.75; }
	else { vec2 u = vec2(UV.x - 0.5, 1.0 - UV.y); float t = yas; a = 0.0; for (int i = 0; i < 5; i++) { float f = float(i) - 2.0; vec2 q = vec2(f * 0.20 * t, (1.0 - abs(f) * 0.14) * 3.4 * t * (1.0 - t) * 0.8 + 0.06); a += smoothstep(0.07, 0.02, length((u - q) * vec2(1.0, 0.8))); } a *= (1.0 - t) * 0.8; }
	ALBEDO = rk; ALPHA = clamp(a * sol * guc, 0.0, 0.8);
}
