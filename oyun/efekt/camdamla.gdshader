shader_type spatial;
// Camin dis yuzunde duran ve akan damlalar
render_mode cull_disabled, depth_draw_never, shadows_disabled;
varying vec3 dp; varying vec3 dn;
float kar(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
void vertex() { dp = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; dn = abs((MODEL_MATRIX * vec4(NORMAL, 0.0)).xyz); }
vec3 duran(vec2 p) { vec2 h = floor(p), f = fract(p) - 0.5; float k = kar(h); vec2 o = (vec2(kar(h + 3.0), kar(h + 7.0)) - 0.5) * 0.5; vec2 u = f - o; float r = mix(0.08, 0.26, k * k); float a = smoothstep(r, r * 0.75, length(u)) * step(0.45, kar(h + 11.0)) * (0.6 + 0.4 * sin(TIME * 0.2 + k * 40.0)); return vec3(u / r, a); }
vec3 akan(vec2 p) { vec2 q = vec2(p.x * 9.0, p.y * 1.3); float s = floor(q.x); float k = kar(vec2(s, 5.0)); q.y += TIME * mix(0.12, 0.42, k) + k * 13.0 + sin(TIME * 0.7 + k * 20.0) * 0.12; float h = floor(q.y); vec2 f = vec2(fract(q.x) - 0.5, fract(q.y)); float v = step(0.5, kar(vec2(s, h))); f.x += sin(p.y * 14.0 + k * 9.0) * 0.12; vec2 u = vec2(f.x / 0.20, (f.y - 0.18) / 0.035); float bas = smoothstep(1.0, 0.7, length(u)); float iz = smoothstep(0.12, 0.03, abs(f.x)) * smoothstep(0.18, 0.24, f.y) * smoothstep(0.95, 0.3, f.y) * 0.35; return vec3(u * 0.8, max(bas, iz) * v); }
void fragment() {
	vec2 p = dn.x > dn.z ? dp.zy : dp.xy; vec3 a = duran(p * 34.0), b = duran(p * 17.0 + 4.0), c = akan(p); vec3 m = a.z > c.z ? a : c; m = b.z > m.z ? b : m;
	NORMAL = normalize(NORMAL + vec3(m.xy, 0.0) * 0.55 * step(0.01, m.z)); ALBEDO = vec3(0.10, 0.12, 0.15) + 0.10 * clamp(-m.y, 0.0, 1.0); ROUGHNESS = 0.05; SPECULAR = 0.9; ALPHA = m.z * 0.42;
}
