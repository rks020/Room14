"""Yuz ve mimik goruntuleri: blender -b --factory-startup -P blender/karakter/yuz_goster.py -- cikti_onek kip [arg]
kip: izgara (hepsi onden) | govde (yuz_govde.json tablosu) | mimik no | uzak"""
import bpy, os, sys, math, json
from mathutils import Matrix, Vector, Quaternion
P = os.path.abspath(__file__).rsplit("/blender/", 1)[0]; ar = sys.argv[sys.argv.index("--") + 1:]; K = P + "/oyun/karakter/"
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
def al(ad):
    e = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=K + ad + ".glb"); y = [o for o in bpy.data.objects if o not in e]; a = next(o for o in y if o.type == "ARMATURE"); m = next(o for o in y if o.type == "MESH" and o.vertex_groups)
    for o in y:
        if o.name.startswith("Icos"): o.hide_render = True
    return a, m
def giyin(g, y): # govdenin face yuzeyini cikar, yuzu tak
    a, m = al(g); import bmesh
    if y:
        i = next(k for k, q in enumerate(m.data.materials) if q.name.startswith("face")); bm = bmesh.new(); bm.from_mesh(m.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index == i], context="FACES"); bm.to_mesh(m.data); bm.free(); a2, m2 = al(y); m2.modifiers.clear(); m2.parent = a; m2.modifiers.new("A", "ARMATURE").object = a; bpy.data.objects.remove(a2)
    return a
w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.5, .55, .62, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .35
def isik(p, g, b, r, h=(0, 0, 1.4)): l = bpy.data.lights.new("l", "AREA"); l.energy = g; l.size = b; l.color = r; o = bpy.data.objects.new("l", l); S.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector(h) - Vector(p)).to_track_quat("-Z", "Y").to_euler()
kd = bpy.data.cameras.new("k"); cam = bpy.data.objects.new("k", kd); S.collection.objects.link(cam); S.camera = cam; S.render.engine = "BLENDER_EEVEE"; S.eevee.taa_render_samples = 32
def cek(ad, pos, hed, b, mm=50, ort=None):
    cam.location = pos; cam.rotation_euler = (Vector(hed) - Vector(pos)).to_track_quat("-Z", "Y").to_euler(); kd.lens = mm
    if ort: kd.type = "ORTHO"; kd.ortho_scale = ort
    S.render.resolution_x, S.render.resolution_y = b; S.render.filepath = ar[0] + ad + ".png"; bpy.ops.render.render(write_still=True)
def poz(a, B, D): # D: blender uzayinda dinlenme deltasi {kemik: Matrix}
    for b in a.pose.bones: b.matrix_basis = Matrix()
    import mimik; C_ = mimik.C.inverted(); D = {k: (lambda s: Matrix.Translation(s) @ M @ Matrix.Translation(-s))(a.data.bones[k].head_local - C_ @ mimik.REST[k][0].translation) for k, M in D.items()} # kadinlarda kemik yeri farkli
    T = {}
    for b in a.data.bones:
        if b.name in D or (b.parent and b.parent.name in T):
            R = b.matrix_local; u = T.get(b.parent.name, b.parent.matrix_local); T[b.name] = u @ b.parent.matrix_local.inverted() @ D.get(b.name, Matrix()) @ R; a.pose.bones[b.name].matrix_basis = R.inverted() @ b.parent.matrix_local @ u.inverted() @ T[b.name]
if ar[1] == "izgara":
    L = ["yuz_" + q for q in ar[2:]] or [f"yuz_{i:02d}" for i in range(1, 15)]
    for i, y in enumerate(L): a, m = al(y); a.location = ((i % 7) * .30, 0, -(i // 7) * .40)
    isik((-1.5, -3, 3.2), 160, 1.2, (1, .95, .88), (.9, 0, 1.4)); isik((4, -2, 2), 60, 1, (.8, .9, 1), (.9, 0, 1.4)); cek("izgara", (.9, -3, 1.46), (.9, 0, 1.46), (2100, 860), ort=2.1)
if ar[1] == "govde":
    G = json.load(open(K + "yuzler.json"))["esleme"] if len(ar) < 3 else [q.split("+") for q in ar[2:]]; n = len(G)
    for i, (g, y) in enumerate(G): giyin(g, y if y != "-" else None).location = (i * .62, 0, 0)
    o = (n - 1) * .31; isik((o - 2, -4, 3.4), 420, 1.6, (1, .95, .88), (o, 0, 1.4)); isik((o + 4, -2, 2.4), 160, 1, (.8, .9, 1), (o, 0, 1.4)); cek("govde", (o, -4, 1.52), (o, 0, 1.52), (2100, int(2100 * .62 / (n * .62))), ort=n * .62)
if ar[1] == "mimik":
    sys.path.insert(0, P + "/blender/karakter"); import mimik; g, y = (ar[3] if len(ar) > 3 else "asker_3"), ar[2]; I = [("dinlenme", 0)] + [(k, 1) for k in mimik.IF]
    for i, (k, w_) in enumerate(I): a = giyin(g, y) if g != "-" else al(y)[0]; a.location = ((i % 7) * .30, 0, -(i // 7) * .40); w_ and poz(a, None, mimik.delta(k, 1)); g != "-" and [setattr(o, "hide_render", o.name.startswith("Govde")) for o in a.children]
    r = (len(I) + 6) // 7; yk = 1; isik((-1.5, -3, 3.2), 160, 1.2, (1, .95, .88), (.9, 0, 1.4)); isik((4, -2, 2), 60, 1, (.8, .9, 1), (.9, 0, 1.4)); cek("mimik_" + y, (.9, -3, 1.655 - .2 * (r - 1)), (.9, 0, 1.655 - .2 * (r - 1)), (2100, 400 * r), ort=2.1); S.render.resolution_percentage = 100; cek("mimik_yakin_" + y, (.9, -3, 1.655 - .2 * (r - 1) + .005), (.9, 0, 1.655 - .2 * (r - 1) + .005), (3600, 690 * r), ort=2.1); print("SIRA", [k for k, _ in I])

if ar[1] == "goz": # yakin: tum yuzler bir mimikte
    sys.path.insert(0, P + "/blender/karakter"); import mimik; k = ar[2]
    L = ["yuz_" + q for q in ar[3:]] or [f"yuz_{i + 1:02d}" for i in range(14)]
    for i, y_ in enumerate(L): a, m = al(y_); a.location = ((i % 7) * .16, 0, -(i // 7) * .20); poz(a, None, mimik.delta(k, 1)); a.location.z += .055 * ("_k" in y_)
    isik((-1.5, -3, 3.2), 160, 1.2, (1, .95, .88), (.5, 0, 1.5)); isik((4, -2, 2), 60, 1, (.8, .9, 1), (.5, 0, 1.5)); cek("hepsi_" + k, (.48, -3, 1.552), (.48, 0, 1.552), (2100, 740), ort=1.12)
