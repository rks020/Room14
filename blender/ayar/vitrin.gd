extends SceneTree
# nesne vitrini: oyundaki malzeme tanimlarini (src/seviye.cpp, src/odalar.inc) okuyup modelleri ayni isikta cizer
# godot --path oyun -s ../blender/ayar/vitrin.gd -- <cikti> <boy> [aci=30] [parlak=1] mob/x esya/y silah/z ...
var M := {}; var K := {}; var tekSh: Shader; var ciftSh: Shader; var gm := {}
const PUR := {"Plastic010": .40, "Plastic006": .30, "Paper004": .57, "Cardboard004": .62, "Fabric030": .68, "Metal009": .42}
func sayi(s: String) -> float: return s.strip_edges().trim_suffix("f").to_float()
func renk(s: String) -> Color:
	var p := s.split(","); return Color(sayi(p[0]), sayi(p[1]), sayi(p[2]), sayi(p[3]) if p.size() > 3 else 1.0)
func oku() -> void:
	var kok := ProjectSettings.globalize_path("res://").path_join("../src/")
	var t := FileAccess.get_file_as_string(kok + "seviye.cpp") + FileAccess.get_file_as_string(kok + "odalar.inc")
	var r := RegEx.new(); r.compile("malzeme\\(\"([a-z_0-9]+)\",(nullptr|\"[^\"]*\"),([\\d.f]+),[^;]*?Color\\(([^)]*)\\)(?::Color\\(([^)]*)\\))?,([\\d.f]+),([\\d.f]+),")
	for m in r.search_all(t):
		var a := m.get_string(1)
		if M.has(a): continue # tema uyarlamalari sonra gelir: ilk tanim gecerli
		var x := StandardMaterial3D.new(); x.albedo_color = renk(m.get_string(5) if m.get_string(5) != "" else m.get_string(4)); x.roughness = sayi(m.get_string(6)); x.metallic = sayi(m.get_string(7)); x.resource_name = a
		var d := m.get_string(2).replace("\"", "")
		if d != "nullptr":
			var sade := d.begins_with("+"); d = d.trim_prefix("+"); var y := "res://doku/" + d
			if sade: x.roughness /= PUR.get(d, 1.0)
			else: x.albedo_texture = load(y + "_Color.jpg")
			x.normal_enabled = true; x.normal_texture = load(y + "_NormalGL.jpg"); x.roughness_texture = load(y + "_Roughness.jpg")
		M[a] = [x, sayi(m.get_string(3))]
	r.compile("\\[\"([a-z_0-9]+)\"\\]\\.mat; m->set_feature\\([^;]*EMISSION,true\\); m->set_emission\\(Color\\(([^)]*)\\)\\); m->set_emission_energy_multiplier\\(([^)]*)\\)")
	for m in r.search_all(t): isik(m.get_string(1), renk(m.get_string(2)), sayi(m.get_string(3)))
	r.compile("isikli\\(\"([a-z_0-9]+)\",Color\\(([^)]*)\\),([\\d.f]+)\\)")
	for m in r.search_all(t): isik(m.get_string(1), renk(m.get_string(2)), sayi(m.get_string(3)))
	for a in ["resim0", "resim1", "resim2", "resim3", "harita", "tahta", "dunya", "kolietiket", "evrak"]: resim(a, 0)
	for q in [["evrakisik", .85], ["cctv", 1.25], ["nabiz", 1.6]]: resim(q[0], q[1])
	for a in ["cam", "su", "sisecam", "kalkancam", "kolibaski"]:
		if M.has(a): M[a][0].transparency = 1
	if M.has("kolibaski"): M["kolibaski"][0].albedo_texture = load("res://mob/doku/kolibaski.png")
	for a in ["boyali", "sisecam", "kartonr"]:
		if M.has(a): M[a][0].vertex_color_use_as_albedo = true; M[a][0].vertex_color_is_srgb = false
	for a in ["ortu", "perdelik", "kagit"]:
		if M.has(a): M[a][0].cull_mode = 2
	r.compile("\\{\"([a-z_0-9]+)\",\\{([\\d.f]+),([\\d.f]+),([\\d.f]+),(cel|ast|odun|bet|Color\\([^)]*\\)),([\\d.f]+)\\}\\}")
	var C := {"cel": Color(.40, .41, .42), "ast": Color(.50, .49, .46), "odun": Color(.42, .29, .17), "bet": Color(.34, .33, .31)}
	for m in r.search_all(t):
		var c := m.get_string(5); K[m.get_string(1)] = [sayi(m.get_string(2)), sayi(m.get_string(3)), sayi(m.get_string(4)), C[c] if C.has(c) else renk(c.trim_prefix("Color(").trim_suffix(")")), sayi(m.get_string(6))]
	var s: String = load("res://efekt/yuzey.gdshader").code; tekSh = Shader.new(); tekSh.code = s.replace("/*KESME*/", ""); ciftSh = Shader.new(); ciftSh.code = s.replace("/*KESME*/", ",cull_disabled")
	print("MALZEME ", M.size(), " ASINMA ", K.size())
