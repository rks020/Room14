"""Asker denetim goruntuleri: blender -b --factory-startup -P blender/ayar/asker_goster.py -- cikti [yan|tek|poz ...]
Oyundaki giydir() renk carpani taklit edilir."""
import bpy, os, sys, math
from mathutils import Vector, Matrix
P = os.path.abspath(__file__).rsplit("/blender/", 1)[0]; ar = sys.argv[sys.argv.index("--") + 1:]; C = ar[0]; IS = ar[1:] or ["yan", "tek", "poz"]; os.makedirs(C, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; AD = ["operator", "asker_1", "asker_2", "asker_3"]; K = {}
for a in AD:
    e = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f"{P}/oyun/karakter/{a}.glb"); y = [o for o in bpy.data.objects if o not in e]; K[a] = (next(o for o in y if o.type == "ARMATURE"), next(o for o in y if o.type == "MESH" and o.vertex_groups))
    for o in y:
        if o.name.startswith("Icos"): o.hide_render = True
    for m in K[a][1].data.materials:
        if m.name.split(".")[0] in ("face", "eyes", "night_vis_goggles"): continue
        b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); l = b.inputs["Base Color"].links; x = m.node_tree.nodes.new("ShaderNodeVectorMath"); x.operation = "MULTIPLY"; k = .85 if m.name[:5] in ("helme", "boots") else 1; x.inputs[1].default_value = (1.32 * k, 1.35 * k, 1.40 * k)
        if l: s = l[0].from_socket; m.node_tree.links.new(s, x.inputs[0]); m.node_tree.links.new(x.outputs[0], b.inputs["Base Color"])
        for q in list(b.inputs["Roughness"].links):
            if not m.name.startswith("helmet"): m.node_tree.links.remove(q)
        b.inputs["Roughness"].default_value = .86
e = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=P + "/oyun/karakter/hareket.glb")
for o in [o for o in bpy.data.objects if o not in e]: bpy.data.objects.remove(o)
AK = {a.name.split("_Iskelet")[0]: a for a in bpy.data.actions}
w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.5, .55, .62, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .45
for p, g, b, r in (((-3, -4, 4), 420, 1.2, (1, .95, .88)), ((4, 2, 3.5), 380, 1, (.8, .9, 1)), ((3, -4, 2), 90, 2, (1, 1, 1))): l = bpy.data.lights.new("l", "AREA"); l.energy = g; l.size = b; l.color = r; o = bpy.data.objects.new("l", l); S.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector((0, 0, 1)) - Vector(p)).to_track_quat("-Z", "Y").to_euler()
bpy.ops.mesh.primitive_plane_add(size=40); m = bpy.data.materials.new("z"); m.use_nodes = True; next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value = (.12, .12, .125, 1); bpy.context.object.data.materials.append(m)
kd = bpy.data.cameras.new("k"); cam = bpy.data.objects.new("k", kd); S.collection.objects.link(cam); S.camera = cam; S.render.engine = "BLENDER_EEVEE"; S.eevee.taa_render_samples = 24
def cek(ad, pos, hed, mm, b): cam.location = pos; cam.rotation_euler = (Vector(hed) - Vector(pos)).to_track_quat("-Z", "Y").to_euler(); kd.lens = mm; S.render.resolution_x, S.render.resolution_y = b; S.render.filepath = f"{C}/{ad}.png"; bpy.ops.render.render(write_still=True)
def sifir(a):
    a.animation_data_clear()
    for p in a.pose.bones: p.matrix_basis = Matrix(); [p.constraints.remove(c) for c in list(p.constraints)]
