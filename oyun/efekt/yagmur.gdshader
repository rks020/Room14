shader_type spatial;
// Yagmur cizgisi: benzetim yok, her damlanin yeri zamandan hesaplanir. Bakanin cevresindeki hucrede doner, bolge disina (ic mekana) tasmaz.
render_mode unshaded, cull_disabled, depth_draw_never, skip_vertex_transform, shadows_disabled;
uniform vec3 alt; uniform vec3 ust; uniform vec3 hucre = vec3(9.0); uniform vec3 ruzgar = vec3(1.1, 0.0, 0.3);
uniform float poz = 0.030; uniform float en = 0.0013; uniform float guc = 1.0; uniform vec3 ortam : source_color = vec3(0.30, 0.36, 0.45);
uniform int isikN = 0; uniform vec4 isik[6]; uniform vec4 renk[6];
varying float sol; varying vec3 rk;
void vertex() {
	vec3 toh = INSTANCE_CUSTOM.xyz; float r = INSTANCE_CUSTOM.w; float hiz = mix(7.5, 10.5, r);
	vec3 v = vec3(ruzgar.x * mix(0.75, 1.25, toh.y), -hiz, ruzgar.z * mix(0.75, 1.25, toh.x));
	mat4 ters = inverse(MODEL_MATRIX); vec3 kam = (ters * vec4(CAMERA_POSITION_WORLD, 1.0)).xyz;
	vec3 o = clamp(kam, alt + min(hucre, ust - alt) * 0.5, ust - min(hucre, ust - alt) * 0.5);
	vec3 p = o + mod(toh * hucre + v * TIME - o, hucre) - hucre * 0.5;
	bool dis = any(lessThan(p, alt)) || any(greaterThan(p, ust));
	vec3 q = p - v * poz * mix(0.7, 1.2, toh.z);
	vec3 A = (VIEW_MATRIX * MODEL_MATRIX * vec4(p, 1.0)).xyz, B = (VIEW_MATRIX * MODEL_MATRIX * vec4(q, 1.0)).xyz;
	vec3 M = mix(A, B, UV.y); float d = max(0.05, -M.z);
	float piksel = 2.0 * d / (PROJECTION_MATRIX[1][1] * VIEWPORT_SIZE.y);
	float bulanik = 0.0075 * smoothstep(2.0, 0.5, d);                 // yakin damla odak disi: genis ve soluk
	float g = max(en + bulanik, piksel * 2.0);
	vec3 yan = normalize(cross(B - A, M)); VERTEX = M + yan * (UV.x - 0.5) * g * 2.0; NORMAL = vec3(0.0, 0.0, 1.0);
	sol = clamp(en / g * 2.0, 0.0, 0.75) * mix(0.45, 1.0, smoothstep(0.8, 3.2, d)) * smoothstep(0.45, 1.1, d) * smoothstep(hucre.z * 0.75, hucre.z * 0.4, d) * (dis ? 0.0 : 1.0);
	vec3 c = ortam; vec3 bak = normalize(p - kam);
	for (int i = 0; i < isikN; i++) { vec3 u = isik[i].xyz - p; float m2 = dot(u, u); float arka = pow(max(0.0, dot(bak, normalize(u))), 6.0); c += renk[i].rgb * renk[i].a * (0.35 + 2.4 * arka) / (1.0 + m2 * isik[i].w); }
	rk = c; if (dis) VERTEX = vec3(0.0, 0.0, 10.0);
}
void fragment() {
	float x = 1.0 - abs(UV.x * 2.0 - 1.0); float boy = smoothstep(0.0, 0.12, UV.y) * smoothstep(1.0, 0.35, UV.y);
	ALBEDO = rk; ALPHA = clamp(sol * x * boy * guc, 0.0, 0.85);
}