func isik(a: String, c: Color, g: float) -> void:
	if not M.has(a): var x := StandardMaterial3D.new(); x.albedo_color = Color(c.r * .1, c.g * .1, c.b * .1); x.roughness = .4; M[a] = [x, 1.0]
	M[a][0].emission_enabled = true; M[a][0].emission = c; M[a][0].emission_energy_multiplier = g
func resim(a: String, g: float) -> void:
	var x := StandardMaterial3D.new(); var t: Texture2D = load("res://mob/doku/" + a + ".jpg"); M[a] = [x, 1.0]
	if g > 0: x.albedo_color = Color(.02, .02, .02); x.roughness = .18; x.emission_enabled = true; x.emission = Color.WHITE; x.emission_operator = BaseMaterial3D.EMISSION_OP_MULTIPLY; x.emission_texture = t; x.emission_energy_multiplier = g
	else: x.albedo_color = Color(.82, .82, .82); x.roughness = .6; x.albedo_texture = t
func gor(a: String, model: String) -> Material:
	var m: StandardMaterial3D = M[a][0]
	if not K.has(a) or m.emission_enabled: return m
	var an := a + "|" + model
	if gm.has(an): return gm[an]
	var g := ShaderMaterial.new(); g.shader = ciftSh if m.cull_mode == 2 else tekSh; var q: Array = K[a]
	for p in [["doku", m.albedo_texture], ["nor", m.normal_texture], ["pur", m.roughness_texture]]:
		if p[1]: g.set_shader_parameter(p[0], p[1])
	g.set_shader_parameter("as1", load("res://doku/asinma1.png")); g.set_shader_parameter("as2", load("res://doku/asinma2.png"))
	for p in [["renk", m.albedo_color], ["purluz", m.roughness], ["metal", m.metallic], ["olcek", M[a][1]], ["kosergi", m.vertex_color_use_as_albedo], ["soyul", q[0]], ["pas", q[1]], ["kir", q[2]], ["ciplak", q[3]], ["ciplakM", q[4]]]: g.set_shader_parameter(p[0], p[1])
	var y := "res://mob/pis/" + model + ".png"; g.set_shader_parameter("kose", 2.0 if ResourceLoader.exists(y) else 0.0)
	if ResourceLoader.exists(y): g.set_shader_parameter("maske", load(y))
	gm[an] = g; return g
