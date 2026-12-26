extends SceneTree
# yuz takma + mimik, oyundaki yoldan: godot --path oyun -s ../blender/ayar/yuzbak.gd -- <cikti_onek> <uzaklik> <fov> govde:yuz:mimik[=guc][+mimik..] ...
# tak() ve mimik() C++ tarafina ornek
func tak(g: Node, y: Node) -> void: # govdenin "face" yuzeyini yuzunkiyle degistirir; kemik sirasi ayni oldugu icin skin degismez
	var m: MeshInstance3D = g.find_children("*", "MeshInstance3D", true, false)[0]; var m2: MeshInstance3D = y.find_children("*", "MeshInstance3D", true, false)[0]; var a := ArrayMesh.new()
	for i in m.skin.get_bind_count(): assert(m.skin.get_bind_name(i) == m2.skin.get_bind_name(i))
	for s in m.mesh.get_surface_count():
		var yz := m.mesh.surface_get_material(s).resource_name == "face"; var k: Mesh = m2.mesh if yz else m.mesh; var si := 0 if yz else s
		a.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, k.surface_get_arrays(si)); var mt: Material = k.surface_get_material(si); a.surface_set_material(s, mt)
	m.mesh = a
func mimik(s: Skeleton3D, J: Dictionary, W: Dictionary) -> void: # W: {ad: 0..1}; toplanir
	var T := {}
	for ad in W:
		for k in J[ad]:
			var v: Array = J[ad][k]; var w: float = W[ad]; var q := Quaternion.IDENTITY.slerp(Quaternion(v[3], v[4], v[5], v[6]).normalized(), w); var p := Vector3(v[0], v[1], v[2]) * w
			if T.has(k): T[k][0] += p; T[k][1] = T[k][1] * q
			else: T[k] = [p, q]
	for k in T:
		var b := s.find_bone(k); var r := s.get_bone_rest(b); s.set_bone_pose_position(b, r.origin + T[k][0]); s.set_bone_pose_rotation(b, r.basis.get_rotation_quaternion() * T[k][1])
func _initialize() -> void: calis()
func calis() -> void:
	await process_frame; var a := OS.get_cmdline_user_args(); var u := a[1].to_float(); var J: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://karakter/mimik.json")); var L := a.slice(3); root.size = Vector2i(1800, 700)
	var e := Environment.new(); e.background_mode = Environment.BG_COLOR; e.background_color = Color(.05, .06, .07); e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR; e.ambient_light_color = Color(.55, .65, .80); e.ambient_light_energy = .45; e.tonemap_mode = Environment.TONE_MAPPER_ACES; e.tonemap_exposure = 1.2; e.tonemap_white = 6; e.ssao_enabled = true
	var w := WorldEnvironment.new(); w.environment = e; root.add_child(w); var cam := Camera3D.new(); root.add_child(cam); cam.fov = a[2].to_float(); cam.position = Vector3(0, 1.66, u); cam.current = true
	var n := L.size(); var ara := minf(.62, 2.0 * u * tan(deg_to_rad(cam.fov / 2)) * 18 / 7 / n)
	for q in [[Vector3(-1.2, 2.6, 1.8), 2.2, Color(1, .93, .82)], [Vector3(2.5, 2.0, .6), 1.4, Color(.6, .78, 1)]]: var l := OmniLight3D.new(); l.position = q[0]; l.light_energy = q[1]; l.light_color = q[2]; l.omni_range = 9; l.shadow_enabled = true; root.add_child(l)
	for i in n:
		var p := L[i].split(":"); var g: Node3D = load("res://karakter/" + p[0] + ".glb").instantiate(); root.add_child(g); g.position.x = (i - (n - 1) * .5) * ara
		if p[1] != "": var y: Node = load("res://karakter/" + p[1] + ".glb").instantiate(); tak(g, y); y.free()
		var m: MeshInstance3D = g.find_children("*", "MeshInstance3D", true, false)[0]
		for s in m.mesh.get_surface_count():
			var x: StandardMaterial3D = m.mesh.surface_get_material(s)
			if x.resource_name == "face" and OS.has_environment("SSS"): x.subsurf_scatter_enabled = true; x.subsurf_scatter_strength = OS.get_environment("SSS").to_float(); x.subsurf_scatter_skin_mode = true
		if p.size() > 2 and p[2] != "":
			var W := {}
			for k in p[2].split("+"): var kk := k.split("="); W[kk[0]] = kk[1].to_float() if kk.size() > 1 else 1.0
			mimik(g.find_children("*", "Skeleton3D", true, false)[0], J, W)
	for i in 12: await process_frame
	root.get_texture().get_image().save_png(a[0] + ".png"); print("BITTI"); quit()
