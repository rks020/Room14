# dusmanin elindeki karabina: DJMaesen karabinasinin hareketsiz hali, eski tufek.glb koordinatlarinda
import bpy,os
from mathutils import Matrix
K=os.path.expanduser('~/Desktop/apps/fear-oyun'); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=30; bpy.ops.import_scene.gltf(filepath=K+'/kaynak/objaverse/glb/62977bb4.glb'); S.frame_set(0)
T=Matrix.Translation((0,.058,-.1216))@Matrix.Scale(.42,4); L=[o for o in S.objects if o.type=='MESH' and ('carbine' in o.name or 'lens' in o.name)]; W=[o.matrix_world.copy() for o in L]
for o,w in zip(L,W): o.parent=None; o.animation_data_clear(); o.data.transform(T@w); o.matrix_world=Matrix.Identity(4)
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.join(); o=bpy.context.object; o.name='Karabina'
m=o.modifiers.new('d','DECIMATE'); m.ratio=.5; bpy.ops.export_scene.gltf(filepath=K+'/oyun/silah/karabina_dis.glb',use_selection=True,export_apply=True,export_animations=False,export_image_format='JPEG',export_jpeg_quality=88); print('DIS',[[round(min(v.co[i] for v in o.data.vertices),3),round(max(v.co[i] for v in o.data.vertices),3)] for i in range(3)])
