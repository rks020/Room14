import bpy,os
bpy.ops.import_scene.gltf(filepath=os.path.expanduser('~/Desktop/apps/fear-oyun/oyun/esya/service_pistol/service_pistol.gltf'))
for o in bpy.data.objects:
    if o.type=='MESH' and o.name!='Cube': print('PARCA',o.name,len(o.data.vertices),'yer',[round(x,3) for x in o.location],'boy',[round(x,3) for x in o.dimensions],'min',[round(min((o.matrix_world@v.co)[i] for v in o.data.vertices),3) for i in range(3)],[m.name for m in o.data.materials])
