import bpy,sys
for f in sys.argv[sys.argv.index('--')+1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f)
    print('##',f.split('/')[-1])
    for o in bpy.data.objects:
        if o.type=='MESH': print('  mesh',o.name,len(o.data.vertices),[m.name for m in o.data.materials],[round(x,2) for x in o.dimensions])
        if o.type=='ARMATURE': print('  iskelet',o.name,len(o.data.bones),'olcek',[round(x,3) for x in o.scale],[b.name for b in o.data.bones])
    for a in bpy.data.actions: print('  hareket',a.name,tuple(a.frame_range),bpy.context.scene.render.fps)