def eylem(a, ad, kare): a.animation_data_create(); a.animation_data.action = AK[ad]; a.animation_data.action_slot = AK[ad].slots[0]; S.frame_set(kare)
def don(a, k, M): p = a.pose.bones["Bip01 " + k]; h = p.matrix.translation.copy(); p.matrix = Matrix.Translation(h) @ M.to_4x4() @ Matrix.Translation(-h) @ p.matrix; bpy.context.view_layer.update()
def yonelt(a, k, c, hed): p = a.pose.bones["Bip01 " + k]; q = a.pose.bones["Bip01 " + c]; d = (q.matrix.translation - p.matrix.translation).normalized(); don(a, k, d.rotation_difference(Vector(hed).normalized()).to_matrix())
Rx, Rz = (lambda g: Matrix.Rotation(math.radians(g), 3, "X")), (lambda g: Matrix.Rotation(math.radians(g), 3, "Z"))
def nisan(a): # el yapimi: tufek omuzda, gozu nisangahta
    sifir(a); bpy.context.view_layer.update(); don(a, "Spine1", Rz(-18)); don(a, "Head", Rz(14) @ Rx(6))
    yonelt(a, "R UpperArm", "R Forearm", (-.45, -.55, -.62)); yonelt(a, "R Forearm", "R Hand", (.42, -.80, .55)); yonelt(a, "L UpperArm", "L Forearm", (-.05, -.85, -.40)); yonelt(a, "L Forearm", "L Hand", (-.62, -.72, .35)); yonelt(a, "L Thigh", "L Calf", (.10, -.34, -1)); yonelt(a, "L Calf", "L Foot", (0, .16, -1)); yonelt(a, "R Thigh", "R Calf", (-.14, .12, -1)); yonelt(a, "R Calf", "R Foot", (0, .30, -1))
def surun(a):
    sifir(a); bpy.context.view_layer.update(); p = a.pose.bones["Bip01 Pelvis"]; p.matrix = Matrix.Translation((0, 0, .20)) @ Matrix.Rotation(math.radians(82), 4, "X") @ Matrix.Translation(-p.matrix.translation) @ p.matrix; bpy.context.view_layer.update()
    don(a, "Spine1", Rx(-14)); don(a, "Neck", Rx(-25)); don(a, "Head", Rx(-28)); yonelt(a, "R UpperArm", "R Forearm", (-.5, -.85, -.12)); yonelt(a, "R Forearm", "R Hand", (.25, -.95, -.05)); yonelt(a, "L UpperArm", "L Forearm", (.8, -.1, -.28)); yonelt(a, "L Forearm", "L Hand", (.15, -.95, .02)); yonelt(a, "L Thigh", "L Calf", (.75, .55, -.10)); yonelt(a, "L Calf", "L Foot", (.05, 1, -.05))
POZ = {"kosu": lambda a: eylem(a, "run_fast_01", 6), "nisan": nisan, "surunme": surun, "comel": lambda a: eylem(a, "crouch_idle", 20)}
def diz(l, ara):
    for a in AD: K[a][0].location = ((l.index(a) - (len(l) - 1) / 2) * ara, 0, 0) if a in l else (0, 60, 0)
if "yan" in IS:
    for a in AD: sifir(K[a][0]); eylem(K[a][0], "idle_neutral_01", 20)
    diz(AD, .95); cek("yan_yakin", (0, -5, 1.45), (0, 0, .95), 42, (1500, 860)); cek("yan_7m", (1.5, -7, 1.6), (0, 0, 1), 28, (1280, 720)); cek("yan_arka", (0, 5, 1.6), (0, 0, .95), 42, (1500, 860))
if "tek" in IS:
    for a in AD[1:]:
        diz([a], 1); sifir(K[a][0]); eylem(K[a][0], "idle_neutral_01", 20)
        for i, (p, h, mm, b) in enumerate((((.9, -2.6, 1.5), (0, 0, .95), 42, (560, 860)), ((-2.7, -.3, 1.4), (0, 0, .95), 42, (560, 860)), ((-.8, 2.6, 1.6), (0, 0, .95), 42, (560, 860)), ((.28, -.95, 1.72), (0, -.03, 1.62), 62, (860, 860)), ((-.9, -1.1, .5), (-.12, 0, .15), 40, (700, 700)), ((-.75, -.75, 1.0), (-.28, -.03, .82), 70, (700, 700)))): cek(f"{a}_{i}", p, h, mm, b)
if "poz" in IS:
    for n, f in POZ.items():
        for a in AD: sifir(K[a][0]); K[a][0].location = (0, 0, 0); f(K[a][0])
        if n == "surunme": diz(AD[1:], 1.7); cek("poz_surunme", (2.2, -4.4, 2.3), (0, -.1, .2), 30, (1500, 760)); cek("poz_surunme2", (-3.2, 3.2, 1.9), (0, .1, .2), 30, (1500, 760)); continue
        diz(AD[1:], .95); cek(f"yakin_{n}", (-1.2, -3.3, 1.5), (0, 0, .85), 40, (1500, 1000)); cek(f"yakin2_{n}", (2.2, 2.6, 1.6), (0, 0, .85), 40, (1500, 1000))
        diz(AD, 1.15); cek(f"poz_{n}", (1.6, -5.2, 1.9), (0, -.1, .85 if n != "surunme" else .2), 38, (1500, 760))
