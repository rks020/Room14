extends SceneTree
# esyayi oyunun ortam degerleriyle (seviye.cpp ortami), tek tavan lambali odada goz hizasindan cizer
# godot --path oyun -s ../blender/ayar/odabak.gd -- <cikti> <boy> "ad|olcek|taban_y|uzaklik" ...
func _initialize() -> void:
	await process_frame
	var a := OS.get_cmdline_user_args(); var B := int(a[1]); root.size = Vector2i(B, B); root.content_scale_mode = Window.CONTENT_SCALE_MODE_DISABLED
	var e := Environment.new(); e.background_mode = Environment.BG_COLOR; e.background_color = Color(.004, .006, .01); e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR; e.ambient_light_color = Color(.72, .80, .90); e.ambient_light_energy = .56; e.tonemap_mode = Environment.TONE_MAPPER_ACES; e.tonemap_exposure = 1.35; e.tonemap_white = 6; e.ssao_enabled = true; e.glow_enabled = true; e.glow_intensity = .5; e.glow_hdr_threshold = 1.1
	var g := ProceduralSkyMaterial.new(); g.sky_top_color = Color(.62, .68, .74); g.sky_horizon_color = Color(.16, .18, .20); g.ground_horizon_color = Color(.13, .14, .15); g.ground_bottom_color = Color(.05, .05, .055); g.sky_energy_multiplier = .55; g.sun_angle_max = 0; e.sky = Sky.new(); e.sky.sky_material = g; e.reflected_light_source = Environment.REFLECTION_SOURCE_SKY
	var w := WorldEnvironment.new(); w.environment = e; root.add_child(w); var k := Camera3D.new(); k.fov = 45; root.add_child(k); k.current = true
	var L := SpotLight3D.new(); L.position = Vector3(.3, 2.9, .9); L.rotation_degrees.x = -90; L.spot_angle = 62; L.spot_range = 7; L.light_energy = 3.2; L.light_color = Color(1, .95, .88); L.shadow_enabled = true; root.add_child(L)
	for q in [[Vector3(6, .1, 6), Vector3(0, -.05, 0), "Tiles107"], [Vector3(6, 3, .1), Vector3(0, 1.5, -.75), "PaintedPlaster017"]]:
		var m := MeshInstance3D.new(); var b := BoxMesh.new(); b.size = q[0]; m.mesh = b; m.position = q[1]; var t := StandardMaterial3D.new(); t.albedo_texture = load("res://doku/" + q[2] + "_Color.jpg"); t.albedo_color = Color(.55, .57, .58); t.uv1_triplanar = true; t.uv1_scale = Vector3(.4, .4, .4); m.material_override = t; root.add_child(m)
	for i in a.size() - 2:
		var p := a[i + 2].split("|"); var s: PackedScene = load("res://esya/%s/%s.gltf" % [p[0], p[0]]); var n: Node3D = s.instantiate(); n.scale = Vector3.ONE * p[1].to_float(); n.position.y = p[2].to_float(); root.add_child(n)
		var K := AABB(); var ilk := true
		for m in n.find_children("*", "MeshInstance3D", true, false): var b: AABB = m.global_transform * m.get_aabb(); K = b if ilk else K.merge(b); ilk = false
		n.position.x -= K.get_center().x; n.position.z -= K.get_center().z; K.position -= Vector3(K.get_center().x, 0, K.get_center().z); print(p[0], " ", K.size)
		var c := K.get_center(); k.position = Vector3(p[3].to_float() * .35, 1.65, p[3].to_float()); k.look_at(c)
		for f in 6: await process_frame
		root.get_texture().get_image().save_png("%s/%03d.png" % [a[0], i + 1]); n.queue_free(); await process_frame
	quit()
