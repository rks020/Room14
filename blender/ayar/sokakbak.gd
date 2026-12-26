extends SceneTree
# sokak parcalari kaniti: godot --path oyun -s ../blender/ayar/sokakbak.gd -- <cikti_onek>
func koy(a: String, p: Vector3, r := 0.0) -> Node3D: var n: Node3D = load("res://mob/%s.glb" % a).instantiate(); root.add_child(n); n.position = p; n.rotation_degrees.y = r; return n
func duz(y: String, ol: float) -> StandardMaterial3D: var m := StandardMaterial3D.new(); m.albedo_texture = load("res://doku/%s_Color.jpg" % y); m.normal_enabled = true; m.normal_texture = load("res://doku/%s_NormalGL.jpg" % y); m.roughness_texture = load("res://doku/%s_Roughness.jpg" % y); m.uv1_triplanar = true; m.uv1_scale = Vector3.ONE / ol; return m
func kutu(a: Vector3, b: Vector3, m: Material) -> void: var n := MeshInstance3D.new(); var k := BoxMesh.new(); k.size = (b - a).abs(); k.material = m; n.mesh = k; n.position = (a + b) / 2; root.add_child(n)
func _initialize() -> void: calis()
func calis() -> void:
	await process_frame; var c := OS.get_cmdline_user_args()[0]; root.size = Vector2i(1280, 720)
	var e := Environment.new(); e.background_mode = Environment.BG_COLOR; e.background_color = Color(.012, .016, .026); e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR; e.ambient_light_color = Color(.45, .55, .75); e.ambient_light_energy = .35; e.tonemap_mode = Environment.TONE_MAPPER_ACES; e.tonemap_exposure = 1.25; e.tonemap_white = 6; e.glow_enabled = true; e.glow_intensity = .5; e.glow_hdr_threshold = 1.1; e.ssao_enabled = true
	var w := WorldEnvironment.new(); w.environment = e; root.add_child(w); var k := Camera3D.new(); root.add_child(k); k.current = true
	var tg := duz("Bricks075A", 2.0); var i := 0
	# pencere acikligi birakilmis duvar: x -6..6, y 0..7
	for q in [[-6, -3.8], [-2.6, -.6], [.6, 2.6], [3.8, 6]]: kutu(Vector3(q[0], 0, -.3), Vector3(q[1], 7, 0), tg)
	for x in [-3.2, 0.0, 3.2]: kutu(Vector3(x - .6, 0, -.3), Vector3(x + .6, 3.4, 0), tg); kutu(Vector3(x - .6, 5, -.3), Vector3(x + .6, 7, 0), tg)
	for t in ["perde", "jaluzi", "kirik"]: var p := koy("pencere_sokak_" + t, Vector3(-3.2 + i * 3.2, 4.2, 0)); p.find_child("isik", true, false).visible = i != 2; p.find_child("sonuk", true, false).visible = i == 2; i += 1
	koy("duvar_oluk", Vector3(-1.6, 0, 0)); koy("duvar_klima", Vector3(1.7, 3.5, 0)); koy("duvar_kutu", Vector3(5, .9, 0))
	for x in 12: koy("duvar_silme", Vector3(-5.5 + x, 2.75, 0))
	for x in 3: var d := Decal.new(); d.texture_albedo = load("res://doku/kir_akma_%d.png" % (x + 1)); d.size = Vector3(1.6, .6, 2.6); root.add_child(d); d.position = Vector3(-3.2 + x * 3.2, 2.05, 0); d.rotation_degrees.x = 90
	kutu(Vector3(-6, -.1, -.3), Vector3(6, 0, 8), duz("Asphalt025C", 3))
	var l := SpotLight3D.new(); root.add_child(l); l.look_at_from_position(Vector3(-1, 6, 5), Vector3(0, 2.5, 0)); l.spot_range = 14; l.spot_angle = 60; l.light_energy = 9; l.light_color = Color(1, .8, .58); l.shadow_enabled = true
	# neon ve tirabzan
	for x in 4: koy("neon_serit", Vector3(18.5 + x, 1.6, 0))
	koy("neon_uc", Vector3(22, 1.6, 0)); koy("neon_uc", Vector3(18, 1.6, 0)).scale.x = -1
	kutu(Vector3(15, 0, -.3), Vector3(25, 3, 0), duz("Bricks075A", 2)); kutu(Vector3(15, -.1, 0), Vector3(25, 0, 5), duz("Asphalt025C", 3))
	var eg := deg_to_rad(33); for x in 3: var b := koy("tirabzan_boru", Vector3(18.5 + (x + .5) * cos(eg), .95 + (x + .5) * sin(eg), 1.2)); b.rotation.z = eg
	var uc := koy("tirabzan_kapak", Vector3(18.5 + 3 * cos(eg), .95 + 3 * sin(eg), 1.2)); uc.rotation.z = eg
	for x in 3: koy("tirabzan_dikme", Vector3(18.7 + x * 1.1, (.2 + x * 1.1) * tan(eg), 1.2))
	koy("tirabzan_boru", Vector3(18.0, .95, 1.2)); koy("tirabzan_dirsek", Vector3(17.4, .95, 1.2), 180); koy("tirabzan_boru", Vector3(16.3, 1, .075)); koy("tirabzan_konsol", Vector3(16.3, 1, .075))
	var l2 := OmniLight3D.new(); l2.position = Vector3(19, 2.6, 3); l2.omni_range = 8; l2.light_energy = 2.5; root.add_child(l2); var no := 0
	for q in [[Vector3(0, 1.65, 8), Vector3(0, 3.3, 0), 60], [Vector3(-4.6, 3.6, 2.2), Vector3(-3.1, 4.2, 0), 55], [Vector3(-.5, 3.9, 2), Vector3(.1, 4.2, 0), 55], [Vector3(2.5, 3.9, 2.2), Vector3(3.1, 4.1, 0), 55], [Vector3(20, 1.65, 4.6), Vector3(19.3, 1.4, 0), 60], [Vector3(16.8, 1.45, 2.2), Vector3(17.3, .95, .8), 50]]:
		k.look_at_from_position(q[0], q[1]); k.fov = q[2]
		for f in 8: await process_frame; RenderingServer.force_draw()
		root.get_texture().get_image().save_png("%s%d.png" % [c, no]); no += 1
	print("BITTI"); quit()
