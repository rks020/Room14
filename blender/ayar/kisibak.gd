extends SceneTree
# yuzler.json "kisi" listesini oyundaki gibi giydirir (yuz + ton + donanim) ve cekler
# godot --path oyun -s ../blender/ayar/kisibak.gd -- <cikti_onek> <tam|bust|bas|uzak=m> <ad,ad|hepsi|kadin|operator> [klip:kare(0..1)] [mimik] [aci] [sutun]
var J: Dictionary; var M: Dictionary; var KL := {}; var AD := []
func hareket() -> void: # hareket.bin: klip -> kareler
	var f := FileAccess.open("res://karakter/hareket.bin", FileAccess.READ); f.get_buffer(4); var B := f.get_32(); var K := f.get_32()
	for i in B: AD.append(f.get_buffer(24).get_string_from_ascii())
	for i in K:
		var c := f.get_buffer(16).get_string_from_ascii(); var n := f.get_32(); f.get_buffer(12); var kal := []; var q := []
		for j in n: kal.append(Vector3(f.get_float(), f.get_float(), f.get_float()))
		for j in n * B: q.append(Quaternion(f.get_float(), f.get_float(), f.get_float(), f.get_float()).normalized())
		f.get_buffer(n * 8); KL[c] = [n, kal, q]
func giydir(k: Dictionary) -> Node3D: # C++ tarafina ornek
	var g: Node3D = load("res://karakter/" + k.govde + ".glb").instantiate(); root.add_child(g); var m: MeshInstance3D = g.find_children("*", "MeshInstance3D", true, false)[0]; var s: Skeleton3D = g.find_children("*", "Skeleton3D", true, false)[0]
	if k.yuz != "":
		var y: Node = load("res://karakter/" + k.yuz + ".glb").instantiate(); var m2: MeshInstance3D = y.find_children("*", "MeshInstance3D", true, false)[0]; var a := ArrayMesh.new(); if m.skin.get_bind_count() != m2.skin.get_bind_count(): print("HATA kemik sayisi ", k.ad)
		for i in m.skin.get_bind_count(): if m.skin.get_bind_name(i) != m2.skin.get_bind_name(i): print("HATA kemik sirasi ", k.ad, " ", i)
		for i in m.mesh.get_surface_count():
			var yz := m.mesh.surface_get_material(i).resource_name == "face"; var q: Mesh = m2.mesh if yz else m.mesh; var si := 0 if yz else i; a.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, q.surface_get_arrays(si)); a.surface_set_material(i, q.surface_get_material(si))
		m.mesh = a; y.free()
	for i in m.mesh.get_surface_count(): # ton: malzeme rengiyle carpilir
		var t: StandardMaterial3D = m.mesh.surface_get_material(i); if k.ton.has(String(t.resource_name)): var r: Array = k.ton[String(t.resource_name)]; t = t.duplicate(); t.albedo_color = Color(r[0], r[1], r[2]); m.set_surface_override_material(i, t)
	var D: Node = load("res://karakter/donanim.glb").instantiate()
	for d in k.donanim:
		var x: MeshInstance3D = D.find_child(d.ad, true, false).duplicate(); var b := BoneAttachment3D.new(); s.add_child(b); b.bone_name = d.kemik; b.add_child(x); var y: Array = d.yer
		x.transform = Transform3D(Vector3(y[0], y[1], y[2]), Vector3(y[3], y[4], y[5]), Vector3(y[6], y[7], y[8]), Vector3(y[9], y[10], y[11]))
		for i in x.mesh.get_surface_count(): var t: StandardMaterial3D = x.mesh.surface_get_material(i); if String(t.resource_name) == "kumas": t = t.duplicate(); t.albedo_color = Color(d.renk[0], d.renk[1], d.renk[2]); x.set_surface_override_material(i, t)
	if k.has("rol"): rol(k, m, s)
	D.free(); g.scale = Vector3(k.en, k.boy, k.en); return g
