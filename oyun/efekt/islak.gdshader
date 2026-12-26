shader_type spatial;
// Islak zemin: koyulasan yuzey ustunde ince su, cukurlarda birikinti. Damla halkalari birikintiyi kirpar.
render_mode depth_draw_never, shadows_disabled, blend_mix;
uniform float birikinti = 0.5; uniform sampler2D gur : repeat_enable, filter_linear_mipmap;
varying vec3 dp;
float kar(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
vec2 halka(vec2 p, float t) { vec2 h = floor(p), f = fract(p) - 0.5; float k = kar(h); float z = t * 1.4 + k * 9.0; float n = floor(z); vec2 o = (vec2(kar(h + n), kar(h - n)) - 0.5) * 0.5; vec2 u = f - o; float r = length(u), a = fract(z); return r < 0.001 ? vec2(0.0) : u / r * sin((r - a * 0.4) * 62.0) * smoothstep(0.09, 0.0, abs(r - a * 0.4)) * (1.0 - a); }
void vertex() { dp = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
void fragment() {
	float n = texture(gur, dp.xz * 0.11).r * 0.65 + texture(gur, dp.xz * 0.37 + 0.3).r * 0.35;
	float su = smoothstep(1.0 - birikinti - 0.06, 1.0 - birikinti + 0.05, n);
	vec2 h = (halka(dp.xz * 5.0, TIME) + halka(dp.xz * 3.3 + 7.7, TIME * 0.83)) * su;
	vec3 N = normalize(vec3(h.x * 0.30, 1.0, h.y * 0.30)); NORMAL = normalize((VIEW_MATRIX * vec4(N, 0.0)).xyz);
	ALBEDO = vec3(0.012, 0.014, 0.017); ROUGHNESS = mix(0.32, 0.035, su); SPECULAR = 0.6; METALLIC = 0.0; ALPHA = mix(0.30, 0.80, su);
}
