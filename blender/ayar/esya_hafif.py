"""Poly Haven esyalarini hafifletir ya da yan yana gelen cesitlerden birini birakir.
blender --background --python blender/ayar/esya_hafif.py [-- ad ...]
Ozgun dosya kaynak/esya_ozgun/<ad>/ altindadir (yoksa ilk calismada oyun/esya'dan kopyalanir).
Malzeme, doku ve dugum adlari ozgun glTF'ten aynen alinir; yalnizca geometri yeniden yazilir."""
import bpy, json, os, shutil, sys, tempfile
P = os.path.abspath(__file__).rsplit("/blender/", 1)[0]
# ad: (birakilacak dugumler ya da None, {dugum: hedef ucgen})
IS = {
    "potted_plant_01": (None, {"potted_plant_01_leaves": 11000, "potted_plant_01_stem": 4000, "potted_plant_01_pot": 3500, "potted_plant_01_pebbles": 2000}),
    "concrete_road_barrier": (None, {"concrete_road_barrier": 5000}),
    "metal_trash_can": (lambda a: a.startswith("metal_trash_can_rust"), {}),
    "exterior_aircon_unit": (lambda a: a == "exterior_aircon_unit", {}),
    "old_military_crate": (lambda a: a.endswith("_a"), {}),
    "binder_notebook": (lambda a: a == "binder_notebook_closed", {}),
}
ist = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else list(IS)
ucg = lambda o: sum(len(p.vertices) - 2 for p in o.data.polygons)
for ad in ist:
    kal, hedef = IS[ad]; O = f"{P}/kaynak/esya_ozgun/{ad}"; H = f"{P}/oyun/esya/{ad}"
    if not os.path.exists(O):
        os.makedirs(O)
        for u in ("gltf", "bin"): shutil.copy2(f"{H}/{ad}.{u}", O)
        os.symlink(f"{H}/textures", f"{O}/textures")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=f"{O}/{ad}.gltf", merge_vertices=False)
    ob = [o for o in bpy.data.objects if o.type == "MESH"]; once = sum(map(ucg, ob))
    for o in list(ob):
        if kal and not kal(o.name): ob.remove(o); bpy.data.objects.remove(o)
    for o in ob:
        if o.name not in hedef: continue
        n0 = ucg(o); bpy.context.view_layer.objects.active = o
        asil = o.copy(); asil.data = o.data.copy(); bpy.context.collection.objects.link(asil) # golgeleme normali buradan
        for x in bpy.data.objects: x.select_set(x == o)
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.mesh.remove_doubles(threshold=1e-6); bpy.ops.mesh.customdata_custom_splitnormals_clear(); bpy.ops.object.mode_set(mode="OBJECT")
        m = o.modifiers.new("az", "DECIMATE"); m.ratio = hedef[o.name] / ucg(o); m.use_collapse_triangulate = True
        t = o.modifiers.new("nor", "DATA_TRANSFER"); t.object = asil; t.use_loop_data = True; t.data_types_loops = {"CUSTOM_NORMAL"}; t.loop_mapping = "POLYINTERP_LNORPROJ" if "leaves" not in o.name else "NEAREST_POLYNOR"
        for x in ("az", "nor"): bpy.ops.object.modifier_apply(modifier=x)
        bpy.data.objects.remove(asil); print("AZALT", o.name, n0, "->", ucg(o))
    T = tempfile.mkdtemp(); bpy.ops.export_scene.gltf(filepath=f"{T}/{ad}.gltf", export_format="GLTF_SEPARATE", export_image_format="NONE", export_animations=False, export_tangents=False)
    j = json.load(open(f"{T}/{ad}.gltf")); a = json.load(open(f"{O}/{ad}.gltf")); no = {}
    for i, m in enumerate(a["materials"]): # Blender ayni adli ikinci malzemeye .001 ekler
        k = sum(x["name"] == m["name"] for x in a["materials"][:i]); no[m["name"] + (".%03d" % k if k else "")] = i
    ad2 = [m["name"] for m in j["materials"]]
    for m in j["meshes"]:
        for p in m["primitives"]: p["material"] = no[ad2[p["material"]]]
    kul = sorted({p["material"] for m in j["meshes"] for p in m["primitives"]}) # kullanilmayan malzeme ve doku kalmasin
    for m in j["meshes"]:
        for p in m["primitives"]: p["material"] = kul.index(p["material"])
    M = [a["materials"][i] for i in kul]; tx, im = [], []
    def gez(d):
        if isinstance(d, dict):
            if "index" in d:
                s = dict(a["textures"][d["index"]]); u = a["images"][s["source"]]
                if u not in im: im.append(u)
                s["source"] = im.index(u)
                if s not in tx: tx.append(s)
                d["index"] = tx.index(s)
            for v in d.values(): gez(v)
    gez({"m%d" % i: m for i, m in enumerate(M)})
    j["materials"], j["textures"], j["images"] = M, tx, im
    if "samplers" in a: j["samplers"] = a["samplers"]
    for k in ("extensionsUsed", "extensionsRequired"):
        j.pop(k, None)
        if k in a: j[k] = a[k]
    json.dump(j, open(f"{H}/{ad}.gltf", "w"), indent=1); shutil.copy(f"{T}/{ad}.bin", H)
    kulU = {os.path.basename(i["uri"]) for i in im}
    print("ESYA", ad, "ucgen", once, "->", sum(map(ucg, ob)), "bosta kalan doku:", [i["uri"] for i in a["images"] if os.path.basename(i["uri"]) not in kulU])