func rol(k: Dictionary, m: MeshInstance3D, s: Skeleton3D) -> void: # "operator" listesi: kask/zirh/kalkan mob parcalari, duz renklerle
	for i in m.mesh.get_surface_count(): if m.mesh.surface_get_material(i).resource_name == "night_vis_goggles" and not k.gece_gorus: var t := StandardMaterial3D.new(); t.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR; t.albedo_color = Color(0, 0, 0, 0); m.set_surface_override_material(i, t)
	var P := {k.kalkan: ""} if k.rol == "kalkanli" else {k.kask: "Head", "zirh_gogus": "Spine1", "zirh_bel": "Pelvis", "zirh_omuzL": "L UpperArm", "zirh_omuzR": "R UpperArm", "zirh_butL": "L Thigh", "zirh_butR": "R Thigh", "zirh_kavalL": "L Calf", "zirh_kavalR": "R Calf"}
	var R := {"zirh": Color(.16, .17, .18), "zirh2": Color(.09, .095, .10), "siyah": Color(.04, .04, .045), "siyah_": Color(.01, .01, .01), "celik": Color(.35, .36, .38), "sari": Color(.6, .4, .03), "kirmiziboya": Color(.4, .03, .02), "maskebeyaz": Color(.6, .58, .53), "kalkancam": Color(.1, .12, .13, .5)}
	for ad in P:
		var N: Node = load("res://mob/" + ad + ".glb").instantiate(); var x: MeshInstance3D
		for q in N.find_children("*", "MeshInstance3D", true, false) + ([N] if N is MeshInstance3D else []): if not String(q.name).begins_with("kol"): x = q
		x = x.duplicate(); N.free()
		for i in x.mesh.get_surface_count():
			var n := String(x.mesh.surface_get_material(i).resource_name); var t := StandardMaterial3D.new(); t.albedo_color = R.get(n, Color(1, .1, .05)); t.roughness = .5; t.metallic = .3 if n in ["zirh", "zirh2", "celik"] else 0.
			if not R.has(n): t.emission_enabled = true; t.emission = Color(1, .1, .05); t.emission_energy_multiplier = 3
			if n.begins_with("zirh") and k.has("zirh_renk"): t.albedo_color *= Color(k.zirh_renk[0], k.zirh_renk[1], k.zirh_renk[2])
			x.set_surface_override_material(i, t)
		if P[ad] == "" and OS.has_environment("KALKANYOK"): x.free(); continue
		if P[ad] == "": s.get_parent().add_child(x); x.position = Vector3(.42, 1.15, .34); x.scale = Vector3.ONE * .7; continue
		var b := BoneAttachment3D.new(); s.add_child(b); b.bone_name = "Bip01 " + P[ad]; b.add_child(x); x.transform = s.get_bone_global_rest(s.find_bone(b.bone_name)).affine_inverse()
func poz(g: Node3D, kl: String, f: float) -> void:
	var s: Skeleton3D = g.find_children("*", "Skeleton3D", true, false)[0]; var K: Array = KL[kl]; var i := int(f * K[0]) % int(K[0])
	for b in AD.size():
		var x := s.find_bone(AD[b])
		if x < 0: print("HATA kemik ", AD[b])
		else: s.set_bone_pose_rotation(x, K[2][i * AD.size() + b])
	s.set_bone_pose_position(s.find_bone("Bip01 Pelvis"), K[1][i])
func mimik(s: Skeleton3D, ad: String) -> void:
	for k in M[ad]: var v: Array = M[ad][k]; var b := s.find_bone(k); var r := s.get_bone_rest(b); s.set_bone_pose_position(b, r.origin + Vector3(v[0], v[1], v[2])); s.set_bone_pose_rotation(b, r.basis.get_rotation_quaternion() * Quaternion(v[3], v[4], v[5], v[6]).normalized())
