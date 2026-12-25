"""Tekerlekli esyalarin hareketli surumu: oyun/mob/<ad>.glb -> oyun/mob/<ad>_teker.glb (ozgun dosyaya dokunulmaz).
blender -b --factory-startup -P blender/ayar/tekerli.py
Ayni ag; tekerlek yuzeyleri teker0..n dugumlerine ayrilir, dugum merkezi yuvarlanma ekseninde. UV, UV2 (pis maskesi) ve malzeme adlari aynidir.
Koltugun bilye ayaklari ikiz tekerlekli makaraya cevrilir."""
import bpy, bmesh, math, os, json, struct
from mathutils import Vector, Matrix
P = os.path.abspath(__file__).rsplit("/blender/", 1)[0]; pi = math.pi
TEKER = {"toplantikoltuk": ("plastik", [(.28 * math.cos(math.radians(90 + 72 * i)), .28 * math.sin(math.radians(90 + 72 * i))) for i in range(5)], .06, .0275),
         "arsivaraba": ("siyah", [(x, y) for x in (-.4, .4) for y in (-.23, .23)], .075, .055)}
for ad, (malz, yer, yari, r) in TEKER.items():
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f"{P}/oyun/mob/{ad}.glb"); O = bpy.data.objects[ad]; bpy.context.view_layer.update()
    assert O.matrix_world.is_identity or (O.matrix_world.translation.length < 1e-6)
    kutu = lambda o: [round(min(v.co[i] for v in o.data.vertices), 3) for i in range(3)] + [round(max(v.co[i] for v in o.data.vertices), 3) for i in range(3)]
    once = kutu(O); mi = [m.name for m in O.data.materials].index(malz); bm = bmesh.new(); bm.from_mesh(O.data); bm.faces.ensure_lookup_table()
    ait = {}
    for f in bm.faces:
        c = f.calc_center_median()
        if c.z > .115: continue
        i = min(range(len(yer)), key=lambda k: (c.x - yer[k][0]) ** 2 + (c.y - yer[k][1]) ** 2); d = math.hypot(c.x - yer[i][0], c.y - yer[i][1])
        # araba: yalnizca lastik (siyah) ve gobek (krom, eksen yuksekliginde kucuk silindir) doner; catal govdede kalir
        if f.material_index == mi and d < yari: ait[f.index] = i
        elif ad == "arsivaraba" and d < .03 and all(math.hypot(v.co.x - yer[i][0], v.co.z - .055) < .0185 for v in f.verts) and all(abs(v.co.y - yer[i][1]) < .0195 for v in f.verts): ait[f.index] = i
    yeni = []
    for i, (x, y) in enumerate(yer):
        if ad == "arsivaraba":
            b = bm.copy(); b.faces.ensure_lookup_table(); bmesh.ops.delete(b, geom=[f for f in b.faces if ait.get(f.index) != i], context="FACES"); m = Vector((x, y, .055)); yon = Matrix.Identity(4)
        else: # ikiz tekerlek: eksen, kola dik; govde rengi ayni malzeme
            a = math.atan2(y, x); m = Vector((x, y, r)); b = bmesh.new(); u = b.loops.layers.uv.new(O.data.uv_layers[0].name); u2 = b.loops.layers.uv.new(O.data.uv_layers[1].name); yon = Matrix.Rotation(a, 4, "Z")
            # ozgun kurenin pis maskesinden temiz bir nokta
            for s in (-1, 1):
                q = bmesh.new(); bmesh.ops.create_cone(q, cap_ends=True, segments=20, radius1=r, radius2=r, depth=.017); bmesh.ops.bevel(q, geom=[e for e in q.edges if e.calc_face_angle(0) > 1], offset=.003, segments=2, profile=.6, affect="EDGES")
                ic = [f for f in q.faces if len(f.verts) > 8]; z = bmesh.ops.inset_individual(q, faces=ic, thickness=.006, depth=-.0025); q.transform(Matrix.Translation((0, s * .0135, 0)) @ Matrix.Rotation(pi / 2, 4, "X")); me = bpy.data.meshes.new("t"); q.to_mesh(me); b.from_mesh(me)
            q = bmesh.new(); bmesh.ops.create_cone(q, cap_ends=True, segments=12, radius1=.006, radius2=.006, depth=.012); q.transform(Matrix.Rotation(pi / 2, 4, "X")); me = bpy.data.meshes.new("t"); q.to_mesh(me); b.from_mesh(me)
            f0 = next(f for f in bm.faces if ait.get(f.index) == i); L = bm.loops.layers.uv[1]; uvm = sum((l[L].uv for l in f0.loops), Vector((0, 0))) / len(f0.loops)
            for f in b.faces:
                f.material_index = mi; f.smooth = True; n = f.normal; k = max(range(3), key=lambda t: abs(n[t]))
                for l in f.loops: v = l.vert.co; l[u].uv = ((v.y if k == 0 else v.x), (v.z if k < 2 else v.y)); l[u2].uv = uvm
        if ad == "arsivaraba": b.transform(Matrix.Translation(-m))
        me = bpy.data.meshes.new(f"teker{i}")
        for q in O.data.materials: me.materials.append(q)
        b.to_mesh(me); b.free(); o = bpy.data.objects.new(f"teker{i}", me); o.matrix_world = Matrix.Translation(m) @ yon; bpy.context.collection.objects.link(o); yeni.append(o); me.set_sharp_from_angle(angle=math.radians(38))
        kul = {p.material_index for p in me.polygons}
        for k in reversed(range(len(me.materials))):
            if k not in kul: me.materials.pop(index=k)
    print("TEKER yuz", ad, len(ait)); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.index in ait], context="FACES")
    if ad == "toplantikoltuk": # makara catali: dikey mil + celik kapak, govdeye eklenir
        kr = [m.name for m in O.data.materials].index("krom"); U1, U2 = bm.loops.layers.uv[0], bm.loops.layers.uv[1]; bm.faces.ensure_lookup_table(); f0 = next(f for f in bm.faces if f.material_index == kr); uvm = sum((l[U2].uv for l in f0.loops), Vector((0, 0))) / len(f0.loops)
        for x, y in yer:
            a = math.atan2(y, x); q = bmesh.new(); bmesh.ops.create_cube(q, size=1); q.transform(Matrix.Translation((x, y, .046)) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Diagonal((.030, .0075, .030, 1))); bmesh.ops.bevel(q, geom=q.edges[:], offset=.002, segments=1, affect="EDGES"); me = bpy.data.meshes.new("t"); q.to_mesh(me); eski = set(bm.faces); bm.from_mesh(me) # silinen yuzlerin yeri yeniden kullanilir, sira guvenilmez
            for f in [f for f in bm.faces if f not in eski]:
                f.material_index = kr; f.smooth = True
                for l in f.loops: l[U1].uv = (l.vert.co.x, l.vert.co.z); l[U2].uv = uvm
    bm.to_mesh(O.data); bm.free(); O.data.update()
    bpy.ops.object.select_all(action="SELECT"); bpy.context.view_layer.objects.active = O; h = f"{P}/oyun/mob/{ad}_teker.glb"
    bpy.ops.export_scene.gltf(filepath=h, use_selection=True, export_yup=True, export_materials="EXPORT", export_animations=False, export_vertex_color="ACTIVE", export_all_vertex_colors=True)
    bpy.context.view_layer.update(); v = [o.matrix_world @ q.co for o in [O] + yeni for q in o.data.vertices]
    print("TEKER", ad, "once", once, "sonra", [round(min(q[i] for q in v), 3) for i in range(3)] + [round(max(q[i] for q in v), 3) for i in range(3)], {o.name: ([round(t, 3) for t in o.location], sum(len(p.vertices) - 2 for p in o.data.polygons)) for o in yeni})
    # mob/renk.py ile ayni duzeltme: Blender dolgu rengini COLOR_0'a yazarsa gercek renk COLOR_1'dedir
    r_ = open(h, "rb").read(); n = struct.unpack("<I", r_[12:16])[0]; j = json.loads(r_[20:20 + n])
    for m in j["meshes"]:
        for p in m["primitives"]:
            if "COLOR_1" in p["attributes"]: p["attributes"]["COLOR_0"] = p["attributes"].pop("COLOR_1")
    s = json.dumps(j, separators=(",", ":")).encode(); s += b" " * (-len(s) % 4); g = r_[20 + n:]
    open(h, "wb").write(struct.pack("<4sII", b"glTF", 2, 20 + len(s) + len(g)) + struct.pack("<I4s", len(s), b"JSON") + s + g)