func _initialize() -> void: calis()
func calis() -> void:
	await process_frame; oku(); var a := OS.get_cmdline_user_args(); var B := int(a[1]); root.size = Vector2i(B, B); root.content_scale_mode = Window.CONTENT_SCALE_MODE_DISABLED; var aci := 30.0; var par := 1.0; var yak := 1.0; var hed := Vector3.INF; var L := []
	for q in a.slice(2):
		if q.begins_with("aci="): aci = q.substr(4).to_float()
		elif q.begins_with("parlak="): par = q.substr(7).to_float()
		elif q.begins_with("renk="): var pr := q.substr(5).split(":"); M[pr[0]][0].albedo_color = renk(pr[1]) # deneme: renk=siyah:.75,.77,.80
		elif q.begins_with("yak="): yak = q.substr(4).to_float()
		elif q.begins_with("hedef="): var p := q.substr(6).split(","); hed = Vector3(p[0].to_float(), p[1].to_float(), p[2].to_float())
		else: L.append(q)
	var e := Environment.new(); e.background_mode = Environment.BG_COLOR; e.background_color = Color(.10, .11, .12); e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR; e.ambient_light_color = Color(.72, .80, .90); e.ambient_light_energy = .56 * par; e.tonemap_mode = Environment.TONE_MAPPER_ACES; e.tonemap_exposure = 1.35; e.tonemap_white = 6
	e.ssao_enabled = true; e.ssao_radius = 1.1; e.ssao_intensity = 2.4; e.glow_enabled = true; e.glow_intensity = .5; e.glow_bloom = .04; e.glow_hdr_threshold = 1.1; e.adjustment_enabled = true; e.adjustment_contrast = 1.08; e.adjustment_saturation = .86
	var gk := ProceduralSkyMaterial.new(); gk.sky_top_color = Color(.62, .68, .74); gk.sky_horizon_color = Color(.16, .18, .20); gk.ground_horizon_color = Color(.13, .14, .15); gk.ground_bottom_color = Color(.05, .05, .055); gk.sky_energy_multiplier = .55; gk.ground_energy_multiplier = .5; gk.sun_angle_max = 0; e.sky = Sky.new(); e.sky.sky_material = gk; e.reflected_light_source = Environment.REFLECTION_SOURCE_SKY
	var w := WorldEnvironment.new(); w.environment = e; root.add_child(w); var cam := Camera3D.new(); cam.fov = 36; cam.near = .01; root.add_child(cam); cam.current = true; var L1 := OmniLight3D.new(); var L2 := OmniLight3D.new(); root.add_child(L1); root.add_child(L2); L1.shadow_enabled = true; L1.light_color = Color(1, .93, .82); L2.light_color = Color(.7, .85, 1)
	var et := Label.new(); et.add_theme_font_size_override("font_size", B / 22); et.position = Vector2(6, 2); et.add_theme_color_override("font_color", Color(1, .9, .4)); root.add_child(et)
	for i in L.size():
		var p: String = L[i]; var yol := "res://" + p; var ad := p.get_file()
		if p.begins_with("esya/") and not p.ends_with(".glb"): yol += "/" + ad + ".gltf"
		elif not p.ends_with(".glb"): yol += ".glb"
		var s: PackedScene = load(yol)
		if s == null: print("YOK ", p); continue
		var n: Node3D = s.instantiate(); root.add_child(n); var kutu := AABB(); var ilk := true; var tri := 0
		for q in n.find_children("*", "MeshInstance3D", true, false) + ([n] if n is MeshInstance3D else []):
			if p.begins_with("mob/") and String(q.name).begins_with("kol"): q.visible = false; continue
			var b: AABB = q.global_transform * q.get_aabb(); kutu = b if ilk else kutu.merge(b); ilk = false
			for k in q.mesh.get_surface_count():
				var arr: Array = q.mesh.surface_get_arrays(k); tri += (arr[Mesh.ARRAY_INDEX].size() if arr[Mesh.ARRAY_INDEX] else arr[Mesh.ARRAY_VERTEX].size()) / 3
				var mt: Material = q.mesh.surface_get_material(k)
				if p.begins_with("mob/") and mt and M.has(mt.resource_name): q.set_surface_override_material(k, gor(mt.resource_name, ad.trim_suffix("_teker")))
				elif p.begins_with("mob/") and mt and mt.resource_name != "kapi_isik": print("MALZEME YOK ", p, " ", mt.resource_name)
		var c := kutu.get_center() if hed == Vector3.INF else hed; var r := kutu.size.length() * .5; var y := deg_to_rad(aci); var d := Vector3(sin(y) * .94, .34, cos(y) * .94); var u := r / sin(deg_to_rad(18)) * 1.02 * yak; cam.position = c + d * u; cam.look_at(c); cam.near = maxf(.005, u * .02)
		var o := maxf(r, .25); L1.position = c + Vector3(-1.1, 1.5, 1.5) * o * 1.5; L1.omni_range = o * 9; L1.light_energy = 1.5 * par * maxf(1, o * o * .6); L2.position = c + Vector3(1.9, .5, .9) * o * 1.4; L2.omni_range = o * 8; L2.light_energy = .6 * par * maxf(1, o * o * .6)
		if o < 1.3: L1.omni_attenuation = .5; L2.omni_attenuation = .5
		else: L1.omni_attenuation = 1; L2.omni_attenuation = 1
		et.text = "%d %s  %.2fx%.2fx%.2f  %d" % [i + 1, ad, kutu.size.x, kutu.size.y, kutu.size.z, tri]
		for k in 5: await process_frame
		root.get_texture().get_image().save_png("%s/%03d.png" % [a[0], i + 1]); n.queue_free(); await process_frame
	print("BITTI ", L.size()); quit()
