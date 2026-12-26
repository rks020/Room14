extends SceneTree
# acilis sahnesi kopyasi: godot --path oyun -s ../blender/ayar/binabak.gd -- <cikti_onek>   (isik ve kameralar src/hikaye.cpp Sinema::kule'den)
func _initialize() -> void: calis()
func calis() -> void:
	await process_frame; var c := OS.get_cmdline_user_args()[0]; root.size = Vector2i(1280, 720)
	var e := Environment.new(); e.background_mode = Environment.BG_COLOR; e.background_color = Color(.012, .016, .026); e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR; e.ambient_light_color = Color(.45, .55, .75); e.ambient_light_energy = .22; e.tonemap_mode = Environment.TONE_MAPPER_ACES; e.tonemap_exposure = 1.25; e.tonemap_white = 6; e.glow_enabled = true; e.glow_intensity = .6; e.glow_hdr_threshold = 1.1; e.ssao_enabled = true; e.fog_enabled = true; e.fog_light_color = Color(.05, .065, .10); e.fog_density = .004
	var w := WorldEnvironment.new(); w.environment = e; root.add_child(w); var k := Camera3D.new(); root.add_child(k); k.current = true; k.far = 400; var b: Node3D = load("res://mob/bina_dis.glb").instantiate(); root.add_child(b); b.find_child("flas").visible = false; const D := 9.0
	var s: Node3D = load("res://mob/bina_siluet.glb").instantiate(); root.add_child(s); var yer := [Vector3(-34, 0, -6), Vector3(34, 0, -14), Vector3(-56, 0, -30), Vector3(56, 0, 0), Vector3(0, 0, -44), Vector3(-26, 0, -48)]
	for i in 6: (s.get_child(0) if s.get_child_count() == 1 else s).get_child(i).position = yer[i]
	var z := MeshInstance3D.new(); var pm := PlaneMesh.new(); pm.size = Vector2(160, 120); z.mesh = pm; var zm := StandardMaterial3D.new(); zm.albedo_color = Color(.03, .032, .036); zm.roughness = .25; pm.material = zm; root.add_child(z)
	for x in [-16.0, -6.5, 9.0, 20.0]: var g := SpotLight3D.new(); g.position = Vector3(x, 4.7, D + 4.9); g.rotation_degrees = Vector3(-90, 0, 0); g.spot_range = 11; g.spot_angle = 60; g.light_energy = 9; g.light_color = Color(1, .72, .42); root.add_child(g)
	var o := OmniLight3D.new(); o.position = Vector3(0, 2.2, D + 2); o.omni_range = 13; o.light_energy = 3; o.light_color = Color(.75, .9, 1); root.add_child(o)
	var u := SpotLight3D.new(); root.add_child(u); u.look_at_from_position(Vector3(-15, 1, D + 20), Vector3(0, 34, D)); u.spot_range = 95; u.spot_angle = 34; u.light_energy = 14; u.spot_attenuation = .6; u.light_color = Color(.55, .70, .95); u.shadow_enabled = true
	var si := OmniLight3D.new(); si.position = Vector3(-30, 70, 60); si.omni_range = 220; si.light_energy = 0; si.omni_attenuation = .35; si.light_color = Color(.75, .85, 1); root.add_child(si); var no := 0
	for q in [[Vector3(-9, 1.4, 39), Vector3(0, 16, 0), 54, 0], [Vector3(-6.5, 2.2, 35), Vector3(0, 33, 0), 54, 7], [Vector3(19, 47, 33), Vector3(0, 50, 6), 46, 0], [Vector3(15, 38, 37), Vector3(0, 33, 6), 46, 0], [Vector3(0, 1.66, 22), Vector3(0, 3, 9), 58, 0], [Vector3(6, 51, 35), Vector3(0, 52, 9), 40, 0]]:
		k.look_at_from_position(q[0], q[1]); k.fov = q[2]; si.light_energy = q[3]
		for i in 8: await process_frame; RenderingServer.force_draw()
		root.get_texture().get_image().save_png("%s%d.png" % [c, no]); no += 1
	print("BITTI"); quit()
