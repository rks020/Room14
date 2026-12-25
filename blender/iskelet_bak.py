import bpy,os
K=os.path.expanduser('~/Desktop/apps/fear-oyun'); bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=K+'/kaynak/objaverse/glb/9e82fabf.glb'); a=next(o for o in bpy.data.objects if o.type=='ARMATURE'); print('X matris',[[round(x,3) for x in r] for r in a.matrix_world])
for b in a.data.bones: print('X',b.name,b.parent and b.parent.name,[round(x,3) for x in a.matrix_world@b.head_local])
for o in bpy.data.objects:
    if o.type=='MESH': print('X MESH',o.name,[m.type for m in o.modifiers],[g.name for g in o.vertex_groups if any(any(x.group==g.index and x.weight>.01 for x in v.groups) for v in list(o.data.vertices)[::40])][:8],o.parent.name)
E={o for o in bpy.data.objects}
bpy.ops.import_scene.gltf(filepath=K+'/oyun/karakter/asker4.glb'); a=next(o for o in bpy.data.objects if o.type=='ARMATURE' and o not in E); print('R matris',[[round(x,3) for x in r] for r in a.matrix_world])
for b in a.data.bones: print('R',b.name,b.parent and b.parent.name,[round(x,3) for x in a.matrix_world@b.head_local])