func _initialize() -> void: calis()
func calis() -> void:
	await process_frame; var a := OS.get_cmdline_user_args(); J = JSON.parse_string(FileAccess.get_file_as_string("res://karakter/yuzler.json")); M = JSON.parse_string(FileAccess.get_file_as_string("res://karakter/mimik.json")); hareket(); print("KLIP ", KL.keys())
	var L: Array = J.operator if a[2] == "operator" else J.kisi.filter(func(k): return a[2] == "hepsi" or (a[2] == "kadin" and k.cinsiyet == "kadin") or k.ad in a[2].split(",")); var n := L.size(); var kip := a[1]; var kl := (a[3] if a.size() > 3 and a[3] != "" else "dur:0").split(":"); var st := int(a[6]) if a.size() > 6 else (11 if n > 12 else n); var sr := ceili(float(n) / st)
	var u := kip.get_slice("=", 1).to_float() if kip.begins_with("uzak") else 0.0; var dx: float = {"tam": .78, "bust": .52, "bas": .30}.get(kip, .8); var dy: float = {"tam": 1.98, "bust": .66, "bas": .36}.get(kip, 2.); var my: float = {"tam": .94, "bust": 1.56, "bas": 1.655}.get(kip, 1.2)
	var W := dx * st + (.2 if kip == "tam" else 0.); var H := dy; var gw := 2100; root.size = Vector2i(gw, int(gw * H / W)) if u == 0 else Vector2i(1800, 800)
	var e := Environment.new(); e.background_mode = Environment.BG_COLOR; e.background_color = Color(.16, .18, .20); e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR; e.ambient_light_color = Color(.62, .70, .82); e.ambient_light_energy = .6; e.tonemap_mode = Environment.TONE_MAPPER_ACES; e.tonemap_exposure = 1.2; e.tonemap_white = 6; e.ssao_enabled = not OS.has_environment("AOYOK")
	var w := WorldEnvironment.new(); w.environment = e; root.add_child(w); var cam := Camera3D.new(); root.add_child(cam); cam.current = true; cam.position = Vector3(0, my, 6)
	if u == 0: cam.projection = Camera3D.PROJECTION_ORTHOGONAL; cam.keep_aspect = Camera3D.KEEP_WIDTH; cam.size = maxf(W, H * root.size.x / root.size.y)
	else: cam.position = Vector3(0, 1.62, u); cam.fov = 60
	for q in [[Vector3(-38, -28, 0), 1.5, Color(1, .94, .85)], [Vector3(-20, 50, 0), .7, Color(.65, .8, 1)]]: var l := DirectionalLight3D.new(); l.rotation_degrees = q[0]; l.light_energy = q[1]; l.light_color = q[2]; l.shadow_enabled = q[1] > 1 and not OS.has_environment("GOLGEYOK"); root.add_child(l)
	root.content_scale_mode = Window.CONTENT_SCALE_MODE_DISABLED
	var G := []
	for i in n:
		var g := giydir(L[i]); var c := i % st; G.append(g); g.position = Vector3((c - (st - 1) * .5) * dx, 0, 0); g.rotation_degrees.y = a[5].to_float() if a.size() > 5 else 0.; poz(g, kl[0], kl[1].to_float())
		if a.size() > 4 and a[4] != "": mimik(g.find_children("*", "Skeleton3D", true, false)[0], a[4])
	var im: Image
	for r in sr: # her sira ayri cekilir, alt alta dizilir
		for i in n: G[i].visible = i / st == r
		for i in 14: await process_frame
		var t := root.get_texture().get_image(); t.convert(Image.FORMAT_RGB8)
		if im == null: im = Image.create_empty(t.get_width(), t.get_height() * sr, false, Image.FORMAT_RGB8)
		im.blit_rect(t, Rect2i(Vector2i(), t.get_size()), Vector2i(0, r * t.get_height()))
	im.save_png(a[0] + ".png"); print("BITTI ", n); quit()
