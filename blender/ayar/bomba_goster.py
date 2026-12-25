"""Dort bombanin denetim goruntuleri: blender -b --factory-startup -P blender/ayar/bomba_goster.py -- cikti_klasoru"""
import bpy, os, sys, math
from mathutils import Vector
P = os.path.abspath(__file__).rsplit("/blender/", 1)[0]; C = sys.argv[-1]; os.makedirs(C, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; AD = ["bomba", "bomba_yapiskan", "bomba_flas", "bomba_sis"]; K = {}
for i, a in enumerate(AD):
    o0 = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f"{P}/oyun/silah/{a}.glb"); y = [o for o in bpy.data.objects if o not in o0]; bpy.context.view_layer.update()
    e = bpy.data.objects.new(a, None); S.collection.objects.link(e); z = min((o.matrix_world @ Vector(v)).z for o in y if o.type == "MESH" for v in o.bound_box)
    for o in y:
        if o.parent is None: o.parent = e
    e.location = ((i - 1.5) * .11, 0, -z); K[a] = (e, y)
S.render.engine = "CYCLES"; S.cycles.samples = 48; S.cycles.device = "CPU"; S.view_settings.view_transform = "AgX"; S.world = bpy.data.worlds.new("w"); S.world.use_nodes = True; S.world.node_tree.nodes["Background"].inputs[0].default_value = (.35, .38, .42, 1); S.world.node_tree.nodes["Background"].inputs[1].default_value = .7
for r, g, b in (((-.35, -.5, .6), 9, .25), ((.6, .1, .5), 5, .3), ((0, .6, .4), 6, .2)): l = bpy.data.lights.new("l", "AREA"); l.energy = g; l.size = b; o = bpy.data.objects.new("l", l); o.location = r; o.rotation_euler = (-Vector(r)).to_track_quat("-Z", "Y").to_euler(); S.collection.objects.link(o)
bpy.ops.mesh.primitive_plane_add(size=4); m = bpy.data.materials.new("y"); m.use_nodes = True; m.node_tree.nodes[0].inputs["Base Color"].default_value = (.2, .2, .2, 1); bpy.context.object.data.materials.append(m)
k = bpy.data.cameras.new("k"); k.lens = 70; k.clip_start = .01; cam = bpy.data.objects.new("k", k); S.collection.objects.link(cam); S.camera = cam
def cek(ad, h, yon, u, w=1400, y=800): d = Vector(yon).normalized(); cam.location = Vector(h) + d * u; cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); S.render.resolution_x, S.render.resolution_y = w, y; S.render.filepath = f"{C}/{ad}.png"; bpy.ops.render.render(write_still=True)
cek("yanyana", (0, 0, .06), (0, -1, .35), 1.0)
for a in AD[1:]:
    e = K[a][0]
    for b in AD:
        for o in K[b][1]: o.hide_render = b != a
    for i, d in enumerate(((.25, -1, .3), (1, .35, .5), (-.6, .5, 1.1))): cek(f"{a}_{i}", (e.location.x, 0, .065 if a != "bomba_yapiskan" else .025), d, .46, 760, 760)
