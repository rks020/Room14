extends SceneTree
# godot --path oyun -s ../blender/ayar/silahbak.gd -- <cikti> <genislik> kimlik|olcek|kx,ky,kz|kare,kare|fov ...
func _initialize() -> void: calis()
func calis() -> void:
	await process_frame; var a := OS.get_cmdline_user_args(); var W := int(a[1]); root.size = Vector2i(W, W * 9 / 16)
	var e := Environment.new(); e.background_mode = Environment.BG_COLOR; e.background_color = Color(.20, .21, .20); e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR; e.ambient_light_color = Color(.72, .80, .90); e.ambient_light_energy = .9; e.tonemap_mode = Environment.TONE_MAPPER_ACES; e.tonemap_exposure = 1.35; e.tonemap_white = 6; e.glow_enabled = true; e.glow_intensity = .5; e.glow_hdr_threshold = 1.1; var gk := ProceduralSkyMaterial.new(); gk.sky_top_color = Color(.62, .68, .74); gk.sky_horizon_color = Color(.16, .18, .20); gk.ground_bottom_color = Color(.05, .05, .055); e.sky = Sky.new(); e.sky.sky_material = gk; e.reflected_light_source = Environment.REFLECTION_SOURCE_SKY
	var w := WorldEnvironment.new(); w.environment = e; root.add_child(w); var cam := Camera3D.new(); cam.near = .01; root.add_child(cam); cam.current = true
	for q in [[Vector3(-.9, .9, .3), 1.6, Color(1, .95, .85)], [Vector3(1.1, .3, -.6), .8, Color(.7, .85, 1)]]: var l := OmniLight3D.new(); l.position = q[0]; l.light_energy = q[1]; l.light_color = q[2]; l.omni_range = 5; root.add_child(l)
	var et := Label.new(); et.position = Vector2(6, 2); et.add_theme_font_size_override("font_size", W / 28); root.add_child(et); var art := ColorRect.new(); art.color = Color(0, 1, 1); art.size = Vector2(2, 2); var no := 0
	for q in a.slice(2):
		var p := q.split("|"); var k := p[2].split(","); var kok := Node3D.new(); root.add_child(kok); var r: Node3D = load("res://silah/" + p[0] + ".glb").instantiate(); kok.add_child(r); var s := p[1].to_float(); r.transform = Transform3D(Basis(Vector3.UP, PI).scaled(Vector3(s, s, s)), Vector3.ZERO); kok.position = Vector3(k[0].to_float(), k[1].to_float(), k[2].to_float()); cam.fov = p[4].to_float()
		var ap: AnimationPlayer = r.find_children("*", "AnimationPlayer", true, false)[0]; var ad: StringName = ap.get_animation_list()[0]; ap.play(ad); ap.pause()
		for f in p[3].split(","):
			ap.seek(f.to_float() / 30.0, true); et.text = "%s %s" % [p[0], f]; if p.size() > 5: root.add_child(art); art.position = Vector2(root.size) / 2 + Vector2(-1, -1)
			for i in 3: await process_frame
			root.get_texture().get_image().save_png("%s/%03d.png" % [a[0], no]); no += 1
			if p.size() > 5: root.remove_child(art)
		kok.queue_free(); await process_frame
	print("BITTI ", no); quit()
